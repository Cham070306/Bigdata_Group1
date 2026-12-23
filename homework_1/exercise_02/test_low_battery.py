"""Run with: python -m unittest exercise_02.test_low_battery"""

import unittest

from pyspark.sql import SparkSession

from exercise_02.daily_count import daily_count
from exercise_02.low_battery import low_battery_vehicles, valid_telemetry
from exercise_02.telemetry_base import base_summary


class LowBatteryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.spark = (
            SparkSession.builder.master("local[2]")
            .appName("LowBatteryTests")
            .config("spark.sql.session.timeZone", "UTC")
            .getOrCreate()
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cls.spark.stop()

    def test_sample_keeps_four_valid_rows_and_finds_v2(self) -> None:
        telemetry = (
            self.spark.read.option("header", True)
            .schema("vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE")
            .csv("exercise_02/data/telemetry.csv")
        )
        self.assertEqual(telemetry.count(), 6)
        clean = valid_telemetry(telemetry)
        self.assertEqual(clean.count(), 4)
        summary_rows = base_summary(clean).collect()
        summary = {
            row.vehicle_id: (row.avg_speed_kmh, row.max_speed_kmh, row.min_battery_soc, row.event_count)
            for row in summary_rows
        }
        self.assertEqual(summary, {"V1": (40.0, 50.0, 60.0, 2), "V2": (30.0, 40.0, 10.0, 2)})
        self.assertEqual([row.vehicle_id for row in summary_rows], ["V1", "V2"])
        extra_v2 = clean.filter(clean.vehicle_id == "V2").limit(1)
        self.assertEqual(
            [(row.vehicle_id, row.event_count) for row in base_summary(clean.union(extra_v2)).collect()],
            [("V2", 3), ("V1", 2)],
        )
        self.assertEqual(
            [(str(row.event_date), row["count"]) for row in daily_count(clean).collect()],
            [("2026-09-08", 4)],
        )
        self.assertEqual(
            [row.vehicle_id for row in low_battery_vehicles(telemetry).collect()],
            ["V2"],
        )

    def test_threshold_invalid_rows_and_duplicate_vehicle(self) -> None:
        telemetry = self.spark.sql(
            """SELECT * FROM VALUES
            ('BELOW', 20.0, 14.9),
            ('BELOW', 30.0, 10.0),
            ('EQUAL', 20.0, 15.0),
            ('ABOVE', 20.0, 15.1),
            ('BAD_SPEED', -1.0, 10.0),
            ('BAD_BATTERY', 20.0, -1.0),
            (CAST(NULL AS STRING), 20.0, 10.0)
            AS telemetry(vehicle_id, speed_kmh, battery_soc)"""
        )
        self.assertEqual(
            [row.vehicle_id for row in low_battery_vehicles(telemetry).collect()],
            ["BELOW"],
        )

    def test_daily_count_uses_valid_rows_and_utc_dates(self) -> None:
        telemetry = self.spark.sql(
            """SELECT * FROM VALUES
            ('V1', TIMESTAMP '2026-09-08 23:59:59', 20.0, 14.0),
            ('V1', TIMESTAMP '2026-09-09 00:00:00', 30.0, 15.0),
            ('V2', TIMESTAMP '2026-09-09 12:00:00', -1.0, 10.0),
            ('V3', CAST(NULL AS TIMESTAMP), 10.0, 10.0)
            AS telemetry(vehicle_id, event_time, speed_kmh, battery_soc)"""
        )
        actual = [
            (str(row.event_date), row["count"])
            for row in daily_count(valid_telemetry(telemetry)).collect()
        ]
        self.assertEqual(actual, [("2026-09-08", 1), ("2026-09-09", 1)])


if __name__ == "__main__":
    unittest.main()

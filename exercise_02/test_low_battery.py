"""Run with: python -m unittest exercise_02.test_low_battery"""

import unittest

from pyspark.sql import SparkSession

from exercise_02.low_battery import low_battery_vehicles, valid_telemetry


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
        self.assertEqual(valid_telemetry(telemetry).count(), 4)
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


if __name__ == "__main__":
    unittest.main()

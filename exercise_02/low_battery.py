"""Find vehicles with a valid telemetry observation below 15% battery."""

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F


DATA_PATH = "exercise_02/data/telemetry"


def valid_telemetry(telemetry: DataFrame) -> DataFrame:
    """Apply the validation rules from Listing 1.1."""
    return telemetry.filter(
        F.col("vehicle_id").isNotNull()
        & F.col("speed_kmh").between(0, 250)
        & F.col("battery_soc").between(0, 100)
    )


def low_battery_vehicles(telemetry: DataFrame) -> DataFrame:
    """Return each vehicle with at least one valid observation below 15%."""
    return (
        valid_telemetry(telemetry)
        .filter(F.col("battery_soc") < 15)
        .select("vehicle_id")
        .distinct()
        .orderBy("vehicle_id")
    )


def main() -> None:
    spark = (
        SparkSession.builder.master("local[2]")
        .appName("LowBatteryDetection")
        .config("spark.sql.session.timeZone", "UTC")
        .getOrCreate()
    )
    try:
        telemetry = spark.read.parquet(DATA_PATH)
        low_battery_vehicles(telemetry).show(truncate=False)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()

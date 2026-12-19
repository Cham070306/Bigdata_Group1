"""Shared Spark setup, input loading, validation, and base summary for Exercise 2."""
from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F


REQUIRED_COLUMNS = ("vehicle_id", "event_time", "speed_kmh", "battery_soc")


def create_spark(app_name: str = "VehicleTelemetry") -> SparkSession:
    """Create a local Spark session suitable for rerunning the homework."""
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[2]")
        .config("spark.sql.session.timeZone", "UTC")
        .getOrCreate()
    )


def load_telemetry(spark: SparkSession, input_path: str) -> DataFrame:
    """Read the prepared Parquet telemetry with the expected columns."""
    raw = spark.read.parquet(input_path)
    missing = set(REQUIRED_COLUMNS).difference(raw.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    return (
        raw.select(*REQUIRED_COLUMNS)
        .withColumn("event_time", F.to_timestamp("event_time"))
        .withColumn("speed_kmh", F.col("speed_kmh").cast("double"))
        .withColumn("battery_soc", F.col("battery_soc").cast("double"))
    )


def valid_telemetry(df: DataFrame) -> DataFrame:
    """Keep records satisfying the agreed vehicle telemetry constraints."""
    return df.filter(
        F.col("vehicle_id").isNotNull()
        & F.col("speed_kmh").between(0, 250)
        & F.col("battery_soc").between(0, 100)
    )


def base_summary(df: DataFrame) -> DataFrame:
    """Return the required per-vehicle summary from already-valid records."""
    return df.groupBy("vehicle_id").agg(
        F.avg("speed_kmh").alias("avg_speed_kmh"),
        F.max("speed_kmh").alias("max_speed_kmh"),
        F.min("battery_soc").alias("min_battery_soc"),
        F.count("*").alias("event_count"),
    ).orderBy(F.desc("event_count"), "vehicle_id")


def default_input_path() -> str:
    return str(Path(__file__).resolve().parent / "data" / "telemetry")


def main() -> None:
    spark = create_spark("VehicleTelemetryBase")
    try:
        telemetry = load_telemetry(spark, default_input_path())
        clean = valid_telemetry(telemetry)
        input_count = telemetry.count()
        valid_count = clean.count()
        print(f"Input records: {input_count}")
        print(f"Invalid records: {input_count - valid_count}")
        print(f"Valid records: {valid_count}")
        base_summary(clean).show(truncate=False)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()

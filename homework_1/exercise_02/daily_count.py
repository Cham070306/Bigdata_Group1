"""Listing 1.1 extension: count valid telemetry records by UTC day."""
import argparse

if __package__:
    from .telemetry_base import (
        base_summary, create_spark, default_input_path, load_telemetry, valid_telemetry,
    )
else:
    from telemetry_base import (
        base_summary, create_spark, default_input_path, load_telemetry, valid_telemetry,
    )
from pyspark.sql import functions as F


def daily_count(df):
    """Count valid records grouped by their UTC event date."""
    return (
        df.filter(F.col("event_time").isNotNull())
        .withColumn("event_date", F.to_date("event_time"))
        .groupBy("event_date")
        .count()
        .orderBy("event_date")
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default=default_input_path())
    args = parser.parse_args()

    spark = create_spark("VehicleTelemetryDailyCount")
    try:
        telemetry = load_telemetry(spark, args.input)
        clean = valid_telemetry(telemetry).cache()
        print(f"Input records: {telemetry.count()}")
        print(f"Invalid records: {telemetry.count() - clean.count()}")
        print(f"Valid records: {clean.count()}")
        print("Base summary:")
        base_summary(clean).show(truncate=False)
        print("Daily count (UTC):")
        daily_count(clean).show(truncate=False)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()

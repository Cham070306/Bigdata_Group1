"""Prepare the local Parquet dataset from the Exercise 2 CSV."""

from pathlib import Path
import sys

from py4j.protocol import Py4JJavaError
from pyspark.errors import PySparkException

from telemetry_base import create_spark, default_input_path


TELEMETRY_SCHEMA = "vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE"


def main() -> int:
    parquet_path = Path(default_input_path())
    csv_path = parquet_path.with_suffix(".csv")
    if not csv_path.is_file():
        print(f"Source CSV not found: {csv_path}", file=sys.stderr)
        return 1

    spark = create_spark("PrepareVehicleTelemetry")
    try:
        csv = (
            spark.read.option("header", True)
            .option("timestampFormat", "yyyy-MM-dd HH:mm:ss")
            .schema(TELEMETRY_SCHEMA)
            .csv(csv_path.as_uri())
        )
        if parquet_path.exists() or parquet_path.is_symlink():
            try:
                parquet = spark.read.parquet(parquet_path.as_uri())
                matches = (
                    parquet.schema.simpleString() == csv.schema.simpleString()
                    and parquet.exceptAll(csv).isEmpty()
                    and csv.exceptAll(parquet).isEmpty()
                )
            except (PySparkException, Py4JJavaError) as error:
                print(f"Cannot verify existing Parquet at {parquet_path}: {error}", file=sys.stderr)
                return 1
            if not matches:
                print(f"Existing Parquet differs from the CSV and was left unchanged: {parquet_path}", file=sys.stderr)
                return 1
            print(f"Existing Parquet matches the CSV ({csv.count()} records): {parquet_path}")
        else:
            csv.write.mode("errorifexists").parquet(parquet_path.as_uri())
            print(f"Created Parquet from the CSV ({csv.count()} records): {parquet_path}")
        return 0
    finally:
        spark.stop()


if __name__ == "__main__":
    sys.exit(main())

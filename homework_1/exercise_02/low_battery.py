"""Find vehicles with a valid telemetry observation below 15% battery."""

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

if __package__:
    from .telemetry_base import (
        create_spark, default_input_path, load_telemetry, valid_telemetry,
    )
else:
    from telemetry_base import (
        create_spark, default_input_path, load_telemetry, valid_telemetry,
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
    spark = create_spark("LowBatteryDetection")
    try:
        telemetry = load_telemetry(spark, default_input_path())
        low_battery_vehicles(telemetry).show(truncate=False)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()

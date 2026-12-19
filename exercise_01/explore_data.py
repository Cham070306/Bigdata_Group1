"""Profile the original monthly file without changing any records."""
import json
from pathlib import Path

from pyspark.sql import SparkSession, functions as F

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "exercise_01/data/yellow_tripdata_2025-01.parquet"
REPORT = ROOT / "report/exercise_01"
P, D = "tpep_pickup_datetime", "tpep_dropoff_datetime"
PU, DO = "PULocationID", "DOLocationID"


def session():
    REPORT.mkdir(parents=True, exist_ok=True)
    return (SparkSession.builder.master("local[2]").appName("YellowTaxi")
            .config("spark.sql.session.timeZone", "America/New_York")
            .config("spark.sql.shuffle.partitions", "16").getOrCreate())


def january():
    return (F.col(P) >= "2025-01-01") & (F.col(P) < "2025-02-01")


def profile(df):
    size = DATA_PATH.stat().st_size
    result = dict(bytes=size, MB=size/1e6, MiB=size/2**20, columns=len(df.columns),
                  schema=dict(df.dtypes), sample=df.limit(5).toJSON().collect())
    pickup, drop, miles, pax = map(F.col, [P, D, "trip_distance", "passenger_count"])
    month = january()
    checks = dict(outside=~month, reversed_time=drop < pickup, same_time=drop == pickup,
                  zero_miles=miles == 0, negative_miles=miles < 0, over100=miles > 100,
                  zero_pax=pax == 0, negative_pax=pax < 0,
                  negative_fare=F.col("fare_amount") < 0,
                  negative_total=F.col("total_amount") < 0)
    valid = month & (drop > pickup) & (miles > 0)
    minutes = F.timestamp_diff("SECOND", pickup, drop) / 60
    metrics = dict(rows=F.count("*"), january=F.count_if(month),
                   valid=F.count_if(valid), mean_miles=F.avg(F.when(valid, miles)),
                   mean_minutes=F.avg(F.when(valid, minutes)),
                   raw_miles=F.avg(miles), max_miles=F.max(miles))
    for col in [P, D]:
        metrics["min_"+col] = F.min(col).cast("string")
        metrics["max_"+col] = F.max(col).cast("string")
    for name in ["fare_amount", "total_amount"]:
        money = F.col(name).cast("decimal(18,2)")
        for label, cond in [("all", month), ("nonnegative", month & (money >= 0))]:
            for func in [F.count, F.sum, F.avg, F.min, F.max]:
                metrics[f"{name}_{label}_{func.__name__}"] = func(F.when(cond, money))
    stats = df.agg(*(v.alias(k) for k, v in metrics.items()),
                   *(F.count_if(v).alias(k) for k, v in checks.items()),
                   *(F.count_if(F.col(c).isNull()).alias("null_"+c)
                     for c in df.columns)).first().asDict()
    checks["duplicate_excess"] = None
    stats["duplicate_excess"] = stats["rows"] - df.distinct().count()
    for label, keys in [("issues", checks), ("missing", ["null_"+c for c in df.columns])]:
        result[label] = {}
        for key in keys:
            n = stats.pop(key)
            result[label][key.removeprefix("null_")] = dict(count=n, pct=100*n/stats["rows"])
    result.update(stats)
    jan = df.where(month)
    slots = jan.groupBy(F.date_format(P, "yyyy-MM-dd HH").alias("slot")).count().collect()
    days = {f"2025-01-{i:02}": 0 for i in range(1, 32)}
    hours = {f"{i:02}": 0 for i in range(24)}
    for slot, count in slots:
        days[slot[:10]] += count
        hours[slot[-2:]] += count
    peak, count = max(slots, key=lambda r: (r[1], r[0]))
    n = stats["january"]
    assert sum(days.values()) == sum(hours.values()) == n
    result.update(days=days, hours=hours, peak=peak, peak_count=count,
                  per_day=n/31, per_hour=n/744, per_second=n/2678400, peak_rate=count/3600)
    for zone in [PU, DO]:
        result[zone] = dict(jan.where(F.col(zone).isNotNull()).groupBy(zone).count()
                            .orderBy(F.desc("count"), zone).take(10))
    return result


if __name__ == "__main__":
    spark = session()
    try:
        data = profile(spark.read.parquet(DATA_PATH.as_uri()))
        output = json.dumps(data, indent=2, default=str)
        (REPORT / "output.txt").write_text(output+"\n", encoding="utf8")
        print(output)
    finally:
        spark.stop()

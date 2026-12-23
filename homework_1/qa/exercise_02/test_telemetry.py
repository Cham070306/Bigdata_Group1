"""Structured PySpark checks against an isolated Exercise 2 snapshot."""

import argparse
from collections import Counter
import importlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

SCHEMA = "vehicle_id STRING, event_time TIMESTAMP, speed_kmh DOUBLE, battery_soc DOUBLE"
DEFAULT_TIME = "2026-09-08 12:00:00"
FIXTURES = Path(__file__).resolve().parent / "test_data"
SAMPLE = [
    ("V1", "2026-09-08 12:00:00", 30.0, 70.0),
    ("V1", "2026-09-08 12:00:10", 50.0, 60.0),
    ("V1", "2026-09-08 12:00:20", -10.0, 65.0),
    ("V2", "2026-09-08 12:00:00", 20.0, 20.0),
    ("V2", "2026-09-08 12:00:10", 40.0, 10.0),
    ("V2", "2026-09-08 12:00:20", 30.0, 110.0),
]


def event(vehicle="TEST", at=DEFAULT_TIME, speed=30.0, battery=50.0):
    return vehicle, at, speed, battery


def rows(frame):
    return sorted(tuple(row) for row in frame.collect())


def day_rows(frame):
    return sorted((str(row[0]), row[1]) for row in frame.collect())


def md(value):
    return str(value).replace("|", r"\|").replace("\n", " ")


def run(args):
    sys.path.insert(0, str(args.snapshot.resolve() / "exercise_02"))
    spark = None
    startup_error = None
    include_low = args.profile != "daily"
    try:
        base = importlib.import_module("telemetry_base")
        daily = importlib.import_module("daily_count")
        low = importlib.import_module("low_battery") if include_low else None
        spark = base.create_spark("Exercise02QA")
        spark.sparkContext.setLogLevel("ERROR")
        spark.conf.set("spark.sql.shuffle.partitions", "2")
    except Exception as error:
        startup_error = error

    print(f"### {args.label}\n")
    print("| ID | Test | Input | Expected | Actual | Status | Error | Evidence | Severity |")
    print("|---|---|---|---|---|---|---|---|---|")
    totals = Counter()

    def check(test_id, description, source, expected, actual, evidence, severity="Major", skip=None):
        error = "—"
        observed = "—"
        if skip:
            status, error = "NOT RUN", skip
        elif startup_error:
            status, error = "BLOCKED", short_error(startup_error)
        else:
            try:
                observed = actual()
                status = "PASS" if observed == expected else "FAIL"
                if status == "FAIL":
                    error = "Kết quả khác kỳ vọng"
            except Exception as exc:
                status, error = "FAIL", short_error(exc)
        totals[status] += 1
        values = (test_id, description, source, expected, observed, status, error, evidence,
                  severity if status == "FAIL" else "—")
        print("| " + " | ".join(map(md, values)) + " |", flush=True)

    def read_csv(path):
        return spark.read.options(header=True, timestampFormat="yyyy-MM-dd HH:mm:ss").schema(SCHEMA).csv(str(path))

    def frame(events):
        from datetime import datetime, timezone

        values = [
            (vehicle, datetime.fromisoformat(at).replace(tzinfo=timezone.utc) if at else None, speed, battery)
            for vehicle, at, speed, battery in events
        ]
        return spark.createDataFrame(values, schema=SCHEMA)

    def as_input(csv, name):
        if not include_low:
            return base.load_telemetry(spark, str(csv))
        target = scratch / name
        if not target.exists():
            read_csv(csv).write.parquet(str(target))
        return base.load_telemetry(spark, str(target))

    def sample():
        return as_input(args.sample, "sample")

    def clean(data):
        return base.valid_telemetry(data)

    def daily_rows(data):
        return day_rows(daily.daily_count(clean(data)))

    def low_rows(data):
        return rows(low.low_battery_vehicles(data))

    def validation_case(test_id, description, data, accepted, skip=None):
        check(test_id, description, data, accepted, lambda: clean(frame([data])).count(),
              "valid_telemetry → count", skip=skip)

    def battery_case(test_id, description, data, expected):
        check(test_id, description, data, expected, lambda: low_rows(frame(data)),
              "low_battery_vehicles → collect", skip=None if include_low else "N/A về chức năng")

    def sample_content(data):
        return rows(data.selectExpr("vehicle_id", "date_format(event_time, 'yyyy-MM-dd HH:mm:ss')", "speed_kmh", "battery_soc"))

    def empty_results():
        blank = frame([])
        results = [rows(base.base_summary(clean(blank))), daily_rows(blank)]
        if include_low:
            results.append(low_rows(blank))
        return results

    def malformed_timestamp():
        # Same input shape for both loaders, with a string Spark must parse.
        malformed = spark.createDataFrame(
            [event(at="not-a-date")],
            "vehicle_id STRING, event_time STRING, speed_kmh DOUBLE, battery_soc DOUBLE",
        )
        path = scratch / "malformed"
        if include_low:
            malformed.write.parquet(str(path))
        else:
            malformed.write.option("header", True).csv(str(path))
        try:
            return day_rows(daily.daily_count(clean(base.load_telemetry(spark, str(path)))))
        except Exception as error:
            return short_error(error)

    with TemporaryDirectory(prefix="exercise02-fixtures-") as directory:
        scratch = Path(directory)
        try:
            check("TC01", "Đọc mẫu", "CSV mẫu hoặc Parquet tạo từ CSV", 6,
                  lambda: sample().count(), "load_telemetry → count")
            check("TC02", "Validation mẫu", "6 dòng mẫu", 4, lambda: clean(sample()).count(),
                  "valid_telemetry → count")
            validation_case("TC03", "ID null", event(vehicle=None), 0)
            validation_case("TC04", "Tốc độ âm", event(speed=-1.0), 0)
            validation_case("TC05", "Tốc độ biên dưới", event(speed=0.0), 1)
            validation_case("TC06", "Tốc độ biên trên", event(speed=250.0), 1)
            validation_case("TC07", "Tốc độ vượt biên", event(speed=251.0), 0)
            validation_case("TC08", "Pin âm", event(battery=-1.0), 0)
            check("TC09", "Pin 0", event(battery=0.0), (1, [("TEST",)]) if include_low else 1,
                  lambda: (clean(frame([event(battery=0.0)])).count(), low_rows(frame([event(battery=0.0)])))
                  if include_low else clean(frame([event(battery=0.0)])).count(), "validation và Low Battery nếu áp dụng")
            validation_case("TC10", "Pin 100", event(battery=100.0), 1)
            validation_case("TC11", "Pin vượt biên", event(battery=101.0), 0)
            check("TC12", "Bốn chỉ số Base Summary", "Mẫu sau validation",
                  [("V1", 40.0, 50.0, 60.0, 2), ("V2", 30.0, 40.0, 10.0, 2)],
                  lambda: rows(base.base_summary(clean(sample()))), "base_summary → collect")
            check("TC13", "Daily Count mẫu", "Mẫu sau validation", [("2026-09-08", 4)],
                  lambda: daily_rows(sample()), "daily_count → collect")
            check("TC14", "Daily Count nhiều ngày", "test_data/multi_day.csv",
                  [("2026-09-08", 2), ("2026-09-09", 3)],
                  lambda: daily_rows(as_input(FIXTURES / "multi_day.csv", "multiday")), "load_telemetry → daily_count")
            battery_case("TC15", "Pin dưới 15", [event(battery=14.0)], [("TEST",)])
            battery_case("TC16", "Pin bằng 15", [event(battery=15.0)], [])
            battery_case("TC17", "Pin trên 15", [event(battery=16.0)], [])
            battery_case("TC18", "Loại ID trùng", [event(battery=14.0), event(battery=10.0)], [("TEST",)])
            battery_case("TC19", "Không có pin thấp", [event(), event("OTHER", battery=100.0)], [])
            battery_case("TC20", "Pin thấp nhưng speed sai", [event(speed=-1.0, battery=10.0)], [])
            check("TC21", "Dataset rỗng có schema", SCHEMA, [[]] * (3 if include_low else 2),
                  empty_results, "collect trên các hàm thành viên")
            validation_case("TC22", "Speed null", event(speed=None), 0)
            validation_case("TC23", "Battery null", event(battery=None), 0)
            midnight = [event(at="2026-09-08 23:59:59"), event(at="2026-09-09 00:00:00")]
            check("TC24", "Biên ngày UTC", midnight, ("UTC", [("2026-09-08", 1), ("2026-09-09", 1)]),
                  lambda: (spark.conf.get("spark.sql.session.timeZone"), daily_rows(frame(midnight))),
                  "create_spark + daily_count")
            changed = [event("NEW", speed=77.0, battery=5.0)]
            check("TC25", "Kết quả đổi theo đầu vào", changed,
                  ([("NEW", 77.0, 77.0, 5.0, 1)], [("2026-09-08", 1)], [("NEW",)] if include_low else None),
                  lambda: (rows(base.base_summary(clean(frame(changed)))), daily_rows(frame(changed)),
                           low_rows(frame(changed)) if include_low else None), "Ba phép tổng hợp trên fixture mới")
            check("TC26", "Mẫu Low Battery", "6 dòng mẫu", [("V2",)],
                  lambda: low_rows(sample()), "load_telemetry → low_battery_vehicles",
                  skip=None if include_low else "N/A về chức năng")
            battery_case("TC27", "Pin thấp trong lịch sử, sau đó phục hồi",
                         [event(battery=10.0), event(at="2026-09-08 13:00:00", battery=70.0)], [("TEST",)])
            check("TC28", "Validation Listing 1.1 khi timestamp null", event(at=None), 1,
                  lambda: clean(frame([event(at=None)])).count(), "valid_telemetry → count")
            check("TC29", "Daily Count bỏ ngày null", event(at=None), [],
                  lambda: daily_rows(frame([event(at=None)])), "daily_count → collect", "Suggestion")
            check("TC30", "Schema và đủ giá trị mẫu", args.sample.name,
                  ("struct<vehicle_id:string,event_time:timestamp,speed_kmh:double,battery_soc:double>", SAMPLE),
                  lambda: (sample().schema.simpleString(), sample_content(sample())), "load_telemetry → schema + collect")
            check("TC31", "Tên cột theo Listing 1.1", "Base Summary", "event_count",
                  lambda: base.base_summary(clean(sample())).columns[-1], "base_summary → columns", "Minor")
            check("TC32", "Đường dẫn dữ liệu mặc định tồn tại", "Snapshot nguyên branch hoặc đã chuẩn bị theo README", True,
                  lambda: Path(base.default_input_path()).exists(), "default_input_path → exists", "Major",
                  skip=None if not include_low else "Parquet được sinh theo README và kiểm tra CLI riêng")
            check("TC33", "Timestamp sai định dạng", "event_time=not-a-date", [], malformed_timestamp,
                  "load_telemetry → valid_telemetry → daily_count", "Suggestion")
            check("TC34", "Parquet sẵn trên máy tương đương CSV", "Parquet workspace, chỉ đọc",
                  SAMPLE, lambda: sample_content(spark.read.parquet(str(args.existing_parquet))),
                  "spark.read.parquet → collect", skip=None if args.existing_parquet else "Không truyền Parquet sẵn có")
            check("TC35", "Loader đọc Parquet như Listing 1.1", "Parquet tạo từ CSV mẫu", 6,
                  lambda: parquet_read(base, spark, read_csv, args.sample, scratch), "load_telemetry → count")
        finally:
            if spark is not None:
                spark.stop()

    print("\n" + " · ".join(f"{state} {totals[state]}" for state in ("PASS", "FAIL", "BLOCKED", "NOT RUN")) + "\n")
    return int(bool(totals["FAIL"] or totals["BLOCKED"]))


def parquet_read(base, spark, read_csv, source, scratch):
    target = scratch / "parquet-check"
    read_csv(source).write.parquet(str(target))
    return base.load_telemetry(spark, str(target)).count()


def short_error(error):
    get_condition = getattr(error, "getCondition", None)
    condition = get_condition() if get_condition else None
    if condition:
        return f"{type(error).__name__} [{condition}]"
    return f"{type(error).__name__}: {str(error).splitlines()[0][:220]}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--profile", choices=("daily", "full"), required=True)
    parser.add_argument("--sample", type=Path, required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("--existing-parquet", type=Path)
    sys.exit(run(parser.parse_args()))

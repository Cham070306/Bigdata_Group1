"""Sequential action timings, with a shared JVM and no explicit caching."""
import csv
import os
import subprocess
import platform
from statistics import median
from time import perf_counter

from pyspark.sql import functions as F
from explore_data import DATA_PATH, REPORT, P, PU, january, session


def benchmark(spark):
    java = spark.sparkContext._jvm.java
    cpu = platform.processor() or platform.machine()
    if platform.system() == "Darwin":
        cpu = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
        ram = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"]))
    elif os.name == "nt":
        import ctypes
        kb = ctypes.c_ulonglong()
        if not ctypes.windll.kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(kb)):
            raise ctypes.WinError()
        ram = kb.value * 1024
    else:
        ram = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
    env = dict(os=platform.platform(), cpu=cpu,
               logical=os.cpu_count(), ram_GiB=round(ram/2**30, 2),
               python=platform.python_version(), java=java.lang.System.getProperty("java.version"),
               pyspark=spark.version, master=spark.sparkContext.master)
    df = spark.read.parquet(DATA_PATH.as_uri())
    jan = df.where(january())
    queries = {
        "count": (df.agg(F.count("*")), None),
        "day": (jan.where(F.to_date(P) == "2025-01-16").agg(F.count("*")), 5),
        "zone": (jan.groupBy(PU).count(), None),
        "hour": (jan.groupBy(F.hour(P)).count(), None),
        "month": (jan.groupBy(F.date_format(P, "yyyy-MM")).agg(
            F.count("*"), F.sum(F.col("total_amount").cast("decimal(18,2)"))), 15)
    }
    rows = []
    for name, (query, sla) in queries.items():
        times = []
        for _ in range(6):
            # New logical projection per trial to avoid reusing a materialized query.
            trial = query.select("*")
            start = perf_counter()
            result = trial.collect()
            times.append(round(perf_counter()-start, 6))
        warm = times[1:]
        rows.append(dict(query=name, first=times[0], **{f"run{i+2}": t for i,t in enumerate(warm)},
                         minimum=min(warm), median=median(warm), maximum=max(warm),
                         sla_s=sla, status=("PASS" if max(times)<sla else "FAIL") if sla else "N/A",
                         result_rows=len(result), **env))
        print(rows[-1])
    with (REPORT/"benchmark_results.csv").open("w", newline="", encoding="utf8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    spark = session()
    try:
        benchmark(spark)
    finally:
        spark.stop()

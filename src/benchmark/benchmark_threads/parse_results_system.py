import pandas as pd
import os

# ===================== PERF =====================
def parse_perf(file):
    metrics = {
        "instructions": 0,
        "cycles": 0,
        "cache_refs": 0,
        "cache_misses": 0
    }

    with open(file) as f:
        for line in f:
            if "instructions" in line:
                metrics["instructions"] = int(line.split()[0].replace(",", ""))
            elif "cycles" in line:
                metrics["cycles"] = int(line.split()[0].replace(",", ""))
            elif "cache-misses" in line:
                metrics["cache_misses"] = int(line.split()[0].replace(",", ""))
            elif "cache-references" in line:
                metrics["cache_refs"] = int(line.split()[0].replace(",", ""))

    # Derived metrics
    instructions = metrics["instructions"]
    cycles = metrics["cycles"]
    cache_refs = metrics["cache_refs"]
    cache_misses = metrics["cache_misses"]

    return {
        "instructions": instructions,
        "cycles": cycles,
        "ipc": instructions / max(cycles, 1),
        "cache_miss_rate": cache_misses / max(cache_refs, 1),
    }


# ===================== MPSTAT =====================
def parse_mpstat(file):
    data = []

    with open(file) as f:
        for line in f:
            if "CPU" in line or "Linux" in line:
                continue

            parts = line.split()
            if len(parts) < 10:
                continue

            if parts[1] == "all":
                try:
                    data.append({
                        "cpu_user": float(parts[2]),
                        "cpu_iowait": float(parts[5]),
                    })
                except:
                    continue

    if not data:
        return {"cpu_user": 0, "cpu_iowait": 0}

    df = pd.DataFrame(data)

    return {
        "cpu_user": df["cpu_user"].mean(),
        "cpu_iowait": df["cpu_iowait"].mean(),
    }


# ===================== PIDSTAT =====================
def parse_pidstat(file):
    cpu_values = []
    cpu_index = None

    with open(file) as f:
        for line in f:
            parts = line.split()

            if "%CPU" in line:
                headers = parts
                cpu_index = headers.index("%CPU")
                continue

            if cpu_index is None or len(parts) <= cpu_index:
                continue

            if not parts[0][0].isdigit():
                continue

            try:
                cpu_values.append(float(parts[cpu_index]))
            except:
                continue

    if not cpu_values:
        return {"cpu_percent": 0}

    return {
        "cpu_percent": sum(cpu_values) / len(cpu_values)
    }


# ===================== VMSTAT =====================
def parse_vmstat(file):
    df = pd.read_csv(file, sep=r'\s+', engine='python', skiprows=1)

    return {
        "run_queue": df['r'].mean(),
        "ctx_switch": df['cs'].mean()
    }


# ===================== MAIN =====================
def collect_results(base_dir, threads_list, model_name):
    results = []

    for thread in threads_list:
        base = f"{base_dir}/{model_name}/thread_{thread:02d}"

        perf = parse_perf(f"{base}/perf.log")
        mp = parse_mpstat(f"{base}/mpstat.log")
        pid = parse_pidstat(f"{base}/pidstat.log")
        vm = parse_vmstat(f"{base}/vmstat.log")

        row = {
            "threads": thread,

            # PERF
            **perf,

            # CPU
            **mp,
            **pid,

            # SYSTEM
            **vm
        }

        results.append(row)

    return pd.DataFrame(results)


# ===================== RUN =====================
df = collect_results(
    base_dir="results/week4/system",
    threads_list=[1, 2, 3, 4, 6, 8],
    model_name="mobilenet"
)

output_path = "results/week4/system/mobilenet/final_system_behavior.csv"
df.to_csv(output_path, index=False)

print(df)
print(f"\nSaved to: {output_path}")
import time 
import statistics
import subprocess
import sys 
import json 
import os 
import platform

samples=[]

command = [sys.executable, "-c", "sum(i * i for i in range(1_000_000))"]

for i in range(1,6):
    start= time.perf_counter()
    subprocess.run(command,check=True)
    elapsed= time.perf_counter() - start

    samples.append(elapsed) 
    print(f"Attempt {i} Time took {elapsed: .6f} seconds")

print(f"Median: {statistics.median(samples): .6f}")

print(f"Max: {max(samples): .6f}")
print(f"Min: {min(samples): .6f}")

runner={
    "os": platform.system(),
    "architecture": platform.machine(),
    "logical_cpus": os.cpu_count(),
    "python_version": platform.python_version(),
}

result={
    "command":command,
    "sample_seconds": samples,
    "median_seconds": statistics.median(samples),
    "min_seconds": min(samples),
    "max_seconds": max(samples),
    "runner":runner

}


with open("results.json","w") as file:
    json.dump(result,file,indent=2)


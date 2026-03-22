#! /bin/bash

MODEL=$1
# RUNS=$2
BATCH=$2

TIMESTAMP=$(date +%m%d_%H%M%S)

VMSTAT_OUT="results/week3/raw/$MODEL/vmstat_$MODEL-$TIMESTAMP.txt"
TOP_OUT="results/week3/raw/$MODEL/top_$MODEL-$TIMESTAMP.txt"
BENCH_OUT="results/week3/logs/$MODEL/benchmark_$MODEL-$TIMESTAMP.txt"

echo "Starting system monitoring ..."

# Run vmstat in background
vmstat 1 100 > $VMSTAT_OUT & 
VMSTAT_PID=$!

# Run top in background
top -b -d 1 -n 100 > $TOP_OUT & 
TOP_PID=$!

echo "Running benchmark..."

/usr/bin/time -v python3 -m src.benchmark.benchmark_models.benchmark_models --model $MODEL --batch $BATCH 2>&1 | tee > $BENCH_OUT

echo "Benchmark finished."

# Kill background monitors
kill $VMSTAT_PID
kill $TOP_PID

echo "All logs saved"
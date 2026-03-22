#!/bin/bash
MODEL="mobilenet"
NUM_THREADS=(6 8)

batch_size=8

WARMUP=5
TOTAL_RUN=100

for THREAD in "${NUM_THREADS[@]}"
do
    echo "============| Num of threads: $THREAD |============"
    THREAD_PADDED=$(printf "%02d" $THREAD)

    echo "Warmup Run..."
    python3 -m src.benchmark.benchmark_threads.model_performance \
    --batch $batch_size \
    --model $MODEL \
    --num_runs $WARMUP \
    --num_threads $THREAD > /dev/null 2>&1

    # VMSTAT_OUT="results/week3/raw/batch_$BATCH_PADDED/vmstat/vmstat_run$RUN_PADDED.txt"
    TOP_OUT="results/week4/model_performance/$MODEL/thread_$THREAD_PADDED/top/top_run.txt"
    BENCH_OUT="results/week4/model_performance/$MODEL/thread_$THREAD_PADDED/time/time_run.txt"

    # vmstat 1 > "$VMSTAT_OUT" &
    # VMSTAT_PID=$!

    top -b -d 0.1 > "$TOP_OUT" &
    TOP_PID=$!


    echo "Running benchmark..."

    /usr/bin/time -v python3 -m src.benchmark.benchmark_threads.model_performance --batch $batch_size --model $MODEL --num_runs $TOTAL_RUN --num_threads $THREAD > "$BENCH_OUT" 2>&1

    echo "Benchmark finished."

    # kill $VMSTAT_PID
    kill $TOP_PID 2>/dev/null
    wait $TOP_PID 2>/dev/null

    echo "All logs saved"

    sleep 2
done
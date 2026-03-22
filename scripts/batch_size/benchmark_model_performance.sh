#!/bin/bash

MODEL="mobilenet"
NUM_THREADS=4

batch_size=(1 2 4 8 16 32)
WARMUP=5
TOTAL_RUN=100

for batch in "${batch_size[@]}"
do
    echo "============| Batch size: $batch |============"
    BATCH_PADDED=$(printf "%02d" $batch)

    echo "Warmup Run..."
    python3 -m src.benchmark.benchmark_batch_size.model_performance \
    --batch $batch \
    --model $MODEL \
    --num_runs $WARMUP \
    --num_threads $NUM_THREADS > /dev/null 2>&1

    # VMSTAT_OUT="results/week3/raw/batch_$BATCH_PADDED/vmstat/vmstat_run$RUN_PADDED.txt"
    TOP_OUT="results/week3/model_performance/$MODEL/batch_$BATCH_PADDED/top/top_run.txt"
    BENCH_OUT="results/week3/model_performance/$MODEL/batch_$BATCH_PADDED/time/time_run.txt"

    # vmstat 1 > "$VMSTAT_OUT" &
    # VMSTAT_PID=$!

    top -b -d 0.1 > "$TOP_OUT" &
    TOP_PID=$!


    echo "Running benchmark..."

    /usr/bin/time -v python3 -m src.benchmark.benchmark_batch_size.model_performance --batch $batch --model $MODEL --num_runs $TOTAL_RUN --num_threads $NUM_THREADS > "$BENCH_OUT" 2>&1

    echo "Benchmark finished."

    # kill $VMSTAT_PID
    kill $TOP_PID 2>/dev/null
    wait $TOP_PID 2>/dev/null

    echo "All logs saved"

    sleep 2
done
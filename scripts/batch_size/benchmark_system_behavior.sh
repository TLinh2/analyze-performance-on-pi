#!/bin/bash

set -euo pipefail

MODEL="mobilenet"
NUM_THREADS=4
BATCH_SIZES=(1 2 4 8 16 32)

DURATION=20

echo "===== BENCHMARK START ====="
echo "Model: $MODEL | Threads: $NUM_THREADS | Duration: ${DURATION}s"
echo ""

for batch in "${BATCH_SIZES[@]}"
do
    BATCH_PADDED=$(printf "%02d" $batch)

    echo "============| BATCH SIZE: $batch |============"

    BASE_DIR="results/week3/system/$MODEL/batch_$BATCH_PADDED"
    mkdir -p "$BASE_DIR"

    TIME_OUT="$BASE_DIR/time.log"

    # reset log
    : > "$TIME_OUT"

    # header
    {
        echo "START_TIME: $(date)"
        echo "MODEL: $MODEL"
        echo "BATCH: $batch"
        echo "THREADS: $NUM_THREADS"
        echo "DURATION: $DURATION"
        echo "-----------------------------"
    } >> "$TIME_OUT"

    echo "Running benchmark..."

    # dùng /usr/bin/time để đo CPU + RAM
    set +e
    /usr/bin/time -v timeout $DURATION  \
        python3 -u -m src.benchmark.benchmark_batch_size.system_behavior \
        --batch $batch \
        --model $MODEL \
        --num_threads $NUM_THREADS \
        >> "$TIME_OUT" 2>&1
    EXIT_CODE=$?
    set -e

    # footer
    {
        echo "-----------------------------"
        echo "END_TIME: $(date)"
        echo "EXIT_CODE: $EXIT_CODE"
    } >> "$TIME_OUT"

    echo "Logs saved to $BASE_DIR"
    echo ""

    sleep 3
done

echo "===== BENCHMARK COMPLETE ====="
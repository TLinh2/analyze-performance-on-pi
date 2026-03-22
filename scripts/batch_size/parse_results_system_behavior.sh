#!/bin/bash

set -euo pipefail

MODEL="mobilenet"
NUM_OF_THREADS=4
BASE_DIR="results/week3/system/$MODEL"
OUTPUT="$BASE_DIR/summary.csv"

echo "batch,cpu_percent,ram_kb" > "$OUTPUT"

for dir in "$BASE_DIR"/batch_*
do
    # lấy batch size từ folder name
    batch=$(basename "$dir" | sed 's/batch_0*//')

    LOG="$dir/time.log"

    if [ ! -f "$LOG" ]; then
        echo "WARNING: missing $LOG"
        continue
    fi

    # extract CPU %
    cpu=$(grep "Percent of CPU this job got" "$LOG" | awk '{print $NF}' | tr -d '%')

    # extract RAM (KB)
    ram=$(grep "Maximum resident set size" "$LOG" | awk '{print $NF}')

    # check nếu thiếu dữ liệu
    if [ -z "$cpu" ] || [ -z "$ram" ]; then
        echo "WARNING: incomplete data in $LOG"
        continue
    fi

    echo "$MODEL,$batch,$NUM_OF_THREADS,$cpu,$ram" >> "$OUTPUT"
done

echo "Summary saved to $OUTPUT"
#!/bin/bash
OUTPUT="results/week3/summary.csv"

for INPUT in "$@"
do
    MODEL=$(grep "Model" $INPUT | head -1 | awk '{print $NF}')
    BATCH=$(grep "Batch" $INPUT | head -1 | awk '{print $NF}')

    LATENCY=$(grep "Average latency  " $INPUT | awk '{print $4}')
    DEVIATION=$(grep "Std deviation    " $INPUT | awk '{print $4}')
    THROUGHPUT=$(grep "Throughput    " $INPUT | awk '{print $3}')
    RAM=$(grep "Maximum resident set size" $INPUT | awk '{print $NF}')
    CPU=$(grep "Percent of CPU" $INPUT | awk '{print $NF}')

    if [ -n "$MODEL" ] && [ -n "$LATENCY" ]; then
        echo "$MODEL,$BATCH,$LATENCY,$DEVIATION,$THROUGHPUT,$RAM,$CPU" >> "$OUTPUT"

        echo "Added entry to $INPUT"
    fi
done
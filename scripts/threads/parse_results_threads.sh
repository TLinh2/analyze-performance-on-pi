#!/bin/bash

OUTPUT="results/week4/model_performance/mobilenet/model_performance.csv"

if [ ! -f "$OUTPUT" ]; then
    echo "Creating $OUTPUT"
    touch "$OUTPUT"
fi

for INPUT in "$@"
do
    awk '
        /^===== Benchmark/ {
            if (run != "") {
                print timestamp "," model "," batch "," thread "," run "," total_time "," latency "," throughput
            }
        }

        /Timestamp:/ {timestamp=$NF}
        /Model:/ {model=$NF}
        /Batch size:/ {batch=$NF}
        /Threads:/ {thread=$NF}
        /Runs:/ {run=$NF}
        /Total time:/ {total_time=$NF}
        /Latency:/ {latency=$2}
        /Throughput:/ {throughput=$2}

        END {
            if (run != "") {
                print timestamp "," model "," batch "," thread "," run "," total_time "," latency "," throughput
            }
        }
        ' "$INPUT" >> "$OUTPUT"

    echo "Processed $INPUT"
done
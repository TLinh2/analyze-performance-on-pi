#!/bin/bash

MODEL="mobilenet"
NUM_THREADS=(6 8)
BATCH_SIZE=8

DURATION=20
SAMPLE_RATE=1

for THREAD in "${NUM_THREADS[@]}"
do
    THREAD_PADDED=$(printf "%02d" $THREAD)

    echo "============| Threads: $THREAD |============"

    BASE_DIR="results/week4/system/$MODEL/thread_$THREAD_PADDED"
    mkdir -p "$BASE_DIR"

    MPSTAT_OUT="$BASE_DIR/mpstat.log"
    PIDSTAT_OUT="$BASE_DIR/pidstat.log"
    VMSTAT_OUT="$BASE_DIR/vmstat.log"
    TIME_OUT="$BASE_DIR/time.log"
    PERF_OUT="$BASE_DIR/perf.log"

    echo "Starting monitors..."

    mpstat -P ALL $SAMPLE_RATE > "$MPSTAT_OUT" &
    MPSTAT_PID=$!

    vmstat $SAMPLE_RATE > "$VMSTAT_OUT" &
    VMSTAT_PID=$!

    echo "Running benchmark (steady-state $DURATION s)..."

    timeout $DURATION python3 -m src.benchmark.benchmark_threads.system_behavior \
        --batch $BATCH_SIZE \
        --model $MODEL \
        --num_threads $THREAD \
        > "$TIME_OUT" 2>&1 &

    TIMEOUT_PID=$!

    # chờ process spawn ổn định
    sleep 1

    # lấy đúng python child process
    BENCH_PID=$(pgrep -P $TIMEOUT_PID | head -n 1)

    if [ -z "$BENCH_PID" ]; then
        echo "ERROR: Cannot find benchmark PID"
        kill $MPSTAT_PID $VMSTAT_PID 2>/dev/null
        continue
    fi

    echo "Benchmark PID: $BENCH_PID"

    echo "Attaching pidstat & perf..."

    pidstat -p $BENCH_PID $SAMPLE_RATE > "$PIDSTAT_OUT" &
    PIDSTAT_PID=$!

    perf stat -p $BENCH_PID \
        -e cycles,instructions,cache-references,cache-misses,context-switches,cpu-migrations \
        > "$PERF_OUT" 2>&1 &
    PERF_PID=$!

    # wait timeout (không wait bench_pid)
    wait $TIMEOUT_PID

    echo "Stopping monitors..."

    kill $MPSTAT_PID 2>/dev/null
    kill $VMSTAT_PID 2>/dev/null
    kill $PIDSTAT_PID 2>/dev/null

    wait $MPSTAT_PID 2>/dev/null
    wait $VMSTAT_PID 2>/dev/null
    wait $PIDSTAT_PID 2>/dev/null
    wait $PERF_PID 2>/dev/null

    echo "Logs saved to $BASE_DIR"

    sleep 3
done
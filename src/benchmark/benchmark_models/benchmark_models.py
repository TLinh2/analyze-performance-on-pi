import argparse
import time
import numpy as np
from statistics import mean, stdev

from src.inference.run_tflite import load_model, warm_up, quantize, generate_input

def benchmark(model, num_runs=50, batch_size=1):
    if model == "mobilenet":
        model_path = "models/tflite/mobilenet_v2_dynamic_full_integer_quant.tflite"
    elif model == "resnet":
        model_path = "models/tflite/resnet18_full_integer_quant.tflite"
    else:
        raise ValueError(
            f"Invalid model '{model}. Supported models: 'mobilenet', 'resnet'."
        )

    interpreter, num_threads = load_model(model_path=model_path)
    input_details = interpreter.get_input_details()

    interpreter.resize_tensor_input(
        input_details[0]['index'],
        [batch_size, 224, 224, 3]
    )

    interpreter.allocate_tensors()

    output_details = interpreter.get_output_details()

    generate_input(batch_size)

    input_data = np.load("data/sample_inputs/input_224.npy")

    input_data = np.transpose(input_data, (0, 2, 3, 1))

    input_data = quantize(interpreter, input_data)

    # Warm up phase
    warm_up(interpreter, input_data, runs=20)

    times = []

    start_total = time.time()
    for _ in range(num_runs):
        start = time.time()
        
        interpreter.set_tensor(input_details[0]['index'], input_data)
        interpreter.invoke()

        end = time.time()
        times.append(end-start)

    end_total = time.time()

    avg_latency = mean(times) * 1000

    total_time = (end_total - start_total)

    throughput = num_runs * batch_size / total_time

    std_latency = stdev(times) * 1000
    

    print("\n===== Benchmark Result =====")
    print("Model: ", model)
    print("Batch size: ", batch_size)
    print(f"TFLite num_threads = {num_threads}")
    print("Runs: ", num_runs)
    print(f"Average latency  : {avg_latency:.3f} ms")
    print(f"Throughput       : {throughput:.2f} img/s")
    print(f"Std deviation    : {std_latency:.3f} ms")
    print(f"Total time       : {total_time:.3f} s")

    return avg_latency, std_latency, total_time


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, required=True)
    # parser.add_argument("--runs", type=int, default=50)
    parser.add_argument("--batch", type=int, default=1)

    args = parser.parse_args()

    benchmark(
        model=args.model,
        num_runs=100,
        batch_size=args.batch,
    )


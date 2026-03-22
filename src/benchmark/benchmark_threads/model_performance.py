import argparse
import time
import numpy as np
from statistics import mean, stdev
from src.inference.run_tflite import load_model, warm_up, quantize, generate_input

def benchmark(batch_size, model, num_runs, num_threads):
    # Model = mobilenet
    # Batch = 8
    # Input = 224x224
    # Warmup = 5
    # Iterations = 100

    
    if model == "mobilenet":
        model_path = "models/tflite/mobilenet_v2_dynamic_full_integer_quant.tflite"
    elif model == "resnet":
        model_path = "models/tflite/resnet18_dynamic_full_integer_quant.tflite"
    else:
        raise ValueError(
            f"Invalid model '{model}. Supported models: 'mobilenet', 'resnet'."
        )

    interpreter, num_threads = load_model(model_path=model_path, num_threads=num_threads)
    input_details = interpreter.get_input_details()

    interpreter.resize_tensor_input(
        input_details[0]['index'],
        [batch_size, 224, 224, 3]
    )
    interpreter.allocate_tensors()

    generate_input(batch_size)

    input_data = np.load("data/sample_inputs/input_224.npy")
    input_data = np.transpose(input_data, (0, 2, 3, 1))
    input_data = quantize(interpreter, input_data)

    time.sleep(1)

    for run_id in range(num_runs):
        start = time.time()
        interpreter.set_tensor(input_details[0]['index'], input_data)
        interpreter.invoke()
        end = time.time()
        total_time = end-start

        latency =  total_time / batch_size
        throughput = batch_size / total_time

        print(f"\n===== Benchmark {run_id+1} =====")
        print("Timestamp: ", time.time())
        print("Model: ", model)
        print("Batch size: ", batch_size)
        print(f"Threads: {num_threads}")
        print("Runs: ", run_id+1)
        print("Total time: ", total_time)
        print(f"Latency: {latency:.3f} ms")
        print(f"Throughput: {throughput:.2f} img/s")

    return


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    # parser.add_argument("--runs", type=int, default=50)
    parser.add_argument("--batch", type=int, default=1)
    parser.add_argument("--model", default="mobilenet")
    parser.add_argument("--num_runs", type=int, default=1)
    parser.add_argument("--num_threads", type=int, default=1)
    

    args = parser.parse_args()

    benchmark(
        batch_size=args.batch,
        model=args.model,
        num_runs=args.num_runs,
        num_threads=args.num_threads
    )


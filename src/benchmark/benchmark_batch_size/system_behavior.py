import argparse
import time
import numpy as np
from src.inference.run_tflite import load_model, quantize, generate_input


def run_inference_loop(batch_size, model, num_threads):
    if model == "mobilenet":
        model_path = "models/tflite/mobilenet_v2_dynamic_full_integer_quant.tflite"
    elif model == "resnet":
        model_path = "models/tflite/resnet18_dynamic_full_integer_quant.tflite"
    else:
        raise ValueError(
            f"Invalid model '{model}'. Supported models: 'mobilenet', 'resnet'."
        )

    # Load model
    interpreter, num_threads = load_model(
        model_path=model_path,
        num_threads=num_threads
    )

    input_details = interpreter.get_input_details()

    interpreter.resize_tensor_input(
        input_details[0]['index'],
        [batch_size, 224, 224, 3]
    )
    interpreter.allocate_tensors()

    # Prepare input
    generate_input(batch_size)

    input_data = np.load("data/sample_inputs/input_224.npy")
    input_data = np.transpose(input_data, (0, 2, 3, 1))
    input_data = quantize(interpreter, input_data)

    # Warmup (rất quan trọng)
    for _ in range(5):
        interpreter.set_tensor(input_details[0]['index'], input_data)
        interpreter.invoke()

    # Steady-state loop
    while True:
        interpreter.set_tensor(input_details[0]['index'], input_data)
        interpreter.invoke()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", type=int, default=1)
    parser.add_argument("--model", default="mobilenet")
    parser.add_argument("--num_threads", type=int, default=1)

    args = parser.parse_args()

    run_inference_loop(
        batch_size=args.batch,
        model=args.model,
        num_threads=args.num_threads
    )


if __name__ == "__main__":
    main()
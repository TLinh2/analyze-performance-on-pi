import numpy as np
import tflite_runtime.interpreter as tflite

def load_model(model_path, num_threads=4):
    interpreter = tflite.Interpreter(
        model_path=model_path,
        num_threads=num_threads,
    )
    interpreter.allocate_tensors()

    return interpreter, num_threads

def warm_up(interpreter, input_data, runs=20):
    print("\n[Warmup]Preparing to warmup...")

    print(f"Input data shape: {input_data.shape}")
    print(f"Input data dtype: {input_data.dtype}")
    for _ in range (runs):
        interpreter.set_tensor(
            interpreter.get_input_details()[0]['index'],
            input_data
        )

        interpreter.invoke()

    print("Warmup Done!")

def quantize(interpreter, input_data):
    # print("\n[Quantization]Preparing for quantization...")

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    # print("Input shape:", input_details[0]['shape'])
    # print("Input dtype:", input_details[0]['dtype'])

    scale, zero_point = input_details[0]['quantization']

    # print(scale)
    # print(zero_point)

    # print("\nBefore quantizing...")
    # print (f"Shape data_original: {input_data.shape}")
    # print(f"Dtype data_original: {input_data.dtype}")

    data_int8 = np.clip((np.round(input_data/scale)+zero_point), -128, 127).astype(np.int8)

    # print("\nAfter quantizing...")
    # print (f"Shape data_int8: {data_int8.dtype}")
    # print(f"Dtype data_int8: {data_int8.shape}")

    return data_int8

def generate_input(batch, seed=42):
    np.random.seed(seed)

    x = np.random.randn(batch, 3, 224, 224).astype(np.float32)

    np.save("data/sample_inputs/input_224.npy", x)



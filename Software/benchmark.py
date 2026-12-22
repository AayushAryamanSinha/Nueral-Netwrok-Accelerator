import numpy as np
import time
import sys
from pathlib import Path

from Software.neuralnetwork import NeuralNetwork
from Software.dataset import X_test, y_test


# Initialize neural network
model = NeuralNetwork(784, 128, 64, 10)


# Load trained weights and biases
with np.load(Path(__file__).with_name("weights.npz")) as weights:

    model.W1 = weights["W1"]
    model.b1 = weights["b1"]

    model.W2 = weights["W2"]
    model.b2 = weights["b2"]

    model.W3 = weights["W3"]
    model.b3 = weights["b3"]


# Verify classification accuracy
output = model.forward(X_test.T)

predictions = np.argmax(output, axis=0)

accuracy = np.mean(predictions == y_test)

print("========== MODEL ACCURACY ==========")
print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Correct predictions: {np.sum(predictions == y_test)}")
print(f"Total predictions: {len(y_test)}")


# Calculate parameter memory
parameters = [
    model.W1, model.b1,
    model.W2, model.b2,
    model.W3, model.b3
]

total_bytes = sum(p.nbytes for p in parameters)
total_parameters = sum(p.size for p in parameters)

print("\n========== MEMORY USAGE ==========")
print(f"Total parameters: {total_parameters:,}")
print(f"Data type: {model.W1.dtype}")
print(f"Memory: {total_bytes:,} bytes")
print(f"Memory: {total_bytes / 1024:.2f} KiB")


# Individual layer memory breakdown
print("\n========== LAYER MEMORY ==========")

print(f"W1: {model.W1.nbytes / 1024:.2f} KiB")
print(f"b1: {model.b1.nbytes / 1024:.2f} KiB")

print(f"W2: {model.W2.nbytes / 1024:.2f} KiB")
print(f"b2: {model.b2.nbytes / 1024:.2f} KiB")

print(f"W3: {model.W3.nbytes / 1024:.2f} KiB")
print(f"b3: {model.b3.nbytes / 1024:.2f} KiB")


# Calculate computational workload
total_macs = model.W1.size + model.W2.size + model.W3.size

print("\n========== COMPUTATIONAL WORKLOAD ==========")
print(f"Layer 1 MACs: {model.W1.size:,}")
print(f"Layer 2 MACs: {model.W2.size:,}")
print(f"Layer 3 MACs: {model.W3.size:,}")
print(f"Total MACs per image: {total_macs:,}")

def thread_counter():
    """Windows reports cycles for this thread only, excluding BLAS workers."""
    if sys.platform != "win32":
        return None
    import ctypes as c
    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentThread.restype = c.c_void_p
    thread = kernel.GetCurrentThread()
    query = kernel.QueryThreadCycleTime
    query.argtypes = [c.c_void_p, c.POINTER(c.c_ulonglong)]
    count = c.c_ulonglong()

    def read():
        if not query(thread, c.byref(count)):
            raise c.WinError(c.get_last_error())
        return count.value

    return read


def measure(batch_size, runs):
    # Prepare input views before timing. Each column holds one image.
    batches = [X_test[i:i + batch_size].T
               for i in range(0, len(X_test) - batch_size + 1, batch_size)]
    for i in range(30):
        model.forward(batches[i % len(batches)])

    samples = []
    for i in range(runs):
        x = batches[i % len(batches)]
        start = time.perf_counter_ns()
        model.forward(x)
        samples.append(time.perf_counter_ns() - start)

    images = runs * batch_size
    rate = images * 1e9 / sum(samples)
    median, p95 = np.percentile(samples, [50, 95]) / 1000
    print(f"\nBatch {batch_size} | {runs} timed forward passes including softmax")
    print(f"Median {median:.2f} us/batch | p95 {p95:.2f} us/batch")
    print(f"{rate:,.0f} images/s | {rate * total_macs / 1e9:.3f} GMAC/s")
    try:
        read = thread_counter()
        if read:
            before = read()
            for i in range(runs):
                model.forward(batches[i % len(batches)])
            cycles = read() - before
            print(f"Calling thread only: {cycles/runs:,.0f} cycles/batch, "
                  f"{cycles/images:,.0f} cycles/image (includes loop overhead)")
    except OSError as err:
        print("Thread cycle counter unavailable:", err)


if __name__ == "__main__":
    measure(1, 2000)
    measure(64, 200)
    ideal = sum((w.size + 63) // 64 for w in (model.W1, model.W2, model.W3))
    print(f"\nIdeal 64-MAC compute floor at 100 MHz: {ideal} cycles, "
          f"{ideal / 100:.2f} us/image. No stalls or pipeline overhead.")

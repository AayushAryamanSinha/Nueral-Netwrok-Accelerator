# Neural Network Accelerator

A NumPy FP32 baseline for an FPGA MNIST accelerator. The network uses 784 inputs, two ReLU layers (128 and 64 units), and 10 softmax outputs. The saved model reached 97.89% on the 10,000-image MNIST test split in the original training run.

## Run from the repository root

    python -m pip install -r requirements.txt
    python benchmark.py

The first run needs OpenML access unless MNIST is cached. Run python training.py only to retrain and replace weights.npz.

## Interpreting the results

The benchmark times warmed forward passes including softmax, excluding dataset loading, input preparation and argmax. Batch 1 measures single-image latency. Batch 64 measures throughput under batching. The p95 is the time within which 95% of calls completed.

Windows thread cycles are measured separately and exclude worker threads. For a single-thread BLAS baseline set the following before launching Python in PowerShell.

    $env:OPENBLAS_NUM_THREADS = "1"
    $env:MKL_NUM_THREADS = "1"
    $env:OMP_NUM_THREADS = "1"

The 109,184 dense MACs per image imply a best-case 1,706 compute cycles at 64 MACs per cycle. Real array utilization, memory movement, activation and pipeline delays must be evaluated in RTL. No FPGA timing has been measured yet.

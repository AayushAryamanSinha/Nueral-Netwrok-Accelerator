import cocotb
import numpy as np

from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, ReadOnly


@cocotb.test()
async def test_matrix_multiplier(dut):

    #generate 100 MHz clock
    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    size = len(dut.a_in)

    rng = np.random.default_rng(42)

    #total computational cycles
    total_cycles = 3 * size - 2

    #mumber of randomized matrix tests
    num_tests = 100

    for test in range(num_tests):

        #reset hardware
        dut.reset.value = 1
        dut.enable.value = 0
        dut.clear_acc.value = 0

        for i in range(size):
            dut.a_in[i].value = 0
            dut.b_in[i].value = 0

        await RisingEdge(dut.clk)
        await ReadOnly()

        #generate random matrices
        A = rng.integers(
            -128, 128, size=(size, size), dtype=np.int32
        )

        B = rng.integers(
            -128, 128, size=(size, size), dtype=np.int32
        )

        #golden reference
        expected = A @ B

        #feed hardware
        for cycle in range(total_cycles):

            await FallingEdge(dut.clk)

            dut.reset.value = 0
            dut.enable.value = 1

            for i in range(size):

                if cycle < size:
                    dut.a_in[i].value = int(A[i, cycle])
                    dut.b_in[i].value = int(B[cycle, i])

                else:
                    dut.a_in[i].value = 0
                    dut.b_in[i].value = 0

            await RisingEdge(dut.clk)
            await ReadOnly()

        #read hardware results
        actual = np.zeros((size, size), dtype=np.int32)

        for row in range(size):

            for col in range(size):

                pe = dut.arr.gen_row[row].gen_col[col].pe

                actual[row, col] = pe.acc_out.value.to_signed()

        #display first multiplication
        if test == 0:

            dut._log.info(f"\nMatrix A:\n{A}")
            dut._log.info(f"\nMatrix B:\n{B}")
            dut._log.info(f"\nNumPy result:\n{expected}")
            dut._log.info(f"\nHardware result:\n{actual}")

        #verify results
        np.testing.assert_array_equal(
            actual,
            expected,
            err_msg=f"Matrix multiplication failed on test {test}"
        )

        await FallingEdge(dut.clk)

    dut._log.info(f"{num_tests} MATRIX MULTIPLICATIONS PASSED")
    dut._log.info(f"Array size: {size}x{size}")
    dut._log.info(f"Cycles per multiplication: {total_cycles}")
    dut._log.info(f"MACs per multiplication: {size ** 3}")
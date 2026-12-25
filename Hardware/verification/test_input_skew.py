import cocotb
import random

from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, ReadOnly


@cocotb.test()
async def test_input_skew(dut):

    # Generate 100 MHz clock
    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    size = len(dut.data_in)

    rng = random.Random(42)

    # Initial values
    dut.reset.value = 1
    dut.enable.value = 0

    for i in range(size):
        dut.data_in[i].value = 0

    await RisingEdge(dut.clk)
    await ReadOnly()

    # Golden reference shift registers
    history = [[0] * i for i in range(size)]

    for cycle in range(1000):

        await FallingEdge(dut.clk)

        reset = rng.random() < 0.02
        enable = rng.random() < 0.85

        dut.reset.value = int(reset)
        dut.enable.value = int(enable)

        inputs = [
            rng.randint(-128, 127)
            for _ in range(size)
        ]

        for i in range(size):
            dut.data_in[i].value = inputs[i]

        # Update golden reference model
        for i in range(1, size):

            if reset:
                history[i] = [0] * i

            elif enable:
                history[i].insert(0, inputs[i])
                history[i].pop()

        await RisingEdge(dut.clk)
        await ReadOnly()

        # Verify every output
        for i in range(size):

            if i == 0:
                expected = inputs[i]
            else:
                expected = history[i][-1]

            actual = dut.data_out[i].value.to_signed()

            assert actual == expected, (
                f"Cycle {cycle}, Output {i}: "
                f"Expected {expected}, Got {actual}"
            )

    dut._log.info("1000 randomized input skew cycles passed")
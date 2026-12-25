import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, ReadOnly


@cocotb.test()
async def test_systolic_array(dut):

    # Generate 100 MHz clock
    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    # Initial values
    dut.reset.value = 1
    dut.enable.value = 0
    dut.clear_acc.value = 0

    for i in range(2):
        dut.a_in[i].value = 0
        dut.b_in[i].value = 0

    await RisingEdge(dut.clk)
    await ReadOnly()

    dut._log.info("seset complete")

    # staggered input because input skew has not been implemented
    a_inputs = [
        [1, 0],
        [2, 3],
        [0, 4],
        [0, 0]
    ]

    b_inputs = [
        [5, 0],
        [7, 6],
        [0, 8],
        [0, 0]
    ]

    # expected accumulator values after each cycle
    expected = [
        [[5, 0], [0, 0]],
        [[19, 6], [15, 0]],
        [[19, 22], [43, 18]],
        [[19, 22], [43, 50]]
    ]

    # run four computational clock cycles because of a 2x2 array
    for cycle in range(4):

        await FallingEdge(dut.clk)

        dut.reset.value = 0
        dut.enable.value = 1

        # supply inputs
        for i in range(2):

            dut.a_in[i].value = a_inputs[cycle][i]
            dut.b_in[i].value = b_inputs[cycle][i]

        await RisingEdge(dut.clk)
        await ReadOnly()

        # check every processing element
        for row in range(2):

            for col in range(2):

                pe = dut.gen_row[row].gen_col[col].pe

                actual = pe.acc_out.value.to_signed()
                target = expected[cycle][row][col]

                dut._log.info(
                    f"PE[{row}][{col}] = {actual}"
                )

                assert actual == target, (
                    f"PE[{row}][{col}] failed: "
                    f"Expected {target}, got {actual}"
                )

    dut._log.info("2x2 passed")
import cocotb 
from cocotb.clock import Clock 
from cocotb.triggers import RisingEdge, ReadOnly, FallingEdge 
import random

@cocotb.test() 
async def test_processing_element(dut): 

    #generate 100 MHz clock 
    clock = Clock(dut.clk, 10, unit="ns") 

    #starting clock concurrenlty while running testbnech
    cocotb.start_soon(clock.start())

    #inital values
    dut.reset.value = 1
    dut.enable.value = 0
    dut.clear_acc.value = 0 

    #assert read only allows hardware to setting in the same simluation clock cycle  
    #Checking reset
    await RisingEdge(dut.clk)
    await ReadOnly() 

    # entering read only phase
    assert dut.acc_out.value.to_signed() == 0 

    await FallingEdge(dut.clk)
    
    dut.reset.value = 0 
    dut.enable.value = 1 
    
    dut.a_in.value = 5 
    dut.b_in.value = 3  

    await RisingEdge(dut.clk) 
    await ReadOnly() 

    assert dut.a_out.value.to_signed() == 5
    assert dut.b_out.value.to_signed() == 3  
    assert dut.acc_out.value.to_signed() == 15 

    dut._log.info("First MAC operation verfied")

    await FallingEdge(dut.clk)     

    dut.a_in.value = -4 
    dut.b_in.value = 3 

    await RisingEdge(dut.clk) 
    await ReadOnly() 

    assert dut.a_out.value.to_signed() == -4 
    assert dut.b_out.value.to_signed() == 3 
    assert dut.acc_out.value.to_signed() == 3

    dut._log.info("Second MAC operation verfied") 

    await FallingEdge(dut.clk) 

    dut.a_in.value = -5 
    dut.b_in.value = -4 

    await RisingEdge(dut.clk) 
    await ReadOnly() 

    assert dut.a_out.value.to_signed() == -5 
    assert dut.b_out.value.to_signed() == -4 
    assert dut.acc_out.value.to_signed() == 23

    dut._log.info("Third MAC operation verified")  
    
    await FallingEdge(dut.clk)

    dut.enable.value = 0
    dut.a_in.value = 10
    dut.b_in.value = 10

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert dut.a_out.value.to_signed() == -5
    assert dut.b_out.value.to_signed() == -4
    assert dut.product.value.to_signed() == 100
    assert dut.acc_out.value.to_signed() == 23

    dut._log.info("Enable disabled test passed") 

    await FallingEdge(dut.clk) 

    dut.enable.value = 1
    dut.clear_acc.value = 1

    await RisingEdge(dut.clk) 
    await ReadOnly() 

    assert dut.acc_out.value.to_signed() == 0
    assert dut.a_out.value.to_signed() == -5
    assert dut.b_out.value.to_signed() == -4 

    dut._log.info("Clear test passed") 
 
    # Maximum positive operands
    await FallingEdge(dut.clk)

    dut.clear_acc.value = 0
    dut.enable.value = 1
    dut.a_in.value = 127
    dut.b_in.value = 127

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert dut.acc_out.value.to_signed() == 16129

    dut._log.info("Maximum positive operands passed")


    # Minimum negative operands
    await FallingEdge(dut.clk)

    dut.a_in.value = -128
    dut.b_in.value = -128

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert dut.product.value.to_signed() == 16384
    assert dut.acc_out.value.to_signed() == 32513

    dut._log.info("Minimum negative operands passed")


    #  Maximum negative product
    await FallingEdge(dut.clk)

    dut.a_in.value = -128
    dut.b_in.value = 127

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert dut.product.value.to_signed() == -16256
    assert dut.acc_out.value.to_signed() == 16257

    dut._log.info("Maximum negative product passed")


    # Reset during operation
    await FallingEdge(dut.clk)

    dut.reset.value = 1

    await RisingEdge(dut.clk)
    await ReadOnly()

    assert dut.acc_out.value.to_signed() == 0
    assert dut.a_out.value.to_signed() == 0
    assert dut.b_out.value.to_signed() == 0

    dut._log.info("Mid-operation reset passed")


    #Randomized verification
    rng = random.Random(42)

    expected_acc = 0
    expected_a = 0
    expected_b = 0

    for i in range(10000):

        await FallingEdge(dut.clk)

        a = rng.randint(-128, 127)
        b = rng.randint(-128, 127)

        enable = rng.randint(0, 1)
        clear_acc = rng.random() < 0.05
        reset = rng.random() < 0.01

        dut.reset.value = int(reset)
        dut.enable.value = enable
        dut.clear_acc.value = int(clear_acc)

        dut.a_in.value = a
        dut.b_in.value = b

        # Golden reference model
        if reset:
            expected_acc = 0
            expected_a = 0
            expected_b = 0

        elif enable and clear_acc:
            expected_acc = 0

        elif enable:
            expected_a = a
            expected_b = b
            expected_acc += a * b

        await RisingEdge(dut.clk)
        await ReadOnly()

        # Compare RTL against reference model
        assert dut.acc_out.value.to_signed() == expected_acc, (
            f"Cycle {i}: Expected ACC={expected_acc}, "
            f"Got {dut.acc_out.value.to_signed()}"
        )

        assert dut.a_out.value.to_signed() == expected_a, (
            f"A forwarding failed at cycle {i}"
        )

        assert dut.b_out.value.to_signed() == expected_b, (
            f"B forwarding failed at cycle {i}"
        )

        assert dut.product.value.to_signed() == a * b, (
            f"Multiplication failed at cycle {i}"
        )

    dut._log.info("10,000 randomized cycles passed")
    dut._log.info("ALL PE TESTS PASSED")
    















    



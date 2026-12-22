import cocotb 
from cocotb.clock import Clock 
from cocotb.triggers import RisingEdge, ReadOnly, FallingEdge 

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








    



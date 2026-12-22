SIM = verilator 
TOPLEVEL_LANG = verilog 

VERILOG_SOURCES = ../rtl/processing_element.sv 

COCOTB_TOPLEVEL = processing_element 
COCOTB_TEST_MODULES = test_processing_element  

SIM_BUILD = $(HOME)/tpu_sim_build

EXTRA_ARGS += --trace --trace-structs

include $(shell cocotb-config --makefiles)/Makefile.sim
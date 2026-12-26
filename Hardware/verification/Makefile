SIM = verilator
TOPLEVEL_LANG = verilog

# defualt module and size
DUT ?= processing_element
SIZE ?= 2

# separate build directories stopping from reusing same compliation for different sizes
SIM_BUILD = $(HOME)/tpu_sim_build/$(DUT)_$(SIZE)

# processing element verification
ifeq ($(DUT),processing_element)

    VERILOG_SOURCES = ../rtl/processing_element.sv

    COCOTB_TOPLEVEL = processing_element
    COCOTB_TEST_MODULES = test_processing_element

endif

# Systolic array verification
ifeq ($(DUT),systolic_array)

    VERILOG_SOURCES = ../rtl/processing_element.sv
    VERILOG_SOURCES += ../rtl/systolic_array.sv

    COCOTB_TOPLEVEL = systolic_array
    COCOTB_TEST_MODULES = test_systolic_array

    COMPILE_ARGS += -GSIZE=$(SIZE)

endif 

# Input skew verification
ifeq ($(DUT),input_skew)

    VERILOG_SOURCES = ../rtl/input_skew.sv

    COCOTB_TOPLEVEL = input_skew
    COCOTB_TEST_MODULES = test_input_skew

    COMPILE_ARGS += -GSIZE=$(SIZE)

endif 


# integrated matrix multiplier verification
ifeq ($(DUT),matrix_multiplier)

    VERILOG_SOURCES = ../rtl/processing_element.sv
    VERILOG_SOURCES += ../rtl/systolic_array.sv
    VERILOG_SOURCES += ../rtl/input_skew.sv
    VERILOG_SOURCES += ../rtl/matrix_multiplier.sv

    COCOTB_TOPLEVEL = matrix_multiplier
    COCOTB_TEST_MODULES = test_matrix_multiplier

    COMPILE_ARGS += -GSIZE=$(SIZE)

endif

# Waveform generation
EXTRA_ARGS += --trace --trace-structs

include $(shell cocotb-config --makefiles)/Makefile.sim
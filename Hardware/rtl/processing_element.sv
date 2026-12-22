module processing_element #(parameter int DATA_WIDTH = 8, parameter int ACC_WIDTH = 32)(clk, reset, enable, clear_acc, a_in, b_in, a_out, b_out, acc_out); 

    input logic clk, reset, enable, clear_acc;
    input logic signed [DATA_WIDTH - 1: 0] a_in, b_in;

    output logic signed [DATA]



endmodule
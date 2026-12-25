module matrix_multiplier #(parameter int SIZE = 8, DATA_WIDTH = 8, ACC_WIDTH = 32)
                          (clk, reset, enable, clear_acc, a_in, b_in, acc_out);

    input logic clk, reset, enable, clear_acc;

    input logic signed [DATA_WIDTH-1:0] a_in [0:SIZE-1];
    input logic signed [DATA_WIDTH-1:0] b_in [0:SIZE-1];

    output wire signed [ACC_WIDTH-1:0] acc_out [0:SIZE-1][0:SIZE-1];

    //internal connections
    wire signed [DATA_WIDTH-1:0] a_skewed [0:SIZE-1];
    wire signed [DATA_WIDTH-1:0] b_skewed [0:SIZE-1];   

    input_skew #(.SIZE(SIZE), .DATA_WIDTH(DATA_WIDTH)) skew_a (
        .clk(clk),
        .reset(reset),
        .enable(enable && !clear_acc),
        .data_in(a_in),
        .data_out(a_skewed) 
    ); 

    input_skew #(.SIZE(SIZE), .DATA_WIDTH(DATA_WIDTH)) skew_b( 
        .clk(clk),
        .reset(reset),
        .enable(enable && !clear_acc),
        .data_in(b_in),
        .data_out(b_skewed)

    );

    // module systolic_array #(parameter int SIZE = 8, DATA_WIDTH = 8, ACC_WIDTH = 32)
    //                   (clk, reset, enable, clear_acc, a_in, b_in, acc_out); 

    systolic_array #(.SIZE(SIZE), .DATA_WIDTH(DATA_WIDTH), .ACC_WIDTH(ACC_WIDTH)) arr( 
        .clk(clk), 
        .reset(reset), 
        .enable(enable), 
        .clear_acc(clear_acc), 
        .a_in(a_skewed),
        .b_in(b_skewed),
        .acc_out(acc_out)

    );
endmodule

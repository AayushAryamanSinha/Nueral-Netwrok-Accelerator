module systolic_array #(parameter int SIZE = 8, DATA_WIDTH = 8, ACC_WIDTH = 32)
                       (clk, reset, enable, clear_acc, a_in, b_in, acc_out); 

    //control signals
    input logic clk, reset, enable, clear_acc;   

    //external input values for matrix multiplication
    input logic signed [DATA_WIDTH-1:0] a_in [0:SIZE-1];
    input logic signed [DATA_WIDTH-1:0] b_in [0:SIZE-1];

    //accumulator output for each PE
    output wire signed [ACC_WIDTH-1:0] acc_out [0:SIZE-1][0:SIZE-1]; 

    //internal wires connecting each PE
    wire signed [DATA_WIDTH-1:0] a_wire [0:SIZE-1][0:SIZE];
    wire signed [DATA_WIDTH-1:0] b_wire [0:SIZE][0:SIZE-1];

    genvar row, col, i;

    generate

        //connecting external inputs to first row and column
        for(i = 0; i < SIZE; i = i + 1) begin : gen_inputs

            assign a_wire[i][0] = a_in[i];
            assign b_wire[0][i] = b_in[i];

        end

        //generating SIZE x SIZE processing elements
        for(row = 0; row < SIZE; row = row + 1) begin : gen_row

            for(col = 0; col < SIZE; col = col + 1) begin : gen_col

                processing_element #(.DATA_WIDTH(DATA_WIDTH), .ACC_WIDTH(ACC_WIDTH)) pe (
                                    .clk(clk), .reset(reset), .enable(enable), .clear_acc(clear_acc),
                                    .a_in(a_wire[row][col]), .b_in(b_wire[row][col]),
                                    .a_out(a_wire[row][col+1]), .b_out(b_wire[row+1][col]),
                                    .acc_out(acc_out[row][col]));

            end

        end

    endgenerate

endmodule

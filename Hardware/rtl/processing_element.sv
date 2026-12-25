module processing_element #(parameter int DATA_WIDTH = 8, parameter int ACC_WIDTH = 32)(clk, reset, enable, clear_acc, a_in, b_in, a_out, b_out, acc_out); 

    //intputs
    input logic clk, reset, enable, clear_acc;

    //input a and b value for matrix multiplication
    input logic signed [DATA_WIDTH - 1:0] a_in, b_in;

    //sending same as input values in the next clock cycle
    output logic signed [DATA_WIDTH - 1:0] a_out, b_out;

    // Acc_new = Acc_old + (a_in*b_in)
    output logic signed [ACC_WIDTH - 1:0] acc_out;  

    logic signed [(2*DATA_WIDTH ) -1:0] product; 
    logic signed [ACC_WIDTH - 1:0] product_ext;

    assign product = a_in * b_in;  

    //sign extension
    assign product_ext = {{(ACC_WIDTH-2*DATA_WIDTH){product[2*DATA_WIDTH-1]}}, product};

    always @(posedge clk) begin 
        if(reset) begin
            a_out <= '0; 
            b_out <= '0;  
            acc_out <= '0;
        end
        else if (clear_acc & enable)begin 
            acc_out <= '0; 
        end 
        else if (enable)begin
            a_out <= a_in; 
            b_out <= b_in; 
            acc_out <= acc_out + product_ext; 
        end 

    end
endmodule 

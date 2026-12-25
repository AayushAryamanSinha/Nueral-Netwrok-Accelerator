module input_skew #(parameter int SIZE = 8, parameter int DATA_WIDTH = 8)
                   (clk, reset, enable, data_in, data_out); 

    input logic clk, reset, enable; 

    input logic signed [DATA_WIDTH - 1:0] data_in [0:SIZE - 1];

    output wire signed [DATA_WIDTH - 1:0] data_out [0:SIZE - 1]; 

    //no delay for the first input
    assign data_out[0] = data_in[0];

    genvar i; 

    generate
        
        for(i = 1; i < SIZE; i = i + 1) begin : gen_delay

            //i registers each DATA_WIDTH bits wide
            logic signed [DATA_WIDTH - 1:0] shift_reg [0:i - 1];

            always @(posedge clk) begin 

                if(reset) begin 
            
                    for(int j = 0; j < i; j = j + 1) begin 
                
                        shift_reg[j] <= '0; 

                    end 

                end 

                else if(enable) begin  

                    shift_reg[0] <= data_in[i];

                    for(int j = 1; j < i; j = j + 1) begin 

                        shift_reg[j] <= shift_reg[j-1]; 

                    end

                end

            end
        
            assign data_out[i] = shift_reg[i-1];

        end

    endgenerate

endmodule 

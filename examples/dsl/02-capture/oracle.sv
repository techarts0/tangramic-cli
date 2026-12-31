`timescale 1ns/1ns
module tb;
reg clk=0,rst=1,d=1;wire q; demo_capture dut(.*);
always #2 clk=~clk;
task sample(input reg ee);begin @(posedge clk);#1;$display("OBS %b",q);if(q!==ee)$fatal(1,"mismatch");end endtask
initial begin sample(0);@(negedge clk);rst=0;sample(1);@(negedge clk);d=0;sample(0);$finish;end
endmodule

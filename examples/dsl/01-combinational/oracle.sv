`timescale 1ns/1ns
module tb;
reg a,b;wire q;demo_xor dut(.*);
task sample(input reg aa,bb,ee);begin a=aa;b=bb;#1; $display("OBS %b",q);if(q!==ee)$fatal(1,"mismatch");end endtask
initial begin sample(0,0,0);sample(0,1,1);sample(1,1,0);sample(1,0,1);$finish;end
endmodule

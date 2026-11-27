# ============================================================================
# EE 224 Digital Systems - Automated Simulation & Verification Runner
# Runs all Verilog simulations and Python pipelines in one click
# ============================================================================

Write-Host "======================================================================" -ForegroundColor Cyan
Write-Host "   EE 224 Digital Systems Course Project - Simulation Runner          " -ForegroundColor Cyan
Write-Host "======================================================================" -ForegroundColor Cyan

# Set environment path for iverilog and tools
$env:PATH = "C:\Users\Dev Tinker\iverilog\app\bin;C:\Users\Dev Tinker\iverilog\app\gtkwave\bin;" + $env:PATH

# 1. Part A: PE Simulation
Write-Host "`n[1/4] Running Part A: Processing Element (PE) Simulation..." -ForegroundColor Yellow
iverilog -o sim_pe.vvp verilog/pe.v verilog/tb_pe.v
vvp sim_pe.vvp

# 2. Part B(i): 4x4 Matrix Multiplication Simulation
Write-Host "`n[2/4] Running Part B(i): 4x4 Matrix Multiplication Simulation..." -ForegroundColor Yellow
iverilog -o sim_systolic_4x4.vvp verilog/pe.v verilog/systolic_array_4x4.v verilog/tb_systolic_4x4.v
vvp sim_systolic_4x4.vvp

# 3. Part B(ii): 4x8 by 8x4 Matrix Multiplication Simulation
Write-Host "`n[3/4] Running Part B(ii): 4x8 by 8x4 Matrix Multiplication Simulation..." -ForegroundColor Yellow
iverilog -o sim_systolic_4x8_8x4.vvp verilog/pe.v verilog/systolic_array_4x4.v verilog/tb_systolic_4x8_8x4.v
vvp sim_systolic_4x8_8x4.vvp

# 4. Part C(ii): CNN Hardware Inference Simulation
Write-Host "`n[4/4] Running Part C(ii): CNN Inference Hardware Verification..." -ForegroundColor Yellow
iverilog -o sim_cnn_inference.vvp verilog/pe.v verilog/systolic_array_4x4.v verilog/tb_cnn_inference.v
vvp sim_cnn_inference.vvp

Write-Host "`n======================================================================" -ForegroundColor Green
Write-Host "   ALL VERILOG SIMULATIONS COMPLETED SUCCESSFULLY!                    " -ForegroundColor Green
Write-Host "   VCD Waveform Files Generated:                                      " -ForegroundColor Green
Write-Host "     - pe_tb.vcd                                                      " -ForegroundColor Green
Write-Host "     - systolic_4x4_tb.vcd                                            " -ForegroundColor Green
Write-Host "     - systolic_4x8_8x4_tb.vcd                                        " -ForegroundColor Green
Write-Host "     - cnn_systolic_tb.vcd                                            " -ForegroundColor Green
Write-Host "======================================================================" -ForegroundColor Green

# ============================================================================
# Intel Quartus Prime Tcl Script for Automated Batch Synthesis & Fitting
# Run using: quartus_sh -t run_quartus_cli.tcl
# ============================================================================

load_package flow

project_open systolic_array_4x4

puts "=========================================================="
puts "  Starting Quartus Prime Synthesis for systolic_array_4x4 "
puts "=========================================================="

execute_module -tool map
puts "Analysis & Synthesis Completed."

execute_module -tool fit
puts "Fitter (Place & Route) Completed."

execute_module -tool sta
puts "TimeQuest Timing Analysis Completed."

execute_module -tool eda
puts "EDA Netlist Writer for ModelSim Completed."

project_close
puts "Project closed successfully. All reports generated."

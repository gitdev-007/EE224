# ============================================================================
# Synopsys Design Constraints (SDC) for TimeQuest Timing Analyzer
# Clock Period: 10.000 ns (100 MHz target operating frequency)
# ============================================================================

create_clock -name clk -period 10.000 [get_ports clk]

# Clock Uncertainty
derive_clock_uncertainty

# Input / Output Delays (2.0 ns budget for board routing)
set_input_delay -clock clk -max 2.0 [all_inputs]
set_input_delay -clock clk -min 0.5 [all_inputs]
set_output_delay -clock clk -max 2.0 [all_outputs]
set_output_delay -clock clk -min 0.5 [all_outputs]

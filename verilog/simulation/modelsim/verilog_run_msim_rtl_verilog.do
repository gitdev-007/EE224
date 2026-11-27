transcript on
if {[file exists rtl_work]} {
	vdel -lib rtl_work -all
}
vlib rtl_work
vmap work rtl_work

vlog -vlog01compat -work work +incdir+C:/Users/Dev\ Tinker/Desktop/EE224/verilog {C:/Users/Dev Tinker/Desktop/EE224/verilog/systolic_array_4x4.v}
vlog -vlog01compat -work work +incdir+C:/Users/Dev\ Tinker/Desktop/EE224/verilog {C:/Users/Dev Tinker/Desktop/EE224/verilog/pe.v}

vlog -vlog01compat -work work +incdir+C:/Users/Dev\ Tinker/Desktop/EE224/verilog {C:/Users/Dev Tinker/Desktop/EE224/verilog/tb_cnn_inference.v}

vsim -t 1ps -L altera_ver -L lpm_ver -L sgate_ver -L altera_mf_ver -L altera_lnsim_ver -L fiftyfivenm_ver -L rtl_work -L work -voptargs="+acc"  tb_cnn_inference

add wave *
view structure
view signals
run -all

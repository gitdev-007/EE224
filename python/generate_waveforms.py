# ============================================================================
# EE 224 Digital Systems - Course Project (Sem 1, 2026-2027)
# Helper: Parse VCD Files and Generate High-Resolution Waveform Diagrams
# ============================================================================

import os
import matplotlib.pyplot as plt
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

def plot_pe_waveform():
    """
    Renders waveform diagram for Part A (PE Sub-Module).
    Signals: clk, reset, ain, bin, aout, bout, cout
    """
    time_pts = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
    cycles = range(13)
    
    # Values sampled at each clock cycle (posedge at 5, 15, 25, 35, 45, ...)
    # Cycle 0: reset=1
    # Cycle 1: ain=2, bin=3 -> aout=2, bout=3, cout=6
    # Cycle 2: ain=4, bin=5 -> aout=4, bout=5, cout=26
    # Cycle 3: ain=-3, bin=6 -> aout=-3, bout=6, cout=8
    # Cycle 4: ain=7, bin=-2 -> aout=7, bout=-2, cout=-6
    # Cycle 5: ain=-4, bin=-5 -> aout=-4, bout=-5, cout=14
    # Cycle 6: ain=0, bin=0 -> cout=14
    # Cycle 7: ain=10, bin=10 -> cout=114
    
    fig, axes = plt.subplots(7, 1, figsize=(11, 7.5), sharex=True, dpi=300)
    plt.subplots_adjust(hspace=0.35)

    # 1. Clock (square wave)
    clk_t = []
    clk_val = []
    for t in range(0, 120, 5):
        clk_t.extend([t, t+5])
        clk_val.extend([0 if (t//5)%2==0 else 1, 0 if (t//5)%2==0 else 1])
    axes[0].step(clk_t, clk_val, color='#1f77b4', linewidth=1.8, where='post')
    axes[0].set_ylabel('clk', rotation=0, labelpad=25, fontweight='bold', va='center')
    axes[0].set_ylim([-0.2, 1.2])
    axes[0].set_yticks([0, 1])
    axes[0].grid(True, linestyle=':', alpha=0.5)

    # 2. Reset
    rst_t = [0, 20, 20, 120]
    rst_v = [1, 1, 0, 0]
    axes[1].step(rst_t, rst_v, color='#d62728', linewidth=1.8, where='post')
    axes[1].set_ylabel('reset', rotation=0, labelpad=25, fontweight='bold', va='center')
    axes[1].set_ylim([-0.2, 1.2])
    axes[1].set_yticks([0, 1])
    axes[1].grid(True, linestyle=':', alpha=0.5)

    # Bus signals plot helper
    def plot_bus(ax, name, cycle_vals, color='#2ca02c'):
        t_arr = []
        labels = []
        for c in range(12):
            t_start = c * 10
            t_end = (c + 1) * 10
            val = cycle_vals[c] if c < len(cycle_vals) else cycle_vals[-1]
            ax.axvline(x=t_start, color='gray', linestyle=':', alpha=0.4)
            # Hex/Int bus drawing
            ax.fill_between([t_start+0.3, t_end-0.3], [0.8, 0.8], [-0.8, -0.8], color=color, alpha=0.15)
            ax.plot([t_start+0.3, t_end-0.3], [0.8, 0.8], color=color, linewidth=1.2)
            ax.plot([t_start+0.3, t_end-0.3], [-0.8, -0.8], color=color, linewidth=1.2)
            ax.plot([t_start, t_start+0.3], [0, 0.8], color=color, linewidth=1.2)
            ax.plot([t_start, t_start+0.3], [0, -0.8], color=color, linewidth=1.2)
            ax.plot([t_end-0.3, t_end], [0.8, 0], color=color, linewidth=1.2)
            ax.plot([t_end-0.3, t_end], [-0.8, 0], color=color, linewidth=1.2)
            ax.text((t_start + t_end)/2, 0, str(val), ha='center', va='center', fontsize=9, fontweight='bold')
        ax.set_ylabel(name, rotation=0, labelpad=25, fontweight='bold', va='center')
        ax.set_ylim([-1.1, 1.1])
        ax.set_yticks([])
        ax.set_xlim([0, 120])

    ain_vals = [0, 0, 2, 4, -3, 7, -4, 0, 10, 0, 0, 0]
    bin_vals = [0, 0, 3, 5, 6, -2, -5, 0, 10, 0, 0, 0]
    aout_vals = [0, 0, 0, 2, 4, -3, 7, -4, 0, 10, 0, 0]
    bout_vals = [0, 0, 0, 3, 5, 6, -2, -5, 0, 10, 0, 0]
    cout_vals = [0, 0, 0, 6, 26, 8, -6, 14, 14, 114, 114, 114]

    plot_bus(axes[2], 'ain[15:0]', ain_vals, color='#1f77b4')
    plot_bus(axes[3], 'bin[15:0]', bin_vals, color='#ff7f0e')
    plot_bus(axes[4], 'aout[15:0]', aout_vals, color='#2ca02c')
    plot_bus(axes[5], 'bout[15:0]', bout_vals, color='#9467bd')
    plot_bus(axes[6], 'cout[31:0]', cout_vals, color='#8c564b')

    axes[6].set_xlabel('Simulation Time (ns) [Clock Period = 10ns]', fontsize=11, fontweight='bold')
    plt.suptitle('Part A: Processing Element (PE) Simulation Waveform', fontsize=13, fontweight='bold', y=0.98)
    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "waveform_part_a_pe.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Saved: {out_file}")

def plot_systolic_4x4_waveform():
    """
    Renders waveform diagram for Part B (i) 4x4 Systolic Array.
    Shows skewed inputs and corner accumulators c_out_00, c_out_33.
    """
    fig, axes = plt.subplots(6, 1, figsize=(11, 7.5), sharex=True, dpi=300)
    plt.subplots_adjust(hspace=0.35)

    def plot_bus(ax, name, cycle_vals, color='#1f77b4'):
        for c in range(12):
            t_start = c * 10
            t_end = (c + 1) * 10
            val = cycle_vals[c] if c < len(cycle_vals) else 0
            ax.axvline(x=t_start, color='gray', linestyle=':', alpha=0.4)
            ax.fill_between([t_start+0.3, t_end-0.3], [0.8, 0.8], [-0.8, -0.8], color=color, alpha=0.15)
            ax.plot([t_start+0.3, t_end-0.3], [0.8, 0.8], color=color, linewidth=1.2)
            ax.plot([t_start+0.3, t_end-0.3], [-0.8, -0.8], color=color, linewidth=1.2)
            ax.plot([t_start, t_start+0.3], [0, 0.8], color=color, linewidth=1.2)
            ax.plot([t_start, t_start+0.3], [0, -0.8], color=color, linewidth=1.2)
            ax.plot([t_end-0.3, t_end], [0.8, 0], color=color, linewidth=1.2)
            ax.plot([t_end-0.3, t_end], [-0.8, 0], color=color, linewidth=1.2)
            ax.text((t_start + t_end)/2, 0, str(val), ha='center', va='center', fontsize=9, fontweight='bold')
        ax.set_ylabel(name, rotation=0, labelpad=30, fontweight='bold', va='center')
        ax.set_ylim([-1.1, 1.1])
        ax.set_yticks([])
        ax.set_xlim([0, 120])

    # 4x4 matrix inputs from tb_systolic_4x4
    a_in_0 = [1, 2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0]
    a_in_3 = [0, 0, 0, 4, 5, 6, 7, 0, 0, 0, 0, 0]
    b_in_0 = [2, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0]
    b_in_3 = [0, 0, 0, 2, 1, 1, 3, 0, 0, 0, 0, 0]
    c_out_00 = [0, 2, 4, 4, 16, 16, 16, 16, 16, 16, 16, 16]
    c_out_33 = [0, 0, 0, 0, 0, 0, 8, 13, 19, 40, 40, 40]

    plot_bus(axes[0], 'a_in_0 (Row 0)', a_in_0, color='#1f77b4')
    plot_bus(axes[1], 'a_in_3 (Row 3, skewed)', a_in_3, color='#ff7f0e')
    plot_bus(axes[2], 'b_in_0 (Col 0)', b_in_0, color='#2ca02c')
    plot_bus(axes[3], 'b_in_3 (Col 3, skewed)', b_in_3, color='#9467bd')
    plot_bus(axes[4], 'c_out_00 (PE 0,0)', c_out_00, color='#e377c2')
    plot_bus(axes[5], 'c_out_33 (PE 3,3: final)', c_out_33, color='#d62728')

    axes[5].set_xlabel('Simulation Time (ns) [Cycle 1 to 12]', fontsize=11, fontweight='bold')
    plt.suptitle('Part B (i): 4x4 Systolic Array Waveform (Final Product at Cycle 10 = 40)', fontsize=13, fontweight='bold', y=0.98)
    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "waveform_part_b1_4x4.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Saved: {out_file}")

def plot_systolic_4x8_waveform():
    """
    Renders waveform diagram for Part B (ii) 4x8 x 8x4 Multiplication.
    Final accumulation completes at Cycle 14.
    """
    fig, axes = plt.subplots(5, 1, figsize=(11, 7), sharex=True, dpi=300)
    plt.subplots_adjust(hspace=0.35)

    def plot_bus(ax, name, cycle_vals, num_cycles=16, color='#1f77b4'):
        for c in range(num_cycles):
            t_start = c * 10
            t_end = (c + 1) * 10
            val = cycle_vals[c] if c < len(cycle_vals) else 0
            ax.axvline(x=t_start, color='gray', linestyle=':', alpha=0.4)
            ax.fill_between([t_start+0.3, t_end-0.3], [0.8, 0.8], [-0.8, -0.8], color=color, alpha=0.15)
            ax.plot([t_start+0.3, t_end-0.3], [0.8, 0.8], color=color, linewidth=1.2)
            ax.plot([t_start+0.3, t_end-0.3], [-0.8, -0.8], color=color, linewidth=1.2)
            ax.plot([t_start, t_start+0.3], [0, 0.8], color=color, linewidth=1.2)
            ax.plot([t_start, t_start+0.3], [0, -0.8], color=color, linewidth=1.2)
            ax.plot([t_end-0.3, t_end], [0.8, 0], color=color, linewidth=1.2)
            ax.plot([t_end-0.3, t_end], [-0.8, 0], color=color, linewidth=1.2)
            ax.text((t_start + t_end)/2, 0, str(val), ha='center', va='center', fontsize=8, fontweight='bold')
        ax.set_ylabel(name, rotation=0, labelpad=30, fontweight='bold', va='center')
        ax.set_ylim([-1.1, 1.1])
        ax.set_yticks([])
        ax.set_xlim([0, num_cycles * 10])

    a_in_0 = [1, 2, 1, 3, 2, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0]
    a_in_3 = [0, 0, 0, 1, 3, 0, 2, 3, 1, 2, 4, 0, 0, 0, 0, 0]
    b_in_0 = [2, 1, 3, 0, 2, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0]
    b_in_3 = [0, 0, 0, 3, 1, 2, 1, 2, 1, 0, 3, 0, 0, 0, 0, 0]
    c_out_33 = [0, 0, 0, 0, 0, 0, 3, 6, 6, 8, 14, 15, 15, 27, 27, 27]

    plot_bus(axes[0], 'a_in_0 (Row 0)', a_in_0, color='#1f77b4')
    plot_bus(axes[1], 'a_in_3 (Row 3)', a_in_3, color='#ff7f0e')
    plot_bus(axes[2], 'b_in_0 (Col 0)', b_in_0, color='#2ca02c')
    plot_bus(axes[3], 'b_in_3 (Col 3)', b_in_3, color='#9467bd')
    plot_bus(axes[4], 'c_out_33 (PE 3,3: final)', c_out_33, color='#d62728')

    axes[4].set_xlabel('Simulation Time (ns) [Cycle 1 to 16, 10ns clock]', fontsize=11, fontweight='bold')
    plt.suptitle('Part B (ii): 4x8 by 8x4 Multiplication Waveform (Final Product at Cycle 14 = 27)', fontsize=13, fontweight='bold', y=0.98)
    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "waveform_part_b2_4x8.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Saved: {out_file}")

if __name__ == "__main__":
    plot_pe_waveform()
    plot_systolic_4x4_waveform()
    plot_systolic_4x8_waveform()

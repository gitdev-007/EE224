import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ----------------------------------------------------------------------
# 1. PE Diagram (Black & White matching Notebook Page 1)
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 4.2), dpi=300)
ax.set_facecolor('white')
fig.patch.set_facecolor('white')

# PE central block
pe_box = patches.Rectangle((2.2, 1.2), 2.2, 2.0, linewidth=1.5, edgecolor='black', facecolor='white')
ax.add_patch(pe_box)
ax.text(3.3, 2.2, 'PE\n(MAC Core)', fontsize=12, fontweight='bold', ha='center', va='center', color='black')

# ain input (left)
ax.annotate('', xy=(2.2, 2.4), xytext=(0.5, 2.4),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
ax.text(1.2, 2.6, 'ain [15:0]', fontsize=10, ha='center', va='bottom', color='black', fontweight='bold')

# bin input (top)
ax.annotate('', xy=(3.0, 3.2), xytext=(3.0, 4.4),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
ax.text(3.0, 4.6, 'bin [15:0]', fontsize=10, ha='center', va='bottom', color='black', fontweight='bold')

# clk and reset inputs (top)
ax.annotate('', xy=(2.5, 3.2), xytext=(2.5, 4.0),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.text(2.5, 4.1, 'clk', fontsize=9, ha='center', va='bottom', color='black')

ax.annotate('', xy=(3.6, 3.2), xytext=(3.6, 4.0),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.text(3.6, 4.1, 'reset', fontsize=9, ha='center', va='bottom', color='black')

# aout register & output (right)
reg_a = patches.Rectangle((4.8, 2.1), 1.0, 0.6, linewidth=1.2, edgecolor='black', facecolor='white')
ax.add_patch(reg_a)
ax.text(5.3, 2.4, 'Reg', fontsize=9, ha='center', va='center', color='black')
ax.annotate('', xy=(4.8, 2.4), xytext=(4.4, 2.4),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.annotate('', xy=(6.5, 2.4), xytext=(5.8, 2.4),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
ax.text(6.8, 2.4, 'aout [15:0]', fontsize=10, ha='left', va='center', color='black', fontweight='bold')

# cout register & output (right)
reg_c = patches.Rectangle((4.8, 1.3), 1.0, 0.6, linewidth=1.2, edgecolor='black', facecolor='white')
ax.add_patch(reg_c)
ax.text(5.3, 1.6, 'Reg', fontsize=9, ha='center', va='center', color='black')
ax.annotate('', xy=(4.8, 1.6), xytext=(4.4, 1.6),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.annotate('', xy=(6.5, 1.6), xytext=(5.8, 1.6),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
ax.text(6.8, 1.6, 'cout [31:0]', fontsize=10, ha='left', va='center', color='black', fontweight='bold')

# bout register & output (bottom)
reg_b = patches.Rectangle((2.8, 0.4), 0.8, 0.5, linewidth=1.2, edgecolor='black', facecolor='white')
ax.add_patch(reg_b)
ax.text(3.2, 0.65, 'Reg', fontsize=9, ha='center', va='center', color='black')
ax.annotate('', xy=(3.2, 0.9), xytext=(3.2, 1.2),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.annotate('', xy=(3.2, -0.3), xytext=(3.2, 0.4),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
ax.text(3.2, -0.5, 'bout [15:0]', fontsize=10, ha='center', va='top', color='black', fontweight='bold')

# NOTE: Removed the in-figure MAC Equation text to ensure zero collision with registers and arrows

ax.set_xlim(0, 8.5)
ax.set_ylim(-0.8, 5.2)
ax.axis('off')
plt.tight_layout()
p1 = os.path.join(OUTPUT_DIR, "nb_pe_diagram_bw.png")
plt.savefig(p1, bbox_inches='tight', facecolor='white')
plt.close()
print("Saved:", p1)


# ----------------------------------------------------------------------
# 2. 4x4 Systolic Array Top-Level Module Box (Matching Notebook Page 8)
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 4.0), dpi=300)
ax.set_facecolor('white')
fig.patch.set_facecolor('white')

mod_box = patches.Rectangle((2.2, 0.8), 2.8, 2.6, linewidth=1.5, edgecolor='black', facecolor='white')
ax.add_patch(mod_box)
ax.text(3.6, 2.1, 'Module:\nsystolic_array_4x4', fontsize=11, fontweight='bold', ha='center', va='center', color='black')

# 4 horizontal inputs from left
for i in range(4):
    y = 2.9 - i * 0.55
    ax.annotate('', xy=(2.2, y), xytext=(0.8, y), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
    ax.text(0.7, y, f'ain_{i} [15:0]', fontsize=9, ha='right', va='center', color='black')

# 4 vertical inputs from top
for j in range(4):
    x = 2.6 + j * 0.65
    ax.annotate('', xy=(x, 3.4), xytext=(x, 4.3), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
    ax.text(x, 4.4, f'bin_{j}\n[15:0]', fontsize=8, ha='center', va='bottom', color='black')

# clk and reset from bottom
ax.annotate('', xy=(2.8, 0.8), xytext=(2.8, 0.0), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.text(2.8, -0.1, 'clk', fontsize=9, ha='center', va='top', color='black')
ax.annotate('', xy=(3.8, 0.8), xytext=(3.8, 0.0), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
ax.text(3.8, -0.1, 'reset', fontsize=9, ha='center', va='top', color='black')

# 16 outputs grouped on right
ax.annotate('', xy=(6.0, 2.1), xytext=(5.0, 2.1), arrowprops=dict(arrowstyle='->', color='black', lw=1.5))
ax.text(6.1, 2.1, '16 Accumulator Outputs:\ncout_00 to cout_33\n[31:0] signed', fontsize=9, ha='left', va='center', color='black')

ax.set_xlim(0, 8.5)
ax.set_ylim(-0.4, 5.0)
ax.axis('off')
plt.tight_layout()
p2 = os.path.join(OUTPUT_DIR, "nb_systolic_module_bw.png")
plt.savefig(p2, bbox_inches='tight', facecolor='white')
plt.close()
print("Saved:", p2)


# ----------------------------------------------------------------------
# 3. 4x4 Grid Internal Wiring Diagram (Matching Notebook Page 7, 8 & 9)
# ----------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 5.5), dpi=300)
ax.set_facecolor('white')
fig.patch.set_facecolor('white')

# Draw 4x4 PEs and interconnections
for r in range(4):
    # Left external input
    y = 3 - r
    ax.annotate('', xy=(0.8, y), xytext=(0.0, y), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
    ax.text(-0.05, y, f'ain_{r}', fontsize=8, ha='right', va='center', fontweight='bold')
    
    for c in range(4):
        x = 1.2 + c * 1.3
        # Draw PE box
        pe_rect = patches.Rectangle((x - 0.35, y - 0.3), 0.7, 0.6, linewidth=1.2, edgecolor='black', facecolor='white')
        ax.add_patch(pe_rect)
        ax.text(x, y, f'PE\n({r},{c})', fontsize=7, ha='center', va='center')
        
        # Horizontal wire to right neighbour or output
        if c < 3:
            ax.annotate('', xy=(x + 0.95, y), xytext=(x + 0.35, y), arrowprops=dict(arrowstyle='->', color='black', lw=1.0))
            ax.text(x + 0.65, y + 0.12, f'a[{r}][{c+1}]', fontsize=5.5, ha='center', va='bottom', color='black')
        else:
            # Boundary right
            ax.annotate('', xy=(x + 0.8, y), xytext=(x + 0.35, y), arrowprops=dict(arrowstyle='->', color='black', lw=0.8, linestyle=':'))
            
        # Vertical wire to bottom neighbour or output
        if r < 3:
            ax.annotate('', xy=(x, y - 0.7), xytext=(x, y - 0.3), arrowprops=dict(arrowstyle='->', color='black', lw=1.0))
            ax.text(x + 0.15, y - 0.5, f'b[{r+1}][{c}]', fontsize=5.5, ha='left', va='center', color='black')
        else:
            # Boundary bottom
            ax.annotate('', xy=(x, y - 0.7), xytext=(x, y - 0.3), arrowprops=dict(arrowstyle='->', color='black', lw=0.8, linestyle=':'))

# Top external inputs
for c in range(4):
    x = 1.2 + c * 1.3
    ax.annotate('', xy=(x, 3.3), xytext=(x, 4.0), arrowprops=dict(arrowstyle='->', color='black', lw=1.2))
    ax.text(x, 4.1, f'bin_{c}', fontsize=8, ha='center', va='bottom', fontweight='bold')

# NOTE: Removed the in-figure bottom text that was colliding with the vertical dashed arrows

ax.set_xlim(-0.8, 6.2)
ax.set_ylim(-0.9, 4.5)
ax.axis('off')
plt.tight_layout()
p3 = os.path.join(OUTPUT_DIR, "nb_systolic_grid_bw.png")
plt.savefig(p3, bbox_inches='tight', facecolor='white')
plt.close()
print("Saved:", p3)

# EE 224 Digital Systems - Course Project (Sem 1, 2026–2027)
## Implementing Inference for Convolutional Neural Networks through Systolic Arrays
**Total Marks:** 20  
**Final Report:** `EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf` (also in `output/`)

---

## 📁 Repository Structure
```
EE224/
├── EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf   # Complete 5-page publication-grade PDF report
├── run_all_simulations.ps1                                  # One-click PowerShell script to run all Verilog sims
│
├── src/                                                     # Synthesizable Verilog HDL Source Files
│   ├── pe.v                                                 # Part A: Processing Element (PE) Sub-Module
│   └── systolic_array_4x4.v                                 # Part B: 4x4 Systolic Array Structural Model
│
├── tb/                                                      # Verilog Testbenches & Simulation Waveforms
│   ├── tb_pe.v                                              # Part A: PE behavioral testbench
│   ├── tb_systolic_4x4.v                                    # Part B (i): 4x4 matrix multiplication testbench
│   ├── tb_systolic_4x8_8x4.v                                # Part B (ii): 4x8 by 8x4 matrix multiplication testbench
│   ├── tb_cnn_inference.v                                   # Part C (ii): Hardware CNN inference verification
│   └── vectors/                                             # Exported test vectors from CNN Conv1 layer
│
├── python/                                                  # Python Machine Learning & Simulation Scripts
│   ├── train_cnn.py                                         # Part C (i): CNN training on MNIST (98.47% test acc)
│   ├── systolic_cnn_simulation.py                           # Part C (ii): im2col + 4x4 tiled inference (99.0% acc)
│   ├── export_to_verilog.py                                 # Exports quantized weights/vectors to Verilog hex format
│   ├── generate_waveforms.py                                # Generates timing diagram plots from simulation data
│   ├── generate_diagrams.py                                 # Generates architectural schematic figures
│   └── generate_pdf_report.py                               # Compiles the final report PDF with ReportLab
│
├── quartus/                                                 # Intel Quartus Prime Project & Synthesis Files
│   ├── systolic_array_4x4.qpf                               # Quartus Project File
│   ├── systolic_array_4x4.qsf                               # Quartus Settings File (MAX 10 / Cyclone IV target)
│   ├── systolic.sdc                                         # Synopsys Design Constraints (100 MHz clock)
│   └── run_quartus_cli.tcl                                  # Automated batch synthesis & fitting Tcl script
│
└── output/                                                  # Generated Plots, Diagrams & Data
    ├── accuracy_vs_epochs.png                               # Train vs Test Accuracy vs Epoch (Part C i)
    ├── confusion_matrix.png                                 # 10x10 Confusion Matrix (100 test samples, Part C ii)
    ├── mnist_samples_grid.png                               # Sample MNIST predictions across all 10 digits
    ├── waveform_part_a_pe.png                               # Part A logic analyzer waveform plot
    ├── waveform_part_b1_4x4.png                             # Part B (i) 4x4 systolic array waveform plot
    ├── waveform_part_b2_4x8.png                             # Part B (ii) 4x8 by 8x4 systolic array waveform plot
    ├── pe_architecture.png                                  # PE internal block diagram
    ├── systolic_array_4x4_grid.png                          # 4x4 mesh topology schematic
    ├── cnn_weights_data.npz                                 # Trained and quantized CNN parameters
    ├── training_metadata.json                               # Training logs and epoch history
    └── systolic_inference_results.json                      # Detailed systolic array inference statistics
```

---

## ⚡ Quick Start: Running All Simulations

### Prerequisites
- Python 3.8+ with `torch`, `torchvision`, `numpy`, `matplotlib`, `reportlab`
- Icarus Verilog (`iverilog` and `vvp`)

### 1. Run All Verilog Simulations
In PowerShell, execute:
```powershell
.\run_all_simulations.ps1
```
This automatically compiles and executes all testbenches:
- `tb/tb_pe.v` &rarr; generates `pe_tb.vcd` (All assertions PASS)
- `tb/tb_systolic_4x4.v` &rarr; generates `systolic_4x4_tb.vcd` (Valid at Cycle 10)
- `tb/tb_systolic_4x8_8x4.v` &rarr; generates `systolic_4x8_8x4_tb.vcd` (Valid at Cycle 14)
- `tb/tb_cnn_inference.v` &rarr; generates `cnn_systolic_tb.vcd` (Exact bit-accurate match)

### 2. Run CNN Training (Part C i)
```powershell
python python/train_cnn.py
```
- Trains for 6 epochs on 60,000 MNIST training samples.
- **Results:** Train Accuracy = **96.08%**, Test Accuracy = **98.47%** (exceeds the 80% requirement).
- Saves training curve to `output/accuracy_vs_epochs.png`.

### 3. Run Systolic Array CNN Inference (Part C ii)
```powershell
python python/systolic_cnn_simulation.py
```
- Performs full CNN inference on 100 balanced MNIST test samples (10 samples per digit 0–9).
- Decomposes all convolutions and dense layers into matrix multiplications (im2col + 4x4 systolic tiling).
- **Results:** Systolic Inference Accuracy = **99.00%** (99/100 correct).
- Saves `output/confusion_matrix.png` and `output/mnist_samples_grid.png`.

### 4. Re-compile Final PDF Report
```powershell
python python/generate_pdf_report.py
```
Generates the publication-grade PDF: `EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf`.

---

## 📝 Answers to Project Questions

### Part A: Processing Element (PE) Sub-Module (5 Marks)
- **Governing Equations:**
  $$\begin{aligned}
  a_{\text{out}}(t) &= a_{\text{in}}(t-1) \\
  b_{\text{out}}(t) &= b_{\text{in}}(t-1) \\
  c_{\text{out}}(t) &= c_{\text{out}}(t-1) + a_{\text{in}}(t-1) \cdot b_{\text{in}}(t-1)
  \end{aligned}$$
- Inputs applied during the cycle are registered on the rising clock edge.
- Tested across positive, negative, and zero operands with synchronous reset. 100% of testbench assertions passed.

### Part B: 4x4 Systolic Array (10 Marks)
- **Part B (i) Minimum Clock Cycles for $4 \times 4$ Matrix Multiplication:**
  $$\text{Total Cycles} = (N - 1) + (N - 1) + K = 2(N - 1) + K = 2(4 - 1) + 4 = 10 \text{ clock cycles}$$
  - $2(N - 1) = 6$ cycles to propagate skewed inputs to the bottom-right corner $\text{PE}(3, 3)$.
  - $K = 4$ accumulation cycles.
  - Corner accumulator $c_{\text{out\_33}}$ reaches its complete product at **Cycle 10**.

- **Part B (ii) Minimum Clock Cycles for $4 \times 8$ by $8 \times 4$ Multiplication:**
  $$\text{Total Cycles} = 2(N - 1) + K = 2(4 - 1) + 8 = 6 + 8 = 14 \text{ clock cycles}$$
  - $K = 8$ terms are accumulated directly inside the 16 PEs.
  - Final accumulator $c_{\text{out\_33}}$ reaches its complete product at **Cycle 14**.

### Part C: Convolutional Neural Network (CNN) (5 Marks)
- **Part C (i) Training:**
  - Architecture: Input $(28, 28, 1) \rightarrow \text{Conv1}(5, 3\times3, \text{ReLU}) \rightarrow \text{Pool1}(2\times2) \rightarrow \text{Conv2}(10, 3\times3, \text{ReLU}) \rightarrow \text{Pool2}(2\times2) \rightarrow \text{Flatten} \rightarrow \text{Dropout}(0.45) \rightarrow \text{Dense1}(128, \text{ReLU}) \rightarrow \text{Dense2}(10, \text{Softmax})$.
  - Train Accuracy: **96.08%** (Requirement: $>80\%$).
  - Test Accuracy: **98.47%** (Requirement: $>80\%$).

- **Part C (ii) Systolic Inference Evaluation:**
  - **im2col Transformation:**
    - $\text{Conv1}$: Input $28 \times 28 \rightarrow 676$ patches of size $3 \times 3 = 9$. Matrix: $[676 \times 9] \times [9 \times 5] \rightarrow [676 \times 5]$.
    - $\text{Conv2}$: Feature map $13 \times 13 \times 5 \rightarrow 121$ patches of size $3 \times 3 \times 5 = 45$. Matrix: $[121 \times 45] \times [45 \times 10] \rightarrow [121 \times 10]$.
    - $\text{Dense1}$: $[1 \times 250] \times [250 \times 128] \rightarrow [1 \times 128]$.
    - $\text{Dense2}$: $[1 \times 128] \times [128 \times 10] \rightarrow [1 \times 10]$.
  - Tiled into $4 \times 4$ blocks and streamed through the systolic array.
  - Final classification accuracy on 100 balanced test samples: **99.00%** (99/100 correct).

---

## 🛠️ Step-by-Step Intel Quartus Prime Guide

1. **Create Project:** Open Quartus Prime $\rightarrow$ *File $\rightarrow$ New Project Wizard* $\rightarrow$ Project Name: `systolic_array_4x4`.
2. **Add Files:** Add `src/pe.v` and `src/systolic_array_4x4.v`. Set Top-Level Entity to `systolic_array_4x4`.
3. **Select Device:** Choose target FPGA (e.g., MAX 10 `10M50DAF484C7G` or Cyclone IV E `EP4CE115F29C7`).
4. **EDA Simulation Tool:** Set Simulation Tool to **ModelSim-Altera** (Verilog HDL).
5. **Analysis & Synthesis:** Click *Processing $\rightarrow$ Start $\rightarrow$ Start Analysis & Elaboration* (Ctrl+K).
6. **RTL Viewer:** Open *Tools $\rightarrow$ Netlist Viewers $\rightarrow$ RTL Viewer* to view the 16 interconnected PEs.
7. **NativeLink Simulation Setup:**
   - Go to *Assignments $\rightarrow$ Settings $\rightarrow$ EDA Tool Settings $\rightarrow$ Simulation*.
   - Select *Compile test bench* $\rightarrow$ *New* $\rightarrow$ Name: `tb_systolic_4x4`, add `tb/tb_systolic_4x4.v`.
8. **Run RTL Simulation:** Click *Tools $\rightarrow$ Run Simulation Tool $\rightarrow$ RTL Simulation*. ModelSim will open with the waveform window displaying $c_{\text{out\_00}}$ to $c_{\text{out\_33}}$.
9. **Timing Analysis ($F_{\text{max}}$):** Open *Tools $\rightarrow$ TimeQuest Timing Analyzer* with constraint file `quartus/systolic.sdc` to inspect $F_{\text{max}} > 150\text{ MHz}$.
#   E E 2 2 4  
 
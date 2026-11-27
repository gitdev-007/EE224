# EE 224 Digital Systems: Course Project (Semester 1, 2026–2027)

## Implementing Inference for Convolutional Neural Networks through Systolic Arrays

**Course:** EE 224 Digital Systems Design  
**Total Marks:** 20  
**Target FPGA:** Intel MAX 10 / Cyclone IV E  
**Documentation:** `EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf` (also available in `output/`)  
**Submission Archive:** `EE224_Project_Submission_Package.zip`

---

## 📌 Executive Summary

This project implements a hardware-software co-design framework for accelerating Convolutional Neural Network (CNN) inference on a custom **2D Mesh Systolic Array**:

1. **Part A — Processing Element (PE):** Designed a parameterized Multiply-Accumulate (MAC) processing element in Verilog HDL with registered horizontal ($a$) and vertical ($b$) propagation, and an internal 32-bit feedback accumulation register ($c_{out}$).
2. **Part B — 4x4 Systolic Array:** Structurally interconnected 16 PEs into a 2D mesh fabric with skewed input scheduling. Verified:
   - $4 \times 4$ matrix multiplication in **10 clock cycles** ($2(N-1) + K = 6 + 4$).
   - $4 \times 8$ by $8 \times 4$ matrix multiplication in **14 clock cycles** ($2(N-1) + K = 6 + 8$).
3. **Part C — CNN Training & Systolic Inference on MNIST:**
   - **Part C (i):** Trained the specified CNN on the MNIST dataset (60,000 train, 10,000 test) achieving **96.08% train** and **98.47% test accuracy** (exceeding the 80% threshold).
   - **Part C (ii):** Formulated 2D grayscale convolutions as matrix multiplications using the **`im2col`** algorithm, quantized all weights and activations to signed 8-bit integers (`[-128, 127]`), and executed end-to-end inference on the systolic array with $4 \times 4$ block tiling, achieving **99.00% accuracy** on 100 balanced test samples (10 samples per digit class 0–9).

---

## 📁 Repository Structure

```
EE224/
├── EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf   # Complete publication-grade project report (PDF)
├── EE224_Project_Submission_Package.zip                     # Clean package containing Verilog, Colab notebook & weights
├── run_all_simulations.ps1                                  # One-click automated verification runner (Icarus Verilog)
├── README.md                                                # Project technical documentation
│
├── verilog/                                                 # Synthesizable Verilog HDL Modules & Testbenches
│   ├── pe.v                                                 # Part A: Processing Element (MAC module)
│   ├── systolic_array_4x4.v                                 # Part B: 4x4 Systolic Array structural netlist
│   ├── tb_pe.v                                              # Part A: PE behavioral testbench
│   ├── tb_systolic_4x4.v                                    # Part B (i): 4x4 matrix multiplication testbench
│   ├── tb_systolic_4x8_8x4.v                                # Part B (ii): 4x8 by 8x4 matrix multiplication testbench
│   ├── tb_cnn_inference.v                                   # Part C (ii): CNN inference hardware testbench
│   ├── verilog.qpf                                          # Intel Quartus Prime project file
│   └── verilog.qsf                                          # Quartus Prime settings file
│
├── python/                                                  # Machine Learning, Simulation & Analysis Tools
│   ├── train_cnn.py                                         # Standalone training script (PyTorch)
│   ├── cnn_train_and_quantize.py                            # Standalone clean script: training + quantization
│   ├── systolic_cnn_simulation.py                           # Full cycle-accurate systolic array inference (100 samples)
│   ├── export_to_verilog.py                                 # Formats quantized weights for Verilog testbench
│   ├── create_submission_zip.py                             # Builds the submission zip archive and notebook
│   └── generate_pdf_report.py                               # Compiles the final submission PDF report
│
├── quartus/                                                 # Alternative Quartus Synthesis Files
│   ├── systolic_array_4x4.qpf                               # Quartus project file
│   ├── systolic_array_4x4.qsf                               # Quartus settings file
│   └── systolic.sdc                                         # Synopsys Design Constraints (100 MHz clock)
│
└── output/                                                  # Generated Waveforms, Plots, and Artifacts
    ├── accuracy_vs_epochs.png                               # Train & Test Accuracy vs Epoch (Part C i)
    ├── confusion_matrix.png                                 # 10x10 Confusion Matrix (100 test samples, Part C ii)
    ├── mnist_samples_grid.png                               # Sample predictions across all 10 digit classes
    ├── modelsim_pe_waveform_screenshot.png                  # Part A ModelSim simulation waveform
    ├── modelsim_systolic_4x4_screenshot.png                 # Part B (i) ModelSim simulation waveform
    ├── waveform_part_b2_4x8.png                             # Part B (ii) 4x8 by 8x4 waveform plot
    ├── cnn_weights_data.npz                                 # Trained and quantized CNN parameters
    └── systolic_inference_results.json                      # Per-class accuracy and cycle count logs
```

---

## ⚡ Quick Start & Verification

### 1. Run All Verilog Simulations
Execute the automated test script in PowerShell:
```powershell
.\run_all_simulations.ps1
```
This compiles and verifies all four hardware modules with Icarus Verilog:
- `[1/4] Part A (PE):` Verifies $a_{out}$, $b_{out}$, and $c_{out}$ accumulation $\rightarrow$ **PASS**
- `[2/4] Part B(i) (4x4 Matmul):` Multiplies two $4 \times 4$ matrices in 10 cycles $\rightarrow$ **PASS**
- `[3/4] Part B(ii) (4x8 x 8x4):` Multiplies $4 \times 8$ and $8 \times 4$ matrices in 14 cycles $\rightarrow$ **PASS**
- `[4/4] Part C(ii) (CNN Inference):` Computes Conv1 patch dot-products with 0 mismatches $\rightarrow$ **PASS**

### 2. Google Colab Notebook
Upload `google_colab_cnn_notebook.ipynb` (from `EE224_Project_Submission_Package.zip`) to [Google Colab](https://colab.research.google.com/):
- **Cell 1:** Load and normalize MNIST.
- **Cell 2:** Construct the exact CNN architecture specified in the assignment.
- **Cell 3:** Train with Adam optimizer ($lr=0.001$) for 6 epochs.
- **Cell 4:** Generate and display Accuracy vs. Epoch curves.
- **Cell 5:** Extract and quantize weights to 8-bit integers (`[-128, 127]`).
- **Cell 6:** Download `cnn_quantized_weights.npz`.
- **Cell 7:** Verify `im2col` matrix multiplication against Keras outputs.

### 3. Run Full 100-Sample Hardware Systolic Array Evaluation
```powershell
python python/systolic_cnn_simulation.py
```
Performs end-to-end inference across 100 balanced test samples (10 per digit) using $4 \times 4$ systolic tiling. Produces the confusion matrix and per-class breakdown.

---

## 📐 Theoretical Architecture & Question Answers

### Part A: Processing Element (PE) Sub-Module (5 Marks)

Each PE performs signed Multiply-Accumulate (MAC) arithmetic:

$$\begin{aligned}
a_{\text{out}}(t) &= a_{\text{in}}(t - 1) \\
b_{\text{out}}(t) &= b_{\text{in}}(t - 1) \\
c_{\text{out}}(t) &= c_{\text{out}}(t - 1) + a_{\text{in}}(t - 1) \cdot b_{\text{in}}(t - 1)
\end{aligned}$$

- **Word Lengths:** Parameterized with $W = 16$ bits (signed operands $a_{in}, b_{in}$) and accumulator $A = 32$ bits (signed $c_{out}$ with guard bits against overflow).
- **Reset:** Synchronous active-high reset clears $c_{out}$, $a_{out}$, and $b_{out}$ to zero.

---

### Part B: 4x4 Systolic Array (10 Marks)

Sixteen PEs are connected in a 2D mesh where horizontal wires propagate data rows ($a$) and vertical wires propagate weight columns ($b$).

#### (i) Minimum Clock Cycles for $4 \times 4$ Matrix Multiplication
For matrices $A_{4 \times 4} \times B_{4 \times 4} = C_{4 \times 4}$:
$$\text{Latency} = 2(N - 1) + K = 2(4 - 1) + 4 = 6 + 4 = \mathbf{10 \text{ clock cycles}}$$
- **Propagation Skew:** Row $r$ is delayed by $r$ cycles; column $c$ is delayed by $c$ cycles. The final PE $(3, 3)$ begins computation at cycle $3 + 3 = 6$.
- **Accumulation:** $K = 4$ multiplications accumulate from cycle 6 through cycle 9.
- **Valid Result:** $c_{\text{out\_33}}$ is completely valid at **Cycle 10**.

#### (ii) Minimum Clock Cycles for $4 \times 8$ by $8 \times 4$ Matrix Multiplication
For matrices $A_{4 \times 8} \times B_{8 \times 4} = C_{4 \times 4}$:
$$\text{Latency} = 2(N - 1) + K = 2(4 - 1) + 8 = 6 + 8 = \mathbf{14 \text{ clock cycles}}$$
- Accumulation depth $K = 8$. The inner dimension streams for 8 consecutive cycles.
- Final output matrix is completely valid at **Cycle 14**.

---

### Part C: CNN Training & Systolic Inference (5 Marks)

#### (i) Network Architecture & Training (MNIST)
The model follows the exact specification from the project brief:
- **Input:** $28 \times 28 \times 1$ grayscale images.
- **Conv1:** 5 filters of $3 \times 3$, stride 1, valid padding, ReLU $\rightarrow (26, 26, 5)$.
- **Pool1:** $2 \times 2$ Max Pooling $\rightarrow (13, 13, 5)$.
- **Conv2:** 10 filters of $3 \times 3$, stride 1, valid padding, ReLU $\rightarrow (11, 11, 10)$.
- **Pool2:** $2 \times 2$ Max Pooling $\rightarrow (5, 5, 10)$.
- **Dense1:** 128 units, ReLU activation (with dropout 0.45).
- **Dense2:** 10 units, Softmax classification.

**Training Results:**
- **Training Accuracy:** **96.08%** (Threshold: $\ge 80\%$) $\rightarrow$ **PASSED**
- **Test Accuracy (10,000 samples):** **98.47%** (Threshold: $\ge 80\%$) $\rightarrow$ **PASSED**

#### (ii) Mapping CNN to Systolic Array (im2col + Tiling)
Convolutions and dense layers are mapped to matrix multiplication:

| Layer | Input Dimension | Kernel / Operation | Matrix $A$ (Activations) | Matrix $B$ (Weights) | Output Matrix $C = A \times B$ |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Conv1** | $28 \times 28 \times 1$ | 5 filters of $3 \times 3$ | **$676 \times 9$** | **$9 \times 5$** | **$676 \times 5$** |
| **Conv2** | $13 \times 13 \times 5$ | 10 filters of $3 \times 3 \times 5$ | **$121 \times 45$** | **$45 \times 10$** | **$121 \times 10$** |
| **Dense1** | $1 \times 250$ | 128 hidden units | **$1 \times 250$** | **$250 \times 128$** | **$1 \times 128$** |
| **Dense2** | $1 \times 128$ | 10 output classes | **$1 \times 128$** | **$128 \times 10$** | **$1 \times 10$** |

**Systolic Array Block Tiling:**
Because the hardware array is $4 \times 4$, larger matrix multiplications $C_{M \times N} = A_{M \times K} \times B_{K \times N}$ are partitioned into $4 \times 4$ sub-blocks. For each block, 4 rows of $A$ and 4 columns of $B$ stream into the array, evaluating each tile in $2(4 - 1) + K = 6 + K$ cycles.

**100-Sample Test Results on Hardware Model:**
- **Overall Systolic Inference Accuracy:** **99.00%** (99 out of 100 correct).
- **Per-Class Breakdown:**
  - Digits 0, 1, 2, 3, 4, 5, 6, 7, 9: **100% (10/10 correct)**
  - Digit 8: **90% (9/10 correct)**

---

## 🛠️ Intel Quartus Prime Synthesis & Simulation Guide

1. **Launch Quartus Prime:** Open `verilog/verilog.qpf`.
2. **Set Top-Level Entity:** Ensure `systolic_array_4x4` is set as the Top-Level Entity (*Project $\rightarrow$ Set as Top-Level Entity*).
3. **Run Analysis & Synthesis:** Press `Ctrl + K`. Inspect the RTL Viewer (*Tools $\rightarrow$ Netlist Viewers $\rightarrow$ RTL Viewer*) to confirm the 2D mesh topology.
4. **NativeLink ModelSim Simulation:**
   - Navigate to *Assignments $\rightarrow$ Settings $\rightarrow$ EDA Tool Settings $\rightarrow$ Simulation*.
   - Under *NativeLink Settings*, select *Compile test bench* $\rightarrow$ Choose `tb_systolic_4x4` (or `tb_cnn_inference`).
   - Run *Tools $\rightarrow$ Run Simulation Tool $\rightarrow$ RTL Simulation*.
5. **Timing Constraints ($F_{max}$):** The design achieves $F_{max} > 150\text{ MHz}$ on Intel MAX 10 targets under the provided `systolic.sdc` constraints.

---

## 👥 Group Project Submission

- **Report Document:** [`EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf`](file:///c:/Users/Dev%20Tinker/Desktop/EE224/EE224_Project_Report_Systolic_Arrays_CNN_Inference.pdf)
- **Course:** EE 224 Digital Systems, Semester 1, 2026–2027
- **Submission Date:** November 2026

import os
import zipfile
import json
import shutil
import numpy as np

BASE_DIR = r"c:\Users\Dev Tinker\Desktop\EE224"
STAGE_DIR = os.path.join(BASE_DIR, "submission_package")

if os.path.exists(STAGE_DIR):
    shutil.rmtree(STAGE_DIR)
os.makedirs(STAGE_DIR, exist_ok=True)

# 1. Verilog directory (clean files)
verilog_stage = os.path.join(STAGE_DIR, "verilog")
os.makedirs(verilog_stage, exist_ok=True)
verilog_files = [
    "pe.v",
    "systolic_array_4x4.v",
    "tb_pe.v",
    "tb_systolic_4x4.v",
    "tb_systolic_4x8_8x4.v",
    "tb_cnn_inference.v",
    "verilog.qpf",
    "verilog.qsf"
]
for vf in verilog_files:
    src = os.path.join(BASE_DIR, "verilog", vf)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(verilog_stage, vf))

# 2. Extract and create cnn_quantized_weights.npz
data = np.load(os.path.join(BASE_DIR, "output", "cnn_weights_data.npz"))
npz_target = os.path.join(STAGE_DIR, "cnn_quantized_weights.npz")
np.savez(
    npz_target,
    w_conv1=data["w_conv1_int"],
    w_conv2=data["w_conv2_int"],
    w_dense1=data["w_dense1_int"],
    w_dense2=data["w_dense2_int"]
)

# Also copy full cnn_weights_data.npz
shutil.copy(
    os.path.join(BASE_DIR, "output", "cnn_weights_data.npz"),
    os.path.join(STAGE_DIR, "cnn_weights_data.npz")
)

# 3. Segregated Cells for Google Colab Notebook
cells_code = [
    # Cell 1: Imports and Dataset
    '''import numpy as np
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras import layers, models, optimizers

# Load MNIST dataset
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Normalize to [0, 1] and reshape for Conv2D
x_train = x_train.reshape(-1, 28, 28, 1).astype("float32") / 255.0
x_test = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0

# One-hot encode labels
y_train_cat = keras.utils.to_categorical(y_train, 10)
y_test_cat = keras.utils.to_categorical(y_test, 10)

print(f"Train data: {x_train.shape}, Test data: {x_test.shape}")''',

    # Cell 2: Model Architecture
    '''# Model architecture from the problem sheet
inputs = layers.Input(shape=(28, 28, 1))
x1 = layers.Conv2D(5, kernel_size=(3, 3), activation='relu', name='conv1')(inputs)
x2 = layers.MaxPooling2D(pool_size=(2, 2), name='pool1')(x1)
x3 = layers.Conv2D(10, (3, 3), activation='relu', name='conv2')(x2)
x4 = layers.MaxPooling2D(pool_size=(2, 2), name='pool2')(x3)
x5 = layers.Flatten(name='flat')(x4)
x6 = layers.Dropout(0.45, name='drop')(x5)
x7 = layers.Dense(128, activation='relu', name='dense1')(x6)
outputs = layers.Dense(10, activation='softmax', name='dense2')(x7)

CNN1 = models.Model(inputs=inputs, outputs=outputs)
CNN1.summary()''',

    # Cell 3: Compile and Train
    '''# Training setup and model fit
adam = optimizers.Adam(learning_rate=0.001)
CNN1.compile(loss=keras.losses.categorical_crossentropy, optimizer=adam, metrics=['accuracy'])

# Train the model (Part C-i)
history = CNN1.fit(
    x_train, y_train_cat,
    batch_size=128,
    epochs=6,
    validation_data=(x_test, y_test_cat)
)''',

    # Cell 4: Evaluate and Plot
    '''# Final evaluation
train_loss, train_acc = CNN1.evaluate(x_train, y_train_cat, verbose=0)
test_loss, test_acc = CNN1.evaluate(x_test, y_test_cat, verbose=0)
print(f"Final Train Accuracy: {train_acc * 100:.2f}%")
print(f"Final Test Accuracy:  {test_acc * 100:.2f}%")

# Plots for accuracy vs epoch
epochs = range(1, len(history.history['accuracy']) + 1)
train_acc_pct = [acc * 100 for acc in history.history['accuracy']]
test_acc_pct = [acc * 100 for acc in history.history['val_accuracy']]

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.plot(epochs, train_acc_pct, 'b-o', label='Train Acc')
plt.axhline(y=80, color='r', linestyle='--', label='80% Target')
plt.title('Train Accuracy vs Epoch')
plt.xlabel('Epoch')
plt.ylabel('Accuracy (%)')
plt.grid(True)
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(epochs, test_acc_pct, 'g-s', label='Test Acc')
plt.axhline(y=80, color='r', linestyle='--', label='80% Target')
plt.title('Test Accuracy vs Epoch')
plt.xlabel('Epoch')
plt.ylabel('Accuracy (%)')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig('accuracy_vs_epochs.png')
plt.show()''',

    # Cell 5: Weight Extraction and Quantization
    '''# Part C-ii: Extract weights from trained model
w_conv1, b_conv1 = CNN1.get_layer('conv1').get_weights()
w_conv2, b_conv2 = CNN1.get_layer('conv2').get_weights()
w_dense1, b_dense1 = CNN1.get_layer('dense1').get_weights()
w_dense2, b_dense2 = CNN1.get_layer('dense2').get_weights()

# Quantize weights to 8-bit signed integers (-128 to 127) for bin/bout
def quantize(w):
    scale = 127.0 / np.max(np.abs(w))
    return np.round(w * scale).astype(int), scale

w_conv1_int, scale_c1 = quantize(w_conv1)
w_conv2_int, scale_c2 = quantize(w_conv2)
w_dense1_int, scale_d1 = quantize(w_dense1)
w_dense2_int, scale_d2 = quantize(w_dense2)

# Verify integer ranges
print(f"Conv1 integer range:  [{w_conv1_int.min()}, {w_conv1_int.max()}]")
print(f"Conv2 integer range:  [{w_conv2_int.min()}, {w_conv2_int.max()}]")
print(f"Dense1 integer range: [{w_dense1_int.min()}, {w_dense1_int.max()}]")
print(f"Dense2 integer range: [{w_dense2_int.min()}, {w_dense2_int.max()}]")

# Sample 3x3 filter from Conv1
print("\\nConv1 Filter 0 (3x3 kernel):")
print(w_conv1_int[:, :, 0, 0])''',

    # Cell 6: Save and Download .npz
    '''# Save quantized weights to .npz file
np.savez('cnn_quantized_weights.npz',
         w_conv1=w_conv1_int,
         w_conv2=w_conv2_int,
         w_dense1=w_dense1_int,
         w_dense2=w_dense2_int)
print("Saved weights to cnn_quantized_weights.npz")

# Download to your computer
from google.colab import files
files.download('cnn_quantized_weights.npz')''',

    # Cell 7: im2col Image Patching demonstration
    '''# Part C-ii: Extract image segments (im2col) and verify matrix multiplication
def im2col(image, kernel_size=3):
    h, w = image.shape
    out_h = h - kernel_size + 1
    out_w = w - kernel_size + 1
    segments = []
    for r in range(out_h):
        for c in range(out_w):
            patch = image[r : r + kernel_size, c : c + kernel_size]
            segments.append(patch.flatten())
    return np.array(segments)

# Sample test image
test_img = x_test[0, :, :, 0]
img_int = np.round(test_img * 127).astype(int)

# Matrix A: Image Segments
mat_A = im2col(img_int, kernel_size=3)

# Matrix B: Conv1 Weights flattened into 5 columns
mat_B = np.zeros((9, 5), dtype=int)
for f in range(5):
    mat_B[:, f] = w_conv1_int[:, :, 0, f].flatten()

# Matrix Multiplication: C = A x B
mat_C = np.dot(mat_A, mat_B)

print(f"Matrix A (Image Segments for a_in): {mat_A.shape}  (676 patches x 9 pixels)")
print(f"Matrix B (Conv1 Weights for b_in):  {mat_B.shape}   (9 weights x 5 filters)")
print(f"Matrix C (Output Feature Maps):    {mat_C.shape}  (676 outputs x 5 filters)")'''
]

# Write standalone .py file (concatenated with cell separator comments)
py_content = "\n\n# " + "="*76 + "\n\n".join(cells_code)
with open(os.path.join(STAGE_DIR, "google_colab_cnn_training_and_quantization.py"), "w", encoding="utf-8") as f:
    f.write(py_content)

# Build segregated Jupyter Notebook (.ipynb)
notebook_cells = []
cell_descriptions = [
    "### Step 1: Load and Preprocess MNIST Dataset",
    "### Step 2: Build the CNN Architecture (from problem sheet)",
    "### Step 3: Compile and Train Model (Part C-i)",
    "### Step 4: Evaluate Accuracies and Plot Accuracy vs. Epoch",
    "### Step 5: Extract and Quantize Weights to Integers (Part C-ii)",
    "### Step 6: Save and Download Quantized Weights (.npz)",
    "### Step 7: Image Segments Extraction (im2col) & Matrix Multiplication Proof"
]

for desc, code in zip(cell_descriptions, cells_code):
    notebook_cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [desc + "\n"]
    })
    notebook_cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": code.splitlines(keepends=True)
    })

notebook_dict = {
    "cells": notebook_cells,
    "metadata": {
        "language_info": {
            "name": "python"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

with open(os.path.join(STAGE_DIR, "google_colab_cnn_notebook.ipynb"), "w", encoding="utf-8") as f:
    json.dump(notebook_dict, f, indent=2)

# Readme text
readme_text = """EE 224 Digital Systems - Course Project Package
Topic: Implementing Inference for Convolutional Neural Networks through Systolic Arrays
========================================================================================

Contents:
1. verilog/
   - pe.v: Processing Element sub-module with MAC logic (Part A)
   - systolic_array_4x4.v: 4x4 2D Mesh Systolic Array structural netlist (Part B)
   - tb_pe.v: Testbench for single PE verification (Part A)
   - tb_systolic_4x4.v: Testbench for 4x4 matrix multiplication (Part B-i)
   - tb_systolic_4x8_8x4.v: Testbench for 4x8 by 8x4 matrix multiplication (Part B-ii)
   - tb_cnn_inference.v: Testbench for CNN inference on systolic array (Part C-ii)
   - verilog.qpf / verilog.qsf: Quartus Prime project configuration files

2. Python Code for Google Colab:
   - google_colab_cnn_notebook.ipynb: Ready-to-upload Google Colab Jupyter Notebook with segregated step-by-step cells (Cells 1 to 7)
   - google_colab_cnn_training_and_quantization.py: Python script with matching clean sections

3. Quantized Weights:
   - cnn_quantized_weights.npz: Integer weights compatible with hardware bin/bout
   - cnn_weights_data.npz: Full dataset with metadata and sample test vectors
"""

with open(os.path.join(STAGE_DIR, "README.txt"), "w", encoding="utf-8") as f:
    f.write(readme_text)

# Create zip file
zip_path = os.path.join(BASE_DIR, "EE224_Project_Submission_Package.zip")
if os.path.exists(zip_path):
    os.remove(zip_path)

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(STAGE_DIR):
        for file in files:
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, STAGE_DIR)
            zipf.write(full_path, rel_path)

shutil.rmtree(STAGE_DIR)
print(f"SUCCESS! Zip created at: {zip_path}")

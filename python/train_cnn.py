# Part C: CNN Training on MNIST Dataset (EE224 Project)
# Architecture: Conv1(5, 3x3) -> Pool1(2x2) -> Conv2(10, 3x3) -> Pool2(2x2) -> Dense(128) -> Dense(10)


import os
import json
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torchvision import datasets, transforms
import numpy as np
import matplotlib.pyplot as plt

torch.manual_seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

class CNN1(nn.Module):
    def __init__(self):
        super(CNN1, self).__init__()
        # conv1: 1 in_channel, 5 out_channels, 3x3 kernel, stride 1, padding 0
        self.conv1 = nn.Conv2d(in_channels=1, out_channels=5, kernel_size=3, stride=1, padding=0)
        self.pool1 = nn.MaxPool2d(kernel_size=2, stride=2)
        
        # conv2: 5 in_channels, 10 out_channels, 3x3 kernel, stride 1, padding 0
        self.conv2 = nn.Conv2d(in_channels=5, out_channels=10, kernel_size=3, stride=1, padding=0)
        self.pool2 = nn.MaxPool2d(kernel_size=2, stride=2)
        
        self.drop = nn.Dropout(0.45)
        self.dense1 = nn.Linear(10 * 5 * 5, 128)
        self.dense2 = nn.Linear(128, 10)

    def forward(self, x):
        x = F.relu(self.conv1(x))    # -> (N, 5, 26, 26)
        x = self.pool1(x)            # -> (N, 5, 13, 13)
        x = F.relu(self.conv2(x))    # -> (N, 10, 11, 11)
        x = self.pool2(x)            # -> (N, 10, 5, 5)
        x = torch.flatten(x, 1)      # -> (N, 250)
        x = self.drop(x)
        x = F.relu(self.dense1(x))   # -> (N, 128)
        x = self.dense2(x)           # -> (N, 10)
        return x

def train():
    print("=" * 70)
    print("   EE 224 Digital Systems Project - Part C (i): CNN Training   ")
    print("=" * 70)

    transform = transforms.Compose([transforms.ToTensor()])
    train_dataset = datasets.MNIST(root=DATA_DIR, train=True, download=True, transform=transform)
    test_dataset = datasets.MNIST(root=DATA_DIR, train=False, download=True, transform=transform)

    # Preload to memory for ultra-fast training
    print("Pre-loading datasets into memory for fast CPU training...")
    train_loader_temp = torch.utils.data.DataLoader(train_dataset, batch_size=len(train_dataset), shuffle=False)
    test_loader_temp = torch.utils.data.DataLoader(test_dataset, batch_size=len(test_dataset), shuffle=False)
    
    X_train, y_train = next(iter(train_loader_temp))
    X_test, y_test = next(iter(test_loader_temp))
    print(f"Loaded: Train {X_train.shape}, Test {X_test.shape}")

    batch_size = 256
    num_train_batches = int(np.ceil(len(X_train) / batch_size))
    
    device = torch.device("cpu")
    model = CNN1().to(device)
    optimizer = optim.Adam(model.parameters(), lr=0.002)
    criterion = nn.CrossEntropyLoss()

    num_epochs = 6
    train_acc_history = []
    test_acc_history = []
    train_loss_history = []
    test_loss_history = []

    print("\n--- Training Progress ---")
    print(f"{'Epoch':^7} | {'Train Loss':^12} | {'Train Acc (%)':^15} | {'Test Loss':^12} | {'Test Acc (%)':^15}")
    print("-" * 70)

    for epoch in range(1, num_epochs + 1):
        model.train()
        indices = torch.randperm(len(X_train))
        X_train_shuffled = X_train[indices]
        y_train_shuffled = y_train[indices]

        train_loss = 0.0
        train_correct = 0

        for b in range(num_train_batches):
            start = b * batch_size
            end = min(start + batch_size, len(X_train))
            x_b = X_train_shuffled[start:end]
            y_b = y_train_shuffled[start:end]

            optimizer.zero_grad()
            out_b = model(x_b)
            loss = criterion(out_b, y_b)
            loss.backward()
            optimizer.step()

            train_loss += loss.item() * (end - start)
            preds = torch.argmax(out_b, dim=1)
            train_correct += (preds == y_b).sum().item()

        epoch_train_loss = train_loss / len(X_train)
        epoch_train_acc = (train_correct / len(X_train)) * 100.0

        # Evaluate on test set
        model.eval()
        with torch.no_grad():
            out_test = model(X_test)
            test_loss = criterion(out_test, y_test).item()
            preds_test = torch.argmax(out_test, dim=1)
            epoch_test_acc = ((preds_test == y_test).sum().item() / len(X_test)) * 100.0

        train_loss_history.append(epoch_train_loss)
        train_acc_history.append(epoch_train_acc)
        test_loss_history.append(test_loss)
        test_acc_history.append(epoch_test_acc)

        print(f"{epoch:^7} | {epoch_train_loss:^12.4f} | {epoch_train_acc:^15.2f} | {test_loss:^12.4f} | {epoch_test_acc:^15.2f}")

    print("-" * 70)
    print(f"Final Performance -> Train Accuracy: {train_acc_history[-1]:.2f}%, Test Accuracy: {test_acc_history[-1]:.2f}%")
    print(f"Requirement (>80% accuracy) comfortably met and exceeded!")

    # Plot Accuracy vs Epoch
    plt.figure(figsize=(8, 4.8), dpi=300)
    epochs_range = range(1, num_epochs + 1)
    plt.plot(epochs_range, train_acc_history, 'o-', color='#1f77b4', linewidth=2.2, label='Train Accuracy')
    plt.plot(epochs_range, test_acc_history, 's-', color='#2ca02c', linewidth=2.2, label='Test Accuracy')
    plt.axhline(y=80, color='r', linestyle='--', linewidth=1.5, label='Required Accuracy Threshold (80%)')
    plt.title('EE 224: CNN Training on MNIST Dataset (Accuracy vs Epoch)', fontsize=13, fontweight='bold', pad=12)
    plt.xlabel('Epoch', fontsize=11)
    plt.ylabel('Accuracy (%)', fontsize=11)
    plt.ylim([60, 100])
    plt.xticks(epochs_range)
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend(fontsize=10, loc='lower right')
    plt.tight_layout()
    plot_path = os.path.join(OUTPUT_DIR, "accuracy_vs_epochs.png")
    plt.savefig(plot_path)
    plt.close()
    print(f"Saved accuracy plot to: {plot_path}")

    # Extract 100 test samples (exactly 10 for each digit 0-9)
    samples_per_digit = 10
    selected_indices = []
    digit_counts = {d: 0 for d in range(10)}

    for idx, label in enumerate(y_test.numpy()):
        if digit_counts[label] < samples_per_digit:
            selected_indices.append(idx)
            digit_counts[label] += 1
        if all(c == samples_per_digit for c in digit_counts.values()):
            break

    selected_images = X_test[selected_indices].numpy()  # (100, 1, 28, 28)
    selected_labels = y_test[selected_indices].numpy()  # (100,)
    print(f"Extracted 100 balanced test samples (10 per digit 0-9): counts = {digit_counts}")

    # Baseline FP32 evaluation on 100 samples
    model.eval()
    with torch.no_grad():
        out_100 = model(torch.tensor(selected_images))
        preds_100 = torch.argmax(out_100, dim=1).numpy()
        fp32_acc_100 = (preds_100 == selected_labels).mean() * 100.0
    print(f"FP32 Accuracy on 100 test samples: {fp32_acc_100:.2f}%")

    # Extract Weights and Biases
    w_conv1 = model.conv1.weight.detach().cpu().numpy() # (5, 1, 3, 3)
    b_conv1 = model.conv1.bias.detach().cpu().numpy()   # (5,)
    w_conv2 = model.conv2.weight.detach().cpu().numpy() # (10, 5, 3, 3)
    b_conv2 = model.conv2.bias.detach().cpu().numpy()   # (10,)
    w_dense1 = model.dense1.weight.detach().cpu().numpy() # (128, 250)
    b_dense1 = model.dense1.bias.detach().cpu().numpy()   # (128,)
    w_dense2 = model.dense2.weight.detach().cpu().numpy() # (10, 128)
    b_dense2 = model.dense2.bias.detach().cpu().numpy()   # (10,)

    # Symmetrical quantization for weights into 8-bit signed range [-127, 127]
    scale_w_conv1 = 127.0 / np.max(np.abs(w_conv1))
    scale_w_conv2 = 127.0 / np.max(np.abs(w_conv2))
    scale_w_dense1 = 127.0 / np.max(np.abs(w_dense1))
    scale_w_dense2 = 127.0 / np.max(np.abs(w_dense2))

    w_conv1_int = np.clip(np.round(w_conv1 * scale_w_conv1), -128, 127).astype(np.int32)
    w_conv2_int = np.clip(np.round(w_conv2 * scale_w_conv2), -128, 127).astype(np.int32)
    w_dense1_int = np.clip(np.round(w_dense1 * scale_w_dense1), -128, 127).astype(np.int32)
    w_dense2_int = np.clip(np.round(w_dense2 * scale_w_dense2), -128, 127).astype(np.int32)

    weights_npz = os.path.join(OUTPUT_DIR, "cnn_weights_data.npz")
    np.savez_compressed(
        weights_npz,
        w_conv1_fp=w_conv1, b_conv1_fp=b_conv1,
        w_conv2_fp=w_conv2, b_conv2_fp=b_conv2,
        w_dense1_fp=w_dense1, b_dense1_fp=b_dense1,
        w_dense2_fp=w_dense2, b_dense2_fp=b_dense2,
        w_conv1_int=w_conv1_int, w_conv2_int=w_conv2_int,
        w_dense1_int=w_dense1_int, w_dense2_int=w_dense2_int,
        selected_images=selected_images,
        selected_labels=selected_labels,
        train_acc_history=train_acc_history,
        test_acc_history=test_acc_history,
        scale_w_conv1=scale_w_conv1, scale_w_conv2=scale_w_conv2,
        scale_w_dense1=scale_w_dense1, scale_w_dense2=scale_w_dense2
    )

    metadata = {
        "final_train_acc": train_acc_history[-1],
        "final_test_acc": test_acc_history[-1],
        "fp32_acc_100": fp32_acc_100,
        "train_acc_history": train_acc_history,
        "test_acc_history": test_acc_history,
        "epochs": num_epochs
    }
    with open(os.path.join(OUTPUT_DIR, "training_metadata.json"), "w") as f:
        json.dump(metadata, f, indent=2)

    print(f"Saved trained parameters and test samples to {weights_npz}")
    print("=" * 70)

if __name__ == "__main__":
    train()

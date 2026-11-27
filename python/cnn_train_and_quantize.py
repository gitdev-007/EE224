import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras import layers, models, optimizers
import numpy as np

# Load MNIST dataset
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Normalize to [0, 1] and reshape for Conv2D
x_train = x_train.reshape(-1, 28, 28, 1).astype("float32") / 255.0
x_test = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0

# One-hot encode labels
y_train_cat = keras.utils.to_categorical(y_train, 10)
y_test_cat = keras.utils.to_categorical(y_test, 10)

# Model architecture from the problem sheet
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
CNN1.summary()

# Training setup
adam = optimizers.Adam(learning_rate=0.001)
CNN1.compile(loss=keras.losses.categorical_crossentropy, optimizer=adam, metrics=['accuracy'])

# Train the model (Part C-i)
history = CNN1.fit(
    x_train, y_train_cat,
    batch_size=128,
    epochs=6,
    validation_data=(x_test, y_test_cat)
)

# Final evaluation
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
plt.show()

# ------------------------------------------------------------------------------
# Part C-ii: Weight Extraction and Quantization to 8-bit Integers
# ------------------------------------------------------------------------------

# Extract weights from trained model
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

# Sample 3x3 filter from Conv1 (Filter 0)
print("\nConv1 Filter 0 (3x3 kernel):")
print(w_conv1_int[:, :, 0, 0])

# Save quantized weights to .npz file
np.savez('cnn_quantized_weights.npz',
         w_conv1=w_conv1_int,
         w_conv2=w_conv2_int,
         w_dense1=w_dense1_int,
         w_dense2=w_dense2_int)
print("\nSaved weights to cnn_quantized_weights.npz")

# Download file if running in Google Colab
try:
    from google.colab import files
    files.download('cnn_quantized_weights.npz')
except ImportError:
    pass

# CNN – Convolutional Neural Network

## 1. What is a CNN?

A CNN is a neural network made for **images** (and other grid-like data).
It looks at small parts of the image at a time to find patterns like **edges, shapes, and objects**.

> Simple idea: just like our eyes first see lines, then shapes, then the full object —
> a CNN learns in the same step-by-step way.

**Used for:** image classification (cat vs dog), face detection, medical X-rays, self-driving cars.

**Why not a normal ANN?**
A 100×100 colour image = 30,000 inputs. A normal ANN would need millions of weights and would
ignore where pixels are next to each other. A CNN shares small filters, so it uses far fewer weights
and keeps the spatial (position) information.

---

## 2. The Structure of a CNN

```
  INPUT IMAGE
  (e.g. 28x28)
       │
       ▼
 ┌─────────────┐    ┌──────────┐    ┌─────────────┐    ┌──────────┐
 │ CONVOLUTION │ ─► │ POOLING  │ ─► │ CONVOLUTION │ ─► │ POOLING  │
 │  + ReLU     │    │ (shrink) │    │  + ReLU     │    │ (shrink) │
 └─────────────┘    └──────────┘    └─────────────┘    └──────────┘
   finds edges                        finds shapes
                                                            │
                                                            ▼
                                                     ┌────────────┐
                                                     │  FLATTEN   │  (2D → 1D list)
                                                     └────────────┘
                                                            │
                                                            ▼
                                                     ┌────────────┐
                                                     │ DENSE (ANN)│  (decides)
                                                     └────────────┘
                                                            │
                                                            ▼
                                                    OUTPUT: "Cat" 92%

   |---- Feature Extraction (what is in the image?) ----|-- Classification --|
```

---

## 3. The Main Building Blocks

### a) Convolution Layer
A small window called a **filter / kernel** (e.g. 3×3) slides over the image.
At each spot it multiplies and adds numbers to create a **feature map**.

```
   Image (5x5)            Filter (3x3)         Feature map (3x3)
   ┌─────────────┐        ┌───────┐            ┌───────┐
   │ 1 0 1 0 1   │        │ 1 0 1 │            │ . . . │
   │ 0 1 0 1 0   │   *    │ 0 1 0 │    =       │ . . . │
   │ 1 0 1 0 1   │        │ 1 0 1 │            │ . . . │
   │ 0 1 0 1 0   │        └───────┘            └───────┘
   │ 1 0 1 0 1   │      (slides across)
   └─────────────┘
```

- Each filter learns to find one pattern (e.g. a vertical edge).
- Many filters = many feature maps.

### b) Key Settings
| Term | Simple meaning |
|---|---|
| **Kernel size** | Size of the filter (3×3 is common) |
| **Stride** | How many pixels the filter moves each step (1 or 2) |
| **Padding** | Adding zeros around the image so edges are not lost ("same" keeps size) |
| **Channels** | Colour layers: grayscale = 1, RGB = 3 |

**Output size formula:** `(N − F + 2P) / S + 1`
(N = input size, F = filter size, P = padding, S = stride)
Example: 28×28 image, 3×3 filter, no padding, stride 1 → (28−3)/1 + 1 = **26×26**

### c) Activation (ReLU)
Turns negative values to 0. Adds non-linearity.

### d) Pooling Layer
Makes the feature map smaller, keeps the important information.

```
   Max Pooling (2x2, stride 2)

   ┌─────┬─────┐
   │ 1 3 │ 2 1 │            ┌─────┐
   │ 4 6 │ 5 0 │    ──►     │ 6 5 │
   ├─────┼─────┤            │ 8 9 │
   │ 7 8 │ 9 2 │            └─────┘
   │ 1 0 │ 3 4 │      (take the biggest number in each box)
   └─────┴─────┘
```

- **Max pooling** – takes the biggest value (most common).
- **Average pooling** – takes the average.

### e) Flatten + Fully Connected (Dense)
Flatten turns the 2D maps into one long list. Dense layers (a normal ANN) then make the final decision.

---

## 4. Small Code Example (Keras)

```python
from tensorflow import keras
from tensorflow.keras import layers

model = keras.Sequential([
    layers.Conv2D(32, (3,3), activation="relu", input_shape=(28,28,1)),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(64, (3,3), activation="relu"),
    layers.MaxPooling2D((2,2)),
    layers.Flatten(),
    layers.Dense(64, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(10, activation="softmax")   # 10 classes (digits 0-9)
])

model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
```

---

## 5. Famous CNN Models

| Model | Year | Known for |
|---|---|---|
| LeNet-5 | 1998 | First popular CNN (digits) |
| AlexNet | 2012 | Made deep learning famous (ImageNet win) |
| VGG16 | 2014 | Simple design, many 3×3 layers |
| ResNet | 2015 | "Skip connections" – allows very deep networks |
| MobileNet / EfficientNet | 2017+ | Small and fast (phones) |

**Transfer learning:** take one of these pre-trained models and re-train only the last layers on your own data. Saves time and works well with small data.

---

## 6. Quick Summary

- CNN = **Conv → ReLU → Pool** (repeat) → **Flatten → Dense → Output**.
- Filters find patterns; pooling shrinks size; dense layers decide.
- Uses **fewer weights** than ANN and understands **position** of pixels.
- Best for **images and video**.

---

## 7. Interview Questions (with simple answers)

**Q1. What is a CNN?**
A neural network designed for images. It uses filters to find patterns like edges and shapes, then classifies the image.

**Q2. Why use a CNN instead of an ANN for images?**
A CNN needs far fewer weights (filters are shared) and keeps the position relationship between pixels. An ANN would be huge and lose that information.

**Q3. What is a filter (kernel)?**
A small matrix (like 3×3) that slides over the image to detect one kind of pattern. Its values are learned during training.

**Q4. What is a feature map?**
The output you get after a filter slides over the image. It shows where that pattern appears.

**Q5. What are stride and padding?**
Stride = how far the filter moves each step. Padding = adding zeros around the image to control output size and protect edge pixels.

**Q6. What is pooling and why is it used?**
It shrinks the feature map (e.g. max pooling keeps the largest value). It reduces computation and makes the model less sensitive to small shifts in the image.

**Q7. Calculate the output size: 32×32 input, 5×5 filter, padding 0, stride 1.**
(32 − 5 + 0) / 1 + 1 = **28×28**.

**Q8. What does the Flatten layer do?**
It converts the 2D feature maps into a 1D list so they can go into Dense layers.

**Q9. What is transfer learning?**
Using a model already trained on a big dataset (like ImageNet) and fine-tuning it for your task. Good when you have little data.

**Q10. What is a skip connection in ResNet?**
A shortcut that adds a layer's input directly to its output. It helps gradients flow back, so very deep networks can train without the vanishing gradient problem.

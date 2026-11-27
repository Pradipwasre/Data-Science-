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

## 4. Mini PyTorch Code

The same **5-step PyTorch recipe** as the ANN. Only the model layers change:

```
1. Data       → images as tensors of shape (batch, channels, height, width)
2. Model      → Conv2d / MaxPool2d layers + Flatten + Linear layers
3. Loss + Optimizer
4. Train loop → forward → loss → zero_grad → backward → step
5. Predict    → argmax gives the predicted class
```

**Example:** classify 28×28 grayscale images into 10 classes (like digits 0–9).

```python
import torch
from torch import nn

torch.manual_seed(42)

# 1. Data: 64 fake grayscale images, 28x28, 10 classes (like digits 0-9)
X = torch.rand(64, 1, 28, 28)        # (batch, channels, height, width)
y = torch.randint(0, 10, (64,))      # class labels

# 2. Model: [Conv -> ReLU -> Pool] x2 -> Flatten -> Dense
class CNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3),   # 28x28 -> 26x26
            nn.ReLU(),
            nn.MaxPool2d(2),                   # 26x26 -> 13x13
            nn.Conv2d(32, 64, kernel_size=3),  # 13x13 -> 11x11
            nn.ReLU(),
            nn.MaxPool2d(2)                    # 11x11 -> 5x5
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),                      # 64*5*5 = 1600 numbers
            nn.Linear(64 * 5 * 5, 64),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(64, 10)                  # 10 class scores
        )

    def forward(self, x):
        return self.classifier(self.features(x))

model = CNN()

# 3. Loss and optimizer
loss_fn = nn.CrossEntropyLoss()      # softmax + cross-entropy in one
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# 4. Training loop
for epoch in range(20):
    y_pred = model(X)
    loss = loss_fn(y_pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

# 5. Predict the class of the first image
model.eval()
with torch.inference_mode():
    predicted_class = model(X[:1]).argmax(dim=1)

print(f"Output shape: {tuple(model(X).shape)} | Loss: {loss.item():.3f} | Predicted class: {predicted_class.item()}")
```

**Output:**
```
Output shape: (64, 10) | Loss: 2.237 | Predicted class: 4
```
(The data is random, so the loss stays high. With real images like MNIST, it drops quickly.)

**How the code maps to the CNN structure:**

| CNN idea | PyTorch code |
|---|---|
| Convolution layer (filters) | `nn.Conv2d(in_channels, out_channels, kernel_size)` |
| Activation | `nn.ReLU()` |
| Max pooling | `nn.MaxPool2d(2)` |
| Flatten | `nn.Flatten()` |
| Dense / fully connected | `nn.Linear(in, out)` |
| Softmax + multi-class loss | `nn.CrossEntropyLoss()` |

> ⚠️ PyTorch wants images as **(channels, height, width)**, with channels **first**. TensorFlow uses channels last.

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
A CNN is a neural network built for images and other grid-like data. Instead of looking at all pixels at once, it slides small filters over the image to find simple patterns like edges first, then bigger patterns like shapes, and finally whole objects. The last dense layers use these patterns to classify the image.
- **Example:** a CNN looks at an X-ray and predicts "pneumonia" or "normal".

**Q2. Why use a CNN instead of an ANN for images?**
An ANN connects every pixel to every neuron, so even a small image needs millions of weights, and it ignores which pixels are next to each other. A CNN reuses the same small filter across the whole image, so it needs far fewer weights and keeps the spatial information. This makes it faster, smaller and more accurate on images.
- **Example:** a 224×224×3 image has about 150,000 inputs. A 3×3 filter on 3 channels has only 27 weights + 1 bias, reused everywhere.

**Q3. What is a filter (kernel)?**
A filter is a small grid of numbers (like 3×3) that slides across the image. At each position it multiplies its numbers with the pixels below and adds them up. Each filter learns to detect one kind of pattern, and its values are learned during training.
- **Example:** one filter may learn to find vertical edges, another horizontal edges. In PyTorch, `nn.Conv2d(1, 32, 3)` creates 32 such 3×3 filters.

**Q4. What is a feature map?**
A feature map is the output you get after one filter has slid over the whole image. It shows where in the image that filter's pattern appears: high values mean a strong match. One convolution layer with many filters creates many feature maps.
- **Example:** a "vertical edge" filter on a photo of a door gives a feature map that lights up along the door's sides.

**Q5. What are stride and padding?**
Stride is how many pixels the filter jumps each step: a bigger stride gives a smaller output. Padding adds a border of zeros around the image so the edge pixels are covered properly and the output size can stay the same.
- **Example:** `nn.Conv2d(3, 16, kernel_size=3, stride=1, padding=1)` keeps a 32×32 image at 32×32.

**Q6. What is pooling and why is it used?**
Pooling shrinks the feature maps while keeping the most important information. Max pooling takes the biggest value from each small window. This reduces computation, helps prevent overfitting, and makes the model care less about the exact position of a pattern.
- **Example:** `nn.MaxPool2d(2)` turns a 26×26 feature map into 13×13.

**Q7. Calculate the output size: 32×32 input, 5×5 filter, padding 0, stride 1.**
Use the formula `(N − F + 2P) / S + 1`, where N is input size, F is filter size, P is padding and S is stride. Put in the values: (32 − 5 + 0) / 1 + 1 = 28. So the output is **28×28**.
- **Example:** with padding 2 instead: (32 − 5 + 4) / 1 + 1 = 32, so the size stays 32×32.

**Q8. What does the Flatten layer do?**
Convolution and pooling layers give 3D outputs (channels × height × width), but dense layers need a simple 1D list of numbers. Flatten just lines up all the values into one long list without changing them. It is the bridge between the "feature finding" part and the "decision" part.
- **Example:** an output of shape 64×5×5 becomes a list of 1,600 numbers with `nn.Flatten()`.

**Q9. What is transfer learning?**
Transfer learning means taking a model already trained on a huge dataset (like ImageNet with millions of images) and reusing it for your own task. Usually you keep the early layers, which already know edges and shapes, and only re-train the last layer. This saves time and works well even with little data.
- **Example:** load `torchvision.models.resnet18(weights="DEFAULT")`, replace its last layer with `nn.Linear(512, 2)`, and train it to tell cats from dogs.

**Q10. What is a skip connection in ResNet?**
A skip connection is a shortcut that adds a block's input directly to its output: `output = layer(x) + x`. This gives gradients an easy path backward, so very deep networks (50 or 100+ layers) can still train without the vanishing gradient problem. It also lets a block learn "only the change" it needs to add.
- **Example:** ResNet-50 has 50 layers and trains well because of skip connections. Without them, a plain network that deep often performs worse than a shallow one.

# ANN – Artificial Neural Network

## 1. What is an ANN?

An ANN is a computer model that learns from data, a bit like the human brain.
It is made of small units called **neurons**, connected in **layers**.

> Simple idea: give it inputs → it does some math → it gives an output.
> If the output is wrong, it fixes itself a little. Repeat many times.

**Used for:** tabular data (Excel-like data), price prediction, spam yes/no, loan approval, etc.

---

## 2. The Structure of an ANN

```
   INPUT LAYER        HIDDEN LAYER(S)       OUTPUT LAYER
   (your data)        (learning happens)    (the answer)

     x1  ○ ───────┐
                  ├──►  ○ ──────┐
     x2  ○ ───────┤             ├──►   ○   →  ŷ (prediction)
                  ├──►  ○ ──────┤
     x3  ○ ───────┘             │
                        ○ ──────┘

   Every neuron is connected to every neuron in the next layer
   (this is called a "Fully Connected" or "Dense" layer).
```

| Layer | What it does | Example |
|---|---|---|
| **Input layer** | Takes the features | Age, salary, city |
| **Hidden layer(s)** | Finds patterns in the data | "High salary + young = likely buyer" |
| **Output layer** | Gives the final answer | 0 or 1, or a number |

---

## 3. Inside One Neuron

```
   x1 ──(w1)──┐
   x2 ──(w2)──┼──►  [ Sum: z = w1·x1 + w2·x2 + w3·x3 + b ]  ──►  [ Activation f(z) ]  ──►  output
   x3 ──(w3)──┘
```

- **Inputs (x):** the numbers coming in.
- **Weights (w):** how important each input is. The model learns these.
- **Bias (b):** an extra number that shifts the result up or down.
- **Activation function:** decides how much the neuron "fires".

---

## 4. Activation Functions (the common ones)

| Name | Output range | Where to use |
|---|---|---|
| **ReLU** | 0 to ∞ (negative → 0) | Hidden layers (most popular) |
| **Sigmoid** | 0 to 1 | Output for yes/no (binary) |
| **Softmax** | probabilities that add up to 1 | Output for many classes |
| **Tanh** | -1 to 1 | Hidden layers (older choice) |
| **Linear** | any number | Output for regression (price, salary) |

Without activation functions, the network can only learn straight lines.
With them, it can learn curves and complex patterns.

---

## 5. How an ANN Learns (Training Loop)

```
   ┌──────────────────────────────────────────────────────┐
   │ 1. Forward pass   → input goes through, get ŷ        │
   │ 2. Loss           → compare ŷ with real y (error)    │
   │ 3. Backpropagation→ find which weights caused error  │
   │ 4. Update weights → Gradient Descent fixes them      │
   └───────────────────────── repeat (epochs) ────────────┘
```

- **Loss function:** measures how wrong the model is.
  - MSE → for regression
  - Binary Cross-Entropy → for yes/no
  - Categorical Cross-Entropy → for many classes
- **Optimizer:** the method to update weights (SGD, **Adam** is most common).
- **Learning rate:** size of each correction step. Too big = jumps around. Too small = very slow.
- **Epoch:** one full pass over all training data.
- **Batch size:** how many rows the model sees before one update.

---

## 6. Mini PyTorch Code

Every PyTorch model follows the same **5-step recipe**:

```
1. Data       → turn data into tensors
2. Model      → a class with __init__ (the layers) and forward (how data flows)
3. Loss + Optimizer
4. Train loop → forward → loss → zero_grad → backward → step   (repeat)
5. Predict    → model.eval() + torch.inference_mode()
```

**Example:** predict if a person will buy (1) or not (0) from 3 features.

```python
import torch
from torch import nn

torch.manual_seed(42)

# 1. Data: 100 people, 3 features each (age, salary, city score) -> buys (1) or not (0)
X = torch.rand(100, 3)
y = (X.sum(dim=1) > 1.5).float().unsqueeze(1)   # shape (100, 1)

# 2. Model: Input(3) -> Hidden(16) -> Hidden(8) -> Output(1)
class ANN(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(3, 16), nn.ReLU(),
            nn.Linear(16, 8), nn.ReLU(),
            nn.Linear(8, 1)          # raw score (logit)
        )

    def forward(self, x):
        return self.layers(x)

model = ANN()

# 3. Loss and optimizer
loss_fn = nn.BCEWithLogitsLoss()     # sigmoid + binary cross-entropy in one
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

# 4. Training loop
for epoch in range(200):
    y_pred = model(X)                # forward pass
    loss = loss_fn(y_pred, y)        # how wrong?
    optimizer.zero_grad()            # clear old gradients
    loss.backward()                  # backpropagation
    optimizer.step()                 # update weights

# 5. Predict
model.eval()
with torch.inference_mode():
    probs = torch.sigmoid(model(X))
    accuracy = ((probs > 0.5).float() == y).float().mean()

print(f"Final loss: {loss.item():.3f} | Accuracy: {accuracy.item():.2f}")
```

**Output:**
```
Final loss: 0.009 | Accuracy: 1.00
```

**How the code maps to the ANN structure:**

| ANN idea | PyTorch code |
|---|---|
| Dense (fully connected) layer | `nn.Linear(in, out)` |
| Activation | `nn.ReLU()` |
| Sigmoid output + binary loss | `nn.BCEWithLogitsLoss()` |
| Backpropagation | `loss.backward()` |
| Gradient descent update | `optimizer.step()` |

> 💡 `nn.Linear(3, 16)` holds the **weights and bias** for you. PyTorch learns them during training.

---

## 7. Common Problems and Fixes

| Problem | Meaning | Fix |
|---|---|---|
| **Overfitting** | Great on train data, bad on new data | Dropout, more data, early stopping, L2 regularization |
| **Underfitting** | Bad on both | More layers/neurons, train longer |
| **Vanishing gradient** | Early layers stop learning | Use ReLU, good weight init, BatchNorm |

---

## 8. Quick Summary

- ANN = layers of neurons: **Input → Hidden → Output**.
- Each neuron: **weights × inputs + bias → activation**.
- It learns by **forward pass → loss → backprop → update**.
- Best for **tabular data**. For images use CNN, for sequences use RNN.

---

## 9. Interview Questions (with simple answers)

**Q1. What is an Artificial Neural Network?**
An ANN is a model made of layers of small units called neurons. Each neuron takes numbers in, multiplies them by weights, adds a bias, and passes the result through an activation function. The network learns by changing these weights again and again until its predictions become correct.
- **Example:** an ANN takes a customer's age, salary and city and predicts "will buy" or "will not buy".

**Q2. What are weights and bias?**
Weights decide how important each input is: a big weight means the input has a big effect on the output. Bias is an extra number added at the end, so the neuron can still give a useful output even when all inputs are zero. Both are learned during training.
- **Example:** in house price prediction, the weight for "size" may become large, while the weight for "door colour" stays close to zero.

**Q3. Why do we need activation functions?**
Without activation functions, every layer only does simple multiply-and-add maths. Stacking many such layers is still just one straight-line model. Activation functions add non-linearity (curves), so the network can learn complex patterns.
- **Example:** separating points in a circle shape from points outside it is impossible with only straight lines, but easy with ReLU layers.

**Q4. Why is ReLU so popular?**
ReLU is very simple: it keeps positive numbers and turns negative numbers into 0. It is fast to compute, and its gradient does not shrink for positive values, so deep networks train faster and avoid the vanishing gradient problem better than sigmoid or tanh.
- **Example:** ReLU(5) = 5, ReLU(-3) = 0. In PyTorch: `nn.ReLU()`.

**Q5. What is backpropagation?**
After the model makes a prediction, we measure the error with a loss function. Backpropagation sends this error backward through the network and uses the chain rule to calculate how much each weight caused the error. These values (gradients) tell us how to change each weight.
- **Example:** in PyTorch, one line does this for every weight: `loss.backward()`.

**Q6. What is gradient descent?**
Gradient descent is the method that actually updates the weights. It moves each weight a small step in the direction that lowers the loss. The step size is controlled by the learning rate. Repeating this many times slowly brings the model to good weights.
- **Example:** like walking down a hill in fog by always stepping in the downhill direction. In PyTorch: `optimizer.step()`.

**Q7. What is the difference between epoch, batch, and iteration?**
A batch is a small group of rows the model sees at once. One iteration is one weight update using one batch. One epoch is when the model has seen the full dataset once.
- **Example:** 1,000 rows with batch size 100 → 10 iterations make 1 epoch.

**Q8. Sigmoid vs Softmax – when to use which?**
Sigmoid squeezes one number into a probability between 0 and 1, so it is used for yes/no (binary) problems. Softmax turns a list of scores into probabilities that add up to 1, so it is used when there are many classes and only one is correct.
- **Example:** spam or not spam → sigmoid. Digit 0 to 9 → softmax. (In PyTorch, `BCEWithLogitsLoss` and `CrossEntropyLoss` apply these for you.)

**Q9. What is overfitting and how do you stop it?**
Overfitting means the model memorises the training data, including its noise, so it scores very well in training but badly on new data. We fix it with more data, dropout, early stopping, regularization, or a smaller model.
- **Example:** 99% training accuracy but only 70% test accuracy is a clear sign of overfitting.

**Q10. What is dropout?**
Dropout randomly switches off some neurons during each training step. This forces the network not to depend on any single neuron, so it learns more general patterns. Dropout is turned off automatically during prediction when we call `model.eval()`.
- **Example:** `nn.Dropout(0.3)` turns off 30% of the neurons in that layer at each training step.

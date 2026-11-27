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

## 6. Small Code Example (Keras)

```python
from tensorflow import keras
from tensorflow.keras import layers

model = keras.Sequential([
    layers.Dense(16, activation="relu", input_shape=(3,)),  # hidden layer 1
    layers.Dense(8,  activation="relu"),                     # hidden layer 2
    layers.Dense(1,  activation="sigmoid")                   # output (yes/no)
])

model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train, epochs=20, batch_size=32, validation_split=0.2)
```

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
A model made of layers of connected neurons that learns patterns from data by adjusting weights.

**Q2. What are weights and bias?**
Weights tell how important each input is. Bias is an extra value that shifts the output so the model is more flexible.

**Q3. Why do we need activation functions?**
They add non-linearity. Without them, many layers would act like one straight-line model and could not learn complex patterns.

**Q4. Why is ReLU so popular?**
It is simple and fast (max(0, x)), and it reduces the vanishing gradient problem, so deep networks train better.

**Q5. What is backpropagation?**
The method that sends the error backward through the network to calculate how much each weight should change.

**Q6. What is gradient descent?**
An optimization method that changes weights step by step in the direction that lowers the loss.

**Q7. What is the difference between epoch, batch, and iteration?**
Epoch = one full pass over the data. Batch = a small group of rows. Iteration = one weight update (one batch).

**Q8. Sigmoid vs Softmax – when to use which?**
Sigmoid for binary output (one probability). Softmax for multi-class output (probabilities for each class that add to 1).

**Q9. What is overfitting and how do you stop it?**
The model memorizes training data and fails on new data. Use dropout, early stopping, regularization, or more data.

**Q10. What is dropout?**
During training, it randomly turns off some neurons. This stops the model from depending too much on any one neuron and reduces overfitting.

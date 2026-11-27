# RNN – Recurrent Neural Network

## 1. What is an RNN?

An RNN is a neural network made for **sequence data** — data where the **order matters**.
It has a **memory**: it remembers what it saw before and uses it for the next step.

> Simple idea: to understand the last word of a sentence, you need to remember the earlier words.
> An RNN reads one word at a time and keeps a small "memory note" as it goes.

**Used for:** text, next-word prediction, sentiment analysis, speech, stock prices, weather (time series).

**Why not a normal ANN?**
An ANN treats every input separately and needs a fixed input size. It has no memory of order.
"Dog bites man" and "Man bites dog" would look the same to it.

---

## 2. The Structure of an RNN

**Folded view (one cell that loops back on itself):**

```
              ┌──────┐
              │      │  hidden state h (memory)
              ▼      │
   x_t ──►  [ RNN cell ] ──► y_t
                  │
                  └──── loops back for the next step
```

**Unfolded view (same cell repeated over time):**

```
   h0 ──► [ RNN ] ──h1──► [ RNN ] ──h2──► [ RNN ] ──h3──► ...
            ▲   │           ▲   │           ▲   │
            │   ▼           │   ▼           │   ▼
           x1   y1         x2   y2         x3   y3
         "I"             "love"          "India"

   The SAME weights are used at every time step.
```

| Part | Meaning |
|---|---|
| **x_t** | Input at time step t (e.g. one word) |
| **h_t** | Hidden state = memory carried forward |
| **y_t** | Output at time step t |
| **Shared weights** | Same weights reused at every step |

**The math in one line:**
`h_t = tanh( W_x · x_t + W_h · h_(t-1) + b )`
→ new memory = mix of (current input) + (old memory).

---

## 3. Types of RNN (by input/output shape)

```
 One-to-One     One-to-Many      Many-to-One       Many-to-Many
   x → y        x → y y y        x x x → y         x x x → y y y

 (normal ANN)   Image caption    Sentiment of a    Translation,
                (1 image →       review (many      Named-entity
                 many words)     words → +/-)      tagging
```

---

## 4. The Big Problem: Vanishing Gradient

In long sequences, the error signal gets multiplied many times while going backward
(**Backpropagation Through Time – BPTT**). It becomes tiny, so the RNN **forgets early words**.

> "I grew up in **France** … (50 words later) … so I speak fluent ___."
> A simple RNN may forget "France".

Solution → **LSTM** and **GRU**.

---

## 5. LSTM – Long Short-Term Memory

LSTM adds a **cell state** (a long-term memory "conveyor belt") and **3 gates** that decide what to keep.

```
            ┌──────────────── Cell state C (long-term memory) ───────────────►
            │        ×  (forget)            +  (add new)
            │        ▲                      ▲
   h_(t-1) ─┤   [Forget gate]   [Input gate × candidate]   [Output gate] ──► h_t
   x_t ─────┘
```

| Gate | Simple job |
|---|---|
| **Forget gate** | What old memory should I throw away? |
| **Input gate** | What new information should I store? |
| **Output gate** | What should I output right now? |

Gates use **sigmoid** (0 = block, 1 = let through).

## 6. GRU – Gated Recurrent Unit

A simpler, faster version of LSTM with **2 gates**:
- **Update gate** – how much old memory to keep.
- **Reset gate** – how much old memory to forget when making new memory.

| | Simple RNN | LSTM | GRU |
|---|---|---|---|
| Gates | 0 | 3 | 2 |
| Long memory | Poor | Very good | Good |
| Speed | Fast | Slower | Faster than LSTM |

**Bidirectional RNN:** reads the sequence forward **and** backward, so each word sees both past and future context.

---

## 7. Small Code Example (Keras – sentiment analysis)

```python
from tensorflow import keras
from tensorflow.keras import layers

model = keras.Sequential([
    layers.Embedding(input_dim=10000, output_dim=64),  # words → vectors
    layers.LSTM(64),                                   # reads the sequence
    layers.Dense(1, activation="sigmoid")              # positive / negative
])

model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train, epochs=5, batch_size=32, validation_split=0.2)
```

Swap `layers.LSTM` with `layers.SimpleRNN` or `layers.GRU` to try the others.

---

## 8. Quick Summary

- RNN = network with **memory** for **ordered data**.
- Same cell repeats over time, passing a **hidden state**.
- Simple RNN forgets long-term info (**vanishing gradient**).
- **LSTM** (3 gates) and **GRU** (2 gates) fix this.
- Today, **Transformers** (attention) are often used for long text, but RNNs are still key to understand.

---

## 9. Interview Questions (with simple answers)

**Q1. What is an RNN?**
A neural network for sequence data. It keeps a hidden state (memory) so earlier inputs affect later outputs.

**Q2. How is an RNN different from an ANN?**
An ANN has no memory and a fixed input size. An RNN processes data step by step, reuses the same weights, and remembers past steps.

**Q3. What is the hidden state?**
A vector that stores a summary of everything the RNN has seen so far. It is passed to the next time step.

**Q4. What is Backpropagation Through Time (BPTT)?**
Backpropagation applied to the unfolded RNN, going back through every time step to update the shared weights.

**Q5. What is the vanishing gradient problem in RNNs?**
Gradients get smaller and smaller as they go back through many steps, so the network cannot learn long-term dependencies.

**Q6. What is the exploding gradient problem and its fix?**
Gradients become very large and training becomes unstable. Fix it with **gradient clipping** (limit the gradient size).

**Q7. How does LSTM solve the vanishing gradient problem?**
It has a cell state that carries information with little change, and gates that control what to forget, add, and output. This lets gradients flow over long sequences.

**Q8. Name the three gates of LSTM.**
Forget gate, Input gate, Output gate.

**Q9. LSTM vs GRU – which to choose?**
GRU is simpler and faster with fewer parameters. LSTM can be slightly better on very long or complex sequences. Try both; GRU is a good first choice for small data.

**Q10. What is a Bidirectional RNN?**
Two RNNs: one reads left-to-right, the other right-to-left. Their outputs are combined, so each step knows both past and future context. Useful in text tasks like named-entity recognition.

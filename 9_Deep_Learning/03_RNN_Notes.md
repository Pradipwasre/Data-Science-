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

## 7. Mini PyTorch Code (Sentiment Analysis)

The same **5-step PyTorch recipe** as the ANN and CNN. Only the model layers change:

```
1. Data       → sentences as word-id tensors of shape (batch, sequence length)
2. Model      → Embedding (word → vector) + LSTM (reads in order) + Linear (decides)
3. Loss + Optimizer
4. Train loop → forward → loss → zero_grad → backward → step
5. Predict    → sigmoid gives the "positive" probability
```

**Example:** predict if a movie review is positive (1) or negative (0).

```python
import torch
from torch import nn

torch.manual_seed(42)

# 1. Data: 32 reviews, each 20 words long (words already turned into numbers)
vocab_size = 1000
X = torch.randint(0, vocab_size, (32, 20))      # (batch, sequence length)
y = torch.randint(0, 2, (32, 1)).float()        # 1 = positive, 0 = negative

# 2. Model: Embedding -> LSTM -> Dense
class SentimentRNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, 64)          # word id -> vector of 64
        self.lstm = nn.LSTM(input_size=64, hidden_size=64, batch_first=True)
        self.fc = nn.Linear(64, 1)

    def forward(self, x):
        x = self.embedding(x)              # (32, 20)     -> (32, 20, 64)
        output, (h_n, c_n) = self.lstm(x)  # h_n = memory after the LAST word
        return self.fc(h_n[-1])            # (32, 64)     -> (32, 1)

model = SentimentRNN()

# 3. Loss and optimizer
loss_fn = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# 4. Training loop
for epoch in range(30):
    y_pred = model(X)
    loss = loss_fn(y_pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

# 5. Predict the first review
model.eval()
with torch.inference_mode():
    prob = torch.sigmoid(model(X[:1]))

print(f"Loss: {loss.item():.3f} | Positive probability: {prob.item():.2f}")
```

**Output:**
```
Loss: 0.305 | Positive probability: 0.67
```

**How the code maps to the RNN structure:**

| RNN idea | PyTorch code |
|---|---|
| Words → vectors | `nn.Embedding(vocab_size, 64)` |
| RNN / LSTM / GRU cell | `nn.RNN(...)` / `nn.LSTM(...)` / `nn.GRU(...)` |
| Hidden state h_t (short-term memory) | `h_n` |
| Cell state C (LSTM long-term memory) | `c_n` |
| Many-to-one output | use only the **last** hidden state `h_n[-1]` |
| Bidirectional | `nn.LSTM(..., bidirectional=True)` |

> 💡 To try a simple RNN or GRU, change `nn.LSTM` to `nn.RNN` or `nn.GRU`. These return `output, h_n` (no `c_n`), so write `output, h_n = self.rnn(x)`.
> `batch_first=True` means the input shape is **(batch, sequence, features)**.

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
An RNN is a neural network made for sequence data, where the order of the data matters. It reads the input one step at a time and keeps a hidden state, which works like a short memory of what it has seen so far. This memory lets earlier words or values affect the later outputs.
- **Example:** reading "The movie was not good" word by word, the RNN remembers "not" when it reaches "good" and predicts negative.

**Q2. How is an RNN different from an ANN?**
An ANN looks at all inputs at once, needs a fixed input size and has no memory of order. An RNN processes data step by step, uses the same weights at every step, and passes its memory forward. So it can handle sequences of different lengths and understand order.
- **Example:** for an ANN, "dog bites man" and "man bites dog" can look the same. An RNN sees that the order is different.

**Q3. What is the hidden state?**
The hidden state is a vector of numbers that stores a summary of everything the RNN has read so far. At each step it is updated using the new input and the old hidden state, then passed to the next step. The final hidden state is often used to make the prediction.
- **Example:** in PyTorch, `output, h_n = nn.RNN(...)(x)`. Here `h_n` is the hidden state after the last word.

**Q4. What is Backpropagation Through Time (BPTT)?**
To train an RNN, we "unfold" it into a chain of copies, one per time step, all sharing the same weights. BPTT is normal backpropagation applied to this unfolded chain: the error travels back through every time step, and the gradients from all steps are added up to update the shared weights.
- **Example:** for a 20-word sentence, the error flows back through 20 steps. In PyTorch, `loss.backward()` does BPTT automatically.

**Q5. What is the vanishing gradient problem in RNNs?**
During BPTT the gradient is multiplied again and again at each time step. If these numbers are smaller than 1, the gradient becomes almost zero after many steps. Then the early steps get almost no learning signal, so the RNN forgets long-term information.
- **Example:** "I was born in **Japan** … (40 words) … I speak fluent ___". A simple RNN may forget "Japan" and fail to predict "Japanese".

**Q6. What is the exploding gradient problem and its fix?**
This is the opposite problem: when the multiplied numbers are bigger than 1, the gradient grows very large. The weights then jump wildly, and the loss may become NaN. The common fix is gradient clipping, which caps the gradient size before the weight update.
- **Example:** in PyTorch, add `torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)` between `loss.backward()` and `optimizer.step()`.

**Q7. How does LSTM solve the vanishing gradient problem?**
LSTM adds a cell state, a separate "memory line" that runs through all time steps with only small, controlled changes. Gates decide what to forget, what to add and what to output. Because information and gradients can flow along this line without being squashed at every step, the LSTM can remember things over long sequences.
- **Example:** an LSTM can keep the subject "The keys" in memory to choose "are" instead of "is" in "The keys to the old cabinet **are** on the table".

**Q8. Name the three gates of LSTM.**
The forget gate decides which old memory to throw away. The input gate decides which new information to store in the cell state. The output gate decides what part of the memory to output as the hidden state. Each gate uses a sigmoid, so its values are between 0 (block) and 1 (let through).
- **Example:** when a new sentence starts with a new subject, the forget gate can clear the old subject from memory.

**Q9. LSTM vs GRU – which to choose?**
GRU is a simpler version of LSTM with only 2 gates and no separate cell state, so it has fewer parameters and trains faster. LSTM has 3 gates and can be a little better on very long or complex sequences. In practice, try both and keep the one that does better on your validation data.
- **Example:** for a small dataset of short tweets, start with `nn.GRU`. For long documents or speech, try `nn.LSTM`.

**Q10. What is a Bidirectional RNN?**
A Bidirectional RNN runs two RNNs on the same sequence: one reads from left to right, and the other from right to left. Their outputs are joined, so every step knows both the words before it and the words after it. This helps when the meaning depends on the future context too.
- **Example:** in "He said **Apple** released a new phone", the later words show that "Apple" is a company, not a fruit. In PyTorch: `nn.LSTM(64, 64, batch_first=True, bidirectional=True)`.

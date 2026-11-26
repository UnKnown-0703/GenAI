# Week 2 Experiment: Multi-Head Self-Attention (4x4 Matrix Inspection Edition)

## Objective
To implement, inspect, and understand step-by-step matrix computations of Scaled Dot-Product Attention and Multi-Head Self-Attention (MHA) using an interpretable $d_{\text{model}} = 4$ configuration.

---

## 1. Mathematical Formulation

### 1.1 Scaled Dot-Product Attention
Given Query ($Q$), Key ($K$), and Value ($V$) matrices:
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}} + M\right) V$$

- **Raw Dot-Product Scores**: $Q K^T$ measures pairwise similarities between sequence tokens.
- **Scaling Factor**: $\frac{1}{\sqrt{d_k}}$ stabilizes gradients as dimensions grow.
- **Causal Mask ($M$)**: Upper triangular mask (future tokens set to $-\infty$) preventing information leakage from future tokens.
- **Softmax**: Converts scores into attention probabilities row-wise ($\sum_j \text{weight}_{i, j} = 1.00$).
- **Context Output**: Weighted sum of Value vectors ($\text{Weights} \times V$).

### 1.2 Multi-Head Attention ($d_{\text{model}} = 4$)
Projections map input $X$ into Query, Key, and Value spaces with $4 \times 4$ weight matrices ($W_q, W_k, W_v, W_o$):
- $Q = X W_q$
- $K = X W_k$
- $V = X W_v$
- Per-head attention with dimension $d_k = d_{\text{model}} / \text{n\_heads}$ (supported: 1, 2, or 4 heads)
- Output projection: $Z = \text{Concat}(\text{head}_1, \dots, \text{head}_h) W_o$

---

## 2. Project Files

- **`attention_scratch.py`** (and **`complete_attention.py`**):
  - Interactive terminal lab experiment with $4 \times 4$ matrix inspections.
  - Formatted matrix prints displaying:
    - Input Matrix $X$ (Token embeddings + sinusoidal positional signal)
    - Weight matrices: $W_q$, $W_k$, $W_v$, $W_o$
    - Projected matrices: $Q$, $K$, $V$
    - Raw dot products ($Q K^T$)
    - Scaled and masked score matrices $S$
    - Softmax attention weight distribution (with row-sum check $= 1.00$)
    - Attention outputs per head and concatenated output
    - Final projected output $Z$
  - Dynamic user prompts, configurable head counts (1, 2, or 4), and causal mask toggle.

---

## 3. How to Run

From PowerShell in this directory:
```powershell
python attention_scratch.py
```
Or:
```powershell
python complete_attention.py
```

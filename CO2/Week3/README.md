# Week 3 Experiment (Week 9): Attention Visualization (BERT vs. GPT-2)

## Objective
Extract, inspect, and visualize self-attention weight matrices from two contrasting Transformer architectures on the pronoun-resolution sentence:
> `"The animal didn't cross the street because it was too tired."`

- **BERT (`bert-base-uncased`)**: Encoder-only bidirectional self-attention (full matrix).
- **GPT-2 (`gpt2`)**: Decoder-only causal self-attention (lower-triangular masked matrix).

---

## Project Files
- `visualization_attention.py`: Loads `bert-base-uncased` and `gpt2` with `attn_implementation="eager"` and `output_attentions=True`, extracts attention tensors, and saves two high-DPI heatmap visualizations:
  - `bert_vs_gpt2_attention.png`: Side-by-side comparison of Layer 6, Head 4 (`layer_idx=5`, `head_idx=3`).
  - `bert_multihead_grid.png`: 2x2 grid of the first 4 attention heads in BERT Layer 1.
- `requirements.txt`: Required Python dependencies (`torch`, `transformers`, `numpy`, `matplotlib`, `seaborn`).

---

## How to Run (Windows PowerShell)
```powershell
.venv\Scripts\Activate.ps1
python visualization_attention.py
```

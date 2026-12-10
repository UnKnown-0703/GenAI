import os
import torch
import numpy as np
import matplotlib.pyplot as plt
from transformers import AutoTokenizer, AutoModel

# Note: In newer Hugging Face Transformers versions (v4.45+), SDPA/FlashAttention
# does not return attention weights unless attn_implementation="eager" is specified.
def extract_attention(model_id: str, sentence: str):
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModel.from_pretrained(
        model_id,
        output_attentions=True,
        attn_implementation="eager"
    )
    model.eval()

    inputs = tokenizer(sentence, return_tensors="pt")
    # Disable gradient computation for inference, reducing memory consumption and speeding up the forward pass.
    with torch.no_grad():
        outputs = model(**inputs)

    # outputs.attentions is a tuple of length num_layers (12 for base models)
    # Each tensor has shape: (batch_size=1, num_heads=12, seq_len, seq_len)
    attentions = outputs.attentions
    raw_tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])

    # Clean GPT-2 BPE space marker ('Ġ') for readable axis labels
    clean_tokens = [tok.replace("Ġ", "·") for tok in raw_tokens]
    return attentions, clean_tokens


def plot_heatmap(ax, matrix, tokens, cmap: str, vmin=None, vmax=None, cbar_label: str = None):
    """Render an attention matrix heatmap using matplotlib (no seaborn/pandas required)."""
    im = ax.imshow(matrix, cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    ax.set_xticks(range(len(tokens)))
    ax.set_yticks(range(len(tokens)))
    ax.set_xticklabels(tokens, rotation=45, ha="right")
    ax.set_yticklabels(tokens)
    cbar = plt.colorbar(im, ax=ax)
    if cbar_label:
        cbar.set_label(cbar_label)


def main():
    output_dir = os.path.dirname(os.path.abspath(__file__))

    # Sentence designed to highlight pronoun resolution ("it" -> "animal" vs "street")
    sentence = "The animal didn't cross the street because it was too tired."

    bert_attn, bert_tokens = extract_attention("bert-base-uncased", sentence)
    gpt2_attn, gpt2_tokens = extract_attention("gpt2", sentence)

    print(f"BERT layers: {len(bert_attn)}, tensor shape per layer: {tuple(bert_attn[0].shape)}")
    print(f"GPT-2 layers: {len(gpt2_attn)}, tensor shape per layer: {tuple(gpt2_attn[0].shape)}")

    # -------------------------------------------------------------------------
    # Visualization 1: Side-by-Side Comparison (BERT Bidirectional vs GPT-2 Causal)
    # -------------------------------------------------------------------------
    layer_idx = 5   # Middle layer (0-indexed -> Layer 6)
    head_idx = 3    # Head 4

    bert_matrix = bert_attn[layer_idx][0, head_idx].numpy()
    gpt2_matrix = gpt2_attn[layer_idx][0, head_idx].numpy()

    fig, axes = plt.subplots(1, 2, figsize=(16, 6.5))

    plot_heatmap(
        axes[0],
        bert_matrix,
        bert_tokens,
        cmap="Blues",
        vmin=0,
        vmax=1,
        cbar_label="Attention Weight"
    )
    axes[0].set_title(
        f"BERT (Encoder-Only) — Layer {layer_idx+1}, Head {head_idx+1}\nBidirectional (Full Matrix)",
        fontsize=12,
        fontweight="bold"
    )
    axes[0].set_xlabel("Key Tokens (Attended To)")
    axes[0].set_ylabel("Query Tokens (Attending From)")
    axes[0].tick_params(axis="x", rotation=45)

    plot_heatmap(
        axes[1],
        gpt2_matrix,
        gpt2_tokens,
        cmap="Oranges",
        vmin=0,
        vmax=1,
        cbar_label="Attention Weight"
    )
    axes[1].set_title(
        f"GPT-2 (Decoder-Only) — Layer {layer_idx+1}, Head {head_idx+1}\nCausal Masked (Lower-Triangular Matrix)",
        fontsize=12,
        fontweight="bold"
    )
    axes[1].set_xlabel("Key Tokens (Attended To)")
    axes[1].set_ylabel("Query Tokens (Attending From)")
    axes[1].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    fig1_path = os.path.join(output_dir, "bert_vs_gpt2_attention.png")
    plt.savefig(fig1_path, dpi=300)
    print(f"Saved: {fig1_path}")
    plt.show()

    # -------------------------------------------------------------------------
    # Visualization 2: Multi-Head Grid (First 4 Heads of Layer 1 in BERT)
    # -------------------------------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(14, 11))
    for h in range(4):
        ax = axes[h // 2, h % 2]
        plot_heatmap(
            ax,
            bert_attn[0][0, h].numpy(),
            bert_tokens,
            cmap="YlGnBu"
        )
        ax.set_title(f"BERT Layer 1 — Head {h+1}", fontweight="bold")
        ax.tick_params(axis="x", rotation=45)

    plt.tight_layout()
    fig2_path = os.path.join(output_dir, "bert_multihead_grid.png")
    plt.savefig(fig2_path, dpi=300)
    print(f"Saved: {fig2_path}")
    plt.show()


if __name__ == "__main__":
    main()

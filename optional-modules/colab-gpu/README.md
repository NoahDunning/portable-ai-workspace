# Optional Module: Google Colab Cloud GPU Offload (`colab-mcp`)

> **Modular & Removable:** Plug this in while you have a paid **Google AI Pro** or **Google AI Ultra** plan (which include monthly NVIDIA cloud GPU compute units and Google AI Studio developer credits, subject to Google's current plan terms). If you ever cancel Google AI Pro later, simply remove the `colab-mcp` entry from your `mcp_config.json` — zero impact on the rest of your workspace.

## Prerequisites

- Paid Google AI Pro or Google AI Ultra plan with Colab cloud GPU compute units (check Google's current plan terms for exact monthly quotas and AI Studio credit limits).
- **Python + `uv`** installed locally (so `uvx` can launch the MCP server).
- Official Google repo: `https://github.com/googlecolab/colab-mcp` (Apache 2.0).

## MCP Configuration Snippet

Add to your harness's MCP config (e.g., `~/.gemini/config/mcp_config.json` in Antigravity, or Claude Code / Codex / Cursor MCP config):

```json
{
  "mcpServers": {
    "colab-mcp": {
      "command": "uvx",
      "args": ["git+https://github.com/googlecolab/colab-mcp"],
      "timeout": 30000
    }
  }
}
```

## Critical Operational Caveats

1. **Restart Session After OAuth:** After signing into Google for Colab MCP the first time, open a brand-new agent chat so the newly authenticated MCP server loads.
2. **Manual GPU Switch on `Scratchpad`:** Colab MCP opens a temporary `Scratchpad` tab defaulting to plain **CPU**. Click **`Runtime > Change runtime type`**, pick a GPU (T4, L4, A100, or H100), click **Save**, then tell the agent the GPU is ready.
3. **Always Delete Runtime When Finished:** Open **`Runtime > Manage sessions` -> `Disconnect and delete runtime`** right after finishing so idle GPUs don't drain your monthly compute units.
4. **Standing Rule Pattern (Optional):** Add to your project notes: *"Whenever I say 'my Colab GPU', run heavy Python simulations/training there instead of my local CPU and display checkpoints before final output."*

## Clean Unplug Instructions

Remove the `"colab-mcp"` block from `mcp_config.json` and restart your harness. No project files are affected.

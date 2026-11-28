# Long-Form StoryTree Fleet Orchestrator (`orchestrator/`)

Scale from 1 series to **10, 20, or 50+ multi-season series** via autonomous stage-gated API agents, preserving every intermediate tree node (`L0 → L8`), fold checkpoint, and validator trace.

See [`docs/SCALING_ARCHITECTURE.md`](../docs/SCALING_ARCHITECTURE.md) for the full architecture, Mermaid diagram, cost/call estimates, and multi-season continuation workflow.

```bash
# Inspect an orthogonal 20-series fleet plan (zero API spend)
python3 -m orchestrator.fleet --count 20 --dry-run
```

# ARBITER-RBAC FINAL | EE8213

Frozen V2.2 research prototype. Start with `Final_Evaluation.ipynb` (executed, saved outputs). `Codebase.ipynb` is an executed offline walkthrough. Neither requires model downloads. Run from the extracted project root.

## Setup
`pip install -r requirements.txt` then `python -m pytest -q` (9 tests). Open notebooks in Jupyter or VS Code. For Colab upload the ZIP from `/content`, extract, and change directory to `/content/ARBITER_RBAC_FINAL` before executing notebooks.

## Optional real inference
Install `torch transformers accelerate sentence-transformers` and use `Evaluation_V22.ipynb`. Set `USE_REAL_LLM = True`; pilot: `PILOT = True`, `HELDOUT = False`; held-out: `PILOT = False`, `HELDOUT = True`; full: both False. GPU recommended. Save results elsewhere before rerunning to avoid overwriting the original exports. Models are Qwen2.5-1.5B-Instruct and all-MiniLM-L6-v2. No paid API key required. Model revisions and exact original Colab dependency versions are not pinned.

## Evidence map
- `results/v22_qwen/{pilot,heldout,full}`: original real-model CSVs and audit JSONs.
- `results/v2_qwen`, `results/v21_qwen`: original earlier pilot exports.
- `archive/executed`: executed Colab notebooks, including V1. V1 standalone raw CSV/audit exports were not available; HTML tables extracted from notebook outputs are in `results/v1_notebook`.
- `results/*fixture`, `results/*scripted`: simulated/offline results, not real LLM measurements.
- `results/paper_benchmark.csv`: published reference values, not reproduced measurements.
- `datasets`: generated full/held-out inputs and exported pilot/full ground truth.
- `figures`, `documentation`: generated plots, error CSV and research summary.
- `research_papers`: original group papers; original presentations retained unchanged.
- `src`, `tests`: unchanged V2.2 implementation and tests.

See `documentation/Research_Summary.md` and the final notebook for methodology and limitations. Full benchmark overlaps the pilot. Do not interpret zero observed false permits as universal security or cached timing as cold-cache speedup.

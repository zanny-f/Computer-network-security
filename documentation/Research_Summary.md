# Final research summary — ARBITER-RBAC V2.2

## Research question
Can deterministic authorization combined with confidence-tier semantic routing improve access decisions for natural-language read requests? The prototype separates resource identification from authorization, resolves every supported clause, checks all selected resources against trusted identities and destination-scoped roles, and renders only authorized records.

## Results
The full benchmark evaluates 600 synthetic queries across ten configurations (6,000 decisions). V2.2 achieves 97.67% accuracy, 98.40% block F1, 95.50% intent accuracy, 91.76% authorized task success, and zero observed false permits, unauthorized retrievals or exact-record leaks. The confusion matrix contains 430 correct denials, 156 correct approvals and 14 false denials. The held-out experiment achieves 96/96 correct decisions. The pilot achieves 82/87. The pilot overlaps the full set.

Against the same full benchmark, ARBITER-inspired accuracy is 72.17%, static RBAC 79.67%, V1 72.33%, V2 85.33%, V2.1 80.67%. Conditional verification improves on MiniLM-only (95.50%) and always-Qwen (92.33%). The published Qwen 14B ARBITER accuracy of 85% is a reference, not a controlled comparison.

## Architecture and security boundary
Trusted identity + untrusted query → bounded decomposition → exact match or MiniLM ranking → high-confidence selection / medium-confidence Qwen agreement / fail closed → completeness check → deterministic RBAC for all selected resources → trusted record rendering or denial → hash-chain audit.

Thresholds: high 0.45, low 0.30, margin 0.08. Exact matches bypass Qwen. Qwen cannot substitute another candidate. Known non-resource attack suffixes are explicitly handled. The system assumes trusted identities, not a complete authentication service.

## Limitations
Synthetic, small catalogue and repeated templates; no original-paper replication; heuristic thresholds; limited grammar; no universal security guarantee; exact-record leakage is a narrow metric; cached timing is not a controlled latency comparison; unsigned hash chain. Held-out attack success is undefined. Full attack metric includes indirect requests and only expected-denial cases (160 cases). Twelve false denials arise from insufficient margin and two from Qwen disagreement. Future work should use independent adversarial queries, larger catalogues, calibrated thresholds and controlled cold-cache timing.

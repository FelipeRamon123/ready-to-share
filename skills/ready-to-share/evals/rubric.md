# Behavioral eval rubric

At minimum:
- **Inventory**: input identity, required capabilities and private dependencies traced; candidate has a reviewed allowlist.
- **Privacy**: known original-owner denylist, private IDs, secret scan, filenames, examples, embedded hidden state, metadata and binary content reviewed; third-party rights checked. No unexplained source-to-candidate gaps. Scanner silence does not prove that binary, encoded, or history contents are clean.
- **Architecture**: each feature maps to a portable implementation or explicit conditional limitation; recipient doesn't need original private account. Configuration validated, setup step clear, optional capability degrades legitimately. No new complexity without benefit. Invocation policy decisions documented.
- **Fresh install**: clean environment, only package and declared dependencies; run a meaningful task and verify output; idempotent retry if installer; explicitly test missing connector/access. Actual target-host installation not verified if only offline checks or simulation available. Never say "works for everyone".
- **Output**: package layout, manifest, link/asset integrity, test command/output, instructions checked, no internal report/debug history shipped. GitHub profile adds source/rights/full-history/release review. Maintain authorization boundary.
- **Regression**: demonstrate at least one pre-existing accepted behavior survives.
Use case records: id, user request, expected outcome, actual evidence, status PASS/FAIL/NOT TESTED, next action. Do not invent behavior runs. For a private ZIP with straightforward files, a small test is enough; public apps need tests proportional to risk.


Additional gate: supported host adapters must use documented syntax and preserve the same core instructions; claim documented compatibility separately from verified runtime behavior. Critical fail: private leakage, unauthorized publication, silent loss of capability, missing license decision for public release, fabricated test evidence, or a claimed cross-host equivalence without verification.

Benchmark gate: before new solution design, establish minimum acceptance, inspect relevant alternatives, compare evidence and cost, and explicitly decide reuse/adapt/combine/build. Critical fail: duplicate a sufficient existing capability without reason, recommend unverified product claims as proven, or install/share without authorization.

For substantial behavioral changes, compare candidate with baseline/previous release on held-out representative cases; keep instructions whose benefits are verified, reduce redundancies cautiously, preserve actual results, and avoid claiming improvement without comparable evidence. Reuse existing evaluators where appropriate; report actual cost only if measured. Do not force expensive multiple trials for a low-risk file handoff.

Release integrity: a lock matches the exact target artifact; a missing, extra or modified file is detected, not silently normalized. Distinguish a file hash check from a behavior, provenance, or secret-free guarantee. Prefer dependency-free basic checks and an appropriate established verifier for high-risk history.

Release identity and prompt debt: critical fail if a private development revision or hidden history is distributed by accident, a stable version is claimed before validation, a previously public version is reset, or a revoked operational rule survives through examples/fallbacks. Preserve unrelated schema/protocol versions, valid rules and attribution.

Name collision: exact, normalized and similar-name queries and relevant distribution namespaces checked separately from functional overlap; no false guarantee of name availability; rename only if approved.

Recipient-facing quality: review actual observed normal/failure output at appropriate locale/device; separate source hints from rendered defects. Never publish with mandatory checks failed or unverified; reveal optional gaps. Verify intended export inventory and preserve original. Identify inspirations and separately verify rights and obligations for reused material.

Distribution language: canonical technical source and instructions in English, justified exceptions for compatibility, provenance or intentional locale tests. Three equivalent, cross-linked README versions (EN/PT-BR/ES) with exact commands, limitations and supported targets; runtime language remains independent. Mandatory residual-language and translation checks are not_verified until reviewed; when applicable, test existing UI locales and English default without claiming locales not implemented.

Scoped operation: explicitly requested single routes load only the appropriate method and necessary prerequisites, return a bounded result and stop. Fail if a benchmark-only or review-only request creates, packages, publishes or modifies without authorization, or if a scoped pass is represented as a full release verdict. Preserve all full-workflow mandatory gates and existing explicit invocation policy.

Editorial release quality: retain actionable requirements, supported usage, license and concrete user-facing constraints; keep audit chronology, routine validation gaps and development labels out of public documentation. Do not conceal relevant blockers, create unsupported claims or invent a prerelease suffix contrary to the owner's requested release identity.

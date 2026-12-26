# Evidence-oriented release review

Apply to the target artifact and proposed recipient, not every file the owner has ever created. Keep the review record private; distribute only relevant installation guidance and truthful release claims. Separate a user-facing constraint from validation-process noise: disclose when a limitation materially affects setup, safety, expected behavior or supported-host claims. Put routine observations, internal drafts, unresolved optional tests and audit narration in the private evidence record rather than repeating disclaimers or appending a release-status paragraph to the README. Do not conceal a material blocker or overstate support.

## 1. Freeze the review scope
Before changes, choose the delivery profile and a small set of checks with stable identifiers. Mark a check required when failing or not evaluating it would make the intended distribution unsafe, misleading, or unusable. Optional features should have a documented fallback. For a serious release, record the candidate revision, target host, intended user, and acceptance conditions. Add checks when new risk emerges; never silently downgrade a failed required check.

For a fresh export, first prepare a manifest of intended files and their disposition (preserve, parameterize, rewrite, replace with fixture, exclude, or review rights). Identify required references, assets, hidden metadata, submodules, links, executable permissions and generated files. The fact a file is tracked in Git does not make it distributable. Show a concise plan; construct only a new staging directory. Verify source and candidate remain separate, compare intended inclusion/exclusion with the actual candidate, and report missing dependencies or unreviewed assets. For a new clean public repository, rehearse the first commit and fresh-clone install in staging; preserve the private repository untouched. Never reset the already-public history just to tidy it.

## 2. Validate the experience, when applicable
For apps, dashboards, templates and installer UIs, review the product as the intended recipient sees it using representative inputs and actual rendered flows. If execution or a browser isn't available, record that limitation; don't equate a source search with a rendered test. For an instruction-only skill, instead evaluate the actual agent output and recipient setup.

- Trace the core journey: discover the purpose, configure/launch, perform one meaningful operation, recover from a representative failure and find the next action.
- Check the visible result for abandoned placeholders, debug content, real-looking fictional data, wrong language, owner-bound identifiers and routes, disjointed navigation, misleading claims, and inconsistent labels. Local addresses and test values may be valid in documentation or fixtures; assess the actual audience and execution path before flagging.
- Review feedback and error states: user-understandable cause when known, concrete recovery, no private stack trace or secret; preserve important domain terminology for technical audiences. Avoid empty generic or promotional prose. Check that reported behavior matches what the product really does and that available locale/accessibility settings still work.
- For web output test a relevant mobile and desktop viewport, using existing QA tools when available. Use a mock/fixture to test recipient-independent behavior; do not assume mock success verifies external services.
- Report each actionable defect by observable location or step, impact on the intended outcome, evidence and a bounded change. Prioritize by consequence rather than number of matches. Fix only within the approved candidate and rerun both changed and preserved flows; do not redesign an otherwise accepted product.

## 3. Language and documentation gate

For both distribution profiles, verify the English canonical technical source and the trilingual README standard in [release profiles](release-profiles.md). Review intended source-language exceptions, check all three README files, relative links, commands, capabilities and limitations, and exercise the English default plus supported locale switching if there is a UI. Distinguish source audit from observed runtime locale behavior; keep deliberate multilingual fixture data and the recipient's content unchanged. Missing required checks cannot be marked pass.

## 4. Make the verdict explicit
Each planned check receives one observed status: **pass**, **fail**, **not_verified**; **not_applicable** is only for a nonrequired check with an explicit scope reason. Record evidence or a limitation referencing the actual artifact and run, not raw sensitive values. Unexecuted, skipped, unavailable, inconclusive and uncovered mandatory cases are not_verified, never pass. Required failures block release; required omissions or nonverification with no required failures leave it unverified; all required checks passing yields ready for the stated profile and evidence only. Optional gaps remain visible in the private evidence record; mention only material user-facing constraints in distribution documentation. A verdict does not authorize publication.

For repeatable packaging with multiple checks, the standalone helper validates a predeclared plan and aggregates observations. Example with synthetic evidence:
```json
{
  "checks": [
    {"id": "privacy", "required": true},
    {"id": "install", "required": true},
    {"id": "optional-preview", "required": false}
  ],
  "results": [
    {"id": "privacy", "status": "pass", "evidence": "Reviewed staging scan and unscanned files."},
    {"id": "install", "status": "not_verified", "evidence": "Target host not accessible."},
    {"id": "optional-preview", "status": "not_applicable", "evidence": "No graphical surface."}
  ]
}
```
`python scripts/release_gate.py private-review.json` prints only check IDs, required flags, statuses and the aggregate decision, with exit 0 (ready), 1 (blocked), 2 (unverified), or 3 (invalid input). An absent planned observation defaults to not_verified. This helper checks consistency of supplied records, not the truth of evidence, adequacy of selected checks, external security or licensing. Record actual tool outputs separately; never manufacture evidence to make a gate pass. For a simple ZIP, a short equivalent table is sufficient.

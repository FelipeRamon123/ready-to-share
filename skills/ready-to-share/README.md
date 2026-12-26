# Ready to Share

**English** | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md)

A skill for turning personalized software, agent skills, plugins, and templates into clean reproducible packages. Choose private ZIP handoff or public GitHub readiness. Begin with a build-or-reuse benchmark; recommend a sufficient existing solution rather than creating duplicates. It is intentionally invoked for distribution tasks.

## Install and use

- **ChatGPT:** import the OpenAI plugin ZIP in the web UI (if the account supports upload); select Ready to Share and explicitly ask it to prepare your solution.
- **Codex:** use the OpenAI skill variant or copy the skill folder to project .agents/skills/ or user ~/.agents/skills/. Invoke $ready-to-share.
- **Claude Code / Cursor:** use the Claude/Cursor adapter variant with documented manual-only frontmatter; install as a skill folder using current host instructions.
- **Gemini CLI:** install the neutral skill folder using `gemini skills install <local-skill-path>` or use a supported skills folder; check /skills list; ask explicitly to use Ready to Share.
- **Databricks:** Genie Code → Customizations → Skills → upload the neutral folder (personal scope); Genie Code CLI uses ~/.genie/skills/ or .agents/skills/; Genie One upload is preview/text-only, and Unity Catalog registration needs authorized workspace setup. Invoke @skill in Genie Code or /skill in Genie One. Do not assume native support in other chat modes.

See the [host matrix](references/portability.md) and [activation policy](references/activation-policy.md) for installation paths and host requirements. Python 3.10+ is needed only for optional local scanning, integrity/evidence checks and adapter generation. No external runtime dependencies are required for the core; use manual checks where a shell is unavailable.

Example: "Prepare this personalized skill as a private installable ZIP, preserving the functionality but removing my personal configuration." Or choose GitHub readiness without publishing.

For a single operation, explicitly invoke Ready to Share and say, for example, "Run only the benchmark, then stop." The skill selects the corresponding route without starting the full release process. The same applies to generalization, audit, portability, documentation or validation; prerequisite and authorization checks still apply. A scoped result is not a release approval.

## Explicit activation

Ready to Share is configured for deliberate use, not automatic activation on loosely related requests.

- ChatGPT/Codex variant: `agents/openai.yaml` has `policy.allow_implicit_invocation: false`. Select or invoke the skill explicitly (for example, `$ready-to-share` in Codex). This controls automatic selection on supporting hosts.
- Claude Code/Cursor variant: the adapter sets `disable-model-invocation: true` in the SKILL.md frontmatter; use the host's supported explicit invocation route.
- Gemini CLI/Databricks and other hosts: invoke the skill explicitly; automatic blocking depends on host support.

This controls skill invocation, not user memory. See [activation policy](references/activation-policy.md).

## Distribution language

English is the canonical technical language. Both ZIP and GitHub packages include English, Brazilian Portuguese and Spanish READMEs with equivalent instructions. Runtime language follows the user and supported application locales; README translations do not imply additional UI languages. See [release profiles](references/release-profiles.md).

## Verify locally

```sh
python -B -m unittest discover -s tests -v
python scripts/scan_release.py /path/to/staged-release --profile zip
```

Use the [integrity and secret-check guide](references/integrity-and-secrets.md) to verify package hashes and review privacy findings. The scanner is a review aid. [Behavioral cases](evals/cases.yaml) and the [rubric](evals/rubric.md) provide workflow evaluation. When using a version from source, `python scripts/export_variants.py --output /path/to/new-output` creates neutral, OpenAI-skill, and Claude/Cursor ZIP variants from this core without changing the source.

## License

[MIT](LICENSE). The license covers the original Ready to Share implementation and documentation; linked third-party projects retain their own licenses.

## Acknowledgments and related work

The workflow, instructions and local helpers here are independently written. The following projects informed the research and design choices; no source code, prompts or assets from these projects are bundled, and none is a mandatory dependency.

- [Skill Optimizer / Skill Generalizer](https://github.com/hqhq1025/skill-optimizer) (hqhq1025) — the closest related workflow; informed the comparison of reusable techniques versus personal context, configuration, and portable packaging.
- [Public-ready](https://github.com/evocaslab/public-ready) (Evocaslab) — reference for explicit review outcomes and isolated release preparation.
- [Public-ready](https://github.com/jry21223/public-ready) (jry21223) — reference for auditing what recipients actually see, including unfinished UI and misleading text.
- [Trail of Bits Open-Sourcing](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing/skills/open-sourcing), [Gitleaks](https://github.com/gitleaks/gitleaks) and [Vercel Skills](https://github.com/vercel-labs/skills) — established references for repository exposure, specialized secret detection and portable installation/integrity.

See the benchmark reference for the role and limitations of each alternative. These projects are not affiliated with or endorsing this skill.

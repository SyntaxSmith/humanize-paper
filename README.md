# Humanize Paper

[English](README.md) | [简体中文](README.zh-CN.md)

A Codex skill for turning academic drafts into papers that read like a researcher built the argument—not like a model polished the sentences.

`humanize-paper` works in English and Chinese, with a focus on ML/AI and scientific-method manuscripts. It handles both manuscript-level reconstruction and the concrete patterns commonly described as “AI writing.” Throughout the revision, it protects the paper's evidence, claims, numbers, citations, formulas, and terminology.

## Why this skill exists

Awkward academic writing is rarely just a word-choice problem. Replacing `delve`, `pivotal`, or `it is worth noting` does little when the paper still:

- introduces components before explaining why they are needed;
- follows implementation or experiment chronology instead of scientific reasoning;
- gives the main result, an engineering check, and a reproduction detail equal weight;
- separates a control from the alternative explanation it tests;
- hides a real boundary inside a generic limitations paragraph;
- repeats polished micro-templates while leaving the thesis unclear.

For a complete manuscript, `humanize-paper` reconstructs the scientific argument first. Sentence-level revision comes after the motivation, thesis, evidence hierarchy, section roles, and relationships among claims are stable.

## What it fixes

### Manuscript-level problems

- Missing or backward motivation: solution first, problem later.
- Sections organized like a project log, code path, or experiment queue.
- Parallel observations presented as causal or progressive conclusions.
- Controls, negative results, and scope boundaries placed where their scientific role is invisible.
- Component inventories repeated across the abstract, introduction, methods, and results.
- Reproduction details or implementation checks overwhelming the main scientific evidence.

### AI-like language and presentation

- Stock phrases such as `delve`, `pivotal`, `landscape`, `underscore`, `plays a crucial role`, and `it is worth noting`.
- Repeated paragraph molds, label-like openings, automatic “taken together” endings, and mechanically placed transitions.
- Empty contrast and inflated depth: “not merely X, but a fundamentally new way of Y.”
- Dense defensive hedging: “we do not claim,” “our goal is merely,” or multiple layers of `seem`, `suggest`, and `may` around a direct result.
- Decorative metaphors, promotional adjectives, and unsupported field-level impact claims.
- Mechanical punctuation patterns, including repeated em dashes, semicolons, and three-part lists.
- Chinese-specific patterns such as repeated 否定—对照句架, 对仗排比, abstract-noun stacking, filler phrases, and overused `——`.

### Internal artifacts that leak into the paper

- Experiment labels such as `config_A2`, `run_v3_final`, or `Experiment Set Gamma`.
- Checkpoint names, W&B or Slurm IDs, hostnames, absolute paths, internal version history, and debugging residue.
- Community-inappropriate names or improvised module terms that obscure what the method actually does.

The skill does not blindly rename artifacts. If two internal labels cannot be mapped to distinct scientific conditions from the available material, it reports an unresolved identity instead of guessing.

## How it works

```text
source manuscript
    ↓
content inventory and reverse outline
    ↓
working thesis, motivation chain, and argument graph
    ↓
evidence hierarchy and section contracts
    ↓
only justified structural changes
    ↓
language, rhythm, terminology, and artifact cleanup
    ↓
argument audit and invariant checks
```

Three principles govern the process:

1. **Reconstruct before polishing.** The paper follows the dependency order of the scientific argument, not the history of how the project was executed.
2. **Preserve epistemic meaning.** Better prose is not permission to strengthen a claim, erase a limitation, turn correlation into causation, or broaden citation scope.
3. **Make the minimum justified intervention.** Reconstruction is permission, not an obligation. If the structure is already sound, the skill keeps it and performs only the necessary local edits.

## Editing permissions

| Input | Structural permission | Claim permission |
|---|---|---|
| Paragraph or section | Local rewriting; no manuscript-level inference | Claims locked |
| Complete manuscript | Cross-paragraph and cross-section reconstruction when a specific defect is diagnosed | Claims locked |
| Complete manuscript plus independent evidence | Reconstruction plus evidence-bounded claim calibration | Changes must remain within the supplied evidence |

Under the default locked policy, the skill preserves facts, negation, modality, scope, novelty, comparison direction, aggregation, numbers, formulas, citation keys, dataset and model names, and formal terminology.

This matters for seemingly simple edits. `The model may improve accuracy` cannot become `The model improves accuracy`. `Within 0.5 points` cannot silently become `matches`. A higher mean cannot become `consistently better` without per-run evidence.

## What it does not do

`humanize-paper` is not an AI-detector evasion tool. It does not assign an “AI probability,” optimize against a detector, insert deliberate mistakes, invent personal experience, or make prose artificially casual. It also does not fabricate evidence, mechanisms, citations, baselines, limitations, or experimental settings.

Single words and isolated sentence shapes are not treated as proof of AI authorship. The diagnostic layer reports repeated or functionally empty patterns as revision candidates; scientific meaning always takes priority over style statistics.

## Install

```bash
git clone https://github.com/SyntaxSmith/humanize-paper.git ~/.codex/humanize-paper
mkdir -p ~/.codex/skills
ln -s ~/.codex/humanize-paper/humanize-paper ~/.codex/skills/humanize-paper
```

If you clone the repository elsewhere, link its `humanize-paper` directory into `~/.codex/skills/`.

## Use

For a complete manuscript:

```text
Use $humanize-paper to reconstruct and revise this manuscript. Preserve its claims and evidence, and report any unresolved claim–evidence mismatch.
```

For a local rewrite:

```text
Use $humanize-paper to revise this section without changing its claims, scope, modality, citations, numbers, or terminology.
```

For diagnosis only:

```text
Use $humanize-paper to diagnose the manuscript. Separate structural problems from language-level patterns, and do not rewrite it yet.
```

Codex can also select the skill automatically for academic-writing requests such as “humanize paper,” “rebuild the narrative,” “improve the logic,” “去 AI 味,” or “润色成人写的.”

## Included tools

- [`SKILL.md`](humanize-paper/SKILL.md): workflow, permissions, stop conditions, and output contract.
- [`signal-catalog.md`](humanize-paper/references/signal-catalog.md): structural, rhetorical, and distribution-level diagnostic signals.
- [`community-lexicon.md`](humanize-paper/references/community-lexicon.md): community terminology, internal artifact cleanup, and Chinese writing patterns.
- [`manuscript-reconstruction.md`](humanize-paper/references/manuscript-reconstruction.md): argument reconstruction and section routing.
- [`diagnose.py`](humanize-paper/scripts/diagnose.py): standard-library diagnostics that locate candidates without producing an AI score.
- [`verify_invariants.py`](humanize-paper/scripts/verify_invariants.py): checks protected spans and semantic-risk marker changes.

Run the tests with:

```bash
python3 -m unittest discover -s humanize-paper/scripts -p 'test_*.py'
```

The invariant checker is a failure shield, not a semantic-equivalence prover. A clean result still requires review of terminology, named entities, citation scope, and discourse relations.

## License

[MIT](LICENSE)

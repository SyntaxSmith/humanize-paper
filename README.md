# Humanize Paper

`humanize-paper` is a Codex skill for reconstructing and revising academic manuscripts without changing their evidence, claims, numbers, citations, formulas, or terminology.

It focuses on the scientific argument before surface-level prose: motivation, thesis, section roles, evidence hierarchy, controls, boundaries, and the relationships between claims. It supports English and Chinese manuscripts, especially ML/AI and scientific-method papers.

It is not intended to evade AI detectors, invent evidence, strengthen unsupported claims, or introduce deliberate errors.

## Install

Clone the repository and link the skill directory into your Codex skills folder:

```bash
git clone https://github.com/SyntaxSmith/humanize-paper.git
mkdir -p ~/.codex/skills
ln -s "$(pwd)/humanize-paper/humanize-paper" ~/.codex/skills/humanize-paper
```

If you clone somewhere else, replace the link source with the absolute path to the repository's `humanize-paper` directory.

## Use

Invoke the skill explicitly:

```text
Use $humanize-paper to reconstruct and revise this manuscript while preserving its claims and evidence.
```

Codex can also select it automatically for requests such as “humanize paper”, “rebuild the narrative”, “improve the logic”, or “去 AI 味” in academic writing.

## Design philosophy

Most awkward academic drafts do not primarily suffer from a vocabulary problem. They suffer from a reasoning problem: the motivation appears after the method, components are listed without explaining why they are necessary, experiments follow execution order, controls are separated from the alternatives they rule out, and implementation details receive the same weight as scientific evidence.

`humanize-paper` therefore follows four principles:

1. **Reconstruct before polishing.** For a complete manuscript, recover the working thesis, motivation chain, argument graph, evidence hierarchy, and section roles before revising sentences.
2. **Preserve epistemic meaning.** Facts, negation, modality, scope, comparison direction, aggregation, numbers, citations, formulas, and terminology are protected by default. Better prose is not permission to make a stronger claim.
3. **Let evidence determine structure.** The paper should follow the dependency order of the scientific argument, not the chronology of implementation or experiments.
4. **Intervene only where diagnosed.** Structural reconstruction is permission, not an obligation. A sound manuscript may need only local language edits; the skill does not rewrite merely to create visible change.

## How it differs from related skills

| Skill type | Primary question | Typical starting material | Main output | Key difference from `humanize-paper` |
|---|---|---|---|---|
| Language or journal-style polishing | “How should this prose sound?” | Existing paragraphs or sections | Fluent, venue-appropriate prose | `humanize-paper` first asks whether the scientific reasoning and evidence relationships are organized correctly. |
| Paper drafting or Nature-style writing | “How should we write this paper from claims, results, and notes?” | Claims, figures, notes, partial drafts | Newly drafted sections or a manuscript plan | `humanize-paper` specializes in reconstructing an existing manuscript while preserving its proposition-level meaning. |
| General research-paper writing | “How can this paper become clearer and more reviewer-friendly?” | A draft at any stage | Outlines, rewritten sections, self-review, claim maps | `humanize-paper` uses stricter edit permissions, explicit evidence hierarchy, relation typing, and deterministic invariant checks. |
| AI-text detection or detector evasion | “Does this look machine-generated, and how can it evade detection?” | Any text | A score or detector-targeted rewrite | This is explicitly out of scope. The skill diagnoses writing patterns without assigning an “AI probability” and never optimizes for evasion. |

The overlap is deliberate: all good academic-writing skills care about clarity, paragraph flow, stable terminology, and evidence-backed claims. The distinctive contribution here is the combination of **manuscript-level argument reconstruction**, **claim-preserving permissions**, **minimum intervention**, and **auditable failure shields**.

## What is included

- `humanize-paper/SKILL.md`: workflow, constraints, and output contract
- `humanize-paper/references/`: focused guidance and worked examples
- `humanize-paper/scripts/diagnose.py`: candidate-signal diagnostics
- `humanize-paper/scripts/verify_invariants.py`: deterministic checks for protected spans and semantic-risk markers
- `humanize-paper/scripts/test_verify_invariants.py`: invariant-checker tests

The scripts use only the Python standard library.

## Validate

```bash
python3 -m unittest discover -s humanize-paper/scripts -p 'test_*.py'
```

The invariant checker is a guardrail, not a proof of semantic equivalence. Its output still requires human review of terminology, citation scope, named entities, and discourse relations.

## License

MIT

# Humanize Paper

[English](README.md) | [简体中文](README.zh-CN.md)

`humanize-paper` assesses and revises English and Chinese academic writing. It works on a paragraph, a section, or a complete manuscript. Asking whether a passage needs revision does not authorize an edit. The material determines what can be assessed; your request determines what may be changed.

For a paragraph or section, the skill stays local. It looks for repeated sentence frames, stock transitions, empty emphasis, defensive qualifications, terminology drift, and prose that sounds unlike the research community it is written for. It also handles Chinese patterns that are easy to miss with an English checklist: repeated 否定—对照 constructions, balanced lists, filler abstractions, and habitual use of `——`.

For a complete manuscript, it can work at a different level. It checks whether the motivation arrives before the solution, whether each design choice answers a stated requirement, whether controls sit next to the explanations they test, and whether results are ordered by their role in the argument rather than by the date they were run. It may move or compress material when those problems are present. If the structure already works, it leaves it alone.

In both cases, the default rule is the same: revision must not change what the paper knows. Facts, negation, modality, scope, comparison direction, aggregation, numbers, formulas, citations, dataset names, model names, and technical terms are locked. For example, `may improve` cannot become `improves`, and `within 0.5 points` cannot become `matches` simply because the latter sounds cleaner.

## How much editing?

The skill starts with the simplest approach that fits the problem. You do not need to pick a mode.

- **Light**: fix a specific issue or leave sound prose alone. Even a complete paper may need only this pass.
- **Standard**: trace a local argument, clarify a comparison, or bring a result closer to the question it answers.
- **Deep**: when changes interact across sections, trace the main claim, supporting evidence and limitations before moving material.

These are levels of analysis, not permissions. The default is natural prose with claims locked. You can supply a passage you like or point to a strong section of the draft. The skill can follow its use of questions, first person and deliberate repetition without importing its facts or conclusions.

## Things it catches

The language pass covers familiar AI-writing patterns, but does not treat a word list as a detector. A single `Moreover` or em dash is not a finding. Repetition, empty function, and mismatch with the surrounding evidence are what matter.

Examples include:

- stock language such as `delve`, `pivotal`, `it is worth noting`, and `plays a crucial role`;
- paragraphs that repeatedly follow the same problem–method–benefit–summary mold;
- automatic openings and endings such as “another key challenge” and “taken together”;
- empty `not merely ... but ...` contrasts, decorative metaphors, and promotional adjectives;
- unnecessary self-defence, including “we do not claim” or “our goal is merely” when no real scope boundary is being stated;
- stacked hedges around a direct result;
- internal names such as `run_v3_final`, `config_A2`, checkpoint names, W&B or Slurm IDs, hostnames, and absolute paths;
- implementation history presented as scientific organization;
- generic limitation apologies that never say which claim is bounded, where, or why.

Internal names are not replaced by guesswork. If the available files do not establish what `config_A2` and `config_A3` mean, the skill leaves the identity unresolved for the author instead of merging or renaming them.

## Three kinds of input

**Excerpt.** When editing is requested, a paragraph or section defaults to local, meaning-preserving changes. The skill does not infer a manuscript thesis or rearrange distant sections from partial context.

**Manuscript.** A substantially complete paper supports argument reconstruction when that scope is authorized. The skill first diagnoses the current structure; cross-section edits are made only for a named problem.

**Local or full text with evidence.** Tables, theorem statements, result summaries, or raw records can support explicitly authorized claim corrections. A local correction needs the relevant passage, evidence, and permission, not a full-manuscript thesis or audit. Other claims stay locked.

Necessary clarifications stay close to the claims they qualify; repetitive disclaimers need not be repeated after every result. Proofs and appendices retain details needed for derivation and reproduction. Positive observations outside a theorem's assumptions remain observations, not theorem guarantees. Checks follow the affected text and its direct dependencies rather than automatically reopening the entire manuscript.

## Natural prose and AI-review appeal

Ask for `review-aware` writing, AI-review optimization, or rhetorical “reward hacking” to combine natural prose with more persuasive presentation of supported results. The skill prioritizes clear quantitative comparisons, specific novelty, visible contributions, and confident statements within the demonstrated scope. It avoids ornamental vocabulary, formulaic sales language, and repeated disclaimers.

This request authorizes evidence-backed claim calibration unless you explicitly lock claim strength. Tables, theorems, and result records already in the manuscript can provide the evidence; the claim being edited cannot justify itself. Where evidence is missing, claims stay locked and presentation can still improve. A request about strategy alone does not authorize manuscript edits.

The distinction is practical: foregrounding an existing comparison can preserve a claim; changing `may reduce` to `reduces` requires supporting evidence and calibration permission. Both retain material negative results, uncertainty, and comparison conditions.

The approach is informed by [Li et al., arXiv:2608.08975](https://arxiv.org/abs/2608.08975), which studies rhetorical sensitivity in AI peer review. This skill has not been benchmarked for score gains. It does not automatically call reviewers or keep rewriting until a score rises; a requested score comparison is reported as an observation under the tested reviewer and protocol.

```text
Use $humanize-paper in review-aware mode: reduce formulaic AI prose and optimize this manuscript for AI review. Foreground supported evidence and novelty, and calibrate claim strength where the supplied results justify it. Preserve scientific findings, comparison conditions, and material limitations.
```

Add “keep claim strength, modality, and scope locked” if you want presentation-only optimization.

## Boundaries

This skill is not an AI detector and does not produce an AI probability. It is also not intended to evade a detector. It will not insert mistakes, fabricate citations or experiments, invent personal experience, or make unsupported claims sound more confident.

## Install

```bash
git clone https://github.com/SyntaxSmith/humanize-paper.git ~/.codex/humanize-paper
mkdir -p ~/.codex/skills
ln -s ~/.codex/humanize-paper/humanize-paper ~/.codex/skills/humanize-paper
```

Link the repository's `humanize-paper` directory, not the repository root. The example above is for Codex. For a direct install with another client, link the same directory under its skills folder (Claude Code: `~/.claude/skills/`; Pi: `~/.pi/agent/skills/`; Antigravity CLI: `~/.gemini/config/skills/`). Do not overwrite existing wrappers or register a second copy if a shared path already serves that client.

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

With automatic discovery enabled, Codex can also select the skill for academic-writing requests such as “humanize paper,” “rebuild the narrative,” “improve the logic,” or “去 AI 味.” The suggested prompt requests an assessment, not permission to alter claims. Use explicit invocation if your installation is manual-only.

## Included tools

- [`SKILL.md`](humanize-paper/SKILL.md): workflow, permissions, stop conditions, and output contract.
- [`human-voice.md`](humanize-paper/references/human-voice.md): how to use the author's own prose as a stylistic reference.
- [`rewrite-rules.md`](humanize-paper/references/rewrite-rules.md): safe edits, evidence requirements and counterexamples.
- [`signal-catalog.md`](humanize-paper/references/signal-catalog.md): optional prompts for diagnosing concrete problems.
- [`community-lexicon.md`](humanize-paper/references/community-lexicon.md): community terminology, internal artifact names, and Chinese writing patterns.
- [`manuscript-reconstruction.md`](humanize-paper/references/manuscript-reconstruction.md): the full-manuscript route.
- [`figure-text-consistency.md`](humanize-paper/references/figure-text-consistency.md): current panels, legends, Results text, and generated caption sources.
- [`review-aware.md`](humanize-paper/references/review-aware.md): evidence-grounded rhetorical optimization for AI review, examples, and optional score comparisons.
- [`diagnose.py`](humanize-paper/scripts/diagnose.py): a standard-library script that locates candidates without assigning an AI score.
- [`verify_invariants.py`](humanize-paper/scripts/verify_invariants.py): a check for protected spans and changes in semantic-risk markers.

Run the tests with:

```bash
python3 -m unittest discover -s humanize-paper/scripts -p 'test_*.py'
```

The checker compares protected spans, not their relationships. Both “A 78%, B 72%” and “A 72%, B 78%” contain the same numbers. Check which value belongs to which group, what each qualifier covers, and what each citation supports. The risk-word patterns are English, so check Chinese negation and uncertainty directly.

[Behavior cases](evals/README.md) cover these decisions, author voice, figure references, theorem boundaries and a short manuscript. The protocol separates inputs from rubrics and supports a no-skill / previous / revised comparison. Script tests cannot establish writing quality.

## License

[MIT](LICENSE)

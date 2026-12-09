# Production and release QA

Compact and full projects share the evidence, artifact and review-freshness checks below. For compact documents, editorial passes use the plan instead of graph/message records. A changed claim reopens its affected prose, synthesis and reviews; full projects can use graph invalidation. New projects in both workflows require a fresh reader.

## Build prerequisites and behavior

Helpers need Python 3.10+ and Pandoc. PDF generation also needs the selected engine on PATH. Word generation uses Pandoc's default document or a project-owned `reference_doc`. TeX PDFs can use a project-owned `pdf_header`. English TeX PDFs use the engine's default English support. Other languages can require additional language packages and fonts.

For a new Typst project, pass `--pdf-engine typst` to `init_report_project.py`. For an existing project, set `"pdf_engine": "typst"` in `project.json`. Use a Pandoc version with a Typst writer. To style a Typst PDF, set `"typst_header": "assets/report.typ"` and remove any `pdf_header`. The same `report.md` supplies each requested format.

The Typst PDF build converts standalone `\newpage` commands to page breaks. Other raw TeX blocks and inlines raise an error. Write equations as Pandoc Markdown math. The build manifest records the selected PDF engine and the Typst version.

Preflight checks records and paths. Unsupported or unverified emitted claims are warnings during drafting and errors at release. A build is allowed for review before evidence is complete, but it is not a release pass. All requested formats must build before output replacement. Run analysis scripts separately before the build; the helper does not execute source-provided code automatically.

The build parses Markdown with Pandoc, substitutes registered numbers, resolves citation nodes against the source register, and creates a numbered bibliography with source URLs and retrieval dates. It emits all formats from this single parsed document. Markdown delivery uses GitHub-flavored Markdown with pipe tables and HTML reference anchors, rather than Pandoc-only fenced divs. This compact citation style works with the older Pandoc available here without an extra citeproc executable. Markdown retains relative figure paths: include each referenced asset at the corresponding path in the delivery bundle, or rewrite the link to a verified location before handoff. A Markdown file with broken local figures is not a complete artifact. Arbitrary CSL styles and journal-specific formats require an explicitly configured alternative build and equivalent audits; they are not advertised as built-in features.

## Required review passes

The required passes answer different questions; they do not require a new agent for each aspect. Use the existing review notes and issue record. Apply graph scheduling only to full projects, and use the selected workflow's plan for compact work. Preserve the configured independent reader requirement. For semantic review, name the claim or passage, the evidence or prerequisite it depends on, and the incorrect conclusion a reader could draw. A recorded pass alone does not supply that judgment.

| Review problem | Concrete action |
| --- | --- |
| A benchmark result is presented as applying beyond the tested population or conditions | Compare the claim with the original method and results; narrow its scope or supply evidence for the broader claim. |
| A performance result drives the conclusion | Verify that both sides completed equivalent work and returned valid results. Check whether cache hits, skipped work, errors, or different settings explain the result. Keep the run count, spread, and observed bottleneck with the reported number. If the source leaves a material gap, state it and limit the conclusion. |
| A reproduced number differs from the reported result | Trace its inputs, units, denominator, and rounding; correct the calculation or explain the supported difference. |
| A technical conclusion uses a mechanism or definition not established in the paper | Locate the first dependent passage and add the missing explanation where the reader needs it. |

1. `evidence`: check material-claim coverage, original passages, source fit, attribution, counterevidence, assumptions, formulas, units, temporal bases, and consequential rounding. Confirm that the selected mode's acceptance questions are answered. Reproduce decisive numerical results and verify that figures match their data. Source counts alone do not establish completion.
2. `editorial`: perform and document distinct message, support, narrative, and surface passes. Check that the communicative thesis matches the supported answer; the selected proof direction produces the intended reader movement; every beat adds information and hands attention forward; concepts arrive before use; support reconstructs each synthesis; and the stitching pass removes repeated setup, duplicated detail, and local mini-conclusions. Include representative located prose diagnoses, edits and their reader-relevant reasons in these same notes; for a clean small draft, record what was inspected rather than manufacturing edits. Then apply the human-writing standard and proofread in narrative order for paragraph development, voice, concrete diction, rhythm, transitions, terminology, grammar, spelling, names, symbols, equations, code identifiers, dates, units, headings, captions, cross-references, and bibliography consistency. Protect attribution, causal language, uncertainty, and registered numbers; meaning-changing findings reopen graph revision.
3. `cold_reader` when `reader_test_required` is true: after semantic revision, give an independent fresh reader only the intended audience, commission, and one actual reader-facing build artifact. Use the [cold-reader prompt](#cold-reader-prompt). Preserve the reader's first answers in `qa/cold-reader.md` before comparing them with the private message, stakes card, and evidence. Record located material failures in `qa/issues.json`, assign the smallest revision scope, rebuild, and retest. A pass means the test revealed no unresolved material misunderstanding. The review must be independent, cannot be waived, and is bound to the current content and artifacts.
4. `visual:pdf` and/or `visual:docx`: inspect every page of each requested rendered format. Check clipping, aspect ratios, readable figures and source notes, page breaks, orphan headings, tables, headers, footers, links, and reference formatting. Also check that emphasis follows the attention plan, whitespace marks conceptual turns, diagrams have one obvious reading path, and detail remains accessible without making the surface noisy. Record page-specific notes and the renderer used. For DOCX use an available office renderer; XML/text extraction is not a visual inspection.
5. `cross_format` when multiple formats are requested: compare wording, section ordering, figures, citations, and numbers after extraction. Shared generation reduces divergence but does not prove that a writer preserved every element. Account for harmless layout differences and document any unsupported elements.

Write each pass's substantive notes under `qa/`, including scope, findings and dispositions, limitations, and verdict. For semantic findings, identify the passage, supporting or conflicting evidence, consequence, and correction; do not manufacture findings to fill the record. For visual reviews, list all pages checked. A separate reviewer is useful for material evidence; record `method: self` when one session performed a separate pass itself. Do not claim independence from adopting another role name.

### Cold-reader prompt

> Read the artifact as [audience] for [commission], using the parts you would normally read. In your own words, what question did it address and what answer did you take away? Point to the passage, table, or figure that led you there. What would you do or conclude from it, if anything? What conditions or uncertainty affect your answer? Where did you first have to guess or reread, and what did you infer there?

## Record actual checks

After the final build and actual review, bind each result to that version:

```bash
python3 <skill-directory>/scripts/record_review.py <project> --kind evidence --reviewer "analyst" --method independent --notes-file qa/evidence-review.md --status pass
python3 <skill-directory>/scripts/record_review.py <project> --kind editorial --reviewer "editor" --method self --notes-file qa/editorial-review.md --status pass
python3 <skill-directory>/scripts/record_review.py <project> --kind cold_reader --reviewer "fresh reader identity" --method independent --notes-file qa/cold-reader.md --status pass
python3 <skill-directory>/scripts/record_review.py <project> --kind visual:pdf --reviewer "editor" --method rendered --notes-file qa/pdf-review.md --status pass
python3 <skill-directory>/scripts/record_review.py <project> --kind visual:docx --reviewer "editor" --method rendered --notes-file qa/docx-review.md --status pass
python3 <skill-directory>/scripts/record_review.py <project> --kind cross_format --reviewer "editor" --method tool --notes-file qa/format-comparison.md --status pass
python3 <skill-directory>/scripts/validate_report_project.py <project> --release
```

Use only required kinds for the requested formats and project reader-test setting; older projects can opt in by setting `reader_test_required: true`. A correction changes tracked content and invalidates prior records; rebuild, check the changed scope and retained findings, and record a new review. Even an identical-content rebuild can change binary artifacts, so reviews must cover the actual files handed off.

For an unavailable renderer, record `not_run` with `method unavailable`, explain the limitation, and deliver a review draft when appropriate. If the user already authorizes delivery with that artifact-check limitation, record `waived` with `--authorization` describing the actual direction. A waiver is reported as a limitation, never a performed check. This is not a new approval gate: do not ask again when the session already supplies authorization. Evidence, editorial, and configured cold-reader review are core validity checks; a work-in-progress artifact can be handed off explicitly as such when they are incomplete.

## What automated checks establish

The validator checks register shape and ID integrity, resolvable paths, declared emitted claims, required qualification presence, evidence-link status, numeric display tolerance, citation keys, figure registration, outstanding issues, pending configured gates, build fingerprints, review fingerprints, notes integrity, and the configured cold-reader review's freshness and independence. It reports all known errors and fails closed on unreadable/malformed records.

It does not prove search completeness, semantic entailment, whether every factual sentence was registered, computation correctness, source independence, truthful reviewer attestations, or visual quality. Those remain explicit review duties. Release results should say "controls passed" and identify any limitations rather than claiming the report is factually certified.

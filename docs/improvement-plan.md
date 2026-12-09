# Improve the four workflow skills

The first update adds opt-in Typst builds for the writing skills. Drafting exercises draw on the illustrative transport models in *A Matter of Course*. The engineering exercises use the runnable examples in this repository. Reviewed changes live here and can be synced to the installed Codex copies.

| Order | Unit | Depends on | Scope |
| --- | --- | --- | --- |
| 1 | Shared Typst PDF support | Current LaTeX and Typst samples | Both writing skills' production helpers, contracts, tests, and verification docs |
| 2 | White-paper writing | Unit 1 for the PDF exercise | Technical drafting guidance and Chapters 5–6 evidence as needed |
| 3 | Executive-brief writing | Unit 1 for the PDF exercise | Executive drafting guidance and the bus-lane synthesis evidence |
| 4 | Python engineering | Existing documentation guidance | Skill guidance and checkpoint-export example |
| 5 | Repository refactoring | Existing extraction contract and test runner | Existing migration reference and package-extraction example |
| 6 | Sync to Codex | Review and verification for the skill being synced | The corresponding installed skill directory |

Units 2 and 3 can run independently after unit 1. Units 4 and 5 can start from the current repo independently. Ask for a separate decision before changing the default PDF engine or model policy. Keep each unit independently reviewable.

## 1. Share the PDF behavior across the writing skills

- [x] Add an opt-in `pdf_engine: typst` path to both `scripts/build_report.py` files and expose it through the project configuration. Keep `report.md` and the current evidence and citation pipeline as the inputs. Define how a tracked Typst styling asset is selected and how the build reports an incompatible TeX header or unsupported raw TeX. Preserve the supported legacy page breaks exercised by the pilot.
- [x] Build both sample projects from their manuscripts with the real helper. Check section starts, numbers, tables, figure captions, and citation destinations in the rendered PDFs. Use the bus-wait pilot and the [report workflow tests](verification.md) to exercise math and a relative SVG. Build Markdown and Word from the same project and compare their content. Force one PDF failure and verify that it preserves existing outputs.
- [x] Extend the existing suites to exercise the new engine. Record the renderer version and track styling and filter inputs through the existing freshness checks. A helper change invalidates earlier release fingerprints. Preserve the published examples as historical evidence and regenerate current examples only with actual reviews bound to the new outputs.
- [ ] Compare both engines on the same manuscripts on Windows. Record build time, setup steps, and manual layout repairs across repeat builds. Use those results and the rendered pages to decide whether Typst earns the default for new internal PDFs. Keep existing projects on their configured engine.

The scratch build already preserved both examples' citation links. It needed a conversion for their explicit LaTeX page breaks. It did not exercise the production helper or establish a speed advantage. [Current production checks](verification.md)

## 2. Make the white paper reproducible by a technical reader

- [x] Use Chapter 6's bus-wait derivation as a compact exercise. Give readers the arrival and boarding assumptions, the mechanism, the derivation, and one schedule-aware counterexample. Compare the current instructions with a focused example in `references/writing-and-figures.md` or `references/evaluation.md`. Keep the example where it answers an observed drafting problem.
- [x] Give a fresh technical reader the finished artifact and the commission. Check whether they can recover why the nine-minute gap dominates, reproduce the 2.5 and 4.1 minute means, and name a condition where the result stops applying. Keep any guidance edit only if it resolves a specific failure in the baseline draft. [Writing exercise results](evaluation.md#december-2026-writing-and-engineering-checks)

## 3. Make the executive brief usable on the first page

- [x] Give the reader a concrete decision about comparing a proposed bus lane. Ask what evidence would justify proceeding and what result would change that decision. Reuse the essay's existing sources and carry each decision-changing qualification into the first page. Keep the short direct workflow available and compare it with the compact workflow only when evidence needs repeated review or production.
- [x] Give a fresh reader the first page. Ask them to recover the requested action, why it matters, and one condition that would change their answer. Compare a baseline and revision using the same source packet, commission, and output format. Record how the versions were produced. Put any successful change in the existing first-page or evaluation guidance. [Writing exercise results](evaluation.md#december-2026-writing-and-engineering-checks)

## 4. Help Python readers recover the contract without chat history

- [x] Build on the guidance about comments, docstrings, and recovery constraints. Use the existing checkpoint-export example to show what the public entry point promises and where the reason for restore, publish, and cleanup ordering belongs. Review the skill entry point for repeated guidance and move detail into the existing reference where useful.
- [x] Run the checkpoint-export suite through `run_export`. Check that a completed checkpoint exports the restored state and releases the resource. Inject failed publication and check that the previous artifact survives and pending output is removed. Reuse the historical broken variant to show that the output check catches skipped restoration.
- [x] Ask a fresh Python reader to predict what reaches disk on the completed and failed paths before running the example. Keep prose changes that make the contract easier to recover while preserving actionable detail. [Checkpoint-export checks](../skills/python-engineering/assets/checkpoint-export/test_workflow.py)

## 5. Make live configuration part of migration verification

- [x] Extend the existing invoice-dispatch exercise with one runtime configuration change that affects an observable result. Define the fixture's configuration and precedence in `CONTRACT.md`. Update the comparison row and extend `verify_contract.py` to exercise the relevant compatibility and canonical entry points. Include the CLI if the fixture gives operators a CLI path to the setting.
- [x] First show a target with working imports and argument handling that still reads the packaged default. Change the runtime setting and show that the consumer sees the wrong effect. Then verify the baseline and corrected target through each supported entry point. Preserve the existing receipt, batch, exception, and retry checks.
- [x] Carry the runnable example into `references/refactor-record.md` as one capability row. Use it to show how changing real inputs can expose a migration gap that an import or direct-function check misses. [Existing extraction comparison](../skills/repository-refactoring/assets/package-extraction/CAPABILITY_COMPARISON.md) · [Earlier live-policy miss](evaluation.md#engineering)

## 6. Verify and sync the reviewed repo copies

- [x] Check the skill metadata and reference links. Compare the installed copy with the reviewed repo files before overwriting it so local-only edits are visible. Sync the approved file set and compare the content again, ignoring cache files and line endings.
- [x] Confirm Codex discovers the updated skill names and paths. Run a representative task using the installed copy and its actual helper or example. For writing, confirm the requested renderer and the review status on that artifact.
- [ ] Review the full writing workflow's fixed model and delegation defaults separately. Ask whether the existing restrictions are still intentional before changing them. Record actual review independence and runtime choices in the assessment.

## Recorded baseline

- The installed copies and repo matched across all four skills before the update.
- The checkpoint-export suite passed six tests. The extraction suite passed eight tests at each of the baseline, reference compatibility, and reference canonical entry points. The intentionally incomplete candidate failed.
- Each writing skill ran 67 checks, with 65 passing and two skipped because TeX was absent from the test path. The existing published examples passed release validation. The Typst trial used Pandoc and the saved document JSON directly.
- The plan uses pstack's Sequence Work into Verifiable Units principle to give each change its own observable result.

## Implementation record

- Both production helpers built Markdown, PDF, and Word from the two published sample manuscripts in scratch copies. Inspection of five PDF pages confirmed the expected section starts and matching link inventory. LibreOffice rendered the five Word pages with different section breaks. The published examples retain their original release records.
- Each writing suite passed 67 checks. Two TeX-only checks per skill were skipped. The original PDF samples establish layout and link comparisons. A fresh build-time comparison is open because the configured TeX engine was unavailable.
- The technical and executive changes came from specific cold-reader misses. A second agent read the revisions with the version labels concealed and recovered the corrected distinctions. These checks did not involve intended human readers. [Evaluation notes](evaluation.md#december-2026-writing-and-engineering-checks)
- The Python example passed six checks. The extraction passed ten checks through each of the three supported entry points. The earlier packaged-default reference failed the new configuration cases.
- Codex rediscovered all four installed skills with zero discovery errors. All four copies matched the repo after synchronization. The installed PDF builds and engineering examples ran successfully. The installed writing helpers reported preflight passes on the scratch samples. Those builds carry no new release review attestations.

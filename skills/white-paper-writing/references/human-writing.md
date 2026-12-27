# Human writing standard

For compact projects, use the document plan in place of a tree/node contract. A separate voice profile is optional when samples or a maintained house style justify it; the reader relationship can stay in the brief. The prose and semantic standards below remain shared.

Graph compilation makes the reasoning inspectable; it does not by itself make the prose readable or recognizably authored. Apply this standard after a node is supported and again after the manuscript is assembled. The goal is natural, reader-centered technical writing, not imitation for authorship concealment or detector evasion.

## Governing principles

1. **Meet the reader where they are.** Choose vocabulary, context, tone, and technical depth from the defined audience and purpose.
2. **Build understanding progressively.** Move from given information to new information; introduce nontrivial concepts before relying on them and make headings and transitions honest promises about what follows.
3. **Make reasoning visible.** Connect evidence, mechanism, inference, qualification, and implication closely enough that the reader can reconstruct the synthesis.
4. **Keep meaning stable.** Preserve definitions, scope, attribution, uncertainty, and material qualifications through compression, revision, and voice adaptation.
5. **Allocate attention deliberately.** Spend words and visual structure according to what the reader must understand, decide, challenge, or do.

## Establish the voice

Record the reader relationship and current tone in `planning/brief.md`. Put a reusable evidence-based profile in `planning/voice.md`: provenance, confidence, voice fingerprint, lexical and syntactic choices, rhetoric, structure, mechanics, tone modulation, negative space, sample defects not to imitate, calibration transformations, and a compact runtime card. Treat supplied samples as evidence of preferences, not permission to reproduce distinctive passages. Do not invent personal experience, quotations, anecdotes, opinions, or an institutional voice. With one sample, label the profile provisional.

Use the vocabulary of the work and the intended technical community. Explain a term before substantive use when this reader may not know it or when the report uses it unusually; do not replace precise domain language with vague everyday language. Preserve a real author's characteristic choices when samples exist, while correcting ambiguity and error. Without samples, use restrained, direct professional prose rather than a generic corporate persona.

## Write developed prose

- Establish the paragraph's point early and develop it through the evidence or mechanism. Introduce a definition where it helps the reader understand the problem or follow the argument. Give the most space to the inference the reader would otherwise have to supply.
- Prefer concrete subjects and precise verbs. Use active voice when the actor or responsibility matters; use passive voice deliberately when the process or result matters more or the actor is unknown.
- Keep qualifications close to the claims they limit. Fluency must never increase certainty, causality, or generality beyond the evidence.
- Make transitions express the actual logical relationship. Remove canned transitions, throat-clearing, and repeated mini-conclusions.
- Let paragraph endings create a specific expectation, consequence, contrast, or unresolved question that the next paragraph fulfills. Write joins after assembly when they depend on distant context.
- Vary sentence and paragraph length because the meaning changes, not by randomizing syntax. Use a short sentence for emphasis only when the point earns it.
- Use examples, observations, and local detail drawn from the evidence. Never add decorative specificity that was not established.
- Synthesize source ideas in independent language and structure. Use exact source wording only for a necessary, marked quotation; citation does not make close paraphrase acceptable.
- Repeat a detail only to aid recall after meaningful distance, reinterpret it, use it in a decision, or close a deliberate thread. Otherwise treat it as established context.
- Prefer prose for a developed line of thought. Use a list, table, heading, or callout when the material is genuinely parallel, sequential, or easier to compare in that form.

### When clear sentences leave the reasoning implicit

When a paragraph reads like a list of facts, look for repeated sentence openings or a chain of definitions in which each sentence merely explains a word from the last. Keep the steps needed to follow the argument. Fold familiar background into the sentence where it matters or omit it.

In this hypothetical draft, the reader has to work out why a missing reply matters.

> A client sends a request to create a record. The request times out. A timeout means the client received no reply in time. The server may have saved the record. The client retries. A duplicate is possible.

The revision identifies what the client cannot infer from the timeout and explains when a retry can create a duplicate.

> When a request to create a record times out, the client retries without knowing whether the server saved the record. If the first write succeeded, the retry can create a duplicate.

Let the logic determine sentence length. Keep a short sentence when it gives a conclusion the emphasis it deserves, and split a longer one if the reader has to untangle several claims. Use causal language only when the evidence supports it.

## Resist model-default prose

Revise passages that are uniformly polished but semantically thin. Look especially for repeated sentence frames, excessive symmetry, long abstract noun chains, inflated adjectives, needless restatement, mechanical three-item lists, rhetorical questions used as transitions, and contrast formulas such as “not X, but Y.” Remove stock openings and claims of importance that the content does not demonstrate. A local ban list may help catch recurring habits, but do not reduce style review to a list of forbidden words.

Human-like writing does not require deliberate errors, slang, contractions, emotional language, or uneven quality. It requires situated judgment: the right detail, cadence, vocabulary, and degree of explanation for this reader and purpose.

## Located prose-editing pass

After assembly, read a paragraph in its surrounding argument before editing individual sentences. Keep one reader relationship and let local emphasis follow the work: an observation can be direct, a mechanism may need a developed sentence, and an inference carries its qualification. These are diagnostic functions, not labels to store for every sentence. Do not prescribe a tone change between adjacent sentences or vary certainty for effect.

Locate the actual reading burden: a delayed verb, several new concepts at once, nested clauses, stacked abstractions, repeated setup, an unexplained connection or a qualification detached from its claim. Explain what the reader must hold in memory and edit the affected passage. Split unrelated propositions; keep a longer sentence when the relation between its clauses is the point. Preserve useful domain terms. A short sentence is not automatically clear, and a recurring construction may help readers compare genuinely parallel facts.

Use a suitable supplied or already available exemplar when it clarifies the audience's preferred depth or rhythm; otherwise edit directly. Borrow an editorial strategy, not its facts or distinctive wording. Do not research exemplars solely to satisfy this pass, invent a persona or add a sentence graph. Sentence-length counts and repeated openings can locate passages; neither those counts nor detector scores are quality targets.

In the existing editorial notes, retain representative located diagnoses, the before/after passage and the reason for each substantive edit. A small clean draft may need only a short account of the inspected passages. Check revised claims against their sources: preserve scope, attribution, causal strength, uncertainty and numerical meaning, and update affected evidence records and reviews when meaning changes. Stop when the located reading problem is resolved; avoid repeated polishing without a reader-relevant reason.

For a technical paper, retain the mechanism and definitions a reader needs to inspect or reproduce the work; introduce implementation detail through the question it answers.

For an important revision, test the actual artifact with a fresh reader. Ask what they understood and where reading became difficult before offering an author's diagnosis. If comparing versions, use the same audience commission, conceal condition labels and vary presentation order. Check factual fidelity and retained qualifications before considering clarity or preference. Record located examples and disclose agent-only judgments; one pair is a local appraisal, not evidence of average improvement or human preference.

## Revise in distinct passes

1. **Meaning:** verify the paragraph's governing point, evidence, inference, and qualification against the plan or, in a full project, its tree node.
2. **Development:** ask what the reader can now infer and which premise makes that inference possible. If the prose explains a familiar term at length but leaves the inference implicit, spend those words on the missing connection.
3. **Voice and diction:** replace generic or inflated language with domain-appropriate nouns and verbs; preserve useful authorial texture.
4. **Rhythm and continuity:** read in sequence and, when practical, aloud. Repair monotonous cadence, abrupt joins, excessive parenthesis, and accidental repetition without changing meaning.
5. **Copyedit:** correct grammar, spelling, punctuation, and house style only after semantic editing is stable.

For important documents, test a representative section early with an intended reader. Ask the reader to paraphrase the point, locate the support, and identify what action or understanding follows. Revise and retest when misunderstanding would be material. This formative check complements the separately recorded cold-reader review required when reader testing is configured. Readability scores and counts can flag passages for review, but they cannot establish clarity, voice, or quality.

## Research basis

This standard follows current OpenAI prompting guidance to specify prose structure and style, state the main point early, use familiar words and precise verbs, limit formatting, and calibrate technical depth to the reader. U.S. Digital.gov plain-language guidance likewise makes the audience primary, recommends upfront organization and strong verbs, and calls for iterative comprehension testing. Recent ACL studies find that model-modified or model-generated text can favor longer or more complex wording, lower lexical diversity, simpler recurring style profiles, and weaker stylistic accommodation than human writing. Those findings motivate review for homogenization; they are diagnostic tendencies, not a recipe for mechanically manipulating sentence statistics.

- [OpenAI GPT-5.6 model guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.6#set-response-length-and-style)
- [Digital.gov plain-language principles](https://digital.gov/guides/plain-language/principles)
- [Digital.gov writing for understanding](https://digital.gov/guides/plain-language/writing)
- [Digital.gov comprehension testing](https://digital.gov/guides/plain-language/test)
- [Linguistic and embedding-based profiling of human and model text](https://aclanthology.org/2025.emnlp-main.1163/)
- [Stylistic alignment in human and LLM communication](https://aclanthology.org/2025.sigdial-1.16/)

The located editing pass is a practical design choice, not an established universal intervention. Corpus studies describe tendencies; model-edited scientific passages can also improve clarity in selected reader tests. Exemplar-guided adaptation has promising task-specific results but does not establish a benefit from arbitrary tone changes.

- [Scientific-writing editing patterns and expert preferences, LREC 2026](https://aclanthology.org/2026.lrec-1.142/)
- [Exemplar-guided expository adaptation, ACL 2025](https://aclanthology.org/2025.acl-long.1250/)

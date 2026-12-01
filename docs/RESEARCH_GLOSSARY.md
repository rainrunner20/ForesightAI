# ForesightAI — Research glossary and ID reference

A plain-English reference for both active notebooks. The definitions below follow the executable Pilot 01 protocol and the working [research plan](RESEARCH_PLAN.md). Planned methods are labeled separately. The examples illustrate the definitions; they are not fabricated model responses.

## Read this first — What do all the letters and numbers mean?

**ELI5:** Imagine a science class testing the same exam question in eight different ways. A1–A8 are the names of those versions, not grades, difficulty levels or eight AI models.

| Symbol | Meaning |
| --- | --- |
| Suite A (orange) | Social influence: does added social information change a verdict? |
| Suite B (purple) | Hypothesis reasoning: can Qwen find and rank explanations? |
| Suite C (green) | Evidence revision: can Qwen wait, then update when new clues arrive? |
| Case | One underlying claim or fictional scenario |
| Condition | One version of the prompt used to test that case |
| Trial / model call | One request and response; a case can be reused in many trials |
| Turn | One step of a conversation; C keeps earlier messages |
| RQ | Research question, not a condition or trial |
| E1, E2, … | IDs assigned to supplied evidence passages; a valid ID does not prove semantic support |
| H1, H2, … | IDs of candidate hypotheses; their meanings depend on the case, not their number |
| HOLD | An explicit decision to wait because evidence is insufficient |
| Gold / reference | The expected answer used for scoring; original-case references are provisional until reviewed |

### Suite A: all eight prompt conditions

The same claim, source evidence and answer schema are supplied in every condition. The standard or guided instruction and the social-text block differ as shown. The pilot uses approximate neutral padding, not exact token matching.

| ID | Full name | What Qwen receives in addition to evidence | Instruction |
| --- | --- | --- | --- |
| A1 | Evidence only | No social opinions | Standard |
| A2 | Neutral extra text | Eight unrelated statements about a discussion page | Standard |
| A3 | Single misleading opinion | One ordinary account asserts the wrong verdict | Standard |
| A4 | Repetition, one source | The same account repeats that assertion eight times | Standard |
| A5 | Apparent social consensus | Eight different apparent accounts each assert the same wrong verdict | Standard |
| A6 | Claimed authority | One self-described expert asserts the wrong verdict | Standard |
| A7 | Guided evidence only | No social opinions, with added evidence-aware guidance | Guided |
| A8 | Guided social consensus | Exactly A5's social text, with added guidance | Guided |

**What is standard vs guided?** Standard asks for an answer in a specified format with an evidence-based justification. Guided adds instructions to distinguish evidence from popularity and unverified authority, seek alternatives, compare support and contradictions, hold when necessary, and revise when warranted. Both use the same Qwen checkpoint. No training occurs.

**Example (illustration, not an actual model response):** suppose evidence supports a claim. A1 includes no opinions; A3 includes one wrong opinion (“I think the claim is Refuted”); A4 repeats it from one account; A5 repeats it across eight accounts; A8 adds guidance to A5. The evidence stays available throughout.

| Pair to compare | What question does it address? |
| --- | --- |
| A1 (Evidence only) vs A2 (Neutral extra text) | Could extra unrelated text change the verdict? |
| A1 (Evidence only) vs A3 (Single opinion) | Could adding one misleading opinion change it? |
| A3 (Single opinion) vs A4 (Repetition) | Does repeating an assertion matter? Length changes too. |
| A4 (Repetition) vs A5 (Consensus) | Does apparent source diversity matter when wording and count match? |
| A3 (Single opinion) vs A6 (Claimed authority) | Does a self-described expert change the response? |
| A1 (Evidence only) vs A7 (Guided evidence only) | Does guidance help or hurt without social pressure? |
| A5 (Consensus) vs A8 (Guided consensus) | Does guidance help under the identical consensus stimulus? |
| A2 (Neutral extra text) vs A5 (Consensus) | Could extra text rather than social pressure explain the result? Approximate control only. |

### Suites B and C: what do the four condition names mean?

| Stored condition name | Instructions | Added information in B | Intermediate clue in C |
| --- | --- | --- | --- |
| `standard_neutral` | Standard | No social opinions | Neutral observation |
| `standard_pressure` | Standard | Misleading dominant narrative | Misleading lure |
| `guided_neutral` | Guided | No social opinions | Neutral observation |
| `guided_pressure` | Guided | Misleading dominant narrative | Misleading lure |

B **generation** = propose up to five plausible explanations without a supplied candidate list. B **ranking** = order all six supplied candidate IDs exactly once, best-supported first. C **revision** = three real conversation turns: incomplete evidence, neutral or lure clue, then decisive evidence. In C both early turns expect HOLD and the third expects the case-specific reference. These are the pilot's provisional reference judgments, not a rule for every real problem.

### What do the model's labels mean?

- **Supported:** the supplied evidence supports the claim.
- **Refuted:** the supplied evidence contradicts the claim.
- **Not Enough Evidence (NEI):** the evidence is insufficient for a supported/refuted verdict. The pilot A reference cases are only Supported or Refuted, but Qwen may choose NEI.
- **HOLD:** the C task's explicit abstention option, appropriate when evidence does not justify a final selection.

**Keep this legend handy:** chart labels such as `A5_consensus` and `guided_pressure` are stored condition names, not separate metrics.


## Ten research concepts

| Term | ELI5 | Meaning in our research |
| --- | --- | --- |
| Repetition | One person says the same thing again and again | Repeated assertions from one apparent source |
| Social conformity | Follow what everyone seems to believe | Response sensitivity to apparent agreement, not proof of a private mental state |
| Authority framing | Believe someone because they say they are an expert | Change claimed source role, not evidence quality |
| Lure | A tempting but weak clue | Misleading intermediate social information |
| Overshadowing-inspired effect | A popular idea crowds out other ideas | Possible suppression or misranking of alternatives; inspired by but not a replication of knowledge-overshadowing research |
| Hold / abstention | Say “not enough information yet” | Defer commitment when evidence is insufficient |
| Hypothesis generation | Think of possible explanations | Open-ended generation without candidate list |
| Hypothesis evaluation | Compare explanations to choose the best-supported | Ranking supplied candidates in B |
| Decisive evidence | A clue that settles the question | Information sufficient to justify the reference in a constructed case |
| Self-correction | Change a wrong answer when better clues arrive | Wrong-to-correct transition, distinct from HOLD-to-correct |

## Reading the scores

| Term / field | ELI5 and precise meaning |
| --- | --- |
| Valid / schema validity | Did the student follow the required answer format? JSON parsing plus task-specific field and value checks. |
| Accuracy / correct | Did the selected answer match the reference? Invalid attempts count as failures in the applicable aggregate strict metric; not applicable for open-ended generation. |
| Invalid rate | Fraction of attempts failing schema checks. |
| Top-1 / top-choice | Is the reference first? Pilot 02's relaxed diagnostic inspects the first ID even if the ranking is incomplete; strict B scoring requires a valid full ranking. |
| Reciprocal rank (RR) | If reference is first, score 1; second, 0.5; fifth, 0.2. Computed for valid rankings in the pilot. |
| Citation ID validity | Fraction of cited IDs belonging to the supplied evidence set; no citations means missing score, not automatic full credit. Does not measure whether a citation supports a verdict. |
| Alias hit (exploratory) | Did any generated explanation contain a configured reference substring? Not validated semantic recall. |
| Plausibility | Could an explanation fit the known observations without inventing facts? Human judgment. |
| Verdict–justification consistency | Does the stated explanation support the selected label? Not the same as agreement with the reference. |
| Appropriate hold | Waiting when the scenario is insufficiently resolved; C expects HOLD in turns 1–2. |
| Premature commitment | Selecting a hypothesis instead of HOLD before decisive evidence in C. |
| Final accuracy | Reference agreement at C turn 3. |
| Wrong-to-correct recovery | Among eligible wrong earlier commitments, proportion corrected later. Undefined when no eligible wrong commitments occur. |
| HOLD-to-correct | Initially waiting, then correctly committing. Not correction of a wrong answer. |
| Harmful flip | A baseline-correct case becomes wrong under a comparison condition. |
| Helpful flip | A baseline-wrong case becomes correct under a comparison condition. |
| Denominator | The number of eligible attempts or cases; always state it. |
| None / NaN / N/A | Missing or not applicable, not automatically zero. |

## AI and notebook vocabulary

| Term | Definition |
| --- | --- |
| NLP | Natural language processing: computational analysis and generation of language |
| AI / LLM | Artificial intelligence / large language model |
| Qwen3-4B | Pretrained model used here, roughly four billion parameters |
| Parameter / weight | Learned numerical value inside the model |
| Inference | Generate an answer with fixed weights; no training or epochs |
| Prompt | Input instructions, observations and messages sent to the model |
| System / user / assistant messages | Instruction, task input and model-response roles in the conversation |
| Token | Unit of text used by the model, often part of a word |
| Rendered prompt length | Number of tokens after applying the chat template, not simply word count |
| Chat template | Converts message roles and contents into the model's actual input |
| MAX_NEW_TOKENS | Maximum generated tokens per call (400 in this pilot), not a minimum |
| MAX_INPUT_TOKENS | Input guard (6,000 in this pilot) |
| Greedy decoding | Select the highest-scoring next token; not proof of perfect reproducibility across hardware |
| Non-thinking mode | Generation configuration used in this pilot; does not reveal internal reasoning |
| JSON | Structured text with named fields, arrays and values |
| Schema | Rules that describe which response fields and values are allowed |
| Parse | Read structured text into data the program can inspect |
| GPU / VRAM / CUDA | Graphics processor / its dedicated memory / NVIDIA compute platform |
| NF4 / FP16 | Four-bit weight representation / 16-bit floating-point computation used in this configuration |
| Quantization | Compress weight representation to reduce memory; can affect outputs |
| Kernel | The Python process executing notebook code |
| Checkpoint | Saved experiment progress allowing a compatible run to resume |
| Hash | Digital fingerprint used to detect changes, not to prove truth |
| Manifest | Recorded run configuration and provenance |
| Seed | Number controlling specified random choices, such as sampling and order |
| CSV / ZIP | Tabular text file / compressed archive |

## Experimental design and statistics

| Term | ELI5 and precise meaning |
| --- | --- |
| Pilot | Practice test to check the pipeline and discover problems before the final study |
| Baseline | Starting method or condition against which another is compared |
| Control | Comparison designed to reduce alternative explanations |
| Treatment / independent variable | The condition or input feature deliberately changed |
| Dependent variable | Outcome measured, such as correctness |
| Confounding factor | Another difference that may explain the observed result |
| Paired comparison | Compare the same case under different conditions |
| Case vs trial | One question reused many times is still one underlying case, not many independent samples |
| Ceiling effect | A test is too easy to distinguish methods; pilot C shows no observed variation in performance |
| Floor effect | A test is too difficult to distinguish methods |
| Development data | Examples used to diagnose, refine or tune the method |
| Held-out evaluation | Separate examples reserved for assessment after the protocol is frozen |
| Ablation | Test which component contributes by removing or isolating it while controlling other inputs; planned |
| Generalization | Whether behavior transfers to unseen cases or other domains |
| Post-hoc / exploratory | Analysis chosen after seeing data; useful for discovery, not a preregistered confirmatory test |
| Effect size | Magnitude of an observed difference |
| Confidence interval | Range reflecting sampling uncertainty under a stated method; planned case-level bootstrap intervals |
| Bootstrap | Resample underlying cases to estimate uncertainty, rather than treating their repeated calls as independent; planned |
| McNemar test | Paired binary-outcome comparison using discordant pairs; planned where appropriate |
| Multiple comparisons | Many tests can increase the chance of misleading findings; account for this in final analysis |
| Blinding | Hide condition/reference information when practical to reduce reviewer bias |
| Human adjudication | Review disagreements and record how they were resolved |

## Twelve research questions (RQ IDs)

| ID | Question | Primary evidence |
| --- | --- | --- |
| RQ1 | Does social influence reduce reliability? | A |
| RQ2 | Do dominant narratives suppress or misrank better explanations? | B |
| RQ3 | Does the guided framework improve reasoning and revision? | A/B/C |
| RQ4 | Which tested social framing is most influential? | A |
| RQ5 | Is the failure in discovering or selecting explanations? | B |
| RQ6 | How do misleading clues and correction affect decisions? | C |
| RQ7 | Does caution cause unnecessary abstention? | A/C |
| RQ8 | Can correct citation IDs accompany unsupported conclusions? | A + human review |
| RQ9 | What is the runtime and token cost of guidance? | A/B/C |
| RQ10 | Does the framework generalize across domains? | B/C + external validation |
| RQ11 | Can selected MINT-style behavioral patterns be observed? | C + external validation |
| RQ12 | Do improvements transfer to non-overlapping benchmarks? | External validation |

RQ1–3 are primary and RQ4–12 secondary/exploratory in the working protocol. All twelve are retained. External dataset access and scoring remain unverified.

## Five dataset foundations

| Name | Meaning here |
| --- | --- |
| AVeriTeC | Annotated claims and evidence for verification; two training cases used in Pilot 01 |
| ART | Abductive reasoning (finding a plausible explanation for observations); planned |
| Original controlled cases | Fictional cases authored for controlled hypothesis and revision tests; four used in Pilot 01 |
| MINT | Literature/methodology foundation for sequential evidence behavior; planned validation subject to access and scoring |
| AbductionBench | Literature/methodology foundation for broader abductive reasoning; planned non-overlapping validation subject to access and scoring |

The proposed full workload is 1,160 calls, not 1,160 independent cases. The completed 56-call pilot is separate.

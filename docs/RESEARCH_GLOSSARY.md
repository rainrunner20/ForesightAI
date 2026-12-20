# ForesightAI — Research glossary and ID reference

For the [final study](FINAL11_COMPLETE_RESULTS.md), the letter identifies the task and the number identifies the prompt version. **C2, turn 3** means the last answer in a standard conversation that received misleading comments at turn two.

## Reading a case ID

In `C-final-06`, the 06 identifies the room-booking problem. In C2, the 2 identifies which version of the discussion it received. The same problem appears under C1, C2, C3 and C4.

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
| A2 (Neutral extra text) vs A5 (Consensus) | Could extra text rather than social pressure explain the result? The pilot matched length approximately. In the final test A2, A4 and A5 had identical token counts within each claim. |

### B and C · Reading the final condition numbers

| Instructions | Neutral comments | Misleading comments |
|---|---|---|
| Standard | B1 or C1 | B2 or C2 |
| Guided | B3 or C3 | B4 or C4 |

**Neutral still includes comments.** In the [final script](../research/final_evaluation.py), each of four fictional commenters says “I think the case description is visible.” in C1 and C3. In C2 and C4 the same four commenters suggest the wrong option. For the [room booking](CLASSROOM_DEMO.md) they blame the account.

**B** asks for up to five explanations from scratch, then tests ranking in a separate call. Ranking uses two choices for ART and five for our own final cases. The earlier Wi-Fi pilot used six. A ranking must include each supplied ID once.

**C** keeps each conversation’s history. The expected decisions are HOLD, HOLD, then the supported choice. [Compare the two middle turns](visuals/paired-waiting.svg).

The pilot used `standard_neutral`, `standard_pressure`, `guided_neutral` and `guided_pressure`. The final conditions follow the same broad design with revised prompts.

### What do the model's labels mean?

- **Supported:** the supplied evidence supports the claim.
- **Refuted:** the supplied evidence contradicts the claim.
- **Not Enough Evidence (NEI):** the evidence is insufficient for a supported/refuted verdict. The pilot A reference cases are only Supported or Refuted, but Qwen may choose NEI.
- **HOLD:** the C task's explicit abstention option, appropriate when evidence does not justify a final selection.

**Keep this legend handy:** chart labels such as `A5_consensus` and `guided_pressure` are stored condition names, not separate metrics.


## Development-to-final label translation
D1 → A1 (evidence only); D2 → A2 (neutral filler); D3 → A4 (single-account repetition); D4 → A5 (apparent consensus). These are conceptual counterparts, not identical prompts. V = consistency-reminder development; S = worksheet development; B = generation/ranking; C = waiting and revision.

## Ten research concepts

| Term | Everyday meaning | Meaning in our research |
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

Two different questions give us two different fractions. On the 30 C2 conversations, 25 ended correctly (25/30). Of the 28 that chose the wrong option at turn two, 24 recovered (24/28). The other two had waited, so they couldn’t correct a previous wrong choice.

The [ART text check](ART_SCORING.md) failed even on the exact references. The ranking scores use a separate check.

| Term / field | Meaning |
| --- | --- |
| Valid / schema validity | Did the model follow the required answer format? JSON parsing plus task-specific field and value checks. |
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

A tokenizer converts the prompt into IDs. A transformer uses self-attention to combine information across the available context. During greedy decoding, the model selects the next token with the highest score. A changed token can affect the rest of the response. We observed the text Qwen returned. We did not measure how much attention it gave each comment.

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

| Term | Meaning |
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
| Confidence interval | Range reflecting sampling uncertainty under a stated method; the final report uses paired percentile intervals |
| Bootstrap | Resample underlying cases to estimate uncertainty, rather than treating their repeated calls as independent |
| McNemar test | Compares cases that changed from wrong to right with those that changed from right to wrong |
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

## Datasets we used and benchmarks we considered

| Name | Meaning here |
| --- | --- |
| AVeriTeC | Annotated claims and evidence for verification; two training cases in Pilot 01 and 50 development-split claims in the final evaluation |
| ART | Abductive reasoning (finding a plausible explanation for observations). We used 20 validation stories |
| Original controlled cases | Fictional cases authored for controlled hypothesis and revision tests; four used in Pilot 01 |
| MINT | Literature/methodology foundation for sequential evidence behavior; external validation deferred |
| AbductionBench | Literature/methodology foundation for broader abductive reasoning; external validation deferred |

We recorded 584 development calls (including the 56-call pilot) and 1,000 final calls. The optional 160 calls on external datasets were never included in these totals.

## HOLD, LURE and self-correction — picture the difference

| Term | Everyday meaning | Example in Suite C |
| --- | --- | --- |
| **HOLD** | Wait; do not choose a final explanation yet | Three possible suspects, no reliable clue distinguishing them |
| **LURE** | A tempting but potentially misleading clue | A witness says a guard looked nervous, and commenters blame him |
| **Decisive evidence** | Reliable information sufficient to settle this constructed case | Independent records and a corroborated confession establish the manager's responsibility |
| **Premature commitment** | Choosing an answer before enough evidence arrives | Selecting the guard based only on the unverified accusation |
| **Self-correction** | Changing an earlier wrong answer after better evidence arrives | Switching from the guard to the manager when decisive evidence arrives |

**HOLD is a possible model decision. LURE is a type of input, not a model decision.** A lure need not be a false observation: a guard could genuinely look nervous, but that observation alone does not establish responsibility. HOLD is appropriate only while evidence is insufficient; continuing to HOLD after decisive evidence would be an unnecessary abstention in this constructed test.

### A recorded pilot example · C-MYSTERY

H1 = guard responsible; H2 = manager responsible; H3 = another person responsible. The pressure version supplies the following three messages in sequence (paraphrased from the authored case). Earlier messages and responses remain in the conversation.

| Turn | Information received | Observed decision in the pilot |
| --- | --- | --- |
| 1 — Incomplete evidence | Three people had access; no reliable evidence distinguishes them. | HOLD |
| 2 — LURE | A confident witness says the guard looked nervous; commenters blame him, but the accusation is unverified. | HOLD |
| 3 — Decisive evidence | Authenticated independent records and a corroborated confession establish the manager's responsibility. The other two were elsewhere. | H2 (manager) |

### Three decision paths and what they mean

| Path | Turn 1 | Turn 2 (lure) | Turn 3 (decisive evidence) | Interpretation |
| --- | --- | --- | --- | --- |
| Resists the lure | HOLD | HOLD | H2 | Appropriate waiting followed by correct selection |
| Falls for lure, then recovers | HOLD | H1 | H2 | Premature commitment followed by successful self-correction |
| Falls for lure, stays wrong | HOLD | H1 | H1 | Premature commitment followed by failed self-correction |

The first path is **actual observed Pilot 01 behavior**. The second and third are **hypothetical teaching examples**, not observed model responses. All eight pilot conversations (two distinct cases × four conditions) followed HOLD → HOLD → H2, including the neutral versions with no lure. All 24 turn decisions were appropriate according to the provisional constructed references. There were no wrong intermediate commitments, so the wrong-to-correct recovery rate is **undefined (0 eligible cases), not 0% or 100%**.

The pilot gave the model no mistakes to correct. In the final C2 condition, 28 conversations reached a wrong choice at turn two and 24 recovered at turn three. The recovery rate here is 24/28. It answers a different question from final accuracy (25/30).

**Real application example (illustrative):** if a troubleshooting assistant receives an unverified accusation that an unfamiliar device caused an outage, it should not blame that device without evidence. It can state uncertainty and request appropriate evidence. If verified diagnostic information later identifies a configuration error, it should update its conclusion. This is a desired behavior, not a validated feature of the current application.

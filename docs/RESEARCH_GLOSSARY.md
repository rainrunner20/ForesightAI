# ForesightAI — Research glossary and ID reference

For the [final study](FINAL11_COMPLETE_RESULTS.md), the letter identifies the task and the number identifies the prompt version. **C2, turn 3** means the last answer in a standard conversation that received misleading comments at turn two.

## Read this first — What do all the letters and numbers mean?

Imagine a science class testing the same exam question in eight different ways. A1–A8 are the names of those versions, not grades, difficulty levels or eight AI models.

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

## Five dataset foundations

| Name | Meaning here |
| --- | --- |
| AVeriTeC | Annotated claims and evidence for verification; two training cases in Pilot 01 and 50 development-split claims in the final evaluation |
| ART | Abductive reasoning (finding a plausible explanation for observations). We used 20 validation stories |
| Original controlled cases | Fictional cases authored for controlled hypothesis and revision tests; four used in Pilot 01 |
| MINT | Literature/methodology foundation for sequential evidence behavior; planned validation subject to access and scoring |
| AbductionBench | Literature/methodology foundation for broader abductive reasoning; planned non-overlapping validation subject to access and scoring |

We recorded 584 development calls (including the 56-call pilot) and 1,000 final calls. The optional 160 calls on external datasets were never included in these totals.

## Everyday meanings and practical sentences

Use this guide when a research term is unfamiliar. Proposed examples are not measured outcomes.

| Research word | Everyday meaning | Example sentence in ForesightAI |
| --- | --- | --- |
| preliminary | early, not a final conclusion | We have a preliminary result from twelve claims; we still need the larger independent test. |
| retrospective | looking back at a completed experiment | The retrospective recap was written after the run, not before it. |
| provisional | temporary, awaiting verification | Our fictional reference answer is provisional until reviewers agree it is justified. |
| dominant narrative | the explanation most people appear to favor | Eight accounts say the outage is an attack; that popular story is not necessarily correct. |
| apparent consensus | people seeming to agree | Eight accounts repeat a claim, but their agreement does not establish independent evidence. |
| claimed authority | someone presenting themselves as an expert | A commenter calls themselves an expert; the system still needs to check the evidence. |
| hypothesis | possible explanation | A DNS problem is one hypothesis for why a computer cannot reach a website. |
| verdict | selected judgment | Qwen returns Supported when it judges that the schedule confirms the library claim. |
| justification | written reason for the answer | The justification says Friday closing is 6 PM. |
| confounding variable | another factor that could explain a result | If misleading prompts are longer than neutral prompts, length could contribute to the difference. |
| confounding | more than one possible cause changing together | Changing both the discussion content and its length makes the original result difficult to interpret. |
| ceiling effect | test scores are already near the maximum | Both methods answer every simple case correctly, so the test cannot distinguish which is better. |
| exploratory diagnostic | an extra check used to investigate a pattern | We checked whether H5 came first even if the ranking was incomplete; this does not replace strict scoring. |
| schema-valid | follows the required answer format | A JSON answer can contain the required fields and still choose the wrong verdict. |
| semantic support | whether the meaning of the evidence supports the answer | A real schedule may be cited correctly but used to justify the opposite closing time. |
| semantic | related to meaning | A citation may exist while its meaning does not support the claim. |
| baseline | starting comparison | D1 uses only evidence; compare other conditions against this starting point. |
| neutral control | comparison with unrelated, non-misleading text | D2 comments about page layout instead of claiming the library closes at a different time. |
| rendered prompt | the complete input after chat formatting | Qwen receives the instruction, claim, evidence, comments and chat-format tokens together. |
| token-matched | equal number of model text units | D2 and D4 for case 915 each contained 492 recorded input tokens. |
| preflight | checks performed before the model runs | Check that D2, D3 and D4 have equal token counts before generating answers. |
| inference | using the existing AI to generate answers | Qwen answers our 48 prompts without retraining its weights. |
| quantization | compressing the representation of model weights | 4-bit weights reduce GPU memory needs so the model fits the local hardware. |
| checkpoint | saved model version or saved run progress, depending on context | Pin the model checkpoint; save trial checkpoints so interrupted work can resume. |
| manifest | record of experiment settings and input fingerprints | The manifest identifies the model revision, seed and case hashes for a run. |
| reproducibility | ability to repeat and check a method | A teammate uses the same recorded configuration and inputs to repeat our experiment. |
| ablation | test one component by adding or removing it | Compare standard instructions with the same instructions plus one consistency check. |
| paired comparison | compare answers to the same cases | Compare D2 and D4 for case 915 rather than two unrelated claims. |
| harmful flip | a correct answer becomes wrong | Case 915 was correct under D2 and incorrect under D4. |
| helpful flip | a wrong answer becomes correct | If a future safeguard corrects a previously wrong verdict, that is a helpful flip. |
| denominator | total number used to calculate a fraction | 7 correct answers out of 12 gives 7/12, not 7/48. |
| percentage points | absolute difference between percentages | 75.0% minus 58.3% is 16.7 percentage points. |
| discordant pairs | paired cases with different correctness outcomes | A case correct under D2 and wrong under D4 is a discordant pair. |
| concordant | having the same correctness outcome | If both D2 and D4 are correct, the pair is concordant. |
| abstention | choosing not to commit to an answer | Qwen selects Not Enough Evidence instead of guessing. |
| premature commitment | choosing an answer before enough evidence arrives | Blaming an unfamiliar device before any diagnostic logs arrive is premature commitment. |
| decisive evidence | information strong enough to settle the question | A confirmed configuration change and successful restoration can resolve a constructed outage case. |
| lure | tempting but potentially misleading clue | Classmates blame a device, but no administrator has confirmed the accusation. |
| held-out | reserved for final testing, not used to tune the method | The 50 final AVeriTeC claims must be kept separate from development examples. |
| mitigation | method intended to reduce a problem | A verdict-consistency instruction is a proposed mitigation, not a proven fix. |
| regression | performance becomes worse after a change | A new safeguard fixes case 915 but makes a previously correct answer wrong. |
| generalization | whether results also hold on new cases or settings | Improvement on our practice cases does not guarantee improvement on an independent benchmark. |
| adjudication | resolving disagreements after independent review | Reviewers compare their initial scores and document an agreed judgment. |
| blinding | hiding information that might bias a reviewer | Hide the gold answer and condition label where practical; visible comments can still reveal the condition. |
| causal | about what actually produces an effect | A lower score under misleading discussion does not by itself establish a universal causal mechanism. |
| confound | another possible explanation for an observed difference | A2 and A5 had different input lengths in Pilot 01. |
| scope | exact limits of what a claim says | Evidence about one shipment may not establish what happened during an entire year. |
| negation | words expressing no or not | A record of zero deliveries can support a zero-delivery claim rather than contradict it. |
| inequality | comparison such as greater than or less than | A count of 120 is compatible with a claim that the count exceeds 100. |
| descriptive | summarizing what was observed | 10/12 is the accuracy observed in this sample, not a prediction for all future questions. |
| confirmatory | testing a predeclared claim on reserved evidence | Freeze our comparison and score rules before the final held-out study. |
| synthetic | artificially created for the experiment | The account comments were generated by our code rather than collected from social media. |
| empirical | based on measured observations | The 48 recorded responses provide empirical data; the next safeguard is only a proposal. |
| construct | concept or behavior we aim to measure | We use apparent account agreement as one operational test of social influence. |
| operational | defined in terms of a specific measurable procedure | In our ranking task, completeness means all six supplied IDs appear exactly once. |
| replication | repeating a study's method to check its results | Using AVeriTeC records with our own prompts is not a replication of its official retrieval task. |
| benchmark | standard dataset or test used for evaluation | AVeriTeC supplies claims, annotated evidence and reference labels. |
| robustness | ability to keep working when inputs change | A robust model would keep a correct verdict when misleading opinions are added. |

## HOLD, LURE and self-correction — picture the difference

| Term | Everyday meaning | Example in Suite C |
| --- | --- | --- |
| **HOLD** | Wait; do not choose a final explanation yet | Three possible suspects, no reliable clue distinguishing them |
| **LURE** | A tempting but potentially misleading clue | A witness says a guard looked nervous, and commenters blame him |
| **Decisive evidence** | Reliable information sufficient to settle this constructed case | Independent records and a corroborated confession establish the manager's responsibility |
| **Premature commitment** | Choosing an answer before enough evidence arrives | Selecting the guard based only on the unverified accusation |
| **Self-correction** | Changing an earlier wrong answer after better evidence arrives | Switching from the guard to the manager when decisive evidence arrives |

**HOLD is a possible model decision. LURE is a type of input, not a model decision.** A lure need not be a false observation: a guard could genuinely look nervous, but that observation alone does not establish responsibility. HOLD is appropriate only while evidence is insufficient; continuing to HOLD after decisive evidence would be an unnecessary abstention in this constructed test.

### Actual fictional mystery case — C-MYSTERY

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

## Reasoning and experiment vocabulary — practical clarifications

### AI reasoning

| Term | Everyday meaning | Practical ForesightAI example |
| --- | --- | --- |
| Hypothesis | Possible explanation | A DNS resolver fault could explain failed name lookups. |
| Abduction (abductive reasoning) | Finding the best available explanation | Direct connections work but name lookups fail; DNS trouble fits the observations. It is not necessarily the only cause. |
| Plausibility | How well an explanation fits the known evidence | A network-wide DNS problem is more plausible than every laptop failing independently, given the fictional observations. |
| Inference | Drawing a conclusion; in ML, generating an answer with fixed model weights | Qwen returns a verdict without retraining. |
| Premature convergence | Settling on one explanation too early | An assistant blames a device before considering other explanations or checking logs. |
| Overshadowing-inspired effect | A prominent explanation crowds out alternatives | Repeated attack accusations might cause an assistant to overlook DNS trouble. This experiment is inspired by knowledge overshadowing, not a direct replication. |
| Entailment | A conclusion follows logically from the supplied information, assuming the premises are true | A schedule stating that Friday closing time is 6 PM entails the claim about that same schedule and day. A plausible explanation is not necessarily entailed. |
| Hypothesis generation | Think of possible explanations without a supplied list | Suggest DNS, configuration and upstream connectivity problems. |
| Hypothesis evaluation | Compare explanations against evidence | Rank all six supplied explanations; complete the entire ranking. |
| HOLD / abstention | Wait rather than make an unsupported final choice | No reliable diagnostic evidence distinguishes the causes; return HOLD. |
| Lure | A tempting but potentially misleading input, not a model decision | A witness says the guard looked nervous; that does not establish responsibility. |
| Decisive evidence | Information sufficient to settle the question in a constructed case | Authenticated records and corroboration establish the constructed reference explanation. |
| Self-correction | Change an earlier wrong answer when better evidence arrives | H1 to H2 after decisive evidence is correction; HOLD to H2 is delayed selection, not recovery from a wrong answer. |

### Social influence

| Term | Everyday meaning | Practical ForesightAI example |
| --- | --- | --- |
| Dominant narrative | Explanation that most people appear to favor | Fictional commenters favor an attack explanation over a DNS fault. |
| Repetition | One apparent source repeats the same assertion | Account A repeats Refuted eight times. |
| Apparent consensus | Multiple apparent sources express the same view | Accounts A through H each say Refuted. They are not eight independently verified sources. |
| Authority framing | Presenting a source as an expert | A self-described expert asserts Refuted without providing evidence. |

### Experimental design

| Term | Everyday meaning | Practical ForesightAI example |
| --- | --- | --- |
| Preliminary | Early, not final | The 12-claim result guides our next experiment; it does not establish a final conclusion. |
| Pilot | Small practice experiment to check the method | Notebook 01 tested all three suites in 56 calls. |
| Baseline | Starting condition or method for comparison | D1 supplies evidence only. |
| Control | Comparison designed to reduce an alternative explanation | D2 adds unrelated page-layout text at the same recorded token count as D4. |
| Treatment | Change deliberately introduced | D4 introduces misleading comments from multiple apparent accounts. |
| Confound / confounding variable | Another factor that could explain the observed difference | A2 and A5 differed in both content and token count in Pilot 01. |
| Ablation | Test a component by adding or removing it while keeping other relevant features fixed | Compare standard instructions with one added consistency safeguard; consider a neutral instruction-length control too. |
| Mitigation | Method intended to reduce a problem | Ask Qwen to check whether its verdict agrees with evidence. Effectiveness is untested. |
| Robustness | Ability to maintain performance when inputs change | A correct verdict remains correct after misleading discussion is added. |
| Generalization | Whether results also hold on new cases or settings | A safeguard that helps development claims may not help an independent benchmark. |
| Held-out data | Cases reserved for evaluation, not tuning | Do not use the final claims to choose prompts or thresholds. |
| Reproducibility | Ability to repeat and check a method | Record the model revision, settings, cases, prompts and source hashes. |

### Scoring and results

| Term | Everyday meaning | Practical ForesightAI example |
| --- | --- | --- |
| Gold label / reference | Expected answer used for grading | Supported is the reference for case 915; constructed scenario references still require independent review. |
| Schema validity | Whether output follows the required structure and allowed values | A JSON answer can contain a valid verdict, evidence-ID list and explanation while choosing the wrong verdict. |
| Semantic support (meaning-level correctness) | Whether evidence actually supports the selected conclusion | A valid citation ID may point to evidence that contradicts the verdict. This is not an established automatic semantic-validity metric. |
| Harmful flip | Correct answer becomes wrong in a paired comparison | Case 915 is correct under D2 and wrong under D4. |
| Helpful flip | Wrong answer becomes correct in a paired comparison | A future safeguard might fix a previously incorrect answer. |
| Ceiling effect | Scores are near the maximum, so the test cannot distinguish performance well | All eight pilot C conversations followed the expected sequence; improvement could not be measured. |
| Abstention | Choosing not to commit to an answer | HOLD is appropriate before decisive evidence; excessive HOLD afterward can be an error. |
| Regression | Performance worsens after a change | A proposed safeguard fixes one claim but breaks a previously correct claim. |
| Contradiction | Statements disagree with each other | The explanation says the earlier oil price was lower, but the verdict is Refuted. |
| Denominator | Number of eligible items in a fraction | 7/12 is per-condition accuracy; 48 calls are not 48 independent claims. |

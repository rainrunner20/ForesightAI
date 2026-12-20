# Journey playback and sources

Open [Journey](http://127.0.0.1:8765/journey) on the native server. The [reservation case](CLASSROOM_DEMO.md) is the easiest way to see how a decision changes over three turns.

## Which results are recorded?

- **Investigate**: public search with consent (or selected fictional/pasted excerpts), NLP ledger, then actual Qwen responses. The playback reconstructs observed completed operations, not hidden reasoning or a token-level live trace.
- **Recorded mystery**: actual standard/guided decisions from the existing fictional reservation experiment; explanations paraphrased.
- **Real outage**: educational reconstruction of July 19, 2024 CrowdStrike outage. The initial rumors and technician comment are simulated. The documented finding comes from CrowdStrike's official August 6 root-cause analysis (https://www.crowdstrike.com/en-us/blog/channel-file-291-rca-available/) and July 19 statement (https://www.crowdstrike.com/en-us/blog/to-our-customers-and-partners/). No model performance is measured in this reconstruction.

## Using the timeline

Select **All events** to open the timeline. Use **Back** or **Next step** to compare consecutive decisions. **Step by step** pauses after each transition. The **Final report** collects the results shown so far.

In a live session the player pauses at the last available event until the server returns another result. The final report summarizes the events already displayed. Only exact repeats move into a group. Reduced motion turns off the flying clue animation.

## Reading the markers

Start with the [room reservation](CLASSROOM_DEMO.md). When the four comments group together, check what each person said. Repeated wording gives us a count of messages. It tells us very little about whether anyone checked the schedule.

| Marker | What the app found |
|---|---|
| Purple | Messages with identical normalized wording |
| Blue or red | A similar pair or a possible contradiction |
| Mint | A source ID cited by the model or an option it selected |
| Gray concept label | No matching event in the part of the timeline shown |

**Observed** means the event appears in the trace. **Possible signal** indicates a pattern worth checking. **Research setup** describes a condition we already know from the recorded experiment.

For a new investigation, select excerpts or collect public leads with consent. Revisit earlier rounds using the timeline. On a live case we rarely have an answer key, so we can see that the model changed its answer without knowing whether it corrected a mistake.

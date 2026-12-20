# What can be checked from this repository?

| Available here | What it lets you check |
|---|---|
| [110 cases](../datasets/) | Inspect the facts, alternatives and answer keys. Compare file hashes with the dataset index. |
| [Final runner](../research/final_evaluation.py) | Trace prompt construction, saved progress and automatic scoring. |
| [Published counts](FINAL11_COMPLETE_RESULTS.md) | Recalculate rates and paired changes from the tables. |
| [Software tests](../tests/) | Check how the implementation handles controlled inputs. |

The private archive contains raw responses and the original run records. Recomputing every score from the original text requires that archive. The [partial audit](../research/final11_partial_analysis.py) accepts only the original 603-response ZIP. It will reject the completed ZIP.

The archived notebooks describe the conditions at the time they were written. In particular, executable notebook 11 stops at the checkpoint. [Chapter 05](../notebooks/05_Final_Results.ipynb) covers the completed run.

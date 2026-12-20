# Where the results come from

```mermaid
flowchart TD
  A["110 cases"] --> B["Python builds prompt variants"]
  B --> C["Qwen3-4B generates a response"]
  C --> D["Save response and score"]
  D --> E{"More turns in this conversation?"}
  E -->|Yes| F["Add previous answer and next clue"]
  F --> C
  E -->|No| G["Pair scores by case and condition"]
```

The [runner](../research/final_evaluation.py) keeps each conversation’s own history. Once two answers differ, later turns can contain different earlier answers even when the new evidence is identical. This matters when interpreting [revision](CLASSROOM_DEMO.md).

## Where the scores come from

The runner uses the case ID to select an answer key and the task to select a scoring rule. In B, for example, a ranked list is checked by candidate ID. Free text goes through a phrase matcher. [Testing that matcher on the ART references](ART_SCORING.md) exposed a problem with terminal punctuation.

## The interactive application

| Mode | Input | Output |
|---|---|---|
| Replay | Stored case and decisions | Timeline of a previous run |
| Local inference | Entered case and selected excerpts | New responses from the local model |
| Optional extension | Separate training examples | A small adapter that needs its own evaluation |

Studio and Journey visualize observable events, such as a changed decision or a repeated phrase. The animation cannot show the model’s hidden reasoning. Live sources and optional training stay outside the fixed study.

[Demo setup](../demo_lab/) · [Extensions](STUDIO_EXTENSION.md) · [Repository map](REPOSITORY_MAP.md) · [Security](../SECURITY.md)

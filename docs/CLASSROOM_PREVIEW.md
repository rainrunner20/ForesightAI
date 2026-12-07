# Classroom web preview

The reviewed Journey demo now supports an isolated **static classroom preview**. It opens directly to the fictional reservation mystery. There are seven steps, a three-act concept tracker, two recorded Qwen decision paths, and an Information X-ray.

The preview calculates exact-copy groups and TF-IDF cosine similarity in the visitor's browser from fixed ASCII teaching examples; the Python ledger and browser implementation are checked against each other on three fixtures. Similar texts stay separate. No backend, GPU, API key, search, model inference, analytics or upload is required. The preview cannot be used for arbitrary real-world text or verification. The archived decision labels are replayed; justification summaries are not certified verbatim transcripts. The hybrid pipeline remains unevaluated.

Build a minimal deployable directory from the repository root:

```sh
node scripts/build_classroom_preview.cjs
node tests/classroom_preview.cjs
```

The resulting `_site/index.html` is the only file needed. Deploy this file, not the repository or its data folders. The native `Run-Demo.cmd` and GPU mode are unchanged. Do not expose the local server to the public internet. The online demo is a teaching preview, not a live AI service.

See [partial final findings](FINAL11_PARTIAL_RESULTS.md) and [team handoff](TEAM_HANDOFF.md).

# Live classroom demonstration

Run from the repository root on Windows with the existing CUDA environment:

```powershell
.\.venv\Scripts\python.exe -m demo_lab.server
```

Open http://127.0.0.1:8765. Recorded replay needs only Python's standard library and the repository; no GPU, API key, Docker or external connection. The HTML itself also works for recorded replay when opened directly. Select Live Qwen for actual inference (requires the existing research packages, cached model or download access, CUDA and enough memory). Close the final research runner first. Live calls do not alter the research archive. Stop with Ctrl+C.

This is an educational revision demonstration, not a verified decision product. It accepts three alternative explanations and three successive inputs. Both variants receive the same inputs, retain their own actual response history, and display raw prompts, raw output, schema validity, tokens and latency. The recorded example uses the observed C-final-06 decisions with paraphrased rationales, not invented results. Separate live hypothesis generation and three-choice ranking are available before starting revision. The presenter can edit future evidence until that turn. No source authentication, confidence estimation, external retrieval or hidden chain-of-thought. These custom prompts are demonstrations, not additional benchmark results. Use only fictional, non-sensitive data. Do not bind the server to a public interface.

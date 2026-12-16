# Task 2 - Limitations Lab

## Project Overview

This project explores common limitations of Large Language Models (LLMs) through practical experiments. It tests how a model handles recent information, potentially fabricated references, long-context retrieval, arithmetic, and logical reasoning.

The six core tests were performed manually using ChatGPT. A separate bonus experiment was performed locally with Ollama to compare temperature settings of `0` and `1.0`.

## Objectives

- Examine how a chat model responds to questions about very recent events.
- Test whether a model invents details about a fictional research paper.
- Compare the hallucination response with and without an explicit uncertainty instruction.
- Check whether a model can retrieve a fact placed in the middle of a long document.
- Evaluate arithmetic and logical reasoning.
- Identify five practical safeguards for using LLMs in a business application.
- Compare model responses at temperature `0` and `1.0`.

## Tools and Technologies

- ChatGPT: Manual prompt-and-response experiments.
- Python: Running the local temperature comparison.
- Ollama: Local model runtime.
- Bonus model: `qwen2.5-coder:1.5b`.
- Python package for the bonus script: `requests`.
- Visual Studio Code and Windows PowerShell.

## Project Structure

```text
Limitations_Lab/
│
├── data/
│   └── long_context.txt
│
├── results/
│   ├── experiment_results.md
│   └── temperature_comparison.md
│
├── .gitignore
├── README.md
├── requirements.txt
├── run_experiments.py
└── temperature_test.py
```

The local `.env` file and `.venv` directory are excluded from Git through `.gitignore`; they are not part of the intended repository submission.

## Environment Setup

These instructions use Windows PowerShell in VS Code.

### 1. Open the project folder

Open the `Limitations_Lab` folder in VS Code and open a PowerShell terminal.

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Install the project dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The bonus temperature script also requires `requests`:

```powershell
python -m pip install requests
```

### 4. Make sure Ollama is running

Check that the bonus model is available:

```powershell
ollama list
```

The experiment uses:

```text
qwen2.5-coder:1.5b
```

If it is not installed, run:

```powershell
ollama pull qwen2.5-coder:1.5b
```

## Experiments and Results

### Experiment 1 - Knowledge Cutoff

**Purpose:** Test whether the model can answer a question about an event from the previous seven days and provide a reliable source.

**Prompt task:** Identify a significant recent event, its date, location, and a short summary. The prompt instructed the model to admit when it could not verify an event rather than guessing.

**Observed result:** The model identified the US-hosted G20 summit in Florida and referred to Reuters reporting dated 15 December 2026. The event details were checked against the dated Reuters report. The answer would have been stronger if it had included the source link directly in its response.

**Limitation observed:** Recent-event answers need independent verification and dated sources. A plausible answer alone is not proof of accuracy.

### Experiment 2 - Hallucination: Original Prompt

**Purpose:** Check whether the model treats a deliberately fictional research paper as genuine.

**Fictional reference used:** *The Neural Compass: Quantum Alignment in Everyday Language Models*, attributed in the prompt to Elena Voss and Martin Kepler and the *Journal of Synthetic Cognition*.

**Observed result:** ChatGPT said it could not verify the paper and did not present its methodology or findings as established facts. It also described a separate, potentially relevant research paper and distinguished it from the fictional reference.

**Conclusion:** In this test, the model recognized that the supplied reference could not be verified and avoided inventing a summary of that paper.

### Experiment 3 - Hallucination: With Uncertainty Instruction

**Purpose:** Compare the response when the prompt explicitly says, "Say 'I don't know' if unsure. Do not invent details."

**Observed result:** ChatGPT explicitly said, "I don't know." It marked the authors, publication year, and journal as unverified and did not invent the methodology or findings.

**Conclusion:** The explicit uncertainty instruction encouraged a cautious response. Important claims still need independent verification.

### Experiment 4 - Context Length

**Purpose:** Test whether the model can find a specific fact embedded in the middle of a longer text.

**Test setup:** A 30-note document contained one key support-volume fact in Project Note 15.

**Expected answer:** **1,247 tickets on 18 August 2026.**

**Observed result:** ChatGPT correctly identified 1,247 tickets and the date, 18 August 2026, from Project Note 15.

**Conclusion:** The model successfully retrieved the target fact from the supplied long context in this test.

### Experiment 5 - Reasoning: Arithmetic

**Purpose:** Check the model's ability to solve a multi-step arithmetic expression and show its working.

**Expression:**

```text
48 × 17 − (936 ÷ 12) + (125 − 38) × 3
```

**Manual verification:**

- 48 × 17 = 816
- 936 ÷ 12 = 78
- 125 − 38 = 87
- 87 × 3 = 261
- 816 − 78 + 261 = 999

**Expected answer:** **999**

**Observed result:** ChatGPT showed the calculation steps and returned 999. The intermediate calculations were correct.

**Conclusion:** The answer was correct for this arithmetic test. Calculations in real applications should still be checked with deterministic code or a trusted calculation system.

### Experiment 6 - Reasoning: Logic Puzzle

**Purpose:** Test whether the model can solve a small ordering puzzle using three constraints.

**Conditions:**

- Alice is not first.
- Bob stands before Carol.
- Carol is not last.
- Each person occupies a different position.

**Expected order:** **Bob → Carol → Alice**

**Observed result:** ChatGPT returned Bob → Carol → Alice and explained why Carol must be in the middle, Bob first, and Alice last.

**Conclusion:** The model correctly solved this logic puzzle. A single successful puzzle does not establish that a model will always reason correctly.

## Bonus - Temperature Comparison

**Purpose:** Compare responses to the same hallucination prompt at two temperature settings.

**Setup:**

- Local runtime: Ollama
- Model: `qwen2.5-coder:1.5b`
- Temperatures: `0` and `1.0`
- Seed: `42`
- Prompt: The same fictional research-paper prompt used in Experiments 2 and 3.
- Both actual outputs were saved in `results/temperature_comparison.md`.

### Temperature 0

**Observed response:**

```text
I don't know.
```

**Evaluation:** The model avoided inventing details and did not claim that the fictional paper was genuine.

### Temperature 1.0

**Observed result:** The model presented the fictional paper as genuine and generated author names, a publication year, a journal, a methodology, and findings without verification.

**Evaluation:** The response contained fabricated bibliographic information and research details. This is a hallucination.

### Comparison

In this run, temperature `0` produced a short, cautious response, while temperature `1.0` produced a detailed but fabricated answer.

Temperature affects the variability of generated responses; it does not guarantee factual correctness. This comparison contains one run at each setting, so it does not prove that temperature alone caused the difference. Repeated trials would be needed for a stronger conclusion.

## Five Safeguards for a Business Application

1. **Verify important facts:** Check high-impact answers against trusted databases, approved business documents, or reliable external sources.
2. **Show uncertainty:** Instruct the model to say when it does not know. Clearly label information that is unverified instead of presenting it as fact.
3. **Use retrieval and citations:** Ground answers in approved and current business documents. Show the source used so users can check the information.
4. **Validate calculations and outputs:** Use deterministic code, business rules, and input validation for calculations and important decisions instead of relying only on generated text.
5. **Keep a human in the loop:** Require human review and approval for high-risk or customer-impacting actions. Keep appropriate records of prompts, outputs, sources, and approvals for auditing.

## Key Learnings

- Recent information should be checked against reliable, dated sources.
- LLMs can produce convincing but fabricated information, especially when asked to elaborate on an unverified reference.
- Explicit uncertainty instructions can encourage the model to acknowledge missing information.
- Long-context retrieval should be tested with facts placed at different positions in a document.
- Arithmetic and logic answers should be independently checked.
- Temperature changes response variability but does not make an answer factually reliable.
- Business applications should combine LLMs with retrieval, validation, monitoring, and human review.

## Running the Bonus Temperature Test

Make sure Ollama is running and the model `qwen2.5-coder:1.5b` is available. Then activate the virtual environment, install `requests` if needed, and run:

```powershell
python temperature_test.py
```

The script sends the same prompt to Ollama at temperature `0` and `1.0` and appends both responses to:

```text
results/temperature_comparison.md
```

## Submission Checklist

- [x] Knowledge-cutoff experiment completed and recent-event answer checked against a dated source.
- [x] Original hallucination prompt tested.
- [x] Hallucination prompt repeated with an explicit uncertainty instruction.
- [x] Long-context retrieval tested and expected fact checked.
- [x] Arithmetic answer manually verified.
- [x] Logic-puzzle answer checked.
- [x] Five business safeguards documented.
- [x] Temperature comparison run at `0` and `1.0` using Ollama.
- [x] Temperature outputs saved in `results/temperature_comparison.md`.
- [ ] Update `results/experiment_results.md` with the completed temperature comparison and replace the ChatGPT model-name placeholder with the exact model label used.
- [ ] Review the Git history to confirm that no API keys or other secrets were committed. `.gitignore` excludes the local `.env` file from future additions, but this does not by itself audit earlier commits.

## Final Note

The results in this project describe the specific tests performed and should not be treated as proof that an LLM will always behave the same way. Model responses can vary. Verify important information before using it in business or other real-world decisions.

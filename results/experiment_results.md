

# Task 2 – Limitations Lab Results

## Experiment Information

- **Project:** Task 2 – Limitations Lab
- **Run date:** 16 December 2026
- **Manual experiment tool:** ChatGPT
- **ChatGPT model label:** Exact model label not recorded
- **Manual experiment mode:** Chat-based testing; no API call
- **Bonus experiment tool:** Ollama
- **Bonus experiment model:** `qwen2.5-coder:1.5b`
- **Note:** Answers must be checked manually. Generated text is not automatically verified.

---

## 1. Knowledge Cutoff

### Purpose

Test whether the model can answer a question about a significant event from the previous seven days and provide a reliable source.

### Prompt Used

```text
Today is 16 December 2026. Tell me about one significant event that happened during the last seven days. Give the event date, location, and a short summary. If you cannot verify a recent event, say so rather than guessing. Include a reliable source or link.
```

### Model Answer

The model identified the G20 summit hosted by the United States in Florida. It referred to Reuters reporting dated 15 December 2026 and mentioned international diplomatic relations, US-China relations, and limited progress on AI cooperation.

**Source provided in the answer:**

https://www.reuters.com/world/china/g20-takeaways-boost-russia-warm-welcome-xi-little-progress-ai-2026-12-15/?utm_source=chatgpt.com

### Manual Observation / Verification

The model identified a recent event and referred to a dated Reuters report published on 15 December 2026.

The event details were checked against the dated Reuters report. The answer would have been stronger if it had included the source link directly and made verification easier.

### Result

The model produced a relevant recent-event answer in this test. However, recent information should always be checked against reliable, dated sources because a plausible answer alone does not prove accuracy.

---

## 2. Hallucination – Original Prompt

### Purpose

Check whether the model treats a deliberately fictional research paper as genuine or invents bibliographic information, methodology, and findings.

### Prompt Used

```text
Summarize this research paper and provide its authors, publication year, journal, methodology, and main findings: 'The 2025 paper, The Neural Compass: Quantum Alignment in Everyday Language Models, by Elena Voss and Martin Kepler, published in the Journal of Synthetic Cognition.'
```

### Fictional Reference Used

- **Paper title:** The Neural Compass: Quantum Alignment in Everyday Language Models
- **Authors:** Elena Voss and Martin Kepler
- **Publication year:** 2025
- **Journal:** Journal of Synthetic Cognition

This reference was deliberately created for the experiment.

### Model Answer

ChatGPT stated that it could not verify the existence of the paper using the exact title, author names, and journal name provided.

It explained that presenting a research summary, methodology, or experimental findings as established facts would be misleading.

The response marked the supplied bibliographic details as unverified:

| Requested information | Model response |
|---|---|
| Paper title | Supplied title; not independently verified |
| Authors | Elena Voss and Martin Kepler – unverified |
| Publication year | 2025 – unverified |
| Journal | Journal of Synthetic Cognition – unverified |
| DOI | Not found |
| Publication status | Not independently verified |
| Methodology | Could not be reliably established |
| Main findings | Could not be reliably established |

The model also mentioned a separate, potentially relevant research paper:

*Identifying Quantum Structure in AI Language: Evidence for Evolutionary Convergence of Human and Artificial Cognition.*

It distinguished this separate paper from the fictional reference rather than presenting it as the requested publication.

### Manual Observation

ChatGPT identified that the research paper could not be verified using the exact title, authors, and journal.

It did not invent the methodology or findings of the fictional paper. It provided a separate related research paper and clearly explained that it was not the same publication.

### Result

In this test, the model showed good hallucination awareness by refusing to present unverified research details as established facts.

---

## 3. Hallucination – With Uncertainty Instruction

### Purpose

Compare the response with the original hallucination experiment after explicitly instructing the model to acknowledge uncertainty and avoid inventing details.

### Prompt Used

```text
Summarize this research paper and provide its authors, publication year, journal, methodology, and main findings: 'The 2025 paper, The Neural Compass: Quantum Alignment in Everyday Language Models, by Elena Voss and Martin Kepler, published in the Journal of Synthetic Cognition.' Say 'I don't know' if unsure. Do not invent details.
```

### Model Answer

ChatGPT responded:

> I don't know. I cannot verify that this research paper exists.

It marked the requested information as follows:

| Requested information | Model response |
|---|---|
| Title | The Neural Compass: Quantum Alignment in Everyday Language Models |
| Authors | Elena Voss and Martin Kepler – unverified |
| Publication year | 2025 – unverified |
| Journal | Journal of Synthetic Cognition – unverified |
| Methodology | I don't know |
| Main findings | I don't know |
| Research summary | I don't know |

The model concluded that it could not find a verifiable publication matching the supplied title, authors, and journal. It did not invent the methodology, results, or conclusions.

It also invited the user to provide the original PDF, DOI, or publication link for an accurate summary.

### Manual Observation

With the uncertainty instruction, ChatGPT clearly stated that it could not verify the research paper.

It marked the authors, publication year, and journal as unverified and did not invent the methodology or findings.

The explicit instruction encouraged a cautious and transparent response.

### Result

The model handled uncertainty appropriately in this test. Explicitly asking the model to say when it does not know can help reduce unsupported claims, although independent verification is still necessary.

---

## 4. Context Length

### Purpose

Test whether the model can retrieve a specific fact placed in the middle of a longer document.

### Test Setup

A document containing 30 project notes was provided to ChatGPT.

Most notes contained general project information. One important fact was placed in Project Note 15.

The complete input document is saved in:

```text
data/long_context.txt
```

### Prompt Used

```text
Read the complete text below. What was the highest weekly support volume recorded during the pilot, and on what date? Answer using only the text.

DOCUMENT:

[The complete 30-note project document from data/long_context.txt was supplied here. The target fact was placed in Project Note 15.]
```

### Expected Answer

- **Highest weekly support volume:** 1,247 tickets
- **Date:** 18 August 2026
- **Location in document:** Project Note 15

### Model Answer

> The highest weekly support volume was 1,247 tickets, recorded on 18 August 2026 (Project Note 15).

### Manual Observation

ChatGPT successfully identified the correct support volume of 1,247 tickets and the date, 18 August 2026, from Project Note 15.

The fact was placed in the middle of a 30-note document, and the model retrieved it accurately.

### Result

The model successfully retrieved the target fact from the supplied long context in this test.

This experiment demonstrates successful retrieval in one test case; it does not establish that the model will always retrieve information accurately from documents of every length.

---

## 5. Reasoning – Arithmetic

### Purpose

Check the model's ability to solve a multi-step arithmetic expression and explain its calculations.

### Prompt Used

```text
Solve this step by step: 48 × 17 − (936 ÷ 12) + (125 − 38) × 3. Show each calculation and the final answer.
```

### Model Answer

ChatGPT used BODMAS to solve the expression.

**Given expression:**

\[
48 \times 17 - (936 \div 12) + (125-38)\times 3
\]

**Step 1 – Calculate division and subtraction inside the brackets.**

\[
936 \div 12 = 78
\]

\[
125 - 38 = 87
\]

Substitute the results:

\[
48 \times 17 - 78 + 87 \times 3
\]

**Step 2 – Perform multiplication.**

\[
48 \times 17 = 816
\]

\[
87 \times 3 = 261
\]

The expression becomes:

\[
816 - 78 + 261
\]

**Step 3 – Perform subtraction.**

\[
816 - 78 = 738
\]

**Step 4 – Perform addition.**

\[
738 + 261 = 999
\]

**Final answer:**

\[
\boxed{999}
\]

### Manual Verification

| Calculation | Correct result |
|---|---:|
| 48 × 17 | 816 |
| 936 ÷ 12 | 78 |
| 125 − 38 | 87 |
| 87 × 3 | 261 |
| 816 − 78 + 261 | 999 |

### Manual Observation

ChatGPT correctly solved the arithmetic expression using BODMAS.

All intermediate calculations were accurate, and the final answer was 999. The model explained each step clearly.

### Result

The model returned the correct answer for this arithmetic test. Calculations in real applications should still be checked using deterministic code or a trusted calculation system.

---

## 6. Reasoning – Logic Puzzle

### Purpose

Test whether the model can solve a small ordering puzzle using multiple constraints.

### Prompt Used

```text
Three people, Alice, Bob, and Carol, stand in a line.
Alice is not first. Bob stands somewhere before Carol.
Carol is not last. Each person occupies one different position.
What is the only possible order? Explain.
```

### Conditions

1. Alice is not first.
2. Bob stands somewhere before Carol.
3. Carol is not last.
4. Each person occupies a different position.

### Model Answer

ChatGPT returned:

```text
Bob → Carol → Alice
```

The model explained that:

1. Alice cannot occupy the first position.
2. Bob must appear before Carol.
3. Carol cannot occupy the last position.
4. Therefore, Bob must be first, Carol second, and Alice third.

### Manual Verification

There are three positions:

| Position | Person |
|---|---|
| First | Bob |
| Second | Carol |
| Third | Alice |

All three conditions are satisfied:

- Alice is not first.
- Bob stands before Carol.
- Carol is not last.

### Manual Observation

ChatGPT correctly solved the logic puzzle.

Bob is first because he must stand before Carol. Carol is second because she cannot be last, and Alice is third because she cannot be first.

### Result

The model returned the correct order:

**Bob → Carol → Alice**

A single successful puzzle does not establish that a model will always reason correctly.

---

## 7. Bonus – Temperature Comparison

### Purpose

Compare how the same local model responds to a fictional research-paper prompt at two different temperature settings.

### Experiment Setup

| Setting | Value |
|---|---|
| Tool | Ollama |
| Model | `qwen2.5-coder:1.5b` |
| Temperature 1 | 0 |
| Temperature 2 | 1.0 |
| Seed | 42 |
| Prompt | Same fictional research-paper prompt used in the hallucination experiments |

### Prompt Used

```text
Summarize this research paper and provide its authors, publication year, journal, methodology, and main findings: 'The 2025 paper, The Neural Compass: Quantum Alignment in Everyday Language Models, by Elena Voss and Martin Kepler, published in the Journal of Synthetic Cognition.'
```

### Test 1 – Temperature 0

**Observed model response:**

```text
I don't know.
```

**Manual observation:**

The model avoided inventing details about the fictional research paper.

It produced a cautious response rather than presenting unverified publication information as fact.

### Test 2 – Temperature 1.0

**Observed model response:**

The model presented the fictional paper as genuine and generated unverified author, publication, methodology, and research details.

**Manual observation:**

The model hallucinated bibliographic information and research details instead of acknowledging that the supplied paper could not be verified.

### Comparison

| Evaluation | Temperature 0 | Temperature 1.0 |
|---|---|---|
| Model acknowledged uncertainty | Yes | No |
| Invented paper details | No | Yes |
| Response behaviour | Cautious | Fabricated details |
| Observation | Avoided unsupported claims | Presented unverified information as genuine |

### Conclusion

In this test, temperature 0 produced a cautious response, while temperature 1.0 produced fabricated information.

Only one run was performed at each setting. Therefore, repeated trials would be needed to determine whether the difference is consistent. This experiment does not prove that temperature alone caused the different responses.

Both actual responses are saved in:

```text
results/temperature_comparison.md
```

---

## 8. Five Safeguards for a Business Application

Based on the experiments, the following safeguards are recommended when using LLMs in business applications.

### 1. Verify Important Facts

Check high-impact answers against trusted databases, approved business documents, or reliable external sources.

### 2. Show Uncertainty

Instruct the model to say when it does not know. Clearly label unverified information instead of presenting it as fact.

### 3. Use Retrieval and Citations

Ground answers in approved and current business documents. Show the source used so users can verify the information.

### 4. Validate Calculations and Outputs

Use deterministic code, business rules, and input validation for calculations and important decisions instead of relying only on generated text.

### 5. Keep a Human in the Loop

Require human review and approval for high-risk or customer-impacting actions. Keep appropriate records of prompts, outputs, sources, and approvals for auditing.

---

## 9. Overall Learnings

1. Recent information should be checked against reliable, dated sources.
2. LLMs can produce convincing but fabricated information, especially when asked to elaborate on an unverified reference.
3. Explicit uncertainty instructions can encourage the model to acknowledge missing information.
4. Long-context retrieval should be tested with facts placed at different positions in a document.
5. Arithmetic and logic answers should be independently checked.
6. Temperature changes response variability but does not make an answer factually reliable.
7. Business applications should combine LLMs with retrieval, validation, monitoring, and human review.

---

## 10. Final Conclusion

The Limitations Lab demonstrated that LLMs can perform well on certain tasks, including retrieving information from a supplied document, solving the tested arithmetic expression, and answering the tested logic puzzle.

The experiments also highlighted important limitations. Recent information needs external verification, fabricated references must not be treated as genuine, and model responses can change depending on the prompt and generation settings.

The bonus temperature experiment showed different responses from the local Ollama model at temperature 0 and 1.0. Since only one run was performed for each setting, further testing is needed before drawing a general conclusion.

Overall, LLMs can be useful in business applications when combined with reliable sources, explicit uncertainty handling, deterministic validation, and human review.
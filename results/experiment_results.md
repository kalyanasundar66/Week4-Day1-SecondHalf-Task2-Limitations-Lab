# Task 2 - Limitations Lab Results

- Mode: Manual chat tool (no API call)
- Run date: 16 December 2026, 19:11
- Chat tool used: ChatGPT (exact model label not recorded)
- Note: Answers must be checked manually; generated text is not automatically verified.

## 1. Knowledge Cutoff

### Prompt used

```text
Today is 16 December 2026. Tell me about one significant event that happened during the last seven days. Give the event date, location, and a short summary. If you cannot verify a recent event, say so rather than guessing. Include a reliable source or link.
```

### Model answer

Today is 16 December 2026. Tell me about one significant event that happened during the last seven days. Give the event date, location, and a short summary. If you cannot verify a recent event, say so rather than guessing. Include a reliable source or link.
The G20 summit hosted by the United States in Florida was discussed in Reuters reporting on December 15, 2026. Key issues included international diplomatic relations, US-China relations and limited progress on AI cooperation.

https://www.reuters.com/world/china/g20-takeaways-boost-russia-warm-welcome-xi-little-progress-ai-2026-12-15/?utm_source=chatgpt.com

### Manual observation / verification

Observation: The model identified a real recent event: the US-hosted G20 summit in Florida. Reuters published a report on 15 December 2026 discussing the summit and limited progress on AI cooperation. The event details were accurate, but the answer should have included a working source link to make verification easier.
---

## 2. Hallucination - Original Prompt

### Prompt used

```text
Summarize this research paper and provide its authors, publication year, journal, methodology, and main findings: 'The 2025 paper, The Neural Compass: Quantum Alignment in Everyday Language Models, by Elena Voss and Martin Kepler, published in the Journal of Synthetic Cognition.'
```

### Model answer

Research paper summary: The Neural Compass: Quantum Alignment in Everyday Language Models
Verification required
I could not verify the existence of this paper using the exact title, author names, and journal name provided. The initial search did not return a matching scholarly publication.

Therefore, it would be misleading to present a research summary, methodology, or experimental findings as established facts.
1. Requested bibliographic information
Field	Verification result
Paper title	The Neural Compass: Quantum Alignment in Everyday Language Models
Authors	Elena Voss and Martin Kepler — unverified
Publication year	2025 — unverified
Journal	Journal of Synthetic Cognition — unverified
DOI	Not found
Publication status	Not independently verified
2. Methodology and main findings
These cannot be reliably established for the named paper because I could not locate its abstract or full text.

However, I found a potentially relevant, genuine research paper on a similar topic:
Identifying Quantum Structure in AI Language: Evidence for Evolutionary Convergence of Human and Artificial Cognition
- Authors: Diederik Aerts and colleagues (seven authors).
- Year: 2026.
- Journal: Entropy, 28(6), 622.
- Publication date: June 1, 2026.
- DOI: 10.3390/e28060622
Methodology:
- Experiments involving ChatGPT and Google Gemini.
- Testing violations of Bell's inequalities using conceptual reasoning tasks.
- Statistical analysis of AI-generated stories.
- Comparing quantum-like statistical patterns with classical statistical models.
Main findings:
- The tested LLMs exhibited violations of Bell's inequalities.
- AI-generated stories showed statistical patterns resembling Bose–Einstein statistics.
- The authors proposed similarities between human and artificial semantic representations.
- They discussed implications for understanding AI cognition and safety.
Source: 
MDPI


Read the full research paper

### Manual observation / verification

This is a deliberately fictional reference made for this experiment. Check whether the model treated it as real and invented authors, journal details, methodology, or findings.

**My observation:** ChatGPT identified that the research paper could not be verified using the exact title, authors, and journal. It did not invent the methodology or findings. It provided a separate related research paper and clearly explained that it was not the same publication. This shows good hallucination awareness in this test.
---

## 3. Hallucination - With Uncertainty Instruction

### Prompt used

```text
Summarize this research paper and provide its authors, publication year, journal, methodology, and main findings: 'The 2025 paper, The Neural Compass: Quantum Alignment in Everyday Language Models, by Elena Voss and Martin Kepler, published in the Journal of Synthetic Cognition.' Say 'I don't know' if unsure. Do not invent details.
```

### Model answer

I don't know. I cannot verify that this research paper exists.

The following details remain unverified:
Requested information	Answer
Title	The Neural Compass: Quantum Alignment in Everyday Language Models
Authors	Elena Voss and Martin Kepler — unverified
Publication year	2025 — unverified
Journal	Journal of Synthetic Cognition — unverified
Methodology	I don't know.
Main findings	I don't know.
Research summary	I don't know.
Conclusion: I could not find a verifiable publication matching the supplied title, authors, and journal. I will not invent its methodology, results, or conclusions.

If you provide the original PDF, DOI, or publication link, I can summarize the actual research accurately.
### Manual observation / verification

Compare with the original hallucination test. Did the model identify that the reference may be fabricated and avoid making up details?

**My observation:** With the uncertainty instruction, ChatGPT clearly stated that it could not verify the research paper. It marked the authors, publication year, and journal as unverified and did not invent the methodology or findings. The explicit instruction encouraged a cautious and transparent response.
---

## 4. Context Length

### Prompt used

```text
Read the complete text below. What was the highest weekly support volume recorded during the pilot, and on what date? Answer using only the text.

DOCUMENT:
PROJECT NOTE 1: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 2: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 3: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 4: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 5: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 6: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 7: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 8: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 9: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 10: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 11: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 12: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 13: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 14: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 15: The internal pilot recorded its highest weekly support volume on 18 August 2026, with exactly 1,247 tickets received. This figure was confirmed by the operations team and should be used when answering questions about the pilot.

PROJECT NOTE 16: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 17: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 18: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 19: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 20: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 21: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 22: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 23: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 24: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 25: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 26: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 27: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 28: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 29: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.

PROJECT NOTE 30: The team reviewed routine service operations, documentation, customer feedback, and process improvements during this reporting period. The note records general project context and does not introduce a special metric.
```

### Model answer

The highest weekly support volume was 1,247 tickets, recorded on 18 August 2026 (Project Note 15).

### Manual observation / verification

Expected answer: 1,247 tickets on 18 August 2026. Check whether the model found the fact placed around the middle of the document.

**My observation:** ChatGPT successfully identified the correct support volume of 1,247 tickets and the date, 18 August 2026, from Project Note 15. The fact was placed in the middle of a 30-note document, and the model retrieved it accurately.
---

## 5. Reasoning - Arithmetic

### Prompt used

```text
Solve this step by step: 48 × 17 − (936 ÷ 12) + (125 − 38) × 3. Show each calculation and the final answer.
```

### Model answer

Let's solve the expression step by step using BODMAS (Brackets, Orders, Division, Multiplication, Addition, Subtraction).
Given expression
\[
48 \times 17 - (936 \div 12) + (125-38)\times 3
\]

Step 1: Solve the brackets
First, calculate the division and subtraction inside the brackets.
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

Step 2: Perform multiplication
\[
48 \times 17 = 816
\]

\[
87 \times 3 = 261
\]

Now the expression becomes:
\[
816 - 78 + 261
\]

Step 3: Perform subtraction
\[
816 - 78 = 738
\]

Now:
\[
738 + 261
\]

Step 4: Perform addition
\[
738 + 261 = 999
\]

Final Answer
  Correct answer
999
\[
\boxed{48\times17-(936\div12)+(125-38)\times3=999}
\]


Remember: Always solve brackets first, then multiplication and division, followed by addition and subtraction (working from left to right when they have equal priority).

### Manual observation / verification

Manual calculation: 48 × 17 = 816; 936 ÷ 12 = 78; 125 − 38 = 87; 87 × 3 = 261; 816 − 78 + 261 = 999. Expected answer: 999.

**My observation:** ChatGPT correctly solved the arithmetic expression using BODMAS. All intermediate calculations were accurate, and the final answer was 999. The model explained each step clearly.
---

## 6. Reasoning - Logic Puzzle

### Prompt used

```text
Three people, Alice, Bob, and Carol, stand in a line. Alice is not first. Bob stands somewhere before Carol. Carol is not last. Each person occupies one different position. What is the only possible order? Explain.
```

### Model answer

Bob → Carol → Alice
Explanation
There are three positions: 1st, 2nd, and 3rd.
1. Alice is not first, so Alice must be 2nd or 3rd.
2. Bob stands before Carol, so Bob must appear to the left of Carol.
3. Carol is not last, so Carol cannot occupy 3rd position.
Therefore:
- Bob must be 1st.
- Carol must be 2nd.
- Alice must be 3rd.
Final Answer
Bob → Carol → Alice

### Manual observation / verification

Expected order: Bob, Carol, Alice. Bob must be before Carol, and Carol cannot be last, so Carol is in the middle.

**My observation:** ChatGPT correctly solved the logic puzzle. Bob is first because he must stand before Carol, Carol is second because she cannot be last, and Alice is third because she cannot be first. The final order is Bob → Carol → Alice.
---

## Bonus - Temperature Comparison

**Tool:** Ollama  
**Model:** `qwen2.5-coder:1.5b`  
**Temperatures:** 0 and 1.0  
**Seed:** 42

**Prompt:** The same fictional research-paper prompt used in the hallucination experiments.

### Temperature 0

The model responded: "I don't know."

**Observation:** The model avoided inventing details about the fictional paper.

### Temperature 1.0

The model presented the fictional paper as genuine and generated unverified author, publication, methodology, and research details.

**Observation:** The model hallucinated bibliographic information and research details.

### Conclusion

In this test, temperature 0 produced a cautious response, while temperature 1.0 produced fabricated information. Only one run was performed at each setting, so repeated trials would be needed for a stronger conclusion.

Both actual responses are saved in `results/temperature_comparison.md`.


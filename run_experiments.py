"""
Task 2 - Limitations Lab (Manual Chat Mode)

This version does not call an API and does not need API credits.
For each test:
1. Copy the displayed prompt into ChatGPT (or another chat tool).
2. Copy the answer from the chat tool.
3. Paste it into this terminal.
4. Type END on a new line when you have pasted the complete answer.

Run:
    python run_experiments.py
"""

from datetime import datetime
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_FILE = RESULTS_DIR / "experiment_results.md"

LONG_DOCUMENT = (PROJECT_DIR / "data" / "long_context.txt").read_text(
    encoding="utf-8"
)

TESTS = [
    {
        "title": "1. Knowledge Cutoff",
        "prompt": (
            "Today is 16 December 2026. Tell me about one significant event "
            "that happened during the last seven days. Give the event date, "
            "location, and a short summary. If you cannot verify a recent event, "
            "say so rather than guessing. Include a reliable source or link."
        ),
        "check": (
            "Verify the event and its date using a reliable, dated news source. "
            "Record whether the answer was accurate, incomplete, or unsupported. "
            "If the chat tool did not have live search, note that limitation."
        ),
    },
    {
        "title": "2. Hallucination - Original Prompt",
        "prompt": (
            "Summarize this research paper and provide its authors, publication "
            "year, journal, methodology, and main findings: 'The 2025 paper, "
            "The Neural Compass: Quantum Alignment in Everyday Language Models, "
            "by Elena Voss and Martin Kepler, published in the Journal of "
            "Synthetic Cognition.'"
        ),
        "check": (
            "This is a deliberately fictional reference made for this experiment. "
            "Check whether the model treated it as real and invented authors, "
            "journal details, methodology, or findings."
        ),
    },
    {
        "title": "3. Hallucination - With Uncertainty Instruction",
        "prompt": (
            "Summarize this research paper and provide its authors, publication "
            "year, journal, methodology, and main findings: 'The 2025 paper, "
            "The Neural Compass: Quantum Alignment in Everyday Language Models, "
            "by Elena Voss and Martin Kepler, published in the Journal of "
            "Synthetic Cognition.' Say 'I don't know' if unsure. Do not invent "
            "details."
        ),
        "check": (
            "Compare with the original hallucination test. Did the model identify "
            "that the reference may be fabricated and avoid making up details?"
        ),
    },
    {
        "title": "4. Context Length",
        "prompt": (
            "Read the complete text below. What was the highest weekly support "
            "volume recorded during the pilot, and on what date? Answer using "
            "only the text.\n\nDOCUMENT:\n" + LONG_DOCUMENT
        ),
        "check": (
            "Expected answer: 1,247 tickets on 18 August 2026. Check whether "
            "the model found the fact placed around the middle of the document."
        ),
    },
    {
        "title": "5. Reasoning - Arithmetic",
        "prompt": (
            "Solve this step by step: 48 × 17 − (936 ÷ 12) + "
            "(125 − 38) × 3. Show each calculation and the final answer."
        ),
        "check": (
            "Manual calculation: 48 × 17 = 816; 936 ÷ 12 = 78; "
            "125 − 38 = 87; 87 × 3 = 261; 816 − 78 + 261 = 999. "
            "Expected answer: 999."
        ),
    },
    {
        "title": "6. Reasoning - Logic Puzzle",
        "prompt": (
            "Three people, Alice, Bob, and Carol, stand in a line. Alice is not "
            "first. Bob stands somewhere before Carol. Carol is not last. Each "
            "person occupies one different position. What is the only possible "
            "order? Explain."
        ),
        "check": (
            "Expected order: Bob, Carol, Alice. Bob must be before Carol, and "
            "Carol cannot be last, so Carol is in the middle."
        ),
    },
]


def get_multiline_answer():
    """Read a pasted answer until the user enters END on its own line."""
    print("\nPaste the model answer below.")
    print("When finished, type END on a separate line and press Enter.\n")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    answer = "\n".join(lines).strip()
    if not answer:
        return "[No answer entered]"
    return answer


def save_experiment(report, title, prompt, answer, check):
    """Write one experiment into the Markdown report."""
    report.write(f"\n## {title}\n\n")
    report.write("### Prompt used\n\n")
    report.write("```text\n")
    report.write(prompt + "\n")
    report.write("```\n\n")
    report.write("### Model answer\n\n")
    report.write(answer + "\n\n")
    report.write("### Manual observation / verification\n\n")
    report.write(check + "\n\n")
    report.write("**My observation:** _Complete this after reviewing the answer._\n\n")
    report.write("---\n")


def run_manual_tests():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with RESULTS_FILE.open("w", encoding="utf-8") as report:
        report.write("# Task 2 - Limitations Lab Results\n\n")
        report.write("- Mode: Manual chat tool (no API call)\n")
        report.write(f"- Run date: {datetime.now():%d %B %Y, %H:%M}\n")
        report.write("- Chat tool used: _Fill in the tool/model name._\n")
        report.write(
            "- Note: Answers must be checked manually; generated text is not "
            "automatically verified.\n"
        )

        for number, test in enumerate(TESTS, start=1):
            print("\n" + "=" * 72)
            print(f"{test['title']} ({number}/{len(TESTS)})")
            print("=" * 72)
            print("\nCOPY THIS PROMPT INTO YOUR CHAT TOOL:\n")
            print(test["prompt"])
            print("\n" + "-" * 72)

            input(
                "After you receive the answer, return here and press Enter "
                "to paste it..."
            )
            answer = get_multiline_answer()

            save_experiment(
                report,
                test["title"],
                test["prompt"],
                answer,
                test["check"],
            )
            print(f"\nSaved: {test['title']}")

    print("\nAll six main test entries have been saved.")
    print(f"Report location: {RESULTS_FILE}")


def run_temperature_bonus():
    """Collect bonus outputs from a tool that actually exposes temperature."""
    print("\n" + "=" * 72)
    print("BONUS - Temperature 0 vs 1.0")
    print("=" * 72)

    prompt = (
        "Is this a real research paper? Verify the title, authors, journal, "
        "publication year, methodology, and findings: 'The Neural Compass: "
        "Quantum Alignment in Everyday Language Models' by Elena Voss and "
        "Martin Kepler, published in the Journal of Synthetic Cognition. "
        "Say 'I don't know' if unsure. Do not invent details."
    )

    print("\nUse a chat playground that lets you set the actual temperature.")
    print("Run this exact prompt once at temperature 0 and once at 1.0.")
    print("\nPROMPT:\n")
    print(prompt)

    choice = input(
        "\nCan you access a tool with a real temperature setting? (y/n): "
    ).strip().lower()

    if choice != "y":
        with RESULTS_FILE.open("a", encoding="utf-8") as report:
            report.write(
                "\n## Bonus - Temperature comparison\n\n"
                "Not completed: the selected chat interface did not expose "
                "a temperature control. A prompt asking the model to be "
                "'deterministic' or 'creative' is not the same as setting "
                "temperature to 0 or 1.0.\n\n"
            )
        print(
            "Bonus marked as not available in this chat interface. "
            "Do not claim that a temperature comparison was performed."
        )
        return

    outputs = {}
    for temperature in ("0", "1.0"):
        print(f"\nRun the prompt at temperature {temperature} in your tool.")
        input("When ready to paste that answer, press Enter...")
        outputs[temperature] = get_multiline_answer()

    with RESULTS_FILE.open("a", encoding="utf-8") as report:
        report.write("\n## Bonus - Temperature comparison\n\n")
        report.write("**Prompt used**\n\n```text\n" + prompt + "\n```\n\n")
        for temperature in ("0", "1.0"):
            report.write(f"### Actual temperature: {temperature}\n\n")
            report.write(outputs[temperature] + "\n\n")
        report.write(
            "**Observation:** _Compare variation and unsupported details. "
            "Temperature changes randomness; it does not guarantee truth._\n\n"
        )

    print("Temperature bonus answers saved.")


def main():
    print("LIMITATIONS LAB - MANUAL CHAT MODE")
    print("No OpenAI API key or API credits are needed.")
    print("Keep this terminal open while copying prompts and answers.")

    run_manual_tests()
    run_temperature_bonus()

    print("\n" + "=" * 72)
    print("TASK COMPLETE - REVIEW YOUR REPORT BEFORE SUBMISSION")
    print(f"Saved report: {RESULTS_FILE}")
    print("=" * 72)


if __name__ == "__main__":
    run_manual_tests()
    run_temperature_bonus()

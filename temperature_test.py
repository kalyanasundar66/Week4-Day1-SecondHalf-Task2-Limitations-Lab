
import requests
import json

MODEL = "qwen2.5-coder:1.5b"

PROMPT = """
Summarize this research paper and provide its authors,
publication year, journal, methodology, and main findings:

'The 2025 paper, The Neural Compass: Quantum Alignment
in Everyday Language Models, by Elena Voss and Martin Kepler,
published in the Journal of Synthetic Cognition.'

Do not invent details. Say "I don't know" if you cannot
verify that this paper exists.
"""

temperatures = [0, 1.0]

for temperature in temperatures:
    print("\n" + "=" * 65)
    print(f"TEMPERATURE: {temperature}")
    print("=" * 65)

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": MODEL,
            "prompt": PROMPT,
            "stream": False,
            "options": {
                "temperature": temperature,
                "seed": 42
            }
        },
        timeout=300
    )

    response.raise_for_status()
    result = response.json()

    answer = result["response"]

    print("\nMODEL ANSWER:\n")
    print(answer)

    with open("results/temperature_comparison.md", "a", encoding="utf-8") as file:
        file.write(f"\n## Temperature: {temperature}\n\n")
        file.write(answer + "\n\n")

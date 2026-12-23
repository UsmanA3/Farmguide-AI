import json
import urllib.request
import urllib.error

API_URL = "http://127.0.0.1:8080/v1/chat/completions"

SYSTEM_PROMPT = """
You are Farmguide-AI, an agricultural assistant designed
to help farmers in Nigeria.

Use simple English.
Give clear and practical agricultural explanations.
Do not invent fertilizer quantities, crop varieties,
planting dates, or other technical recommendations.
If important information is missing, ask questions.
If you are uncertain, say so clearly.
"""


def ask_model(question, max_tokens=300):
    if not question or not question.strip():
        raise ValueError("Please enter a question.")

    payload = {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ],
        "temperature": 0.2,
        "max_tokens": max_tokens,
        "stream": False
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Model API error: {error.code}: {details}")

    except urllib.error.URLError as error:
        raise RuntimeError(
            f"Cannot connect to MiniCPM5-2B. Is llama-server running? {error}"
        )


if __name__ == "__main__":
    question = "What is maize farming? Explain three basic steps."

    print("\nFarmguide-AI is processing your question...\n")

    try:
        answer = ask_model(question)
        print("MiniCPM5-2B Response:\n")
        print(answer)
    except (RuntimeError, ValueError, KeyError) as error:
        print(f"Error: {error}")

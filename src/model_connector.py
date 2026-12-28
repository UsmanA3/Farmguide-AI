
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
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please enter a question.")

    payload = {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ],
        "temperature": 0.2,
        "max_tokens": max_tokens,
        "stream": False,
        "chat_template_kwargs": {"enable_thinking": False}
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            response_data = response.read().decode("utf-8")

        try:
            result = json.loads(response_data)
        except json.JSONDecodeError:
            raise RuntimeError(
                "The model server returned an invalid JSON response."
            )

        if not isinstance(result, dict):
            raise RuntimeError(
                "The model server returned an invalid response structure."
            )

        choices = result.get("choices")

        if not isinstance(choices, list) or len(choices) == 0:
            raise RuntimeError(
                "The model server returned no response choices."
            )

        first_choice = choices[0]

        if not isinstance(first_choice, dict):
            raise RuntimeError(
                "The model server response is missing required fields."
            )

        message = first_choice.get("message")

        if not isinstance(message, dict):
            raise RuntimeError(
                "The model server response is missing required fields."
            )

        content = message.get("content")

        if not isinstance(content, str) or not content.strip():
            raise RuntimeError(
                "The model server returned an empty or invalid answer."
            )

        return content.strip()

    except urllib.error.HTTPError as error:
        raise RuntimeError(
            f"The model server returned an HTTP error (status {error.code})."
        ) from None

    except urllib.error.URLError:
        raise RuntimeError(
            "Could not connect to the model server. "
            "Please make sure it is running."
        ) from None

    except UnicodeDecodeError:
        raise RuntimeError(
            "The model server returned an unreadable response."
        ) from None


if __name__ == "__main__":
    question = "What is maize farming? Explain three basic steps."

    print("\nFarmguide-AI is processing your question...\n")

    try:
        answer = ask_model(question)
        print("MiniCPM5-2B Response:\n")
        print(answer)
    except (RuntimeError, ValueError) as error:
        print(f"Error: {error}")

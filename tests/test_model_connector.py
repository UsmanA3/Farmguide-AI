import io
import json
import unittest
import urllib.error
from unittest.mock import patch, MagicMock

from src.model_connector import ask_model


class TestModelConnector(unittest.TestCase):

    def test_empty_question_is_rejected(self):
        with self.assertRaises(ValueError):
            ask_model("")

    def test_spaces_only_question_is_rejected(self):
        with self.assertRaises(ValueError):
            ask_model("   ")

    def test_non_string_question_is_rejected(self):
        with self.assertRaises(ValueError):
            ask_model(None)

    @patch("src.model_connector.urllib.request.urlopen")
    def test_model_returns_answer(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = (
            b'{"choices":[{"message":{"content":"Maize is a cereal crop."}}]}'
        )

        mock_urlopen.return_value.__enter__.return_value = mock_response

        answer = ask_model("What is maize?")

        self.assertEqual(answer, "Maize is a cereal crop.")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_custom_system_prompt_is_sent(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = (
            b'{"choices":[{"message":{"content":"Hello there."}}]}'
        )
        mock_urlopen.return_value.__enter__.return_value = mock_response

        answer = ask_model("Hello", system_prompt="You are a friendly assistant.")

        self.assertEqual(answer, "Hello there.")
        request = mock_urlopen.call_args[0][0]
        payload = json.loads(request.data.decode("utf-8"))
        self.assertEqual(payload["messages"][0]["content"], "You are a friendly assistant.")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_invalid_json_response(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = b"invalid json"

        mock_urlopen.return_value.__enter__.return_value = mock_response

        with self.assertRaisesRegex(RuntimeError, "invalid JSON"):
            ask_model("What is maize?")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_missing_choices_field(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"id":"test"}'

        mock_urlopen.return_value.__enter__.return_value = mock_response

        with self.assertRaisesRegex(RuntimeError, "no response choices"):
            ask_model("What is maize?")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_empty_choices(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"choices":[]}'

        mock_urlopen.return_value.__enter__.return_value = mock_response

        with self.assertRaisesRegex(RuntimeError, "no response choices"):
            ask_model("What is maize?")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_missing_message_field(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"choices":[{}]}'

        mock_urlopen.return_value.__enter__.return_value = mock_response

        with self.assertRaisesRegex(RuntimeError, "missing required fields"):
            ask_model("What is maize?")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_empty_model_answer(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = (
            b'{"choices":[{"message":{"content":"   "}}]}'
        )

        mock_urlopen.return_value.__enter__.return_value = mock_response

        with self.assertRaisesRegex(RuntimeError, "empty or invalid answer"):
            ask_model("What is maize?")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_http_error(self, mock_urlopen):
        mock_urlopen.side_effect = urllib.error.HTTPError(
            "http://127.0.0.1:8080/v1/chat/completions",
            500,
            "Internal Server Error",
            {},
            io.BytesIO(b"Server error details")
        )

        with self.assertRaisesRegex(RuntimeError, "HTTP error"):
            ask_model("What is maize?")

    @patch("src.model_connector.urllib.request.urlopen")
    def test_connection_error(self, mock_urlopen):
        mock_urlopen.side_effect = urllib.error.URLError(
            "Connection refused"
        )

        with self.assertRaisesRegex(RuntimeError, "Could not connect"):
            ask_model("What is maize?")


if __name__ == "__main__":
    unittest.main()
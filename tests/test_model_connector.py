import unittest
from unittest.mock import patch, MagicMock
from src.model_connector import ask_model


class TestModelConnector(unittest.TestCase):

    def test_empty_question_is_rejected(self):
        with self.assertRaises(ValueError):
            ask_model("")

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
    def test_empty_spaces_are_rejected(self, mock_urlopen):
        with self.assertRaises(ValueError):
            ask_model("   ")

        mock_urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main()

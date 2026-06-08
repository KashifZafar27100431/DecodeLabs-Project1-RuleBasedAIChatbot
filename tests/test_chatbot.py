import unittest

import chatbot


class RuleBasedChatbotTest(unittest.TestCase):
    def test_sanitizes_case_whitespace_and_punctuation(self):
        self.assertEqual(chatbot.sanitize_input("  HeLLo!!!  "), "hello")
        self.assertEqual(chatbot.sanitize_input("What   is   AI?"), "what is ai")

    def test_has_at_least_five_intents(self):
        self.assertGreaterEqual(len(chatbot.INTENTS), 5)

    def test_greeting_uses_rule_lookup(self):
        result = chatbot.get_reply("  HI  ")

        self.assertEqual(result.source, "rule")
        self.assertFalse(result.should_exit)
        self.assertIn("rule-based", result.message)

    def test_exit_command_breaks_cleanly(self):
        result = chatbot.get_reply("bye")

        self.assertEqual(result.source, "exit")
        self.assertTrue(result.should_exit)
        self.assertIn("ended cleanly", result.message)

    def test_unknown_input_uses_default_fallback(self):
        result = chatbot.get_reply("unknown phrase")

        self.assertEqual(result.source, "fallback")
        self.assertFalse(result.should_exit)
        self.assertEqual(result.message, chatbot.DEFAULT_FALLBACK)

    def test_dictionary_lookup_covers_known_aliases(self):
        self.assertEqual(
            chatbot.get_reply("WHAT IS AI?").message,
            chatbot.RESPONSES["what is ai"],
        )


if __name__ == "__main__":
    unittest.main()

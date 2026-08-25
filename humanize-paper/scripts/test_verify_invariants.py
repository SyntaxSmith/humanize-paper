#!/usr/bin/env python3
"""Unit tests for verify_invariants.py."""

import unittest

from verify_invariants import compare_texts


class VerifyInvariantsTest(unittest.TestCase):
    def test_safe_surface_rewrite_passes(self):
        result = compare_texts(
            "It is worth noting that accuracy reaches 82.4% on four tasks.",
            "Accuracy reaches 82.4% on four tasks.",
        )
        self.assertEqual(result["exit_code"], 0)

    def test_missing_number_fails(self):
        result = compare_texts(
            "Accuracy reaches 82.4% on four tasks.",
            "Accuracy improves on four tasks.",
        )
        self.assertEqual(result["exit_code"], 1)
        self.assertIn("number_with_unit", result["protected_mismatches"])

    def test_citation_key_change_fails(self):
        result = compare_texts(
            r"The result follows from prior work \citep{smith2024}.",
            r"The result follows from prior work \citep{jones2025}.",
        )
        self.assertEqual(result["exit_code"], 1)
        self.assertIn("citation", result["protected_mismatches"])

    def test_modality_change_requires_review(self):
        result = compare_texts(
            "The method may improve accuracy.",
            "The method improves accuracy.",
        )
        self.assertEqual(result["exit_code"], 2)
        self.assertIn("modality", result["semantic_risk_changes"])

    def test_causal_language_requires_review(self):
        result = compare_texts(
            "Accuracy rises after retrieval.",
            "Accuracy rises because retrieval removes noise.",
        )
        self.assertEqual(result["exit_code"], 2)
        self.assertIn("causality", result["semantic_risk_changes"])

    def test_math_whitespace_is_ignored(self):
        result = compare_texts(
            r"We minimize $L = L_1 + L_2$.",
            r"We minimize $L   = L_1 + L_2$.",
        )
        self.assertEqual(result["exit_code"], 0)

    def test_worked_example_preserves_spans_but_requires_claim_review(self):
        source = (
            "Full fine-tuning a 7B model stores 28 GB per task. Standard adapters lose "
            "2–4 points on eight GLUE tasks. Our novel and robust method trains 0.3% of "
            "the parameters and remains within 0.5 points."
        )
        revised = (
            "Full fine-tuning a 7B model stores 28 GB per task. Standard adapters lose "
            "2–4 points on eight GLUE tasks. The method trains 0.3% of the parameters "
            "and remains within 0.5 points."
        )
        result = compare_texts(source, revised)
        self.assertEqual(result["protected_mismatches"], {})
        self.assertEqual(result["exit_code"], 2)
        self.assertIn("claim_strength", result["semantic_risk_changes"])
        self.assertIn("scope", result["semantic_risk_changes"])

    def test_transformative_claim_removal_requires_review(self):
        result = compare_texts(
            "The method is a transformative approach.",
            "The method is an approach.",
        )
        self.assertEqual(result["exit_code"], 2)
        self.assertIn("claim_strength", result["semantic_risk_changes"])

    def test_stray_dollar_outside_code_warns_and_requires_review(self):
        text = "Config `lambda_f$ $1.0$ stays unchanged."
        result = compare_texts(text, text)
        self.assertTrue(result["warnings"])
        self.assertEqual(result["exit_code"], 2)

    def test_dollar_inside_code_span_is_masked(self):
        text = "Run `echo $HOME` before training."
        result = compare_texts(text, text)
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["exit_code"], 0)

    def test_prose_inside_math_span_warns(self):
        text = "其中 `a$ 个构型。峰值为 $2.15$ eV/Å"
        result = compare_texts(text, text)
        self.assertTrue(result["warnings"])
        self.assertEqual(result["exit_code"], 2)

    def test_chinese_inside_text_command_is_not_suspicious(self):
        text = r"令 $\text{中文}=1$，然后继续。"
        result = compare_texts(text, text)
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["exit_code"], 0)

    def test_nested_text_command_is_not_suspicious(self):
        text = r"令 $\textbf{中文 \emph{强调}}=1$，然后继续。"
        result = compare_texts(text, text)
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["exit_code"], 0)

    def test_textcolor_command_is_not_suspicious(self):
        text = r"令 $\textcolor{red}{中文}=1$，然后继续。"
        result = compare_texts(text, text)
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["exit_code"], 0)

    def test_semicolon_math_is_not_suspicious(self):
        text = r"Posterior $p(x; \theta)$ and spacing $\sigma\; \tau$ are common."
        result = compare_texts(text, text)
        self.assertEqual(result["warnings"], [])
        self.assertEqual(result["exit_code"], 0)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Guard: factory-review caller is dispatch-only and not Intrador-bound."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "factory-review.yml"
PIN = "77fc12731a9749e1f59c6a240f74e2fc0a13172f"


class FactoryReviewCallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def _on_block(self) -> str:
        match = re.search(r"(?ms)^on:\n((?:[ \t].*\n|\n)*)", self.text)
        self.assertIsNotNone(match, "missing on: block")
        assert match is not None
        return match.group(1)

    def test_dispatch_only(self) -> None:
        on_block = self._on_block()
        self.assertIn("workflow_dispatch:", on_block)
        self.assertNotIn("pull_request:", on_block)
        self.assertNotIn("pull_request_target:", on_block)

    def test_pinned_reusable_sha(self) -> None:
        self.assertIn(
            f"heliowap/CI_pipeline/.github/workflows/factory-review.yml@{PIN}",
            self.text,
        )
        self.assertIn(f"factory_ref: {PIN}", self.text)

    def test_no_intrador_runner_labels(self) -> None:
        self.assertNotIn("factory-review-1", self.text)
        self.assertNotIn("self-hosted", self.text)
        self.assertIn('runs_on: \'["ubuntu-latest"]\'', self.text)

    def test_no_plaintext_secrets(self) -> None:
        self.assertIn("${{ secrets.FACTORY_APP_PRIVATE_KEY }}", self.text)
        self.assertNotIn("BEGIN PRIVATE KEY", self.text)
        self.assertNotIn("BEGIN RSA PRIVATE KEY", self.text)


if __name__ == "__main__":
    unittest.main()

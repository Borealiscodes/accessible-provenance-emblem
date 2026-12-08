#!/usr/bin/env python3
"""
Unit Tests for Deterministic SVG Compilation & Structural Invariants: tests/test_determinism.py
Verifies:
  1. Byte-identical SHA-256 digests across repeated runs for all theme/motif pairs
  2. Structural screen-reader accessibility (<title>, <desc>, role="img", aria-labelledby)
  3. Low-vision character-length guardrails (`strict_guardrails=True`)
  4. XML entity escaping for special characters (`&`, `<`, `>`, `"`)

License: MIT (Borealis Serenity Hedling, 2026)
"""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.render_provenance_emblem import THEMES, build_provenance_svg, sha256_bytes
from src.social_model_lint import audit_svg_structure

MOTIFS = ("crescent-wave", "quill-nib", "aperture", "anchor-cassette")


class TestDeterministicCompilation(unittest.TestCase):
    def test_byte_identical_sha256_across_all_themes_and_motifs(self) -> None:
        """Every (theme, motif) pair must compile to byte-identical SVG output across runs."""
        for theme in THEMES:
            for motif in MOTIFS:
                with self.subTest(theme=theme, motif=motif):
                    svg_run_1 = build_provenance_svg(
                        org="OPEN ARCHIVE COLLECTIVE",
                        headline="HUMAN AUTHORED",
                        subline1="NO STOCHASTIC PROMPTS",
                        subline2="ASSISTIVE TOOLS WELCOME",
                        motif=motif,
                        theme=theme,
                        size=2048,
                    ).encode("utf-8")

                    svg_run_2 = build_provenance_svg(
                        org="OPEN ARCHIVE COLLECTIVE",
                        headline="HUMAN AUTHORED",
                        subline1="NO STOCHASTIC PROMPTS",
                        subline2="ASSISTIVE TOOLS WELCOME",
                        motif=motif,
                        theme=theme,
                        size=2048,
                    ).encode("utf-8")

                    self.assertEqual(svg_run_1, svg_run_2)
                    self.assertEqual(sha256_bytes(svg_run_1), sha256_bytes(svg_run_2))

    def test_all_compiled_svgs_pass_structural_screen_reader_audit(self) -> None:
        """Every generated SVG must pass `audit_svg_structure` with zero barriers."""
        with tempfile.TemporaryDirectory() as tmpdir:
            for theme in THEMES:
                for motif in MOTIFS:
                    with self.subTest(theme=theme, motif=motif):
                        svg_text = build_provenance_svg(motif=motif, theme=theme)
                        dummy_path = Path(tmpdir) / f"{theme}_{motif}.svg"
                        findings = audit_svg_structure(dummy_path, svg_text)
                        self.assertEqual(
                            len(findings),
                            0,
                            f"Structural screen-reader barriers found: {findings}",
                        )

    def test_low_vision_character_guardrails_raise_when_strict(self) -> None:
        """Strings exceeding low-vision legibility limits must raise ValueError in strict mode."""
        with self.assertRaises(ValueError):
            build_provenance_svg(
                org="THIS ORGANIZATION NAME IS FAR TOO LONG FOR LOW VISION LEGIBILITY",
                strict_guardrails=True,
            )

    def test_xml_special_characters_are_safely_escaped(self) -> None:
        """Ensures `&`, `<`, and `>` in custom labels do not produce malformed SVG XML."""
        svg_text = build_provenance_svg(
            org="ARTS & WITNESS LAB <UK>",
            headline="HUMAN AUTHORED",
            subline1="NO STOCHASTIC PROMPTS",
            subline2="ASSISTIVE TOOLS WELCOME",
        )
        self.assertIn("ARTS &amp; WITNESS LAB &lt;UK&gt;", svg_text)
        self.assertNotIn("<UK>", svg_text)


if __name__ == "__main__":
    unittest.main(verbosity=2)


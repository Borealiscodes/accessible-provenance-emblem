#!/usr/bin/env python3
"""
Unit Tests for Universal WCAG 2.2 AAA Perceptual Invariants: tests/test_contrast_invariants.py
Asserts that every theme registered in `src.render_provenance_emblem.THEMES`
achieves >= 7.0:1 contrast ratio simultaneously across:
  - CIE Trichromatic Basis (Identity)
  - Protanopic Projection (L-Cone Spectral Shift)
  - Deuteranopic Projection (M-Cone Spectral Shift)
  - Tritanopic Projection (S-Cone Spectral Shift)

License: MIT (Borealis Serenity Hedling, 2026)
"""

import sys
import unittest
from pathlib import Path

# Ensure repository root is importable regardless of working directory
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.contrast_audit import (
    PROJECTION_MATRICES,
    WCAG_AAA_NORMAL_TEXT,
    audit_all_themes,
    contrast_ratio,
    hex_to_rgb,
    project_spectral_profile,
)
from src.render_provenance_emblem import THEMES


class TestUniversalContrastInvariants(unittest.TestCase):
    def test_all_themes_pass_wcag_aaa_across_all_projections(self) -> None:
        """
        Atomic Social-Model Invariant: Every foreground and accent token in every
        theme must clear WCAG 2.2 AAA (>= 7.0:1) across all four spectral profiles.
        """
        for theme_name, tokens in THEMES.items():
            bg_rgb = hex_to_rgb(tokens["bg_core"])
            for token_name, fg_hex in tokens.items():
                if token_name == "bg_core":
                    continue
                fg_rgb = hex_to_rgb(fg_hex)
                for profile in PROJECTION_MATRICES:
                    with self.subTest(theme=theme_name, token=token_name, profile=profile):
                        sim_fg = project_spectral_profile(fg_rgb, profile)
                        sim_bg = project_spectral_profile(bg_rgb, profile)
                        ratio = contrast_ratio(sim_fg, sim_bg)
                        self.assertGreaterEqual(
                            ratio,
                            WCAG_AAA_NORMAL_TEXT,
                            f"[{theme_name}.{token_name}] failed WCAG AAA ({ratio:.2f}:1 < 7.0:1) under {profile}",
                        )

    def test_audit_receipt_is_deterministic_and_passing(self) -> None:
        """Verifies that `audit_all_themes()` produces identical SHA-256 receipts across calls."""
        receipt_a = audit_all_themes(min_ratio=WCAG_AAA_NORMAL_TEXT)
        receipt_b = audit_all_themes(min_ratio=WCAG_AAA_NORMAL_TEXT)

        self.assertEqual(receipt_a["overall_status"], "PASS")
        self.assertEqual(receipt_a["sha256_receipt"], receipt_b["sha256_receipt"])
        self.assertEqual(len(receipt_a["sha256_receipt"]), 64)


if __name__ == "__main__":
    unittest.main(verbosity=2)

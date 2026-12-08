#!/usr/bin/env python3
"""
Perceptual Spectral Projection & WCAG 2.2 AAA Contrast Auditor: src/contrast_audit.py
Zero-dependency Python 3 module and CLI verifying every theme palette in
`render_provenance_emblem.py` across four orthogonal perceptual projections:
  - CIE Trichromatic Basis (Identity)
  - Protanopic Projection (L-Cone Spectral Shift)
  - Deuteranopic Projection (M-Cone Spectral Shift)
  - Tritanopic Projection (S-Cone Spectral Shift)

Social-Model Note:
  CIE trichromacy serves strictly as a photometric coordinate anchor—not a
  normative judgment of human perception. An emblem theme is valid only when
  all foreground/accent tokens achieve WCAG 2.2 AAA (>= 7.0:1) simultaneously
  across every perceptual projection.

License: MIT (Borealis Serenity Hedling, 2026)
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

try:
    from src.render_provenance_emblem import THEMES
except ImportError:
    from render_provenance_emblem import THEMES  # type: ignore[no-redef]

RGB = Tuple[int, int, int]
Matrix3x3 = Tuple[Tuple[float, float, float], Tuple[float, float, float], Tuple[float, float, float]]

WCAG_AA_NORMAL_TEXT = 4.5
WCAG_AAA_NORMAL_TEXT = 7.0

# ---------------------------------------------------------------------------
# Color Space & WCAG 2.2 Relative Luminance Math
# ---------------------------------------------------------------------------

def hex_to_rgb(hex_color: str) -> RGB:
    h = hex_color.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Invalid hex color: {hex_color}")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

def rgb_to_hex(rgb: RGB) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, round(rgb[0]))),
        max(0, min(255, round(rgb[1]))),
        max(0, min(255, round(rgb[2]))),
    )

def srgb_channel_to_linear(c_8bit: int) -> float:
    c = c_8bit / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def linear_channel_to_srgb(c_lin: float) -> int:
    c = max(0.0, min(1.0, c_lin))
    s = 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055
    return round(s * 255.0)

def relative_luminance(rgb: RGB) -> float:
    """WCAG 2.2 Relative Luminance (L)."""
    r_lin = srgb_channel_to_linear(rgb[0])
    g_lin = srgb_channel_to_linear(rgb[1])
    b_lin = srgb_channel_to_linear(rgb[2])
    return 0.2126 * r_lin + 0.7152 * g_lin + 0.0722 * b_lin

def contrast_ratio(fg: RGB, bg: RGB) -> float:
    """WCAG 2.2 Contrast Ratio: (L1 + 0.05) / (L2 + 0.05)."""
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)

# ---------------------------------------------------------------------------
# Linear-Light Spectral Projection Matrices
# Based on Viénot, Brettel, & Mollon (1999) / Machado et al. (2009)
# ---------------------------------------------------------------------------

PROJECTION_MATRICES: Dict[str, Matrix3x3] = {
    "CIE Trichromatic Basis (Identity)": (
        (1.00000, 0.00000, 0.00000),
        (0.00000, 1.00000, 0.00000),
        (0.00000, 0.00000, 1.00000),
    ),
    "Protanopic Projection (L-Cone Spectral Shift)": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "Deuteranopic Projection (M-Cone Spectral Shift)": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "Tritanopic Projection (S-Cone Spectral Shift)": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}

def project_spectral_profile(rgb: RGB, profile: str) -> RGB:
    """Applies a 3x3 linear-light spectral projection transform."""
    mat = PROJECTION_MATRICES[profile]
    r_lin = srgb_channel_to_linear(rgb[0])
    g_lin = srgb_channel_to_linear(rgb[1])
    b_lin = srgb_channel_to_linear(rgb[2])

    r_out = mat[0][0] * r_lin + mat[0][1] * g_lin + mat[0][2] * b_lin
    g_out = mat[1][0] * r_lin + mat[1][1] * g_lin + mat[1][2] * b_lin
    b_out = mat[2][0] * r_lin + mat[2][1] * g_lin + mat[2][2] * b_lin

    return (
        linear_channel_to_srgb(r_out),
        linear_channel_to_srgb(g_out),
        linear_channel_to_srgb(b_out),
    )

# ---------------------------------------------------------------------------
# Theme Verification & SHA-256 Audit Receipt
# ---------------------------------------------------------------------------

def audit_all_themes(min_ratio: float = WCAG_AAA_NORMAL_TEXT) -> Dict[str, object]:
    """Audits all registered themes in `THEMES` against `min_ratio` across all projections."""
    theme_reports: List[Dict[str, object]] = []
    all_passed = True

    for theme_name, tokens in THEMES.items():
        bg_hex = tokens["bg_core"]
        bg_rgb = hex_to_rgb(bg_hex)
        token_entries: List[Dict[str, object]] = []

        for token_name, fg_hex in tokens.items():
            if token_name == "bg_core":
                continue
            fg_rgb = hex_to_rgb(fg_hex)
            projections: List[Dict[str, object]] = []

            for profile in PROJECTION_MATRICES:
                sim_fg = project_spectral_profile(fg_rgb, profile)
                sim_bg = project_spectral_profile(bg_rgb, profile)
                ratio = round(contrast_ratio(sim_fg, sim_bg), 2)
                passed = ratio >= min_ratio
                if not passed:
                    all_passed = False

                projections.append({
                    "profile": profile,
                    "projected_fg": rgb_to_hex(sim_fg),
                    "projected_bg": rgb_to_hex(sim_bg),
                    "contrast_ratio": ratio,
                    "wcag_2_2_status": "PASS_AAA" if ratio >= WCAG_AAA_NORMAL_TEXT else (
                        "PASS_AA" if ratio >= WCAG_AA_NORMAL_TEXT else "FAIL"
                    ),
                })

            token_entries.append({
                "token": token_name,
                "foreground_hex": fg_hex,
                "background_hex": bg_hex,
                "projections": projections,
            })

        theme_reports.append({
            "theme": theme_name,
            "bg_core": bg_hex,
            "tokens": token_entries,
        })

    receipt: Dict[str, object] = {
        "auditor": "src/contrast_audit.py",
        "version": "1.0.0",
        "framework": "WCAG 2.2 AAA / Social Model of Disability",
        "required_min_ratio": min_ratio,
        "overall_status": "PASS" if all_passed else "FAIL",
        "themes": theme_reports,
    }
    canonical = json.dumps(receipt, sort_keys=True, ensure_ascii=False).encode("utf-8")
    receipt["sha256_receipt"] = hashlib.sha256(canonical).hexdigest()
    return receipt

def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit all Accessible Provenance Emblem themes for WCAG 2.2 AAA compliance."
    )
    parser.add_argument(
        "--json-out",
        type=Path,
        default=None,
        help="Optional path to write a SHA-256-verifiable JSON contrast audit receipt.",
    )
    args = parser.parse_args(argv)

    receipt = audit_all_themes(min_ratio=WCAG_AAA_NORMAL_TEXT)

    print("=" * 96)
    print("ACCESSIBLE PROVENANCE EMBLEM — UNIVERSAL WCAG 2.2 AAA CONTRAST AUDIT")
    print("=" * 96)

    for theme_entry in receipt["themes"]:  # type: ignore[attr-defined]
        print(f"\nTHEME: {theme_entry['theme'].upper()} (bg_core: {theme_entry['bg_core']})")
        print("-" * 96)
        for tok in theme_entry["tokens"]:
            print(f"  Token: {tok['token']} ({tok['foreground_hex']})")
            for proj in tok["projections"]:
                print(
                    f"    {proj['profile']:<46} | Proj FG: {proj['projected_fg']} | "
                    f"Ratio: {proj['contrast_ratio']:5.2f}:1 | {proj['wcag_2_2_status']}"
                )

    print("\n" + "-" * 96)
    print(f"Overall Audit Status : {receipt['overall_status']}")
    print(f"SHA-256 Receipt      : {receipt['sha256_receipt']}")
    print("=" * 96)

    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"[OK] JSON audit receipt written to {args.json_out}")

    return 0 if receipt["overall_status"] == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())

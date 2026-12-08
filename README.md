# 🛡️✨ Accessible Provenance Emblem (`render_provenance_emblem.py`)

**A Zero-Dependency, Deterministic, WCAG-AAA Seal Generator for Human Authorship & Assistive Technology Inclusion**

* **👤 Author:** Borealis Serenity Hedling (ORCID: [0009-0004-7968-5707](https://orcid.org))
* **🧬 Research Lineage:** Generalized from [`Borealiscodes/micromegas/Accessibility`](https://github.com/Borealiscodes/micromegas/tree/main/Accessibility)
* **⚖️ License:** Code released under **MIT** • Specifications & documentation released under **CC-BY-4.0**
* **✅ Build & Status:** Open-Source Proof-of-Concept Standard (`v1.0.0`) • CI Verified

---

## 🔭 Overview

Traditional "NO AI" badges often fail due to chromatic exclusion (such as red-on-black collapsing under protanopia) and binary policies that inadvertently penalize legitimate assistive technologies (such as screen readers, speech-to-text, or deterministic cognitive anchors).

`accessible-provenance-emblem` is a zero-dependency Python 3 CLI tool that compiles deterministic, **WCAG 2.2 AAA-verified (`≥ 7.0:1`)** vector seals complete with screen-reader semantics, low-vision layout guardrails, and cryptographic `SHA-256` provenance receipts.

---

## ✨ Key Features

* **📐 Deterministic Compilation:** Produces byte-identical SVG files across environments (`x86_64`, `ARM64/Termux`, CI) with zero randomness or external dependencies.
* **👁️ WCAG 2.2 AAA Verified:** Every theme token is mathematically audited via linear-light 3×3 LMS spectral projection matrices across `CIE Trichromatic`, `Protanopic`, `Deuteranopic`, and `Tritanopic` profiles.
* **🧭 Low-Vision & Screen-Reader First:** Uses anti-halation backgrounds (`#0B0D12` / `#FAF8F5` / `#121212`), wide-aperture typography, four cardinal orientation diamonds, and native SVG accessibility tags.
* **🛡️ Character Guardrails:** Built-in length limits (`--strict-guardrails`) prevent custom organization names and taglines from shrinking below legibility thresholds.

---

## ⚡ Quickstart

Requires **Python 3.9+** (optional `cairosvg` for lossless RGBA PNG-24 export):

```bash
# 1. Generate a default nocturnal seal
python3 src/render_provenance_emblem.py \
  --org "YOUR PUBLICATION NAME" \
  --headline "HUMAN AUTHORED" \
  --subline1 "NO STOCHASTIC PROMPTS" \
  --subline2 "ASSISTIVE TOOLS WELCOME" \
  --motif quill-nib \
  --theme nocturnal \
  --strict-guardrails \
  --out dist/provenance_seal.svg

# 2. Run WCAG 2.2 AAA spectral contrast audit & export SHA-256 receipt
python3 src/contrast_audit.py --json-out dist/contrast_audit_receipt.json

# 3. Run context-aware social-model & SVG accessibility linter
python3 src/social_model_lint.py . --json-out dist/social_model_receipt.json

# 4. Run automated unit tests (contrast invariants & byte-identical determinism)
python3 -m unittest discover -s tests -v
```

---

## 🎨 Built-In Themes & Geometric Motifs

### 🌓 WCAG-AAA Verified Themes (`--theme`)

| Theme ID | Background Core | Primary Accent | Typography Fill | Min Contrast (All Profiles) | Best Use Case |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 🌙 **`nocturnal`** *(default)* | `#0B0D12` *(Obsidian)* | `#F2C94C` *(Spectral Gold)* | `#F4F1EA` *(Moonlight Bone)* | **`10.52:1` (AAA)** | Horror, audio dramas, dark-mode sites |
| ☀️ **`daylight`** | `#FAF8F5` *(Warm Paper)* | `#1E3A8A` *(Deep Cobalt)* | `#111827` *(Charcoal Ink)* | **`8.74:1` (AAA)** | Literary journals, print zines, light-mode sites |
| 🏁 **`monochrome`** | `#121212` *(Carbon)* | `#F3F4F6` *(Bright Silver)* | `#FFFFFF` *(Pure White)* | **`12.92:1` (AAA)** | E-ink displays, high-contrast OS themes |

### 🔣 Selectable Geometric Motifs (`--motif`)

* **🌙 `crescent-wave`:** Nocturnal crescent moon with acoustic waveforms (podcasts, audio fiction).
* **✒️ `quill-nib`:** Geometric fountain-pen nib with structural axis ticks (magazines, books, journalism).
* **📷 `aperture`:** Six-blade optical iris lens (photography, film, visual art).
* **📼 `anchor-cassette`:** Microcassette reel motif (archival projects, trauma-informed witness storytelling).

---

## 📚 Documentation & Specifications (`./docs`)

* **📏 [`docs/ACCESSIBILITY_SPEC.md`](./docs/ACCESSIBILITY_SPEC.md):** Full WCAG 2.2 AAA luminance math, anti-halation rules, character limits, and screen-reader requirements.
* **🧾 [`docs/PROVENANCE_MANIFEST.md`](./docs/PROVENANCE_MANIFEST.md):** Berne Convention (Articles 2 & 6bis) attribution guidelines and canonical `JSONL` receipt schema.
* **🔬 [`docs/FIELD_GUIDE.md`](./docs/FIELD_GUIDE.md):** Plain-language public science explainer covering retinal cone optics, deterministic geometry, and SHA-256 verification.

---

## 🤝 Terminology & Social-Model Notice

In accordance with the **Social Model of Disability**, contrast compliance is evaluated simultaneously across all perceptual profiles rather than labeled via exclusionary vision norms (`CIE Trichromatic Basis` serves strictly as a photometric coordinate anchor). For the broader research archive, case studies, and disability-law preprints, visit [`Borealiscodes/micromegas`](https://github.com/Borealiscodes/micromegas).

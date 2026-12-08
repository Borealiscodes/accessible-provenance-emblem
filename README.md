# Accessible Provenance Emblem (`render_provenance_emblem.py`)

**A Zero-Dependency, Deterministic, WCAG-AAA Seal Generator for Human Authorship & Assistive Technology Inclusion**

**Author:** Borealis Serenity Hedling (ORCID: [0009-0004-7968-5707](https://orcid.org))  
**Origin & Research Lineage:** Generalized from [`Borealiscodes/micromegas/Accessibility`](https://github.com/Borealiscodes/micromegas/tree/main/Accessibility)  
**License:** Code released under **MIT** • Specifications and documentation released under **CC-BY-4.0**  
**Status:** Open-Source Proof-of-Concept Standard (`v1.0.0`)

---

## Overview

Traditional "NO AI" badges often fail due to chromatic exclusion (such as red-on-black failing protanopia contrast standards) and binary policies that inadvertently penalize legitimate assistive technologies (like screen readers or speech-to-text). 

The `accessible-provenance-emblem` tool is a zero-dependency Python 3 CLI application that generates deterministic, WCAG 2.2 AAA-verified (`≥ 7.0:1`) vector seals complete with screen-reader semantics and SHA-256 provenance tracking.

---

## Key Features

* **Deterministic Compilation:** Produces byte-identical SVG files across environments with zero randomness or external dependencies.
* **WCAG 2.2 AAA Verified:** Themes are mathematically audited via linear-light 3×3 LMS spectral projection matrices across standard trichromatic and color-blind profiles.
* **Low-Vision & Accessibility First:** Utilizes anti-halation deep obsidian backgrounds, wide-aperture typography, cardinal orientation landmarks, and native screen-reader attributes (`<title>`, `<desc>`, `role="img"`).
* **Character Guardrails:** Built-in validation prevents custom organization text and taglines from dropping below legibility thresholds.

---

## Quickstart

Requires **Python 3.9+** (optional `cairosvg` for PNG-24 export):

```bash
# 1. Generate a default nocturnal seal
python3 src/render_provenance_emblem.py \
  --org "YOUR PUBLICATION NAME" \
  --headline "HUMAN AUTHORED" \
  --subline1 "NO STOCHASTIC PROMPTS" \
  --subline2 "ASSISTIVE TOOLS WELCOME" \
  --motif quill-nib \
  --theme nocturnal \
  --out dist/provenance_seal.svg

# 2. Run automated WCAG-AAA & determinism tests
python3 -m unittest discover -s tests -v
```

---

## Built-In Themes & Motifs

### WCAG-AAA Verified Themes (`--theme`)

| Theme ID | Background Core | Primary Accent | Typography Fill | Min Contrast (All Spectral Profiles) | Best Use Case |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`nocturnal`** *(default)* | `#0B0D12` (Obsidian) | `#F2C94C` (Spectral Gold) | `#F4F1EA` (Moonlight Bone) | **`10.52:1` (AAA)** | Horror, audio dramas, dark-mode sites |
| **`daylight`** | `#FAF8F5` (Warm Paper) | `#1D4ED8` (Cobalt Ink) | `#111827` (Charcoal Ink) | **`8.14:1` (AAA)** | Literary journals, print zines, light-mode sites |
| **`monochrome`** | `#121212` (Carbon) | `#E5E7EB` (Silver) | `#FFFFFF` (Pure White) | **`14.80:1` (AAA)** | E-ink displays, high-contrast OS themes |

### Selectable Geometric Motifs (`--motif`)

* **`crescent-wave`**: Nocturnal crescent moon with acoustic waveforms (podcasts, audio fiction).
* **`quill-nib`**: Geometric fountain-pen nib with structural axis ticks (magazines, books, journalism).
* **`aperture`**: Six-blade optical iris lens (photography, film, visual art).
* **`anchor-cassette`**: Microcassette reel motif (archival projects, trauma-informed storytelling).

---

## Terminology & Social-Model Notice

In accordance with the **Social Model of Disability**, contrast compliance is evaluated across all perceptual profiles rather than labeled via exclusionary vision norms. For deeper technical specifications, refer to the documentation and research forks in [`Borealiscodes/micromegas`](https://github.com/Borealiscodes/micromegas).

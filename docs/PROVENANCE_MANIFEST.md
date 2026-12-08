# Provenance & Attribution Manifest Specification (`APE-v1.0`)

**Document ID:** `APE-PROV-SPEC-v1.0`  
**Author:** Borealis Serenity Hedling (ORCID: [0009-0004-7968-5707](https://orcid.org))  
**Date:** December 8, 2026  
**License:** CC-BY-4.0  
**Legal & Forensic Anchors:** Berne Convention (Articles 2 & 6bis) • `Berne-Provenance-Toolkit` (`v2.0.0`)

---

## 1. Purpose: Cryptographic Custody & Moral Rights Integrity

Visual badges claiming *"Human Authored"* or *"Assistive Tools Welcome"* are easily copied, altered, or stripped of context by automated scrapers and downstream aggregators. To ensure verifiable attribution and structural integrity, `accessible-provenance-emblem` binds every compiled SVG/PNG artifact and audit report to **deterministic SHA-256 receipts** aligned with **Article 2** and **Article 6bis of the Berne Convention** (and Chapter 7 of Ireland's Copyright and Related Rights Act 2000).

Under this specification:

1. **Right of Attribution (Berne Art. 6bis):** Every compiled seal embeds human-readable and machine-parseable authorship metadata (`SPEC: APE-v1.0 • WCAG-AAA • <THEME> • DETERMINISTIC`) alongside external JSON audit receipts.
2. **Right of Integrity (Berne Art. 6bis):** Any silent mutation of the seal's hex palette, alpha transparency, typography, or screen-reader description alters the file's canonical `SHA-256` digest, immediately flagging provenance drift (`BERNE-6BIS-INTEGRITY`).
3. **Byte-Identical Reproducibility:** Because `src/render_provenance_emblem.py` uses zero random number generators, timestamps, or stochastic weights, any auditor running the same CLI flags on any architecture (x86_64, ARM64/Termux, CI runners) reproduces the exact same `SHA-256` hash.

---

## 2. Standard Verification & Receipt Workflow

To generate an official seal together with its cryptographic provenance and accessibility receipts:

```bash
# 1. Compile the deterministic SVG seal
python3 src/render_provenance_emblem.py \
  --org "YOUR PUBLICATION NAME" \
  --headline "HUMAN AUTHORED" \
  --subline1 "NO STOCHASTIC PROMPTS" \
  --subline2 "ASSISTIVE TOOLS WELCOME" \
  --motif quill-nib \
  --theme nocturnal \
  --strict-guardrails \
  --out dist/provenance_seal.svg

# 2. Export the WCAG 2.2 AAA spectral contrast audit receipt
python3 src/contrast_audit.py --json-out dist/contrast_audit_receipt.json

# 3. Export the social-model & screen-reader structural lint receipt
python3 src/social_model_lint.py dist/provenance_seal.svg --json-out dist/social_model_receipt.json
```

---

## 3. Canonical JSONL Provenance Record Schema

When archiving compiled emblems in a `Berne-Provenance-Toolkit` ledger or Zenodo release, record each artifact as a single canonical JSON object (`manifest.jsonl`):

```json
{
  "schema": "APE-PROVENANCE-RECORD-v1.0",
  "berne_anchors": [
    "BERNE-ART2-ORIGINAL-SPECIFICATION",
    "BERNE-ART6BIS-ATTRIBUTION",
    "BERNE-ART6BIS-INTEGRITY"
  ],
  "creator": {
    "name": "Borealis Serenity Hedling",
    "orcid": "https://orcid.org",
    "role": "Specification Architect & Maintainer"
  },
  "artifact": {
    "path": "dist/provenance_seal.svg",
    "spec_id": "APE-v1.0",
    "theme": "nocturnal",
    "motif": "quill-nib",
    "resolution": "2048x2048",
    "sha256": "<64-CHAR-HEX-DIGEST>"
  },
  "accessibility_attestation": {
    "wcag_level": "WCAG-2.2-AAA",
    "contrast_receipt_sha256": "<64-CHAR-HEX-DIGEST>",
    "social_model_lint_status": "PASS",
    "social_model_receipt_sha256": "<64-CHAR-HEX-DIGEST>"
  },
  "license": {
    "code": "MIT",
    "specification_and_artwork": "CC-BY-4.0"
  }
}
```

---

## 4. Citation & Upstream Lineage

This specification generalizes the accessibility and provenance prototypes originally developed in [`Borealiscodes/micromegas/Accessibility`](https://github.com) (forked from [`standardgalactic/micromegas`](https://github.com) by Flyxion). 

When citing this specification or derivative seals:
* Preserve the embedded `SPEC: APE-v1.0` provenance arc on the emblem.
* Include the corresponding `SHA-256` digest in accompanying publication notes or repository manifests so third parties can verify that neither the visual contrast nor the screen-reader description has been altered.

---

## References

Berne Convention for the Protection of Literary and Artistic Works, September 9, 1886, as revised at Paris on July 24, 1971, and amended on September 28, 1979, 1161 U.N.T.S. 3. https://wipo.int

Copyright and Related Rights Act 2000, No. 28/2000, Chapter 7 (Moral Rights). (2000). Oireachtas (Parliament of Ireland). https://irishstatutebook.ie

Hedling, B. S. (2026a). *Berne-Provenance-Toolkit: Zero-dependency forensic CLI tool & creator curriculum for auditing MCP servers, scrapers, and aggregators (v2.0.0)* [Computer software]. GitHub. https://github.com

Hedling, B. S. (2026b). *Micromegas (Accessibility & Deterministic AI Research Fork)* [Repository]. GitHub. https://github.com

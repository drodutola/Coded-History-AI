# Coded History AI 🏥🤖

A Python-based AI tool that generates disease risk scores from a patient's ICD-10 coded medical history — transforming structured clinical coding data into actionable predictive risk assessments.

## Overview

ICD-10-CM codes encode a patient's complete medical history in structured form. This tool applies machine learning and clinical logic to that coded history to produce risk scores for future disease events — bridging clinical coding with predictive analytics.

## Why This Matters

Every hospitalized patient accumulates a coded medical history (ICD-10 codes) representing diagnoses, procedures, and comorbidities. Most of this data sits unused beyond billing. This project demonstrates how that structured data can be repurposed for proactive risk stratification — a key problem in AI-driven clinical decision support.

## Features

- **ICD-10 Parsing:** Ingests patient ICD-10-CM coded history from structured input
- **Comorbidity Scoring:** Calculates validated comorbidity indices (Charlson, Elixhauser)
- **Disease Risk Scoring:** Generates risk scores for cardiovascular events, readmission, AKI, sepsis, and more
- **Risk Stratification:** Classifies patients into low / moderate / high risk tiers
- **Explainability:** Outputs which ICD-10 codes contributed most to each risk score

## Tech Stack

- **Language:** Python
- **Libraries:** Pandas, NumPy, scikit-learn, JSON
- **Data Standards:** ICD-10-CM (CMS), Charlson Comorbidity Index, Elixhauser Comorbidity Measure

## How to Run

```bash
git clone https://github.com/drodutola/coded-history-ai
cd coded-history-ai
pip install -r requirements.txt
python risk_scorer.py --input patient_codes.json
```

## Sample Input

```json
{
  "patient_id": "001",
  "icd10_codes": ["E11.9", "I10", "N18.3", "Z87.891"]
}
```

## Sample Output

```
Patient 001 Risk Assessment:
- Cardiovascular Event (30-day): HIGH (0.82)
- Hospital Readmission (90-day): MODERATE (0.61)
- Acute Kidney Injury: HIGH (0.74)

Top contributing codes:
1. N18.3 — Chronic kidney disease, Stage 3
2. E11.9 — Type 2 diabetes without complications
3. I10 — Essential hypertension
```

## Clinical Context

Built by a physician with Clinical Documentation Improvement Practitioner (CDIP) certification and extensive ICD-10-CM coding experience across complex inpatient cases. Directly relevant to AI safety research themes around high-stakes automated decision-making in healthcare.

## Author

**Dr. Peter Odutola, M.D.** — Physician, AI developer, and clinical researcher.  
[GitHub Profile](https://github.com/drodutola)

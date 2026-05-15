"""
Trajectory Library — Coded History AI
Core clinical knowledge base mapping ICD-10 code patterns to disease trajectories.

Each trajectory defines:
  - codes:        ICD-10 codes that are signature markers (order matters for severity scoring)
  - name:         Human-readable trajectory name
  - description:  What this trajectory represents clinically
  - risk_label:   The condition we're predicting progression toward
  - base_risk:    Base 5-year progression risk (0.0–1.0) if trajectory is fully matched
  - care_gaps:    List of (code_pattern, description) — missing codes that indicate a gap
  - next_steps:   Guideline-based interventions ordered by urgency
  - references:   Clinical guideline source
"""

TRAJECTORIES = [
    {
        "id": "diabetic_nephropathy",
        "name": "Diabetic Nephropathy Progression",
        "description": "Type 2 diabetes with progressive kidney involvement indicating accelerating CKD",
        "risk_label": "End-Stage Renal Disease (ESRD) within 5 years",
        "base_risk": 0.72,
        "signature_codes": ["E11", "E11.65", "N18", "Z79.4", "I10"],
        "severity_escalation": [
            ["E11.9"],              # uncomplicated T2DM
            ["E11.65", "N18.3"],    # diabetic CKD stage 3
            ["N18.4"],              # CKD stage 4 — high urgency
            ["N18.5", "N18.6"],     # stage 5 / ESRD
        ],
        "care_gaps": [
            ("Z01.01", "No ophthalmology exam coded in past 12 months — annual dilated eye exam overdue"),
            ("Z13.6",  "No lipid panel order coded — dyslipidemia screening gap"),
            ("Z79.84", "No SGLT2 inhibitor coded — cardio-renal protective agent not initiated per ADA 2024 guidelines"),
        ],
        "next_steps": [
            "Initiate or confirm SGLT2 inhibitor therapy (empagliflozin or dapagliflozin) — ADA Standard of Care 2024, Grade A",
            "Order urine albumin-to-creatinine ratio (UACR) if not done in past 3 months",
            "Nephrology referral if eGFR < 30 (CKD stage 4)",
            "Optimize blood pressure target < 130/80 mmHg per ADA/ACC joint guidelines",
            "Annual dilated fundus exam — schedule immediately if overdue",
        ],
        "references": "ADA Standards of Medical Care 2024; KDIGO CKD Guidelines 2022",
    },
    {
        "id": "hypertensive_ckd",
        "name": "Hypertensive Chronic Kidney Disease",
        "description": "Uncontrolled hypertension driving progressive CKD with cardiovascular risk accumulation",
        "risk_label": "CKD Stage 4–5 / Major Adverse Cardiovascular Event within 5 years",
        "base_risk": 0.61,
        "signature_codes": ["I10", "N18", "E78", "Z87.39"],
        "severity_escalation": [
            ["I10"],
            ["I10", "N18.2"],
            ["I10", "N18.3", "E78.5"],
            ["N18.4", "I50"],
        ],
        "care_gaps": [
            ("Z79.2", "No ACE inhibitor or ARB coded — first-line nephroprotective agent not documented"),
            ("Z13.6", "No lipid panel in past 12 months — ASCVD risk assessment gap"),
            ("I25",   "No coronary artery disease workup — consider stress test given risk profile"),
        ],
        "next_steps": [
            "Confirm ACE inhibitor or ARB is prescribed and titrated to maximum tolerated dose (KDIGO 2022, Grade 1A)",
            "Target blood pressure < 120/80 mmHg if tolerated per SPRINT trial evidence",
            "Initiate statin therapy if LDL > 70 mg/dL — high cardiovascular risk category",
            "Dietary sodium restriction counseling (< 2g/day)",
            "Monitor potassium and creatinine within 2 weeks of RAAS agent initiation or dose change",
        ],
        "references": "KDIGO Blood Pressure Guidelines 2021; ACC/AHA Hypertension Guidelines 2017",
    },
    {
        "id": "copd_progression",
        "name": "COPD with Exacerbation History",
        "description": "Progressive COPD with repeated exacerbations indicating accelerating lung function loss",
        "risk_label": "Severe COPD / Respiratory Failure / ICU admission within 3 years",
        "base_risk": 0.55,
        "signature_codes": ["J44", "J44.1", "J96", "Z87.891", "F17"],
        "severity_escalation": [
            ["J44.0"],
            ["J44.1", "J44.0"],
            ["J44.1", "Z99.81"],   # on home O2
            ["J96.0", "J44.1"],    # acute respiratory failure
        ],
        "care_gaps": [
            ("Z23",    "No influenza vaccination coded this season — high-risk patient, vaccination overdue"),
            ("Z23",    "No pneumococcal vaccination documented — PCV15/PPSV23 indicated per ACIP"),
            ("Z79.891","No long-acting bronchodilator (LABA/LAMA) coded — GOLD 2024 Group B/C/D not optimized"),
            ("F17.210", "Active tobacco use documented — cessation intervention not coded"),
        ],
        "next_steps": [
            "Optimize inhaler regimen: dual bronchodilation (LABA + LAMA) for all symptomatic patients per GOLD 2024",
            "Pulmonology referral if 2+ exacerbations/year — consider add-on ICS or biologic (dupilumab)",
            "Smoking cessation: varenicline (Chantix) or combination NRT — strongest evidence for COPD outcomes",
            "Pulmonary rehabilitation referral — Grade A evidence for post-exacerbation patients",
            "Establish advance care planning discussion given trajectory",
        ],
        "references": "GOLD COPD Report 2024; ACIP Vaccination Recommendations",
    },
    {
        "id": "heart_failure_progression",
        "name": "Heart Failure with Reduced Ejection Fraction (HFrEF)",
        "description": "HFrEF trajectory with insufficient guideline-directed medical therapy",
        "risk_label": "HF Hospitalization or Cardiovascular Death within 2 years",
        "base_risk": 0.68,
        "signature_codes": ["I50", "I50.2", "I50.32", "I25", "I10"],
        "severity_escalation": [
            ["I50.9"],
            ["I50.2", "I50.32"],
            ["I50.32", "I25.10"],
            ["I50.84", "Z99.89"],  # mechanical heart support
        ],
        "care_gaps": [
            ("Z79.2",  "No beta-blocker coded — cornerstone of HFrEF therapy (carvedilol/metoprolol succinate)"),
            ("Z79.84", "No SGLT2 inhibitor coded — dapagliflozin/empagliflozin now Class I for HFrEF per ACC/AHA 2022"),
            ("Z79.2",  "No RAAS therapy (ACEi/ARB/ARNI) coded — Class I indication for HFrEF"),
            ("Z13.88", "No BNP/NT-proBNP monitoring coded in past 6 months — biomarker gap"),
        ],
        "next_steps": [
            "Confirm all 4 pillars of GDMT: beta-blocker + RAAS agent (ACEi/ARB or ARNI) + MRA + SGLT2i",
            "Cardiology referral if LVEF ≤ 35% — evaluate for ICD/CRT candidacy",
            "Fluid restriction 1.5–2L/day + daily weights — patient education critical",
            "Dietary sodium < 2g/day — reinforce at every visit",
            "Advance care planning and palliative care referral for Stage D patients",
        ],
        "references": "ACC/AHA/HFSA Heart Failure Guidelines 2022",
    },
    {
        "id": "metabolic_syndrome",
        "name": "Metabolic Syndrome Cluster",
        "description": "Convergence of obesity, hypertension, dyslipidemia, and pre-diabetes driving ASCVD risk",
        "risk_label": "Type 2 Diabetes onset / Major Adverse Cardiovascular Event within 10 years",
        "base_risk": 0.49,
        "signature_codes": ["E66", "I10", "E78.5", "R73.09", "E11"],
        "severity_escalation": [
            ["E66.9", "E78.5"],
            ["E66.9", "E78.5", "I10", "R73.09"],
            ["E66.01", "E78.5", "I10", "E11.9"],
        ],
        "care_gaps": [
            ("Z71.3",  "No dietary counseling coded — weight management intervention gap"),
            ("Z79.84", "No GLP-1 agonist coded — semaglutide/tirzepatide appropriate given BMI and risk profile"),
            ("Z13.6",  "No ASCVD risk score calculated / documented — ACC Pooled Cohort Equation indicated"),
        ],
        "next_steps": [
            "Calculate 10-year ASCVD risk using ACC/AHA Pooled Cohort Equations — initiate statin if ≥7.5%",
            "Discuss GLP-1 receptor agonist (semaglutide/tirzepatide) — evidence-based weight loss + CV risk reduction",
            "Intensive lifestyle intervention referral — Diabetes Prevention Program (DPP) model",
            "HbA1c every 6 months if pre-diabetic to monitor conversion",
            "Initiate low-dose aspirin only if ASCVD risk > 10% and low bleeding risk (USPSTF 2022)",
        ],
        "references": "ACC/AHA Cardiovascular Prevention Guidelines 2019; ADA Standards 2024",
    },
    {
        "id": "afib_stroke_risk",
        "name": "Atrial Fibrillation — Undertreated Stroke Risk",
        "description": "Afib with elevated CHA2DS2-VASc score and no anticoagulation documented",
        "risk_label": "Ischemic Stroke within 2 years",
        "base_risk": 0.58,
        "signature_codes": ["I48", "I10", "E11", "I50", "Z86.73"],
        "severity_escalation": [
            ["I48.0"],
            ["I48.11", "I10"],
            ["I48.19", "I10", "E11.9"],
            ["I48.19", "I10", "E11.9", "I50.9"],
        ],
        "care_gaps": [
            ("Z79.01", "No anticoagulant coded — CHA2DS2-VASc ≥2 indicates DOAC therapy (apixaban/rivaroxaban)"),
            ("Z13.88", "No thyroid function test coded — TSH screening gap in new Afib"),
            ("Z01.89", "No sleep study / OSA evaluation coded — OSA highly comorbid with Afib"),
        ],
        "next_steps": [
            "Calculate CHA2DS2-VASc score — if ≥2 (male) or ≥3 (female), initiate DOAC (apixaban preferred)",
            "Cardiology / electrophysiology referral for rate vs. rhythm control decision",
            "Screen for and treat obstructive sleep apnea — strong bidirectional relationship with Afib recurrence",
            "Rate control target: resting HR < 80 bpm (lenient < 110 acceptable if asymptomatic)",
            "Avoid NSAIDs and limit alcohol — both increase Afib recurrence and bleeding risk on anticoagulation",
        ],
        "references": "ACC/AHA Afib Guidelines 2023; AHA Stroke Prevention Guidelines 2021",
    },
    {
        "id": "depression_chronic_disease",
        "name": "Undertreated Depression in Chronic Disease",
        "description": "Major depressive disorder co-occurring with chronic medical illness without documented mental health treatment",
        "risk_label": "Chronic disease decompensation, poor medication adherence, hospitalizations",
        "base_risk": 0.44,
        "signature_codes": ["F32", "F33", "E11", "I10", "I50"],
        "severity_escalation": [
            ["F32.9"],
            ["F32.1", "E11.9"],
            ["F33.1", "I10", "E11.9"],
            ["F33.2", "I50.9"],
        ],
        "care_gaps": [
            ("Z79.899", "No antidepressant coded — pharmacotherapy not initiated despite MDD diagnosis"),
            ("Z71.89",  "No mental health referral coded — psychotherapy (CBT) gap for MDD in chronic illness"),
            ("Z13.31",  "No PHQ-9 screening documented — depression severity monitoring gap"),
        ],
        "next_steps": [
            "Initiate SSRI (sertraline or escitalopram) — first-line for MDD in chronic disease; monitor at 2 and 4 weeks",
            "Refer to behavioral health / integrated care model — collaborative care shown to improve both depression and CV outcomes",
            "Administer PHQ-9 at this visit and every 4 weeks until remission (score < 5)",
            "Screen for suicidal ideation at each visit",
            "Address medication adherence barriers — depression is the #1 driver of non-adherence in chronic disease",
        ],
        "references": "APA Practice Guidelines for MDD 2010 (updated 2019); US Preventive Services Task Force 2023",
    },
    {
        "id": "opioid_risk",
        "name": "Chronic Opioid Therapy — Escalating Risk",
        "description": "Long-term opioid therapy with dose escalation and no documented risk mitigation",
        "risk_label": "Opioid Use Disorder / Overdose within 1 year",
        "base_risk": 0.38,
        "signature_codes": ["F11", "Z79.891", "G89", "T40"],
        "severity_escalation": [
            ["Z79.891"],
            ["Z79.891", "F11.10"],
            ["F11.20", "T40.2X1"],
        ],
        "care_gaps": [
            ("Z79.891", "No urine drug screen coded in past 6 months — PDMP / UDS monitoring gap"),
            ("Z79.899", "No naloxone prescription documented — overdose rescue medication not prescribed"),
            ("F11.10",  "No OUD treatment (buprenorphine/methadone) coded — treatment gap for documented OUD"),
        ],
        "next_steps": [
            "Prescribe naloxone (Narcan) — co-prescribe at all chronic opioid visits per CDC Opioid Guideline 2022",
            "Order urine drug screen and check PDMP (state prescription monitoring program)",
            "Calculate morphine milligram equivalents (MME) — taper if > 90 MME/day per CDC guidelines",
            "Screen with ORT (Opioid Risk Tool) or DIRE score — stratify and document risk",
            "If OUD suspected: offer buprenorphine/naloxone (Suboxone) — can be initiated in primary care",
        ],
        "references": "CDC Clinical Practice Guideline for Prescribing Opioids 2022; SAMHSA OUD Treatment Guidelines",
    },
]

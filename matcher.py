"""
Trajectory Matcher — Coded History AI
Matches a patient's ICD-10 code history against known disease trajectories.
Returns ranked matches with risk scores, severity levels, care gaps, and next steps.
"""

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional
from trajectories import TRAJECTORIES


@dataclass
class CodedEncounter:
    date: date
    icd10_code: str
    description: Optional[str] = None

    def code_prefix(self, length: int = 3) -> str:
        return self.icd10_code[:length].upper()


@dataclass
class CareGap:
    missing_code: str
    description: str


@dataclass
class TrajectoryMatch:
    trajectory_id: str
    trajectory_name: str
    risk_label: str
    match_score: float          # 0.0–1.0, how well codes match the trajectory
    risk_score: float           # 0.0–1.0, calibrated 5-year risk
    risk_percent: int           # human-readable percentage
    severity_level: int         # 0=early, 1=moderate, 2=advanced, 3=critical
    severity_label: str
    matched_codes: list[str]
    care_gaps: list[CareGap]
    next_steps: list[str]
    references: str
    description: str


SEVERITY_LABELS = ["Early / Preclinical", "Moderate", "Advanced", "Critical — Urgent Intervention"]


def _normalize_code(code: str) -> str:
    return code.upper().replace(".", "")


def _code_matches(patient_code: str, pattern_code: str) -> bool:
    """Prefix match: patient's E11.65 matches pattern E11 or E11.6"""
    pn = _normalize_code(patient_code)
    pp = _normalize_code(pattern_code)
    return pn.startswith(pp) or pp.startswith(pn)


def _score_trajectory(encounters: list[CodedEncounter], trajectory: dict) -> TrajectoryMatch | None:
    """
    Score a single trajectory against the patient's encounter history.
    Returns None if minimum match threshold not met.
    """
    patient_codes = [e.icd10_code for e in encounters]
    sig_codes = trajectory["signature_codes"]

    # Find which signature codes are present in the patient's history
    matched = []
    for sig in sig_codes:
        for pc in patient_codes:
            if _code_matches(pc, sig):
                matched.append(pc)
                break

    if not matched:
        return None

    match_score = len(matched) / len(sig_codes)

    # Minimum threshold: at least 1 signature code present
    # But weight heavily if ≥ 2 present
    if match_score < (1 / len(sig_codes)):
        return None

    # Determine severity level from escalation ladder
    severity_level = 0
    escalation = trajectory.get("severity_escalation", [])
    for level, level_codes in enumerate(escalation):
        level_matched = all(
            any(_code_matches(pc, lc) for pc in patient_codes)
            for lc in level_codes
        )
        if level_matched:
            severity_level = level

    severity_label = SEVERITY_LABELS[min(severity_level, 3)]

    # Calibrate risk: base_risk * match_score, boosted by severity
    severity_multiplier = [1.0, 1.15, 1.30, 1.45][min(severity_level, 3)]
    raw_risk = trajectory["base_risk"] * match_score * severity_multiplier
    risk_score = min(raw_risk, 0.97)
    risk_percent = round(risk_score * 100)

    # Identify care gaps — missing codes from the gaps list
    care_gaps = []
    for gap_code, gap_desc in trajectory.get("care_gaps", []):
        code_present = any(_code_matches(pc, gap_code) for pc in patient_codes)
        if not code_present:
            care_gaps.append(CareGap(missing_code=gap_code, description=gap_desc))

    return TrajectoryMatch(
        trajectory_id=trajectory["id"],
        trajectory_name=trajectory["name"],
        risk_label=trajectory["risk_label"],
        match_score=round(match_score, 3),
        risk_score=round(risk_score, 3),
        risk_percent=risk_percent,
        severity_level=severity_level,
        severity_label=severity_label,
        matched_codes=matched,
        care_gaps=care_gaps,
        next_steps=trajectory["next_steps"],
        references=trajectory["references"],
        description=trajectory["description"],
    )


def match_trajectories(
    encounters: list[CodedEncounter],
    top_n: int = 3,
    min_match_score: float = 0.15,
) -> list[TrajectoryMatch]:
    """
    Match a patient's ICD-10 encounter history against all trajectories.
    Returns top_n matches sorted by risk score descending.
    """
    results = []
    for traj in TRAJECTORIES:
        match = _score_trajectory(encounters, traj)
        if match and match.match_score >= min_match_score:
            results.append(match)

    # Sort by composite: risk_score * match_score (balances confidence with severity)
    results.sort(key=lambda m: m.risk_score * m.match_score, reverse=True)
    return results[:top_n]

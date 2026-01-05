import datetime
from tools.database import (
    MEMBERS_DATABASE,
    VALID_ICD10_CODES,
    VALID_CPT_CODES,
    CLAIMS_HISTORY,
    ProcessedClaim,
)


def check_patient_eligibility(member_id: str) -> dict:
    """
    Check if patient is eligible for insurance coverage.

    This tool validates:
    - Patient exists in our system
    - Coverage is active
    - Plan details (copay, deductible)

    Args:
        member_id: Insurance member ID (e.g., "M12345")

    Returns:
        Dictionary with eligibility status, copay, deductible, and plan info
    """
    print(f"[TOOL CALL] check_patient_eligibility: {member_id}")

    if member_id not in MEMBERS_DATABASE:
        return {
            "status": "error",
            "eligible": False,
            "error_message": f"Member {member_id} not found in system",
        }

    member = MEMBERS_DATABASE[member_id]

    # Check if coverage is active
    eligible = member["status"] == "active"

    return {
        "status": "success",
        "member_id": member_id,
        "eligible": eligible,
        "copay": member["copay"],
        "deductible": member["deductible"],
        "deductible_met": member["deductible_met"],
        "plan": member["plan"],
        "explanation": f"Member {member['name']} is {'eligible' if eligible else 'NOT eligible'} under {member['plan']} plan",
    }


def validate_medical_codes(icd10_codes: list, cpt_codes: list) -> dict:
    """
    Validate ICD-10 (diagnosis) and CPT (procedure) codes against reference data.

    Medical coding is critical:
    - Wrong codes lead to claim denials
    - Mismatched diagnosis/procedure gets flagged by payers

    Args:
        icd10_codes: List of ICD-10 diagnosis codes (e.g., ["E11.9", "I10"])
        cpt_codes: List of CPT procedure codes (e.g., ["99213"])

    Returns:
        Validation status with list of valid codes and any errors
    """
    print(f"[TOOL CALL] validate_medical_codes: {icd10_codes}, {cpt_codes}")

    errors = []
    valid_icd10 = []
    valid_cpt = []

    # Validate ICD-10 codes
    for code in icd10_codes:
        if code not in VALID_ICD10_CODES:
            errors.append(f"ICD-10 code '{code}' not found in reference database")
        else:
            valid_icd10.append({"code": code, "description": VALID_ICD10_CODES[code]})

    # Validate CPT codes
    for code in cpt_codes:
        if code not in VALID_CPT_CODES:
            errors.append(f"CPT code '{code}' not found in reference database")
        else:
            valid_cpt.append({"code": code, "description": VALID_CPT_CODES[code]})

    return {
        "status": "success" if not errors else "error",
        "valid": len(errors) == 0,
        "errors": errors,
        "valid_icd10": valid_icd10,
        "valid_cpt": valid_cpt,
        "explanation": f"Validated {len(valid_icd10)} diagnoses and {len(valid_cpt)} procedures",
    }


def query_claim_history(member_id: str, limit: int = 5) -> dict:
    """
    Query a member's claim history to detect duplicates and patterns.

    Why this matters:
    - Detects duplicate submissions (accidental or fraudulent)
    - Identifies unusual patterns (too many claims in short time)
    - Helps build member risk profile

    Args:
        member_id: Insurance member ID
        limit: A positive integer indicating number of claims to return. Will return the most recent claims up to limit. If set to 0, will return all claims (default: 5)

    Returns:
        Summary of recent claims for this member
    """
    print(f"[TOOL CALL] query_claim_history: {member_id=!r}, {limit=}")
    if limit < 0:
        return f"Invalid query {limit=}: limit must be a positive integer"

    recent_claims = [
        (cid, c) for cid, c in CLAIMS_HISTORY.items() if c.member_id == member_id
    ]

    return {
        "status": "success",
        "member_id": member_id,
        "claim_count": len(recent_claims),
        "recent_claims": recent_claims[
            -limit:
        ],  # Last `limit` claims, or all claims if limit is 0
        "explanation": f"Found {len(recent_claims)} claims total",
    }


def accept_claim(
    claim_id: str,
    member_id: str,
    service_date: datetime.date,
    amount: float,
    reason: str,
) -> dict:
    """
    Record an accepted insurance claim.

    This tool is the FINAL authority for approving a claim.
    The AI should only call this after:
    - Member eligibility is verified
    - Medical codes are valid
    - No duplicate or suspicious history is found

    Args:
        claim_id: Unique claim identifier
        member_id: Insurance member ID
        service_date: Date of service
        amount: Approved reimbursement amount
        reason: Explanation for approval (audit trail)

    Returns:
        Confirmation of accepted claim
    """
    print(f"[TOOL CALL] accept_claim: {claim_id=}, {member_id=}, {amount=}")

    # Prevent duplicate claim IDs
    if claim_id in CLAIMS_HISTORY:
        return {
            "status": "error",
            "error_message": f"Claim {claim_id} already exists",
        }

    claim = ProcessedClaim(
        member_id=member_id,
        service_date=service_date,
        status="accepted",
        amount=amount,
        reason=reason,
    )

    CLAIMS_HISTORY[claim_id] = claim

    return {
        "status": "success",
        "decision": "accepted",
        "claim": claim,
        "explanation": f"Claim {claim_id} approved for ${amount:.2f}",
    }


def reject_claim(
    claim_id: str,
    member_id: str,
    service_date: datetime.date,
    reason: str,
) -> dict:
    """
    Record a rejected insurance claim.

    Rejections must always include a clear reason:
    - Ineligible member
    - Invalid diagnosis/procedure codes
    - Duplicate claim
    - Coverage not active on service date

    Args:
        claim_id: Unique claim identifier
        member_id: Insurance member ID
        service_date: Date of service
        reason: Explanation for rejection

    Returns:
        Confirmation of rejected claim
    """
    print(f"[TOOL CALL] reject_claim: {claim_id=}, {member_id=}")

    # Prevent duplicate claim IDs
    if claim_id in CLAIMS_HISTORY:
        return {
            "status": "error",
            "error_message": f"Claim {claim_id} already exists",
        }

    claim = ProcessedClaim(
        member_id=member_id,
        service_date=service_date,
        status="rejected",
        amount=None,
        reason=reason,
    )

    CLAIMS_HISTORY[claim_id] = claim

    return {
        "status": "success",
        "decision": "rejected",
        "claim": claim,
        "explanation": f"Claim {claim_id} rejected: {reason}",
    }

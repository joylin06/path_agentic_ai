from dataclasses import dataclass
from typing import Literal
import datetime

MEMBERS_DATABASE = {
    "M12345": {
        "name": "John Doe",
        "plan": "Gold PPO",
        "copay": 30,
        "deductible": 1000,
        "deductible_met": True,
        "status": "active",
        "effective_date": "2024-01-01",
        "termination_date": None,
    },
    "M67890": {
        "name": "Jane Smith",
        "plan": "Silver HMO",
        "copay": 50,
        "deductible": 2000,
        "deductible_met": False,
        "status": "active",
        "effective_date": "2024-06-01",
        "termination_date": None,
    },
    "M99999": {
        "name": "Bob Johnson",
        "plan": "Bronze HMO",
        "copay": 75,
        "deductible": 3500,
        "deductible_met": False,
        "status": "inactive",
        "effective_date": "2023-01-01",
        "termination_date": "2024-12-31",  # Terminated member
    },
}

# Valid ICD-10 codes (diagnosis codes) - from CMS
VALID_ICD10_CODES = {
    "E11.9": "Type 2 diabetes mellitus without complications",
    "I10": "Essential (primary) hypertension",
    "J45.901": "Unspecified asthma with (acute) exacerbation",
    "M79.3": "Panniculitis, unspecified",
    "F41.1": "Generalized anxiety disorder",
    "Z00.00": "Encounter for general adult medical examination without abnormal findings",
}

# Valid CPT codes (procedure codes) - from AMA
VALID_CPT_CODES = {
    "99213": "Office visit, established patient, low complexity (15-29 min)",
    "99214": "Office visit, established patient, moderate complexity (30-39 min)",
    "99215": "Office visit, established patient, high complexity (40-54 min)",
    "80053": "Comprehensive metabolic panel (24 measurements)",
    "71020": "Chest X-ray, 2 views",
    "93000": "Electrocardiogram (ECG), routine",
}


@dataclass
class ProcessedClaim:
    member_id: str
    service_date: datetime.date
    status: Literal["accepted", "rejected"]
    amount: int | float | None
    reason: str


# Mapping of claim id => claim
CLAIMS_HISTORY: dict[str, ProcessedClaim] = {}


def query_claim(claim_id: str) -> ProcessedClaim | None:
    return CLAIMS_HISTORY.get(claim_id)


def reset_claims_history():
    CLAIMS_HISTORY.clear()

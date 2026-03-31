import uuid
from typing import Dict, Any

# Simple in-memory persistence for prototype purposes only.
USERS: Dict[str, Dict[str, Any]] = {}
SENSITIVITIES: Dict[str, Dict[str, Any]] = {}
SNAPSHOTS: Dict[str, Dict[str, Any]] = {}
PDI_SCORES: Dict[str, Dict[str, Any]] = {}
RECOMMENDATIONS: Dict[str, Dict[str, Any]] = {}
SYMPTOMS: Dict[str, Dict[str, Any]] = {}


def new_id() -> str:
    return uuid.uuid4().hex

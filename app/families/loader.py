from app.models.family import FamilyConfig
from app.families.rastogi import FAMILY as RASTOGI
from app.families.qureshi import FAMILY as QURESHI
from app.families.deshmukh import FAMILY as DESHMUKH

_FAMILIES: dict[str, FamilyConfig] = {
    "rastogi": RASTOGI,
    "qureshi": QURESHI,
    "deshmukh": DESHMUKH,
}


def get_family(family_id: str) -> FamilyConfig:
    if family_id not in _FAMILIES:
        raise ValueError(f"Unknown family: {family_id}. Options: {list(_FAMILIES.keys())}")
    return _FAMILIES[family_id]


def list_families() -> list[FamilyConfig]:
    return list(_FAMILIES.values())

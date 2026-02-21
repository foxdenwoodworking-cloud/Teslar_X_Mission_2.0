import os
from dataclasses import dataclass


@dataclass
class StorefrontConfig:
    pos_id: str
    api_key: str
    store_id: str

STOREFRONT_ACCOUNTS = [
    StorefrontConfig(
        pos_id="pos_sf_001",
        api_key=os.getenv("SF_001_API_KEY", ""),
        store_id=os.getenv("SF_001_STORE_ID", "")
    ),
    # ...repeat for pos_sf_002–pos_sf_005
]

def get_storefront_config_for_pos(pos_id: str) -> StorefrontConfig | None:
    for acc in STOREFRONT_ACCOUNTS:
        if acc.pos_id == pos_id:
            return acc
    return None

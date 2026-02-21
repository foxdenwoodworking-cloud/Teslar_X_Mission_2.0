import os
from dataclasses import dataclass

@dataclass
class MarketplaceConfig:
    pos_id: str
    api_key: str
    store_id: str

MARKETPLACE_ACCOUNTS = [
    MarketplaceConfig(
        pos_id="pos_mkt_001",
        api_key=os.getenv("MKT_001_API_KEY", ""),
        store_id=os.getenv("MKT_001_STORE_ID", "")
    ),
    # ...repeat for pos_mkt_002–pos_mkt_020
]

def get_marketplace_config_for_pos(pos_id: str) -> MarketplaceConfig | None:
    for acc in MARKETPLACE_ACCOUNTS:
        if acc.pos_id == pos_id:
            return acc
    return None

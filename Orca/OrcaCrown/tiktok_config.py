import os
from dataclasses import dataclass

@dataclass
class TikTokAccountConfig:
    pos_id: str
    access_token: str  # or whatever TikTok uses in your flow
    account_id: str

TIKTOK_ACCOUNTS = [
    TikTokAccountConfig(
        pos_id="pos_tt_001",
        access_token=os.getenv("TT_POS_001_TOKEN", ""),
        account_id=os.getenv("TT_POS_001_ACCOUNT_ID", "")
    ),
    # ...repeat for pos_tt_002–pos_tt_020
]

def get_tiktok_config_for_pos(pos_id: str) -> TikTokAccountConfig | None:
    for acc in TIKTOK_ACCOUNTS:
        if acc.pos_id == pos_id:
            return acc
    return None

from typing import List, Optional

from .board import UPS

DEFAULT_STATE: str
SETTINGS: str
UNIT: str
HOOK: str
RUN_DIR: str
LOWBATT_FLAG: str

def _ups(args: List[str]) -> UPS: ...
def main(argv: Optional[List[str]] = None) -> int: ...

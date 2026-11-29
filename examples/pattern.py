#!/usr/bin/env python3
"""Build a DataHub dataset URN from dataset metadata.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"platform":"postgres","database":"app","table":"events"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    urn = f'urn:li:dataset:(urn:li:dataPlatform:{data["platform"]},{data["database"]}.{data["table"]},PROD)'
    return {"urn": urn}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))

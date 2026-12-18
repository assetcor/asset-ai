"""Point d'entrée : refuse un db-push hors projet AKB. N'appelle pas Supabase."""

from __future__ import annotations

import os
import sys
from typing import List, Optional

from asset_ia.ops.akb_push import assert_akb_project


def main(argv: Optional[List[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print("usage: akb_db_push.py <project-ref>", file=sys.stderr)
        return 2
    try:
        assert_akb_project(args[0], os.environ.get("AKB_SUPABASE_PROJECT_REF"))
    except Exception as error:
        print(str(error), file=sys.stderr)
        return 2
    print("garde OK ; db-push non exécuté par ce script")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

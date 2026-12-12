"""Seed a small demo tenant/workflow/run into DATABASE_URL (idempotent).

Used by CI before the backup/restore drill so verification runs on
non-empty tables, and handy for a first manual look at a fresh database.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sqlalchemy import select  # noqa: E402


def main() -> int:
    from latch import engine
    from latch.db import get_session_factory
    from latch.domain import validate_definition
    from latch.models import Tenant, User
    from latch.security import hash_password

    db = get_session_factory()()
    try:
        tenant = db.execute(select(Tenant).where(Tenant.slug == "seedco")).scalar_one_or_none()
        if tenant is None:
            tenant = Tenant(name="Seed Co", slug="seedco")
            db.add(tenant)
            db.flush()
            db.add(
                User(
                    tenant_id=tenant.id,
                    email="admin@seedco.test",
                    password_hash=hash_password("seed-password-1"),
                    role="admin",
                )
            )
            db.commit()
        specs, _ = validate_definition("seed-wf", [{"id": "a", "type": "echo", "input": {"seed": True}}])
        definition = engine.create_definition(
            db,
            tenant_id=tenant.id,
            workflow_id="seed-wf",
            name="Seed workflow",
            description="Seeded by scripts/seed_demo_data.py",
            timeout_seconds=None,
            specs=specs,
            created_by=None,
        )
        run, created = engine.start_run(
            db,
            tenant_id=tenant.id,
            definition=definition,
            run_input={},
            idempotency_key="seed-run-1",
            actor="seed-script",
        )
        db.commit()
        print(f"seeded tenant=seedco run={run.id} created={created}")
        return 0
    finally:
        db.close()


if __name__ == "__main__":
    raise SystemExit(main())

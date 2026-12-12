"""API server entry point (`latch-server`) and migration helper (`latch-migrate`)."""

from __future__ import annotations

from latch.api import create_app
from latch.config import get_settings

app = create_app()


def main() -> None:
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "latch.main:app", host=settings.host, port=settings.port, log_level=settings.log_level.lower()
    )


def migrate() -> None:
    from alembic import command
    from alembic.config import Config

    cfg = Config("alembic.ini")
    command.upgrade(cfg, "head")


if __name__ == "__main__":
    main()

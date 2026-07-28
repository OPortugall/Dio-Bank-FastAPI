import sqlalchemy as sa

from src.database import metadata

accounts = sa.Table(
    "accounts",
    metadata,
    sa.column("id", sa.Integer, primary_key=True),
    sa.column("user_id", sa.Integer, nullable=False, index=True),
    sa.column("balance", sa.Numeric(10, 2), nullable=False, default=0),
    sa.column("created_at", sa.TIMESTAMP(timezone=True), default=sa.func.now()),
)

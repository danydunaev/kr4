"""add description to product

Revision ID: 0002_add_description_to_product
Revises: 0001_initial_product_table
Create Date: 2026-05-01 00:00:01.000000

"""

from alembic import op
import sqlalchemy as sa


revision = "0002_add_description_to_product"
down_revision = "0001_initial_product_table"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("product") as batch_op:
        batch_op.add_column(sa.Column("description", sa.String(length=255), nullable=False, server_default=""))


def downgrade() -> None:
    with op.batch_alter_table("product") as batch_op:
        batch_op.drop_column("description")
"""Remove duplicate check constraint from donation

Revision ID: 7fb9235bb2f4
Revises: 026563c7b9f1
Create Date: 2026-12-06 23:27:42.105248

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7fb9235bb2f4'
down_revision = '026563c7b9f1'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('donation', schema=None) as batch_op:
        # Удаляем старое дублирующееся ограничение
        batch_op.drop_constraint('ck_donation_full_amount_pos', type_='check')


def downgrade():
    with op.batch_alter_table('donation', schema=None) as batch_op:
        # Возвращаем его обратно (если понадобится откат)
        batch_op.create_check_constraint(
            'ck_donation_full_amount_pos',
            'full_amount > 0'
        )

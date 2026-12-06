"""Remove duplicate check constraint from charityproject

Revision ID: 026563c7b9f1
Revises: bedac589dc87
Create Date: 2026-12-06 23:26:09.496739

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '026563c7b9f1'
down_revision = 'bedac589dc87'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('charityproject', schema=None) as batch_op:
        # Удаляем старое дублирующееся ограничение
        batch_op.drop_constraint('ck_charityproject_full_amount_pos', type_='check')


def downgrade():
    with op.batch_alter_table('charityproject', schema=None) as batch_op:
        # Возвращаем его обратно (если понадобится откат)
        batch_op.create_check_constraint(
            'ck_charityproject_full_amount_pos',
            'full_amount > 0'
        )

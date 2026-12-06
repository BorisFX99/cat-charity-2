"""Add check constraints

Revision ID: bedac589dc87
Revises: e80538ecf6f2
Create Date: 2026-12-06 23:21:41.251411

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'bedac589dc87'
down_revision = 'e80538ecf6f2'
branch_labels = None
depends_on = None


def upgrade():
    # Обновляем таблицу charityproject
    with op.batch_alter_table('charityproject', schema=None) as batch_op:
        batch_op.create_check_constraint(
            'ck_charityproject_name_min',
            'length(name) >= 5'
        )
        batch_op.create_check_constraint(
            'ck_charityproject_description_min',
            'length(description) >= 10'
        )
        batch_op.create_check_constraint(
            'ck_full_amount_positive',
            'full_amount > 0'
        )

    # Обновляем таблицу donation
    with op.batch_alter_table('donation', schema=None) as batch_op:
        batch_op.create_check_constraint(
            'ck_donation_invested_amount_non_neg',
            'invested_amount >= 0'
        )
        batch_op.create_check_constraint(
            'ck_full_amount_positive',
            'full_amount > 0'
        )


def downgrade():
    # Откатываем изменения для charityproject
    with op.batch_alter_table('charityproject', schema=None) as batch_op:
        batch_op.drop_constraint('ck_charityproject_name_min', type_='check')
        batch_op.drop_constraint('ck_charityproject_description_min', type_='check')
        batch_op.drop_constraint('ck_full_amount_positive', type_='check')

    # Откатываем изменения для donation
    with op.batch_alter_table('donation', schema=None) as batch_op:
        batch_op.drop_constraint('ck_donation_invested_amount_non_neg', type_='check')
        batch_op.drop_constraint('ck_full_amount_positive', type_='check')
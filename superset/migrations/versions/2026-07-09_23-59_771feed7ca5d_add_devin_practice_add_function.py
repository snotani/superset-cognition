# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
"""Add devin practice add function

Revision ID: 771feed7ca5d
Revises: 33d7e0e21daa
Create Date: 2026-07-09 23:59:29.689050

"""

from alembic import op

# revision identifiers, used by Alembic.
revision = "771feed7ca5d"
down_revision = "33d7e0e21daa"


def upgrade() -> None:
    if op.get_bind().dialect.name != "postgresql":
        return

    op.execute(
        """
        CREATE OR REPLACE FUNCTION devin_practice_add(a integer, b integer)
        RETURNS integer
        LANGUAGE SQL
        IMMUTABLE
        STRICT
        AS $function$
            SELECT a + b
        $function$
        """
    )


def downgrade() -> None:
    if op.get_bind().dialect.name != "postgresql":
        return

    op.execute("DROP FUNCTION IF EXISTS devin_practice_add(integer, integer)")

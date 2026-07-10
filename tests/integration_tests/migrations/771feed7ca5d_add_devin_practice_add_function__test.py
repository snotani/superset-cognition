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
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
# either express or implied.  See the License for the specific language
# governing permissions and limitations under the License.
import pytest
import sqlalchemy as sa

from superset import db


@pytest.mark.usefixtures("app_context")
def test_devin_practice_add_function() -> None:
    if db.session.get_bind().dialect.name != "postgresql":
        pytest.skip("devin_practice_add is only available on PostgreSQL")

    result = db.session.execute(
        sa.text("SELECT devin_practice_add(:a, :b)"),
        {"a": 2, "b": 3},
    )

    assert result.scalar_one() == 5

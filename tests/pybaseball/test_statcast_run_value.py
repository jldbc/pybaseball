from typing import Callable
from unittest.mock import patch

import pandas as pd
import pytest

from pybaseball import statcast_batter_run_value, statcast_pitcher_run_value


@pytest.mark.parametrize(
    "fetch, group",
    [(statcast_batter_run_value, "Batter"), (statcast_pitcher_run_value, "Pitcher")],
)
def test_run_value_returns_successful_csv(
    fetch: Callable[[int], pd.DataFrame], group: str
) -> None:
    with patch("requests.get") as get:
        get.return_value.content = b"player_id, run_value\n592450,12\n"
        result = fetch(2024)

    assert f"group={group}&" in get.call_args.args[0]
    assert result.to_dict("records") == [{"player_id": 592450, "run_value": 12}]

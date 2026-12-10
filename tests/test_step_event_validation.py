"""Regression coverage for the StepEvent constructor's action fields."""

from typing import Any

import pytest

from snagline.events import StepEvent


@pytest.mark.parametrize("field", ["action_type", "action_signature"])
@pytest.mark.parametrize("bad_value", [123, None])
def test_step_event_rejects_non_string_action_fields(
    field: str, bad_value: object
) -> None:
    kwargs: dict[str, Any] = {
        "step_id": "step-1",
        "episode_id": "episode-1",
        "timestamp": 1.0,
        "action_type": "tool_call",
        "action_signature": "signature",
    }
    kwargs[field] = bad_value

    with pytest.raises(ValueError, match=rf"^{field} must be a string$"):
        StepEvent(**kwargs)


def test_step_event_accepts_string_action_fields() -> None:
    event = StepEvent("step-1", "episode-1", 1.0, "tool_call", "signature")

    assert event.action_type == "tool_call"
    assert event.action_signature == "signature"

from dataclasses import FrozenInstanceError

import pytest

from traceflow.config import TraceFlowConfig


def test_default_configuration():
    config = TraceFlowConfig()

    assert config.enabled is True
    assert config.capture_exception_message is False
    assert config.max_events is None


def test_custom_configuration():
    config = TraceFlowConfig(
        enabled=True, capture_exception_message=True, max_events=1000
    )

    assert config.enabled is True
    assert config.capture_exception_message is True
    assert config.max_events == 1000


def test_valid_event_limits():
    assert TraceFlowConfig(max_events=2).max_events == 2
    assert TraceFlowConfig(max_events=1000).max_events == 1000
    assert TraceFlowConfig(max_events=None).max_events is None


def test_configuration_immutability():
    config = TraceFlowConfig()

    with pytest.raises(FrozenInstanceError):
        config.enabled = False


def test_zero_events_rejected():
    with pytest.raises(ValueError):
        TraceFlowConfig(max_events=0)


def test_negative_events_rejected():
    with pytest.raises(ValueError):
        TraceFlowConfig(max_events=-5)


def test_invalid_event_limit_type():
    with pytest.raises(TypeError):
        TraceFlowConfig(max_events="100")


def test_boolean_event_limit_rejected():
    with pytest.raises(TypeError):
        TraceFlowConfig(max_events=True)

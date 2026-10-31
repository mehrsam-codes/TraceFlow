from dataclasses import FrozenInstanceError

from traceflow.config import TraceFlowConfig

print("Starting TraceFlow Config Tests...")
# Test 1: Default configuration
config = TraceFlowConfig()

assert config.enabled is True
assert config.capture_exception_message is False
assert config.max_events is None

print("Test 1 passed: Default configuration")


# Test 2: Custom configuration
config = TraceFlowConfig(
    enabled=True,
    capture_exception_message=True,
    max_events=1000
)

assert config.enabled is True
assert config.capture_exception_message is True
assert config.max_events == 1000

print("Test 2 passed: Custom configuration")


# Test 3: Different event limits
config = TraceFlowConfig(max_events=2)
assert config.max_events == 2

config = TraceFlowConfig(max_events=1000)
assert config.max_events == 1000

config = TraceFlowConfig(max_events=None)
assert config.max_events is None

print("Test 3 passed: Event limits")


# Test 4: Configuration immutability
config = TraceFlowConfig()

try:
    config.enabled = False
except FrozenInstanceError:
    print("Test 4 passed: Configuration is immutable")
else:
    raise AssertionError("Configuration should be immutable!")

# Test 5: Zero events should raise ValueError
try:
    TraceFlowConfig(max_events=0)
except ValueError:
    print("Test 5 passed: Zero events rejected")
else:
    raise AssertionError("Zero events should not be allowed!")


# Test 6: Negative events should raise ValueError
try:
    TraceFlowConfig(max_events=-5)
except ValueError:
    print("Test 6 passed: Negative events rejected")
else:
    raise AssertionError("Negative events should not be allowed!")


# Test 7: Invalid type should raise TypeError
try:
    TraceFlowConfig(max_events="100")
except TypeError:
    print("Test 7 passed: Invalid type rejected")
else:
    raise AssertionError("Invalid type should not be allowed!")


# Test 8: Boolean should not be accepted
try:
    TraceFlowConfig(max_events=True)
except TypeError:
    print("Test 8 passed: Boolean rejected")
else:
    raise AssertionError("Boolean should not be allowed!")

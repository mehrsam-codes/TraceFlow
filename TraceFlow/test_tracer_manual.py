from traceflow.config import TraceFlowConfig
from traceflow.storage.memory import MemoryStorage
from traceflow.tracing.tracer import Tracer

config = TraceFlowConfig()
storage = MemoryStorage(config)
tracer = Tracer (config , storage)
# @tracer.trace 
# def calculate():
#     return 10 + 20

# result = calculate()

# print("Function result:", result)
# print("Recorded events:" , storage.get_events())
# @tracer.trace
# def divide():
#     return 10 / 0

# try:
#     divide()
# except ZeroDivisionError:
#     print("Error detected!")

# print("Recorded events:", storage.get_events())

@tracer.trace 
def int1(a):
    return "a" // 2 
try:
    int1(3)
except TypeError:
    print("Error detected!")
print("Recorded events:", storage.get_events())
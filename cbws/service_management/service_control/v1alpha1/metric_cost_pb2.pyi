from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class MetricCost(_message.Message):
    __slots__ = ("metric", "cost")
    METRIC_FIELD_NUMBER: _ClassVar[int]
    COST_FIELD_NUMBER: _ClassVar[int]
    metric: str
    cost: int
    def __init__(self, metric: _Optional[str] = ..., cost: _Optional[int] = ...) -> None: ...

class QuotaResult(_message.Message):
    __slots__ = ("metric", "granted")
    METRIC_FIELD_NUMBER: _ClassVar[int]
    GRANTED_FIELD_NUMBER: _ClassVar[int]
    metric: str
    granted: bool
    def __init__(self, metric: _Optional[str] = ..., granted: bool = ...) -> None: ...

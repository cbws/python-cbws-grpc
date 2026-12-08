from cbws.service_management.service_control.v1alpha1 import metric_cost_pb2 as _metric_cost_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MetricRule(_message.Message):
    __slots__ = ("selector", "metric_costs")
    SELECTOR_FIELD_NUMBER: _ClassVar[int]
    METRIC_COSTS_FIELD_NUMBER: _ClassVar[int]
    selector: str
    metric_costs: _containers.RepeatedCompositeFieldContainer[_metric_cost_pb2.MetricCost]
    def __init__(self, selector: _Optional[str] = ..., metric_costs: _Optional[_Iterable[_Union[_metric_cost_pb2.MetricCost, _Mapping]]] = ...) -> None: ...

class QuotaLimit(_message.Message):
    __slots__ = ("metric", "default_limit", "duration")
    METRIC_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    metric: str
    default_limit: int
    duration: _duration_pb2.Duration
    def __init__(self, metric: _Optional[str] = ..., default_limit: _Optional[int] = ..., duration: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ...) -> None: ...

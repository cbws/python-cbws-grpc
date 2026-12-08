from cbws.service_management.service_control.v1alpha1 import consumer_source_pb2 as _consumer_source_pb2
from cbws.service_management.service_control.v1alpha1 import metric_cost_pb2 as _metric_cost_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AllocateOperationRequest(_message.Message):
    __slots__ = ("service", "operation_id", "consumer_id", "metric_costs", "operation", "consumer_source", "principal")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_ID_FIELD_NUMBER: _ClassVar[int]
    CONSUMER_ID_FIELD_NUMBER: _ClassVar[int]
    METRIC_COSTS_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    CONSUMER_SOURCE_FIELD_NUMBER: _ClassVar[int]
    PRINCIPAL_FIELD_NUMBER: _ClassVar[int]
    service: str
    operation_id: str
    consumer_id: str
    metric_costs: _containers.RepeatedCompositeFieldContainer[_metric_cost_pb2.MetricCost]
    operation: str
    consumer_source: _consumer_source_pb2.ConsumerSource
    principal: str
    def __init__(self, service: _Optional[str] = ..., operation_id: _Optional[str] = ..., consumer_id: _Optional[str] = ..., metric_costs: _Optional[_Iterable[_Union[_metric_cost_pb2.MetricCost, _Mapping]]] = ..., operation: _Optional[str] = ..., consumer_source: _Optional[_Union[_consumer_source_pb2.ConsumerSource, str]] = ..., principal: _Optional[str] = ...) -> None: ...

class AllocateOperationResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[AllocateResult]
    def __init__(self, results: _Optional[_Iterable[_Union[AllocateResult, _Mapping]]] = ...) -> None: ...

class AllocateResult(_message.Message):
    __slots__ = ("metric", "granted")
    METRIC_FIELD_NUMBER: _ClassVar[int]
    GRANTED_FIELD_NUMBER: _ClassVar[int]
    metric: str
    granted: bool
    def __init__(self, metric: _Optional[str] = ..., granted: bool = ...) -> None: ...

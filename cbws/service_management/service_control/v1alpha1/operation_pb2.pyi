from cbws.service_management.service_control.v1alpha1 import consumer_source_pb2 as _consumer_source_pb2
from cbws.service_management.service_control.v1alpha1 import log_entry_pb2 as _log_entry_pb2
from cbws.service_management.service_control.v1alpha1 import metric_value_pb2 as _metric_value_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Operation(_message.Message):
    __slots__ = ("operation_id", "operation", "consumer_id", "start_time", "end_time", "labels", "metric_value_sets", "log_entries", "consumer_source", "principal")
    class LabelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    OPERATION_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    CONSUMER_ID_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    METRIC_VALUE_SETS_FIELD_NUMBER: _ClassVar[int]
    LOG_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    CONSUMER_SOURCE_FIELD_NUMBER: _ClassVar[int]
    PRINCIPAL_FIELD_NUMBER: _ClassVar[int]
    operation_id: str
    operation: str
    consumer_id: str
    start_time: _timestamp_pb2.Timestamp
    end_time: _timestamp_pb2.Timestamp
    labels: _containers.ScalarMap[str, str]
    metric_value_sets: _containers.RepeatedCompositeFieldContainer[_metric_value_pb2.MetricValueSet]
    log_entries: _containers.RepeatedCompositeFieldContainer[_log_entry_pb2.LogEntry]
    consumer_source: _consumer_source_pb2.ConsumerSource
    principal: str
    def __init__(self, operation_id: _Optional[str] = ..., operation: _Optional[str] = ..., consumer_id: _Optional[str] = ..., start_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., end_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., labels: _Optional[_Mapping[str, str]] = ..., metric_value_sets: _Optional[_Iterable[_Union[_metric_value_pb2.MetricValueSet, _Mapping]]] = ..., log_entries: _Optional[_Iterable[_Union[_log_entry_pb2.LogEntry, _Mapping]]] = ..., consumer_source: _Optional[_Union[_consumer_source_pb2.ConsumerSource, str]] = ..., principal: _Optional[str] = ...) -> None: ...

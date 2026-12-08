from cbws.logging.v1alpha1 import log_severity_pb2 as _log_severity_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import any_pb2 as _any_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LogEntry(_message.Message):
    __slots__ = ("name", "occurrence_time", "severity", "insert_id", "labels", "proto_payload", "text_payload", "struct_payload")
    class LabelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    OCCURRENCE_TIME_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    INSERT_ID_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    PROTO_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    TEXT_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    STRUCT_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    name: str
    occurrence_time: _timestamp_pb2.Timestamp
    severity: _log_severity_pb2.LogSeverity
    insert_id: str
    labels: _containers.ScalarMap[str, str]
    proto_payload: _any_pb2.Any
    text_payload: str
    struct_payload: _struct_pb2.Struct
    def __init__(self, name: _Optional[str] = ..., occurrence_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., severity: _Optional[_Union[_log_severity_pb2.LogSeverity, str]] = ..., insert_id: _Optional[str] = ..., labels: _Optional[_Mapping[str, str]] = ..., proto_payload: _Optional[_Union[_any_pb2.Any, _Mapping]] = ..., text_payload: _Optional[str] = ..., struct_payload: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

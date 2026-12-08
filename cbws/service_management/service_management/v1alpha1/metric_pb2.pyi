from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UsageKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    USAGE_KIND_UNSPECIFIED: _ClassVar[UsageKind]
    USAGE_KIND_CURRENT: _ClassVar[UsageKind]
    USAGE_KIND_DELTA: _ClassVar[UsageKind]
    USAGE_KIND_TOTAL: _ClassVar[UsageKind]
USAGE_KIND_UNSPECIFIED: UsageKind
USAGE_KIND_CURRENT: UsageKind
USAGE_KIND_DELTA: UsageKind
USAGE_KIND_TOTAL: UsageKind

class Metric(_message.Message):
    __slots__ = ("name", "metric_id", "display_name", "kind", "monitored_resource_types", "unit")
    NAME_FIELD_NUMBER: _ClassVar[int]
    METRIC_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    MONITORED_RESOURCE_TYPES_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    name: str
    metric_id: str
    display_name: str
    kind: UsageKind
    monitored_resource_types: _containers.RepeatedScalarFieldContainer[str]
    unit: str
    def __init__(self, name: _Optional[str] = ..., metric_id: _Optional[str] = ..., display_name: _Optional[str] = ..., kind: _Optional[_Union[UsageKind, str]] = ..., monitored_resource_types: _Optional[_Iterable[str]] = ..., unit: _Optional[str] = ...) -> None: ...

from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MonitoredResourceDescriptor(_message.Message):
    __slots__ = ("type", "display_name", "description", "labels")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    type: str
    display_name: str
    description: str
    labels: _containers.RepeatedCompositeFieldContainer[LabelDescriptor]
    def __init__(self, type: _Optional[str] = ..., display_name: _Optional[str] = ..., description: _Optional[str] = ..., labels: _Optional[_Iterable[_Union[LabelDescriptor, _Mapping]]] = ...) -> None: ...

class LabelDescriptor(_message.Message):
    __slots__ = ("key", "value_type", "description")
    class ValueType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VALUE_TYPE_UNSPECIFIED: _ClassVar[LabelDescriptor.ValueType]
        VALUE_TYPE_STRING: _ClassVar[LabelDescriptor.ValueType]
        VALUE_TYPE_BOOL: _ClassVar[LabelDescriptor.ValueType]
        VALUE_TYPE_INT64: _ClassVar[LabelDescriptor.ValueType]
    VALUE_TYPE_UNSPECIFIED: LabelDescriptor.ValueType
    VALUE_TYPE_STRING: LabelDescriptor.ValueType
    VALUE_TYPE_BOOL: LabelDescriptor.ValueType
    VALUE_TYPE_INT64: LabelDescriptor.ValueType
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_TYPE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    key: str
    value_type: LabelDescriptor.ValueType
    description: str
    def __init__(self, key: _Optional[str] = ..., value_type: _Optional[_Union[LabelDescriptor.ValueType, str]] = ..., description: _Optional[str] = ...) -> None: ...

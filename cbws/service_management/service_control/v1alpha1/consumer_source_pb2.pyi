from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class ConsumerSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONSUMER_SOURCE_UNSPECIFIED: _ClassVar[ConsumerSource]
    CONSUMER_SOURCE_RESOURCE: _ClassVar[ConsumerSource]
    CONSUMER_SOURCE_CLIENT: _ClassVar[ConsumerSource]
CONSUMER_SOURCE_UNSPECIFIED: ConsumerSource
CONSUMER_SOURCE_RESOURCE: ConsumerSource
CONSUMER_SOURCE_CLIENT: ConsumerSource

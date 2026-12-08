from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from typing import ClassVar as _ClassVar

DESCRIPTOR: _descriptor.FileDescriptor

class Sanitisation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SANITISATION_KEEP_UNSPECIFIED: _ClassVar[Sanitisation]
    SANITISATION_REDACT: _ClassVar[Sanitisation]
    SANITISATION_HASH: _ClassVar[Sanitisation]
    SANITISATION_DROP: _ClassVar[Sanitisation]
SANITISATION_KEEP_UNSPECIFIED: Sanitisation
SANITISATION_REDACT: Sanitisation
SANITISATION_HASH: Sanitisation
SANITISATION_DROP: Sanitisation
SANITISATION_FIELD_NUMBER: _ClassVar[int]
sanitisation: _descriptor.FieldDescriptor
DEFAULT_SANITISATION_FIELD_NUMBER: _ClassVar[int]
default_sanitisation: _descriptor.FieldDescriptor
REPORT_REQUEST_RESPONSE_FIELD_NUMBER: _ClassVar[int]
report_request_response: _descriptor.FieldDescriptor

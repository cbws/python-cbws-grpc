from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CheckError(_message.Message):
    __slots__ = ("code", "detail")
    class Code(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        CODE_UNSPECIFIED: _ClassVar[CheckError.Code]
        CODE_PERMISSION_DENIED: _ClassVar[CheckError.Code]
        CODE_RESOURCE_EXHAUSTED: _ClassVar[CheckError.Code]
        CODE_SERVICE_NOT_ACTIVATED: _ClassVar[CheckError.Code]
    CODE_UNSPECIFIED: CheckError.Code
    CODE_PERMISSION_DENIED: CheckError.Code
    CODE_RESOURCE_EXHAUSTED: CheckError.Code
    CODE_SERVICE_NOT_ACTIVATED: CheckError.Code
    CODE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    code: CheckError.Code
    detail: str
    def __init__(self, code: _Optional[_Union[CheckError.Code, str]] = ..., detail: _Optional[str] = ...) -> None: ...

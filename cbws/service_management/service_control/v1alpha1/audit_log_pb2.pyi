from google.protobuf import any_pb2 as _any_pb2
from google.rpc import status_pb2 as _status_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AuditLog(_message.Message):
    __slots__ = ("status", "authorization_info", "request", "response")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATION_INFO_FIELD_NUMBER: _ClassVar[int]
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    status: _status_pb2.Status
    authorization_info: _containers.RepeatedCompositeFieldContainer[AuthorizationInfo]
    request: _any_pb2.Any
    response: _any_pb2.Any
    def __init__(self, status: _Optional[_Union[_status_pb2.Status, _Mapping]] = ..., authorization_info: _Optional[_Iterable[_Union[AuthorizationInfo, _Mapping]]] = ..., request: _Optional[_Union[_any_pb2.Any, _Mapping]] = ..., response: _Optional[_Union[_any_pb2.Any, _Mapping]] = ...) -> None: ...

class AuthorizationInfo(_message.Message):
    __slots__ = ("resource", "permission", "granted")
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    PERMISSION_FIELD_NUMBER: _ClassVar[int]
    GRANTED_FIELD_NUMBER: _ClassVar[int]
    resource: str
    permission: str
    granted: bool
    def __init__(self, resource: _Optional[str] = ..., permission: _Optional[str] = ..., granted: bool = ...) -> None: ...

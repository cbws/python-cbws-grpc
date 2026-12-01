from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class WorkloadIdentityPool(_message.Message):
    __slots__ = ("name", "display_name", "state", "create_time", "update_time", "delete_time")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATE_UNSPECIFIED: _ClassVar[WorkloadIdentityPool.State]
        STATE_ACTIVE: _ClassVar[WorkloadIdentityPool.State]
        STATE_DELETED: _ClassVar[WorkloadIdentityPool.State]
    STATE_UNSPECIFIED: WorkloadIdentityPool.State
    STATE_ACTIVE: WorkloadIdentityPool.State
    STATE_DELETED: WorkloadIdentityPool.State
    NAME_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CREATE_TIME_FIELD_NUMBER: _ClassVar[int]
    UPDATE_TIME_FIELD_NUMBER: _ClassVar[int]
    DELETE_TIME_FIELD_NUMBER: _ClassVar[int]
    name: str
    display_name: str
    state: WorkloadIdentityPool.State
    create_time: _timestamp_pb2.Timestamp
    update_time: _timestamp_pb2.Timestamp
    delete_time: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., display_name: _Optional[str] = ..., state: _Optional[_Union[WorkloadIdentityPool.State, str]] = ..., create_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., update_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., delete_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class WorkloadIdentityProvider(_message.Message):
    __slots__ = ("name", "issuer_uri", "allowed_audiences", "attribute_mapping", "attribute_condition", "jwks_json", "state", "create_time", "update_time", "delete_time")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATE_UNSPECIFIED: _ClassVar[WorkloadIdentityProvider.State]
        STATE_ACTIVE: _ClassVar[WorkloadIdentityProvider.State]
        STATE_DELETED: _ClassVar[WorkloadIdentityProvider.State]
    STATE_UNSPECIFIED: WorkloadIdentityProvider.State
    STATE_ACTIVE: WorkloadIdentityProvider.State
    STATE_DELETED: WorkloadIdentityProvider.State
    NAME_FIELD_NUMBER: _ClassVar[int]
    ISSUER_URI_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_AUDIENCES_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTE_MAPPING_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTE_CONDITION_FIELD_NUMBER: _ClassVar[int]
    JWKS_JSON_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CREATE_TIME_FIELD_NUMBER: _ClassVar[int]
    UPDATE_TIME_FIELD_NUMBER: _ClassVar[int]
    DELETE_TIME_FIELD_NUMBER: _ClassVar[int]
    name: str
    issuer_uri: str
    allowed_audiences: _containers.RepeatedScalarFieldContainer[str]
    attribute_mapping: AttributeMapping
    attribute_condition: str
    jwks_json: str
    state: WorkloadIdentityProvider.State
    create_time: _timestamp_pb2.Timestamp
    update_time: _timestamp_pb2.Timestamp
    delete_time: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., issuer_uri: _Optional[str] = ..., allowed_audiences: _Optional[_Iterable[str]] = ..., attribute_mapping: _Optional[_Union[AttributeMapping, _Mapping]] = ..., attribute_condition: _Optional[str] = ..., jwks_json: _Optional[str] = ..., state: _Optional[_Union[WorkloadIdentityProvider.State, str]] = ..., create_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., update_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., delete_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class AttributeMapping(_message.Message):
    __slots__ = ("subject", "display_name", "groups", "attributes")
    class AttributesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    subject: str
    display_name: str
    groups: str
    attributes: _containers.ScalarMap[str, str]
    def __init__(self, subject: _Optional[str] = ..., display_name: _Optional[str] = ..., groups: _Optional[str] = ..., attributes: _Optional[_Mapping[str, str]] = ...) -> None: ...

from cbws.iam.options.v1alpha1 import options_pb2 as _options_pb2
from cbws.iam.policy.v1alpha1 import policy_pb2 as _policy_pb2
from cbws.iam.policy.v1alpha1 import request_response_pb2 as _request_response_pb2
from cbws.iam.v1alpha1 import service_account_pb2 as _service_account_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import client_pb2 as _client_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf import empty_pb2 as _empty_pb2
from google.protobuf import field_mask_pb2 as _field_mask_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListServiceAccountsRequest(_message.Message):
    __slots__ = ("parent",)
    PARENT_FIELD_NUMBER: _ClassVar[int]
    parent: str
    def __init__(self, parent: _Optional[str] = ...) -> None: ...

class ListServiceAccountsResponse(_message.Message):
    __slots__ = ("accounts",)
    ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    accounts: _containers.RepeatedCompositeFieldContainer[_service_account_pb2.ServiceAccount]
    def __init__(self, accounts: _Optional[_Iterable[_Union[_service_account_pb2.ServiceAccount, _Mapping]]] = ...) -> None: ...

class GetServiceAccountRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateServiceAccountRequest(_message.Message):
    __slots__ = ("parent", "account_id", "service_account")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    parent: str
    account_id: str
    service_account: _service_account_pb2.ServiceAccount
    def __init__(self, parent: _Optional[str] = ..., account_id: _Optional[str] = ..., service_account: _Optional[_Union[_service_account_pb2.ServiceAccount, _Mapping]] = ...) -> None: ...

class UpdateServiceAccountRequest(_message.Message):
    __slots__ = ("service_account", "update_mask")
    SERVICE_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    service_account: _service_account_pb2.ServiceAccount
    update_mask: _field_mask_pb2.FieldMask
    def __init__(self, service_account: _Optional[_Union[_service_account_pb2.ServiceAccount, _Mapping]] = ..., update_mask: _Optional[_Union[_field_mask_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class DeleteServiceAccountRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class ListServiceAccountKeysRequest(_message.Message):
    __slots__ = ("parent", "key_types")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    KEY_TYPES_FIELD_NUMBER: _ClassVar[int]
    parent: str
    key_types: _containers.RepeatedScalarFieldContainer[_service_account_pb2.ServiceAccountKeyType]
    def __init__(self, parent: _Optional[str] = ..., key_types: _Optional[_Iterable[_Union[_service_account_pb2.ServiceAccountKeyType, str]]] = ...) -> None: ...

class ListServiceAccountKeysResponse(_message.Message):
    __slots__ = ("keys",)
    KEYS_FIELD_NUMBER: _ClassVar[int]
    keys: _containers.RepeatedCompositeFieldContainer[_service_account_pb2.ServiceAccountKey]
    def __init__(self, keys: _Optional[_Iterable[_Union[_service_account_pb2.ServiceAccountKey, _Mapping]]] = ...) -> None: ...

class GetServiceAccountKeyRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateServiceAccountKeyRequest(_message.Message):
    __slots__ = ("parent", "private_key_type", "key_algorithm")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_KEY_TYPE_FIELD_NUMBER: _ClassVar[int]
    KEY_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    parent: str
    private_key_type: _service_account_pb2.ServiceAccountPrivateKeyType
    key_algorithm: _service_account_pb2.ServiceAccountKeyAlgorithm
    def __init__(self, parent: _Optional[str] = ..., private_key_type: _Optional[_Union[_service_account_pb2.ServiceAccountPrivateKeyType, str]] = ..., key_algorithm: _Optional[_Union[_service_account_pb2.ServiceAccountKeyAlgorithm, str]] = ...) -> None: ...

class DeleteServiceAccountKeyRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class GenerateAccessTokenRequest(_message.Message):
    __slots__ = ("name", "scope", "lifetime")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    LIFETIME_FIELD_NUMBER: _ClassVar[int]
    name: str
    scope: _containers.RepeatedScalarFieldContainer[str]
    lifetime: _duration_pb2.Duration
    def __init__(self, name: _Optional[str] = ..., scope: _Optional[_Iterable[str]] = ..., lifetime: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ...) -> None: ...

class GenerateAccessTokenResponse(_message.Message):
    __slots__ = ("access_token", "expire_time", "token_id")
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRE_TIME_FIELD_NUMBER: _ClassVar[int]
    TOKEN_ID_FIELD_NUMBER: _ClassVar[int]
    access_token: str
    expire_time: _timestamp_pb2.Timestamp
    token_id: str
    def __init__(self, access_token: _Optional[str] = ..., expire_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., token_id: _Optional[str] = ...) -> None: ...

class GenerateIdTokenRequest(_message.Message):
    __slots__ = ("name", "delegates", "audience", "include_email")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DELEGATES_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    name: str
    delegates: _containers.RepeatedScalarFieldContainer[str]
    audience: str
    include_email: bool
    def __init__(self, name: _Optional[str] = ..., delegates: _Optional[_Iterable[str]] = ..., audience: _Optional[str] = ..., include_email: bool = ...) -> None: ...

class GenerateIdTokenResponse(_message.Message):
    __slots__ = ("token", "expire_time", "token_id")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRE_TIME_FIELD_NUMBER: _ClassVar[int]
    TOKEN_ID_FIELD_NUMBER: _ClassVar[int]
    token: str
    expire_time: _timestamp_pb2.Timestamp
    token_id: str
    def __init__(self, token: _Optional[str] = ..., expire_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., token_id: _Optional[str] = ...) -> None: ...

class SignJwtRequest(_message.Message):
    __slots__ = ("name", "payload")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    name: str
    payload: str
    def __init__(self, name: _Optional[str] = ..., payload: _Optional[str] = ...) -> None: ...

class SignJwtResponse(_message.Message):
    __slots__ = ("key_id", "signed_jwt")
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_JWT_FIELD_NUMBER: _ClassVar[int]
    key_id: str
    signed_jwt: str
    def __init__(self, key_id: _Optional[str] = ..., signed_jwt: _Optional[str] = ...) -> None: ...

class SignBlobRequest(_message.Message):
    __slots__ = ("name", "payload")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    name: str
    payload: bytes
    def __init__(self, name: _Optional[str] = ..., payload: _Optional[bytes] = ...) -> None: ...

class SignBlobResponse(_message.Message):
    __slots__ = ("key_id", "signed_blob")
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_BLOB_FIELD_NUMBER: _ClassVar[int]
    key_id: str
    signed_blob: bytes
    def __init__(self, key_id: _Optional[str] = ..., signed_blob: _Optional[bytes] = ...) -> None: ...

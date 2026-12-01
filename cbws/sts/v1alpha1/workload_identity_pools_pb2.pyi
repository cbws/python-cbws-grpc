from cbws.sts.v1alpha1 import workload_identity_pool_pb2 as _workload_identity_pool_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import client_pb2 as _client_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import field_mask_pb2 as _field_mask_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListWorkloadIdentityPoolsRequest(_message.Message):
    __slots__ = ("parent", "page_size", "page_token", "show_deleted")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    SHOW_DELETED_FIELD_NUMBER: _ClassVar[int]
    parent: str
    page_size: int
    page_token: str
    show_deleted: bool
    def __init__(self, parent: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., show_deleted: bool = ...) -> None: ...

class ListWorkloadIdentityPoolsResponse(_message.Message):
    __slots__ = ("workload_identity_pools", "next_page_token")
    WORKLOAD_IDENTITY_POOLS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    workload_identity_pools: _containers.RepeatedCompositeFieldContainer[_workload_identity_pool_pb2.WorkloadIdentityPool]
    next_page_token: str
    def __init__(self, workload_identity_pools: _Optional[_Iterable[_Union[_workload_identity_pool_pb2.WorkloadIdentityPool, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GetWorkloadIdentityPoolRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateWorkloadIdentityPoolRequest(_message.Message):
    __slots__ = ("parent", "workload_identity_pool", "workload_identity_pool_id")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    WORKLOAD_IDENTITY_POOL_FIELD_NUMBER: _ClassVar[int]
    WORKLOAD_IDENTITY_POOL_ID_FIELD_NUMBER: _ClassVar[int]
    parent: str
    workload_identity_pool: _workload_identity_pool_pb2.WorkloadIdentityPool
    workload_identity_pool_id: str
    def __init__(self, parent: _Optional[str] = ..., workload_identity_pool: _Optional[_Union[_workload_identity_pool_pb2.WorkloadIdentityPool, _Mapping]] = ..., workload_identity_pool_id: _Optional[str] = ...) -> None: ...

class UpdateWorkloadIdentityPoolRequest(_message.Message):
    __slots__ = ("workload_identity_pool", "update_mask")
    WORKLOAD_IDENTITY_POOL_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    workload_identity_pool: _workload_identity_pool_pb2.WorkloadIdentityPool
    update_mask: _field_mask_pb2.FieldMask
    def __init__(self, workload_identity_pool: _Optional[_Union[_workload_identity_pool_pb2.WorkloadIdentityPool, _Mapping]] = ..., update_mask: _Optional[_Union[_field_mask_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class DeleteWorkloadIdentityPoolRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class UndeleteWorkloadIdentityPoolRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class ListWorkloadIdentityProvidersRequest(_message.Message):
    __slots__ = ("parent", "page_size", "page_token", "show_deleted")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    SHOW_DELETED_FIELD_NUMBER: _ClassVar[int]
    parent: str
    page_size: int
    page_token: str
    show_deleted: bool
    def __init__(self, parent: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., show_deleted: bool = ...) -> None: ...

class ListWorkloadIdentityProvidersResponse(_message.Message):
    __slots__ = ("workload_identity_providers", "next_page_token")
    WORKLOAD_IDENTITY_PROVIDERS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    workload_identity_providers: _containers.RepeatedCompositeFieldContainer[_workload_identity_pool_pb2.WorkloadIdentityProvider]
    next_page_token: str
    def __init__(self, workload_identity_providers: _Optional[_Iterable[_Union[_workload_identity_pool_pb2.WorkloadIdentityProvider, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GetWorkloadIdentityProviderRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateWorkloadIdentityProviderRequest(_message.Message):
    __slots__ = ("parent", "workload_identity_provider", "workload_identity_provider_id")
    PARENT_FIELD_NUMBER: _ClassVar[int]
    WORKLOAD_IDENTITY_PROVIDER_FIELD_NUMBER: _ClassVar[int]
    WORKLOAD_IDENTITY_PROVIDER_ID_FIELD_NUMBER: _ClassVar[int]
    parent: str
    workload_identity_provider: _workload_identity_pool_pb2.WorkloadIdentityProvider
    workload_identity_provider_id: str
    def __init__(self, parent: _Optional[str] = ..., workload_identity_provider: _Optional[_Union[_workload_identity_pool_pb2.WorkloadIdentityProvider, _Mapping]] = ..., workload_identity_provider_id: _Optional[str] = ...) -> None: ...

class UpdateWorkloadIdentityProviderRequest(_message.Message):
    __slots__ = ("workload_identity_provider", "update_mask")
    WORKLOAD_IDENTITY_PROVIDER_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    workload_identity_provider: _workload_identity_pool_pb2.WorkloadIdentityProvider
    update_mask: _field_mask_pb2.FieldMask
    def __init__(self, workload_identity_provider: _Optional[_Union[_workload_identity_pool_pb2.WorkloadIdentityProvider, _Mapping]] = ..., update_mask: _Optional[_Union[_field_mask_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class DeleteWorkloadIdentityProviderRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class UndeleteWorkloadIdentityProviderRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

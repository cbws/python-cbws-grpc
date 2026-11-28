from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class NodePool(_message.Message):
    __slots__ = ("name", "parent", "machine_type", "node_count", "autoscaling", "state", "etag", "version", "resolved_version", "image", "node_status", "service_account")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATE_UNSPECIFIED: _ClassVar[NodePool.State]
        STATE_PROVISIONING: _ClassVar[NodePool.State]
        STATE_ACTIVE: _ClassVar[NodePool.State]
        STATE_RECONCILING: _ClassVar[NodePool.State]
        STATE_DELETING: _ClassVar[NodePool.State]
        STATE_FAILED: _ClassVar[NodePool.State]
    STATE_UNSPECIFIED: NodePool.State
    STATE_PROVISIONING: NodePool.State
    STATE_ACTIVE: NodePool.State
    STATE_RECONCILING: NodePool.State
    STATE_DELETING: NodePool.State
    STATE_FAILED: NodePool.State
    class Autoscaling(_message.Message):
        __slots__ = ("enabled", "min_node_count", "max_node_count")
        ENABLED_FIELD_NUMBER: _ClassVar[int]
        MIN_NODE_COUNT_FIELD_NUMBER: _ClassVar[int]
        MAX_NODE_COUNT_FIELD_NUMBER: _ClassVar[int]
        enabled: bool
        min_node_count: int
        max_node_count: int
        def __init__(self, enabled: bool = ..., min_node_count: _Optional[int] = ..., max_node_count: _Optional[int] = ...) -> None: ...
    class NodeStatus(_message.Message):
        __slots__ = ("total", "ready", "up_to_date", "desired", "draining", "drain_stalled")
        TOTAL_FIELD_NUMBER: _ClassVar[int]
        READY_FIELD_NUMBER: _ClassVar[int]
        UP_TO_DATE_FIELD_NUMBER: _ClassVar[int]
        DESIRED_FIELD_NUMBER: _ClassVar[int]
        DRAINING_FIELD_NUMBER: _ClassVar[int]
        DRAIN_STALLED_FIELD_NUMBER: _ClassVar[int]
        total: int
        ready: int
        up_to_date: int
        desired: int
        draining: int
        drain_stalled: int
        def __init__(self, total: _Optional[int] = ..., ready: _Optional[int] = ..., up_to_date: _Optional[int] = ..., desired: _Optional[int] = ..., draining: _Optional[int] = ..., drain_stalled: _Optional[int] = ...) -> None: ...
    class ComputeAgent(_message.Message):
        __slots__ = ("enabled", "disabled_features", "machine_logs")
        class Feature(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            FEATURE_UNSPECIFIED: _ClassVar[NodePool.ComputeAgent.Feature]
            FEATURE_EXEC: _ClassVar[NodePool.ComputeAgent.Feature]
            FEATURE_FORWARD: _ClassVar[NodePool.ComputeAgent.Feature]
        FEATURE_UNSPECIFIED: NodePool.ComputeAgent.Feature
        FEATURE_EXEC: NodePool.ComputeAgent.Feature
        FEATURE_FORWARD: NodePool.ComputeAgent.Feature
        ENABLED_FIELD_NUMBER: _ClassVar[int]
        DISABLED_FEATURES_FIELD_NUMBER: _ClassVar[int]
        MACHINE_LOGS_FIELD_NUMBER: _ClassVar[int]
        enabled: bool
        disabled_features: _containers.RepeatedScalarFieldContainer[NodePool.ComputeAgent.Feature]
        machine_logs: bool
        def __init__(self, enabled: bool = ..., disabled_features: _Optional[_Iterable[_Union[NodePool.ComputeAgent.Feature, str]]] = ..., machine_logs: bool = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARENT_FIELD_NUMBER: _ClassVar[int]
    MACHINE_TYPE_FIELD_NUMBER: _ClassVar[int]
    NODE_COUNT_FIELD_NUMBER: _ClassVar[int]
    AUTOSCALING_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ETAG_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_VERSION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    NODE_STATUS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    name: str
    parent: str
    machine_type: str
    node_count: int
    autoscaling: NodePool.Autoscaling
    state: NodePool.State
    etag: str
    version: str
    resolved_version: str
    image: str
    node_status: NodePool.NodeStatus
    service_account: str
    def __init__(self, name: _Optional[str] = ..., parent: _Optional[str] = ..., machine_type: _Optional[str] = ..., node_count: _Optional[int] = ..., autoscaling: _Optional[_Union[NodePool.Autoscaling, _Mapping]] = ..., state: _Optional[_Union[NodePool.State, str]] = ..., etag: _Optional[str] = ..., version: _Optional[str] = ..., resolved_version: _Optional[str] = ..., image: _Optional[str] = ..., node_status: _Optional[_Union[NodePool.NodeStatus, _Mapping]] = ..., service_account: _Optional[str] = ...) -> None: ...

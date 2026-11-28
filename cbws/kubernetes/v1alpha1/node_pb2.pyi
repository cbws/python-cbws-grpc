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

class Node(_message.Message):
    __slots__ = ("name", "parent", "zone", "version", "state", "machine", "create_time", "node_status", "scheduling", "drain")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATE_UNSPECIFIED: _ClassVar[Node.State]
        STATE_PROVISIONING: _ClassVar[Node.State]
        STATE_ACTIVE: _ClassVar[Node.State]
        STATE_RECONCILING: _ClassVar[Node.State]
        STATE_DELETING: _ClassVar[Node.State]
        STATE_FAILED: _ClassVar[Node.State]
        STATE_STAGING: _ClassVar[Node.State]
    STATE_UNSPECIFIED: Node.State
    STATE_PROVISIONING: Node.State
    STATE_ACTIVE: Node.State
    STATE_RECONCILING: Node.State
    STATE_DELETING: Node.State
    STATE_FAILED: Node.State
    STATE_STAGING: Node.State
    class NodeStatus(_message.Message):
        __slots__ = ("ready", "message", "kubelet_version", "conditions")
        READY_FIELD_NUMBER: _ClassVar[int]
        MESSAGE_FIELD_NUMBER: _ClassVar[int]
        KUBELET_VERSION_FIELD_NUMBER: _ClassVar[int]
        CONDITIONS_FIELD_NUMBER: _ClassVar[int]
        ready: bool
        message: str
        kubelet_version: str
        conditions: _containers.RepeatedCompositeFieldContainer[Node.Condition]
        def __init__(self, ready: bool = ..., message: _Optional[str] = ..., kubelet_version: _Optional[str] = ..., conditions: _Optional[_Iterable[_Union[Node.Condition, _Mapping]]] = ...) -> None: ...
    class Condition(_message.Message):
        __slots__ = ("type", "status", "reason", "message", "last_transition_time")
        class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            STATUS_UNSPECIFIED: _ClassVar[Node.Condition.Status]
            STATUS_TRUE: _ClassVar[Node.Condition.Status]
            STATUS_FALSE: _ClassVar[Node.Condition.Status]
            STATUS_UNKNOWN: _ClassVar[Node.Condition.Status]
        STATUS_UNSPECIFIED: Node.Condition.Status
        STATUS_TRUE: Node.Condition.Status
        STATUS_FALSE: Node.Condition.Status
        STATUS_UNKNOWN: Node.Condition.Status
        TYPE_FIELD_NUMBER: _ClassVar[int]
        STATUS_FIELD_NUMBER: _ClassVar[int]
        REASON_FIELD_NUMBER: _ClassVar[int]
        MESSAGE_FIELD_NUMBER: _ClassVar[int]
        LAST_TRANSITION_TIME_FIELD_NUMBER: _ClassVar[int]
        type: str
        status: Node.Condition.Status
        reason: str
        message: str
        last_transition_time: _timestamp_pb2.Timestamp
        def __init__(self, type: _Optional[str] = ..., status: _Optional[_Union[Node.Condition.Status, str]] = ..., reason: _Optional[str] = ..., message: _Optional[str] = ..., last_transition_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    class NodeScheduling(_message.Message):
        __slots__ = ("unschedulable", "taints", "labels", "capacity", "allocatable", "scale_down_candidate_time")
        class LabelsEntry(_message.Message):
            __slots__ = ("key", "value")
            KEY_FIELD_NUMBER: _ClassVar[int]
            VALUE_FIELD_NUMBER: _ClassVar[int]
            key: str
            value: str
            def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
        class CapacityEntry(_message.Message):
            __slots__ = ("key", "value")
            KEY_FIELD_NUMBER: _ClassVar[int]
            VALUE_FIELD_NUMBER: _ClassVar[int]
            key: str
            value: str
            def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
        class AllocatableEntry(_message.Message):
            __slots__ = ("key", "value")
            KEY_FIELD_NUMBER: _ClassVar[int]
            VALUE_FIELD_NUMBER: _ClassVar[int]
            key: str
            value: str
            def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
        UNSCHEDULABLE_FIELD_NUMBER: _ClassVar[int]
        TAINTS_FIELD_NUMBER: _ClassVar[int]
        LABELS_FIELD_NUMBER: _ClassVar[int]
        CAPACITY_FIELD_NUMBER: _ClassVar[int]
        ALLOCATABLE_FIELD_NUMBER: _ClassVar[int]
        SCALE_DOWN_CANDIDATE_TIME_FIELD_NUMBER: _ClassVar[int]
        unschedulable: bool
        taints: _containers.RepeatedCompositeFieldContainer[Node.Taint]
        labels: _containers.ScalarMap[str, str]
        capacity: _containers.ScalarMap[str, str]
        allocatable: _containers.ScalarMap[str, str]
        scale_down_candidate_time: _timestamp_pb2.Timestamp
        def __init__(self, unschedulable: bool = ..., taints: _Optional[_Iterable[_Union[Node.Taint, _Mapping]]] = ..., labels: _Optional[_Mapping[str, str]] = ..., capacity: _Optional[_Mapping[str, str]] = ..., allocatable: _Optional[_Mapping[str, str]] = ..., scale_down_candidate_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    class Taint(_message.Message):
        __slots__ = ("key", "value", "effect")
        class Effect(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            EFFECT_UNSPECIFIED: _ClassVar[Node.Taint.Effect]
            EFFECT_NO_SCHEDULE: _ClassVar[Node.Taint.Effect]
            EFFECT_PREFER_NO_SCHEDULE: _ClassVar[Node.Taint.Effect]
            EFFECT_NO_EXECUTE: _ClassVar[Node.Taint.Effect]
        EFFECT_UNSPECIFIED: Node.Taint.Effect
        EFFECT_NO_SCHEDULE: Node.Taint.Effect
        EFFECT_PREFER_NO_SCHEDULE: Node.Taint.Effect
        EFFECT_NO_EXECUTE: Node.Taint.Effect
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        EFFECT_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        effect: Node.Taint.Effect
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ..., effect: _Optional[_Union[Node.Taint.Effect, str]] = ...) -> None: ...
    class NodeDrain(_message.Message):
        __slots__ = ("phase", "start_time", "blockers", "stalled", "message")
        class Phase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            PHASE_UNSPECIFIED: _ClassVar[Node.NodeDrain.Phase]
            PHASE_DRAINING: _ClassVar[Node.NodeDrain.Phase]
            PHASE_WAITING_FOR_VOLUME_DETACH: _ClassVar[Node.NodeDrain.Phase]
        PHASE_UNSPECIFIED: Node.NodeDrain.Phase
        PHASE_DRAINING: Node.NodeDrain.Phase
        PHASE_WAITING_FOR_VOLUME_DETACH: Node.NodeDrain.Phase
        class Blocker(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            BLOCKER_UNSPECIFIED: _ClassVar[Node.NodeDrain.Blocker]
            BLOCKER_POD_DISRUPTION_BUDGET: _ClassVar[Node.NodeDrain.Blocker]
            BLOCKER_POD_NOT_TERMINATING: _ClassVar[Node.NodeDrain.Blocker]
            BLOCKER_EVICTION_FAILED: _ClassVar[Node.NodeDrain.Blocker]
            BLOCKER_POD_NOT_COMPLETED: _ClassVar[Node.NodeDrain.Blocker]
        BLOCKER_UNSPECIFIED: Node.NodeDrain.Blocker
        BLOCKER_POD_DISRUPTION_BUDGET: Node.NodeDrain.Blocker
        BLOCKER_POD_NOT_TERMINATING: Node.NodeDrain.Blocker
        BLOCKER_EVICTION_FAILED: Node.NodeDrain.Blocker
        BLOCKER_POD_NOT_COMPLETED: Node.NodeDrain.Blocker
        PHASE_FIELD_NUMBER: _ClassVar[int]
        START_TIME_FIELD_NUMBER: _ClassVar[int]
        BLOCKERS_FIELD_NUMBER: _ClassVar[int]
        STALLED_FIELD_NUMBER: _ClassVar[int]
        MESSAGE_FIELD_NUMBER: _ClassVar[int]
        phase: Node.NodeDrain.Phase
        start_time: _timestamp_pb2.Timestamp
        blockers: _containers.RepeatedScalarFieldContainer[Node.NodeDrain.Blocker]
        stalled: bool
        message: str
        def __init__(self, phase: _Optional[_Union[Node.NodeDrain.Phase, str]] = ..., start_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., blockers: _Optional[_Iterable[_Union[Node.NodeDrain.Blocker, str]]] = ..., stalled: bool = ..., message: _Optional[str] = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARENT_FIELD_NUMBER: _ClassVar[int]
    ZONE_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    MACHINE_FIELD_NUMBER: _ClassVar[int]
    CREATE_TIME_FIELD_NUMBER: _ClassVar[int]
    NODE_STATUS_FIELD_NUMBER: _ClassVar[int]
    SCHEDULING_FIELD_NUMBER: _ClassVar[int]
    DRAIN_FIELD_NUMBER: _ClassVar[int]
    name: str
    parent: str
    zone: str
    version: str
    state: Node.State
    machine: str
    create_time: _timestamp_pb2.Timestamp
    node_status: Node.NodeStatus
    scheduling: Node.NodeScheduling
    drain: Node.NodeDrain
    def __init__(self, name: _Optional[str] = ..., parent: _Optional[str] = ..., zone: _Optional[str] = ..., version: _Optional[str] = ..., state: _Optional[_Union[Node.State, str]] = ..., machine: _Optional[str] = ..., create_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., node_status: _Optional[_Union[Node.NodeStatus, _Mapping]] = ..., scheduling: _Optional[_Union[Node.NodeScheduling, _Mapping]] = ..., drain: _Optional[_Union[Node.NodeDrain, _Mapping]] = ...) -> None: ...

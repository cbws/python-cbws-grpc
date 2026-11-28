from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Cluster(_message.Message):
    __slots__ = ("name", "parent", "endpoint", "private_endpoint", "version", "etag", "certificate_authority", "state", "control_plane", "control_plane_logging", "access")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATE_UNSPECIFIED: _ClassVar[Cluster.State]
        STATE_PROVISIONING: _ClassVar[Cluster.State]
        STATE_ACTIVE: _ClassVar[Cluster.State]
        STATE_RECONCILING: _ClassVar[Cluster.State]
        STATE_DELETING: _ClassVar[Cluster.State]
        STATE_FAILED: _ClassVar[Cluster.State]
    STATE_UNSPECIFIED: Cluster.State
    STATE_PROVISIONING: Cluster.State
    STATE_ACTIVE: Cluster.State
    STATE_RECONCILING: Cluster.State
    STATE_DELETING: Cluster.State
    STATE_FAILED: Cluster.State
    class ControlPlane(_message.Message):
        __slots__ = ("cluster_autoscaler",)
        class ClusterAutoscaler(_message.Message):
            __slots__ = ("scale_down_unneeded_time", "scale_down_delay_after_add", "scale_down_utilization_threshold", "expander", "max_graceful_termination", "scale_down_delay_after_delete", "scale_down_delay_after_failure", "scale_down_unready_time", "skip_nodes_with_local_storage", "skip_nodes_with_system_pods", "ignore_daemonsets_utilization", "max_node_provision_time", "new_pod_scale_up_delay")
            class Expander(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
                __slots__ = ()
                EXPANDER_UNSPECIFIED: _ClassVar[Cluster.ControlPlane.ClusterAutoscaler.Expander]
                EXPANDER_RANDOM: _ClassVar[Cluster.ControlPlane.ClusterAutoscaler.Expander]
                EXPANDER_LEAST_WASTE: _ClassVar[Cluster.ControlPlane.ClusterAutoscaler.Expander]
                EXPANDER_MOST_PODS: _ClassVar[Cluster.ControlPlane.ClusterAutoscaler.Expander]
                EXPANDER_PRIORITY: _ClassVar[Cluster.ControlPlane.ClusterAutoscaler.Expander]
            EXPANDER_UNSPECIFIED: Cluster.ControlPlane.ClusterAutoscaler.Expander
            EXPANDER_RANDOM: Cluster.ControlPlane.ClusterAutoscaler.Expander
            EXPANDER_LEAST_WASTE: Cluster.ControlPlane.ClusterAutoscaler.Expander
            EXPANDER_MOST_PODS: Cluster.ControlPlane.ClusterAutoscaler.Expander
            EXPANDER_PRIORITY: Cluster.ControlPlane.ClusterAutoscaler.Expander
            SCALE_DOWN_UNNEEDED_TIME_FIELD_NUMBER: _ClassVar[int]
            SCALE_DOWN_DELAY_AFTER_ADD_FIELD_NUMBER: _ClassVar[int]
            SCALE_DOWN_UTILIZATION_THRESHOLD_FIELD_NUMBER: _ClassVar[int]
            EXPANDER_FIELD_NUMBER: _ClassVar[int]
            MAX_GRACEFUL_TERMINATION_FIELD_NUMBER: _ClassVar[int]
            SCALE_DOWN_DELAY_AFTER_DELETE_FIELD_NUMBER: _ClassVar[int]
            SCALE_DOWN_DELAY_AFTER_FAILURE_FIELD_NUMBER: _ClassVar[int]
            SCALE_DOWN_UNREADY_TIME_FIELD_NUMBER: _ClassVar[int]
            SKIP_NODES_WITH_LOCAL_STORAGE_FIELD_NUMBER: _ClassVar[int]
            SKIP_NODES_WITH_SYSTEM_PODS_FIELD_NUMBER: _ClassVar[int]
            IGNORE_DAEMONSETS_UTILIZATION_FIELD_NUMBER: _ClassVar[int]
            MAX_NODE_PROVISION_TIME_FIELD_NUMBER: _ClassVar[int]
            NEW_POD_SCALE_UP_DELAY_FIELD_NUMBER: _ClassVar[int]
            scale_down_unneeded_time: _duration_pb2.Duration
            scale_down_delay_after_add: _duration_pb2.Duration
            scale_down_utilization_threshold: float
            expander: Cluster.ControlPlane.ClusterAutoscaler.Expander
            max_graceful_termination: _duration_pb2.Duration
            scale_down_delay_after_delete: _duration_pb2.Duration
            scale_down_delay_after_failure: _duration_pb2.Duration
            scale_down_unready_time: _duration_pb2.Duration
            skip_nodes_with_local_storage: bool
            skip_nodes_with_system_pods: bool
            ignore_daemonsets_utilization: bool
            max_node_provision_time: _duration_pb2.Duration
            new_pod_scale_up_delay: _duration_pb2.Duration
            def __init__(self, scale_down_unneeded_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., scale_down_delay_after_add: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., scale_down_utilization_threshold: _Optional[float] = ..., expander: _Optional[_Union[Cluster.ControlPlane.ClusterAutoscaler.Expander, str]] = ..., max_graceful_termination: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., scale_down_delay_after_delete: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., scale_down_delay_after_failure: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., scale_down_unready_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., skip_nodes_with_local_storage: bool = ..., skip_nodes_with_system_pods: bool = ..., ignore_daemonsets_utilization: bool = ..., max_node_provision_time: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ..., new_pod_scale_up_delay: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ...) -> None: ...
        CLUSTER_AUTOSCALER_FIELD_NUMBER: _ClassVar[int]
        cluster_autoscaler: Cluster.ControlPlane.ClusterAutoscaler
        def __init__(self, cluster_autoscaler: _Optional[_Union[Cluster.ControlPlane.ClusterAutoscaler, _Mapping]] = ...) -> None: ...
    class ControlPlaneLogging(_message.Message):
        __slots__ = ("components",)
        class Component(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            COMPONENT_UNSPECIFIED: _ClassVar[Cluster.ControlPlaneLogging.Component]
            COMPONENT_KUBE_APISERVER: _ClassVar[Cluster.ControlPlaneLogging.Component]
            COMPONENT_KUBE_CONTROLLER_MANAGER: _ClassVar[Cluster.ControlPlaneLogging.Component]
            COMPONENT_KUBE_SCHEDULER: _ClassVar[Cluster.ControlPlaneLogging.Component]
            COMPONENT_CLUSTER_AUTOSCALER: _ClassVar[Cluster.ControlPlaneLogging.Component]
            COMPONENT_KONNECTIVITY_SERVER: _ClassVar[Cluster.ControlPlaneLogging.Component]
        COMPONENT_UNSPECIFIED: Cluster.ControlPlaneLogging.Component
        COMPONENT_KUBE_APISERVER: Cluster.ControlPlaneLogging.Component
        COMPONENT_KUBE_CONTROLLER_MANAGER: Cluster.ControlPlaneLogging.Component
        COMPONENT_KUBE_SCHEDULER: Cluster.ControlPlaneLogging.Component
        COMPONENT_CLUSTER_AUTOSCALER: Cluster.ControlPlaneLogging.Component
        COMPONENT_KONNECTIVITY_SERVER: Cluster.ControlPlaneLogging.Component
        COMPONENTS_FIELD_NUMBER: _ClassVar[int]
        components: _containers.RepeatedScalarFieldContainer[Cluster.ControlPlaneLogging.Component]
        def __init__(self, components: _Optional[_Iterable[_Union[Cluster.ControlPlaneLogging.Component, str]]] = ...) -> None: ...
    class Access(_message.Message):
        __slots__ = ("authentication", "role_bindings", "iam_authorization", "public_endpoint", "cbws_access")
        AUTHENTICATION_FIELD_NUMBER: _ClassVar[int]
        ROLE_BINDINGS_FIELD_NUMBER: _ClassVar[int]
        IAM_AUTHORIZATION_FIELD_NUMBER: _ClassVar[int]
        PUBLIC_ENDPOINT_FIELD_NUMBER: _ClassVar[int]
        CBWS_ACCESS_FIELD_NUMBER: _ClassVar[int]
        authentication: bool
        role_bindings: bool
        iam_authorization: bool
        public_endpoint: bool
        cbws_access: bool
        def __init__(self, authentication: bool = ..., role_bindings: bool = ..., iam_authorization: bool = ..., public_endpoint: bool = ..., cbws_access: bool = ...) -> None: ...
    class CertificateAuthority(_message.Message):
        __slots__ = ("pem",)
        PEM_FIELD_NUMBER: _ClassVar[int]
        pem: _containers.RepeatedScalarFieldContainer[bytes]
        def __init__(self, pem: _Optional[_Iterable[bytes]] = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARENT_FIELD_NUMBER: _ClassVar[int]
    ENDPOINT_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_ENDPOINT_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    ETAG_FIELD_NUMBER: _ClassVar[int]
    CERTIFICATE_AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CONTROL_PLANE_FIELD_NUMBER: _ClassVar[int]
    CONTROL_PLANE_LOGGING_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    name: str
    parent: str
    endpoint: str
    private_endpoint: str
    version: str
    etag: str
    certificate_authority: Cluster.CertificateAuthority
    state: Cluster.State
    control_plane: Cluster.ControlPlane
    control_plane_logging: Cluster.ControlPlaneLogging
    access: Cluster.Access
    def __init__(self, name: _Optional[str] = ..., parent: _Optional[str] = ..., endpoint: _Optional[str] = ..., private_endpoint: _Optional[str] = ..., version: _Optional[str] = ..., etag: _Optional[str] = ..., certificate_authority: _Optional[_Union[Cluster.CertificateAuthority, _Mapping]] = ..., state: _Optional[_Union[Cluster.State, str]] = ..., control_plane: _Optional[_Union[Cluster.ControlPlane, _Mapping]] = ..., control_plane_logging: _Optional[_Union[Cluster.ControlPlaneLogging, _Mapping]] = ..., access: _Optional[_Union[Cluster.Access, _Mapping]] = ...) -> None: ...

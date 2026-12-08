from cbws.service_management.service_management.v1alpha1 import billing_pb2 as _billing_pb2
from cbws.service_management.service_management.v1alpha1 import metric_pb2 as _metric_pb2
from cbws.service_management.service_management.v1alpha1 import monitored_resource_pb2 as _monitored_resource_pb2
from cbws.service_management.service_management.v1alpha1 import quota_pb2 as _quota_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ServiceConfig(_message.Message):
    __slots__ = ("name", "create_time", "service_agent_role", "service_agent_domain_label", "dependencies", "metrics", "metric_rules", "quota_limits", "monitored_resources", "billing")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CREATE_TIME_FIELD_NUMBER: _ClassVar[int]
    SERVICE_AGENT_ROLE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_AGENT_DOMAIN_LABEL_FIELD_NUMBER: _ClassVar[int]
    DEPENDENCIES_FIELD_NUMBER: _ClassVar[int]
    METRICS_FIELD_NUMBER: _ClassVar[int]
    METRIC_RULES_FIELD_NUMBER: _ClassVar[int]
    QUOTA_LIMITS_FIELD_NUMBER: _ClassVar[int]
    MONITORED_RESOURCES_FIELD_NUMBER: _ClassVar[int]
    BILLING_FIELD_NUMBER: _ClassVar[int]
    name: str
    create_time: _timestamp_pb2.Timestamp
    service_agent_role: str
    service_agent_domain_label: str
    dependencies: _containers.RepeatedScalarFieldContainer[str]
    metrics: _containers.RepeatedCompositeFieldContainer[_metric_pb2.Metric]
    metric_rules: _containers.RepeatedCompositeFieldContainer[_quota_pb2.MetricRule]
    quota_limits: _containers.RepeatedCompositeFieldContainer[_quota_pb2.QuotaLimit]
    monitored_resources: _containers.RepeatedCompositeFieldContainer[_monitored_resource_pb2.MonitoredResourceDescriptor]
    billing: _billing_pb2.Billing
    def __init__(self, name: _Optional[str] = ..., create_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., service_agent_role: _Optional[str] = ..., service_agent_domain_label: _Optional[str] = ..., dependencies: _Optional[_Iterable[str]] = ..., metrics: _Optional[_Iterable[_Union[_metric_pb2.Metric, _Mapping]]] = ..., metric_rules: _Optional[_Iterable[_Union[_quota_pb2.MetricRule, _Mapping]]] = ..., quota_limits: _Optional[_Iterable[_Union[_quota_pb2.QuotaLimit, _Mapping]]] = ..., monitored_resources: _Optional[_Iterable[_Union[_monitored_resource_pb2.MonitoredResourceDescriptor, _Mapping]]] = ..., billing: _Optional[_Union[_billing_pb2.Billing, _Mapping]] = ...) -> None: ...

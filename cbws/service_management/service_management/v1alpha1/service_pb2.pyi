from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LaunchStage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LAUNCH_STAGE_UNSPECIFIED: _ClassVar[LaunchStage]
    LAUNCH_STAGE_INTERNAL: _ClassVar[LaunchStage]
    LAUNCH_STAGE_PRIVATE_PREVIEW: _ClassVar[LaunchStage]
    LAUNCH_STAGE_PREVIEW: _ClassVar[LaunchStage]
    LAUNCH_STAGE_GA: _ClassVar[LaunchStage]
LAUNCH_STAGE_UNSPECIFIED: LaunchStage
LAUNCH_STAGE_INTERNAL: LaunchStage
LAUNCH_STAGE_PRIVATE_PREVIEW: LaunchStage
LAUNCH_STAGE_PREVIEW: LaunchStage
LAUNCH_STAGE_GA: LaunchStage

class Service(_message.Message):
    __slots__ = ("name", "service_name", "title", "producer_project", "service_agent_role", "service_agent_domain_label", "dependencies", "description", "launch_stage")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    PRODUCER_PROJECT_FIELD_NUMBER: _ClassVar[int]
    SERVICE_AGENT_ROLE_FIELD_NUMBER: _ClassVar[int]
    SERVICE_AGENT_DOMAIN_LABEL_FIELD_NUMBER: _ClassVar[int]
    DEPENDENCIES_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_STAGE_FIELD_NUMBER: _ClassVar[int]
    name: str
    service_name: str
    title: str
    producer_project: str
    service_agent_role: str
    service_agent_domain_label: str
    dependencies: _containers.RepeatedScalarFieldContainer[str]
    description: str
    launch_stage: LaunchStage
    def __init__(self, name: _Optional[str] = ..., service_name: _Optional[str] = ..., title: _Optional[str] = ..., producer_project: _Optional[str] = ..., service_agent_role: _Optional[str] = ..., service_agent_domain_label: _Optional[str] = ..., dependencies: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., launch_stage: _Optional[_Union[LaunchStage, str]] = ...) -> None: ...

class ServiceConsumer(_message.Message):
    __slots__ = ("name", "project", "config")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PROJECT_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    name: str
    project: str
    config: str
    def __init__(self, name: _Optional[str] = ..., project: _Optional[str] = ..., config: _Optional[str] = ...) -> None: ...

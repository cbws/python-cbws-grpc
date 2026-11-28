from cbws.registry.v1alpha1 import vulnerability_pb2 as _vulnerability_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Manifest(_message.Message):
    __slots__ = ("name", "parent", "digest", "uri", "tags", "media_type", "size_bytes", "platforms", "push_time", "pull_time", "vulnerability_summary")
    class Tag(_message.Message):
        __slots__ = ("name", "push_time", "pull_time")
        NAME_FIELD_NUMBER: _ClassVar[int]
        PUSH_TIME_FIELD_NUMBER: _ClassVar[int]
        PULL_TIME_FIELD_NUMBER: _ClassVar[int]
        name: str
        push_time: _timestamp_pb2.Timestamp
        pull_time: _timestamp_pb2.Timestamp
        def __init__(self, name: _Optional[str] = ..., push_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., pull_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    class Platform(_message.Message):
        __slots__ = ("os", "architecture", "variant", "digest")
        OS_FIELD_NUMBER: _ClassVar[int]
        ARCHITECTURE_FIELD_NUMBER: _ClassVar[int]
        VARIANT_FIELD_NUMBER: _ClassVar[int]
        DIGEST_FIELD_NUMBER: _ClassVar[int]
        os: str
        architecture: str
        variant: str
        digest: str
        def __init__(self, os: _Optional[str] = ..., architecture: _Optional[str] = ..., variant: _Optional[str] = ..., digest: _Optional[str] = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARENT_FIELD_NUMBER: _ClassVar[int]
    DIGEST_FIELD_NUMBER: _ClassVar[int]
    URI_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_TYPE_FIELD_NUMBER: _ClassVar[int]
    SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    PLATFORMS_FIELD_NUMBER: _ClassVar[int]
    PUSH_TIME_FIELD_NUMBER: _ClassVar[int]
    PULL_TIME_FIELD_NUMBER: _ClassVar[int]
    VULNERABILITY_SUMMARY_FIELD_NUMBER: _ClassVar[int]
    name: str
    parent: str
    digest: str
    uri: str
    tags: _containers.RepeatedCompositeFieldContainer[Manifest.Tag]
    media_type: str
    size_bytes: int
    platforms: _containers.RepeatedCompositeFieldContainer[Manifest.Platform]
    push_time: _timestamp_pb2.Timestamp
    pull_time: _timestamp_pb2.Timestamp
    vulnerability_summary: _vulnerability_pb2.VulnerabilitySummary
    def __init__(self, name: _Optional[str] = ..., parent: _Optional[str] = ..., digest: _Optional[str] = ..., uri: _Optional[str] = ..., tags: _Optional[_Iterable[_Union[Manifest.Tag, _Mapping]]] = ..., media_type: _Optional[str] = ..., size_bytes: _Optional[int] = ..., platforms: _Optional[_Iterable[_Union[Manifest.Platform, _Mapping]]] = ..., push_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., pull_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., vulnerability_summary: _Optional[_Union[_vulnerability_pb2.VulnerabilitySummary, _Mapping]] = ...) -> None: ...

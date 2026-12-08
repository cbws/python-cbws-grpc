from cbws.iam.options.v1alpha1 import options_pb2 as _options_pb2
from cbws.options.v1alpha1 import options_pb2 as _options_pb2_1
from cbws.service_management.service_control.v1alpha1 import allocate_pb2 as _allocate_pb2
from cbws.service_management.service_control.v1alpha1 import check_error_pb2 as _check_error_pb2
from cbws.service_management.service_control.v1alpha1 import metric_cost_pb2 as _metric_cost_pb2
from cbws.service_management.service_control.v1alpha1 import operation_pb2 as _operation_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import client_pb2 as _client_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import duration_pb2 as _duration_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.rpc import status_pb2 as _status_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CheckOperationRequest(_message.Message):
    __slots__ = ("service", "operation", "metric_costs")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    METRIC_COSTS_FIELD_NUMBER: _ClassVar[int]
    service: str
    operation: _operation_pb2.Operation
    metric_costs: _containers.RepeatedCompositeFieldContainer[_metric_cost_pb2.MetricCost]
    def __init__(self, service: _Optional[str] = ..., operation: _Optional[_Union[_operation_pb2.Operation, _Mapping]] = ..., metric_costs: _Optional[_Iterable[_Union[_metric_cost_pb2.MetricCost, _Mapping]]] = ...) -> None: ...

class CheckOperationResponse(_message.Message):
    __slots__ = ("operation_id", "check_errors", "service_config_id", "quota_results")
    OPERATION_ID_FIELD_NUMBER: _ClassVar[int]
    CHECK_ERRORS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    QUOTA_RESULTS_FIELD_NUMBER: _ClassVar[int]
    operation_id: str
    check_errors: _containers.RepeatedCompositeFieldContainer[_check_error_pb2.CheckError]
    service_config_id: str
    quota_results: _containers.RepeatedCompositeFieldContainer[_metric_cost_pb2.QuotaResult]
    def __init__(self, operation_id: _Optional[str] = ..., check_errors: _Optional[_Iterable[_Union[_check_error_pb2.CheckError, _Mapping]]] = ..., service_config_id: _Optional[str] = ..., quota_results: _Optional[_Iterable[_Union[_metric_cost_pb2.QuotaResult, _Mapping]]] = ...) -> None: ...

class ReportOperationRequest(_message.Message):
    __slots__ = ("service", "operations")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATIONS_FIELD_NUMBER: _ClassVar[int]
    service: str
    operations: _containers.RepeatedCompositeFieldContainer[_operation_pb2.Operation]
    def __init__(self, service: _Optional[str] = ..., operations: _Optional[_Iterable[_Union[_operation_pb2.Operation, _Mapping]]] = ...) -> None: ...

class ReportOperationResponse(_message.Message):
    __slots__ = ("report_errors",)
    class ReportError(_message.Message):
        __slots__ = ("operation_id", "status")
        OPERATION_ID_FIELD_NUMBER: _ClassVar[int]
        STATUS_FIELD_NUMBER: _ClassVar[int]
        operation_id: str
        status: _status_pb2.Status
        def __init__(self, operation_id: _Optional[str] = ..., status: _Optional[_Union[_status_pb2.Status, _Mapping]] = ...) -> None: ...
    REPORT_ERRORS_FIELD_NUMBER: _ClassVar[int]
    report_errors: _containers.RepeatedCompositeFieldContainer[ReportOperationResponse.ReportError]
    def __init__(self, report_errors: _Optional[_Iterable[_Union[ReportOperationResponse.ReportError, _Mapping]]] = ...) -> None: ...

class GenerateAccessTokenRequest(_message.Message):
    __slots__ = ("service", "operation", "scope", "ttl")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    TTL_FIELD_NUMBER: _ClassVar[int]
    service: str
    operation: _operation_pb2.Operation
    scope: _containers.RepeatedScalarFieldContainer[str]
    ttl: _duration_pb2.Duration
    def __init__(self, service: _Optional[str] = ..., operation: _Optional[_Union[_operation_pb2.Operation, _Mapping]] = ..., scope: _Optional[_Iterable[str]] = ..., ttl: _Optional[_Union[_duration_pb2.Duration, _Mapping]] = ...) -> None: ...

class GenerateAccessTokenResponse(_message.Message):
    __slots__ = ("access_token", "expire_time")
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRE_TIME_FIELD_NUMBER: _ClassVar[int]
    access_token: str
    expire_time: _timestamp_pb2.Timestamp
    def __init__(self, access_token: _Optional[str] = ..., expire_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GenerateIdTokenRequest(_message.Message):
    __slots__ = ("service", "operation", "audience", "include_email")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    service: str
    operation: _operation_pb2.Operation
    audience: str
    include_email: bool
    def __init__(self, service: _Optional[str] = ..., operation: _Optional[_Union[_operation_pb2.Operation, _Mapping]] = ..., audience: _Optional[str] = ..., include_email: bool = ...) -> None: ...

class GenerateIdTokenResponse(_message.Message):
    __slots__ = ("token", "expire_time")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRE_TIME_FIELD_NUMBER: _ClassVar[int]
    token: str
    expire_time: _timestamp_pb2.Timestamp
    def __init__(self, token: _Optional[str] = ..., expire_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SignJwtRequest(_message.Message):
    __slots__ = ("service", "operation", "payload")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    service: str
    operation: _operation_pb2.Operation
    payload: str
    def __init__(self, service: _Optional[str] = ..., operation: _Optional[_Union[_operation_pb2.Operation, _Mapping]] = ..., payload: _Optional[str] = ...) -> None: ...

class SignJwtResponse(_message.Message):
    __slots__ = ("key_id", "signed_jwt")
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_JWT_FIELD_NUMBER: _ClassVar[int]
    key_id: str
    signed_jwt: str
    def __init__(self, key_id: _Optional[str] = ..., signed_jwt: _Optional[str] = ...) -> None: ...

class SignBlobRequest(_message.Message):
    __slots__ = ("service", "operation", "payload")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    service: str
    operation: _operation_pb2.Operation
    payload: bytes
    def __init__(self, service: _Optional[str] = ..., operation: _Optional[_Union[_operation_pb2.Operation, _Mapping]] = ..., payload: _Optional[bytes] = ...) -> None: ...

class SignBlobResponse(_message.Message):
    __slots__ = ("key_id", "signed_blob")
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_BLOB_FIELD_NUMBER: _ClassVar[int]
    key_id: str
    signed_blob: bytes
    def __init__(self, key_id: _Optional[str] = ..., signed_blob: _Optional[bytes] = ...) -> None: ...

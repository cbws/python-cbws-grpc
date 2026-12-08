from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Distribution(_message.Message):
    __slots__ = ("count", "mean", "minimum", "maximum", "squared_deviation_sum", "bucket_counts", "linear_buckets", "exponential_buckets", "explicit_buckets")
    class LinearBuckets(_message.Message):
        __slots__ = ("finite_buckets_count", "width", "offset")
        FINITE_BUCKETS_COUNT_FIELD_NUMBER: _ClassVar[int]
        WIDTH_FIELD_NUMBER: _ClassVar[int]
        OFFSET_FIELD_NUMBER: _ClassVar[int]
        finite_buckets_count: int
        width: float
        offset: float
        def __init__(self, finite_buckets_count: _Optional[int] = ..., width: _Optional[float] = ..., offset: _Optional[float] = ...) -> None: ...
    class ExponentialBuckets(_message.Message):
        __slots__ = ("finite_buckets_count", "growth_factor", "scale")
        FINITE_BUCKETS_COUNT_FIELD_NUMBER: _ClassVar[int]
        GROWTH_FACTOR_FIELD_NUMBER: _ClassVar[int]
        SCALE_FIELD_NUMBER: _ClassVar[int]
        finite_buckets_count: int
        growth_factor: float
        scale: float
        def __init__(self, finite_buckets_count: _Optional[int] = ..., growth_factor: _Optional[float] = ..., scale: _Optional[float] = ...) -> None: ...
    class ExplicitBuckets(_message.Message):
        __slots__ = ("bounds",)
        BOUNDS_FIELD_NUMBER: _ClassVar[int]
        bounds: _containers.RepeatedScalarFieldContainer[float]
        def __init__(self, bounds: _Optional[_Iterable[float]] = ...) -> None: ...
    COUNT_FIELD_NUMBER: _ClassVar[int]
    MEAN_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_FIELD_NUMBER: _ClassVar[int]
    SQUARED_DEVIATION_SUM_FIELD_NUMBER: _ClassVar[int]
    BUCKET_COUNTS_FIELD_NUMBER: _ClassVar[int]
    LINEAR_BUCKETS_FIELD_NUMBER: _ClassVar[int]
    EXPONENTIAL_BUCKETS_FIELD_NUMBER: _ClassVar[int]
    EXPLICIT_BUCKETS_FIELD_NUMBER: _ClassVar[int]
    count: int
    mean: float
    minimum: float
    maximum: float
    squared_deviation_sum: float
    bucket_counts: _containers.RepeatedScalarFieldContainer[int]
    linear_buckets: Distribution.LinearBuckets
    exponential_buckets: Distribution.ExponentialBuckets
    explicit_buckets: Distribution.ExplicitBuckets
    def __init__(self, count: _Optional[int] = ..., mean: _Optional[float] = ..., minimum: _Optional[float] = ..., maximum: _Optional[float] = ..., squared_deviation_sum: _Optional[float] = ..., bucket_counts: _Optional[_Iterable[int]] = ..., linear_buckets: _Optional[_Union[Distribution.LinearBuckets, _Mapping]] = ..., exponential_buckets: _Optional[_Union[Distribution.ExponentialBuckets, _Mapping]] = ..., explicit_buckets: _Optional[_Union[Distribution.ExplicitBuckets, _Mapping]] = ...) -> None: ...

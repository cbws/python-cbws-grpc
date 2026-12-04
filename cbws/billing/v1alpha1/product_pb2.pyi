from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.type import money_pb2 as _money_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PricingExpression(_message.Message):
    __slots__ = ("pricing_unit", "conversion_factor", "tiers", "metric_unit")
    PRICING_UNIT_FIELD_NUMBER: _ClassVar[int]
    CONVERSION_FACTOR_FIELD_NUMBER: _ClassVar[int]
    TIERS_FIELD_NUMBER: _ClassVar[int]
    METRIC_UNIT_FIELD_NUMBER: _ClassVar[int]
    pricing_unit: str
    conversion_factor: float
    tiers: _containers.RepeatedCompositeFieldContainer[TierRate]
    metric_unit: str
    def __init__(self, pricing_unit: _Optional[str] = ..., conversion_factor: _Optional[float] = ..., tiers: _Optional[_Iterable[_Union[TierRate, _Mapping]]] = ..., metric_unit: _Optional[str] = ...) -> None: ...

class TierRate(_message.Message):
    __slots__ = ("start_amount", "unit_price")
    START_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    UNIT_PRICE_FIELD_NUMBER: _ClassVar[int]
    start_amount: float
    unit_price: _money_pb2.Money
    def __init__(self, start_amount: _Optional[float] = ..., unit_price: _Optional[_Union[_money_pb2.Money, _Mapping]] = ...) -> None: ...

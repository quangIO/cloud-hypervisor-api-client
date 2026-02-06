from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.token_bucket import TokenBucket


T = TypeVar("T", bound="RateLimiterConfig")


@_attrs_define
class RateLimiterConfig:
    """Defines an IO rate limiter with independent bytes/s and ops/s limits. Limits are defined by configuring each of the
    _bandwidth_ and _ops_ token buckets.

        Attributes:
            bandwidth (TokenBucket | Unset): Defines a token bucket with a maximum capacity (_size_), an initial burst size
                (_one_time_burst_) and an interval for refilling purposes (_refill_time_). The refill-rate is derived from
                _size_ and _refill_time_, and it is the constant rate at which the tokens replenish. The refill process only
                starts happening after the initial burst budget is consumed. Consumption from the token bucket is unbounded in
                speed which allows for bursts bound in size by the amount of tokens available. Once the token bucket is empty,
                consumption speed is bound by the refill-rate.
            ops (TokenBucket | Unset): Defines a token bucket with a maximum capacity (_size_), an initial burst size
                (_one_time_burst_) and an interval for refilling purposes (_refill_time_). The refill-rate is derived from
                _size_ and _refill_time_, and it is the constant rate at which the tokens replenish. The refill process only
                starts happening after the initial burst budget is consumed. Consumption from the token bucket is unbounded in
                speed which allows for bursts bound in size by the amount of tokens available. Once the token bucket is empty,
                consumption speed is bound by the refill-rate.
    """

    bandwidth: TokenBucket | Unset = UNSET
    ops: TokenBucket | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bandwidth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bandwidth, Unset):
            bandwidth = self.bandwidth.to_dict()

        ops: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ops, Unset):
            ops = self.ops.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bandwidth is not UNSET:
            field_dict["bandwidth"] = bandwidth
        if ops is not UNSET:
            field_dict["ops"] = ops

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.token_bucket import TokenBucket

        d = dict(src_dict)
        _bandwidth = d.pop("bandwidth", UNSET)
        bandwidth: TokenBucket | Unset
        if isinstance(_bandwidth, Unset):
            bandwidth = UNSET
        else:
            bandwidth = TokenBucket.from_dict(_bandwidth)

        _ops = d.pop("ops", UNSET)
        ops: TokenBucket | Unset
        if isinstance(_ops, Unset):
            ops = UNSET
        else:
            ops = TokenBucket.from_dict(_ops)

        rate_limiter_config = cls(
            bandwidth=bandwidth,
            ops=ops,
        )

        rate_limiter_config.additional_properties = d
        return rate_limiter_config

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

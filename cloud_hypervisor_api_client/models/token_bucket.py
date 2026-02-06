from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenBucket")


@_attrs_define
class TokenBucket:
    """Defines a token bucket with a maximum capacity (_size_), an initial burst size (_one_time_burst_) and an interval
    for refilling purposes (_refill_time_). The refill-rate is derived from _size_ and _refill_time_, and it is the
    constant rate at which the tokens replenish. The refill process only starts happening after the initial burst budget
    is consumed. Consumption from the token bucket is unbounded in speed which allows for bursts bound in size by the
    amount of tokens available. Once the token bucket is empty, consumption speed is bound by the refill-rate.

        Attributes:
            size (int): The total number of tokens this bucket can hold.
            refill_time (int): The amount of milliseconds it takes for the bucket to refill.
            one_time_burst (int | Unset): The initial size of a token bucket.
    """

    size: int
    refill_time: int
    one_time_burst: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        size = self.size

        refill_time = self.refill_time

        one_time_burst = self.one_time_burst

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "size": size,
                "refill_time": refill_time,
            }
        )
        if one_time_burst is not UNSET:
            field_dict["one_time_burst"] = one_time_burst

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        size = d.pop("size")

        refill_time = d.pop("refill_time")

        one_time_burst = d.pop("one_time_burst", UNSET)

        token_bucket = cls(
            size=size,
            refill_time=refill_time,
            one_time_burst=one_time_burst,
        )

        token_bucket.additional_properties = d
        return token_bucket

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

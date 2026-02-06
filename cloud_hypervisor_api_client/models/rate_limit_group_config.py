from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.rate_limiter_config import RateLimiterConfig


T = TypeVar("T", bound="RateLimitGroupConfig")


@_attrs_define
class RateLimitGroupConfig:
    """
    Attributes:
        id (str):
        rate_limiter_config (RateLimiterConfig): Defines an IO rate limiter with independent bytes/s and ops/s limits.
            Limits are defined by configuring each of the _bandwidth_ and _ops_ token buckets.
    """

    id: str
    rate_limiter_config: RateLimiterConfig
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        rate_limiter_config = self.rate_limiter_config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "rate_limiter_config": rate_limiter_config,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_limiter_config import RateLimiterConfig

        d = dict(src_dict)
        id = d.pop("id")

        rate_limiter_config = RateLimiterConfig.from_dict(d.pop("rate_limiter_config"))

        rate_limit_group_config = cls(
            id=id,
            rate_limiter_config=rate_limiter_config,
        )

        rate_limit_group_config.additional_properties = d
        return rate_limit_group_config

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

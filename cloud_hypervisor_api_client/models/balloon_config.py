from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BalloonConfig")


@_attrs_define
class BalloonConfig:
    """
    Attributes:
        size (int):
        deflate_on_oom (bool | Unset): Deflate balloon when the guest is under memory pressure. Default: False.
        free_page_reporting (bool | Unset): Enable guest to report free pages. Default: False.
    """

    size: int
    deflate_on_oom: bool | Unset = False
    free_page_reporting: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        size = self.size

        deflate_on_oom = self.deflate_on_oom

        free_page_reporting = self.free_page_reporting

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "size": size,
            }
        )
        if deflate_on_oom is not UNSET:
            field_dict["deflate_on_oom"] = deflate_on_oom
        if free_page_reporting is not UNSET:
            field_dict["free_page_reporting"] = free_page_reporting

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        size = d.pop("size")

        deflate_on_oom = d.pop("deflate_on_oom", UNSET)

        free_page_reporting = d.pop("free_page_reporting", UNSET)

        balloon_config = cls(
            size=size,
            deflate_on_oom=deflate_on_oom,
            free_page_reporting=free_page_reporting,
        )

        balloon_config.additional_properties = d
        return balloon_config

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

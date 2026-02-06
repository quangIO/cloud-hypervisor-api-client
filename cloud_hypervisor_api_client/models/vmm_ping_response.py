from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VmmPingResponse")


@_attrs_define
class VmmPingResponse:
    """Virtual Machine Monitor information

    Attributes:
        version (str):
        build_version (str | Unset):
        pid (int | Unset):
        features (list[str] | Unset):
    """

    version: str
    build_version: str | Unset = UNSET
    pid: int | Unset = UNSET
    features: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        build_version = self.build_version

        pid = self.pid

        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
            }
        )
        if build_version is not UNSET:
            field_dict["build_version"] = build_version
        if pid is not UNSET:
            field_dict["pid"] = pid
        if features is not UNSET:
            field_dict["features"] = features

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        build_version = d.pop("build_version", UNSET)

        pid = d.pop("pid", UNSET)

        features = cast(list[str], d.pop("features", UNSET))

        vmm_ping_response = cls(
            version=version,
            build_version=build_version,
            pid=pid,
            features=features,
        )

        vmm_ping_response.additional_properties = d
        return vmm_ping_response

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

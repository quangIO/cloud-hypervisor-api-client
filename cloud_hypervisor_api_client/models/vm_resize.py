from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VmResize")


@_attrs_define
class VmResize:
    """
    Attributes:
        desired_vcpus (int | Unset):
        desired_ram (int | Unset): desired memory ram in bytes
        desired_balloon (int | Unset): desired balloon size in bytes
    """

    desired_vcpus: int | Unset = UNSET
    desired_ram: int | Unset = UNSET
    desired_balloon: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        desired_vcpus = self.desired_vcpus

        desired_ram = self.desired_ram

        desired_balloon = self.desired_balloon

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if desired_vcpus is not UNSET:
            field_dict["desired_vcpus"] = desired_vcpus
        if desired_ram is not UNSET:
            field_dict["desired_ram"] = desired_ram
        if desired_balloon is not UNSET:
            field_dict["desired_balloon"] = desired_balloon

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        desired_vcpus = d.pop("desired_vcpus", UNSET)

        desired_ram = d.pop("desired_ram", UNSET)

        desired_balloon = d.pop("desired_balloon", UNSET)

        vm_resize = cls(
            desired_vcpus=desired_vcpus,
            desired_ram=desired_ram,
            desired_balloon=desired_balloon,
        )

        vm_resize.additional_properties = d
        return vm_resize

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

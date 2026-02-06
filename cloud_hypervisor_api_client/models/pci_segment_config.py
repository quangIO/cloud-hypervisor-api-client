from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PciSegmentConfig")


@_attrs_define
class PciSegmentConfig:
    """
    Attributes:
        pci_segment (int):
        mmio32_aperture_weight (int | Unset):
        mmio64_aperture_weight (int | Unset):
    """

    pci_segment: int
    mmio32_aperture_weight: int | Unset = UNSET
    mmio64_aperture_weight: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pci_segment = self.pci_segment

        mmio32_aperture_weight = self.mmio32_aperture_weight

        mmio64_aperture_weight = self.mmio64_aperture_weight

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pci_segment": pci_segment,
            }
        )
        if mmio32_aperture_weight is not UNSET:
            field_dict["mmio32_aperture_weight"] = mmio32_aperture_weight
        if mmio64_aperture_weight is not UNSET:
            field_dict["mmio64_aperture_weight"] = mmio64_aperture_weight

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pci_segment = d.pop("pci_segment")

        mmio32_aperture_weight = d.pop("mmio32_aperture_weight", UNSET)

        mmio64_aperture_weight = d.pop("mmio64_aperture_weight", UNSET)

        pci_segment_config = cls(
            pci_segment=pci_segment,
            mmio32_aperture_weight=mmio32_aperture_weight,
            mmio64_aperture_weight=mmio64_aperture_weight,
        )

        pci_segment_config.additional_properties = d
        return pci_segment_config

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlatformConfig")


@_attrs_define
class PlatformConfig:
    """
    Attributes:
        num_pci_segments (int | Unset):
        iommu_segments (list[int] | Unset):
        iommu_address_width (int | Unset):
        serial_number (str | Unset):
        uuid (str | Unset):
        oem_strings (list[str] | Unset):
        tdx (bool | Unset):  Default: False.
        sev_snp (bool | Unset):  Default: False.
    """

    num_pci_segments: int | Unset = UNSET
    iommu_segments: list[int] | Unset = UNSET
    iommu_address_width: int | Unset = UNSET
    serial_number: str | Unset = UNSET
    uuid: str | Unset = UNSET
    oem_strings: list[str] | Unset = UNSET
    tdx: bool | Unset = False
    sev_snp: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        num_pci_segments = self.num_pci_segments

        iommu_segments: list[int] | Unset = UNSET
        if not isinstance(self.iommu_segments, Unset):
            iommu_segments = self.iommu_segments

        iommu_address_width = self.iommu_address_width

        serial_number = self.serial_number

        uuid = self.uuid

        oem_strings: list[str] | Unset = UNSET
        if not isinstance(self.oem_strings, Unset):
            oem_strings = self.oem_strings

        tdx = self.tdx

        sev_snp = self.sev_snp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if num_pci_segments is not UNSET:
            field_dict["num_pci_segments"] = num_pci_segments
        if iommu_segments is not UNSET:
            field_dict["iommu_segments"] = iommu_segments
        if iommu_address_width is not UNSET:
            field_dict["iommu_address_width"] = iommu_address_width
        if serial_number is not UNSET:
            field_dict["serial_number"] = serial_number
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if oem_strings is not UNSET:
            field_dict["oem_strings"] = oem_strings
        if tdx is not UNSET:
            field_dict["tdx"] = tdx
        if sev_snp is not UNSET:
            field_dict["sev_snp"] = sev_snp

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        num_pci_segments = d.pop("num_pci_segments", UNSET)

        iommu_segments = cast(list[int], d.pop("iommu_segments", UNSET))

        iommu_address_width = d.pop("iommu_address_width", UNSET)

        serial_number = d.pop("serial_number", UNSET)

        uuid = d.pop("uuid", UNSET)

        oem_strings = cast(list[str], d.pop("oem_strings", UNSET))

        tdx = d.pop("tdx", UNSET)

        sev_snp = d.pop("sev_snp", UNSET)

        platform_config = cls(
            num_pci_segments=num_pci_segments,
            iommu_segments=iommu_segments,
            iommu_address_width=iommu_address_width,
            serial_number=serial_number,
            uuid=uuid,
            oem_strings=oem_strings,
            tdx=tdx,
            sev_snp=sev_snp,
        )

        platform_config.additional_properties = d
        return platform_config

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

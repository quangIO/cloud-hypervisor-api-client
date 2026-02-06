from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PmemConfig")


@_attrs_define
class PmemConfig:
    """
    Attributes:
        file (str):
        size (int | Unset):
        iommu (bool | Unset):  Default: False.
        discard_writes (bool | Unset):  Default: False.
        pci_segment (int | Unset):
        id (str | Unset):
    """

    file: str
    size: int | Unset = UNSET
    iommu: bool | Unset = False
    discard_writes: bool | Unset = False
    pci_segment: int | Unset = UNSET
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        size = self.size

        iommu = self.iommu

        discard_writes = self.discard_writes

        pci_segment = self.pci_segment

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
            }
        )
        if size is not UNSET:
            field_dict["size"] = size
        if iommu is not UNSET:
            field_dict["iommu"] = iommu
        if discard_writes is not UNSET:
            field_dict["discard_writes"] = discard_writes
        if pci_segment is not UNSET:
            field_dict["pci_segment"] = pci_segment
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = d.pop("file")

        size = d.pop("size", UNSET)

        iommu = d.pop("iommu", UNSET)

        discard_writes = d.pop("discard_writes", UNSET)

        pci_segment = d.pop("pci_segment", UNSET)

        id = d.pop("id", UNSET)

        pmem_config = cls(
            file=file,
            size=size,
            iommu=iommu,
            discard_writes=discard_writes,
            pci_segment=pci_segment,
            id=id,
        )

        pmem_config.additional_properties = d
        return pmem_config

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

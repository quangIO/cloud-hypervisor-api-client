from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VdpaConfig")


@_attrs_define
class VdpaConfig:
    """
    Attributes:
        path (str):
        num_queues (int):  Default: 1.
        iommu (bool | Unset):  Default: False.
        pci_segment (int | Unset):
        id (str | Unset):
    """

    path: str
    num_queues: int = 1
    iommu: bool | Unset = False
    pci_segment: int | Unset = UNSET
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        num_queues = self.num_queues

        iommu = self.iommu

        pci_segment = self.pci_segment

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
                "num_queues": num_queues,
            }
        )
        if iommu is not UNSET:
            field_dict["iommu"] = iommu
        if pci_segment is not UNSET:
            field_dict["pci_segment"] = pci_segment
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        num_queues = d.pop("num_queues")

        iommu = d.pop("iommu", UNSET)

        pci_segment = d.pop("pci_segment", UNSET)

        id = d.pop("id", UNSET)

        vdpa_config = cls(
            path=path,
            num_queues=num_queues,
            iommu=iommu,
            pci_segment=pci_segment,
            id=id,
        )

        vdpa_config.additional_properties = d
        return vdpa_config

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

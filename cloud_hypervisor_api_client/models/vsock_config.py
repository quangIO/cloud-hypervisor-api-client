from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VsockConfig")


@_attrs_define
class VsockConfig:
    """
    Attributes:
        cid (int): Guest Vsock CID
        socket (str): Path to UNIX domain socket, used to proxy vsock connections.
        iommu (bool | Unset):  Default: False.
        pci_segment (int | Unset):
        id (str | Unset):
    """

    cid: int
    socket: str
    iommu: bool | Unset = False
    pci_segment: int | Unset = UNSET
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cid = self.cid

        socket = self.socket

        iommu = self.iommu

        pci_segment = self.pci_segment

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cid": cid,
                "socket": socket,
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
        cid = d.pop("cid")

        socket = d.pop("socket")

        iommu = d.pop("iommu", UNSET)

        pci_segment = d.pop("pci_segment", UNSET)

        id = d.pop("id", UNSET)

        vsock_config = cls(
            cid=cid,
            socket=socket,
            iommu=iommu,
            pci_segment=pci_segment,
            id=id,
        )

        vsock_config.additional_properties = d
        return vsock_config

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

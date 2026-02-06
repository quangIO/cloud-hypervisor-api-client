from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FsConfig")


@_attrs_define
class FsConfig:
    """
    Attributes:
        tag (str):
        socket (str):
        num_queues (int):  Default: 1.
        queue_size (int):  Default: 1024.
        pci_segment (int | Unset):
        id (str | Unset):
    """

    tag: str
    socket: str
    num_queues: int = 1
    queue_size: int = 1024
    pci_segment: int | Unset = UNSET
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tag = self.tag

        socket = self.socket

        num_queues = self.num_queues

        queue_size = self.queue_size

        pci_segment = self.pci_segment

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tag": tag,
                "socket": socket,
                "num_queues": num_queues,
                "queue_size": queue_size,
            }
        )
        if pci_segment is not UNSET:
            field_dict["pci_segment"] = pci_segment
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tag = d.pop("tag")

        socket = d.pop("socket")

        num_queues = d.pop("num_queues")

        queue_size = d.pop("queue_size")

        pci_segment = d.pop("pci_segment", UNSET)

        id = d.pop("id", UNSET)

        fs_config = cls(
            tag=tag,
            socket=socket,
            num_queues=num_queues,
            queue_size=queue_size,
            pci_segment=pci_segment,
            id=id,
        )

        fs_config.additional_properties = d
        return fs_config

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

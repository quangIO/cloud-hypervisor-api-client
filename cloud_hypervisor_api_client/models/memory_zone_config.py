from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemoryZoneConfig")


@_attrs_define
class MemoryZoneConfig:
    """
    Attributes:
        id (str):
        size (int):
        file (str | Unset):
        mergeable (bool | Unset):  Default: False.
        shared (bool | Unset):  Default: False.
        hugepages (bool | Unset):  Default: False.
        hugepage_size (int | Unset):
        host_numa_node (int | Unset):
        hotplug_size (int | Unset):
        hotplugged_size (int | Unset):
        prefault (bool | Unset):  Default: False.
    """

    id: str
    size: int
    file: str | Unset = UNSET
    mergeable: bool | Unset = False
    shared: bool | Unset = False
    hugepages: bool | Unset = False
    hugepage_size: int | Unset = UNSET
    host_numa_node: int | Unset = UNSET
    hotplug_size: int | Unset = UNSET
    hotplugged_size: int | Unset = UNSET
    prefault: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        size = self.size

        file = self.file

        mergeable = self.mergeable

        shared = self.shared

        hugepages = self.hugepages

        hugepage_size = self.hugepage_size

        host_numa_node = self.host_numa_node

        hotplug_size = self.hotplug_size

        hotplugged_size = self.hotplugged_size

        prefault = self.prefault

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "size": size,
            }
        )
        if file is not UNSET:
            field_dict["file"] = file
        if mergeable is not UNSET:
            field_dict["mergeable"] = mergeable
        if shared is not UNSET:
            field_dict["shared"] = shared
        if hugepages is not UNSET:
            field_dict["hugepages"] = hugepages
        if hugepage_size is not UNSET:
            field_dict["hugepage_size"] = hugepage_size
        if host_numa_node is not UNSET:
            field_dict["host_numa_node"] = host_numa_node
        if hotplug_size is not UNSET:
            field_dict["hotplug_size"] = hotplug_size
        if hotplugged_size is not UNSET:
            field_dict["hotplugged_size"] = hotplugged_size
        if prefault is not UNSET:
            field_dict["prefault"] = prefault

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        size = d.pop("size")

        file = d.pop("file", UNSET)

        mergeable = d.pop("mergeable", UNSET)

        shared = d.pop("shared", UNSET)

        hugepages = d.pop("hugepages", UNSET)

        hugepage_size = d.pop("hugepage_size", UNSET)

        host_numa_node = d.pop("host_numa_node", UNSET)

        hotplug_size = d.pop("hotplug_size", UNSET)

        hotplugged_size = d.pop("hotplugged_size", UNSET)

        prefault = d.pop("prefault", UNSET)

        memory_zone_config = cls(
            id=id,
            size=size,
            file=file,
            mergeable=mergeable,
            shared=shared,
            hugepages=hugepages,
            hugepage_size=hugepage_size,
            host_numa_node=host_numa_node,
            hotplug_size=hotplug_size,
            hotplugged_size=hotplugged_size,
            prefault=prefault,
        )

        memory_zone_config.additional_properties = d
        return memory_zone_config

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

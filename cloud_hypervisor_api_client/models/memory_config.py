from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_zone_config import MemoryZoneConfig


T = TypeVar("T", bound="MemoryConfig")


@_attrs_define
class MemoryConfig:
    """
    Attributes:
        size (int):
        hotplug_size (int | Unset):
        hotplugged_size (int | Unset):
        mergeable (bool | Unset):  Default: False.
        hotplug_method (str | Unset):  Default: 'Acpi'.
        shared (bool | Unset):  Default: False.
        hugepages (bool | Unset):  Default: False.
        hugepage_size (int | Unset):
        prefault (bool | Unset):  Default: False.
        thp (bool | Unset):  Default: True.
        zones (list[MemoryZoneConfig] | Unset):
    """

    size: int
    hotplug_size: int | Unset = UNSET
    hotplugged_size: int | Unset = UNSET
    mergeable: bool | Unset = False
    hotplug_method: str | Unset = "Acpi"
    shared: bool | Unset = False
    hugepages: bool | Unset = False
    hugepage_size: int | Unset = UNSET
    prefault: bool | Unset = False
    thp: bool | Unset = True
    zones: list[MemoryZoneConfig] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        size = self.size

        hotplug_size = self.hotplug_size

        hotplugged_size = self.hotplugged_size

        mergeable = self.mergeable

        hotplug_method = self.hotplug_method

        shared = self.shared

        hugepages = self.hugepages

        hugepage_size = self.hugepage_size

        prefault = self.prefault

        thp = self.thp

        zones: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.zones, Unset):
            zones = []
            for zones_item_data in self.zones:
                zones_item = zones_item_data.to_dict()
                zones.append(zones_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "size": size,
            }
        )
        if hotplug_size is not UNSET:
            field_dict["hotplug_size"] = hotplug_size
        if hotplugged_size is not UNSET:
            field_dict["hotplugged_size"] = hotplugged_size
        if mergeable is not UNSET:
            field_dict["mergeable"] = mergeable
        if hotplug_method is not UNSET:
            field_dict["hotplug_method"] = hotplug_method
        if shared is not UNSET:
            field_dict["shared"] = shared
        if hugepages is not UNSET:
            field_dict["hugepages"] = hugepages
        if hugepage_size is not UNSET:
            field_dict["hugepage_size"] = hugepage_size
        if prefault is not UNSET:
            field_dict["prefault"] = prefault
        if thp is not UNSET:
            field_dict["thp"] = thp
        if zones is not UNSET:
            field_dict["zones"] = zones

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_zone_config import MemoryZoneConfig

        d = dict(src_dict)
        size = d.pop("size")

        hotplug_size = d.pop("hotplug_size", UNSET)

        hotplugged_size = d.pop("hotplugged_size", UNSET)

        mergeable = d.pop("mergeable", UNSET)

        hotplug_method = d.pop("hotplug_method", UNSET)

        shared = d.pop("shared", UNSET)

        hugepages = d.pop("hugepages", UNSET)

        hugepage_size = d.pop("hugepage_size", UNSET)

        prefault = d.pop("prefault", UNSET)

        thp = d.pop("thp", UNSET)

        _zones = d.pop("zones", UNSET)
        zones: list[MemoryZoneConfig] | Unset = UNSET
        if _zones is not UNSET:
            zones = []
            for zones_item_data in _zones:
                zones_item = MemoryZoneConfig.from_dict(zones_item_data)

                zones.append(zones_item)

        memory_config = cls(
            size=size,
            hotplug_size=hotplug_size,
            hotplugged_size=hotplugged_size,
            mergeable=mergeable,
            hotplug_method=hotplug_method,
            shared=shared,
            hugepages=hugepages,
            hugepage_size=hugepage_size,
            prefault=prefault,
            thp=thp,
            zones=zones,
        )

        memory_config.additional_properties = d
        return memory_config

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

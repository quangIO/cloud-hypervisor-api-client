from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.numa_distance import NumaDistance


T = TypeVar("T", bound="NumaConfig")


@_attrs_define
class NumaConfig:
    """
    Attributes:
        guest_numa_id (int):
        cpus (list[int] | Unset):
        distances (list[NumaDistance] | Unset):
        memory_zones (list[str] | Unset):
        pci_segments (list[int] | Unset):
    """

    guest_numa_id: int
    cpus: list[int] | Unset = UNSET
    distances: list[NumaDistance] | Unset = UNSET
    memory_zones: list[str] | Unset = UNSET
    pci_segments: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        guest_numa_id = self.guest_numa_id

        cpus: list[int] | Unset = UNSET
        if not isinstance(self.cpus, Unset):
            cpus = self.cpus

        distances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.distances, Unset):
            distances = []
            for distances_item_data in self.distances:
                distances_item = distances_item_data.to_dict()
                distances.append(distances_item)

        memory_zones: list[str] | Unset = UNSET
        if not isinstance(self.memory_zones, Unset):
            memory_zones = self.memory_zones

        pci_segments: list[int] | Unset = UNSET
        if not isinstance(self.pci_segments, Unset):
            pci_segments = self.pci_segments

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "guest_numa_id": guest_numa_id,
            }
        )
        if cpus is not UNSET:
            field_dict["cpus"] = cpus
        if distances is not UNSET:
            field_dict["distances"] = distances
        if memory_zones is not UNSET:
            field_dict["memory_zones"] = memory_zones
        if pci_segments is not UNSET:
            field_dict["pci_segments"] = pci_segments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.numa_distance import NumaDistance

        d = dict(src_dict)
        guest_numa_id = d.pop("guest_numa_id")

        cpus = cast(list[int], d.pop("cpus", UNSET))

        _distances = d.pop("distances", UNSET)
        distances: list[NumaDistance] | Unset = UNSET
        if _distances is not UNSET:
            distances = []
            for distances_item_data in _distances:
                distances_item = NumaDistance.from_dict(distances_item_data)

                distances.append(distances_item)

        memory_zones = cast(list[str], d.pop("memory_zones", UNSET))

        pci_segments = cast(list[int], d.pop("pci_segments", UNSET))

        numa_config = cls(
            guest_numa_id=guest_numa_id,
            cpus=cpus,
            distances=distances,
            memory_zones=memory_zones,
            pci_segments=pci_segments,
        )

        numa_config.additional_properties = d
        return numa_config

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

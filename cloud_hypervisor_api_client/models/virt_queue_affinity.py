from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VirtQueueAffinity")


@_attrs_define
class VirtQueueAffinity:
    """
    Attributes:
        queue_index (int):
        host_cpus (list[int]):
    """

    queue_index: int
    host_cpus: list[int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        queue_index = self.queue_index

        host_cpus = self.host_cpus

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "queue_index": queue_index,
                "host_cpus": host_cpus,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        queue_index = d.pop("queue_index")

        host_cpus = cast(list[int], d.pop("host_cpus"))

        virt_queue_affinity = cls(
            queue_index=queue_index,
            host_cpus=host_cpus,
        )

        virt_queue_affinity.additional_properties = d
        return virt_queue_affinity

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

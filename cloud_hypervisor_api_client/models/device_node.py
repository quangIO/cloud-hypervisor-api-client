from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_node_resources_item import DeviceNodeResourcesItem


T = TypeVar("T", bound="DeviceNode")


@_attrs_define
class DeviceNode:
    """
    Attributes:
        id (str | Unset):
        resources (list[DeviceNodeResourcesItem] | Unset):
        children (list[str] | Unset):
        pci_bdf (str | Unset):
    """

    id: str | Unset = UNSET
    resources: list[DeviceNodeResourcesItem] | Unset = UNSET
    children: list[str] | Unset = UNSET
    pci_bdf: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        children: list[str] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = self.children

        pci_bdf = self.pci_bdf

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if resources is not UNSET:
            field_dict["resources"] = resources
        if children is not UNSET:
            field_dict["children"] = children
        if pci_bdf is not UNSET:
            field_dict["pci_bdf"] = pci_bdf

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_node_resources_item import DeviceNodeResourcesItem

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: list[DeviceNodeResourcesItem] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = DeviceNodeResourcesItem.from_dict(resources_item_data)

                resources.append(resources_item)

        children = cast(list[str], d.pop("children", UNSET))

        pci_bdf = d.pop("pci_bdf", UNSET)

        device_node = cls(
            id=id,
            resources=resources,
            children=children,
            pci_bdf=pci_bdf,
        )

        device_node.additional_properties = d
        return device_node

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

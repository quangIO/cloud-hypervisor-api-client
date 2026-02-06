from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vm_info_state import VmInfoState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vm_config import VmConfig
    from ..models.vm_info_device_tree import VmInfoDeviceTree


T = TypeVar("T", bound="VmInfo")


@_attrs_define
class VmInfo:
    """Virtual Machine information

    Attributes:
        config (VmConfig): Virtual machine configuration
        state (VmInfoState):
        memory_actual_size (int | Unset):
        device_tree (VmInfoDeviceTree | Unset):
    """

    config: VmConfig
    state: VmInfoState
    memory_actual_size: int | Unset = UNSET
    device_tree: VmInfoDeviceTree | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        state = self.state.value

        memory_actual_size = self.memory_actual_size

        device_tree: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_tree, Unset):
            device_tree = self.device_tree.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "state": state,
            }
        )
        if memory_actual_size is not UNSET:
            field_dict["memory_actual_size"] = memory_actual_size
        if device_tree is not UNSET:
            field_dict["device_tree"] = device_tree

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vm_config import VmConfig
        from ..models.vm_info_device_tree import VmInfoDeviceTree

        d = dict(src_dict)
        config = VmConfig.from_dict(d.pop("config"))

        state = VmInfoState(d.pop("state"))

        memory_actual_size = d.pop("memory_actual_size", UNSET)

        _device_tree = d.pop("device_tree", UNSET)
        device_tree: VmInfoDeviceTree | Unset
        if isinstance(_device_tree, Unset):
            device_tree = UNSET
        else:
            device_tree = VmInfoDeviceTree.from_dict(_device_tree)

        vm_info = cls(
            config=config,
            state=state,
            memory_actual_size=memory_actual_size,
            device_tree=device_tree,
        )

        vm_info.additional_properties = d
        return vm_info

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

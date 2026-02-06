from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.console_config_mode import ConsoleConfigMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsoleConfig")


@_attrs_define
class ConsoleConfig:
    """
    Attributes:
        mode (ConsoleConfigMode):
        file (str | Unset):
        socket (str | Unset):
        iommu (bool | Unset):  Default: False.
    """

    mode: ConsoleConfigMode
    file: str | Unset = UNSET
    socket: str | Unset = UNSET
    iommu: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        file = self.file

        socket = self.socket

        iommu = self.iommu

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mode": mode,
            }
        )
        if file is not UNSET:
            field_dict["file"] = file
        if socket is not UNSET:
            field_dict["socket"] = socket
        if iommu is not UNSET:
            field_dict["iommu"] = iommu

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = ConsoleConfigMode(d.pop("mode"))

        file = d.pop("file", UNSET)

        socket = d.pop("socket", UNSET)

        iommu = d.pop("iommu", UNSET)

        console_config = cls(
            mode=mode,
            file=file,
            socket=socket,
            iommu=iommu,
        )

        console_config.additional_properties = d
        return console_config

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

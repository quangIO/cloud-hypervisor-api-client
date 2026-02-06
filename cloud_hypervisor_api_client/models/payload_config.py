from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PayloadConfig")


@_attrs_define
class PayloadConfig:
    """Payloads to boot in guest

    Attributes:
        firmware (str | Unset):
        kernel (str | Unset):
        cmdline (str | Unset):
        initramfs (str | Unset):
        igvm (str | Unset):
        host_data (str | Unset):
    """

    firmware: str | Unset = UNSET
    kernel: str | Unset = UNSET
    cmdline: str | Unset = UNSET
    initramfs: str | Unset = UNSET
    igvm: str | Unset = UNSET
    host_data: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        firmware = self.firmware

        kernel = self.kernel

        cmdline = self.cmdline

        initramfs = self.initramfs

        igvm = self.igvm

        host_data = self.host_data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if kernel is not UNSET:
            field_dict["kernel"] = kernel
        if cmdline is not UNSET:
            field_dict["cmdline"] = cmdline
        if initramfs is not UNSET:
            field_dict["initramfs"] = initramfs
        if igvm is not UNSET:
            field_dict["igvm"] = igvm
        if host_data is not UNSET:
            field_dict["host_data"] = host_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        firmware = d.pop("firmware", UNSET)

        kernel = d.pop("kernel", UNSET)

        cmdline = d.pop("cmdline", UNSET)

        initramfs = d.pop("initramfs", UNSET)

        igvm = d.pop("igvm", UNSET)

        host_data = d.pop("host_data", UNSET)

        payload_config = cls(
            firmware=firmware,
            kernel=kernel,
            cmdline=cmdline,
            initramfs=initramfs,
            igvm=igvm,
            host_data=host_data,
        )

        payload_config.additional_properties = d
        return payload_config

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

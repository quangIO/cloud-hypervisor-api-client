from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_limiter_config import RateLimiterConfig


T = TypeVar("T", bound="NetConfig")


@_attrs_define
class NetConfig:
    """
    Attributes:
        tap (str | Unset):
        ip (str | Unset): IPv4 or IPv6 address Default: '192.168.249.1'.
        mask (str | Unset): Must be a valid IPv4 netmask if ip is an IPv4 address or a valid IPv6 netmask if ip is an
            IPv6 address. Default: '255.255.255.0'.
        mac (str | Unset):
        host_mac (str | Unset):
        mtu (int | Unset):
        iommu (bool | Unset):  Default: False.
        num_queues (int | Unset):  Default: 2.
        queue_size (int | Unset):  Default: 256.
        vhost_user (bool | Unset):  Default: False.
        vhost_socket (str | Unset):
        vhost_mode (str | Unset):  Default: 'Client'.
        id (str | Unset):
        pci_segment (int | Unset):
        rate_limiter_config (RateLimiterConfig | Unset): Defines an IO rate limiter with independent bytes/s and ops/s
            limits. Limits are defined by configuring each of the _bandwidth_ and _ops_ token buckets.
        offload_tso (bool | Unset):  Default: True.
        offload_ufo (bool | Unset):  Default: True.
        offload_csum (bool | Unset):  Default: True.
    """

    tap: str | Unset = UNSET
    ip: str | Unset = "192.168.249.1"
    mask: str | Unset = "255.255.255.0"
    mac: str | Unset = UNSET
    host_mac: str | Unset = UNSET
    mtu: int | Unset = UNSET
    iommu: bool | Unset = False
    num_queues: int | Unset = 2
    queue_size: int | Unset = 256
    vhost_user: bool | Unset = False
    vhost_socket: str | Unset = UNSET
    vhost_mode: str | Unset = "Client"
    id: str | Unset = UNSET
    pci_segment: int | Unset = UNSET
    rate_limiter_config: RateLimiterConfig | Unset = UNSET
    offload_tso: bool | Unset = True
    offload_ufo: bool | Unset = True
    offload_csum: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tap = self.tap

        ip = self.ip

        mask = self.mask

        mac = self.mac

        host_mac = self.host_mac

        mtu = self.mtu

        iommu = self.iommu

        num_queues = self.num_queues

        queue_size = self.queue_size

        vhost_user = self.vhost_user

        vhost_socket = self.vhost_socket

        vhost_mode = self.vhost_mode

        id = self.id

        pci_segment = self.pci_segment

        rate_limiter_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate_limiter_config, Unset):
            rate_limiter_config = self.rate_limiter_config.to_dict()

        offload_tso = self.offload_tso

        offload_ufo = self.offload_ufo

        offload_csum = self.offload_csum

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tap is not UNSET:
            field_dict["tap"] = tap
        if ip is not UNSET:
            field_dict["ip"] = ip
        if mask is not UNSET:
            field_dict["mask"] = mask
        if mac is not UNSET:
            field_dict["mac"] = mac
        if host_mac is not UNSET:
            field_dict["host_mac"] = host_mac
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if iommu is not UNSET:
            field_dict["iommu"] = iommu
        if num_queues is not UNSET:
            field_dict["num_queues"] = num_queues
        if queue_size is not UNSET:
            field_dict["queue_size"] = queue_size
        if vhost_user is not UNSET:
            field_dict["vhost_user"] = vhost_user
        if vhost_socket is not UNSET:
            field_dict["vhost_socket"] = vhost_socket
        if vhost_mode is not UNSET:
            field_dict["vhost_mode"] = vhost_mode
        if id is not UNSET:
            field_dict["id"] = id
        if pci_segment is not UNSET:
            field_dict["pci_segment"] = pci_segment
        if rate_limiter_config is not UNSET:
            field_dict["rate_limiter_config"] = rate_limiter_config
        if offload_tso is not UNSET:
            field_dict["offload_tso"] = offload_tso
        if offload_ufo is not UNSET:
            field_dict["offload_ufo"] = offload_ufo
        if offload_csum is not UNSET:
            field_dict["offload_csum"] = offload_csum

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_limiter_config import RateLimiterConfig

        d = dict(src_dict)
        tap = d.pop("tap", UNSET)

        ip = d.pop("ip", UNSET)

        mask = d.pop("mask", UNSET)

        mac = d.pop("mac", UNSET)

        host_mac = d.pop("host_mac", UNSET)

        mtu = d.pop("mtu", UNSET)

        iommu = d.pop("iommu", UNSET)

        num_queues = d.pop("num_queues", UNSET)

        queue_size = d.pop("queue_size", UNSET)

        vhost_user = d.pop("vhost_user", UNSET)

        vhost_socket = d.pop("vhost_socket", UNSET)

        vhost_mode = d.pop("vhost_mode", UNSET)

        id = d.pop("id", UNSET)

        pci_segment = d.pop("pci_segment", UNSET)

        _rate_limiter_config = d.pop("rate_limiter_config", UNSET)
        rate_limiter_config: RateLimiterConfig | Unset
        if isinstance(_rate_limiter_config, Unset):
            rate_limiter_config = UNSET
        else:
            rate_limiter_config = RateLimiterConfig.from_dict(_rate_limiter_config)

        offload_tso = d.pop("offload_tso", UNSET)

        offload_ufo = d.pop("offload_ufo", UNSET)

        offload_csum = d.pop("offload_csum", UNSET)

        net_config = cls(
            tap=tap,
            ip=ip,
            mask=mask,
            mac=mac,
            host_mac=host_mac,
            mtu=mtu,
            iommu=iommu,
            num_queues=num_queues,
            queue_size=queue_size,
            vhost_user=vhost_user,
            vhost_socket=vhost_socket,
            vhost_mode=vhost_mode,
            id=id,
            pci_segment=pci_segment,
            rate_limiter_config=rate_limiter_config,
            offload_tso=offload_tso,
            offload_ufo=offload_ufo,
            offload_csum=offload_csum,
        )

        net_config.additional_properties = d
        return net_config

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

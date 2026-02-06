from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_limiter_config import RateLimiterConfig
    from ..models.virt_queue_affinity import VirtQueueAffinity


T = TypeVar("T", bound="DiskConfig")


@_attrs_define
class DiskConfig:
    """
    Attributes:
        path (str | Unset):
        readonly (bool | Unset):  Default: False.
        direct (bool | Unset):  Default: False.
        iommu (bool | Unset):  Default: False.
        num_queues (int | Unset):  Default: 1.
        queue_size (int | Unset):  Default: 128.
        vhost_user (bool | Unset):  Default: False.
        vhost_socket (str | Unset):
        rate_limiter_config (RateLimiterConfig | Unset): Defines an IO rate limiter with independent bytes/s and ops/s
            limits. Limits are defined by configuring each of the _bandwidth_ and _ops_ token buckets.
        pci_segment (int | Unset):
        id (str | Unset):
        serial (str | Unset):
        rate_limit_group (str | Unset):
        queue_affinity (list[VirtQueueAffinity] | Unset):
    """

    path: str | Unset = UNSET
    readonly: bool | Unset = False
    direct: bool | Unset = False
    iommu: bool | Unset = False
    num_queues: int | Unset = 1
    queue_size: int | Unset = 128
    vhost_user: bool | Unset = False
    vhost_socket: str | Unset = UNSET
    rate_limiter_config: RateLimiterConfig | Unset = UNSET
    pci_segment: int | Unset = UNSET
    id: str | Unset = UNSET
    serial: str | Unset = UNSET
    rate_limit_group: str | Unset = UNSET
    queue_affinity: list[VirtQueueAffinity] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        readonly = self.readonly

        direct = self.direct

        iommu = self.iommu

        num_queues = self.num_queues

        queue_size = self.queue_size

        vhost_user = self.vhost_user

        vhost_socket = self.vhost_socket

        rate_limiter_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate_limiter_config, Unset):
            rate_limiter_config = self.rate_limiter_config.to_dict()

        pci_segment = self.pci_segment

        id = self.id

        serial = self.serial

        rate_limit_group = self.rate_limit_group

        queue_affinity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.queue_affinity, Unset):
            queue_affinity = []
            for queue_affinity_item_data in self.queue_affinity:
                queue_affinity_item = queue_affinity_item_data.to_dict()
                queue_affinity.append(queue_affinity_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if readonly is not UNSET:
            field_dict["readonly"] = readonly
        if direct is not UNSET:
            field_dict["direct"] = direct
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
        if rate_limiter_config is not UNSET:
            field_dict["rate_limiter_config"] = rate_limiter_config
        if pci_segment is not UNSET:
            field_dict["pci_segment"] = pci_segment
        if id is not UNSET:
            field_dict["id"] = id
        if serial is not UNSET:
            field_dict["serial"] = serial
        if rate_limit_group is not UNSET:
            field_dict["rate_limit_group"] = rate_limit_group
        if queue_affinity is not UNSET:
            field_dict["queue_affinity"] = queue_affinity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_limiter_config import RateLimiterConfig
        from ..models.virt_queue_affinity import VirtQueueAffinity

        d = dict(src_dict)
        path = d.pop("path", UNSET)

        readonly = d.pop("readonly", UNSET)

        direct = d.pop("direct", UNSET)

        iommu = d.pop("iommu", UNSET)

        num_queues = d.pop("num_queues", UNSET)

        queue_size = d.pop("queue_size", UNSET)

        vhost_user = d.pop("vhost_user", UNSET)

        vhost_socket = d.pop("vhost_socket", UNSET)

        _rate_limiter_config = d.pop("rate_limiter_config", UNSET)
        rate_limiter_config: RateLimiterConfig | Unset
        if isinstance(_rate_limiter_config, Unset):
            rate_limiter_config = UNSET
        else:
            rate_limiter_config = RateLimiterConfig.from_dict(_rate_limiter_config)

        pci_segment = d.pop("pci_segment", UNSET)

        id = d.pop("id", UNSET)

        serial = d.pop("serial", UNSET)

        rate_limit_group = d.pop("rate_limit_group", UNSET)

        _queue_affinity = d.pop("queue_affinity", UNSET)
        queue_affinity: list[VirtQueueAffinity] | Unset = UNSET
        if _queue_affinity is not UNSET:
            queue_affinity = []
            for queue_affinity_item_data in _queue_affinity:
                queue_affinity_item = VirtQueueAffinity.from_dict(queue_affinity_item_data)

                queue_affinity.append(queue_affinity_item)

        disk_config = cls(
            path=path,
            readonly=readonly,
            direct=direct,
            iommu=iommu,
            num_queues=num_queues,
            queue_size=queue_size,
            vhost_user=vhost_user,
            vhost_socket=vhost_socket,
            rate_limiter_config=rate_limiter_config,
            pci_segment=pci_segment,
            id=id,
            serial=serial,
            rate_limit_group=rate_limit_group,
            queue_affinity=queue_affinity,
        )

        disk_config.additional_properties = d
        return disk_config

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

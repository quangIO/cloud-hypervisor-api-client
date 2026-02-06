from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cpu_affinity import CpuAffinity
    from ..models.cpu_features import CpuFeatures
    from ..models.cpu_topology import CpuTopology


T = TypeVar("T", bound="CpusConfig")


@_attrs_define
class CpusConfig:
    """
    Attributes:
        boot_vcpus (int):
        max_vcpus (int):
        topology (CpuTopology | Unset):
        kvm_hyperv (bool | Unset):  Default: False.
        max_phys_bits (int | Unset):
        affinity (list[CpuAffinity] | Unset):
        features (CpuFeatures | Unset):
    """

    boot_vcpus: int
    max_vcpus: int
    topology: CpuTopology | Unset = UNSET
    kvm_hyperv: bool | Unset = False
    max_phys_bits: int | Unset = UNSET
    affinity: list[CpuAffinity] | Unset = UNSET
    features: CpuFeatures | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        boot_vcpus = self.boot_vcpus

        max_vcpus = self.max_vcpus

        topology: dict[str, Any] | Unset = UNSET
        if not isinstance(self.topology, Unset):
            topology = self.topology.to_dict()

        kvm_hyperv = self.kvm_hyperv

        max_phys_bits = self.max_phys_bits

        affinity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.affinity, Unset):
            affinity = []
            for affinity_item_data in self.affinity:
                affinity_item = affinity_item_data.to_dict()
                affinity.append(affinity_item)

        features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "boot_vcpus": boot_vcpus,
                "max_vcpus": max_vcpus,
            }
        )
        if topology is not UNSET:
            field_dict["topology"] = topology
        if kvm_hyperv is not UNSET:
            field_dict["kvm_hyperv"] = kvm_hyperv
        if max_phys_bits is not UNSET:
            field_dict["max_phys_bits"] = max_phys_bits
        if affinity is not UNSET:
            field_dict["affinity"] = affinity
        if features is not UNSET:
            field_dict["features"] = features

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cpu_affinity import CpuAffinity
        from ..models.cpu_features import CpuFeatures
        from ..models.cpu_topology import CpuTopology

        d = dict(src_dict)
        boot_vcpus = d.pop("boot_vcpus")

        max_vcpus = d.pop("max_vcpus")

        _topology = d.pop("topology", UNSET)
        topology: CpuTopology | Unset
        if isinstance(_topology, Unset):
            topology = UNSET
        else:
            topology = CpuTopology.from_dict(_topology)

        kvm_hyperv = d.pop("kvm_hyperv", UNSET)

        max_phys_bits = d.pop("max_phys_bits", UNSET)

        _affinity = d.pop("affinity", UNSET)
        affinity: list[CpuAffinity] | Unset = UNSET
        if _affinity is not UNSET:
            affinity = []
            for affinity_item_data in _affinity:
                affinity_item = CpuAffinity.from_dict(affinity_item_data)

                affinity.append(affinity_item)

        _features = d.pop("features", UNSET)
        features: CpuFeatures | Unset
        if isinstance(_features, Unset):
            features = UNSET
        else:
            features = CpuFeatures.from_dict(_features)

        cpus_config = cls(
            boot_vcpus=boot_vcpus,
            max_vcpus=max_vcpus,
            topology=topology,
            kvm_hyperv=kvm_hyperv,
            max_phys_bits=max_phys_bits,
            affinity=affinity,
            features=features,
        )

        cpus_config.additional_properties = d
        return cpus_config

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

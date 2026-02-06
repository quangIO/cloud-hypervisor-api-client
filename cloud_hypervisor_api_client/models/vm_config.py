from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.balloon_config import BalloonConfig
    from ..models.console_config import ConsoleConfig
    from ..models.cpus_config import CpusConfig
    from ..models.debug_console_config import DebugConsoleConfig
    from ..models.device_config import DeviceConfig
    from ..models.disk_config import DiskConfig
    from ..models.fs_config import FsConfig
    from ..models.landlock_config import LandlockConfig
    from ..models.memory_config import MemoryConfig
    from ..models.net_config import NetConfig
    from ..models.numa_config import NumaConfig
    from ..models.payload_config import PayloadConfig
    from ..models.pci_segment_config import PciSegmentConfig
    from ..models.platform_config import PlatformConfig
    from ..models.pmem_config import PmemConfig
    from ..models.rate_limit_group_config import RateLimitGroupConfig
    from ..models.rng_config import RngConfig
    from ..models.tpm_config import TpmConfig
    from ..models.vdpa_config import VdpaConfig
    from ..models.vsock_config import VsockConfig


T = TypeVar("T", bound="VmConfig")


@_attrs_define
class VmConfig:
    """Virtual machine configuration

    Attributes:
        payload (PayloadConfig): Payloads to boot in guest
        cpus (CpusConfig | Unset):
        memory (MemoryConfig | Unset):
        rate_limit_groups (list[RateLimitGroupConfig] | Unset):
        disks (list[DiskConfig] | Unset):
        net (list[NetConfig] | Unset):
        rng (RngConfig | Unset):
        balloon (BalloonConfig | Unset):
        fs (list[FsConfig] | Unset):
        pmem (list[PmemConfig] | Unset):
        serial (ConsoleConfig | Unset):
        console (ConsoleConfig | Unset):
        debug_console (DebugConsoleConfig | Unset):
        devices (list[DeviceConfig] | Unset):
        vdpa (list[VdpaConfig] | Unset):
        vsock (VsockConfig | Unset):
        numa (list[NumaConfig] | Unset):
        iommu (bool | Unset):  Default: False.
        watchdog (bool | Unset):  Default: False.
        pvpanic (bool | Unset):  Default: False.
        pci_segments (list[PciSegmentConfig] | Unset):
        platform (PlatformConfig | Unset):
        tpm (TpmConfig | Unset):
        landlock_enable (bool | Unset):  Default: False.
        landlock_rules (list[LandlockConfig] | Unset):
    """

    payload: PayloadConfig
    cpus: CpusConfig | Unset = UNSET
    memory: MemoryConfig | Unset = UNSET
    rate_limit_groups: list[RateLimitGroupConfig] | Unset = UNSET
    disks: list[DiskConfig] | Unset = UNSET
    net: list[NetConfig] | Unset = UNSET
    rng: RngConfig | Unset = UNSET
    balloon: BalloonConfig | Unset = UNSET
    fs: list[FsConfig] | Unset = UNSET
    pmem: list[PmemConfig] | Unset = UNSET
    serial: ConsoleConfig | Unset = UNSET
    console: ConsoleConfig | Unset = UNSET
    debug_console: DebugConsoleConfig | Unset = UNSET
    devices: list[DeviceConfig] | Unset = UNSET
    vdpa: list[VdpaConfig] | Unset = UNSET
    vsock: VsockConfig | Unset = UNSET
    numa: list[NumaConfig] | Unset = UNSET
    iommu: bool | Unset = False
    watchdog: bool | Unset = False
    pvpanic: bool | Unset = False
    pci_segments: list[PciSegmentConfig] | Unset = UNSET
    platform: PlatformConfig | Unset = UNSET
    tpm: TpmConfig | Unset = UNSET
    landlock_enable: bool | Unset = False
    landlock_rules: list[LandlockConfig] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payload = self.payload.to_dict()

        cpus: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cpus, Unset):
            cpus = self.cpus.to_dict()

        memory: dict[str, Any] | Unset = UNSET
        if not isinstance(self.memory, Unset):
            memory = self.memory.to_dict()

        rate_limit_groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rate_limit_groups, Unset):
            rate_limit_groups = []
            for rate_limit_groups_item_data in self.rate_limit_groups:
                rate_limit_groups_item = rate_limit_groups_item_data.to_dict()
                rate_limit_groups.append(rate_limit_groups_item)

        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        net: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = []
            for net_item_data in self.net:
                net_item = net_item_data.to_dict()
                net.append(net_item)

        rng: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rng, Unset):
            rng = self.rng.to_dict()

        balloon: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balloon, Unset):
            balloon = self.balloon.to_dict()

        fs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fs, Unset):
            fs = []
            for fs_item_data in self.fs:
                fs_item = fs_item_data.to_dict()
                fs.append(fs_item)

        pmem: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pmem, Unset):
            pmem = []
            for pmem_item_data in self.pmem:
                pmem_item = pmem_item_data.to_dict()
                pmem.append(pmem_item)

        serial: dict[str, Any] | Unset = UNSET
        if not isinstance(self.serial, Unset):
            serial = self.serial.to_dict()

        console: dict[str, Any] | Unset = UNSET
        if not isinstance(self.console, Unset):
            console = self.console.to_dict()

        debug_console: dict[str, Any] | Unset = UNSET
        if not isinstance(self.debug_console, Unset):
            debug_console = self.debug_console.to_dict()

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        vdpa: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.vdpa, Unset):
            vdpa = []
            for vdpa_item_data in self.vdpa:
                vdpa_item = vdpa_item_data.to_dict()
                vdpa.append(vdpa_item)

        vsock: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vsock, Unset):
            vsock = self.vsock.to_dict()

        numa: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.numa, Unset):
            numa = []
            for numa_item_data in self.numa:
                numa_item = numa_item_data.to_dict()
                numa.append(numa_item)

        iommu = self.iommu

        watchdog = self.watchdog

        pvpanic = self.pvpanic

        pci_segments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pci_segments, Unset):
            pci_segments = []
            for pci_segments_item_data in self.pci_segments:
                pci_segments_item = pci_segments_item_data.to_dict()
                pci_segments.append(pci_segments_item)

        platform: dict[str, Any] | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.to_dict()

        tpm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tpm, Unset):
            tpm = self.tpm.to_dict()

        landlock_enable = self.landlock_enable

        landlock_rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.landlock_rules, Unset):
            landlock_rules = []
            for landlock_rules_item_data in self.landlock_rules:
                landlock_rules_item = landlock_rules_item_data.to_dict()
                landlock_rules.append(landlock_rules_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "payload": payload,
            }
        )
        if cpus is not UNSET:
            field_dict["cpus"] = cpus
        if memory is not UNSET:
            field_dict["memory"] = memory
        if rate_limit_groups is not UNSET:
            field_dict["rate_limit_groups"] = rate_limit_groups
        if disks is not UNSET:
            field_dict["disks"] = disks
        if net is not UNSET:
            field_dict["net"] = net
        if rng is not UNSET:
            field_dict["rng"] = rng
        if balloon is not UNSET:
            field_dict["balloon"] = balloon
        if fs is not UNSET:
            field_dict["fs"] = fs
        if pmem is not UNSET:
            field_dict["pmem"] = pmem
        if serial is not UNSET:
            field_dict["serial"] = serial
        if console is not UNSET:
            field_dict["console"] = console
        if debug_console is not UNSET:
            field_dict["debug_console"] = debug_console
        if devices is not UNSET:
            field_dict["devices"] = devices
        if vdpa is not UNSET:
            field_dict["vdpa"] = vdpa
        if vsock is not UNSET:
            field_dict["vsock"] = vsock
        if numa is not UNSET:
            field_dict["numa"] = numa
        if iommu is not UNSET:
            field_dict["iommu"] = iommu
        if watchdog is not UNSET:
            field_dict["watchdog"] = watchdog
        if pvpanic is not UNSET:
            field_dict["pvpanic"] = pvpanic
        if pci_segments is not UNSET:
            field_dict["pci_segments"] = pci_segments
        if platform is not UNSET:
            field_dict["platform"] = platform
        if tpm is not UNSET:
            field_dict["tpm"] = tpm
        if landlock_enable is not UNSET:
            field_dict["landlock_enable"] = landlock_enable
        if landlock_rules is not UNSET:
            field_dict["landlock_rules"] = landlock_rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.balloon_config import BalloonConfig
        from ..models.console_config import ConsoleConfig
        from ..models.cpus_config import CpusConfig
        from ..models.debug_console_config import DebugConsoleConfig
        from ..models.device_config import DeviceConfig
        from ..models.disk_config import DiskConfig
        from ..models.fs_config import FsConfig
        from ..models.landlock_config import LandlockConfig
        from ..models.memory_config import MemoryConfig
        from ..models.net_config import NetConfig
        from ..models.numa_config import NumaConfig
        from ..models.payload_config import PayloadConfig
        from ..models.pci_segment_config import PciSegmentConfig
        from ..models.platform_config import PlatformConfig
        from ..models.pmem_config import PmemConfig
        from ..models.rate_limit_group_config import RateLimitGroupConfig
        from ..models.rng_config import RngConfig
        from ..models.tpm_config import TpmConfig
        from ..models.vdpa_config import VdpaConfig
        from ..models.vsock_config import VsockConfig

        d = dict(src_dict)
        payload = PayloadConfig.from_dict(d.pop("payload"))

        _cpus = d.pop("cpus", UNSET)
        cpus: CpusConfig | Unset
        if isinstance(_cpus, Unset):
            cpus = UNSET
        else:
            cpus = CpusConfig.from_dict(_cpus)

        _memory = d.pop("memory", UNSET)
        memory: MemoryConfig | Unset
        if isinstance(_memory, Unset):
            memory = UNSET
        else:
            memory = MemoryConfig.from_dict(_memory)

        _rate_limit_groups = d.pop("rate_limit_groups", UNSET)
        rate_limit_groups: list[RateLimitGroupConfig] | Unset = UNSET
        if _rate_limit_groups is not UNSET:
            rate_limit_groups = []
            for rate_limit_groups_item_data in _rate_limit_groups:
                rate_limit_groups_item = RateLimitGroupConfig.from_dict(rate_limit_groups_item_data)

                rate_limit_groups.append(rate_limit_groups_item)

        _disks = d.pop("disks", UNSET)
        disks: list[DiskConfig] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = DiskConfig.from_dict(disks_item_data)

                disks.append(disks_item)

        _net = d.pop("net", UNSET)
        net: list[NetConfig] | Unset = UNSET
        if _net is not UNSET:
            net = []
            for net_item_data in _net:
                net_item = NetConfig.from_dict(net_item_data)

                net.append(net_item)

        _rng = d.pop("rng", UNSET)
        rng: RngConfig | Unset
        if isinstance(_rng, Unset):
            rng = UNSET
        else:
            rng = RngConfig.from_dict(_rng)

        _balloon = d.pop("balloon", UNSET)
        balloon: BalloonConfig | Unset
        if isinstance(_balloon, Unset):
            balloon = UNSET
        else:
            balloon = BalloonConfig.from_dict(_balloon)

        _fs = d.pop("fs", UNSET)
        fs: list[FsConfig] | Unset = UNSET
        if _fs is not UNSET:
            fs = []
            for fs_item_data in _fs:
                fs_item = FsConfig.from_dict(fs_item_data)

                fs.append(fs_item)

        _pmem = d.pop("pmem", UNSET)
        pmem: list[PmemConfig] | Unset = UNSET
        if _pmem is not UNSET:
            pmem = []
            for pmem_item_data in _pmem:
                pmem_item = PmemConfig.from_dict(pmem_item_data)

                pmem.append(pmem_item)

        _serial = d.pop("serial", UNSET)
        serial: ConsoleConfig | Unset
        if isinstance(_serial, Unset):
            serial = UNSET
        else:
            serial = ConsoleConfig.from_dict(_serial)

        _console = d.pop("console", UNSET)
        console: ConsoleConfig | Unset
        if isinstance(_console, Unset):
            console = UNSET
        else:
            console = ConsoleConfig.from_dict(_console)

        _debug_console = d.pop("debug_console", UNSET)
        debug_console: DebugConsoleConfig | Unset
        if isinstance(_debug_console, Unset):
            debug_console = UNSET
        else:
            debug_console = DebugConsoleConfig.from_dict(_debug_console)

        _devices = d.pop("devices", UNSET)
        devices: list[DeviceConfig] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = DeviceConfig.from_dict(devices_item_data)

                devices.append(devices_item)

        _vdpa = d.pop("vdpa", UNSET)
        vdpa: list[VdpaConfig] | Unset = UNSET
        if _vdpa is not UNSET:
            vdpa = []
            for vdpa_item_data in _vdpa:
                vdpa_item = VdpaConfig.from_dict(vdpa_item_data)

                vdpa.append(vdpa_item)

        _vsock = d.pop("vsock", UNSET)
        vsock: VsockConfig | Unset
        if isinstance(_vsock, Unset):
            vsock = UNSET
        else:
            vsock = VsockConfig.from_dict(_vsock)

        _numa = d.pop("numa", UNSET)
        numa: list[NumaConfig] | Unset = UNSET
        if _numa is not UNSET:
            numa = []
            for numa_item_data in _numa:
                numa_item = NumaConfig.from_dict(numa_item_data)

                numa.append(numa_item)

        iommu = d.pop("iommu", UNSET)

        watchdog = d.pop("watchdog", UNSET)

        pvpanic = d.pop("pvpanic", UNSET)

        _pci_segments = d.pop("pci_segments", UNSET)
        pci_segments: list[PciSegmentConfig] | Unset = UNSET
        if _pci_segments is not UNSET:
            pci_segments = []
            for pci_segments_item_data in _pci_segments:
                pci_segments_item = PciSegmentConfig.from_dict(pci_segments_item_data)

                pci_segments.append(pci_segments_item)

        _platform = d.pop("platform", UNSET)
        platform: PlatformConfig | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = PlatformConfig.from_dict(_platform)

        _tpm = d.pop("tpm", UNSET)
        tpm: TpmConfig | Unset
        if isinstance(_tpm, Unset):
            tpm = UNSET
        else:
            tpm = TpmConfig.from_dict(_tpm)

        landlock_enable = d.pop("landlock_enable", UNSET)

        _landlock_rules = d.pop("landlock_rules", UNSET)
        landlock_rules: list[LandlockConfig] | Unset = UNSET
        if _landlock_rules is not UNSET:
            landlock_rules = []
            for landlock_rules_item_data in _landlock_rules:
                landlock_rules_item = LandlockConfig.from_dict(landlock_rules_item_data)

                landlock_rules.append(landlock_rules_item)

        vm_config = cls(
            payload=payload,
            cpus=cpus,
            memory=memory,
            rate_limit_groups=rate_limit_groups,
            disks=disks,
            net=net,
            rng=rng,
            balloon=balloon,
            fs=fs,
            pmem=pmem,
            serial=serial,
            console=console,
            debug_console=debug_console,
            devices=devices,
            vdpa=vdpa,
            vsock=vsock,
            numa=numa,
            iommu=iommu,
            watchdog=watchdog,
            pvpanic=pvpanic,
            pci_segments=pci_segments,
            platform=platform,
            tpm=tpm,
            landlock_enable=landlock_enable,
            landlock_rules=landlock_rules,
        )

        vm_config.additional_properties = d
        return vm_config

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

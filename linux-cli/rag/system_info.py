"""OS-/Hardware-Info für den [System]-Block im Prompt.

Stdlib-only und exception-frei: nicht ermittelbare Felder bleiben leer.
Liest bewusst keine PII (kein Hostname, Nutzername, MAC, $HOME-Pfade).
"""

from __future__ import annotations

import os
import platform
import re
import shutil
import subprocess
from dataclasses import asdict, dataclass, field
from pathlib import Path


PACKAGE_MANAGERS = ["apt", "dnf", "yum", "pacman", "zypper", "snap", "flatpak", "brew"]


@dataclass
class SystemInfo:
    os_name: str = ""
    os_family: str = ""
    kernel: str = ""
    architecture: str = ""
    cpu_model: str = ""
    cpu_threads: int = 0
    ram_gb: float = 0.0
    desktop: str = ""
    shell: str = ""
    language: str = ""
    package_managers: list[str] = field(default_factory=list)
    overridden: bool = False

    def is_meaningful(self) -> bool:
        return any([self.os_name, self.os_family, self.cpu_model, self.ram_gb])


def collect(overrides: dict | None = None) -> SystemInfo:
    info = SystemInfo()
    info.os_family = platform.system()
    info.kernel = platform.release()
    info.architecture = platform.machine()
    info.cpu_threads = os.cpu_count() or 0
    info.ram_gb = _ram_gb()
    info.shell = _basename(os.environ.get("SHELL", ""))
    info.language = os.environ.get("LANG", "")

    if info.os_family == "Linux":
        info.os_name = _linux_distro() or "Linux (unbekannte Distribution)"
        info.cpu_model = _cpu_model_linux()
        info.desktop = _desktop_linux()
    elif info.os_family == "Darwin":
        ver = platform.mac_ver()[0]
        info.os_name = f"macOS {ver}".strip()
        info.cpu_model = _run(["sysctl", "-n", "machdep.cpu.brand_string"])
        info.desktop = "Aqua (macOS)"
    elif info.os_family == "Windows":
        info.os_name = f"Windows {platform.release()}"
        info.cpu_model = platform.processor()
        info.desktop = "Windows Desktop"
    else:
        info.os_name = info.os_family or "Unbekannt"

    info.package_managers = [p for p in PACKAGE_MANAGERS if shutil.which(p)]

    if overrides:
        info = _apply_overrides(info, overrides)
    return info


def _ram_gb() -> float:
    # os.sysconf fehlt auf Windows.
    try:
        pages = os.sysconf("SC_PHYS_PAGES")
        page_size = os.sysconf("SC_PAGE_SIZE")
        return round(pages * page_size / 1024**3, 1)
    except (AttributeError, ValueError, OSError):
        return 0.0


def _linux_distro() -> str:
    osr = Path("/etc/os-release")
    if not osr.exists():
        return ""
    fields: dict[str, str] = {}
    for line in osr.read_text(encoding="utf-8", errors="ignore").splitlines():
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        fields[k.strip()] = v.strip().strip('"')
    return fields.get("PRETTY_NAME") or fields.get("NAME") or ""


def _cpu_model_linux() -> str:
    cpuinfo = Path("/proc/cpuinfo")
    if not cpuinfo.exists():
        return ""
    for line in cpuinfo.read_text(encoding="utf-8", errors="ignore").splitlines():
        m = re.match(r"model name\s*:\s*(.+)", line)
        if m:
            return re.sub(r"\s+", " ", m.group(1).strip())
    return ""


def _desktop_linux() -> str:
    de = os.environ.get("XDG_CURRENT_DESKTOP") or os.environ.get("DESKTOP_SESSION") or ""
    session_type = os.environ.get("XDG_SESSION_TYPE", "")
    if not de:
        return ""
    return f"{de} ({session_type})" if session_type else de


def _basename(p: str) -> str:
    return os.path.basename(p) if p else ""


def _run(cmd: list[str]) -> str:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=2, check=False)
        return out.stdout.strip()
    except (FileNotFoundError, subprocess.SubprocessError):
        return ""


def _apply_overrides(info: SystemInfo, overrides: dict) -> SystemInfo:
    data = asdict(info)
    for k, v in (overrides or {}).items():
        if k in data:
            data[k] = v
    data["overridden"] = True
    return SystemInfo(**data)


def format_block(info: SystemInfo) -> str:
    if not info.is_meaningful():
        return ""

    label = "[System der:des Nutzer:in"
    if info.overridden:
        label += " — manuell konfiguriert"
    label += "]"

    rows: list[tuple[str, str]] = []
    if info.os_name:
        rows.append(("Betriebssystem", info.os_name))
    if info.kernel:
        rows.append(("Kernel", info.kernel))
    if info.architecture:
        rows.append(("Architektur", info.architecture))
    if info.cpu_model or info.cpu_threads:
        cpu = info.cpu_model or "unbekannt"
        if info.cpu_threads:
            cpu += f" ({info.cpu_threads} Threads)"
        rows.append(("CPU", cpu))
    if info.ram_gb:
        rows.append(("RAM", f"{info.ram_gb:.1f} GB"))
    if info.desktop:
        rows.append(("Desktop", info.desktop))
    if info.shell:
        rows.append(("Shell", info.shell))
    if info.language:
        rows.append(("Sprache", info.language))
    if info.package_managers:
        rows.append(("Verfügbare Paketmanager", ", ".join(info.package_managers)))

    width = max(len(k) for k, _ in rows)
    lines = [label]
    for k, v in rows:
        lines.append(f"  {k:<{width}}  {v}")
    return "\n".join(lines)

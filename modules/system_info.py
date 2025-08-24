from dataclasses import dataclass
from typing import Optional, List

@dataclass
class SystemInfo:
    """Clase para estructurar la información del sistema."""
    hostname: str
    local_ip: str
    public_ip: str
    username: str
    os_info: str
    windows_product: str
    windows_build: str
    cpu_info: str
    total_ram_gb: float
    available_ram_gb: float
    ram_usage_percent: float
    total_disk_gb: float
    used_disk_gb: float
    free_disk_gb: float
    disk_usage_percent: float
    network_interfaces: List[str]
    boot_time: str
    uptime_hours: float
    current_timestamp: str
    python_version: str
    architecture: str
    processor_count: int
    timezone: str
    error_messages: List[str]
    sensitive_data_collected: bool = False
    environment_variables: Optional[List[str]] = None
    running_processes: Optional[List[str]] = None
    installed_software: Optional[List[str]] = None
    browser_profiles: Optional[List[str]] = None
    recent_documents: Optional[List[str]] = None
    network_connections: Optional[List[str]] = None
    windows_registry_keys: Optional[List[str]] = None
    browser_history: Optional[List[str]] = None
    saved_gmail_accounts: Optional[List[str]] = None
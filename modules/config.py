from pathlib import Path
import winreg

# Configuraciones generales
VAULT_DIR = "vault"
LOG_FILE = "system_collector.log"
MAX_ENV_VARS = 50
MAX_PROCESSES = 100
MAX_SOFTWARE = 50
MAX_RECENT_DOCS = 20
MAX_NETWORK_CONNECTIONS = 30

# Variables de entorno sensibles a censurar
DANGEROUS_VARS = ['PASSWORD', 'SECRET', 'KEY', 'TOKEN', 'PASS']

# Claves de registro seguras
SAFE_REGISTRY_KEYS = [
    (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion", "ProgramFilesDir"),
    (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders", "Desktop"),
    (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\TimeZoneInformation", "TimeZoneKeyName"),
]
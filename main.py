import logging
from datetime import datetime
import sys
import os
from pathlib import Path
from modules.collector import SystemInfoCollector
from modules.exporter import DataExporter
from modules.vault_manager import VaultManager
from modules.consent import get_user_consent
from modules.config import VAULT_DIR, LOG_FILE

# Colores ANSI para terminal
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    
    # Colores básicos
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Colores brillantes
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Fondos
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def clear_screen():
    """Limpia la pantalla según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Muestra el banner principal de la aplicación."""
    banner = f"""
{Colors.BRIGHT_CYAN}
   ██████╗██╗   ██╗██████╗ ███████╗██████╗      ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗
  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗     ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║
  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝     ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║
  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗     ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║
  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║     ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║
   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝     ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝
{Colors.RESET}
{Colors.BRIGHT_GREEN}╔══════════════════════════════════════════════════════════════════════════════════════════╗{Colors.RESET}
{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE}                         🔍 SISTEMA DE RECONOCIMIENTO AVANZADO 🔍                         {Colors.BRIGHT_GREEN}║{Colors.RESET}
{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE}                              Versión 2.0 - Kali Edition                                  {Colors.BRIGHT_GREEN}║{Colors.RESET}
{Colors.BRIGHT_GREEN}║{Colors.DIM}                          Herramienta de Recolección de Información                       {Colors.BRIGHT_GREEN}║{Colors.RESET}
{Colors.BRIGHT_GREEN}╚══════════════════════════════════════════════════════════════════════════════════════════╝{Colors.RESET}

{Colors.BRIGHT_RED}[!]{Colors.BRIGHT_YELLOW} ADVERTENCIA: {Colors.WHITE}Esta herramienta puede recolectar información sensible del sistema{Colors.RESET}
{Colors.BRIGHT_BLUE}[i]{Colors.BRIGHT_CYAN} PROPÓSITO: {Colors.WHITE}Solo para fines educativos y diagnóstico autorizado{Colors.RESET}
{Colors.BRIGHT_GREEN}[✓]{Colors.BRIGHT_GREEN} SEGURIDAD: {Colors.WHITE}Datos almacenados localmente con consentimiento explícito{Colors.RESET}
"""
    print(banner)

def print_separator(char="═", length=90, color=Colors.BRIGHT_GREEN):
    """Imprime un separador decorativo."""
    print(f"{color}{char * length}{Colors.RESET}")

def print_step_header(step_number, title, icon="🔧"):
    """Imprime el header de cada paso con estilo."""
    print(f"\n{Colors.BRIGHT_GREEN}╔{'═' * 88}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} {icon} PASO {step_number}: {title:<76} {Colors.BRIGHT_GREEN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_GREEN}╚{'═' * 88}╝{Colors.RESET}")

def print_status(status_type, message):
    """Imprime mensajes de estado con colores específicos."""
    icons = {
        "info": f"{Colors.BRIGHT_BLUE}[i]{Colors.RESET}",
        "success": f"{Colors.BRIGHT_GREEN}[✓]{Colors.RESET}",
        "warning": f"{Colors.BRIGHT_YELLOW}[!]{Colors.RESET}",
        "error": f"{Colors.BRIGHT_RED}[✗]{Colors.RESET}",
        "process": f"{Colors.BRIGHT_CYAN}[~]{Colors.RESET}",
        "security": f"{Colors.BRIGHT_RED}[🛡]{Colors.RESET}"
    }
    
    icon = icons.get(status_type, f"{Colors.WHITE}[•]{Colors.RESET}")
    print(f"  {icon} {Colors.WHITE}{message}{Colors.RESET}")

def print_loading_animation():
    """Muestra una animación de carga simple."""
    import time
    
    chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    for i in range(20):
        char = chars[i % len(chars)]
        print(f"\r{Colors.BRIGHT_CYAN}  {char} Inicializando sistema...{Colors.RESET}", end="", flush=True)
        time.sleep(0.1)
    print(f"\r{Colors.BRIGHT_GREEN}  ✓ Sistema inicializado correctamente{Colors.RESET}")

def print_file_info(file_path, file_type, is_sensitive=False):
    """Imprime información de archivos generados con estilo."""
    file_icon = {
        "TXT": "📄",
        "JSON": "📊", 
        "HISTORY": "🌐"
    }.get(file_type, "📁")
    
    status_color = Colors.BRIGHT_RED if is_sensitive else Colors.BRIGHT_GREEN
    sensitive_marker = f" {Colors.BRIGHT_RED}[SENSIBLE]{Colors.RESET}" if is_sensitive else ""
    
    print(f"  {status_color}►{Colors.RESET} {file_icon} {Colors.BRIGHT_WHITE}{file_path.name}{Colors.RESET}{sensitive_marker}")
    print(f"    {Colors.DIM}Ubicación: {file_path}{Colors.RESET}")

def show_security_warning():
    """Muestra advertencia de seguridad con estilo destacado."""
    warning_box = f"""
{Colors.BRIGHT_RED}╔{'═' * 88}╗{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_YELLOW}  ⚠️  ADVERTENCIA CRÍTICA DE SEGURIDAD ⚠️{Colors.BRIGHT_RED:<54}║{Colors.RESET}
{Colors.BRIGHT_RED}╠{'═' * 88}╣{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}  🔒 ARCHIVOS CON INFORMACIÓN SENSIBLE GENERADOS                             {Colors.BRIGHT_RED}           ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}                                                                            {Colors.BRIGHT_RED}            ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}  📋 MEDIDAS DE SEGURIDAD RECOMENDADAS:                                     {Colors.BRIGHT_RED}           ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}     • 🛡️  Protege estos archivos con permisos restrictivos                 {Colors.BRIGHT_RED}           ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}     • 🔐 No los compartas sin extrema precaución                          {Colors.BRIGHT_RED}              ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}     • 🗑️  Elimínalos cuando no los necesites                              {Colors.BRIGHT_RED}             ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}     • 🧹 La próxima ejecución los eliminará automáticamente               {Colors.BRIGHT_RED}             ║{Colors.RESET}
{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE}     • 💾 Si necesitas conservarlos, cópialos fuera de 'vault'              {Colors.BRIGHT_RED}            ║{Colors.RESET}
{Colors.BRIGHT_RED}╚{'═' * 88}╝{Colors.RESET}
"""
    print(warning_box)

def show_completion_summary(txt_path, json_path, history_path, system_info):
    """Muestra un resumen final con estadísticas."""
    print(f"\n{Colors.BRIGHT_GREEN}╔{'═' * 88}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} 🎉 OPERACIÓN COMPLETADA EXITOSAMENTE{Colors.BRIGHT_GREEN:<56}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_GREEN}╚{'═' * 88}╝{Colors.RESET}")
    
    print(f"\n{Colors.BRIGHT_CYAN}📁 ARCHIVOS GENERADOS:{Colors.RESET}")
    print_file_info(txt_path, "TXT", system_info.sensitive_data_collected)
    print_file_info(json_path, "JSON", system_info.sensitive_data_collected)
    print_file_info(history_path, "HISTORY", system_info.sensitive_data_collected)
    
    # Estadísticas
    print(f"\n{Colors.BRIGHT_CYAN}📊 ESTADÍSTICAS DE RECOLECCIÓN:{Colors.RESET}")
    
    if hasattr(system_info, 'browser_history') and system_info.browser_history:
        history_count = len([h for h in system_info.browser_history if 'Cuenta de Gmail' not in h and ': No se' not in h and ': Error' not in h])
        print_status("info", f"Entradas de historial: {history_count}")
    
    if hasattr(system_info, 'saved_gmail_accounts') and system_info.saved_gmail_accounts:
        gmail_count = len([g for g in system_info.saved_gmail_accounts if 'Cuenta de Gmail' in g])
        print_status("info", f"Cuentas de Gmail encontradas: {gmail_count}")
    
    if system_info.error_messages:
        print_status("warning", f"Advertencias encontradas: {len(system_info.error_messages)}")
    
    # Modo de recolección
    collection_mode = "BÁSICA + SENSIBLE" if system_info.sensitive_data_collected else "BÁSICA"
    print_status("info", f"Modo de recolección: {collection_mode}")

def show_next_execution_info():
    """Muestra información sobre la próxima ejecución."""
    print(f"\n{Colors.BRIGHT_BLUE}╔{'═' * 88}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} 🔄 INFORMACIÓN PARA PRÓXIMA EJECUCIÓN{Colors.BRIGHT_BLUE:<55}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}╠{'═' * 88}╣{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  🧹 Los archivos generados se eliminarán automáticamente                   {Colors.BRIGHT_BLUE}            ║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  🔒 Esto protege tu privacidad y evita acumulación de datos               {Colors.BRIGHT_BLUE}             ║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  💡 Si necesitas conservar archivos, cópialos fuera de 'vault'            {Colors.BRIGHT_BLUE}             ║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}╚{'═' * 88}╝{Colors.RESET}") 

def main():
    """Función principal para coordinar la recolección y exportación de datos."""
    try:
        # Limpiar pantalla e inicializar
        clear_screen()
        print_banner()
        print_loading_animation()
        
        # PASO 1: Gestión de Seguridad y Privacidad
        print_step_header(1, "GESTIÓN DE SEGURIDAD Y PRIVACIDAD", "🔐")
        
        # Usar el directorio de main.py como base para la carpeta vault
        vault_dir = Path(__file__).parent / VAULT_DIR
        vault_manager = VaultManager(vault_dir=str(vault_dir))
        
        print_status("process", "Inicializando gestor de seguridad...")
        
        if not vault_manager.clean_vault_with_confirmation():
            print_status("error", "Error durante la limpieza del vault. Abortando por seguridad.")
            return
        
        print_status("success", "Vault limpiado correctamente")
        
        # PASO 2: Consentimiento del Usuario
        print_step_header(2, "VERIFICACIÓN DE CONSENTIMIENTO DEL USUARIO", "🤝")
        
        print_status("process", "Solicitando consentimiento del usuario...")
        basic_consent, sensitive_consent = get_user_consent()
        
        if not basic_consent:
            print_status("warning", "Operación cancelada por el usuario.")
            return
        
        collection_mode = "BÁSICA + SENSIBLE" if sensitive_consent else "BÁSICA"
        print_status("success", f"Consentimiento otorgado - Modo: {collection_mode}")
        
        # PASO 3: Recolección de Información
        print_step_header(3, f"RECOLECTANDO INFORMACIÓN (MODO: {collection_mode})", "🔍")
        
        print_status("process", "Inicializando módulos de recolección...")
        collector = SystemInfoCollector(timeout=10, collect_sensitive=sensitive_consent)
        exporter = DataExporter(vault_dir=str(vault_dir))
        
        print_status("process", "Recolectando información del sistema...")
        system_info = collector.collect_all_info()
        print_status("success", "Información recolectada correctamente")
        
        # PASO 4: Generación de Archivos
        print_step_header(4, "GENERANDO Y GUARDANDO ARCHIVOS", "💾")
        
        print_status("process", "Generando archivo TXT...")
        txt_path = exporter.save_as_txt(system_info)
        print_status("success", f"Archivo TXT generado: {txt_path.name}")
        
        print_status("process", "Generando archivo JSON...")
        json_path = exporter.save_as_json(system_info)
        print_status("success", f"Archivo JSON generado: {json_path.name}")
        
        print_status("process", "Generando archivo de historial...")
        history_path = exporter.save_history_txt(system_info)
        print_status("success", f"Archivo de historial generado: {history_path.name}")
        
        # Mostrar resumen final
        show_completion_summary(txt_path, json_path, history_path, system_info)
        
        # Mostrar advertencia de seguridad si hay datos sensibles
        if system_info.sensitive_data_collected:
            show_security_warning()
        
        # Mostrar información adicional
        if system_info.error_messages:
            print(f"\n{Colors.BRIGHT_YELLOW}⚠️  ADVERTENCIAS ENCONTRADAS:{Colors.RESET}")
            print_status("warning", f"Se encontraron {len(system_info.error_messages)} advertencias.")
            print_status("info", f"Consulta el archivo de log para más detalles: {LOG_FILE}")
        
        # Información para próxima ejecución
        show_next_execution_info()
        
        # Ubicación final
        print(f"\n{Colors.BRIGHT_MAGENTA}📍 UBICACIÓN FINAL:{Colors.RESET}")
        print_status("info", f"Todos los archivos guardados en: {Colors.BRIGHT_WHITE}{exporter.vault_dir}{Colors.RESET}")
        
        print(f"\n{Colors.BRIGHT_GREEN}{'═' * 90}{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}🎯 MISIÓN COMPLETADA - CYBER RECON FINALIZADO 🎯{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}{'═' * 90}{Colors.RESET}\n")
        
    except KeyboardInterrupt:
        print(f"\n\n{Colors.BRIGHT_RED}╔{'═' * 60}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} ⚠️  OPERACIÓN CANCELADA POR EL USUARIO (Ctrl+C) {Colors.BRIGHT_RED}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}╚{'═' * 60}╝{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error crítico en main: {str(e)}", exc_info=True)
        print(f"\n{Colors.BRIGHT_RED}╔{'═' * 70}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} ❌ ERROR CRÍTICO EN EL SISTEMA {Colors.BRIGHT_RED}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}╠{'═' * 70}╣{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} Error: {str(e):<50} {Colors.BRIGHT_RED}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} Detalles registrados en: {LOG_FILE:<35} {Colors.BRIGHT_RED}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}╚{'═' * 70}╝{Colors.RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()
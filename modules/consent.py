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
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'

def print_separator(char="═", length=80, color=Colors.BRIGHT_GREEN):
    """Imprime un separador decorativo."""
    print(f"{color}{char * length}{Colors.RESET}")

def print_danger_box(title, content_lines):
    """Imprime una caja de peligro estilizada."""
    box_width = 78
    print(f"\n{Colors.BRIGHT_RED}╔{'═' * box_width}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_YELLOW} ⚠️  {title:<{box_width-5}} {Colors.BRIGHT_RED}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}╠{'═' * box_width}╣{Colors.RESET}")
    
    for line in content_lines:
        padding = box_width - len(line) - 2
        print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} {line:<{box_width-2}} {Colors.BRIGHT_RED}║{Colors.RESET}")
    
    print(f"{Colors.BRIGHT_RED}╚{'═' * box_width}╝{Colors.RESET}")

def print_warning_section(icon, title, items):
    """Imprime una sección de advertencia con items."""
    print(f"\n{Colors.BRIGHT_RED}{icon} {Colors.BRIGHT_YELLOW}{title}:{Colors.RESET}")
    for item in items:
        print(f"{Colors.BRIGHT_WHITE}  • {item}{Colors.RESET}")

def print_security_section(icon, title, items):
    """Imprime una sección de seguridad con items."""
    print(f"\n{Colors.BRIGHT_BLUE}{icon} {Colors.BRIGHT_CYAN}{title}:{Colors.RESET}")
    for item in items:
        print(f"{Colors.BRIGHT_WHITE}  • {item}{Colors.RESET}")

def normalize_input(user_input):
    """Normaliza la entrada del usuario eliminando espacios y convirtiendo a minúsculas."""
    if user_input is None:
        return ""
    return user_input.strip().lower()

def validate_yes_no_response(user_input, valid_yes=None, valid_no=None):
    """
    Valida respuestas sí/no con múltiples variaciones aceptables.
    Retorna: 'yes', 'no', o None si no es válida
    """
    if valid_yes is None:
        valid_yes = ['sí', 'si', 's', 'yes', 'y', 'ok', 'vale', 'acepto', 'aceptar', '1', 'true']
    if valid_no is None:
        valid_no = ['no', 'n', 'nope', 'cancel', 'cancelar', 'salir', 'exit', '0', 'false']
    
    normalized = normalize_input(user_input)
    
    if normalized in valid_yes:
        return 'yes'
    elif normalized in valid_no:
        return 'no'
    else:
        return None

def validate_specific_response(user_input, required_responses):
    """
    Valida respuestas específicas (case-insensitive).
    Retorna la respuesta normalizada o None si no es válida.
    """
    normalized = normalize_input(user_input)
    normalized_required = [resp.lower().strip() for resp in required_responses]
    
    if normalized in normalized_required:
        return normalized
    return None

def safe_input(prompt_text, max_attempts=5, timeout_seconds=30):
    """Entrada segura con manejo de errores y límites."""
    import signal
    
    def timeout_handler(signum, frame):
        raise TimeoutError("Tiempo de espera agotado")
    
    attempts = 0
    while attempts < max_attempts:
        try:
            # Configurar timeout (solo en sistemas Unix)
            try:
                signal.signal(signal.SIGALRM, timeout_handler)
                signal.alarm(timeout_seconds)
            except (AttributeError, OSError):
                # Windows o sistema sin señales POSIX
                pass
            
            user_input = input(prompt_text)
            
            # Cancelar timeout
            try:
                signal.alarm(0)
            except (AttributeError, OSError):
                pass
                
            return user_input
            
        except (KeyboardInterrupt, EOFError):
            print(f"\n{Colors.BRIGHT_RED}  ✗ Operación cancelada por el usuario (Ctrl+C){Colors.RESET}")
            return None
        except TimeoutError:
            print(f"\n{Colors.BRIGHT_YELLOW}  ⏰ Tiempo de espera agotado. Intenta de nuevo.{Colors.RESET}")
            attempts += 1
        except Exception as e:
            print(f"\n{Colors.BRIGHT_RED}  ✗ Error inesperado: {str(e)}{Colors.RESET}")
            attempts += 1
    
    print(f"{Colors.BRIGHT_RED}  ✗ Demasiados intentos fallidos. Operación cancelada.{Colors.RESET}")
    return None

def print_confirmation_prompt(prompt_text, valid_responses, color=Colors.BRIGHT_CYAN):
    """Imprime un prompt de confirmación estilizado."""
    print(f"\n{color}╔{'═' * 60}╗{Colors.RESET}")
    print(f"{color}║{Colors.BRIGHT_WHITE} {prompt_text:<58} {color}║{Colors.RESET}")
    print(f"{color}╚{'═' * 60}╝{Colors.RESET}")
    
    response_str = "/".join(valid_responses)
    return safe_input(f"{Colors.BRIGHT_WHITE}► {Colors.BRIGHT_CYAN}({response_str}): {Colors.RESET}")

def show_help_menu():
    """Muestra un menú de ayuda para comandos disponibles."""
    print(f"\n{Colors.BRIGHT_BLUE}╔{'═' * 60}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} 📚 COMANDOS DE AYUDA DISPONIBLES{Colors.BRIGHT_BLUE:<27}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}╠{'═' * 60}╣{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  help/ayuda    - Mostrar esta ayuda{Colors.BRIGHT_BLUE:<26}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  info          - Información adicional{Colors.BRIGHT_BLUE:<22}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  salir/exit    - Cancelar operación{Colors.BRIGHT_BLUE:<26}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  continuar     - Proceder con la operación{Colors.BRIGHT_BLUE:<18}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE}  cancelar      - Detener la operación{Colors.BRIGHT_BLUE:<24}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}╚{'═' * 60}╝{Colors.RESET}")

def get_robust_confirmation(prompt_text, confirmation_type="basic", max_retries=10):
    """
    Obtiene confirmación robusta del usuario con múltiples intentos y validaciones.
    
    Args:
        prompt_text: Texto del prompt
        confirmation_type: "basic", "understanding", "final"
        max_retries: Número máximo de reintentos
    
    Returns:
        bool: True si acepta, False si cancela, None si hay error crítico
    """
    retries = 0
    consecutive_errors = 0
    
    # Configurar respuestas válidas según el tipo
    if confirmation_type == "understanding":
        valid_yes = ['entiendo', 'comprendo', 'acepto', 'ok', 'sí', 'si', 'yes']
        valid_no = ['no', 'cancelar', 'salir', 'exit', 'no entiendo']
        help_text = "Debes escribir 'ENTIENDO' para confirmar que comprendes los riesgos"
    elif confirmation_type == "final":
        valid_yes = ['confirmo', 'si confirmo', 'acepto riesgos', 'sí', 'si', 'yes']
        valid_no = ['no', 'cancelar', 'no confirmo', 'salir', 'exit']
        help_text = "Esta es la confirmación final. Escribe 'CONFIRMO' para proceder"
    else:  # basic
        valid_yes = ['sí', 'si', 's', 'yes', 'y', 'ok', 'acepto', 'continuar']
        valid_no = ['no', 'n', 'cancelar', 'salir', 'exit']
        help_text = "Responde 'sí' para continuar o 'no' para cancelar"
    
    while retries < max_retries:
        try:
            print(f"\n{Colors.BRIGHT_CYAN}╔{'═' * 70}╗{Colors.RESET}")
            print(f"{Colors.BRIGHT_CYAN}║{Colors.BRIGHT_WHITE} {prompt_text:<68} {Colors.BRIGHT_CYAN}║{Colors.RESET}")
            print(f"{Colors.BRIGHT_CYAN}╚{'═' * 70}╝{Colors.RESET}")
            
            # Mostrar opciones válidas
            yes_options = "'" + "', '".join(valid_yes[:3]) + "'"
            no_options = "'" + "', '".join(valid_no[:3]) + "'"
            print(f"{Colors.BRIGHT_WHITE}Opciones válidas: {Colors.BRIGHT_GREEN}{yes_options}{Colors.BRIGHT_WHITE} | {Colors.BRIGHT_RED}{no_options}{Colors.RESET}")
            print(f"{Colors.DIM}Escribe 'help' para ver todos los comandos disponibles{Colors.RESET}")
            
            user_input = safe_input(f"{Colors.BRIGHT_WHITE}► {Colors.BRIGHT_CYAN}Tu respuesta: {Colors.RESET}")
            
            if user_input is None:
                return None  # Usuario canceló o error crítico
            
            normalized_input = normalize_input(user_input)
            
            # Comandos especiales
            if normalized_input in ['help', 'ayuda', '?']:
                show_help_menu()
                print(f"\n{Colors.BRIGHT_YELLOW}💡 {help_text}{Colors.RESET}")
                continue
            elif normalized_input in ['info', 'información']:
                show_additional_info()
                continue
            elif normalized_input in ['salir', 'exit', 'quit', 'cancelar']:
                print(f"{Colors.BRIGHT_RED}  ✗ Operación cancelada por solicitud del usuario{Colors.RESET}")
                return False
            
            # Validar respuesta
            result = validate_yes_no_response(user_input, valid_yes, valid_no)
            
            if result == 'yes':
                print(f"{Colors.BRIGHT_GREEN}  ✓ Confirmación aceptada{Colors.RESET}")
                return True
            elif result == 'no':
                print(f"{Colors.BRIGHT_RED}  ✗ Operación cancelada{Colors.RESET}")
                return False
            else:
                # Respuesta no válida
                retries += 1
                consecutive_errors += 1
                
                error_messages = [
                    f"Respuesta no reconocida: '{user_input}'",
                    f"Por favor, usa una de las opciones válidas",
                    f"¿Necesitas ayuda? Escribe 'help'",
                    f"Respuesta ambigua. Sé más específico",
                    f"Comando no válido. Revisa las opciones"
                ]
                
                error_msg = error_messages[min(consecutive_errors - 1, len(error_messages) - 1)]
                print(f"{Colors.BRIGHT_RED}  ✗ {error_msg}{Colors.RESET}")
                
                # Mostrar progreso de reintentos
                remaining = max_retries - retries
                if remaining <= 3:
                    print(f"{Colors.BRIGHT_YELLOW}  ⚠️  Te quedan {remaining} intentos{Colors.RESET}")
                
                # Ofrecer ayuda después de varios errores
                if consecutive_errors >= 3:
                    print(f"{Colors.BRIGHT_BLUE}  💡 ¿Tienes problemas? Escribe 'help' para ver la ayuda{Colors.RESET}")
                    consecutive_errors = 0  # Resetear contador
                    
        except KeyboardInterrupt:
            print(f"\n{Colors.BRIGHT_RED}  ✗ Operación cancelada por el usuario (Ctrl+C){Colors.RESET}")
            return None
        except Exception as e:
            print(f"{Colors.BRIGHT_RED}  ✗ Error inesperado: {str(e)}{Colors.RESET}")
            retries += 1
            if retries >= max_retries // 2:
                print(f"{Colors.BRIGHT_YELLOW}  ⚠️  Si continúas teniendo problemas, reinicia el programa{Colors.RESET}")
    
    print(f"{Colors.BRIGHT_RED}  ✗ Demasiados intentos fallidos. Operación cancelada por seguridad.{Colors.RESET}")
    return None

def show_additional_info():
    """Muestra información adicional sobre el sistema."""
    print(f"\n{Colors.BRIGHT_BLUE}╔{'═' * 78}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} 📚 INFORMACIÓN ADICIONAL DEL SISTEMA{Colors.BRIGHT_BLUE:<41}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}╠{'═' * 78}╣{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} • Este script es seguro y transparente{Colors.BRIGHT_BLUE:<39}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} • Puedes revisar el código fuente para verificación{Colors.BRIGHT_BLUE:<26}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} • No se envían datos externos (excepto IP pública){Colors.BRIGHT_BLUE:<27}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} • Se registran intentos para todos los navegadores{Colors.BRIGHT_BLUE:<27}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}║{Colors.BRIGHT_WHITE} • Los archivos se guardan localmente en tu PC{Colors.BRIGHT_BLUE:<33}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}╚{'═' * 78}╝{Colors.RESET}")

def get_sensitive_data_consent() -> bool:
    """Obtiene consentimiento específico para recolectar información sensible."""
    
    # Banner de advertencia principal
    danger_lines = [
        "MODO DE INFORMACIÓN SENSIBLE ACTIVADO",
        "ACCESO A DATOS CRÍTICOS DEL SISTEMA", 
        "REQUIERE CONFIRMACIÓN EXPLÍCITA"
    ]
    print_danger_box("ADVERTENCIA CRÍTICA DE SEGURIDAD", danger_lines)
    
    # Información que se recolectará
    sensitive_data = [
        "Variables de entorno del sistema (algunas censuradas)",
        "Lista de procesos en ejecución y usuarios asociados",
        "Software instalado en el sistema",
        "Perfiles de navegadores web detectados",
        "Documentos accedidos recientemente",
        "Conexiones de red activas en tiempo real",
        "Claves específicas del registro de Windows",
        "Historial de navegación de todos los navegadores instalados",
        "Cuentas de Gmail guardadas con contraseñas en texto plano"
    ]
    
    print(f"\n{Colors.BRIGHT_RED}╔{'═' * 78}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} 👀 INFORMACIÓN SENSIBLE QUE SE RECOLECTARÁ:{Colors.BRIGHT_RED:<35}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}╚{'═' * 78}╝{Colors.RESET}")
    
    for item in sensitive_data:
        print(f"{Colors.BRIGHT_WHITE}  🔸 {item}{Colors.RESET}")
    
    # Riesgos de privacidad
    privacy_risks = [
        "Esta información puede revelar hábitos de uso personal",
        "Puede mostrar software y servicios que utilizas",
        "Incluye conexiones de red potencialmente identificables",
        "Los procesos pueden revelar aplicaciones en uso",
        "El historial de navegación expone sitios visitados",
        "Las contraseñas de Gmail son ALTAMENTE SENSIBLES"
    ]
    print_warning_section("🚨", "RIESGOS DE PRIVACIDAD", privacy_risks)
    
    # Medidas de seguridad
    security_measures = [
        "Variables de entorno sensibles se censuran automáticamente",
        "Solo se recolectan nombres/rutas, no contenido (excepto contraseñas)",
        "Límites en la cantidad de datos recolectados",
        "Los archivos se marcan claramente como SENSIBLES",
        "El historial se limita a 50 entradas por navegador/perfil",
        "Las contraseñas se desencriptan solo con consentimiento explícito"
    ]
    print_security_section("🔒", "MEDIDAS DE SEGURIDAD IMPLEMENTADAS", security_measures)
    
    # Responsabilidades del usuario
    responsibilities = [
        "Tú eres responsable del manejo seguro de estos datos",
        "Los archivos generados deben protegerse rigurosamente",
        "Esta información NO debe compartirse bajo ninguna circunstancia",
        "Elimina los archivos inmediatamente si no los necesitas"
    ]
    print_warning_section("⚖️", "RESPONSABILIDADES DEL USUARIO", responsibilities)
    
    # Primera confirmación - comprensión de riesgos
    print(f"\n{Colors.BRIGHT_YELLOW}╔{'═' * 60}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}║{Colors.BRIGHT_WHITE} 🔐 PRIMERA CONFIRMACIÓN DE SEGURIDAD{Colors.BRIGHT_YELLOW:<25}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}╚{'═' * 60}╝{Colors.RESET}")
    
    understanding_result = get_robust_confirmation(
        "¿COMPRENDES los riesgos y quieres continuar?",
        "understanding"
    )
    
    if understanding_result is None:
        print(f"{Colors.BRIGHT_RED}  ✗ Error crítico en la confirmación{Colors.RESET}")
        return False
    elif not understanding_result:
        return False
    
    # Confirmación final
    print(f"\n{Colors.BRIGHT_RED}╔{'═' * 70}╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} 🔥 CONFIRMACIÓN FINAL - ÚLTIMA OPORTUNIDAD{Colors.BRIGHT_RED:<25}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}╠{'═' * 70}╣{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} Esta es tu ÚLTIMA oportunidad para cancelar.{Colors.BRIGHT_RED:<26}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} Una vez confirmado, se recolectará información sensible{Colors.BRIGHT_RED:<15}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}║{Colors.BRIGHT_WHITE} incluyendo contraseñas en texto plano.{Colors.BRIGHT_RED:<31}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_RED}╚{'═' * 70}╝{Colors.RESET}")
    
    final_result = get_robust_confirmation(
        "¿CONFIRMAS DEFINITIVAMENTE la recolección sensible?",
        "final"
    )
    
    if final_result is None:
        print(f"{Colors.BRIGHT_RED}  ✗ Error crítico en la confirmación final{Colors.RESET}")
        return False
    elif final_result:
        # Confirmación exitosa con estilo
        print(f"\n{Colors.BRIGHT_GREEN}╔{'═' * 65}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} ✅ CONSENTIMIENTO PARA INFORMACIÓN SENSIBLE OTORGADO{Colors.BRIGHT_GREEN:<10}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}╠{'═' * 65}╣{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} ⚠️  El sistema procederá a recolectar datos sensibles{Colors.BRIGHT_GREEN:<11}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} 🔐 Incluyendo contraseñas desencriptadas...{Colors.BRIGHT_GREEN:<21}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}╚{'═' * 65}╝{Colors.RESET}")
        return True
    else:
        print(f"{Colors.BRIGHT_YELLOW}  ✗ Recolección sensible cancelada por el usuario{Colors.RESET}")
        return False

def get_user_consent() -> tuple[bool, bool]:
    """Obtiene el consentimiento del usuario con información detallada."""
    
    try:
        # Banner principal
        print(f"\n{Colors.BRIGHT_CYAN}╔{'═' * 78}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}║{Colors.BRIGHT_WHITE} 🔍 SISTEMA DE RECOLECCIÓN DE INFORMACIÓN - CONSENTIMIENTO{Colors.BRIGHT_CYAN:<18}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}╚{'═' * 78}╝{Colors.RESET}")
        
        # Información básica que se recolectará
        basic_info = [
            "Información básica: hostname, usuario, sistema operativo",
            "Hardware: CPU, RAM, espacio en disco",
            "Red: interfaces de red, IP local y pública",
            "Tiempo: tiempo de arranque, tiempo activo",
            "Windows: producto y build (si aplica)",
            "Intentos de recolección de historial y cuentas Gmail (solo con consentimiento sensible)"
        ]
        
        print(f"\n{Colors.BRIGHT_GREEN}╔{'═' * 78}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} 📋 INFORMACIÓN BÁSICA QUE SE RECOLECTARÁ:{Colors.BRIGHT_GREEN:<35}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}╚{'═' * 78}╝{Colors.RESET}")
        
        for item in basic_info:
            print(f"{Colors.BRIGHT_WHITE}  🔸 {item}{Colors.RESET}")
        
        # Privacidad y seguridad
        privacy_features = [
            "NO se recolectan contraseñas ni cookies en modo básico",
            "La IP pública se obtiene de servicios públicos seguros",
            "Los datos se guardan localmente en tu PC",
            "Registro de errores e intentos para transparencia"
        ]
        print_security_section("🔒", "PRIVACIDAD Y SEGURIDAD", privacy_features)
        
        # Archivos generados
        generated_files = [
            "system_info_[timestamp].txt (formato legible)",
            "system_info_[timestamp].json (formato estructurado)",
            "history.txt (historial y cuentas, datos sensibles solo con consentimiento)",
            "system_collector.log (registro de operaciones)"
        ]
        
        print(f"\n{Colors.BRIGHT_MAGENTA}╔{'═' * 78}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}║{Colors.BRIGHT_WHITE} 📁 ARCHIVOS QUE SE GENERARÁN:{Colors.BRIGHT_MAGENTA:<47}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}╚{'═' * 78}╝{Colors.RESET}")
        
        for item in generated_files:
            print(f"{Colors.BRIGHT_WHITE}  🔸 {item}{Colors.RESET}")
        
        # Finalidad
        print(f"\n{Colors.BRIGHT_YELLOW}⚖️  {Colors.BRIGHT_WHITE}FINALIDAD: {Colors.BRIGHT_CYAN}Solo para fines educativos y diagnóstico{Colors.RESET}")
        
        print_separator("═", 78, Colors.BRIGHT_CYAN)
        
        # Solicitar consentimiento básico
        basic_consent = get_robust_confirmation(
            "¿Deseas continuar con la recolección BÁSICA?",
            "basic"
        )
        
        if basic_consent is None:
            print(f"{Colors.BRIGHT_RED}  ✗ Error crítico durante el consentimiento{Colors.RESET}")
            return False, False
        elif not basic_consent:
            return False, False
        
        print(f"{Colors.BRIGHT_GREEN}  ✓ Consentimiento básico otorgado{Colors.RESET}")
        
        # Opción avanzada
        print(f"\n{Colors.BRIGHT_MAGENTA}╔{'═' * 78}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}║{Colors.BRIGHT_WHITE} 🤔 OPCIÓN AVANZADA - INFORMACIÓN SENSIBLE{Colors.BRIGHT_MAGENTA:<35}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}╠{'═' * 78}╣{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}║{Colors.BRIGHT_WHITE} ¿Incluir procesos, software, conexiones de red,{Colors.BRIGHT_MAGENTA:<30}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}║{Colors.BRIGHT_WHITE} historial de navegación y cuentas Gmail con contraseñas?{Colors.BRIGHT_MAGENTA:<21}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}╚{'═' * 78}╝{Colors.RESET}")
        
        print(f"{Colors.BRIGHT_YELLOW}⚠️  {Colors.BRIGHT_WHITE}ADVERTENCIA: Esto requiere confirmaciones adicionales por seguridad{Colors.RESET}")
        
        sensitive_choice = get_robust_confirmation(
            "¿Incluir información sensible?",
            "basic"
        )
        
        sensitive_consent = False
        if sensitive_choice is None:
            print(f"{Colors.BRIGHT_RED}  ✗ Error durante la selección de información sensible{Colors.RESET}")
        elif sensitive_choice:
            sensitive_consent = get_sensitive_data_consent()
        else:
            print(f"{Colors.BRIGHT_CYAN}  ℹ️ Solo se recolectará información básica{Colors.RESET}")
        
        # Resumen final
        mode = "BÁSICA + SENSIBLE" if sensitive_consent else "BÁSICA"
        print(f"\n{Colors.BRIGHT_GREEN}╔{'═' * 60}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} ✅ CONFIGURACIÓN COMPLETADA{Colors.BRIGHT_GREEN:<30}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}║{Colors.BRIGHT_WHITE} 📊 Modo de recolección: {mode:<25} {Colors.BRIGHT_GREEN}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}╚{'═' * 60}╝{Colors.RESET}")
        
        return basic_consent, sensitive_consent
        
    except KeyboardInterrupt:
        print(f"\n{Colors.BRIGHT_RED}  ✗ Proceso cancelado por el usuario (Ctrl+C){Colors.RESET}")
        return False, False
    except Exception as e:
        print(f"\n{Colors.BRIGHT_RED}  ✗ Error inesperado durante el consentimiento: {str(e)}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}  💡 Intenta reiniciar el programa si el problema persiste{Colors.RESET}")
        return False, False

def test_consent_system():
    """Función de prueba para verificar el sistema de consentimiento."""
    print(f"{Colors.BRIGHT_BLUE}🧪 Iniciando prueba del sistema de consentimiento...{Colors.RESET}")
    
    try:
        basic, sensitive = get_user_consent()
        
        print(f"\n{Colors.BRIGHT_CYAN}📋 RESULTADOS DE LA PRUEBA:{Colors.RESET}")
        print(f"  Consentimiento básico: {Colors.BRIGHT_GREEN if basic else Colors.BRIGHT_RED}{basic}{Colors.RESET}")
        print(f"  Consentimiento sensible: {Colors.BRIGHT_GREEN if sensitive else Colors.BRIGHT_RED}{sensitive}{Colors.RESET}")
        
        if basic:
            print(f"\n{Colors.BRIGHT_GREEN}✅ Sistema de consentimiento funcionando correctamente{Colors.RESET}")
        else:
            print(f"\n{Colors.BRIGHT_YELLOW}⚠️  Usuario canceló la operación{Colors.RESET}")
            
    except Exception as e:
        print(f"\n{Colors.BRIGHT_RED}❌ Error en la prueba: {str(e)}{Colors.RESET}")

if __name__ == "__main__":
    # Ejecutar prueba si se ejecuta directamente
    print(f"{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}  SISTEMA DE CONSENTIMIENTO MEJORADO{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    
    test_consent_system()
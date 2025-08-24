from pathlib import Path
import datetime
import logging
import psutil
import os
from .config import VAULT_DIR

logger = logging.getLogger(__name__)

class VaultManager:
    """Clase para gestionar la carpeta vault y su limpieza."""
    
    def __init__(self, vault_dir: str = VAULT_DIR):
        self.vault_dir = Path(__file__).parent / vault_dir
    
    def get_vault_contents(self) -> list[Path]:
        """Obtiene la lista de archivos en el vault."""
        if not self.vault_dir.exists():
            return []
        
        files = []
        for item in self.vault_dir.iterdir():
            if item.is_file():
                files.append(item)
        return files
    
    def clean_vault_with_confirmation(self) -> bool:
        """Limpia el vault después de obtener confirmación del usuario."""
        files = self.get_vault_contents()
        
        if not files:
            print("📁 La carpeta 'vault' está vacía o no existe.")
            return True
        
        print("🗂️  CONTENIDO ACTUAL DEL VAULT:")
        print("=" * 50)
        
        sensitive_files = []
        regular_files = []
        
        for file in files:
            file_info = f"  📄 {file.name}"
            file_size = file.stat().st_size
            file_modified = datetime.datetime.fromtimestamp(file.stat().st_mtime)
            
            if "SENSITIVE" in file.name.upper() or file.name == "history.txt":
                file_info += " 🔴 [SENSIBLE]"
                sensitive_files.append(file)
            else:
                regular_files.append(file)
            
            file_info += f" ({file_size:,} bytes, {file_modified.strftime('%Y-%m-%d %H:%M:%S')})"
            print(file_info)
        
        total_files = len(files)
        total_size = sum(f.stat().st_size for f in files)
        
        print("=" * 50)
        print(f"📊 RESUMEN: {total_files} archivos, {total_size:,} bytes total")
        
        if sensitive_files:
            print(f"⚠️  {len(sensitive_files)} archivos contienen información SENSIBLE")
        
        print("\n🔒 POLÍTICA DE SEGURIDAD:")
        print("  • Por seguridad y privacidad, se recomienda limpiar el vault")
        print("  • Esto elimina datos de ejecuciones anteriores")
        print("  • Los nuevos datos se generarán en esta ejecución")
        print("  • Esto evita la acumulación de información personal")
        
        print("\n🗑️  CONFIRMACIÓN DE LIMPIEZA:")
        
        while True:
            choice = input("¿Quieres limpiar el vault antes de continuar? (sí/no/ver): ").strip().lower()
            
            if choice in ["sí", "si", "s", "yes", "y"]:
                return self._perform_cleanup(files)
            elif choice in ["no", "n"]:
                print("⚠️  Se mantendrán los archivos existentes.")
                print("   Los nuevos archivos se añadirán junto a los existentes.")
                return True
            elif choice == "ver":
                print("\n📋 DETALLES DE LOS ARCHIVOS:")
                for file in files:
                    try:
                        print(f"\n📄 {file.name}:")
                        if file.suffix == '.txt':
                            with open(file, 'r', encoding='utf-8') as f:
                                lines = f.readlines()[:5]
                                for line in lines:
                                    print(f"     {line.strip()}")
                            if len(lines) >= 5:
                                print("     ...")
                        else:
                            print(f"     Archivo {file.suffix.upper()}, {file.stat().st_size:,} bytes")
                    except Exception as e:
                        print(f"     Error al leer archivo: {e}")
            else:
                print("Por favor, responde 'sí', 'no' o 'ver' para más detalles.")
    
    def _get_process_using_file(self, file_path: Path) -> list[dict]:
        """Identifica procesos que están usando un archivo específico."""
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'open_files']):
            try:
                proc_info = proc.info
                if proc_info['open_files']:
                    for open_file in proc_info['open_files']:
                        if str(file_path).lower() == str(open_file.path).lower():
                            processes.append({
                                'pid': proc_info['pid'],
                                'name': proc_info['name']
                            })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return processes
    
    def _perform_cleanup(self, files: list[Path]) -> bool:
        """Realiza la limpieza real del vault, manejando procesos que bloquean archivos."""
        print("\n🧹 Limpiando vault...")
        
        deleted_count = 0
        errors = []
        
        for file in files:
            try:
                file.unlink()
                deleted_count += 1
                print(f"  ✅ Eliminado: {file.name}")
            except PermissionError as e:
                error_msg = f"Error eliminando {file.name}: Archivo en uso por otro proceso"
                print(f"  ❌ {error_msg}")
                logger.error(error_msg)
                
                # Identificar procesos que están usando el archivo
                processes = self._get_process_using_file(file)
                if processes:
                    print(f"\n⚠️  Se encontraron {len(processes)} procesos usando {file.name}:")
                    for proc in processes:
                        print(f"    - PID {proc['pid']}: {proc['name']}")
                    
                    print("\n🔥 ADVERTENCIA: Terminar procesos puede causar pérdida de datos no guardados.")
                    while True:
                        choice = input(f"¿Deseas terminar estos procesos para liberar {file.name}? (sí/no): ").strip().lower()
                        if choice in ["sí", "si", "s", "yes", "y"]:
                            for proc in processes:
                                try:
                                    process = psutil.Process(proc['pid'])
                                    process.terminate()
                                    process.wait(timeout=3)  # Espera hasta 3 segundos para que el proceso termine
                                    print(f"  ✅ Proceso {proc['name']} (PID {proc['pid']}) terminado")
                                    
                                    # Intentar eliminar el archivo nuevamente
                                    try:
                                        file.unlink()
                                        deleted_count += 1
                                        print(f"  ✅ Eliminado: {file.name} después de terminar el proceso")
                                    except Exception as e2:
                                        error_msg = f"Error eliminando {file.name} después de terminar el proceso: {str(e2)}"
                                        errors.append(error_msg)
                                        print(f"  ❌ {error_msg}")
                                        logger.error(error_msg)
                                except (psutil.NoSuchProcess, psutil.TimeoutExpired, psutil.AccessDenied) as e3:
                                    error_msg = f"Error terminando proceso {proc['name']} (PID {proc['pid']}): {str(e3)}"
                                    errors.append(error_msg)
                                    print(f"  ❌ {error_msg}")
                                    logger.error(error_msg)
                            break
                        elif choice in ["no", "n"]:
                            errors.append(f"Archivo {file.name} no eliminado: en uso por otro proceso")
                            print(f"  ⚠️ Archivo {file.name} no eliminado porque el usuario canceló la terminación de procesos")
                            break
                        else:
                            print("Por favor, responde 'sí' o 'no'")
                else:
                    errors.append(error_msg)
            except Exception as e:
                error_msg = f"Error eliminando {file.name}: {str(e)}"
                errors.append(error_msg)
                print(f"  ❌ {error_msg}")
                logger.error(error_msg)
        
        try:
            remaining_files = list(self.vault_dir.iterdir())
            if not remaining_files:
                self.vault_dir.rmdir()
                print("  🗂️  Carpeta vault eliminada (estaba vacía)")
        except Exception:
            pass
        
        print(f"\n✅ Limpieza completada: {deleted_count} archivos eliminados")
        
        if errors:
            print(f"⚠️  Se encontraron {len(errors)} errores durante la limpieza")
            for error in errors:
                print(f"   - {error}")
        
        return len(errors) == 0
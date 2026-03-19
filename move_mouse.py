import pyautogui
import time
import random
import sys

def mover_mouse_periodicamente(intervalo_segundos=60):
    """
    Mueve el mouse ligeramente cada cierto tiempo para evitar que el PC se bloquee.
    """
    print(f"--- MANTENER ACTIVO SIMPLE ---")
    print(f"Intervalo: {intervalo_segundos} segundos")
    print("Para detener: Presiona Ctrl+C o mueve el mouse rápidamente a la esquina superior izquierda.")
    
    try:
        while True:
            # Generar movimiento aleatorio pequeño (jitter) para que sea sutil
            delta_x = random.randint(-5, 5)
            delta_y = random.randint(-5, 5)
            
            # Mover el mouse relativo a la posición actual
            # Usamos moveRel en lugar de moveTo para no perder la posición de trabajo
            pyautogui.moveRel(delta_x, delta_y)
        
            # Simular presión de tecla Shift (útil para Teams/Skype)
            pyautogui.press('shift')
            
            # Imprimir registro simple
            timestamp = time.strftime("%H:%M:%S")
            print(f"[{timestamp}] Actividad simulada (x:{delta_x}, y:{delta_y}, tecla: Shift)")
            
            # Esperar el tiempo configurado
            time.sleep(intervalo_segundos)
            
    except KeyboardInterrupt:
        print("\nPrograma detenido por el usuario.")
        sys.exit(0)
    except pyautogui.FailSafeException:
        print("\nFAILSAFE activado: Mouse en esquina de seguridad. Programa detenido.")
        sys.exit(0)

if __name__ == "__main__":
    try:
        entrada = input("Ingresa el intervalo en segundos para mover el mouse (Enter para 60s): ")
        if entrada.strip() == "":
            intervalo = 60
        else:
            intervalo = int(entrada)
    except ValueError:
        print("Entrada no válida. Se usará el valor por defecto de 60 segundos.")
        intervalo = 60
        
    mover_mouse_periodicamente(intervalo)

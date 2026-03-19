# MoveMouse - Mantener Activo Simple

Este es un pequeño programa en Python diseñado para evitar que tu computadora se bloquee o entre en modo de suspensión al simular actividad del mouse y del teclado (tecla Shift).

## Funcionalidad

- **Movimiento del Mouse**: Realiza pequeños movimientos aleatorios (jitter) para simular actividad sin interferir significativamente con tu trabajo.
- **Simulación de Teclado**: Presiona la tecla `Shift` periódicamente, lo cual es útil para mantener activos estados en aplicaciones como Microsoft Teams o Skype.
- **Intervalo Personalizable**: Permite al usuario definir cada cuántos segundos se debe realizar la actividad.
- **Failsafe**: Incluye una medida de seguridad de `pyautogui`. Si mueves el mouse rápidamente a la esquina superior izquierda de la pantalla, el programa se detendrá automáticamente.

## Requisitos

Para ejecutar este programa, necesitas tener instalado Python y la biblioteca `pyautogui`.

### Instalación de dependencias

Puedes instalar `pyautogui` usando pip:

```bash
pip install pyautogui
```

## Cómo usarlo

### Opción 1: Usar el ejecutable (Sin instalar Python)

Si no tienes Python instalado, puedes usar el archivo ejecutable directamente:

1. Ve a la carpeta `dist/`.
2. Ejecuta `move_mouse.exe`.
3. Sigue las instrucciones en pantalla.

### Opción 2: Ejecutar con Python

Si prefieres usar el script original:

1. Abre una terminal o consola de comandos en esa carpeta.
2. Ejecuta el programa con el siguiente comando:

   ```bash
   python move_mouse.py
   ```

4. El programa te pedirá que ingreses un intervalo en segundos. Si simplemente presionas `Enter`, se usará el valor por defecto de **60 segundos**.
5. Para detener el programa:
   - Presiona `Ctrl+C` en la terminal.
   - O mueve el puntero del mouse a la esquina superior izquierda de tu pantalla (Failsafe).

## Registro de Actividad

El programa mostrará en la consola cada vez que realice un movimiento, indicando la hora exacta y el desplazamiento realizado.

---
**Nota**: Usa este programa de manera responsable.

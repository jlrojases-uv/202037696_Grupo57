# Revisión de estilo PEP 8 — Aporte Jorge Rojas (Grupo 57)

## Alcance y procedencia

Se revisaron los dos archivos entregados por Jorge Leonardo Rojas Estrada:
- **Tarea 2:** simulación de temperatura de autoclave (15 muestras).
- **Tarea 3:** consultas de los registros académicos `0x01`, `0x03`
  y `0x09` del medidor TUF-2000M.

Sus originales se conservan en la carpeta `originales/`. Las versiones
refactorizadas están en `src/`, evitando alterar las fuentes aportadas.

## Cambios documentados

| Aspecto | Código anterior | Adaptación |
|---|---|---|
| Organización | Bucle de autoclave al nivel superior | Función `simular_autoclave()` |
| Manejo de entradas | Valores predefinidos | Parámetros con validación |
| Consulta | `modbus_tuf.get()` dentro del menú | Función `consultar_registro()` independiente |
| Repetición | Programa de consultas y lógica mezclados | Menú y datos separados |
| Formato | Algunas líneas largas | Identificadores descriptivos y sangría de 4 espacios |
| Verificación | Comprobaciones manuales | 11 casos `unittest` |

## Pruebas realizadas

La batería `tests/test_jorge.py` contiene **11 pruebas**: estados
de calentamiento, estabilidad, enfriamiento, parada crítica,
máximo de muestras, datos no finitos, direcciones válidas,
manejo de espacios/mayúsculas, direcciones desconocidas y
validación del tipo de entrada.

Se verificaron localmente con:

```bash
python -m unittest discover -s tests -v
```

**Limitación:** la ejecución en GitHub Actions debe consultarse en
la pestaña Actions del repositorio para obtener evidencia de CI.
No se afirma que los códigos operen sobre maquinaria real.

## Participación académica

La carpeta documenta el material atribuido a Jorge Rojas. La creación
de commits y esta revisión se realizaron usando la cuenta conectada
del repositorio, sin atribuir aportes a otros integrantes.

**Repositorio:** https://github.com/jlrojases-uv/202037696_Grupo57

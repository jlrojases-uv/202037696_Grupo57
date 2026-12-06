# 202037696_Grupo57 — Aporte de Jorge Leonardo Rojas Estrada

**Curso:** Lenguajes Interpretados · Universidad Nacional Abierta y a Distancia (UNAD)  
**Integrante:** Jorge Leonardo Rojas Estrada · **Grupo:** 57  
**Rol indicado en el informe grupal:** Auditor PEP 8.

Repositorio independiente que reúne los programas compartidos por Jorge,
conservando los archivos originales y versiones reorganizadas en módulos.
**No reemplaza el repositorio principal del grupo.**

## Estructura

| Archivo | Contenido |
|---|---|
| `originales/Tarea2_Jorge_Rojas_original.py` | Simulación original de autoclave |
| `originales/Tarea3_Jorge_Rojas_original.py` | Consulta original del medidor TUF-2000M |
| `src/autoclave_jorge.py` | Autoclave modular (máximo 15 muestras) |
| `src/tuf2000m_jorge.py` | Diccionario de registros Modbus y consulta segura |
| `main.py` | Menú para ejecutar ambos ejemplos |
| `tests/test_jorge.py` | 11 pruebas funcionales |
| `.github/workflows/python.yml` | Validación automática al subir cambios |

## Cómo ejecutar el proyecto

Se requiere Python 3.11 o superior, sin dependencias externas.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Revisión PEP 8

Las versiones mejoradas usan nombres en `snake_case`, cuatro espacios
de sangría, funciones separadas y validación de entradas. Los originales
se conservan como evidencias para el cuadro de comparación.

## Alcance

Las condiciones de temperatura y las direcciones Modbus proceden de los
ejercicios académicos proporcionados. No están verificadas como
parámetros de seguridad industrial y no controlan dispositivos físicos.

**Trazabilidad:** la publicación en esta cuenta documenta la subida
de archivos. No sustituye las capturas del foro ni evidencia aportes
independientes de los demás integrantes.

# Herramientas

Generan las páginas, los circuitos y los PDF. No hace falta instalar nada para leer el material.

```bash
cd herramientas
python -m pip install -r requirements.txt
python generar.py
npm install
node generar_pdf.mjs
```

| Archivo | Para qué sirve |
|---|---|
| `tema_1.py`, `tema_2.py` | Consignas y explicaciones. Para corregir un ejercicio se edita acá, no en el README del tema. |
| `logica.py` | Tablas de verdad, simplificaciones, deducciones y circuitos. |
| `paginas.py` | Arma las páginas. |
| `generar_pdf.mjs` | Pasa cada página a PDF. Necesita Node.js y Chrome. |

Cada paso se comprueba con todas las combinaciones de V y F. Si uno no se sigue del anterior, el programa se detiene. El nombre de la ley o regla que acompaña a cada paso no se comprueba solo.

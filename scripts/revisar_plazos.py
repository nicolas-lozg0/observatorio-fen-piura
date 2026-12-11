"""
Revisa si alguna fuente pasó su plazo sin actualizarse, con los mismos plazos que usa la página (PLAZOS en docs/index.html,
que es la única copia). Sale con error y una tabla para que el workflow falle y GitHub avise por correo.
Uso: python3 scripts/revisar_plazos.py [--resumen archivo.md]
"""
import json
import re
import sys
from datetime import date, datetime

from comun import DATOS, PERU, RAIZ

# clave de PLAZOS → archivo de docs/data (el mismo que la página asigna a esa clave)
ARCHIVOS = {"obras": "infobras_piura.json", "camas": "camas_piura.json", "gasto": "gasto_piura.json", "cdc": "dengue_cdc.json", "vac": "vacunacion_dengue.json",
            "inv": "inversiones_piura.json", "fen": "fen_piura.json", "d26": "dengue_2026.json", "ipc": "ipc_piura.json",
            "lluvia": "lluvia_piura.json", "tsm": "tsm_paita.json", "enfen": "enfen_comunicado.json",
            "imerg": "imerg_piura.json", "nino12": "nino12.json", "temp": "temperatura_piura.json",
            "rios": "rios_piura.json", "sisap": "precios_sisap.json"}


def plazos():
    html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
    m = re.search(r"const PLAZOS = \{([^}]*)\}", html)
    if not m:
        sys.exit("No se encontró PLAZOS en docs/index.html")
    return {k: int(v) for k, v in re.findall(r"(\w+): (\d+)", m.group(1))}


def a_fecha(s):
    s = str(s or "")
    if m := re.match(r"(\d{4})-(\d{2})-(\d{2})", s):
        return date(*map(int, m.groups()))
    if m := re.match(r"(\d{2})/(\d{2})/(\d{4})", s):
        return date(int(m[3]), int(m[2]), int(m[1]))
    return None


def vigencia(clave, d):
    """Igual que vigencia() en la página: para obras, el fin del último mes con avance registrado."""
    if clave == "obras" and d.get("ultimo_avance"):
        a, m = d["ultimo_avance"]["anio"], d["ultimo_avance"]["mes"]
        return (date(a + m // 12, m % 12 + 1, 1) - date.resolution)
    return a_fecha(d.get("fecha_corte"))


def revisar(hoy):
    filas, vencidas = [], 0
    for clave, dias in plazos().items():
        ruta = DATOS / ARCHIVOS[clave]
        d = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
        f = vigencia(clave, d)
        atraso = (hoy - f).days if f else None
        vencida = atraso is None or atraso > dias
        # Infobras: si el archivo se bajó a tiempo pero la Contraloría no publica avances, el equipo no puede hacer nada;
        # la página ya lo avisa al lector y aquí no se cuenta como falla (evita una alarma roja todos los días)
        consulta = a_fecha(d.get("fecha_corte"))
        congelada = vencida and clave == "obras" and consulta and (hoy - consulta).days <= dias
        vencidas += vencida and not congelada
        estado = "sin avances nuevos en la fuente" if congelada else "**vencida**" if vencida else "al día"
        filas.append(f"| {clave} | `{ARCHIVOS[clave]}` | {f or 'sin fecha'} | {dias} | "
                     f"{estado} ({atraso if atraso is not None else '?'} días) |")
    return vencidas, filas


def main():
    vencidas, filas = revisar(datetime.now(PERU).date())
    tabla = "\n".join(["## Vigencia de las fuentes", "", "| Clave | Archivo | Fecha del dato | Plazo (días) | Estado |",
                       "| --- | --- | --- | --- | --- |", *filas, ""])
    print(tabla)
    if "--resumen" in sys.argv:
        with open(sys.argv[sys.argv.index("--resumen") + 1], "a", encoding="utf-8") as f:
            f.write(tabla + "\n")
    if vencidas:
        sys.exit(f"{vencidas} fuente(s) pasaron su plazo sin actualizarse.")


if __name__ == "__main__":
    # prueba mínima de vigencia(): marzo de 2026 termina el 31, diciembre pasa de año sin error
    assert vigencia("obras", {"ultimo_avance": {"anio": 2026, "mes": 3}}) == date(2026, 3, 31)
    assert vigencia("obras", {"ultimo_avance": {"anio": 2025, "mes": 12}}) == date(2025, 12, 31)
    assert vigencia("gasto", {"fecha_corte": "05/11/2026"}) == date(2026, 11, 5)
    main()

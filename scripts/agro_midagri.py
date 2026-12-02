"""
Superficie agrícola de Piura (MIDAGRI-SIEA, base procesada por el BCRP Sucursal Piura), Tarea 24.

Entrada (no versionada): data/raw/agro/piura_agro_2018_2026may.csv. El cálculo usa un esquema fijo (ESQUEMA); cuando llegue la
base de MIDAGRI en otro formato, basta con escribir otro adaptador como leer_bcrp() que devuelva esas columnas.
Limpieza (verificada el 02/12/2026, docs/avance_tarea24.md):
  - hasta 2 filas por año-mes-distrito-cultivo: son dos productos con el mismo cultivo (limón sutil y Tahití, plátano y banano
    orgánico, algodón y algodón pima), así que se SUMAN; con eso cuadran los totales de control;
  - se descartan las copias exactas (15 filas de plátano en Amotape, ago-2024 a nov-2025, iguales en todas las columnas);
  - vacíos → 0; superficie negativa (−2 ha, plátano en Bernal, 2023) → 0.
Campaña: de agosto a julio. Ventana comparable: de agosto al último mes con datos de la campaña en curso.
Salidas: docs/data/agro_campanas.json y docs/data/agro_distritos.json.
Uso: /opt/anaconda3/bin/python3 scripts/agro_midagri.py
"""
import pandas as pd

from comun import RAIZ, guardar

ORIGEN = RAIZ / "data" / "raw" / "agro" / "piura_agro_2018_2026may.csv"
CIFRAS = ["siembras_ha", "cosechas_ha", "perdidas_ha", "sup_verde_ha", "produccion_t"]
ESQUEMA = ["campana", "anio", "mes", "provincia", "distrito", "ubigeo", "categoria", "cultivo"] + CIFRAS
TRANSITORIOS = ("TR_PRINCIPAL", "TR_COMUN")
FUENTE = "MIDAGRI-SIEA (base procesada por el BCRP Sucursal Piura)"
BASE_MINIMA = 100  # ha: con menos, la variación de un distrito se marca «base chica»


def leer_bcrp(ruta=ORIGEN):
    """Adaptador de la base del BCRP al esquema fijo."""
    return pd.read_csv(ruta, dtype={"ubigeo": str, "campana": str})[ESQUEMA]


def limpiar(d):
    d = d.drop_duplicates()  # copias exactas
    d[CIFRAS] = d[CIFRAS].fillna(0).clip(lower=0)
    # dos productos con el mismo cultivo: se suman
    return d.groupby(ESQUEMA[:8], as_index=False)[CIFRAS].sum()


def campana_de(anio, mes):
    return f"{anio}-{anio + 1}" if mes >= 8 else f"{anio - 1}-{anio}"


def calcular(d):
    d = limpiar(d)
    ult = d[["anio", "mes"]].drop_duplicates().sort_values(["anio", "mes"]).iloc[-1]
    actual = campana_de(int(ult.anio), int(ult.mes))
    ventana = [m for m in (8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7)][:[8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7].index(int(ult.mes)) + 1]
    campanas = sorted(d.campana.unique())
    completas = [c for c in campanas if set(d[d.campana == c].mes) >= set(ventana)]  # 2017-18 empieza en enero: fuera
    anteriores = [c for c in completas if c < actual][-5:]
    tr = d[d.categoria.isin(TRANSITORIOS) & d.mes.isin(ventana) & d.campana.isin(completas)]
    serie = tr.groupby("campana").siembras_ha.sum()
    prom5 = serie[anteriores].mean()
    por_cult = tr.groupby(["campana", "cultivo"]).siembras_ha.sum().unstack(fill_value=0)
    top = por_cult.loc[actual].sort_values(ascending=False).head(8).index
    verde = d[d.categoria.isin(["PERMANENTE", "SEMIPERMANENTE"])].groupby(["anio", "mes", "categoria"]).sup_verde_ha.sum().unstack(fill_value=0)
    perd = d.groupby("campana").perdidas_ha.sum()
    meses_camp = d.groupby("campana").apply(lambda g: g[["anio", "mes"]].drop_duplicates().shape[0])
    campanas_json = {
        "fuente": FUENTE, "fecha_corte": f"{int(ult.anio)}-{int(ult.mes):02d}", "campana_actual": actual, "ventana": ventana,
        "anteriores": anteriores,
        "transitorios": [{"campana": c, "siembras_ha": round(float(serie[c])), "parcial": bool(c == actual)} for c in serie.index],
        "promedio5": round(float(prom5)), "var_promedio5": round(float(100 * (serie[actual] / prom5 - 1)), 1),
        "var_anterior": round(float(100 * (serie[actual] / serie[anteriores[-1]] - 1)), 1),
        "cultivos": [{"cultivo": c, "actual": round(float(por_cult.at[actual, c])), "anterior": round(float(por_cult.at[anteriores[-1], c])),
                      "promedio5": round(float(por_cult.loc[anteriores, c].mean()))} for c in top],
        "verde": [{"mes": f"{a}-{m:02d}", "permanente": round(float(r.get("PERMANENTE", 0))), "semipermanente": round(float(r.get("SEMIPERMANENTE", 0)))}
                  for (a, m), r in verde.iterrows()],
        "perdidas": [{"campana": c, "perdidas_ha": round(float(perd[c])), "parcial": bool(c == actual), "incompleta": bool(c != actual and meses_camp[c] < 12),
                      "rotulo": "Niño costero 2023" if c == "2022-2023" else None} for c in perd.index],
    }
    base = tr[tr.campana.isin(anteriores)].groupby(["ubigeo", "campana"]).siembras_ha.sum().unstack(fill_value=0).mean(axis=1)
    act = tr[tr.campana == actual].groupby("ubigeo").siembras_ha.sum()
    nombres = d.drop_duplicates("ubigeo").set_index("ubigeo")[["provincia", "distrito"]]
    distritos = {u: {"provincia": nombres.at[u, "provincia"], "distrito": nombres.at[u, "distrito"], "actual": round(float(act.get(u, 0))),
                     "promedio5": round(float(base.get(u, 0))),
                     "var": round(float(100 * (act.get(u, 0) / base[u] - 1)), 1) if base.get(u, 0) >= BASE_MINIMA else None,
                     "base_chica": bool(base.get(u, 0) < BASE_MINIMA)} for u in nombres.index}
    return campanas_json, {"fuente": FUENTE, "fecha_corte": campanas_json["fecha_corte"], "campana_actual": actual, "ventana": ventana,
                           "base_minima_ha": BASE_MINIMA, "distritos": distritos}


def main():
    c, dist = calcular(leer_bcrp())
    guardar("agro_campanas.json", c)
    guardar("agro_distritos.json", dist)
    print(f"Corte {c['fecha_corte']}; {c['campana_actual']}: {c['transitorios'][-1]['siembras_ha']:,} ha ({c['var_promedio5']:+} % frente al promedio de 5)")


if __name__ == "__main__":
    main()

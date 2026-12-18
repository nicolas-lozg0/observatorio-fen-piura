"""
Superficie agrícola de Piura frente a El Niño (MIDAGRI-SIEA, base procesada por el BCRP Sucursal Piura), Tareas 24 y 25.

Pregunta: ¿cuánto del agro de Piura está expuesto a El Niño y qué tan grande fue el golpe la última vez?
Entrada (no versionada): data/raw/agro/piura_agro_2018_2026may_v2.csv, con el valor de la producción (producción × precio en chacra,
en miles de soles) y en_vbp (si el cultivo entra en el valor bruto de producción). El cálculo usa un esquema fijo (ESQUEMA); la
base del MIDAGRI, en otro formato, solo necesitará otro adaptador como leer_bcrp().
Limpieza (mantenimiento/avance_tarea24.md): dos filas del mismo mes, distrito y cultivo son dos productos y se SUMAN; se descartan las copias
exactas; vacíos → 0; negativos → 0.
Salidas: docs/data/agro_campanas.json y docs/data/agro_distritos.json.
Uso: python3 scripts/agro_midagri.py (entorno con requirements-local.txt; ver mantenimiento/scripts.md)
"""
import pandas as pd

from comun import RAIZ, guardar

ORIGEN = RAIZ / "data" / "raw" / "agro" / "piura_agro_2018_2026may_v2.csv"
CIFRAS = ["siembras_ha", "cosechas_ha", "perdidas_ha", "sup_verde_ha", "produccion_t", "valor_prod_miles_soles"]
CLAVE = ["campana", "anio", "mes", "provincia", "distrito", "ubigeo", "categoria", "cultivo", "en_vbp"]
ESQUEMA = CLAVE + CIFRAS
TRANSITORIOS = ("TR_PRINCIPAL", "TR_COMUN")
GRUPO = {"TR_PRINCIPAL": "transitorios", "TR_COMUN": "transitorios", "SEMIPERMANENTE": "semipermanentes",
         "PERMANENTE": "permanentes", "PASTOS": "pastos"}
FUENTE = "MIDAGRI-SIEA (base procesada por el BCRP Sucursal Piura)"
LLUVIAS = [1, 2, 3, 4]              # meses de lluvia: enero a abril, como la lluvia CHIRPS del resto del sitio
NORMAL = list(range(2019, 2026))    # promedio 2019-2025 (años completos)
BASE_PRECIOS = 2022                 # último año completo antes del Niño costero 2023
NINO = "2022-2023"


def leer_bcrp(ruta=ORIGEN):
    """Adaptador de la base del BCRP al esquema fijo."""
    return pd.read_csv(ruta, dtype={"ubigeo": str, "campana": str})[ESQUEMA]


def limpiar(d):
    d = d.drop_duplicates()  # copias exactas
    d[CIFRAS] = d[CIFRAS].fillna(0).clip(lower=0)
    return d.groupby(CLAVE, as_index=False)[CIFRAS].sum()  # dos productos con el mismo cultivo: se suman


def campana_de(anio, mes):
    return f"{anio}-{anio + 1}" if mes >= 8 else f"{anio - 1}-{anio}"


def precios_constantes(d, base):
    """Valor de la producción por año y cultivo a precios del año (o años) base: producción × precio medio en chacra del base."""
    v = d[d.en_vbp == "SI"].groupby(["anio", "cultivo"])[["produccion_t", "valor_prod_miles_soles"]].sum()
    b = v.loc[base].groupby("cultivo").sum() if isinstance(base, list) else v.loc[base]
    precio = (b.valor_prod_miles_soles / b.produccion_t).where(b.produccion_t > 0)
    return v.produccion_t.unstack(0).mul(precio, axis=0)  # cultivo × año, miles de soles


def calcular(d):
    d = limpiar(d)
    ult = d[["anio", "mes"]].drop_duplicates().sort_values(["anio", "mes"]).iloc[-1]
    anio_act, mes_act = int(ult.anio), int(ult.mes)
    actual = campana_de(anio_act, mes_act)
    orden = [8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7]
    ventana = orden[:orden.index(mes_act) + 1]
    campanas = sorted(d.campana.unique())
    completas = [c for c in campanas if set(d[d.campana == c].mes) >= set(ventana)]
    anteriores = [c for c in completas if c < actual][-5:]
    d["grupo"] = d.categoria.map(GRUPO)

    # 1. lo que hay en el campo: superficie verde por mes y grupo (promedio 2019-2025) y el año en curso
    sv = d.groupby(["anio", "mes", "grupo"]).sup_verde_ha.sum().unstack(fill_value=0)
    prom = sv[sv.index.get_level_values(0).isin(NORMAL)].groupby(level=1).mean()
    act = sv.loc[anio_act].sum(axis=1)
    total = prom.sum(axis=1)
    pico = int(total[LLUVIAS].idxmax())
    campo = {"grupos": ["transitorios", "semipermanentes", "permanentes", "pastos"], "normal": f"{NORMAL[0]}-{NORMAL[-1]}", "lluvias": LLUVIAS,
             "promedio": [{"mes": int(m), **{g: round(float(prom.at[m, g])) for g in prom.columns}} for m in prom.index],
             "anio_actual": anio_act, "actual": [{"mes": int(m), "total": round(float(v))} for m, v in act.items()],
             "pico_mes": pico, "pico_ha": round(float(total[pico]))}

    # 2. lo que dejó el Niño costero 2023
    pm = d.groupby(["anio", "mes"]).perdidas_ha.sum()
    nino = d[d.campana == NINO]
    vc = precios_constantes(d, BASE_PRECIOS)
    tot = vc.sum() / 1000  # millones de soles
    golpe = float(tot[2023] - (tot[2022] + tot[2024]) / 2)
    alt = precios_constantes(d, [2019, 2020, 2021, 2022]).sum() / 1000
    golpe_alt = float(alt[2023] - (alt[2022] + alt[2024]) / 2)
    aporte = ((vc[2023] - (vc[2022] + vc[2024]) / 2) / 1000).dropna().sort_values()
    golpe_d = {"perdidas_mes": [{"mes": f"{a}-{m:02d}", "ha": round(float(v))} for (a, m), v in pm.items()],
               "perdidas_campana": round(float(nino.perdidas_ha.sum())),
               "por_cultivo": [{"cultivo": c, "ha": round(float(v))} for c, v in nino.groupby("cultivo").perdidas_ha.sum().sort_values(ascending=False).head(8).items()],
               "por_provincia": [{"provincia": c, "ha": round(float(v))} for c, v in nino.groupby("provincia").perdidas_ha.sum().sort_values(ascending=False).items()],
               "valor_constante": {"base": BASE_PRECIOS, "anios": {int(a): round(float(v)) for a, v in tot.items() if a <= 2025},
                                   "golpe_millones": round(golpe), "golpe_pct": round(100 * golpe / ((tot[2022] + tot[2024]) / 2), 1),
                                   "golpe_base_2019_2022": round(golpe_alt),
                                   "bajan": [{"cultivo": c, "millones": round(float(v))} for c, v in aporte.head(5).items()],
                                   "suben": [{"cultivo": c, "millones": round(float(v))} for c, v in aporte.tail(3).items()]},
               "marca_verificar": max(((a, m) for (a, m) in pm.index if campana_de(a, m) == "2024-2025"), key=lambda k: pm[k])}
    golpe_d["marca_verificar"] = f"{golpe_d['marca_verificar'][0]}-{golpe_d['marca_verificar'][1]:02d}"

    # 3. qué está en juego: valor 2025 (precios corrientes) y si el cultivo está en el campo en meses de lluvia
    ult_completo = anio_act - 1
    val = d[(d.en_vbp == "SI") & (d.anio == ult_completo)].groupby("cultivo").valor_prod_miles_soles.sum().sort_values(ascending=False).head(10) / 1000
    svc = d[d.anio.isin(NORMAL)].groupby(["cultivo", "anio", "mes"]).sup_verde_ha.sum().groupby(["cultivo", "mes"]).mean().unstack(fill_value=0)
    en_lluvia = lambda c: bool(c in svc.index and svc.loc[c].max() > 0 and svc.loc[c, LLUVIAS].mean() >= 0.5 * svc.loc[c].max())
    juego = {"anio": ult_completo, "cultivos": [{"cultivo": c, "millones": round(float(v)), "en_lluvia": en_lluvia(c)} for c, v in val.items()],
             "total_millones": round(float(d[(d.en_vbp == "SI") & (d.anio == ult_completo)].valor_prod_miles_soles.sum() / 1000))}

    # detalle: siembras de transitorios por campaña (mismos meses) y la tabla de cultivos
    tr = d[d.categoria.isin(TRANSITORIOS) & d.mes.isin(ventana) & d.campana.isin(completas)]
    serie = tr.groupby("campana").siembras_ha.sum()
    por_cult = tr.groupby(["campana", "cultivo"]).siembras_ha.sum().unstack(fill_value=0)
    top = por_cult.loc[actual].sort_values(ascending=False).head(8).index
    campanas_json = {
        "fuente": FUENTE, "fecha_corte": f"{anio_act}-{mes_act:02d}", "campana_actual": actual, "ventana": ventana, "anteriores": anteriores,
        "campo": campo, "nino": golpe_d, "en_juego": juego,
        "transitorios": [{"campana": c, "siembras_ha": round(float(serie[c])), "parcial": bool(c == actual)} for c in serie.index],
        "promedio5": round(float(serie[anteriores].mean())), "var_promedio5": round(float(100 * (serie[actual] / serie[anteriores].mean() - 1)), 1),
        "cultivos": [{"cultivo": c, "actual": round(float(por_cult.at[actual, c])), "anterior": round(float(por_cult.at[anteriores[-1], c])),
                      "promedio5": round(float(por_cult.loc[anteriores, c].mean()))} for c in top],
    }
    # mapa por distrito: (a) ha en el campo en el mes pico (promedio 2019-2025), (b) pérdidas 2022-23, (c) valor del último año completo
    pico_d = d[d.anio.isin(NORMAL) & (d.mes == pico)].groupby(["ubigeo", "anio"]).sup_verde_ha.sum().groupby("ubigeo").mean()
    perd_d = nino.groupby("ubigeo").perdidas_ha.sum()
    val_d = d[(d.en_vbp == "SI") & (d.anio == ult_completo)].groupby("ubigeo").valor_prod_miles_soles.sum() / 1000
    nombres = d.drop_duplicates("ubigeo").set_index("ubigeo")[["provincia", "distrito"]]
    distritos = {u: {"provincia": nombres.at[u, "provincia"], "distrito": nombres.at[u, "distrito"], "campo_pico_ha": round(float(pico_d.get(u, 0))),
                     "perdidas_nino_ha": round(float(perd_d.get(u, 0))), "valor_millones": round(float(val_d.get(u, 0)), 1)} for u in nombres.index}
    return campanas_json, {"fuente": FUENTE, "fecha_corte": campanas_json["fecha_corte"], "pico_mes": pico, "normal": campo["normal"],
                           "anio_valor": ult_completo, "campana_nino": NINO, "distritos": distritos}


def main():
    c, dist = calcular(leer_bcrp())
    guardar("agro_campanas.json", c)
    guardar("agro_distritos.json", dist)
    n = c["nino"]["valor_constante"]
    print(f"Corte {c['fecha_corte']}; pico de lluvias: mes {c['campo']['pico_mes']}, {c['campo']['pico_ha']:,} ha; "
          f"pérdidas 2022-23: {c['nino']['perdidas_campana']:,} ha; golpe 2023: {n['golpe_millones']} millones ({n['golpe_pct']} %)")


if __name__ == "__main__":
    main()

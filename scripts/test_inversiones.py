"""Prueba mínima de inversiones_mef.leer() con un CSV inventado. Correr: python3 scripts/test_inversiones.py"""
import io

import inversiones_mef as inv

CSV = ("CODIGO_UNICO,DEPARTAMENTO,PROVINCIA,DISTRITO,COSTO_ACTUALIZADO,PIM_ANIO_ACTUAL,AVANCE_FISICO,AVANCE_EJECUCION,"
       "TIENE_F12B,IND_IOARR_EMERG,OTRA\n"
       "111,LIMA,LIMA,LIMA,100,0,50,60,SI,NO,x\n"      # fuera de Piura, pero su CUI está en el gasto: entra
       "222,PIURA,PIURA,PIURA,100,10,120,80,SI,NO,x\n"  # en Piura con PIM: entra (avance > 100 se guarda tal cual)
       "333,PIURA,PAITA,PAITA,100,0,10,10,NO,NO,x\n"    # en Piura sin PIM y sin CUI buscado: no entra
       "444,TUMBES,TUMBES,TUMBES,100,5,10,10,NO,NO,x\n")  # fuera de Piura y sin CUI buscado: no entra
inv.abrir = lambda url: io.BytesIO(CSV.encode("utf-8"))
partes, n = inv.leer({"111"})
cuis = sorted(c for p in partes for c in p["CODIGO_UNICO"])
assert n == 4, n
assert cuis == ["111", "222"], cuis
assert list(partes[0].columns) == inv.COLUMNAS, "solo las columnas pedidas"
print("OK")

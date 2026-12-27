"""Cotação demonstrativa — dados fictícios, sem preço real."""
import csv, sys
from pathlib import Path
DATA=Path(__file__).parents[1]/"data/catalogo_ficticio.csv"
def carregar():
    with DATA.open(encoding="utf-8") as f: return list(csv.DictReader(f))
def buscar(termo):
    termo=termo.lower().replace(" ","")
    return [r for r in carregar() if termo in r["codigo"].lower() or termo==f"{r['interno_mm']}x{r['externo_mm']}x{r['largura_mm']}"]
if __name__=="__main__":
    args=[a for a in sys.argv[1:] if a!="--medida"]
    termo=args[0] if args else "6205"
    print("DEMONSTRATIVO — dados e valores fictícios")
    for r in buscar(termo):
        print(f"{r['codigo']} | {r['interno_mm']}x{r['externo_mm']}x{r['largura_mm']} mm | {r['vedacao']} | exemplo R$ {r['preco_exemplo']}")

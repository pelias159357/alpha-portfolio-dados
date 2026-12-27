"""KPIs demonstrativos com dados fictícios."""
import csv, sqlite3
from pathlib import Path
from collections import defaultdict
data=Path(__file__).parents[1]/"data/vendas_ficticias.csv"
rows=list(csv.DictReader(data.open(encoding="utf-8")))
receita=sum(float(r["valor"]) for r in rows)
print("DEMONSTRATIVO — dados fictícios")
print(f"Pedidos: {len(rows)} | Receita exemplo: R$ {receita:,.2f} | Ticket médio: R$ {receita/len(rows):,.2f}")
por_cat=defaultdict(float)
for r in rows: por_cat[r["categoria"]]+=float(r["valor"])
for k,v in sorted(por_cat.items(),key=lambda x:-x[1]): print(k, f"R$ {v:,.2f}")
con=sqlite3.connect(":memory:"); con.execute("CREATE TABLE vendas(mes TEXT,categoria TEXT,valor REAL)")
con.executemany("INSERT INTO vendas VALUES(?,?,?)",[(r["mes"],r["categoria"],r["valor"]) for r in rows])
print("SQL por mês:", con.execute("SELECT mes,ROUND(SUM(valor),2) FROM vendas GROUP BY mes").fetchall())

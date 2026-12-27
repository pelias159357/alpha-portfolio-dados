"""Checagem ATS educativa — exemplo fictício."""
from pathlib import Path
base=Path(__file__).parents[1]/"data"
cv=(base/"curriculo_exemplo.txt").read_text(encoding="utf-8").lower()
vaga=(base/"vaga_exemplo.txt").read_text(encoding="utf-8").lower()
keywords=["python","sql","excel","atendimento","vendas","estoque","relatórios"]
secoes=["resumo","experiência","formação","habilidades","contato"]
print("DEMONSTRATIVO — sem garantia de entrevista/emprego")
print("Seções presentes:", [s for s in secoes if s in cv])
print("Palavras-chave encontradas:", [k for k in keywords if k in cv and k in vaga])
print("Palavras-chave ausentes:", [k for k in keywords if k in vaga and k not in cv])

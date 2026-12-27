"""Simulador educativo — taxa hipotética, sem oferta/aprovação."""
import argparse
p=argparse.ArgumentParser(); p.add_argument("--valor",type=float,default=10000); p.add_argument("--meses",type=int,default=24); p.add_argument("--taxa-hipotetica",type=float,default=1.5)
a=p.parse_args(); i=a.taxa_hipotetica/100
parcela=a.valor*i/(1-(1+i)**-a.meses) if i else a.valor/a.meses
print("EDUCATIVO/HIPOTÉTICO — não é taxa real nem promessa de aprovação")
print(f"Valor exemplo R$ {a.valor:,.2f} em {a.meses}x: parcela Price ilustrativa R$ {parcela:,.2f}")
print("Alerta: nunca taxa antecipada, senha ou Pix para liberar empréstimo.")

-- Demonstrativo
SELECT codigo, vedacao FROM catalogo WHERE interno_mm=25 AND externo_mm=52;
SELECT vedacao, COUNT(*) qtd FROM catalogo GROUP BY vedacao;

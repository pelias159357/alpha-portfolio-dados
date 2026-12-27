-- Demonstrativo
SELECT mes, SUM(valor) receita, AVG(valor) ticket_medio FROM vendas GROUP BY mes;
SELECT categoria, SUM(valor) receita FROM vendas GROUP BY categoria ORDER BY receita DESC;

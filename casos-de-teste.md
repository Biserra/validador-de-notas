# Casos de Teste — Validador de Notas

| # | Entrada | Resultado esperado | Tipo |
|---|---------|--------------------|------|
| 1 | -1 | Nota inválida | Negativo / borda |
| 2 | 0 | Reprovado | Borda inferior válida |
| 3 | 5 | Reprovado | Positivo |
| 4 | 6 | Aprovado | Borda da aprovação |
| 5 | 10 | Aprovado | Borda superior válida |
| 6 | 11 | Nota inválida | Negativo / borda |

## Observação de QA

Os valores 0 e 10 são os limites válidos da faixa. Os casos -1 e 11
verificam se o programa rejeita o primeiro valor fora de cada limite,
que é onde erros de comparação (`<` no lugar de `<=`, por exemplo)
costumam aparecer.
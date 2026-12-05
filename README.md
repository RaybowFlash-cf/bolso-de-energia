# Bolso de Energia

Estima a conta de luz aparelho por aparelho a partir de um CSV simples
(nome, watts, horas/dia, dias/mês), ranqueia os vilões de consumo e sugere
onde um corte de 20% pagaria a conta mais rápido.

## Ideia inédita

A conta chega como um número opaco da concessionária. O Bolso decompor esse
número em **decisões**: cada aparelho vira uma linha de custo visível, com
"selo de vilão" para os três maiores gastadores.

## Como rodar

```powershell
python energia.py                 # usa exemplo.csv ao lado do script
python energia.py --tarifa 0.92   # R$ por kWh
```

Formato do CSV: `nome,watts,horas_por_dia,dias_por_mes`

## Stack

Python 3 stdlib (`csv`, `argparse`).

## Próximos passos

- Comparar com a conta real (informe o total e veja o resíduo)
- Faixas de bandeira (verde/amarela/vermelha) na tarifa
- Gráfico ASCII mensal

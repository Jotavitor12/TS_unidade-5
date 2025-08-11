# Validação de Voucher - Mutation Testing

Este projeto contém a implementação da função `validar_voucher` e sua suíte de testes, desenvolvida para garantir a qualidade do código através de Mutation Testing com a ferramenta `mutmut`.

## Funcionalidade

A função `validar_voucher` verifica se o valor de uma compra é elegível para um voucher de desconto, segundo a regra:

- Válido para valores entre R$ 50,00 e R$ 500,00 (inclusive).

## Testes

Os testes foram criados utilizando a técnica de Análise de Valor Limite (AVL) e cobrem:

- Valores abaixo do limite inferior (ex.: 49.99)
- Valor exatamente no limite inferior (50.00)
- Valores intermediários (ex.: 300.00)
- Valor exatamente no limite superior (500.00)
- Valores acima do limite superior (ex.: 500.01)

## Mutation Testing

Foi utilizado o `mutmut` para avaliar a qualidade dos testes, garantindo que todos os mutantes gerados fossem “mortos” (detectados pelos testes), alcançando 100% de efetividade.

## Como executar

### Rodar os testes

```bash
pytest -v

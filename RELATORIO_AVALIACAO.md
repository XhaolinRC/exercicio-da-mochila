# Relatório de Avaliação dos Métodos

## Objetivo

O objetivo deste trabalho foi implementar e comparar soluções para o problema da mochila 0/1 usando os seguintes métodos:

- Algoritmo Exato;
- First Fit;
- Best Fit;
- Worst Fit;
- Subida de Encosta.

A comparação foi feita considerando:

- valor total encontrado;
- peso total utilizado;
- itens escolhidos;
- tempo de execução;
- gap em relação ao resultado ótimo.

## Instância utilizada

Foi usado o arquivo `f1_l-d_kp_10_269`.

A primeira linha do arquivo é:

```text
10,269
```

Isso indica:

- 10 itens;
- capacidade máxima da mochila igual a 269.

As linhas seguintes estão no formato:

```text
valor,peso
```

## Resultados

| Algoritmo | Valor total | Peso total | Itens escolhidos | Gap |
|---|---:|---:|---|---:|
| Algoritmo Exato | 295 | 269 | 2, 3, 4, 8, 9, 10 | 0,00% |
| First Fit | 208 | 260 | 1, 2, 3, 4, 5, 10 | 29,49% |
| Best Fit | 123 | 251 | 1, 7, 6, 2 | 58,31% |
| Worst Fit | 214 | 227 | 2, 5, 4, 10, 3, 8 | 27,46% |
| Subida de Encosta | 295 | 269 | 2, 3, 4, 8, 9, 10 | 0,00% |

## Avaliação individual

### Algoritmo Exato

O Algoritmo Exato foi usado como referência, pois encontra a solução ótima. Ele obteve valor 295 e peso 269, ocupando toda a capacidade disponível da mochila.

Esse método é mais completo porque usa Programação Dinâmica. Ele precisa montar uma tabela para avaliar as melhores escolhas possíveis. Por isso, embora tenha encontrado o melhor resultado, pode ser mais pesado em problemas com muitos itens ou grande capacidade.

### First Fit

O First Fit foi rápido e simples. Ele apenas percorreu os itens na ordem original e colocou cada item que coube na mochila.

O problema desse método é que ele não analisa se o item possui bom valor ou boa relação entre valor e peso. Por isso, encontrou valor 208, abaixo do ótimo.

### Best Fit

O Best Fit escolheu os itens tentando deixar a menor sobra de capacidade. Ele tentou preencher a mochila rapidamente.

Nesta instância, esse comportamento prejudicou o resultado, pois alguns itens pesados ocuparam muito espaço e não trouxeram valor suficiente. Por isso, obteve apenas 123, sendo o pior resultado entre os métodos.

### Worst Fit

O Worst Fit escolheu itens que deixavam maior sobra de capacidade. Na prática, isso fez com que ele selecionasse itens menores primeiro.

Entre as heurísticas simples, foi o melhor resultado, alcançando valor 214. Mesmo assim, ficou abaixo do ótimo, com gap de 27,46%.

### Subida de Encosta

A Subida de Encosta usou soluções iniciais aleatórias e depois tentou melhorar essas soluções por meio de adição e troca de itens.

Ela precisou de mais etapas que First Fit, Best Fit e Worst Fit, porque realizou várias tentativas e melhorias locais. Mesmo assim, conseguiu chegar à mesma solução do Algoritmo Exato, com valor 295 e peso 269.

## Comparação geral

O método mais confiável foi o Algoritmo Exato, pois garante a melhor solução. A Subida de Encosta também teve excelente desempenho nesta instância, encontrando o mesmo resultado ótimo.

Os métodos First Fit, Best Fit e Worst Fit foram mais simples e rápidos, mas não garantiram a melhor solução. Eles dependem muito da ordem e do critério usado para escolher os itens.

## Conclusão

A melhor solução encontrada foi formada pelos itens 2, 3, 4, 8, 9 e 10, com valor total 295 e peso total 269.

O Algoritmo Exato e a Subida de Encosta chegaram ao melhor resultado. O Worst Fit foi o melhor entre as heurísticas simples. O First Fit foi rápido, mas ficou abaixo do ótimo. O Best Fit apresentou o pior resultado nesta instância.

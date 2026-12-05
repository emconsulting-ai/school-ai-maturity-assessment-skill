---
name: school-ai-maturity-assessment
description: Aplica e analisa um assessment de maturidade em IA para escolas e turmas — alunos, professores e gestão — em quatro segmentos (ensino fundamental anos finais, ensino médio, técnico/jovem empreendedor e ensino superior). Gera os questionários adaptados por segmento, calcula o nível de maturidade por dimensão a partir das respostas (CSV), e redige o relatório com plano de ação e metas para o próximo ano letivo. Use quando o usuário pedir "assessment de IA para escola", "maturidade em IA dos alunos/professores", "diagnóstico de IA na educação", "questionário de uso de IA na escola" ou um "plano de ação de IA para a escola".
---

# Assessment de maturidade em IA para escolas

A skill mede como uma escola (ou uma turma) usa IA hoje e transforma o resultado em um plano de ação com metas para o próximo ano letivo. Funciona em três tempos: **gerar o questionário**, **calcular a maturidade** e **escrever o relatório**.

## 1. Gerar o questionário

Pergunte (se não vier no pedido):
- Segmento: `fundamental` (anos finais, 11–14 anos), `medio`, `tecnico` (técnico/jovem empreendedor) ou `superior`.
- Públicos: alunos, professores, gestão (pode ser mais de um).
- Formato de aplicação: formulário online (Google Forms/Microsoft Forms) ou impresso.

Use `references/questionario.md`. As perguntas base valem para todos os segmentos; aplique as adaptações de linguagem e os itens extras do segmento escolhido. Para o ensino fundamental, use linguagem simples e **não colete nome, e-mail ou qualquer dado que identifique o aluno**; colete apenas turma e ano. Questionários com menores de idade precisam de autorização da escola e comunicação aos responsáveis.

## 2. Calcular a maturidade

As respostas devem ser exportadas em CSV com uma coluna por item (`A1`…`A15` para alunos, `P1`…`P15` para professores, `G1`…`G10` para gestão), valores de 1 a 5, e as colunas `publico` e `turma`.

```bash
python3 scripts/calcular_maturidade.py examples/respostas_exemplo.csv --saida output/
```

O script gera `output/resultado.json` e `output/resumo.md` com: média por dimensão e por público, nível de maturidade (1 a 5), distribuição por turma e as 3 dimensões mais fracas. Dimensões e mapeamento de itens estão em `references/dimensoes.md`.

## 3. Escrever o relatório

Estrutura em `references/plano-de-acao.md`:
1. Resumo executivo (1 página): nível geral, maior força, maior lacuna.
2. Resultados por dimensão e por público (gráfico de radar + tabela).
3. Comparação alunos × professores (onde a percepção diverge mais de 1 ponto, destaque).
4. Plano de ação: para cada dimensão fraca, 2 a 3 ações com responsável, prazo e indicador.
5. Metas para o próximo ano letivo: metas SMART por dimensão (ex.: "80% dos professores com formação básica em IA até o fim do 1º semestre").

## Regras

- Não ranqueie alunos nem professores individualmente. O assessment avalia a escola, não pessoas.
- Resultados por turma só com pelo menos 10 respostas; abaixo disso, agregue.
- Não faça afirmações sobre desempenho acadêmico a partir deste questionário.
- Metas devem ser alcançáveis no ano letivo e ligadas a uma ação concreta do plano.
- Quando a escola tiver identidade visual própria, aplique-a ao relatório; caso contrário, use um visual neutro.

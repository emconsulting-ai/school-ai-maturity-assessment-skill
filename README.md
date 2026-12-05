# School AI Maturity Assessment Skill

> Assessment de maturidade em IA para escolas e turmas: questionários para alunos, professores e gestão em quatro segmentos, cálculo do nível por dimensão e relatório com plano de ação e metas para o próximo ano letivo.

**Educação · Literacia em IA · Assessment** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* An Agent Skill to assess AI maturity in schools (middle school, high school, technical/entrepreneurship programs and higher education). It provides questionnaires for students, teachers and school leaders across 5 dimensions, a Python scorer that turns survey exports (CSV) into maturity levels, and a report structure with an action plan and SMART goals for the next school year.

## O que faz

- Questionário base com 15 itens para alunos, 15 para professores e 10 para gestão, em escala 1–5
- Cinco dimensões: conhecimento e literacia, uso pedagógico, pensamento crítico e ética, regras e cultura escolar, infraestrutura
- Adaptações de linguagem e itens extras para fundamental (anos finais), médio, técnico/jovem empreendedor e superior
- Script em Python (`scripts/calcular_maturidade.py`, sem dependências) que calcula médias por dimensão, público e turma, aponta as dimensões mais fracas e as divergências entre alunos e professores
- Banco de ações por dimensão e modelo de metas SMART
- Regras de privacidade: sem coleta de dados pessoais de alunos, sem ranking individual, turmas com menos de 10 respostas agregadas

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça, por exemplo: *"Monte o assessment de maturidade em IA para o ensino médio da minha escola"* ou envie o CSV de respostas e peça o relatório com plano de ação.

O cálculo também roda isoladamente (Python 3):

```bash
python3 scripts/calcular_maturidade.py examples/respostas_exemplo.csv --saida output/
```

## Arquivos

- `SKILL.md`
- `references/questionario.md`
- `references/dimensoes.md`
- `references/plano-de-acao.md`
- `scripts/calcular_maturidade.py`
- `examples/respostas_exemplo.csv`

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios. O arquivo `examples/respostas_exemplo.csv` foi gerado aleatoriamente e não contém respostas reais de nenhuma escola, aluno ou professor. Nenhum dado de cliente está incluído.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai

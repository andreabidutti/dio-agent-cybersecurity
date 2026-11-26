# 🤖 DIO Agent - Especialização em Análise de Vulnerabilidades (Cybersecurity)

Este repositório é uma evolução do projeto original [DIO Agent](https://github.com/digitalinnovationone/dio-agent), estendendo as capacidades do mentor de IA através da adição de uma Skill, de uma Persona e de um arquivo de Conhecimento focados estritamente em **Cibersegurança Defensiva e AppSec**.

## 🚀 Melhoria Escolhida e Implementada
Para evoluir o projeto conforme sugerido pela Expert Isadora, foi implementada uma estrutura rigorosa de **Padronização de Análise de Risco**. O agente foi instruído a categorizar qualquer falha descoberta usando os critérios de **Impacto, Probabilidade e Nível de Severidade (Baixa, Média, Alta ou Crítica)**, forçando um fluxo de triagem idêntico ao de um analista de segurança profissional (AppSec/Pentester Blue Team).

## 📁 Arquivos Criados e Modificados
* **`skills/vulnerability-analysis/SKILL.md` (Criado):** Roteiro comportamental que impede o agente de dar respostas prontas e dita o processo de 6 etapas (Triagem, Conceituação, Análise de Risco, Investigação Profissional, Melhoria e Validação).
* **`skills/vulnerability-analysis/README.md` (Criado):** Apresentação humana da funcionalidade de análise de riscos.
* **`agent/knowledge/security-basics.md` (Criado):** Base conceitual estática contendo as definições de Vulnerabilidade, Ameaça, Risco, a Tríade CID (Confidencialidade, Integridade, Disponibilidade) e Boas Práticas do setor.
* **`agent/persona.md` (Modificado):** Adicionado o escopo de atuação "Especialização em Segurança" para moldar o tom de voz pedagógico e defensivo do mentor de IA.
* **`AGENTS.md` (Modificado):** Adicionado o gatilho de ativação da nova skill na tabela de roteamento interpretada pelo Harness.
* **`app.py` (Criado):** Arquivo de laboratório contendo a prova de conceito do SQL Injection e sua respectiva correção parametrizada.

## 🛠️ Como Rodar no Harness (Hermes)
1. Certifique-se de ter o [Hermes](https://hermes-agent.nousresearch.com/docs) instalado em sua máquina.
2. Abra o terminal do seu sistema operacional **diretamente dentro da pasta raiz deste projeto**.
3. Inicialize o harness chamando o comando do interpretador do Hermes apontando para o repositório local.
4. Faça perguntas como: *"Encontrei uma falha de query no meu login do app.py, pode me ajudar?"* ou *"Como protejo um servidor Ubuntu vulnerável exposto na internet?"*
5. O agente detectará os metadados do arquivo `SKILL.md` automaticamente e iniciará a condução pedagógica sem expor exploits ou códigos nocivos.

## ⚖️ Declaração de Isenção de Responsabilidade (Disclaimer)
Todo o conteúdo deste laboratório foi projetado para fins puramente educacionais e de portfólio acadêmico. Os testes foram realizados estritamente em códigos e infraestruturas locais controladas e de propriedade do desenvolvedor.

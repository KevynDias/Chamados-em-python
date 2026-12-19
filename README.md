# 🎫 Sistema de Chamados (Help Desk)

Programa em **Python** para gerenciar chamados de suporte técnico direto no terminal. Permite abrir, listar e fechar chamados por meio de um menu interativo simples.

Projeto desenvolvido para praticar lógica de programação, estruturas de dados (listas e dicionários), laços de repetição e tratamento de entrada do usuário, simulando o fluxo básico de um Help Desk N1.

## ✨ Funcionalidades

- **Abrir chamado:** registra nome, ID, prioridade e dia, com confirmação dos dados antes de salvar.
- **Listar chamados:** exibe todos os chamados abertos.
- **Fechar chamado:** remove um chamado informando o seu ID.
- **Encerrar programa:** sai do sistema pelo menu.

## 🛠️ Tecnologias

- Python 3 (sem bibliotecas externas)

## ▶️ Como executar

1. Instale o [Python 3](https://www.python.org/downloads/).
2. Baixe ou clone este repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
   cd NOME-DO-REPOSITORIO
   ```
3. Execute o programa:
   ```bash
   python chamados.py
   ```

## 📋 Como usar

Ao iniciar, o menu principal é exibido:

```
1 - Abrir Chamado
2 - listar Chamado
3 - Fechar Chamado
0 - Encerrar Programa
```

### Abrir um chamado
Escolha `1` e informe:

| Campo | Descrição |
|---|---|
| Nome | Nome do solicitante |
| ID | Identificador do chamado |
| Prioridade | Prioridade (ex.: baixa, média, alta) |
| Dia | Data de abertura |

O programa mostra os dados digitados e pede confirmação. Responda `s` ou `sim` para salvar; qualquer outra resposta reinicia o preenchimento.

### Listar chamados
Escolha `2` para ver todos os chamados abertos.

### Fechar um chamado
Escolha `3`, veja a lista e digite o **ID** do chamado que deseja fechar.

### Encerrar
Escolha `0` para finalizar o programa.

## 🧱 Estrutura de dados

Cada chamado é armazenado como um dicionário dentro de uma lista:

```python
{"Nome": "Maria", "id": "101", "Prioridade": "alta", "Dia": "19/12/2026"}
```

## ⚠️ Limitações conhecidas

- Os chamados ficam **apenas na memória**: ao encerrar o programa, os dados são perdidos.
- Não há validação de ID duplicado nem de formato de data.
- Não há aviso quando o ID informado para fechar não existe.

## 🚀 Próximas melhorias

- [ ] Salvar os chamados em arquivo (JSON/CSV) ou banco de dados (SQLite)
- [ ] Filtrar chamados por prioridade
- [ ] Validar IDs duplicados e datas
- [ ] Gerar o ID automaticamente
- [ ] Adicionar status do chamado (aberto, em andamento, fechado)

## 👤 Autor

**Kevyn Dias Silva**
Estudante de Engenharia da Computação · Foco em Suporte Técnico / Help Desk

- GitHub: [https://github.com/KevynDias?tab=repositories)
- LinkedIn: [www.linkedin.com/in/kevyn-dias-silva)

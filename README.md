<<<<<<< HEAD
# Sentinela-logs
O Sentinela de Logs é um projeto introdutório de cibersegurança que simula a análise de logs de autenticação para identificar comportamentos suspeitos, como tentativas de força bruta.
=======
# 🛡️ Sentinela de Logs

## Descrição
O Sentinela de Logs é um projeto introdutório de cibersegurança que simula a análise
de logs de autenticação para identificar comportamentos suspeitos, como tentativas
de força bruta, utilizando Python e SQLite.

O projeto foi criado com foco em aprendizado prático, unindo programação,
banco de dados e conceitos básicos de redes e segurança defensiva.

---

## Objetivo
Desenvolver competências fundamentais em:
- Análise e interpretação de logs
- Identificação de padrões anômalos
- Automação de tarefas de segurança
- Armazenamento de evidências em banco de dados
- Pensamento analítico aplicado à cibersegurança

---

## Cenário Simulado
Um servidor recebe múltiplas tentativas de login.
Algumas falham repetidamente em um curto espaço de tempo, o que pode indicar
um possível ataque de força bruta.

O Sentinela de Logs analisa esses eventos e gera alertas de segurança
baseados em regras simples.

---

## Tecnologias Utilizadas
- Python 3
- SQLite
- Terminal Linux

---

## Estrutura do Projeto
sentinela-logs/
├── analyzer.py # Script principal de análise
├── auth.log # Arquivo de logs simulados
├── sentinela.db # Banco de dados SQLite
└── README.md # Documentação do projeto

---

## Exemplo de Alerta Gerado
ALERTA DE SEGURANÇA
IP suspeito: 192.168.1.10
Tentativas falhadas: 3
Intervalo de tempo: 7 segundos
Possível ataque: Força Bruta


## Como Executar
1. Clone o repositório ou acesse a pasta do projeto
2. Execute o script principal:

```bash
python3 analyzer.py

>>>>>>> 41b648e (First realease of Sentinela Logs Script)

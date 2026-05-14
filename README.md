# Projeto Prático: Internet das Coisas (IoT) com ESP32

Este repositório contém o código desenvolvido para a disciplina de Fundamentos da Internet das Coisas, como parte do curso de Análise e Desenvolvimento de Sistemas da PUCPR. O objetivo da atividade foi configurar um ambiente de desenvolvimento embarcado e estabelecer comunicação em tempo real com a nuvem.

## 🛠️ Ambiente e Tecnologias

A infraestrutura do projeto foi montada com as seguintes ferramentas:

- **Hardware:** Placa microcontroladora ESP32 conectada a um sensor de umidade para a coleta física dos dados do ambiente.
- **Máquina Virtual (VM):** Utilizada no Windows para padronizar e isolar o ambiente de desenvolvimento.
- **Thonny IDE:** Ambiente de desenvolvimento configurado na VM para a escrita, execução e comunicação com a placa.
- **MicroPython 3:** Firmware instalado no ESP32 para permitir a programação e execução dos scripts em Python.

## 🚀 Funcionalidades e Fluxo da Aplicação

O código embarcado no ESP32 realiza as seguintes rotinas:

1. **Conexão Wi-Fi:** Estabelecimento de conexão do microcontrolador com a rede local de internet.
2. **Requisição Web:** Execução de um teste prático de conectividade, realizando a leitura de uma página web externa.
3. **Coleta e Processamento:** Leitura dos dados físicos através do sensor de umidade.
4. **Integração com ThingSpeak:** Autenticação via Chave de API para envio dos dados processados.
5. **Monitoramento em Tempo Real:** Transmissão contínua das informações para a plataforma ThingSpeak, permitindo a visualização dos dados em dashboards remotos.

---
*Nota: Por questões de segurança, as credenciais de rede Wi-Fi e a chave da API do ThingSpeak foram omitidas do código fonte disponibilizado neste repositório.*

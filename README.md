# python-port-scanner# 🛡️ Python Port Scanner com Banner Grabbing

Este é um script de automação em Python focado em Segurança Ofensiva (Red Team). Ele foi desenvolvido para agilizar a fase de **Enumeração e Reconhecimento (Recon)** durante um Teste de Invasão (Pentest).

## 🚀 Como Funciona
O script utiliza a biblioteca nativa `socket` para testar conexões TCP em portas de serviços comuns. Ao encontrar uma porta aberta, ele realiza uma técnica chamada **Banner Grabbing**, forçando o serviço a responder para capturar a *fingerprint* (metadados e versões) do alvo.

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* **Socket** (Biblioteca nativa para comunicação em rede)
* **Datetime** (Para registro de timestamp do escaneamento)

## 📋 Demonstração de Uso
Quando executado, o script solicita um IP/Host e faz a varredura automática:

*(DICA EXTRA: Se quiser, pode simplesmente arrastar o print daquela tela preta com o resultado do teste diretamente para dentro deste editor de texto! O GitHub vai gerar um código de imagem automaticamente e o print vai aparecer fixado aqui para as pessoas verem o seu programa a funcionar de verdade).*

## 🧠 Aprendizados Coletados
* Conceitos fundamentais de redes e funcionamento de portas TCP.
* Diferença prática entre as fases de Recon, Enumeração e Exploração em um Pentest.
* Importância da análise de risco ao mapear serviços expostos (como servidores Apache/PHP) e suas respectivas versões.
Um scanner de portas TCP simples com Banner Grabbing desenvolvido em python para automação de Reconhecimento em Cibersegurança 

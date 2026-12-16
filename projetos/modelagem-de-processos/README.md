# Modelagem de Processos e Sistemas

Modelagem de processos de negócio e de requisitos de sistema, com BPMN 2.0 e UML.

## Processo de solicitação de viagens corporativas (BPMN 2.0)

Diagrama modelado no bpmn.io representando o fluxo completo de uma solicitação de viagem corporativa, com três participantes em raias separadas:

- **Colaborador** — solicita a viagem e recebe os vouchers
- **Gestor** — aprova ou reprova a solicitação e o orçamento
- **Agente de viagens** — pesquisa passagens e hospedagem, envia o orçamento e realiza a compra

Os pontos de decisão foram modelados com gateways exclusivos (XOR), incluindo o ciclo de nova pesquisa quando o orçamento é rejeitado e os três encerramentos possíveis do processo: solicitação reprovada, viagem cancelada ou viagem confirmada.

## Sistema de controle de hotel (UML)

Diagrama de casos de uso com dois atores:

- **Hóspede** — reservar quarto, check-in, solicitar serviços e check-out
- **Funcionário** — manter cadastro de hóspedes, registrar solicitações e realizar quitação de valores

## Ferramentas

BPMN 2.0 · UML · bpmn.io

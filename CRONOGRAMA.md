# Cronograma de execução

[Retomar](STATUS.md) · [Projeto e cálculos](docs/projeto.md) · [Equipamentos](controle/equipamentos.csv) · [Custos](controle/orcamento.csv) · [Testes](controle/testes.md)

Planejamento inicial de **40 dias úteis de atividade em 8 semanas**, considerando cinco dias por semana. W identifica uma etapa, D identifica um dia útil contado do início de W01. W00 documenta o trabalho já feito. As datas são relativas porque ainda faltam a disponibilidade do proprietário e os prazos dos fornecedores. Esperas por material, agenda de terceiros, secagem, cura e retrabalho podem prolongar o calendário. Registre o realizado no [diário](STATUS.md).

| Etapa | Dias | Duração | Responsável principal sugerido | Resultado esperado |
|---|---|---:|---|---|
| W00 · Referência | Concluída | — | Agente | R01 e contexto recuperáveis |
| W01 · Inventário | D01–03 | 3 dias | Proprietário e agente | Modelos, medidas e lacunas |
| W02 · Acústica | D04–07 | 4 dias | Agente e responsável pelo áudio | Câmara calculada para o falante |
| W03 · Integração | D08–10 | 3 dias | Proprietário, agente e instalador | Moldes, acessos e interferências |
| W04 · Projeto executivo | D11–15 | 5 dias | Agente e marcenaria | R02 conferida e orçamento |
| W05 · Suprimentos | D16–20 | 5 dias | Proprietário e fornecedores | Material recebido e conferido |
| W06 · Usinagem | D21–24 | 4 dias | Marcenaria | Painéis e perfis verificados |
| W07 · Montagem a seco | D25–28 | 4 dias | Marcenaria e proprietário | Encaixes testados e estrutura ajustada |
| W08 · Acabamento | D29–32 | 4 dias | Marcenaria e gráfica | Gabinete acabado e arte aplicada |
| W09 · Bancada | D33–36 | 4 dias | Técnico e proprietário | Áudio, vídeo e controles ensaiados |
| W10 · Instalação | D37–40 | 4 dias | Instalador e proprietário | Aceite e documentação do construído |

## Sequência e dependências

W01 alimenta W02 e W03. As medições da tela e a avaliação da parede podem avançar enquanto se aguarda a ficha do falante. A R02 depende de ambas. Cotações e provas de arte podem começar cedo. A geometria definitiva precede os cortes e a montagem a seco precede a impressão final. Se faltar material em D20, mova o começo de W06 para depois da conferência de recebimento.

### W00 · Referência disponível

- [x] Consolidar [plano R01](projeto/R01/Plano_Bartop_MDF15.pdf), imagem, CSV e perfis, distinguindo metas e hipóteses.
- [x] Conferir as quantidades e a seção geométrica. Preparar instruções de retomada, fichas e testes.

### W01 · Identificar componentes e local

**Entrada** — R01 e informações disponíveis do proprietário.

- [ ] **D01** — Registrar AF01, TV01 e MX01. Anotar o que já existe, quais modelos ainda são candidatos e as fontes das especificações.
- [ ] **D02** — Medir os quatro microfones e suportes, controles, grade, amplificação, fonte, reprodutor, cabos e guitarra. Fotografar os encaixes com régua, preservando a privacidade.
- [ ] **D03** — Levantar largura e altura disponíveis, alcance dos microfones, pontos de energia, tipo de parede e acesso de manutenção. Abrir orçamento e marcar o que falta.

**Saída** — [Inventário](controle/equipamentos.csv) atualizado com fonte, unidade e grau de confirmação. Identificar quais itens bloqueiam cada desenho.

### W02 · Definir a caixa acústica

**Entrada** — Modelo e documentação de AF01. Se faltarem, manter apenas cenários e prosseguir nos itens independentes da W03.

- [ ] **D04** — Conferir a recomendação do fabricante, volume útil ou bruto, caixa selada ou dutada, impedância, potência e compatibilidade com a amplificação.
- [ ] **D05** — Somar volumes internos do falante, reforços e demais intrusões. Para caixa dutada, definir sintonia e geometria do duto com base no modelo e verificar seu espaço.
- [ ] **D06** — Recalcular vão de J, posição de ambas as divisórias e espaços para mixer e controles. Conferir a profundidade do conjunto inclinado, inclusive respiro e bornes.
- [ ] **D07** — Documentar cálculo, hipóteses e tolerâncias em `projeto/R02/acustica.md`. Se o falante pedir outra litragem, apresentar o impacto e registrar a decisão.

**Saída** — Volume líquido, formato e recorte sustentados por dados do modelo. Identificar separadamente tudo que ainda exigir medição.

### W03 · Conferir a montagem dos equipamentos

**Entrada** — Dimensões reais ou desenhos cotados e posição provisória de J.

- [ ] **D08** — Testar molde da tela com suporte, moldura, cabos e acesso aos conectores. Verificar o campo de visão com quatro microfones guardados.
- [ ] **D09** — Posicionar falante, grade, mixer, botões, suportes e guitarra com moldes 1:1. Verificar extração dos microfones, curso dos controles e passagem de fios sem comprometer a câmara.
- [ ] **D10** — Desenhar caminhos de sinal e alimentação, ventilação e acesso para manutenção. Estimar massa e discutir com o instalador como a estrutura receberá apoio na parede.

**Saída** — Lista de interferências resolvidas ou pendentes e desenho de interfaces com as referências de medição. Testes T01 a T03 têm critérios definidos.

### W04 · Revisar o plano executivo

**Entrada** — Resultados da W02 e W03. A marcenaria informa espessura de chapa e ferramentas previstas.

- [ ] **D11** — Revisar laterais A, fundo B, base C, tampo F e divisórias J. Incluir acesso, reforços e apoio definidos com a marcenaria.
- [ ] **D12** — Atualizar D, E, G, H e I. Cotar cada recorte e furação por uma origem inequívoca. Indicar face de referência e sentidos dos chanfros.
- [ ] **D13** — Gerar PDF, CSV, DXFs e mapa de aproveitamento da R02. Separar medidas brutas e acabadas. Recontar chapas, retalhos e perdas.
- [ ] **D14** — Importar os DXFs em mm, comparar duas dimensões conhecidas, verificar contornos e testar moldes físicos com os aparelhos. Registrar T01 a T03.
- [ ] **D15** — Comparar cotações, revisar mudanças R01 → R02 com o proprietário e registrar pendências ou aceite para fabricação.

**Saída** — Pasta R02 consistente, orçamento e decisão de corte registrados. Se algum aparelho só chegar em W05, manter seu recorte pendente até repetir o teste com a peça recebida.

### W05 · Comprar e conferir materiais

**Entrada** — Lista revisada e orçamento aceito pelo proprietário.

- [ ] **D16** — Atualizar itens, quantidades, fretes, prazos e responsável pela compra. Separar componentes disponíveis dos que precisam ser adquiridos.
- [ ] **D17–18** — Acompanhar encomendas e combinar com a marcenaria as faces, acabamento e dimensões úteis do material.
- [ ] **D19** — Conferir modelo e medidas de cada aparelho recebido, ferragens e espessura da chapa em mais de um ponto.
- [ ] **D20** — Repetir verificações pendentes. Se algo mudou, revisar todos os desenhos afetados e substituir a lista enviada à oficina antes de cortar.

**Saída** — Materiais compatíveis e revisão de fabricação identificada. Registrar substituições, custos e atrasos.

### W06 · Cortar e usinar

**Entrada** — Arquivos da mesma revisão e material conferido.

- [ ] **D21** — Executar uma amostra dos chanfros em retalho. Conferir perda de serra e identificar os retângulos brutos por peça e face.
- [ ] **D22** — Cortar perfis A e J. Sobrepor o par de laterais para conferir o espelhamento. Conferir o contato de J com o fundo e a face inclinada.
- [ ] **D23** — Executar chanfros em D, E e G. Verificar os encontros antes de fazer os recortes.
- [ ] **D24** — Usinar janelas e furações validadas. Conferir grade, parafusos e folgas com os componentes. Registrar T04.

**Saída** — Peças identificadas e conferidas com a lista da revisão liberada. Registrar perdas e peças refeitas.

### W07 · Montar a seco e ajustar

**Entrada** — Peças verificadas e equipamentos disponíveis.

- [ ] **D25** — Apresentar A, B, C, D, E e F sem colagem definitiva. Conferir esquadro, diagonais, emendas e posição das duas J.
- [ ] **D26** — Medir o vão real da câmara e rever a litragem com reforços, passagens e eventual duto. Verificar cesta, respiro e acesso aos parafusos.
- [ ] **D27** — Apresentar G, H e I com a tela. Ensaiar instalação e retirada dos componentes, manutenção e caminho dos cabos.
- [ ] **D28** — Corrigir interferências, registrar T05 e T06 e levantar as faces reais para a gráfica. Definir peças fixas e removíveis.

**Saída** — Montagem documentada, ajustes incorporados e medidas reais disponíveis para a arte.

### W08 · Finalizar estrutura e identidade visual

**Entrada** — Montagem a seco aprovada e desenho de manutenção definido.

- [ ] **D29** — Montar partes fixas, vedar as juntas da câmara e conferir acesso de serviço. Respeitar os tempos indicados pelos fornecedores.
- [ ] **D30** — Preparar bordas e superfícies. Conferir máscaras, sangria e orientação de cada lateral com a gráfica.
- [ ] **D31** — Aprovar prova da arte preta, azul e roxa com palco, plateia e ícones. Conferir o letreiro e a posição da guitarra antes de imprimir.
- [ ] **D32** — Aplicar e inspecionar acabamento, grade, suportes e iluminação. Registrar T07 com fotos das faces.

**Saída** — Gabinete pronto para receber os componentes e arquivos finais de impressão associados à revisão.

### W09 · Integrar e testar em bancada

**Entrada** — Estrutura acabada, aparelhos e cabos conferidos.

- [ ] **D33** — Montar tela, áudio, controles e iluminação. O responsável técnico confere alimentação, proteção e organização dos cabos antes da energização.
- [ ] **D34** — Testar imagem, som, mixer, botões e cada microfone isolado e em conjunto. Registrar configurações e eventuais ruídos ou atrasos.
- [ ] **D35** — Simular uso normal com música e voz, observar vibração, vazamentos, aquecimento, ventilação e estabilidade. Anotar duração e condições.
- [ ] **D36** — Corrigir falhas e repetir T08 e T09. Pesar o conjunto completo e registrar acessórios, centro de carga avaliado e condições de suporte.

**Saída** — Testes registrados e dados reais disponíveis para avaliação da instalação.

### W10 · Instalar, aceitar e registrar o construído

**Entrada** — Testes de bancada concluídos e dados de carga disponíveis.

- [ ] **D37** — Instalador confere parede, apoio, carga final, altura, fixações e interferências do local. Documentar solução e adiar instalação se houver incompatibilidade.
- [ ] **D38** — Executar a instalação com o profissional responsável. Conferir estabilidade, cabos, acesso e retirada dos microfones.
- [ ] **D39** — Repetir teste de karaokê no ambiente final. Registrar T10 e T11, correções e aceite do proprietário.
- [ ] **D40** — Consolidar revisão conforme construída, custos, fotos autorizadas, manutenção e ajustes finais. Atualizar STATUS e registrar a entrega no Git.

**Encerramento** — Desenhos refletem o montado, testes têm evidências e pendências remanescentes estão identificadas com responsável e data de revisão.

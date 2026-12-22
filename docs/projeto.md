# Memória técnica e decisões

[Estado atual](../STATUS.md) · [Cronograma](../CRONOGRAMA.md) · [Prancha](../projeto/R01/Bartop_Cotas.png) · [Plano completo](../projeto/R01/Plano_Bartop_MDF15.pdf)

## O que o proprietário pediu

Construir um karaokê bartop de parede inspirado em Rock Band 3. Adaptar a aparência do gabinete maior ao formato compacto do desenho. Manter a composição da [vista em perspectiva](../projeto/R01/Bartop_Cotas.png), com a lateral esquerda visível, guitarra, letreiro, tela inclinada, quatro microfones, controles à esquerda, alto-falante central e mixer à direita. Preservar o preto com luzes azuis e roxas, plateia, músicos e ícones de instrumentos.

As referências dimensionais são 1 m de largura, 50 cm no módulo inferior, MDF de 15 mm e alto-falante de 12″. A frente inferior recua em direção à base. A meta de volume é 40 L. A R01 interpreta largura e altura como **externas** e os 40 L como **líquidos**. Confirmar a interpretação com os dados do equipamento antes de fabricar.

## Como evoluiu a geometria

O primeiro cálculo de 100 × 50 × 8 cm era de um paralelepípedo de 40 L internos. O exemplo trapezoidal de 30 cm no topo e 5 cm embaixo daria 87,5 L usando 100 × 50 cm internos. Os 45,71 cm de largura desse exemplo se referiam a 40 L brutos. Essas três referências históricas foram substituídas pelo perfil R01, que tem trecho vertical na base, chanfros, espessuras e câmara central própria.

### Estudo R01 de 17/12/2026

| Parâmetro | Valor em mm, salvo indicação | Situação |
|---|---|---|
| Largura × altura × profundidade máxima | 1.000 × 1.480 × 340 | Proposta externa, sem acessórios |
| Alturas de baixo para cima | 500 + 700 + 280 | Tampo, seção da tela e letreiro |
| Profundidade | 160 na base, 340 no tampo, 255 no letreiro | Perfil proposto |
| Vão entre laterais | 1.000 − 2 × 15 = 970 | Recalcular se mudar a espessura |
| Painel E inclinado | avanço 180, subida 385, face 425 | Inclinação 25,06° em relação à vertical |
| Painel G inclinado | recuo 75, subida 700, face 704,01 | Inclinação 6,12° em relação à vertical |
| Tela | 40″ ilustrativas | Modelo, moldura e suporte pendentes |
| Centro do falante em E | 485 da esquerda da peça e 212,5 da borda inferior, medidos na face | Apenas referência para molde |
| Eixos dos microfones | 150, 383, 617 e 850 da esquerda externa, a 57,5 da borda frontal de F | Suportes de superfície propostos |
| Letreiro I | 970 × 250 | MDF adesivado e iluminação externa na R01. Rever I se a frente for translúcida |

A imagem cotada preserva a estética. Use as dimensões numéricas, os DXFs e os equipamentos reais. A lateral A usa a origem no canto traseiro inferior do gabinete. A divisória J tem origem local na face interna do fundo, sobre a base, deslocada 15 mm em cada eixo.

## Cálculo da câmara central

A área do perfil interno de J, usando os cinco vértices do [DXF](../projeto/R01/J_Divisoria_2x.dxf), é 95.152,5974 mm². Para uma largura livre constante entre as duas J

- Volume bruto em litros = área em mm² × vão em mm ÷ 1.000.000.
- Volume líquido = bruto − volume efetivamente ocupado dentro da câmara.
- Vão desejado em mm = (meta líquida em L + deslocamento em L) × 1.000.000 ÷ área em mm².
- Cada compartimento lateral livre = (970 − 2 × 15 − vão central) ÷ 2, com a câmara centralizada.

Na R01, 249 + 15 + 442 + 15 + 249 = 970 mm. A partir da esquerda externa, J ocupa 264–279 e 721–736 mm. A câmara dá **42,057 L brutos**. Os 40 L líquidos só se confirmam com cerca de **2,057 L** ocupados. Essa diferença é uma reserva calculada. O valor real deve considerar falante, reforços, duto e tudo mais que invadir o ar útil, sem descontar duas vezes as chapas que já limitam o perfil.

| Deslocamento hipotético | Vão para 40 L líquidos | Compartimento de cada lado |
|---:|---:|---:|
| 1 L | 430,9 mm | 254,6 mm |
| 2 L | 441,4 mm | 249,3 mm |
| 3 L | 451,9 mm | 244,0 mm |
| 4 L | 462,4 mm | 238,8 mm |

### Reproduzir os cálculos

Use Python 3.9 ou superior, sem dependências adicionais. No Windows, também é possível substituir `python` por `py`. O primeiro comando verifica a geometria R01. O segundo simula 3 L ocupados, sem alterar os desenhos.

```sh
python ferramentas/conferir_r01.py
python ferramentas/conferir_r01.py --ocupado 3 --meta 40
```

A ferramenta lê o CSV e o contorno dos DXFs originais, confere a quantidade de peças e as dimensões gerais e calcula o volume geométrico. Não avalia sintonia de duto, resposta acústica, resistência do MDF ou fixação.

## Cuidados na revisão executiva

- **Falante** — conferir ficha, diâmetro de corte, aro, furação, ímã, profundidade de instalação e respiro. Medir ao longo do eixo perpendicular a E. A dimensão nominal de 12″ não equivale ao furo. Definir selada ou dutada pelo modelo.
- **Encaixes** — comparar a área visível e a carcaça da tela com o vão e o suporte. Preservar acesso a HDMI, energia, ventilação e manutenção. Verificar mixer, botões e suportes com conectores instalados.
- **Marcenaria** — 13 peças em dez grupos. A e J já estão no [CSV](../projeto/R01/Cortes_MDF15.csv). A página 4 do PDF diferencia faces e ângulos de D, E e G. A página 5 usa chapa de 2.750 × 1.850 e retalho de 1.000 × 600 sem sentido de veio, margem de 10 mm e separação de 4 mm. Recalcular com a ferramenta e a chapa efetivas.
- **Estrutura** — o fundo, a sustentação da guitarra, os reforços, a fixação à parede e a instalação elétrica ainda precisam de projeto e conferência dos responsáveis. Incluir o volume de qualquer reforço interno na conta.
- **Revisões** — registrar data, motivo, evidência e peças afetadas. Ao mudar a geometria, atualizar perfis, cortes, volume, arte e mapa em conjunto. Antes de enviar à oficina, conferir que todos os documentos exibem a mesma revisão.

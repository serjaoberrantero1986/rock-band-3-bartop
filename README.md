# Rock Band 3 · Bartop de karaokê

Gabinete de parede em MDF de 15 mm com quatro microfones, tela inclinada e alto-falante de 12″ em câmara própria. Este repositório reúne o projeto físico, o planejamento e as verificações de bancada.

**[Retomar o projeto](STATUS.md)** · [Cronograma de execução](CRONOGRAMA.md) · [Equipamentos e medidas](controle/equipamentos.csv) · [Decisões e cálculos](docs/projeto.md) · [Instruções para agentes](AGENTS.md)

> A **R01 é um estudo preliminar**. Use suas cotas para planejar e conferir os encaixes. Os recortes dos aparelhos, a litragem líquida e a fixação à parede ainda precisam de validação.

[![Vista em perspectiva com as dimensões propostas em milímetros](projeto/R01/Bartop_Cotas.png)](projeto/R01/Bartop_Cotas.png)

## Retomar em qualquer computador

Com acesso ao GitHub, basta abrir este repositório e pedir ao agente

> Acesse https://github.com/serjaoberrantero1986/rock-band-3-bartop e continue do ponto registrado.

Para trabalhar localmente pela primeira vez, execute

```sh
git clone https://github.com/serjaoberrantero1986/rock-band-3-bartop.git
cd rock-band-3-bartop
```

Em uma cópia existente, confira `git status` e, se estiver limpa na branch `main`, use `git pull --ff-only`. A leitura da documentação dispensa instalação de software. Para verificar os arquivos técnicos e simular volumes, veja o [guia de cálculo](docs/projeto.md).

## Arquivos de referência

| Material | Uso |
|---|---|
| [Prancha cotada](projeto/R01/Bartop_Cotas.png) | Manter a arte e o ângulo visual na próxima revisão |
| [Plano em PDF, 6 páginas](projeto/R01/Plano_Bartop_MDF15.pdf) | Conferir perfil, peças, chanfros, chapa, câmara e montagem |
| [Lista dos 13 cortes](projeto/R01/Cortes_MDF15.csv) | Orçar retângulos brutos e separar acabamento |
| [Lateral A](projeto/R01/A_Lateral_2x.dxf) e [divisória J](projeto/R01/J_Divisoria_2x.dxf) | Importar contornos 1:1 em mm, duas unidades de cada |
| [Notas da marcenaria](projeto/R01/Leia-me.txt) | Conferir interpretação dos perfis e limites do desenho |
| [Testes e aceite](controle/testes.md) | Registrar medições, falhas e repetição de testes |
| [Orçamento](controle/orcamento.csv) | Comparar custo previsto e real sem presumir compras |

A pasta [projeto/R01](projeto/R01) contém o material de marcenaria já descompactado. Para obter o conjunto completo, use **Code → Download ZIP** no GitHub. O histórico do Git registra as mudanças entre revisões.

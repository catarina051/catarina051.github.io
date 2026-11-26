# Fornada de Amor · Kit de Identidade Visual

![Fornada de Amor](01-logo/png/principal/fda-principal-positivo.png)

Redesenho da marca **Fornada de Amor** (doces e salgados caseiros) e kit completo de aplicação: logo, cores, tipografia, grafismos, embalagens, papelaria e redes sociais.

**👉 Comece pelo manual:** [`manual/index.html`](manual/index.html) (ou o PDF [`manual/manual-da-marca.pdf`](manual/manual-da-marca.pdf)).

## O conceito

O logo original era uma ilustração detalhada (confeiteira, cesta, 4 produtos, muitos corações), gerada como imagem. Ela some em tamanhos pequenos e não sai bem em 1 cor. O novo sistema mantém a alma da marca e a torna reproduzível:

- **Símbolo Casinha-Forno:** telhado e chaminé (*feito em casa*), vapor que vira coração (*o cheirinho do forno indo pra sua casa*), boca de forno com coração aceso (*o amor é o ingrediente que está assando*).
- **Assinatura:** “Fornada” em Fraunces (serifada macia e calorosa) e “de Amor” em Dancing Script com coração.
- **Selo** redondo com borda recortada de forminha/biscoito e pesponto tracejado.
- **Paleta** tirada do forno: Chocolate Forno, Vermelho Amor, Creme Massa, Caramelo, Dourado Queijo e Rosa Glacê.
- A **confeiteira** do logo antigo vira **mascote** para redes e adesivos.

| | |
|---|---|
| ![Selo](01-logo/png/selo/fda-selo-positivo.png) | ![Caixa](05-embalagens/caixa-mockup.png) |
| ![Cardápio](06-papelaria/cardapio-a5.png) | ![Post](07-redes-sociais/post-feed-1080x1350.png) |

## Estrutura da pasta

| Pasta | O que tem |
|---|---|
| `00-referencia/` | Logo original (antes) |
| `01-logo/` | Principal, horizontal, selo, símbolo e assinatura nas versões positivo, negativo, sobre vermelho, 1 cor chocolate e 1 cor branco (`svg/` vetor + `png/` transparente); favicon; área de proteção; tamanho mínimo; usos incorretos |
| `02-cores/` | Paleta com HEX/RGB/CMYK, proporção de uso, `cores.css`, `cores.json`, paleta `.gpl` |
| `03-tipografia/` | Espécime e as fontes (Fraunces, Dancing Script, Nunito, Caveat), todas gratuitas sob licença OFL |
| `04-grafismos/` | Padrões ilustrados (creme, glacê, chocolate), toldo de padaria, ilustrações dos produtos, 14 ícones |
| `05-embalagens/` | Faca da tampa 20×20×5 cm, mockup da caixa, sacola kraft, lacre Ø50 mm, selo Ø60 mm, tag 5×9 cm (frente/verso), etiqueta 10×6 cm, papel de seda |
| `06-papelaria/` | Cartão de visita (frente/verso), cartão de agradecimento 10×15, cardápio A5 |
| `07-redes-sociais/` | Avatares, post 4:5, post 1:1, story, 5 capas de destaque |
| `manual/` | Manual da marca (HTML + PDF) |
| `_fonte/` | Código que gera todo o kit |

As peças de impressão (`05` e `06`) estão em **milímetros, no tamanho final**. Para a gráfica: envie o SVG (ou PDF exportado dele), peça 3 mm de sangria, conversão para CMYK e prova de cor.

**Dados provisórios para trocar:** `@fornadadeamor`, `(00) 00000-0000`, “Seu Nome”, “Sua cidade” e os preços `R$ 0,00` são marcadores. Edite nos SVGs (Inkscape, Figma, Canva) ou no gerador.

## Regenerar o kit

Todo o kit sai de um único gerador. Troque uma cor em `_fonte/brand.py` e todas as peças se atualizam.

```bash
pip install fonttools uharfbuzz
cd _fonte
python3 preparar_fontes.py                 # cria as instâncias estáticas das fontes
python3 build.py ..                        # gera os SVGs + lista de PNGs (../_jobs.json)
node render.js ../_jobs.json && rm ../_jobs.json   # exporta os PNGs (requer Playwright)
node shot.js "file://$PWD/../manual/index.html" /tmp ../manual/manual-da-marca.pdf  # PDF do manual
```

## Método

Estrutura do manual baseada no template *Visual Identity Handbook (SMB)* do repositório [zoeywangdesign/ZoeyDesignSkills-VisualIdentitySystem](https://github.com/zoeywangdesign/ZoeyDesignSkills-VisualIdentitySystem): fundamentos → logo → cores → tipografia → grafismos → imagem/IA → aplicações → pode/não pode → entrega de arquivos.

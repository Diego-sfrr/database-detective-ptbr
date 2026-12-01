# Database Detective — Tradução PT-BR (Português do Brasil)

Mod de tradução **não oficial**, feito por fãs, para **Database Detective: Minor Crimes Division** (HsuCorp, Steam app `3950130`).

Este projeto é uma continuação de [gehuilherme/database-detective-translate](https://github.com/gehuilherme/database-detective-translate) (MIT). Todo o crédito pela base — dicionários, plugin de fonte e a ideia do mod — é de Guilherme Henrique e dos contribuidores. Esta versão acrescenta **o manual e os mandados de prisão traduzidos**, mais correções para a build atual do jogo.

> Não afiliado à HsuCorp. **Nenhum arquivo do jogo é distribuído aqui**: as imagens traduzidas são geradas na sua máquina a partir do jogo que você já tem.

---

## O que está traduzido

| Parte | Como |
|---|---|
| Interface, menus, configurações, atalhos | Dicionários (`translations/`) |
| Tutorial, assistente, chefe, mensagens | Dicionários |
| Erros do parser SQL, dicas de consulta, dicas de caso | Dicionários |
| **Manual de Instruções (23 páginas, capítulos 1–8)** | **Imagens redesenhadas** (`tools/manual/`) |
| **Mandados de prisão (10 casos)** | **Imagens redesenhadas** |
| Sites fictícios e *lore* | Tradução automática (rascunho — contribuições bem-vindas) |

### O que **não** é traduzido (de propósito)

- **Palavras-chave e comandos SQL** (`SELECT`, `FROM`, `WHERE`, `JOIN`, `GROUP BY`…), **nomes de tabelas e colunas** e **valores dos dados**. O jogo executa SQL de verdade, então isso precisa ficar em inglês — e é assim que se usa SQL no mundo real. As explicações em volta estão em português.
- A nota manuscrita do caso final (`LZTIMES.GOV/PUBLISH…`), que é um desenho.
- As telas de exemplo dentro do manual (são capturas do próprio jogo).

---

## Instalação (Windows + Steam)

Pré-requisitos: o jogo instalado, **Python 3** (para gerar o manual; `winget install Python.Python.3.12`) e PowerShell.

```powershell
git clone <url-deste-repositorio>
cd database-detective-ptbr
.\install.ps1
```

O instalador detecta a pasta do jogo (ou use `-GamePath "D:\Jogos\Database Detective"`) e:

1. instala **BepInEx 5.4.23.5 (x64)** e **Unity Doorstop 4.5.0 (x64)**;
2. instala **XUnity.AutoTranslator 5.6.3.1**;
3. copia dicionários e configurações;
4. compila os plugins `PtbrFont` e `ManualPages` com o `csc.exe` que já vem no Windows;
5. gera o manual e os mandados traduzidos a partir do **seu** jogo.

Depois é só abrir o jogo pela Steam. **Feche o jogo antes de instalar.**

### Desinstalar

Apague o `winhttp.dll` da pasta do jogo. Para remover tudo, apague também a pasta `BepInEx` e o `doorstop_config.ini`.

---

## Como funciona

O jogo é Unity 6 (Mono) e não tem sistema de idiomas. A tradução é aplicada **em tempo de execução**, sem alterar arquivos do jogo:

- **XUnity.AutoTranslator** troca os textos do TextMeshPro pelos dicionários em `BepInEx/Translation/pt/Text/` (modo offline: só o que está nos dicionários).
- **`PtbrFont`** registra a fonte Pixelify Sans (com acentos) como *fallback* do TextMeshPro e força quebra de linha em textos longos.
- **`ManualPages`** troca, quando carregadas, as texturas do manual (`1-1` … `8-3`) e dos mandados (`0` … `8`, `10`) pelos PNGs gerados em `BepInEx/plugins/ManualPT/manual/`.
- **`tools/manual/build_manual.py`** extrai essas texturas do `resources.assets` com UnityPy, apaga o texto original e desenha o português com a fonte EB Garamond (OFL), que é praticamente a mesma do original.

### Por que o ponto de entrada do BepInEx é `Camera`

Na build atual (Unity `6000.5.5`), o padrão `Type = Application` faz o jogo fechar ao carregar qualquer plugin. O `config/BepInEx.cfg` deste repositório usa `Type = Camera`, que inicia os plugins mais tarde. (O repositório original usa `MonoBehaviour`, que também resolve.)

### Por que o `winhttp.dll` é do Doorstop 4.5.0 x64

O jogo é 64 bits. Um `winhttp.dll` de 32 bits é ignorado silenciosamente e o BepInEx nunca carrega (o log mostra "0 plugins to load").

---

## Editando o manual e os mandados

Os textos estão em `tools/manual/pages.py` (manual) e `tools/manual/warrants.py` (mandados). Cada bloco informa a posição na página (`x0, y0, x1, y1`) e o texto, com um *markup* simples:

| Markup | Efeito |
|---|---|
| `*texto*` | itálico |
| `**texto**` | negrito itálico |
| `^^texto^^` | negrito |
| `{m:SELECT}` | palavra-chave SQL (magenta, itálico) — `m b g p o r c` = cores; maiúscula = negrito |
| `[[o:tabela]]` / `[[r:coluna]]` | código em fonte pixel, laranja / vermelho |
| `~` | espaço que não quebra linha |

Depois de editar: `python tools\manual\build_manual.py --game "<pasta do jogo>"`.

Para descobrir onde um texto está, o `src/text-dump/` é um plugin de desenvolvimento que grava todo texto TextMeshPro visível em `BepInEx/dump_texts2.txt`.

---

## Problemas conhecidos

- Se o jogo atualizar de Unity, o mod pode precisar de ajustes (foi o que aconteceu com a v0.1).
- Alguns textos longos do manual ficaram com fonte um pouco menor ao lado de imagens.
- Sites fictícios/lore: tradução automática, com trechos imperfeitos.

## Créditos

- **Guilherme Henrique** e contribuidores — [projeto original](https://github.com/gehuilherme/database-detective-translate) (MIT).
- [BepInEx](https://github.com/BepInEx/BepInEx) (LGPL-2.1), [Unity Doorstop](https://github.com/NeighTools/UnityDoorstop), [XUnity.AutoTranslator](https://github.com/bbepis/XUnity.AutoTranslator).
- Fontes **Pixelify Sans** e **EB Garamond** — SIL Open Font License 1.1.
- Jogo: **HsuCorp**. Se você é detentor de direitos e quer algo alterado ou removido, abra uma *Issue*.

Licença: [MIT](LICENSE) (veja também [NOTICE.md](NOTICE.md)).

# Changelog

## [0.4] - 2026-11-30

Continuação do projeto original (v0.3).

### Adicionado
- **Manual de Instruções traduzido** (23 páginas, capítulos 1–8). O manual do jogo são imagens, não texto, por isso o XUnity nunca o alcançava. Agora as páginas são redesenhadas em português (`tools/manual/`).
- **Mandados de prisão traduzidos** (10 casos), também imagens (texturas `0`–`8` e `10`).
- Plugin `ManualPages` (`src/manual-pages/`): troca as texturas do manual e dos mandados pelos PNGs gerados, em tempo de execução.
- `tools/manual/build_manual.py`: extrai as texturas do jogo instalado, redesenha o texto e grava os PNGs. **Nada do jogo é redistribuído.**
- `install.ps1`: instalador completo (BepInEx x64, Doorstop, XUnity, dicionários, plugins e imagens).
- `DatabaseDetective_ui6_ptbr.txt`: 81 textos de interface que estavam em inglês (Custom Cases, Search Tables, configurações, atalhos, mensagens de "sem casos"…).
- `src/text-dump/`: plugin de desenvolvimento que registra todo texto visível, para achar o que falta traduzir.

### Corrigido
- `winhttp.dll` de 32 bits no pacote: o jogo é 64 bits, então o BepInEx nunca carregava ("0 plugins to load"). O instalador usa o Doorstop 4.5.0 x64.
- Crash ao abrir no Unity `6000.5.5`: ponto de entrada do BepInEx alterado para `Camera` (`config/BepInEx.cfg`).
- Campo do nome no formulário de prisão: removida a tradução do texto de dica (`ENTER FULL NAME HERE...`), que atrapalhava a digitação.

### Alterado
- Base atualizada para a v0.3 do projeto original (dados de tabela restaurados ao inglês, quebras de linha, dicas de consulta).

## Versões anteriores

Veja o [repositório original](https://github.com/gehuilherme/database-detective-translate) para v0.1–v0.3.

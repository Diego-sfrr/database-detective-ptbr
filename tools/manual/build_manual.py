#!/usr/bin/env python3
"""
Gera as paginas do manual e os mandados de prisao traduzidos para PT-BR.

O manual e os mandados do Database Detective sao IMAGENS (nao texto), entao o
XUnity.AutoTranslator nao consegue traduzi-los. Este script:

  1. extrai as texturas originais do SEU jogo instalado (nada do jogo e
     redistribuido neste repositorio);
  2. redesenha o texto em portugues por cima (textos em pages.py e warrants.py);
  3. grava os PNGs na pasta do plugin ManualPT, que troca as texturas em tempo
     de execucao.

Uso:
    python build_manual.py --game "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Database Detective"

Requisitos: Python 3.9+, `pip install UnityPy pillow numpy`.
"""
import argparse
import os
import re
import shutil
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

FONTS = {
    # fonte: (arquivo local, URL) - todas sob a SIL Open Font License 1.1
    'EBG.ttf': 'https://github.com/google/fonts/raw/main/ofl/ebgaramond/EBGaramond%5Bwght%5D.ttf',
    'EBGI.ttf': 'https://github.com/google/fonts/raw/main/ofl/ebgaramond/EBGaramond-Italic%5Bwght%5D.ttf',
    'PIX.ttf': 'https://github.com/google/fonts/raw/main/ofl/pixelifysans/PixelifySans%5Bwght%5D.ttf',
}


def ensure_fonts():
    fd = os.path.join(HERE, 'fonts')
    os.makedirs(fd, exist_ok=True)
    for name, url in FONTS.items():
        dst = os.path.join(fd, name)
        if not os.path.exists(dst) or os.path.getsize(dst) < 10000:
            print('baixando fonte', name)
            req = urllib.request.Request(url, headers={'User-Agent': 'curl'})
            with urllib.request.urlopen(req) as r, open(dst, 'wb') as f:
                shutil.copyfileobj(r, f)


def extract_textures(game, work):
    import UnityPy
    data = os.path.join(game, 'copOS_Data', 'resources.assets')
    if not os.path.exists(data):
        sys.exit('resources.assets nao encontrado em: ' + data)
    man = os.path.join(work, 'manual_src')
    arr = os.path.join(work, 'warrant_src')
    os.makedirs(man, exist_ok=True)
    os.makedirs(arr, exist_ok=True)
    env = UnityPy.load(data)
    n_man = n_arr = 0
    for o in env.objects:
        if o.type.name != 'Texture2D':
            continue
        t = o.read()
        name, w, h = t.m_Name, t.m_Width, t.m_Height
        if re.fullmatch(r'\d-\d', name) and w == 1000:
            t.image.convert('RGB').save(os.path.join(man, name + '.png')); n_man += 1
        elif re.fullmatch(r'\d{1,2}', name) and (w, h) == (1024, 879):
            t.image.convert('RGB').save(os.path.join(arr, 'w%s.png' % name)); n_arr += 1
        elif name == '8' and (w, h) == (2048, 1757):
            t.image.convert('RGB').save(os.path.join(arr, 'w8_full.png')); n_arr += 1
    print('texturas extraidas: %d paginas de manual, %d mandados' % (n_man, n_arr))
    return man, arr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', required=True, help='pasta do jogo (onde esta o copOS.exe)')
    ap.add_argument('--out', help='pasta de saida (padrao: <jogo>\\BepInEx\\plugins\\ManualPT\\manual)')
    ap.add_argument('--work', default=os.path.join(HERE, 'work'), help='pasta temporaria')
    args = ap.parse_args()

    out = args.out or os.path.join(args.game, 'BepInEx', 'plugins', 'ManualPT', 'manual')
    os.makedirs(out, exist_ok=True)
    ensure_fonts()
    import render, pages, warrants

    man_src, arr_src = extract_textures(args.game, args.work)

    # manual (23 paginas)
    done = 0
    for key in sorted(pages.PAGES):
        src = os.path.join(man_src, key + '.png')
        if not os.path.exists(src):
            print('aviso: textura', key, 'nao encontrada; pulando')
            continue
        render.render(src, os.path.join(out, key + '.png'), pages.PAGES[key])
        done += 1
    print('manual:', done, 'paginas')

    # mandados de prisao
    tmp = os.path.join(args.work, 'warrant_out')
    warrants.build_all(arr_src, tmp)
    for f in os.listdir(tmp):
        shutil.copy(os.path.join(tmp, f), os.path.join(out, f))
    print('pronto ->', out)


if __name__ == '__main__':
    main()

import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render
from render import font, layout, INK

SRC = None  # definido por build_manual.py
OUT = None

def sc_width(text, size, wght=400):
    w = 0
    for ch in text:
        if ch.islower():
            w += font(size * 0.78, False, wght).getlength(ch.upper())
        else:
            w += font(size, False, wght).getlength(ch)
    return w

def draw_sc(d, x, y, text, size, wght=400):
    for ch in text:
        if ch.islower():
            f = font(size * 0.78, False, wght); c = ch.upper()
            # alinhar na linha de base
            off = font(size, False, wght).getmetrics()[0] - f.getmetrics()[0]
            d.text((x, y + off), c, font=f, fill=INK)
        else:
            f = font(size, False, wght); c = ch
            d.text((x, y), c, font=f, fill=INK)
        x += f.getlength(c)
    return x

def centered_sc(d, cx, y, text, size, wght=400):
    w = sc_width(text, size, wght)
    draw_sc(d, cx - w / 2, y, text, size, wght)

def centered(d, cx, y, text, size, wght=400):
    f = font(size, False, wght)
    d.text((cx - f.getlength(text) / 2, y), text, font=f, fill=INK)

def right(d, rx, y, text, size, wght=400):
    w = sc_width(text, size, wght)
    draw_sc(d, rx - w, y, text, size, wght)

def render_warrant(src, dst, case_no, header, dept, div, title, subtitle, body, form_code='MC 442',
                   gap=None, scale=1):
    im = Image.open(src).convert('RGB')
    if scale != 1:
        im = im.resize((1024, int(im.height / scale)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    W = (255, 255, 255)
    for box in [(55, 30, 830, 53), (826, 30, 980, 53), (100, 80, 950, 192), (150, 222, 880, 318), (60, 385, 1010, 640)]:
        d.rectangle(box, fill=W)
    # cabecalho
    d.text((62, 33), header, font=font(17.5), fill=INK)
    right(d, 970, 31, case_no, 20)
    # departamento
    centered_sc(d, 520, 78, dept, 35)
    centered_sc(d, 510, 142, div, 33)
    # titulo
    tsz = 54
    while sc_width(title, tsz, 700) > 640 and tsz > 36: tsz -= 1
    f = font(tsz, False, 700); d.text((516 - f.getlength(title) / 2, 210), title, font=f, fill=INK)
    ssz = 29
    while font(ssz, False, 700).getlength(subtitle) > 520 and ssz > 20: ssz -= 1
    f = font(ssz, False, 700); d.text((516 - f.getlength(subtitle) / 2, 280), subtitle, font=f, fill=INK)
    # "FICA ORDENADA a prisao de"
    x = 72
    fb = font(29, False, 700); d.text((x, 384), 'FICA ORDENADA', font=fb, fill=INK)
    x += fb.getlength('FICA ORDENADA ')
    fr = font(29); d.text((x, 384), 'a prisão de', font=fr, fill=INK)
    # corpo
    import re as _re
    body = _re.sub(r'\^\^(\d[^^]*?|GCIV[^^]*?)\^\^', lambda m: '^^' + m.group(1).replace(' ', '~') + '^^', body, count=1)
    lines = layout(body, 29, 925, False, 400)
    y = 444
    for i, ln in enumerate(lines):
        x = 72
        for tok, it, w, code in ln:
            if gap and i == gap[0] and tok == '\x01':
                x += gap[1]; continue
            f = font(29, it, w)
            d.text((x, y), tok, font=f, fill=INK)
            x += f.getlength(tok)
        y += 60
    out = im
    if scale != 1:
        out = im.resize((int(1024 * scale), int(im.height * scale)), Image.LANCZOS)
    out.save(dst)
    return len(lines)

DEPT = 'Departamento de Polícia de Los Zorangeles'
DIV = 'Divisão de Crimes Menores'
HDR = 'FORMULÁRIO MC 442 - Mandado de Prisão por CRIMES MENORES'
TTL = 'MANDADO DE PRISÃO'
SUB = 'POR CRIMES MENORES'

CASES = [
    ('0', '841397', "sob a acusação de deixar pingos de tinta azul na calçada, na esquina da Bleecker Street com a Central Park Road, violando a ^^48 LZ MC 447(b)^^, que proíbe ^^VANDALISMO NO ESTADO DE LOS ZORANGELES.^^"),
    ('1', '841398', "sob a acusação de deixar pertences pessoais nas proximidades da Escola Primária de Los Zorangeles, violando a ^^48 LZ MC 447(a)^^, que proíbe ^^JOGAR LIXO EM PROPRIEDADE DO ESTADO DE LOS ZORANGELES.^^"),
    ('2', '841399', "sob a acusação de roubar um delicioso sanduíche, violando a ^^4 LZ MC 9(a)^^, que proíbe ^^FURTO DE BENS PESSOAIS DE VALOR INFERIOR A TRÊS DÓLARES DE UM CIDADÃO DE LOS ZORANGELES.^^"),
    ('3', '841400', "sob a acusação de não fazer o check-out do quarto de hotel a tempo, violando a ^^19 LZ MC 144(c)^^, que proíbe ^^INVASÃO DE PROPRIEDADE PRIVADA DE UM CIDADÃO DE LOS ZORANGELES.^^"),
    ('4', '841401', "sob a acusação de colocar abacaxi na pizza, violando o ^^GCIV Art. 89^^, que proíbe ^^USAR COMIDA COMO ARMA E FONTE DE TERROR.^^"),
    ('5', '841402', "sob a acusação de não deixar uma avaliação positiva no rateyourdictator.gov, violando a ^^1 LZ MC 1(a)^^, que proíbe ^^ESPALHAR DIFAMAÇÃO SEM FUNDAMENTO CONTRA UM RESPEITADO CIDADÃO DE LOS ZORANGELES.^^"),
    ('6', '841403', "sob a acusação de matar **xCalibur32** em The Legends of New Hampshire, violando a ^^158 LZ MC 108(c)^^, que proíbe ^^HOMICÍDIO QUALIFICADO DE UM PERSONAGEM VIRTUAL CONTROLADO POR JOGADOR.^^"),
    ('7', '841404', "sob a acusação de mandar mensagens durante a aula no campus da Universidade de Los Zorangeles, violando a ^^189 LZ MC 11(a)^^, que proíbe ^^PERTURBAR A ORDEM COM UM DISPOSITIVO MÓVEL.^^"),
]

def build_all(src, out):
    """Renderiza todos os mandados. src: pasta com w0..w7.png, w8_full.png, w10.png extraidos do jogo."""
    global SRC, OUT
    SRC, OUT = src, out
    os.makedirs(OUT, exist_ok=True)
    for name, no, body in CASES:
        n = render_warrant(os.path.join(SRC, 'w%s.png' % name), os.path.join(OUT, 'w%s.png' % name), 'Caso Nº ' + no, HDR, DEPT, DIV, TTL, SUB, body)
        print(name, 'linhas', n)
    n = render_warrant(os.path.join(SRC, 'w8_full.png'), os.path.join(OUT, 'w8.png'), 'Caso Nº 316290', HDR, DEPT, DIV, TTL, SUB,
        "sob a acusação de ser o líder de um plano para fraudar milhões usando informações privilegiadas, violando a ^^936 LZ MC 84(c)^^, que proíbe ^^PLANEJAR E COORDENAR UMA CONSPIRAÇÃO PARA COMETER GRANDE FRAUDE FINANCEIRA.^^", scale=2)
    print('8 linhas', n)
    n = render_warrant(os.path.join(SRC, 'w10.png'), os.path.join(OUT, 'w10.png'), 'Caso Nº 01', 'FORMULÁRIO DC 3950130 - Mandado de Prisão por CRIMES DIGITAIS',
        'Departamento de Polícia de No Crime City', 'Divisão de Crimes Digitais', TTL, 'POR CRIMES DIGITAIS',
        "sob a acusação de fazer um jogo \x01 , violando a ^^1211 DC^^ ^^CIC 01(a)^^, que proíbe ^^SER O ÚNICO DESENVOLVEDOR DE UM VIDEOGAME.^^", gap=(0, 170))
    print('10 linhas', n)

"""AKFFT, AKSIGNAL and AKPIXEL. Oracles: the definitions computed in Python, and
image files written and read by Python itself (zlib) or by another encoder."""
import base64
import cmath
import math
import random
import struct
import zlib
from base import forms, hidden, text

pi = math.pi


def vector(name, values):
    return f'Vector $VT_{name}[{len(values)}] = {{' + ','.join(repr(float(x)) for x in values) + '}; '


def matrix(name, rows):
    return f'Matrix $VT_{name}[{len(rows)}][{len(rows[0])}] = {{' + ','.join('{' + ','.join(repr(float(x)) for x in r) + '}' for r in rows) + '}; '


def dft(x, sign=-1):
    n = len(x)
    return [sum(v*cmath.exp(sign*2j*pi*(k*i % n)/n) for i, v in enumerate(x)) for k in range(n)]


def register(case):
    transforms(case)
    signals(case)
    images(case)


def transforms(case):
    body, show, close, near, stops, rejects = forms(case, 433, 'AKFFT AKMATH AKTRIX')
    rng = random.Random(33)

    def spectrum(m, want, tol):
        return [t for k, z in enumerate(want) for t in ((f'$VT_{m}[{k}][0]', z.real, tol), (f'$VT_{m}[{k}][1]', z.imag, tol))]
    for n in [1, 2, 3, 5, 7, 8, 12, 16, 31]:
        x = [rng.uniform(-5, 5) for _ in range(n)]; want = dft(x)
        near(f'tamanho-{n}', *spectrum('F', want, 1e-13*n), *spectrum('D', want, 1e-13*n), *[(f'$VT_R[{i}]', v, 1e-14*n) for i, v in enumerate(x)], setup=vector('X', x)+'Matrix $VT_F[1][1]; $VT_F=Fcc_FFT($VT_X); Matrix $VT_D[1][1]; $VT_D=Fcc_DFT($VT_X); Vector $VT_R[1]; $VT_R=Fcc_IFFTREAL($VT_F); ')
    for n in [4, 9]:
        z = [complex(rng.uniform(-5, 5), rng.uniform(-5, 5)) for _ in range(n)]; want = dft(z)
        near(f'complexa-{n}', *spectrum('F', want, 1e-12), *spectrum('I', z, 1e-13), setup=matrix('X', [(v.real, v.imag) for v in z])+'Matrix $VT_F[1][1]; $VT_F=Fcc_FFTCOMPLEX($VT_X); Matrix $VT_I[1][1]; $VT_I=Fcc_IFFT($VT_F); ')
        near(f'espectro-{n}', *[t for k, v in enumerate(want) for t in ((f'$VT_M[{k}]', abs(v), 1e-12), (f'$VT_P[{k}]', cmath.phase(v), 1e-12), (f'$VT_W[{k}]', abs(v)**2/n, 1e-11))], setup=matrix('X', [(v.real, v.imag) for v in want])+'Vector $VT_M[1]; $VT_M=Fcc_MAGNITUDE($VT_X); Vector $VT_P[1]; $VT_P=Fcc_PHASE($VT_X); Vector $VT_W[1]; $VT_W=Fcc_POWERSPECTRUM($VT_X); ')
    show('frequencias', ('Fcc_FFTFREQ(4,8)', '[0, 2, -4, -2]'), ('Fcc_FFTFREQ(5,5)', '[0, 1, 2, -2, -1]'), ('Fcc_FFTSHIFT($VT_A)', '[[5, 6], [1, 2], [3, 4]]'), ('Fcc_FFTSHIFT($VT_B)', '[[3, 4], [1, 2]]'), setup=matrix('A', [(1, 2), (3, 4), (5, 6)])+matrix('B', [(1, 2), (3, 4)]))
    case('LIB433', 'integracao-com-complex', matrix('F', [(1, 2), (3, 4)])+'Complex $VR_Z=Fcc_FFTBIN($VT_F,1); Fcc_FFTSETBIN($VT_F,0,Fcc_CMUL($VR_Z,Fcc_COMPLEX(0.0,1.0))); Psh >> Fcc_REAL($VR_Z) >> " " >> Fcc_IMAG($VR_Z) >> " " >> $VT_F[0][0] >> " " >> $VT_F[0][1];', lib='CALL_LIB AKFFT;\nCALL_LIB AKCOMPLEX;\nCALL_LIB AKTRIX;\n', expected='3 4 -4 3')
    # A sine of 5 periods has all its energy in two lines, for any size.
    big = 'Vector $VT_X[1]; $VT_X=Fcc_SINEWAVE(%d,5,%d,1); Matrix $VT_F[1][1]; $VT_F=Fcc_FFT($VT_X); Vector $VT_M[1]; $VT_M=Fcc_MAGNITUDE($VT_F); Vector $VT_R[1]; $VT_R=Fcc_IFFTREAL($VT_F); '
    for n in [1000, 4093, 4096]:
        checks = [('$VT_M[5]', n/2), (f'$VT_M[{n-5}]', n/2), ('$VT_M[6]', 0.), ('$VT_M[0]', 0.)]
        code = big % (n, n) + ' '.join(f'ASSERT Fcc_ABS({e}-{w!r})<={1e-9*n!r}, {text(e)};' for e, w in checks) + f' ASSERT Fcc_ABS($VT_R[7]-{math.sin(2*pi*35/n)!r})<=1e-11, "volta"; Psh >> "ok";'
        case('LIB433', f'senoide-{n}', code, lib='CALL_LIB AKFFT;\nCALL_LIB AKSIGNAL;\nCALL_LIB AKMATH;\nCALL_LIB AKTRIX;\n', expected='ok')
    for name, code, err in [('nao-hermitiano', matrix('F', [(1, 0), (0, 1), (0, 1)])+'Fcc_IFFTREAL($VT_F);', 'o espectro nao e de um sinal real'), ('colunas', matrix('F', [(1, 0, 1), (0, 1, 1)])+'Fcc_IFFT($VT_F);', 'espectro requer Matrix de duas colunas'), ('indice', matrix('F', [(1, 0), (0, 1)])+'Fcc_FFTBIN($VT_F,2);', 'frequencia fora do espectro'), ('indice-negativo', matrix('F', [(1, 0), (0, 1)])+'Fcc_FFTBIN($VT_F,-1);', 'frequencia fora do espectro'), ('dft-grande', 'Vector $VT_X[4097]; Fcc_DFT($VT_X);', 'limite de 4096 amostras excedido'), ('fft-grande', 'Vector $VT_X[8192]; Fcc_FFT($VT_X);', 'limite de 4096 amostras excedido'), ('taxa', 'Fcc_FFTFREQ(4,0);', 'taxa de amostragem invalida'), ('overflow', vector('X', [1e308]*4)+'Fcc_FFT($VT_X);', 'nao finito')]:
        stops('rejeita-'+name, code, err)


def signals(case):
    body, show, close, near, stops, rejects = forms(case, 434, 'AKSIGNAL AKMATH AKTRIX')
    rng = random.Random(34)
    vec = lambda name, expr, want, tol=1e-13, setup='', extra='': near(name, *[(f'$VT_R[{i}]', float(w), tol) for i, w in enumerate(want)], (f'Fcc_LEN($VT_R)', float(len(want)), 0), setup=setup+f'Vector $VT_R[1]; $VT_R={expr}; ', extra=extra)
    vec('senoide', 'Fcc_SINEWAVE(8,1,8,2)', [2*math.sin(2*pi*i/8) for i in range(8)], 1e-15)
    vec('quadrada', 'Fcc_SQUAREWAVE(8,2,8,3)', [3, 3, -3, -3]*2, 0)
    vec('dente-de-serra', 'Fcc_SAWWAVE(5,1,4,1)', [-1, -.5, 0, .5, -1], 0)
    vec('triangular', 'Fcc_TRIANGLEWAVE(5,1,4,1)', [-1, 0, 1, 0, -1], 0)
    vec('chirp', 'Fcc_CHIRP(6,1,3,6)', [math.sin(2*pi*(t+t*t)) for t in [i/6 for i in range(6)]], 1e-14)
    vec('amostragem', 'Fcc_SAMPLE(Fcc_F,1,4,5)', [(1+i/4)**2 for i in range(5)], 0, extra='Double Fcc_F(Double $VR_X) :: ret $VR_X*$VR_X; ::EFcc\n')
    x = [3, -1, 4, 1, -5, 9]
    near('medidas', ('Fcc_PEAK($VT_X)', 9., 0), ('Fcc_ENERGY($VT_X)', 133., 0), ('Fcc_RMS($VT_X)', math.sqrt(133/6), 1e-15), setup=vector('X', x))
    vec('normalizacao', 'Fcc_NORMALIZE($VT_X)', [v/9 for v in x], 1e-16, vector('X', x)); vec('media-zero', 'Fcc_REMOVEMEAN($VT_X)', [v-11/6 for v in x], 1e-15, vector('X', x))
    conv = lambda a, b: [math.fsum(a[i-j]*b[j] for j in range(len(b)) if 0 <= i-j < len(a)) for i in range(len(a)+len(b)-1)]
    for i, (n, k) in enumerate([(1, 1), (5, 3), (3, 7), (12, 12)]):
        a, b = [[rng.uniform(-3, 3) for _ in range(m)] for m in (n, k)]
        vec(f'convolucao-{n}x{k}', 'Fcc_CONVOLVE($VT_A,$VT_B)', conv(a, b), 1e-14*k, vector('A', a)+vector('B', b))
        vec(f'correlacao-{n}x{k}', 'Fcc_CORRELATE($VT_A,$VT_B)', conv(a, b[::-1]), 1e-14*k, vector('A', a)+vector('B', b))
    # Ones give a trapezoid.
    near('convolucao-longa', *[(f'$VT_R[{i}]', float(min(i+1, 1100, 3098-i+1)), 1e-8) for i in [0, 1, 1098, 1099, 1500, 1999, 2000, 3097, 3098]], ('Fcc_LEN($VT_R)', 3099., 0), setup='Vector $VT_A[1]; $VT_A=Fcc_WINDOW("rect",2000); Vector $VT_B[1]; $VT_B=Fcc_WINDOW("rect",1100); Vector $VT_R[1]; $VT_R=Fcc_CONVOLVE($VT_A,$VT_B); ')
    near('correlacao-longa', ('$VT_R[1299]', 2e6, 1e-3), ('$VT_R[1298]', 0., 1e-3), ('$VT_R[1300]', 0., 1e-3), setup='Vector $VT_A[2000]; Vector $VT_B[1000]; $VT_A[307]=1000; $VT_B[7]=2000; Vector $VT_R[1]; $VT_R=Fcc_CORRELATE($VT_A,$VT_B); ')
    win = {'hann': lambda c: .5-.5*math.cos(c), 'hamming': lambda c: .54-.46*math.cos(c), 'blackman': lambda c: .42-.5*math.cos(c)+.08*math.cos(2*c)}
    for w, f in win.items():
        vec('janela-'+w, f'Fcc_WINDOW("{w}",7)', [f(2*pi*i/6) for i in range(7)], 1e-15)
    # Gain of a filter at one frequency, from the coefficients the program printed.
    def gain(name, expr, points):
        code = f'Vector $VT_H[1]; $VT_H={expr}; Double $VR_R; Double $VR_I; Int $VR_K; '
        checks = []
        for f, want, tol in points:
            code += f'$VR_R=0; $VR_I=0; FOR $VR_K=0; $VR_K<Fcc_LEN($VT_H); $VR_K++ :: $VR_R=$VR_R+$VT_H[$VR_K]*Fcc_COS(2*PI*{f}*$VR_K); $VR_I=$VR_I+$VT_H[$VR_K]*Fcc_SIN(2*PI*{f}*$VR_K); ::EFOR ASSERT Fcc_ABS(Fcc_SQRT($VR_R*$VR_R+$VR_I*$VR_I)-({want}))<={tol}, "ganho em {f}"; '
        body(name, code+'Psh >> "ok";', 'ok')
    gain('ganho-passa-baixas', 'Fcc_FIRLOW(101,100,1000)', [(0, 1, 1e-14), (.05, 1, .005), (.1, .5, .01), (.15, 0, .005), (.5, 0, .005)])
    gain('ganho-passa-altas', 'Fcc_FIRHIGH(101,100,1000)', [(0, 0, 1e-14), (.05, 0, .005), (.1, .5, .01), (.15, 1, .005), (.5, 1, .005)])
    gain('ganho-passa-faixa', 'Fcc_FIRBAND(101,100,200,1000)', [(0, 0, 1e-14), (.05, 0, .005), (.1, .5, .01), (.15, 1, .005), (.2, .5, .01), (.3, 0, .005)])
    def iir(b, a, x):
        y = []
        for i in range(len(x)):
            y.append((sum(b[j]*x[i-j] for j in range(len(b)) if i >= j)-sum(a[j]*y[i-j] for j in range(1, len(a)) if i >= j))/a[0])
        return y
    x = [rng.uniform(-3, 3) for _ in range(12)]
    vec('fir', 'Fcc_FILTERFIR($VT_B,$VT_X)', conv(x, [.5, -.25, 2])[:12], 1e-14, vector('B', [.5, -.25, 2])+vector('X', x))
    for i, (b, a) in enumerate([([1], [2, -1]), ([.2, .3], [1, -.5, .25]), ([1, 2, 1, 1], [4, 1])]):
        vec(f'iir-{i}', 'Fcc_FILTERIIR($VT_B,$VT_A,$VT_X)', iir(b, a, x), 1e-13, vector('B', b)+vector('A', a)+vector('X', x))
    for name, call, dc in [('baixas', 'LOW', 1.), ('altas', 'HIGH', 0.)]:
        near('segunda-ordem-passa-'+name, ('$VT_Y[1999]', dc, 1e-9), ('($VT_C[0][0]-$VT_C[0][1]+$VT_C[0][2])/($VT_C[1][0]-$VT_C[1][1]+$VT_C[1][2])', 1-dc, 1e-13), ('$VT_C[1][0]', 1., 0), setup=f'Matrix $VT_C[1][1]; $VT_C=Fcc_BIQUAD{call}(50,1000,0.7071067811865476); Vector $VT_Y[1]; $VT_Y=Fcc_FILTERBIQUAD($VT_C,Fcc_WINDOW("rect",2000)); ')
    x = [5, 1, 4, 100, 2, 3, 3]
    med = lambda v: (sorted(v)[(len(v)-1)//2]+sorted(v)[len(v)//2])/2
    for w in (1, 3, 5):
        parts = [x[max(0, i-w//2):i+w//2+1] for i in range(len(x))]
        vec(f'media-movel-{w}', f'Fcc_MOVINGAVG($VT_X,{w})', [sum(p)/len(p) for p in parts], 1e-14, vector('X', x)); vec(f'mediana-movel-{w}', f'Fcc_MEDIANFILTER($VT_X,{w})', [med(p) for p in parts], 0, vector('X', x))
    vec('reamostragem', 'Fcc_RESAMPLE($VT_X,5)', [0, 1, 2, 5, 8], 1e-15, vector('X', [0, 2, 8])); vec('reducao', 'Fcc_DECIMATE($VT_X,3)', [5, 100, 3], 0, vector('X', x)); vec('uma-amostra', 'Fcc_RESAMPLE($VT_X,3)', [4, 4, 4], 0, vector('X', [4]))
    for name, code, err in [('amostras', 'Fcc_SINEWAVE(0,1,1,1);', 'quantidade de amostras entre'), ('taxa', 'Fcc_SINEWAVE(4,1,-1,1);', 'taxa de amostragem positiva'), ('nulo', 'Vector $VT_X[3]; Fcc_NORMALIZE($VT_X);', 'sinal nulo'), ('janela', 'Fcc_WINDOW("x",3);', 'janela rect, hann'), ('par', 'Fcc_FIRLOW(10,1,10);', 'quantidade impar'), ('nyquist', 'Fcc_FIRLOW(11,5,10);', 'corte entre 0 e a metade'), ('faixa', 'Fcc_FIRBAND(11,3,2,10);', 'faixa crescente'), ('a0', vector('A', [0, 1])+'Fcc_FILTERIIR($VT_A,$VT_A,$VT_A);', 'primeiro coeficiente A nulo'), ('instavel', vector('B', [1])+vector('A', [1e-300, 1e300])+vector('X', [1e10, 1])+'Fcc_FILTERIIR($VT_B,$VT_A,$VT_X);', 'nao finito'), ('media-par', vector('X', [1, 2])+'Fcc_MOVINGAVG($VT_X,2);', 'janela impar'), ('longa', 'Vector $VT_X[4097]; Fcc_CONVOLVE($VT_X,$VT_X);', 'convolucao acima de 8192'), ('fator', vector('X', [1, 2])+'Fcc_DECIMATE($VT_X,0);', 'fator entre 1'), ('q', 'Fcc_BIQUADLOW(1,10,0);', 'fator Q positivo')]:
        stops('rejeita-'+name, code, err)


def png(w, h, rows, kind, depth=8, extra=b''):
    chunk = lambda t, d: struct.pack('>I', len(d))+t+d+struct.pack('>I', zlib.crc32(t+d))
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, depth, kind, 0, 0, 0))+extra+chunk(b'IDAT', zlib.compress(b''.join(b'\0'+bytes(r) for r in rows)))+chunk(b'IEND', b'')


# Uniform images written by Pillow: 16x8 RGB (200, 30, 60) and 9x5 gray 77.
JPEG = {k: base64.b64decode(v) for k, v in {
    'rgb': '/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAA0JCgsKCA0LCgsODg0PEyAVExISEyccHhcgLikxMC4pLSwzOko+MzZGNywtQFdBRkxOUlNSMj5aYVpQYEpRUk//2wBDAQ4ODhMREyYVFSZPNS01T09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT0//wAARCAAIABADASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAX/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAABAb/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwCIAOr3/9k=',
    'l': '/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAMCAgMCAgMDAwMEAwMEBQgFBQQEBQoHBwYIDAoMDAsKCwsNDhIQDQ4RDgsLEBYQERMUFRUVDA8XGBYUGBIUFRT/wAALCAAFAAkBAREA/8QAFQABAQAAAAAAAAAAAAAAAAAAAAj/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/9oACAEBAAA/AJ3H/9k=',
}.items()}


def images(case):
    body, show, close, near, stops, rejects = forms(case, 435, 'AKPIXEL AKMATH AKTRIX AKFILE')
    rng = random.Random(35)
    color = lambda *p: int.from_bytes(bytes(p), 'big')
    half = lambda v: 0 if v <= 0 else 255 if v >= 255 else math.floor(v+.5)

    def picture(w, h, alpha=False):
        return [[tuple(rng.randrange(256) for _ in range(3))+((rng.randrange(256),) if alpha else (255,)) for _ in range(w)] for _ in range(h)]
    load = lambda grid: png(len(grid[0]), len(grid), [b''.join(bytes(p) for p in r) for r in grid], 6)
    dump = 'Int $VR_X; Int $VR_Y; Psh >> Fcc_IMGWIDTH($VR_R) >> "x" >> Fcc_IMGHEIGHT($VR_R); FOR $VR_Y=0; $VR_Y<Fcc_IMGHEIGHT($VR_R); $VR_Y++ :: FOR $VR_X=0; $VR_X<Fcc_IMGWIDTH($VR_R); $VR_X++ :: Psh >> " " >> Fcc_IMGPIXEL($VR_R,$VR_X,$VR_Y); ::EFOR ::EFOR'
    shown = lambda grid: f'{len(grid[0])}x{len(grid)}'+''.join(f' {color(*p)}' for r in grid for p in r)

    def turns(name, expr, source, want):
        body(name, 'Image $VR_I=Fcc_IMGLOAD("a.png"); ASSERT $VR_I!=NULL, "leitura"; Image $VR_R='+expr+'; '+dump, shown(want), files={'a.png': load(source)})
    g = picture(5, 3, True); H, W = 3, 5
    each = lambda f: [[tuple(f(p))+(p[3],) for p in r] for r in g]
    luma = lambda p: .299*p[0]+.587*p[1]+.114*p[2]
    turns('leitura-png', '$VR_I', g, g)
    turns('cinza', 'Fcc_IMGGRAY($VR_I)', g, each(lambda p: [half(luma(p))]*3))
    turns('negativo', 'Fcc_IMGINVERT($VR_I)', g, each(lambda p: [255-c for c in p[:3]]))
    turns('brilho', 'Fcc_IMGBRIGHT($VR_I,-60.5)', g, each(lambda p: [half(c-60.5) for c in p[:3]]))
    turns('contraste', 'Fcc_IMGCONTRAST($VR_I,1.5)', g, each(lambda p: [half((c-127.5)*1.5+127.5) for c in p[:3]]))
    turns('limiar', 'Fcc_IMGTHRESHOLD($VR_I,128)', g, each(lambda p: [255 if half(luma(p)) >= 128 else 0]*3))
    turns('recorte', 'Fcc_IMGCROP($VR_I,1,1,3,2)', g, [r[1:4] for r in g[1:3]])
    turns('espelho-horizontal', 'Fcc_IMGFLIPH($VR_I)', g, [r[::-1] for r in g]); turns('espelho-vertical', 'Fcc_IMGFLIPV($VR_I)', g, g[::-1])
    quarter = lambda x: [list(r) for r in zip(*x[::-1])]
    q = g
    for k in range(1, 5):
        q = quarter(q); turns(f'giro-{90*k}', f'Fcc_IMGROTATE($VR_I,{k})', g, q)
    turns('giro-anti-horario', 'Fcc_IMGROTATE($VR_I,-1)', g, quarter(quarter(quarter(g))))
    s3 = picture(3, 3)
    turns('giro-livre-de-90-graus', 'Fcc_IMGTURN($VR_I,PI/2,0)', s3, quarter(s3)); turns('giro-livre-nulo', 'Fcc_IMGTURN($VR_I,0,0)', g, [[p if p[3] else (0, 0, 0, 0) for p in r] for r in g])
    turns('giro-livre-com-fundo', 'Fcc_IMGCROP(Fcc_IMGTURN($VR_I,PI/2,4278190335),0,0,1,1)', g, [[(255, 0, 0, 255)]])
    turns('vizinho-mais-proximo', 'Fcc_IMGNEAREST($VR_I,10,6)', g, [[p for p in r for _ in 'ab'] for r in g for _ in 'ab'])
    turns('mesmo-tamanho', 'Fcc_IMGRESIZE($VR_I,5,3)', s5 := picture(5, 3), s5)
    s4 = picture(6, 4)
    turns('reducao-por-area', 'Fcc_IMGRESIZE($VR_I,3,2)', s4, [[tuple(half(sum(s4[2*y+j][2*x+i][c] for i in (0, 1) for j in (0, 1))/4) for c in range(3))+(255,) for x in range(3)] for y in range(2)])
    turns('ampliacao-bilinear', 'Fcc_IMGRESIZE($VR_I,4,1)', [[(0, 0, 0, 255), (200, 100, 40, 255)]], [[(0, 0, 0, 255), (50, 25, 10, 255), (150, 75, 30, 255), (200, 100, 40, 255)]])
    turns('transparente-nao-mancha', 'Fcc_IMGRESIZE($VR_I,1,1)', [[(200, 10, 20, 255), (0, 255, 0, 0)]], [[(200, 10, 20, 128)]])
    at = lambda x, y: g[min(max(y, 0), H-1)][min(max(x, 0), W-1)]
    def kernel(k):
        kh, kw = len(k), len(k[0])
        return [[tuple(half(sum(k[v][u]*at(x+u-kw//2, y+v-kh//2)[c] for v in range(kh) for u in range(kw))) for c in range(3))+(g[y][x][3],) for x in range(W)] for y in range(H)]
    k = [[.5, -1, .25], [0, 1, 0], [0, .125, .125]]
    body('nucleo', matrix('K', k)+'Image $VR_I=Fcc_IMGLOAD("a.png"); Image $VR_R=Fcc_IMGFILTER($VR_I,$VT_K); '+dump, shown(kernel(k)), files={'a.png': load(g)})
    turns('nitidez', 'Fcc_IMGSHARPEN($VR_I)', g, kernel([[0, -1, 0], [-1, 5, -1], [0, -1, 0]]))
    def edge(x, y):
        v = lambda i, j: luma(at(x+i, y+j)); gx = sum(w*(v(1, j)-v(-1, j)) for j, w in ((-1, 1), (0, 2), (1, 1))); gy = sum(w*(v(i, 1)-v(i, -1)) for i, w in ((-1, 1), (0, 2), (1, 1)))
        return (half(math.hypot(gx, gy)),)*3+(g[y][x][3],)
    turns('bordas', 'Fcc_IMGEDGES($VR_I)', g, [[edge(x, y) for x in range(W)] for y in range(H)])
    flat = [[(10, 200, 77, 255)]*6]*6
    turns('desfoque-de-cor-uniforme', 'Fcc_IMGBLUR($VR_I,1.5)', flat, flat)
    dot = [[(255 if (x, y) == (3, 3) else 0,)*3+(255,) for x in range(7)] for y in range(7)]
    e = [math.exp(-i*i/2/.64) for i in range(-3, 4)]; e = [v/sum(e) for v in e]; mid = [[half(255*v) if y == 3 else 0 for v in e] for y in range(7)]
    turns('desfoque-gaussiano', 'Fcc_IMGBLUR($VR_I,0.8)', dot, [[(half(e[y]*mid[3][x]),)*3+(255,) for x in range(7)] for y in range(7)])
    show('cores', ('Fcc_RGB(1,2,3)', color(1, 2, 3, 255)), ('Fcc_RGBA(255,254,253,0)', color(255, 254, 253, 0)), *[(f'Fcc_COLORCHANNEL(Fcc_RGBA(9,8,7,6),{i})', 9-i) for i in range(4)])
    body('pixels', 'Image $VR_I=Fcc_IMGNEW(3,2,Fcc_RGB(1,2,3)); Image $VR_R=Fcc_IMGCOPY($VR_I); Fcc_IMGSET($VR_R,2,1,Fcc_RGBA(9,8,7,6)); Fcc_IMGSET($VR_I,0,0,0); '+dump, shown([[(1, 2, 3, 255)]*3, [(1, 2, 3, 255)]*2+[(9, 8, 7, 6)]]))
    body('canais-como-matrix', 'Image $VR_I=Fcc_IMGLOAD("a.png"); Psh >> Fcc_IMGMATRIX($VR_I,1); Matrix $VT_M[2][2]={{-5,1.5},{254.4,999}}; Image $VR_R=Fcc_IMGFROMMATRIX($VT_M); '+dump, '['+', '.join('['+', '.join(str(p[1]) for p in r)+']' for r in g)+']'+shown([[(v,)*3+(255,) for v in r] for r in [(0, 2), (254, 255)]]), files={'a.png': load(g)})

    # Every PNG kind that the format allows, and files with 16 bits or a palette.
    row = [(10, 20, 30), (40, 50, 60)]
    kinds = {'cinza': (png(2, 1, [[7, 200]], 0), [(7,)*3+(255,), (200,)*3+(255,)]), 'cinza-alfa': (png(2, 1, [[7, 9, 200, 255]], 4), [(7,)*3+(9,), (200,)*3+(255,)]), 'rgb': (png(2, 1, [[*row[0], *row[1]]], 2), [p+(255,) for p in row]), 'paleta': (png(2, 1, [[1, 0]], 3, extra=(lambda d: struct.pack('>I', len(d))+b'PLTE'+d+struct.pack('>I', zlib.crc32(b'PLTE'+d)))(bytes(row[0]+row[1]))), [row[1]+(255,), row[0]+(255,)]), 'um-bit': (png(2, 1, [[0b01000000]], 0, 1), [(0, 0, 0, 255), (255,)*4])}
    for name, (data, want) in kinds.items():
        body('png-'+name, 'Image $VR_R=Fcc_IMGLOAD("a.bin"); ASSERT $VR_R!=NULL, "leitura"; '+dump, shown([want]), files={'a.bin': data})
    o = picture(5, 3)
    ppm = b'P6\n5 3\n255\n'+b''.join(bytes(p[:3]) for r in o for p in r)
    rows = [b''.join(bytes(p[2::-1]) for p in r)+b'\0' for r in o[::-1]]
    bmp = b'BM'+struct.pack('<IHHIIiiHHIIiiII', 54+48, 0, 0, 54, 40, 5, 3, 1, 24, 0, 48, 0, 0, 0, 0)+b''.join(rows)
    body('gravacao', 'Image $VR_I=Fcc_IMGLOAD("a.png"); Psh >> Fcc_IMGSAVE($VR_I,"b.ppm") >> Fcc_IMGSAVE($VR_I,"b.BMP");', '11', files={'a.png': load(o)}, after={'b.ppm': ppm, 'b.BMP': bmp})
    for name, data in [('ppm', ppm), ('ppm-comentario', b'P6 # texto\n5\t3 #x\n255\n'+ppm[11:]), ('bmp', bmp), ('bmp-de-cima-para-baixo', bmp[:22]+struct.pack('<i', -3)+bmp[26:54]+b''.join(rows[::-1])), ('bmp-32', bmp[:28]+b' \0'+bmp[30:54]+b''.join(bytes(p[2::-1])+b'\7' for r in o[::-1] for p in r))]:
        body('leitura-'+name, 'Image $VR_R=Fcc_IMGLOAD("a.bin"); ASSERT $VR_R!=NULL, "leitura"; '+dump, shown(o), files={'a.bin': data})
    body('leitura-pgm', 'Image $VR_R=Fcc_IMGLOAD("a.bin"); '+dump, shown([[(9,)*3+(255,), (32,)*3+(255,)]]), files={'a.bin': b'P5 2 1 255\n\t '})
    body('png-ida-e-volta', 'Image $VR_I=Fcc_IMGLOAD("a.png"); Psh >> Fcc_IMGSAVE($VR_I,"b.png"); Image $VR_R=Fcc_IMGLOAD("b.png"); '+dump, '1'+shown(g), files={'a.png': load(g)})
    # JPEG is lossy: a uniform color comes back within 3 levels.
    code = ' ASSERT $VR_R!=NULL, "leitura"; Int $VR_C=Fcc_IMGPIXEL($VR_R,3,2); Int $VR_K; Psh >> Fcc_IMGWIDTH($VR_R) >> "x" >> Fcc_IMGHEIGHT($VR_R); '
    alike = lambda rgb: ''.join(f'ASSERT Fcc_ABS(Fcc_COLORCHANNEL($VR_C,{i})-{v})<=3, "canal {i}"; ' for i, v in enumerate(rgb+(255,)))
    def jpg(name, setup, rgb, size, **kw):
        case('LIB435', name, setup+code+alike(rgb), lib='CALL_LIB AKPIXEL;\nCALL_LIB AKMATH;\n', expected=size, **kw)
    jpg('jpeg-rgb', 'Image $VR_R=Fcc_IMGLOAD("a.jpg");', (200, 30, 60), '16x8', files={'a.jpg': JPEG['rgb']})
    jpg('jpeg-cinza', 'Image $VR_R=Fcc_IMGLOAD("a.jpg");', (77, 77, 77), '9x5', files={'a.jpg': JPEG['l']})
    jpg('jpeg-ida-e-volta', 'ASSERT Fcc_IMGSAVE(Fcc_IMGNEW(33,17,Fcc_RGB(12,150,240)),"b.JPEG"), "gravacao"; Image $VR_R=Fcc_IMGLOAD("b.JPEG");', (12, 150, 240), '33x17')
    ok = load(o)
    broken = [('ausente', None, 'No such file or directory'), ('vazio', b'', 'formato nao reconhecido'), ('texto', b'ola mundo', 'formato nao reconhecido'), ('png-cortado', ok[:60], ''), ('png-crc', ok[:20]+b'\1'+ok[21:], ''), ('png-gigante', png(100000, 100000, [[0]], 0), ''), ('jpeg-cortado', JPEG['rgb'][:80], ''), ('ppm-curto', ppm[:-1], 'incompleto'), ('ppm-16-bits', b'P6 1 1 65535\n123456', 'canal diferente de 8 bits'), ('ppm-gigante', b'P6 32768 32768 255\n1', 'fora dos limites'), ('bmp-curto', bmp[:-1], 'incompleto'), ('bmp-comprimido', bmp[:30]+b'\1'+bmp[31:], 'sem compressao'), ('bmp-deslocamento', bmp[:10]+b'\xff\xff\xff\xff'+bmp[14:], 'incompleto'), ('bmp-altura-minima', bmp[:22]+b'\0\0\0\x80'+bmp[26:], 'BMP'), ('bmp-cabecalho', bmp[:40], 'cabecalho BMP')]
    for name, data, why in broken:
        case('LIB435', 'recusa-'+name, f'Image $VR_I=Fcc_IMGLOAD("a.bin"); Psh >> ($VR_I==NULL) >> (Fcc_STRLEN(Fcc_IMGERR())>0) >> (Fcc_STRFIND(Fcc_IMGERR(),{text(why)},0)>=0);', lib='CALL_LIB AKPIXEL;\nCALL_LIB AKSTR;\n', expected='111', files={} if data is None else {'a.bin': data})
    body('gravacao-recusada', 'Image $VR_I=Fcc_IMGNEW(1,1,0); Psh >> Fcc_IMGSAVE($VR_I,"a.gif") >> Fcc_IMGERR() \\L; Psh >> Fcc_IMGSAVE($VR_I,"sem/pasta.ppm") >> Fcc_IMGERR();', '0extensao nao reconhecida: use .png, .jpg, .bmp ou .ppm\n0sem/pasta.ppm: No such file or directory')
    body('coleta-de-imagens', 'Int $VR_N; Image $VR_R=Fcc_IMGNEW(1,1,7); FOR $VR_N=0; $VR_N<300; $VR_N++ :: Image $VR_I=Fcc_IMGNEW(1000,1000,$VR_N); ::EFOR '+dump, '1x1 7')
    for name, code, err in [('dimensoes', 'Fcc_IMGNEW(0,1,0);', 'dimensoes entre 1 e 32768'), ('gigante', 'Fcc_IMGNEW(32768,32768,0);', 'dimensoes entre 1 e 32768'), ('cor', 'Fcc_IMGNEW(1,1,-1);', 'cor fora de 0xRRGGBBAA'), ('canal', 'Fcc_RGB(256,0,0);', 'canal fora de 0 a 255'), ('pixel', 'Fcc_IMGPIXEL(Fcc_IMGNEW(2,2,0),2,0);', 'pixel fora da imagem'), ('pixel-negativo', 'Fcc_IMGSET(Fcc_IMGNEW(2,2,0),0,-1,0);', 'pixel fora da imagem'), ('recorte', 'Fcc_IMGCROP(Fcc_IMGNEW(2,2,0),1,0,2,1);', 'recorte fora da imagem'), ('recorte-enorme', 'Fcc_IMGCROP(Fcc_IMGNEW(2,2,0),9223372036854775807,0,1,1);', 'recorte fora da imagem'), ('nucleo', 'Matrix $VT_K[2][2]; Fcc_IMGFILTER(Fcc_IMGNEW(2,2,0),$VT_K);', 'nucleo com dimensoes impares'), ('desvio', 'Fcc_IMGBLUR(Fcc_IMGNEW(2,2,0),0);', 'desvio do desfoque'), ('nula', 'Image $VR_I; Fcc_IMGWIDTH($VR_I);', '')]:
        stops('rejeita-'+name, code, err)
    for kind, file, package in [('png', 'libpng16.so.16', 'libpng16-16t64'), ('jpg', 'libturbojpeg.so.0', 'libturbojpeg')]:
        hidden(case, 435, 'componente-ausente-'+kind, 'AKPIXEL', f'Psh >> Fcc_IMGSAVE(Fcc_IMGNEW(1,1,0),"a.{kind}") >> Fcc_IMGERR() >> Fcc_IMGSAVE(Fcc_IMGNEW(1,1,0),"a.bmp");', f'0componente do sistema ausente: {file}; instale o pacote {package}1', file)

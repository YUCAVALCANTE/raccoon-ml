"""a07 · Descida do gradiente sem biblioteca: a reta da conta de energia, passo a passo."""
from .pecas import NP, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"gradientes": "gradients", "descida": "descent", "ajustar": "fit_line", "passos": "steps", "passo": "step", "dw": "dw", "db": "db", "w": "w", "b": "b",
           "kwh": "kwh", "desvio_x": "x_spread", "media_x": "x_mean", "wz": "wz"})

_DADOS = '''import numpy as np
gerador = np.random.default_rng(4)
temperatura = gerador.uniform(20, 36, 60)
kwh = 40 + 6.5 * temperatura + gerador.normal(0, 8, 60)   # o ar-condicionado da estação || the station's air conditioning'''

_S1 = '''import numpy as np

def gradientes(x, y, w, b):
    erro = (w * x + b) - y
    return 2 * np.mean(erro * x), 2 * np.mean(erro)

print(gradientes(np.array([1.0, 2, 3]), np.array([2.0, 4, 6]), 0.0, 0.0))'''

_S2 = '''import numpy as np

def descida(x, y, taxa, passos):
    w, b = 0.0, 0.0
    for _ in range(passos):
        dw, db = gradientes(x, y, w, b)
        w, b = w - taxa * dw, b - taxa * db
    return w, b

x = np.array([1.0, 2, 3, 4])
print(descida(x, 2 * x + 1, 0.05, 2000))'''

_S3 = '''def ajustar(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    media_x, desvio_x = x.mean(), x.std()
    z = (x - media_x) / desvio_x
    wz, b = 0.0, 0.0
    for _ in range(3000):
        erro = wz * z + b - y
        wz, b = wz - 0.1 * 2 * np.mean(erro * z), b - 0.1 * 2 * np.mean(erro)
    return wz / desvio_x, b - wz * media_x / desvio_x

''' + _DADOS + '''
w, b = ajustar(temperatura, kwh)
print(f"kwh = {b:.1f} + {w:.2f} × temperatura")
plotar(temperatura, kwh, nome="«leituras|readings»")
plotar(temperatura, w * temperatura + b, tipo="linha", tinta="ambar", nome="«reta|line»")'''

MISSAO = missao(("Descida do gradiente sem biblioteca", "Gradient descent without a library"), 35, "04",
    ("Escrever, só com numpy, o que o LinearRegression faz por dentro: o gradiente do erro, os passos da descida, a taxa e a padronização.", "Write, with numpy alone, what LinearRegression does inside: the gradient of the error, the descent steps, the rate and standardisation."), [
    ideia(("Descer o morro de olhos fechados", "Walking downhill with your eyes closed"), [
        ("No Mundo 04 o `LinearRegression` achou a reta da conta de energia num instante. Os modelos de redes neurais e o próprio boosting aprendem de outro jeito: começam de um chute e **descem** o erro aos poucos. Aqui você escreve essa descida.", "In World 04, `LinearRegression` found the energy bill's line in an instant. Neural networks and boosting itself learn another way: they start from a guess and **walk** the error down little by little. Here you write that descent."),
        ("O erro quadrático médio depende de `w` (inclinação) e `b` (intercepto). O **gradiente** diz para que lado o erro sobe mais rápido. Dar um passo no sentido contrário, do tamanho da **taxa**, baixa o erro.", "The mean squared error depends on `w` (slope) and `b` (intercept). The **gradient** says which way the error climbs fastest. Taking a step the opposite way, sized by the **rate**, lowers the error.")]),
    ex(("A conta do gradiente", "The gradient calculation"), [
        ("Com `erro = (w·x + b) − y`, as derivadas do erro quadrático médio são `2·média(erro·x)` para `w` e `2·média(erro)` para `b`. Cada passo: `w = w − taxa·dw` e `b = b − taxa·db`.", "With `error = (w·x + b) − y`, the derivatives of the mean squared error are `2·mean(error·x)` for `w` and `2·mean(error)` for `b`. Each step: `w = w − rate·dw` and `b = b − rate·db`."),
        ("Nos três pontos do exemplo, a reta certa é `y = 2x`. Começando de zero, o primeiro passo já leva `w` para perto de 1,9.", "On the example's three points, the right line is `y = 2x`. Starting from zero, the first step already takes `w` to about 1.9.")],
        '''import numpy as np

x, y = np.array([1.0, 2, 3]), np.array([2.0, 4, 6])
w, b, taxa = 0.0, 0.0, 0.1
for passo in range(3):
    erro = (w * x + b) - y
    dw, db = 2 * np.mean(erro * x), 2 * np.mean(erro)
    w, b = w - taxa * dw, b - taxa * db
    print(passo, round(w, 3), round(b, 3))
# 0 1.867 0.8
# 1 1.671 0.693
# 2 1.701 0.686''', quem="tavares",
        termo=(("Gradiente", "Gradient"), ("As derivadas do erro em relação a cada parâmetro, juntas. Apontam para onde o erro cresce mais rápido; a descida anda no sentido oposto.", "The derivatives of the error with respect to each parameter, together. They point to where the error grows fastest; descent moves the opposite way."))),
    ideia(("A taxa e a escala", "The rate and the scale"), [
        ("Taxa pequena demais: a descida leva milhares de passos. Grande demais: cada passo passa do fundo e cai mais alto do outro lado, e o erro **explode**.", "A rate that is too small: descent takes thousands of steps. Too big: each step overshoots the bottom and lands higher on the other side, and the error **explodes**."),
        ("Com a temperatura entre 20 e 36, `x²` fica perto de 800 e a taxa boa para `w` fica minúscula, enquanto `b` quase não anda. **Padronizar** `x` (média 0, desvio 1) deixa os dois na mesma escala. No fim, volte `w` e `b` para a escala original.", "With temperature between 20 and 36, `x²` is near 800 and the right rate for `w` becomes tiny, while `b` barely moves. **Standardising** `x` (mean 0, spread 1) puts both on the same scale. At the end, convert `w` and `b` back to the original scale.")], quem="tavares"),
], [
    numero(("Pontos `x = [1, 2, 3]`, `y = [2, 4, 6]`, começando de `w = 0` e `b = 0`. O gradiente de `w` dá `2 × média(erro × x)`. Quanto vale esse **`dw`** no primeiro passo?", "Points `x = [1, 2, 3]`, `y = [2, 4, 6]`, starting from `w = 0` and `b = 0`. The gradient of `w` is `2 × mean(error × x)`. What is this **`dw`** on the first step?"), -18.667,
           [("Com `w = 0` e `b = 0`, quanto vale o erro de cada ponto?", "With `w = 0` and `b = 0`, what is each point's error?"), ("Erros: −2, −4, −6. Multiplique cada um pelo seu `x` e tire a média.", "Errors: −2, −4, −6. Multiply each by its `x` and take the mean."), ("(−2·1 − 4·2 − 6·3) / 3 = −28/3. Agora multiplique por 2.", "(−2·1 − 4·2 − 6·3) / 3 = −28/3. Now multiply by 2.")],
           ("2 × (−28/3) ≈ −18,67. Negativo quer dizer: aumentar `w` baixa o erro. Com taxa 0,1, `w` vai para 1,867.", "2 × (−28/3) ≈ −18.67. Negative means: raising `w` lowers the error. With a rate of 0.1, `w` goes to 1.867."), tol=0.01,
           erros=[(18.667, "O sinal está trocado: o erro é previsão menos real, e aqui a previsão (0) está abaixo.", "The sign is flipped: error is prediction minus truth, and here the prediction (0) is below.", 0.01), (-9.333, "Faltou multiplicar por 2.", "You forgot to multiply by 2.", 0.01)]),
    escreva("gradientes", ("Escreva `gradientes(x, y, w, b)`, que devolve a tupla **`(dw, db)`**: as derivadas do erro quadrático médio da reta `w·x + b` em relação a `w` e a `b`.", "Write `gradients(x, y, w, b)`, which returns the tuple **`(dw, db)`**: the derivatives of the mean squared error of the line `w·x + b` with respect to `w` and `b`."),
        '''import numpy as np

def gradientes(x, y, w, b):
    return 0.0, 0.0

print(gradientes(np.array([1.0, 2, 3]), np.array([2.0, 4, 6]), 0.0, 0.0))''', _S1,
        [('_confere(gradientes, [(_np.array([1.0, 2, 3]), _np.array([2.0, 4, 6]), 0.0, 0.0)], _ref)', "No exemplo da tela, `dw` dá −18,67 e `db` dá −8. Erro é previsão menos real; tire a média e multiplique por 2.", "In the on-screen example, `dw` is −18.67 and `db` is −8. Error is prediction minus truth; take the mean and multiply by 2."),
         ('_confere(gradientes, [(_np.array([0.5, 1.5, -2.0, 4]), _np.array([1.0, 0, 3, -1]), 1.5, -0.5), (_np.array([10.0, 20]), _np.array([5.0, 5]), 0.25, 0.0)], _ref)', "Com `w` e `b` diferentes de zero, a previsão `w * x + b` entra no erro.", "With `w` and `b` other than zero, the prediction `w * x + b` goes into the error."),
         ('_np.allclose(gradientes(_np.array([2.0, 4]), _np.array([5.0, 9]), 2.0, 1.0), 0)', "Na reta perfeita o gradiente é zero: não há para onde descer.", "On the perfect line the gradient is zero: there is nowhere to go down.")],
        [("O que entra na média para `dw` e o que entra para `db`?", "What goes into the mean for `dw`, and what for `db`?"), ("`erro = (w * x + b) - y`, depois `2 * np.mean(erro * x)` e `2 * np.mean(erro)`.", "`error = (w * x + b) - y`, then `2 * np.mean(error * x)` and `2 * np.mean(error)`."), ("A derivada de (a·w + c)² em `w` é 2·(a·w + c)·a: o `x` aparece multiplicando.", "The derivative of (a·w + c)² with respect to `w` is 2·(a·w + c)·a: the `x` shows up as a factor.")],
        ("Duas linhas, e é a mesma conta que roda dentro de qualquer biblioteca de redes neurais, só que para milhões de parâmetros.", "Two lines, and it is the same calculation that runs inside any neural-network library, only for millions of parameters."),
        provas='''import numpy as _np
def _ref(x, y, w, b):
    e = w * x + b - y
    return (2 * float(_np.mean(e * x)), 2 * float(_np.mean(e)))''',
        erradas=[([("erro = (w * x + b) - y", "erro = y - (w * x + b)")], 1), ([("2 * np.mean(erro * x)", "2 * np.mean(erro)")], 1), ([("(w * x + b) - y", "(w * x) - y")], 2)],
        outras=['''def gradientes(x, y, w, b):
    n = len(x)
    dw = sum(2 * (w * xi + b - yi) * xi for xi, yi in zip(x, y)) / n
    db = sum(2 * (w * xi + b - yi) for xi, yi in zip(x, y)) / n
    return float(dw), float(db)'''], pacotes=NP),
    escreva("descida", ("Escreva `descida(x, y, taxa, passos)`: comece de `w = 0` e `b = 0`, dê `passos` passos da descida do gradiente com a `taxa` dada e devolva **`(w, b)`**. A sua `gradientes` já está carregada.", "Write `descent(x, y, rate, steps)`: start from `w = 0` and `b = 0`, take `steps` gradient descent steps with the given `rate` and return **`(w, b)`**. Your `gradients` is already loaded."),
        '''import numpy as np

def descida(x, y, taxa, passos):
    w, b = 0.0, 0.0
    return w, b

x = np.array([1.0, 2, 3, 4])
print(descida(x, 2 * x + 1, 0.05, 2000))''', _S2,
        [('_confere(descida, [(_np.array([1.0, 2, 3]), _np.array([2.0, 4, 6]), 0.1, 1)], _ref)', "Um passo só: `w` vai para 1,867 e `b` para 0,8. Ande **contra** o gradiente: `w - taxa * dw`.", "A single step: `w` goes to 1.867 and `b` to 0.8. Move **against** the gradient: `w - rate * dw`."),
         ('_confere(descida, [(_np.array([1.0, 2, 3, 4]), _np.array([3.0, 5, 7, 9]), 0.05, 2000), (_np.array([0.0, 1, 2]), _np.array([1.0, 0, 2]), 0.1, 50)], _ref, 1e-6)', "Muitos passos: o gradiente precisa ser recalculado a cada passo, com `w` e `b` já atualizados, e os dois andam juntos.", "Many steps: the gradient must be recomputed each step, with `w` and `b` already updated, and both move together."),
         ('_confere(descida, [(_np.array([1.0, 2]), _np.array([1.0, 2]), 0.1, 0)], _ref)', "Com zero passos, a função devolve o ponto de partida.", "With zero steps, the function returns the starting point.")],
        [("O que muda de um passo para o outro?", "What changes from one step to the next?"), ("No laço: `dw, db = gradientes(x, y, w, b)` e depois `w, b = w - taxa * dw, b - taxa * db`.", "In the loop: `dw, db = gradients(x, y, w, b)` and then `w, b = w - rate * dw, b - rate * db`."), ("Atualize os dois na mesma linha, para o `b` não usar o `w` novo do mesmo passo.", "Update both on the same line, so `b` does not use the new `w` from the same step.")],
        ("Com 2000 passos de 0,05 ela chega a `w ≈ 2` e `b ≈ 1`, a reta `2x + 1`. Agora experimente uma taxa de 0,2 na tela e veja o erro explodir.", "With 2000 steps of 0.05 it reaches `w ≈ 2` and `b ≈ 1`, the line `2x + 1`. Now try a rate of 0.2 on screen and watch the error explode."),
        provas='''import numpy as _np
def _ref(x, y, taxa, passos):
    w = b = 0.0
    for _ in range(passos):
        e = w * x + b - y
        w, b = w - taxa * 2 * float(_np.mean(e * x)), b - taxa * 2 * float(_np.mean(e))
    return (w, b)''',
        erradas=[([("w - taxa * dw, b - taxa * db", "w + taxa * dw, b + taxa * db")], 1), ([("        w, b = w - taxa * dw, b - taxa * db", "        w = w - taxa * dw\n        b = b - taxa * gradientes(x, y, w, b)[1]")], 1)],
        outras=['''import numpy as np
def descida(x, y, taxa, passos):
    p = np.zeros(2)
    for _ in range(passos):
        p = p - taxa * np.array(gradientes(x, y, p[0], p[1]))
    return float(p[0]), float(p[1])'''], pacotes=NP, junta=["a07.2"]),
    escolha(("Com a temperatura de 20 a 36 °C sem padronizar, a taxa 0,01 faz o erro virar `inf` em poucos passos. Qual é a saída mais sólida?", "With temperature from 20 to 36 °C unstandardised, a rate of 0.01 makes the error become `inf` within a few steps. What is the soundest fix?"), [
        op("Padronizar x, descer com uma taxa normal e voltar w e b para a escala original no fim", "Standardise x, descend with a normal rate and convert w and b back to the original scale at the end", "Com x na escala 1, a mesma taxa serve para w e b, e a descida fica rápida e estável.", "With x on a scale of 1, the same rate suits both w and b, and descent gets fast and stable.", True),
        op("Baixar a taxa para 0,0000001 e deixar a descida rodar por milhões de passos", "Lower the rate to 0.0000001 and let the descent run for millions of steps", "Para de explodir, mas b quase não anda: precisaria de milhões de passos.", "It stops exploding, but b barely moves: it would need millions of steps."),
        op("Começar com w e b mais perto da resposta, copiando o valor que o LinearRegression encontrou antes", "Start w and b closer to the answer, copying the values that LinearRegression found beforehand, then descending", "Se você já tem a resposta, não precisa descer. E a escala continua ruim.", "If you already have the answer, you do not need to descend. And the scale is still bad."),
        op("Trocar o erro quadrático pelo erro absoluto, que nunca chega a explodir", "Swap squared error for absolute error, which never gets to explode", "A explosão vem da escala do x e da taxa, não da escolha do erro.", "The explosion comes from the scale of x and the rate, not from the choice of error.")],
        [("Por que `w` e `b` pedem taxas tão diferentes?", "Why do `w` and `b` ask for such different rates?"), ("O gradiente de `w` é multiplicado por `x`, que fica perto de 30; o de `b`, não.", "The gradient of `w` is multiplied by `x`, which is near 30; the gradient of `b` is not."), ("Medir a mesa em milímetros e a sala em quilômetros deixa qualquer conta torta.", "Measuring the table in millimetres and the room in kilometres makes any calculation lopsided.")],
        ("Padronizar é o mesmo truque do Mundo 03, agora pelo motivo de dentro: a descida anda igual em todas as direções.", "Standardising is the same trick as in World 03, now for the inner reason: descent moves evenly in every direction.")),
    escreva("ajustar", ("Sem ajuda e sem biblioteca de modelo. Escreva `ajustar(x, y)`, que devolve **`(w, b)` da reta de mínimos quadrados**, achados por descida do gradiente. Nos testes escondidos, `x` pode estar entre 20 e 36, entre 0 e 1.000, ou ser negativo. Nada de `polyfit`, `lstsq`, `solve` nem `LinearRegression`.", "No help and no model library. Write `fit_line(x, y)`, which returns **`(w, b)` of the least-squares line**, found by gradient descent. In the hidden tests, `x` may lie between 20 and 36, between 0 and 1,000, or be negative. No `polyfit`, `lstsq`, `solve` or `LinearRegression`."),
        '''def ajustar(x, y):
    pass

''' + _DADOS + '''
resultado = ajustar(temperatura, kwh)
if resultado is not None:
    w, b = resultado
    print(f"kwh = {b:.1f} + {w:.2f} × temperatura")
    plotar(temperatura, kwh, nome="«leituras|readings»")
    plotar(temperatura, w * temperatura + b, tipo="linha", tinta="ambar", nome="«reta|line»")''', _S3,
        [('not _usa(_codigo, "polyfit", "lstsq", "solve", "LinearRegression", "pinv", "inv", "curve_fit", "linregress")', "A ideia é descer o gradiente você mesmo: tire `polyfit`, `lstsq`, `solve` e `LinearRegression` do código.", "The point is to walk down the gradient yourself: remove `polyfit`, `lstsq`, `solve` and `LinearRegression` from the code."),
         ('_bate(*_casos[0])', "Nos dados da tela a reta ainda não chegou na de mínimos quadrados. Padronize `x`, use uns milhares de passos e volte para a escala original.", "On the on-screen data the line has not reached the least-squares one yet. Standardise `x`, use a few thousand steps and convert back to the original scale."),
         ('all(_bate(*c) for c in _casos[1:])', "Com `x` entre 0 e 1.000, ou negativo, a reta saiu errada. A taxa que serve para uma escala não serve para outra: padronizar resolve todas.", "With `x` between 0 and 1,000, or negative, the line came out wrong. A rate that suits one scale does not suit another: standardising solves them all.")],
        [("Que escala de `x` deixa uma taxa como 0,1 segura?", "Which scale of `x` makes a rate like 0.1 safe?"), ("Desça em `z = (x − média) / desvio`; a reta `y = wz·z + b` vira `w = wz / desvio` e `b = b − wz · média / desvio`.", "Descend on `z = (x − mean) / spread`; the line `y = wz·z + b` becomes `w = wz / spread` and `b = b − wz · mean / spread`."), ("Confira na tela: o `LinearRegression` do Mundo 04 daria quase a mesma reta.", "Check on screen: World 04's `LinearRegression` would give nearly the same line.")],
        ("A reta do Mundo 04, agora sem caixa-preta. É assim que treinam os modelos que não têm fórmula fechada.", "World 04's line, now without a black box. This is how models with no closed formula are trained."),
        provas='''import numpy as _np
def _bate(x, y):
    w, b = ajustar(x.copy(), y.copy())
    a, c = _np.polyfit(x, y, 1)
    return abs(w - a) <= 0.01 * abs(a) + 1e-6 and abs(b - c) <= 0.01 * abs(c) + 0.01 * _np.std(y)
_g = _np.random.default_rng(9)
_casos = []
for _lo, _hi, _a, _c in [(20, 36, 6.5, 40), (0, 1000, 0.3, -12), (-50, -10, -2, 5), (0.001, 0.01, 300, 1)]:
    _x = _g.uniform(_lo, _hi, 80)
    _casos.append((_x, _a * _x + _c + _g.normal(0, abs(_a) * (_hi - _lo) * 0.05, 80)))
_casos[0] = (_np.random.default_rng(4).uniform(20, 36, 60), None)
_casos[0] = (_casos[0][0], 40 + 6.5 * _casos[0][0] + _np.random.default_rng(4).normal(0, 8, 120)[60:])''',
        erradas=[("import numpy as np\ndef ajustar(x, y):\n    w, b = 0.0, 0.0\n    for _ in range(3000):\n        erro = w * x + b - y\n        w, b = w - 0.001 * 2 * np.mean(erro * x), b - 0.001 * 2 * np.mean(erro)\n    return w, b", 2), ("def ajustar(x, y):\n    w, b = np.polyfit(x, y, 1)\n    return w, b", 1)],
        outras=['''import numpy as np
def ajustar(x, y):
    x, y = np.array(x, float), np.array(y, float)
    escala = np.abs(x).max()
    z = x / escala
    w, b = 0.0, 0.0
    taxa = 0.5 / (1 + np.mean(z ** 2))
    for _ in range(20000):
        e = w * z + b - y
        w, b = w - taxa * 2 * np.mean(e * z), b - taxa * 2 * np.mean(e)
    return w / escala, b'''], pacotes=NP, semPrancha=False, painel={"eixo_x": P("temperatura (°C)", "temperature (°C)"), "eixo_y": P("consumo (kWh)", "usage (kWh)")}),
], ("**Descida do gradiente**: `dw = 2·média(erro·x)`, `db = 2·média(erro)`, e cada passo anda **contra** o gradiente, do tamanho da taxa. Taxa grande explode, pequena demora. **Padronizar x** deixa uma taxa servir para tudo; no fim, volte à escala original.", "**Gradient descent**: `dw = 2·mean(error·x)`, `db = 2·mean(error)`, and each step moves **against** the gradient, sized by the rate. A big rate explodes, a small one drags. **Standardising x** lets one rate suit everything; at the end, convert back to the original scale."))

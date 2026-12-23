from papel import *
from bichos import raccoon
from cena import cena
def tela(w=1280, h=820, cel=False):
    return f'''<html><head><style>
body{{margin:0;width:{w}px;height:{h}px;background:{IND};font-family:Inter,system-ui;color:{TINTA};overflow:hidden;position:relative}}
.fundo{{position:absolute;inset:0}} .veu{{position:absolute;inset:0;background:linear-gradient(90deg,#1b215033,#1b2150aa 40%,#1b2150cc)}}
.r{{position:relative;isolation:isolate}} .r::before{{content:"";position:absolute;inset:0;background:var(--c);filter:url(#uq);z-index:-1}}
.m::before{{filter:url(#mq)}}
header{{position:relative;background:#3b2c2a;display:flex;align-items:center;gap:14px;padding:14px {16 if cel else 28}px;color:{CREME};font-weight:600}}
header .voltar{{color:{CREME};text-decoration:none;font-size:16px}} .marca{{font:800 20px Inter;letter-spacing:-.02em}} .marca b{{color:{AMB}}}
.barra{{flex:1;height:14px;--c:{IND};margin:0 {6 if cel else 18}px}} .barra i{{position:absolute;left:0;top:0;bottom:0;width:50%;background:{AMB}}}
.x{{width:44px;height:44px;display:grid;place-items:center;--c:{CINZAE};color:{CREME};font-size:20px}}
main{{position:absolute;{'left:12px;right:12px;top:84px' if cel else 'left:430px;right:60px;top:96px'}}}
.ficha{{--c:{CREME};padding:{'16px 16px 18px' if cel else '24px 32px 30px'};transform:rotate(-.5deg)}}
.cab{{display:flex;justify-content:space-between;border-bottom:2px solid #c8473a;padding-bottom:6px;font:600 14px "IBM Plex Mono",monospace;letter-spacing:.08em;color:{AMBE};text-transform:uppercase}}
.grade{{position:absolute;inset:0;background-image:repeating-linear-gradient(transparent 0 27px,{INDC}38 27px 28px);background-position:0 52px;z-index:-1}}
h1{{font:700 {20 if cel else 26}px/1.28 "DejaVu Serif",Georgia,serif;margin:12px 0 6px}}
p{{font-size:17px;line-height:1.5;margin:0;color:#2a2638}}
.ops{{display:grid;grid-template-columns:{'1fr 1fr' if cel else '1fr 1fr 1fr 1fr'};gap:{30 if cel else 16}px {12 if cel else 16}px;margin-top:{30 if cel else 40}px}}
.op{{--c:#d6b985;position:relative;height:{86 if cel else 120}px;font-weight:700;font-size:{22 if cel else 26}px;display:grid;place-items:center;padding-top:{10 if cel else 18}px}}
.op::before{{content:"";position:absolute;inset:0;background:var(--c,#d9bf8e);clip-path:polygon(18% 0,82% 0,100% 16%,100% 100%,0 100%,0 16%);filter:url(#uq);z-index:-1}}
.op .furo{{position:absolute;top:8px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:{ESC};box-shadow:inset 0 0 0 2px {AMBE}}}
.op .fio{{position:absolute;top:-22px;left:50%;width:2px;height:26px;background:{AMBE};transform:rotate(8deg)}}
.op small{{position:absolute;bottom:6px;left:0;right:0;text-align:center;font:700 18px "IBM Plex Mono",monospace;color:{TINTA}}}
.op:nth-child(2){{transform:rotate(1.5deg)}} .op:nth-child(3){{transform:rotate(-1.2deg)}} .op:nth-child(4){{transform:rotate(.8deg)}}

.pin{{position:absolute}}
.fala{{position:absolute;{'left:12px;right:12px;bottom:100px;padding-right:110px!important' if cel else 'left:40px;top:120px;width:330px'};--c:#f6efdf;padding:14px 18px;font-size:17px;line-height:1.45}}
.fala::after{{content:"";position:absolute;{'display:none' if cel else 'left:220px;bottom:-22px;border:12px solid transparent;border-top:14px solid #f6efdf;border-left-width:4px'}}}
.fala b{{display:block;font:600 12px "IBM Plex Mono",monospace;letter-spacing:.1em;color:{AMBE};margin-bottom:4px}}
.racc{{position:absolute;{'display:none' if cel else 'left:30px;bottom:191px;width:360px'}}}
.rosto{{position:absolute;{'right:22px;bottom:118px;width:84px;height:84px;border-radius:50%;background:#2e3a80;box-shadow:0 0 0 4px #efe6d1' if cel else 'display:none'}}}
.botao{{position:absolute;{'left:12px;right:12px;bottom:20px' if cel else 'right:60px;bottom:30px;width:300px'};--c:{AMB};padding:17px 0;text-align:center;font:800 19px Inter}}
</style></head><body>
<svg width="0" height="0" style="position:absolute">{defs("q")}</svg>
<div class="fundo">{cena("bg", bichos=False).replace('<svg ', '<svg preserveAspectRatio="xMidYMax slice" style="width:100%;height:100%;display:block" ',1)}</div><div class="veu"></div>
<header><a class="voltar" href="#">&lt; {'' if cel else 'Code Fauna'}</a><span class="marca">Raccoon<b>.ml</b></span><div class="barra r m"><i></i></div><div class="x r m">✕</div></header>
<main><div class="ficha r"><div class="grade"></div>
<div class="cab"><span>Ficha 01·02</span><span>O problema</span></div>
<h1>Só 3 em cada 100 leituras são falha de equipamento. Um modelo responde sempre “normal”. Qual é a acurácia dele?</h1>
<p>Acurácia é a fração de respostas certas.</p>
<div class="ops"><div class="op"><i class="fio"></i><i class="furo"></i>3%<small>A</small></div><div class="op"><i class="fio"></i><i class="furo"></i>50%<small>B</small></div><div class="op"><i class="fio"></i><i class="furo"></i>97%<small>C</small></div><div class="op"><i class="fio"></i><i class="furo"></i>100%<small>D</small></div></div>
</div>
<svg class="pin" style="left:-6px;top:-10px" width="30" height="30" viewBox="-15 -15 30 30">{alfinete(0,0,"#d94f3d")}</svg>
<svg class="pin" style="right:-6px;top:-10px" width="30" height="30" viewBox="-15 -15 30 30">{alfinete(0,0,"#d94f3d")}</svg>
</main>
<div class="fala r"><b>RACCOON</b>Acertar muito nem sempre ajuda. Esse modelo acha alguma falha?</div>
<svg class="racc" viewBox="0 0 300 260">{defs("z")}{raccoon("z", carta=False)}</svg>
<svg class="rosto" viewBox="190 30 110 110">{defs("y")}{raccoon("y", carta=False)}</svg>
<div class="botao r">Verificar</div>
</body></html>'''
open('/tmp/perg.html','w').write(tela())
open('/tmp/perg-cel.html','w').write(tela(390,844,True))

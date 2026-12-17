# Gera os SVGs do perfil. Edite os textos e rode: python gerar.py
from pathlib import Path
from html import escape
BG,CARD,PINK,SOFT,TXT,MUTE='#170d16','#231320','#ff5fa8','#ffb3d4','#fff0f7','#c9a3b8'
SANS="'Segoe UI',Ubuntu,sans-serif"; MONO="Consolas,'DejaVu Sans Mono',monospace"
Path('assets').mkdir(exist_ok=True)

def t(x,y,s,size=15,cor=TXT,font=SANS,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{cor}" {extra}>{escape(s)}</text>'
def box(x,y,w,h,fill=CARD):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{PINK}" stroke-opacity=".35"/>'
def save(nome,h,corpo):
    Path(f'assets/{nome}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 {h}" width="850">{corpo}</svg>',encoding='utf-8')

# cabeçalho com frases que se alternam e janela de código
h=box(1,1,848,258,BG)+t(40,95,'Danielle Ramos',46,TXT,extra='font-weight="700"')
h+=f'<rect x="42" y="113" width="90" height="4" rx="2" fill="{PINK}"/>'+t(40,148,'Graduanda em Ciência da Computação',17,SOFT)
for i,f in enumerate(['Inteligência Artificial e Python','automação de processos com n8n','em busca de estágio em tecnologia']):
    v=['0;0;0']*3; v=';'.join('1' if j==i else '0' for j in range(3))
    h+=f'<g opacity="{int(i==0)}"><animate attributeName="opacity" values="{v}" dur="9s" calcMode="discrete" repeatCount="indefinite"/>{t(40,195,"> "+f,15,PINK,MONO)}</g>'
h+=box(505,45,305,170)
for i,c in enumerate([PINK,SOFT,MUTE]): h+=f'<circle cx="{527+i*18}" cy="66" r="5" fill="{c}"/>'
for i,l in enumerate(['dani = {','  "curso": "Ciência da Comp.",','  "formação": "Técnico em TI",','  "cidade": "São Paulo",','  "busca": "estágio"','}']):
    h+=t(522,98+i*20,l,13,SOFT,MONO,'xml:space="preserve"')
save('header',260,h)

# títulos de seção em estilo terminal
for nome,cmd in [('sobre','whoami'),('stack','cat stack.txt'),('projetos','ls projetos/')]:
    save(f't-{nome}',48,box(1,4,848,40,BG)+t(20,30,'dani@github:~$',15,PINK,MONO)+t(160,30,cmd,15,TXT,MONO))

s=box(1,1,848,208)
for i,(k,v) in enumerate([('Estudo','Ciência da Computação na UNIP, conclusão prevista em 2027'),('Formação','Técnico em Informática pelo UNASP'),('Foco','IA, automação de processos e desenvolvimento em Python'),('Experiência','Jovem Aprendiz Administrativo no NIC.br'),('Cursos','Inteligência Artificial, Prompt Engineering, n8n e APIs (cursando)'),('Idiomas','Português nativo; inglês, espanhol e italiano básicos')]):
    s+=t(30,38+i*30,k,15,PINK,extra='font-weight="700"')+t(150,38+i*30,v)
save('sobre',210,s)

for nome,titulo,l1,l2 in [('queimadas','Ordenador de queimadas','Queimadas em MT, 2023 e 2024.','APS do 4º semestre · Python'),('notebook','IA descomplicada','Guia de estudos sobre IA','feito com NotebookLM.'),('idverde','GreendID','Projeto acadêmico (APS)','do 6º semestre · HTML'),('bloom','BLOOM Personal Automation Studio','Aplicativo desktop em Python para centralizar','ferramentas e automatizar tarefas · n8n e Google')]:
    c=f'<rect x="3" y="1" width="414" height="118" rx="14" fill="{CARD}" stroke="{PINK}" stroke-opacity=".35"/>'+t(20,38,titulo,18,SOFT,extra='font-weight="700"')+t(20,70,l1,13,MUTE)+t(20,92,l2,13,MUTE)
    Path(f'assets/p-{nome}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 120" width="420">{c}</svg>',encoding='utf-8')

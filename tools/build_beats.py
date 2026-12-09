"""Regenera la lista de beats de index.html desde tools/beats.json.
Uso: python3 tools/build_beats.py   (desde la raíz del repo)
beats.json: lista en el orden de "Recientes" (el primero sale arriba). Cada beat:
 {"title","genre","bpm"|null,"key"|null,"slug","coprod"|null,"added":"AAAA-MM-DD"}
El MP3 completo con tag tiene que estar en media/beats/<slug>.mp3.
"""
import json, html, os, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP3="https://buy.stripe.com/cNi9AVcs5aDK8pX6GJ2VG07"; WAV="https://buy.stripe.com/8x214pgIl6nu21zc132VG08"; STM="https://buy.stripe.com/7sY6oJ2Rv7ry0Xv4yB2VG09"
beats=json.load(open(os.path.join(ROOT,'tools','beats.json')))
for b in beats:
    if not os.path.exists(os.path.join(ROOT,'media','beats',b['slug']+'.mp3')): sys.exit('Falta media/beats/%s.mp3'%b['slug'])
genres=[]
for b in beats:
    if b['genre'] not in genres: genres.append(b['genre'])
E=html.escape
filters='<div class="filters" role="group" aria-label="Filtrar por género"><button type="button" class="f on" data-g="*">Todos</button>'+''.join('<button type="button" class="f" data-g="%s">%s</button>'%(E(g),E(g)) for g in genres)+'</div>'
rows=[]
for i,b in enumerate(beats):
    t,g,slug=b['title'],b['genre'],b['slug']
    meta=" · ".join(x for x in [g, "%s BPM"%b['bpm'] if b.get('bpm') else None, b.get('key')] if x)
    if b.get('coprod'): meta+=" · prod. con "+b['coprod']
    rows.append(f'''<li class="beat" data-genre="{E(g)}" data-i="{i}" data-src="media/beats/{slug}.mp3" data-title="{E(t)}">
<button type="button" class="play" aria-label="Escuchar {E(t)}"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path class="i-play" d="M8 5v14l11-7z" fill="currentColor"/><path class="i-pause" d="M7 5h4v14H7zM13 5h4v14h-4z" fill="currentColor"/></svg></button>
<div class="bi"><span class="serif bt">{E(t)}</span><span class="bm">{E(meta)}</span></div>
<div class="buy">
<a class="free" data-slug="{slug}" href="media/beats/{slug}.mp3" download="{E(t)} (con tag) - Andrés Melz.mp3" data-goatcounter-click="beat-free-{slug}">Gratis con tag ↓</a>
<a href="{MP3}?client_reference_id={slug}" data-goatcounter-click="beat-mp3-{slug}">MP3 $35</a>
<a href="{WAV}?client_reference_id={slug}" data-goatcounter-click="beat-wav-{slug}">WAV $75</a>
<a href="{STM}?client_reference_id={slug}" data-goatcounter-click="beat-stems-{slug}">Stems $250</a>
<a class="ex" href="mailto:andres@melzbeats.com?subject=Exclusiva%20-%20{t.replace(' ','%20')}" data-goatcounter-click="beat-excl-{slug}">Exclusiva</a>
</div>
</li>''')
p=os.path.join(ROOT,'index.html'); s=open(p).read()
s=re.sub(r'<!--BEATS:FILTERS-->.*?<!--/BEATS:FILTERS-->','<!--BEATS:FILTERS-->'+filters+'<!--/BEATS:FILTERS-->',s,flags=re.S)
s=re.sub(r'<!--BEATS:ROWS-->.*?<!--/BEATS:ROWS-->',lambda m:'<!--BEATS:ROWS-->\n'+'\n'.join(rows)+'\n<!--/BEATS:ROWS-->',s,flags=re.S)
open(p,'w').write(s); print('OK', len(beats), 'beats,', len(genres), 'géneros')

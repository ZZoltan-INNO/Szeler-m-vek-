import json
B=json.load(open('./cut/meta.json'))['box']
g=lambda p:sorted(k for k in B if k.startswith(p))
ORDER=g('felho')+g('madar')+g('lepke1')+['szar']+['hinta_ko','hinta_body','hinta_armL','hinta_armR','hinta_head']+['level00','level01','bab0','bab1']+g('sziklevel')+[k for k in g('level') if k not in('level00','level01')]+g('inda')+g('huvely')+g('virag')+['katica','haz','lanyka_armR','lanyka_body','lanyka_head','lanyka_armL','korlat','csiga','nev_armL','nev_body','nev_armR','nev_head','lany_armL','lany_body','lany_armR','lany_head','lepke0','fiu_body','fiu_head','kockak','fiu_kocka','fiu_armL','fiu_armR']

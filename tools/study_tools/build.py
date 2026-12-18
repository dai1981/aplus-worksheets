#!/usr/bin/env python3
"""Study tools: text_a.txt, text_b.txt, text_c.txt, text_d.txt, text_e.txt, text_f.txt, text_g.txt, text_h.txt (words of every language) and grades.txt (grade calculator of every country)
-> site/worksheets/inc/tools/{lang}.json and grades.json.  Run again after editing the .txt files."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..','..','site','worksheets','inc','tools');os.makedirs(O,exist_ok=True)
U='start pause reset lap full names spin take ngroups size make copy copied ndice total roll tables practice chart next check right upto count answers fresh print text words chars nosp sents paras read min sec p1 p2 p3 p4 result again know flip cards done timeup error winner name date add subject grade weight avg need goal nextw group'.split()
V='num den exam rows cols shuffle board nocards free grid draw numbers from to erase focus brk longbrk rounds lined graph dots handw music spacing'.split()   # labels of text_c.txt
W='diag rev bpm beats tap length mass temp area volume speed time list mean median mode range howmany smallest largest sd limit sens loud quiet mic qrtext dl'.split()   # labels of text_d.txt
X='red blue green yellow inkhint score best wait tapnow toosoon avgt typehint cpm wpm accuracy mistakes whattime hours minutes level lv1 lv2 lv3 lv4 lv5 count2 digits speed answer pen eraser clear undo save'.split()   # labels of text_e.txt
Y='wcountry wfind world af am as eu oc skip streak anum amass grp prd cat c_am c_ae c_tm c_pt c_md c_nm c_ha c_ng c_la c_ac findel explore easy medium hard newp hint notes make24 solution newgame won over funcs resetv deg rad'.split()   # labels of text_f.txt
L={};c=None
Q='bigger anglehint off whereis tapp watch yourturn exact near secret'.split()   # labels of text_h.txt
Z='moves disks pairs toobig toosmall guessn tries'.split()   # labels of text_g.txt (after the heading and the line under it)
GAMES='world-map-quiz math-sprint sudoku memory-game 24-game 2048-game periodic-table times-tables-practice fraction-compare number-line-game coordinate-game angle-estimate flash-mental-math tower-of-hanoi sliding-puzzle code-breaker pattern-memory number-guess clock-practice typing-test stroop-test reaction-time-test'.split()   # shown as Learning games, above the study tools
for f in('text_a.txt','text_b.txt','text_c.txt','text_d.txt','text_e.txt','text_f.txt','text_g.txt','text_h.txt'):
  for l in open(os.path.join(H,f),encoding='utf8'):
    l=l.rstrip('\n')
    if not l:continue
    if l[0]=='@':c=L.setdefault(l[1:],{'tools':{}});continue
    k,*v=l.split('|')
    if k=='u':
      v=v[0].split(';');assert len(v)==len(U)==60,(c,len(v));c['u']=dict(zip(U,v))
      for p in('p1','p2','p3','p4'):assert '{a}' in c['u'][p] and '{b}' in c['u'][p]
    elif k=='v':v=v[0].split(';');assert len(v)==len(V),c;c['u'].update(zip(V,v))
    elif k=='w':v=v[0].split(';');assert len(v)==len(W),c;c['u'].update(zip(W,v))
    elif k=='x':v=v[0].split(';');assert len(v)==len(X),c;c['u'].update(zip(X,v))
    elif k=='y':v=v[0].split(';');assert len(v)==len(Y),c;c['u'].update(zip(Y,v))
    elif k=='q':assert len(v)==len(Q),c;c['u'].update(zip(Q,v))
    elif k=='z':assert len(v)==len(Z)+2,c;c['gbtn']=v[0];c['gsub']=v[-1];c['u'].update(zip(Z,v[1:-1]))
    elif k=='i':c.update(zip(('title','h1','desc','btn','ph','none','other','how'),v))
    else:
      assert len(v)==10,(k,len(v));c['tools'][k]=dict(n=v[0],t=v[1],d=v[2],s=v[3:6],q=[v[6:8],v[8:10]])
ALL={'en':'All','de':'Alle','fr':'Tout','it':'Tutto','es':'Todo','pt':'Tudo','nl':'Alles','pl':'Wszystko','sv':'Alla','nb':'Alle','da':'Alle','tr':'Tümü','id':'Semua','vi':'Tất cả','th':'ทั้งหมด','ko':'전체','zh-cn':'全部','zh-tw':'全部'}   # button of the search bar that opens the whole list
OWN={'zh-cn':'自己的词','zh-tw':'自己的單字','vi':'Từ của bạn','ko':'단어','tr':'Kelimeler'}   # bingo: own words (other languages use the label "words")
for k in L:L[k]['u']['own']=OWN.get(k,L[k]['u']['words'])
KEEP={'en':['Save','Saved'],'de':['Speichern','Gespeichert'],'fr':['Enregistrer','Enregistré'],'it':['Salva','Salvato'],'es':['Guardar','Guardado'],'pt':['Salvar','Salvo'],'nl':['Opslaan','Opgeslagen'],'pl':['Zapisz','Zapisano'],'sv':['Spara','Sparat'],'nb':['Lagre','Lagret'],'da':['Gem','Gemt'],'tr':['Kaydet','Kaydedildi'],'id':['Simpan','Tersimpan'],'vi':['Lưu','Đã lưu'],'th':['บันทึก','บันทึกแล้ว'],'ko':['저장','저장됨'],'zh-cn':['保存','已保存'],'zh-tw':['儲存','已儲存']}   # Save button under the lists (kept on this device)
NEWT={'en':'New text','de':'Neuer Text','fr':'Nouveau texte','it':'Nuovo testo','es':'Nuevo texto','pt':'Novo texto','nl':'Nieuwe tekst','pl':'Nowy tekst','sv':'Ny text','nb':'Ny tekst','da':'Ny tekst','tr':'Yeni metin','id':'Teks baru','vi':'Đoạn mới','th':'ข้อความใหม่','ko':'새 글','zh-cn':'换一段','zh-tw':'換一段'}
for k in L:L[k]['u']['keep'],L[k]['u']['kept']=KEEP[k];L[k]['u']['newtext']=NEWT[k]
CLOSE={'en':'Close','de':'Schließen','fr':'Fermer','it':'Chiudi','es':'Cerrar','pt':'Fechar','nl':'Sluiten','pl':'Zamknij','sv':'Stäng','nb':'Lukk','da':'Luk','tr':'Kapat','id':'Tutup','vi':'Đóng','th':'ปิด','ko':'닫기','zh-cn':'关闭','zh-tw':'關閉'}
for k in L:L[k]['all']=ALL[k];L[k]['close']=CLOSE[k]
RK={'en':['World','Top %s','No. %a of %b','Country','Ranking','Your best'],
'de':['Welt','Top %s','Platz %a von %b','Land','Rangliste','Dein Bestwert'],
'fr':['Monde','Top %s','%ae sur %b','Pays','Classement','Ton record'],
'it':['Mondo','Top %s','%a° su %b','Paese','Classifica','Il tuo record'],
'es':['Mundo','Top %s','Puesto %a de %b','País','Clasificación','Tu récord'],
'pt':['Mundo','Top %s','%aº de %b','País','Ranking','Seu recorde'],
'nl':['Wereld','Top %s','Plaats %a van %b','Land','Ranglijst','Jouw record'],
'pl':['Świat','Top %s','Miejsce %a z %b','Kraj','Ranking','Twój rekord'],
'sv':['Världen','Topp %s','Plats %a av %b','Land','Topplista','Ditt rekord'],
'nb':['Verden','Topp %s','Plass %a av %b','Land','Rangering','Din rekord'],
'da':['Verden','Top %s','Plads %a af %b','Land','Rangliste','Din rekord'],
'tr':['Dünya','İlk %s','%b kişi içinde %a.','Ülke','Sıralama','En iyi skorun'],
'id':['Dunia','%s teratas','Peringkat %a dari %b','Negara','Peringkat','Rekormu'],
'vi':['Thế giới','Top %s','Hạng %a / %b','Quốc gia','Bảng xếp hạng','Kỷ lục của bạn'],
'th':['ทั่วโลก','ท็อป %s','อันดับ %a จาก %b','ประเทศ','อันดับ','สถิติของคุณ'],
'ko':['세계','상위 %s','%b명 중 %a위','국가','순위','내 최고 기록'],
'zh-cn':['全世界','前 %s','%b 人中第 %a 名','国家/地区','排名','你的最佳成绩'],
'zh-tw':['全世界','前 %s','%b 人中第 %a 名','國家/地區','排名','你的最佳成績']}   # ranking of the games (rk_world rk_top rk_no rk_cty rk_t rk_best)
for k in L:L[k]['u'].update(zip(['rk_world','rk_top','rk_no','rk_cty','rk_t','rk_best'],RK[k]))
S=list(L['en']['tools'])
assert set(GAMES)<=set(S)
for k in L:L[k]['games']=GAMES
for k,v in L.items():
  assert list(v['tools'])==S,k
  json.dump(v,open(os.path.join(O,k+'.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
av=lambda mn,mx,st,ps,low=0,w=1,**k:dict(type='avg',min=mn,max=mx,step=st,**({'pass':ps} if ps is not None else {}),low=low,w=w,**k)
US=[['A+',4],['A',4],['A−',3.7],['B+',3.3],['B',3],['B−',2.7],['C+',2.3],['C',2],['C−',1.7],['D+',1.3],['D',1],['D−',.7],['F',0]]
M={
'us':[dict(type='letters',tab='GPA',map=US,max=4,w=1,wl='Credits',extra=[['Regular',0],['Honors',.5],['AP / IB',1]],el='Level',def_=[1,4,2,3,0],bands=[]),av(0,100,1,None,w=20,tab='Final grade',rows=['Homework','Quizzes','Tests'],def_=[92,85,81],gl='Grade (%)',goal=90,nw=25)],
'uk':[dict(type='sum',tab='UCAS points',groups=[['A level',[['A*',56],['A',48],['B',40],['C',32],['D',24],['E',16]]],['AS level',[['A',20],['B',16],['C',12],['D',10],['E',6]]],['EPQ',[['A*',28],['A',24],['B',20],['C',16],['D',12],['E',8]]]],def_=['0.1','0.1','0.2'],unit='points'),av(0,100,1,None,w=1,tab='Weighted average',rows=['Coursework','Mock exam'],def_=[68,61],gl='Mark (%)',goal=70,nw=2)],
'au':[av(0,100,1,50,w=20,def_=[74,68,81],gl='Mark (%)',goal=75,nw=40)],
'ca-on':[av(0,100,1,50,w=35,def_=[78,72],gl='Mark (%)',goal=80,nw=30)],
'sg':[dict(type='bands',n=4,fixed=1,low=1,bands=[[90,1],[85,2],[80,3],[75,4],[65,5],[45,6],[20,7],[0,8]],lab='AL',def_=[82,87,91,84],max=32,unit='',gl='Mark',tot='PSLE score')],
'ph':[av(1,5,.25,3,low=1,w=3,def_=[1.75,2,1.5,1.25],wl='Units',goal=1.75,nw=3)],
'za':[dict(type='bands',n=6,bands=[[80,7],[70,6],[60,5],[50,4],[40,3],[30,2],[0,1]],lab='Level',def_=[68,72,61,58,66,74],max=42,unit='',gl='Mark (%)',tot='APS')],
'in':[dict(type='marks',def_=[[82,100],[91,100],[78,100],[74,100],[85,100]],best=5,gl='Marks',wl='Maximum',bl='Count only the best five subjects',tot='Percentage')],
'ie':[dict(type='sum',best=6,groups=[['Higher',[['H1',100],['H2',88],['H3',77],['H4',66],['H5',56],['H6',46],['H7',37],['H8',0]]],['Ordinary',[['O1',56],['O2',46],['O3',37],['O4',28],['O5',20],['O6',12],['O7',0],['O8',0]]]],def_=['0.3','0.2','0.3','0.4','0.1','0.2','1.0'],bonus=[25,'Higher Maths bonus (H6 or above)',46],unit='points',tot='CAO points',max=625)],
'nz':[dict(type='ncea',def_=[[4,8,6],[10,4,0],[8,4,0],[6,6,0]],cols=['Achieved','Merit','Excellence'])],
'my':[av(0,100,1,None,def_=[70,78,64,72,81],gl='Mark',goal=75,nw=1)],
'ng':[dict(type='letters',map=[['A',5],['B',4],['C',3],['D',2],['E',1],['F',0]],max=5,w=3,wl='Units',def_=[0,1,1,2],bands=[[4.5,'First Class'],[3.5,'Second Class Upper'],[2.4,'Second Class Lower'],[1.5,'Third Class']])],
'de':[av(1,6,.1,4.4,low=1,def_=[2.3,3,2],w=1,ws=[2,2,1],goal=2.3,nw=2,bands=[[1.5,'sehr gut'],[2.5,'gut'],[3.5,'befriedigend'],[4.5,'ausreichend'],[5.5,'mangelhaft'],[6,'ungenügend']])],
'at':[av(1,5,1,4,low=1,def_=[2,3,2],goal=2,nw=1)],
'ch':[av(1,6,.1,4,def_=[4.5,5,5.5],ws=[1,1,.5],goal=5,nw=1)],
'fr':[av(0,20,.5,10,def_=[12,15,11,14.5],ws=[4,4,3,3],goal=14,nw=3,bands=[[16,'mention très bien'],[14,'mention bien'],[12,'mention assez bien']])],
'be-fr':[av(0,20,.5,10,def_=[12,14,11],goal=13,nw=1,mult=[5,'%'])],
'be-vl':[av(0,100,1,50,def_=[68,74,80],gl='Punten (%)',goal=70,nw=2)],
'nl':[av(1,10,.1,5.5,def_=[6.2,5.1,7],ws=[1,2,1],goal=6.5,nw=2)],
'it':[av(1,10,.25,6,def_=[7,6.5,8],goal=7.5,nw=1)],
'es':[av(0,10,.1,5,def_=[6.5,7.8,5.9],goal=7,nw=1,wl='Peso',bands=[[9,'sobresaliente'],[7,'notable'],[6,'bien'],[5,'suficiente'],[0,'insuficiente']])],
'mx':[av(5,10,.1,6,def_=[8.5,9,7.2],ws=[30,30,40],gl='Calificación',goal=8.5,nw=40)],
'ar':[av(1,10,.5,6,def_=[7,8,6],goal=7,nw=1)],
'br':[av(0,10,.1,6,def_=[6.5,5,7],goal=6,nw=1)],
'pl':[av(1,6,.25,2,def_=[4,5,3.5],ws=[3,2,1],goal=4.75,nw=3)],
'se':[dict(type='merit',map=[['A',20],['B',17.5],['C',15],['D',12.5],['E',10],['F',0]],def_=[2,3,2,1,2,2,1,2,3,3,3,2,3,2,2,3],lang='Moderna språk (språkval)',no='Läser inte',best=16,max=340)],
'no':[av(1,6,1,2,def_=[4,3,5,4,4],goal=4.2,nw=1,mult=[10,'grunnskolepoeng'])],
'dk':[av(-3,12,1,2,def_=[7,10,4,7],vals=[12,10,7,4,2,0,-3],names=['12','10','7','4','02','00','−3'],goal=7,nw=1)],
'tr':[av(0,100,1,50,def_=[78,71,82,88,74],ws=[6,6,4,3,4],wl='Ders saati',gl='Puan',goal=78,nw=2,bands=[[85,'Takdir aralığı'],[70,'Teşekkür aralığı']])],
'kr':[av(1,5,1,None,low=1,w=4,tab='5등급제',def_=[2,2,1,3,2],goal=1.9,nw=4),av(1,9,1,None,low=1,w=4,tab='9등급제',def_=[3,2,2,4,3],goal=2.5,nw=4)],
'cn':[av(0,100,.5,60,def_=[86,92,79],goal=88,nw=1)],
'tw':[av(0,100,1,60,def_=[82,75,88,79,84],ws=[5,4,3,3,3],goal=82,nw=4)],
'vn':[av(0,10,.1,5,def_=[8,7,7.5,8],ws=[1,1,2,3],goal=8,nw=3)],
'th':[av(0,4,.5,1,def_=[3,2.5,3.5,3],ws=[1.5,1.5,1.5,1],goal=3.1,nw=1.5)],
'id':[av(0,100,1,75,def_=[84,76,80,82,88],goal=83,nw=1)],
}
G={}
for l in open(os.path.join(H,'grades.txt'),encoding='utf8'):
  v=l.rstrip('\n').split('|')
  m=json.loads(json.dumps(M[v[0]]).replace('"def_"','"def"'))
  G[v[0]]=dict(n=v[1],t=v[2],d=v[3],p=v[4],q=[v[5:7],v[7:9]],rows=v[9].split(','),modes=m)
assert set(G)==set(M),set(G)^set(M)
for k,g in G.items():
  for m in g['modes']:
    n=len(m.get('rows',g['rows']));assert len(m['def'])==n,(k,n,len(m['def']))
json.dump(G,open(os.path.join(O,'grades.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(L),'languages',len(S),'tools',len(G),'grade calculators')

#!/usr/bin/env python3
"""Put the search bar and the study tools on the top pages (site/top/index.html, site/top/{us,de,es-mx,…}/index.html).
Run it after build_top.py / build_cc.py / patch_en.py and the copy to site/top/. Safe to run again (it replaces its own blocks).
Words: site/worksheets/inc/tools/*.json (made by tools/study_tools/build.py). Icons: site/worksheets/inc/tools.php."""
import glob, html, json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
W = os.path.join(R, 'site', 'worksheets'); TOP = os.path.join(R, 'site', 'top')
LANG = {'': 'en', 'us': 'en', 'uk': 'en', 'au': 'en', 'ca': 'en', 'sg': 'en', 'es-es': 'es', 'es-mx': 'es', 'es-ar': 'es', 'zh': 'zh-cn', 'tw': 'zh-tw', 'ja': 'ja'}
h = lambda s: html.escape(str(s), quote=True)
src = open(os.path.join(W, 'inc', 'tools.php'), encoding='utf8').read()
DEF = lambda k: re.search(r"define\('%s', '([^']*)'" % k, src)[1]
VER = DEF('TOOLS_VER')
LIVE = [x for x in DEF('TOOLS_LIVE_LANG').split(',') if x]      # empty = every page
LIVE_CC = [x for x in DEF('TOOLS_LIVE_CC').split(',') if x]
ICON = {k: re.sub(r'(\.\d*?[1-9])0+(?=\D)', r'\1', v) for k, v in re.findall(r"^        '([a-z0-9-]+)' => '(<.*)',$", src, re.M)}
ALIAS = {'us-tx': 'us', 'ca-bc': 'ca-on', 'ca-ab': 'ca-on'}
J = lambda n: json.load(open(os.path.join(W, 'inc', 'tools', n + '.json'), encoding='utf8'))
G = J('grades')
NAME = {c['code']: c['name'] for c in json.load(open(os.path.join(R, 'content', 'catalog.json'), encoding='utf8'))['countries']}
def icon(s):
    return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + ICON[s] + '</svg>'
def put(s, name, block, before):
    s = re.sub(r'<!-- %s -->.*?<!-- /%s -->\n?' % (name, name), '', s, flags=re.S)
    assert s.count(before) == 1, (name, before, s.count(before))
    return s.replace(before, '<!-- %s -->%s<!-- /%s -->\n%s' % (name, block, name, before))
H1 = {'en': 'Free learning<br><em>for everyone.</em>', 'da': 'Gratis læring<br><em>for alle.</em>', 'de': 'Kostenlos lernen<br><em>für alle.</em>',
      'es': 'Aprende gratis,<br><em>para todos.</em>', 'fr': 'Apprendre gratuitement,<br><em>pour tous.</em>', 'id': 'Belajar gratis<br><em>untuk semua.</em>',
      'it': 'Imparare gratis,<br><em>per tutti.</em>', 'ja': '無料で学べる、<br><em>すべての人に。</em>', 'ko': '모두를 위한<br><em>무료 학습.</em>',
      'nb': 'Gratis læring<br><em>for alle.</em>', 'nl': 'Gratis leren<br><em>voor iedereen.</em>', 'pl': 'Darmowa nauka<br><em>dla każdego.</em>',
      'pt': 'Aprenda de graça,<br><em>para todos.</em>', 'sv': 'Gratis lärande<br><em>för alla.</em>', 'th': 'เรียนฟรี<br><em>สำหรับทุกคน</em>',
      'tr': 'Ücretsiz öğrenme<br><em>herkes için.</em>', 'zh-tw': '免費學習，<br><em>人人都能學。</em>', 'zh-cn': '免费学习，<br><em>人人都能学。</em>',
      'vi': 'Học miễn phí<br><em>cho mọi người.</em>'}   # headline of every top page (Free learning for everyone)
STUDY = {'en': ('Online study room', 'Study together with people around the world · Free'), 'ja': ('オンライン自習室', '世界中の仲間といっしょに勉強 · 無料'),
         'zh': ('在线自习室', '和世界各地的伙伴一起学习 · 免费'), 'tw': ('線上自習室', '和世界各地的夥伴一起讀書 · 免費'),
         'ko': ('온라인 스터디룸', '전 세계 친구들과 함께 공부 · 무료'), 'vi': ('Phòng tự học online', 'Học cùng bạn bè khắp thế giới · Miễn phí'),
         'id': ('Ruang belajar online', 'Belajar bareng teman dari seluruh dunia · Gratis')}   # button to /studyroom/ (study room for apu2.com)
n = 0
for p in sorted([os.path.join(TOP, 'index.html')] + glob.glob(os.path.join(TOP, '*', 'index.html'))):
    d = os.path.relpath(os.path.dirname(p), TOP); d = '' if d == '.' else d
    if d == 'company': continue
    code = LANG.get(d, d); s = open(p, encoding='utf8', newline='').read()
    s0 = s
    if '<div class="hero">' not in s: continue           # not a top page (e.g. /studyroom/)
    hk = code or 'ja'; hero0 = s.index('<div class="hero">')
    t1 = re.sub(r'(?<=[、，])<br>', '', H1[hk]).replace('<br>', ' ')                      # one line on every screen: font size from the text length
    w = sum(1.0 if ord(ch) > 0x2e80 else 0.27 if ch == ' ' else 0.55 for ch in re.sub(r'<[^>]+>', '', t1))
    s = s[:hero0] + re.sub(r'<h1[^>]*>.*?</h1>', '<h1 class="h1-one" style="--hw:%.1f">%s</h1>' % (w, t1), s[hero0:], count=1, flags=re.S)
    for b in ('ap-css', 'ap-find', 'ap-btn', 'ap-tools'): s = re.sub(r'<!-- %s -->.*?<!-- /%s -->\n?' % (b, b), '', s, flags=re.S)
    if LIVE and code not in LIVE:                         # not live here yet: leave the page without our blocks
        if s != s0: open(p, 'w', encoding='utf8', newline='').write(s)
        continue
    cc = []
    for c in re.findall(r'/worksheets/([a-z]{2}(?:-[a-z]{2})?)/', s):
        if c not in cc: cc.append(c)
    if d == '': cc = []                                   # the international page links to every country: search its links only
    X = J(code) if code else {'ph': '教科をさがす（例：数学、英検）', 'none': '見つかりませんでした。短いことばで試してください。', 'all': '一覧', 'close': '閉じる', 'btn': '便利ツール'}
    find = ('<div class="apf" data-cc="%s" data-none="%s"><div class="apf-r"><label><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M15.5 15.5L21 21" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
            '<input type="search" placeholder="%s" aria-label="%s" autocomplete="off" autocapitalize="none" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="apf-l" enterkeyhint="search"></label>'
            '<button type="button" class="apf-x" aria-label="×" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button><button type="button" class="apf-a" aria-controls="apf-l" data-close="%s">%s</button></div><div class="apf-p" hidden><div id="apf-l" class="apf-l" role="listbox"></div><button type="button" class="apf-c"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg>%s</button></div></div>'
            % (h(','.join(cc[:4])), h(X['none']), h(X['ph']), h(X['ph']), h(X['close']), h(X['all']), h(X['close'])))
    g0 = [g for g in (ALIAS.get(c, c) for c in cc[:1]) if g in G and (not LIVE_CC or g in LIVE_CC)]
    names = ([G[g]['n'] for g in g0] + [t['n'] for t in X['tools'].values()])[:3] if code else ['タイマー', '計算', 'プリント作成']
    gbtn = ('<a class="apf-t" href="#games"><span class="apf-ti">%s</span><span class="apf-tt"><b>%s</b><span>%s</span></span><svg class="apf-d" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></a>'
             % (icon('games'), h(X['gbtn']), h(' · '.join(X['tools'][g]['n'] for g in X['games'][:3])))) if code else ''
    names = [n for n in names if n not in [X['tools'][g]['n'] for g in X.get('games', [])]] or names
    if code: names = ([G[g]['n'] for g in g0] + [t['n'] for k, t in X['tools'].items() if k not in X['games'] and k not in X.get('money', [])])[:3]
    MG = [g for g in (X.get('mgroups') or []) if {'ja': 'jp', 'ca': 'ca-on', 'es': '', 'es-es': 'es', 'es-mx': 'mx', 'es-ar': 'ar', 'pt': 'br', 'ko': 'kr', 'zh': 'cn', 'vi': 'vn'}.get(d, d) in g['cc']] if code else []
    mon = MG[0] if MG else None                            # money tools made for this country (text_money.txt mg lines)
    mbtn = ('<a class="apf-t apf-m" href="#money"><span class="apf-ti">%s</span><span class="apf-tt"><b>%s</b><span>%s</span></span><svg class="apf-d" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></a>'
             % (icon({'jpy': 'money', 'gbp': 'money-gbp', 'eur': 'money-eur', 'brl': 'money-brl', 'pln': 'money-coin', 'try': 'money-coin', 'krw': 'money-coin', 'twd': 'money-coin', 'cny': 'money-coin', 'idr': 'money-coin', 'vnd': 'money-coin', 'thb': 'money-coin'}.get(mon['cur'], 'money-usd')), h(X['mbtn']), h(mon['sub']))) if mon else ''
    btn = ('<a class="apf-t" href="#tools"><span class="apf-ti">%s</span><span class="apf-tt"><b>%s</b><span>%s</span></span><svg class="apf-d" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></a>'
             % (icon('tools'), h(X['btn']), h(' · '.join(names))))
    # 自習室（apu2.com/studyroom/。対応している言語のトップだけ）
    sl = {'': 'en', 'us': 'en', 'uk': 'en', 'au': 'en', 'ca': 'en', 'sg': 'en', 'ja': 'ja', 'zh': 'zh', 'tw': 'tw', 'ko': 'ko', 'vi': 'vi', 'id': 'id'}.get(d)
    sbtn = ('<a class="apf-t" href="/studyroom/?hl=%s"><span class="apf-ti" style="background:#f08c00">%s</span><span class="apf-tt"><b>%s</b><span>%s</span></span><svg class="apf-d" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></a>'
            % ((sl,) + ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/><path d="M16.5 11a2.5 2.5 0 1 0 0-5"/><path d="M2.5 20c0-3.3 2.5-5.5 5.5-5.5s5.5 2.2 5.5 5.5"/><path d="M15.5 14.6c3 .2 6 1.9 6 5.4"/></svg>',) + STUDY[sl])) if sl else ''
    s = put(s, 'ap-css', '<link rel="stylesheet" href="/worksheets/assets/find.css?v=%s">' % VER, '</head>')
    s = re.sub(r'<!-- ap-find -->.*?<!-- /ap-find -->\n?', '', s, flags=re.S)
    hero = s.index('<div class="hero">'); pos = s.find('<div class="pick', hero)
    if pos < 0: pos = s.index('</h1>', hero) + 5
    s = s[:pos] + '<!-- ap-find -->' + find + '<!-- /ap-find -->\n' + s[pos:]
    k = s.find('<div class="pick', hero)                # button to the tools: under the (first) group of subjects
    if code and k > 0:
        k2 = s.find('<p class="pk-h">', s.index('</a>', k)); end = s.index('<main', k)
        if not 0 < k2 < end: k2 = s.index('</div>', k)
        s = s[:k2] + '<!-- ap-btn -->' + gbtn + btn + mbtn + sbtn + '<!-- /ap-btn -->' + s[k2:]
    elif code:                                            # no subject buttons in the hero (Japanese top): under the search bar
        k2 = s.index('<!-- /ap-find -->\n') + len('<!-- /ap-find -->\n')
        s = s[:k2] + '<!-- ap-btn --><div class="apf-bw">' + gbtn + btn + mbtn + sbtn + '</div><!-- /ap-btn -->' + s[k2:]
    js = '<script src="/worksheets/assets/find.js?v=%s" defer></script>' % VER
    if code:
        cards, seen = [], []
        for c in cc:
            g = ALIAS.get(c, c)
            if g in G and g not in seen and (not LIVE_CC or g in LIVE_CC): seen.append(g)
        for g in seen: cards.append(('/worksheets/%s/grade-calculator/' % g, 'grade-calculator', G[g]['n'], g if len(seen) > 1 else ''))
        for k, t in X['tools'].items():
            if k not in X['games'] and k not in X.get('money', []): cards.append(('/worksheets/tools/%s/%s/' % (code, k), k, t['n'], ''))
        games = '<section class="apt-s oth" id="games" data-more="%s" data-less="%s"><h2><a href="/worksheets/tools/%s/#games">%s</a></h2><ul class="apt">' % (h(X['more_g']), h(X['less']), code, h(X['gbtn']))
        games += ''.join('<li><a href="/worksheets/tools/%s/%s/">%s<b>%s</b></a></li>' % (code, g, icon(g), h(X['tools'][g]['n'])) for g in X['games']) + '</ul></section>'
        block = '<section class="apt-s oth" id="tools" data-more="%s" data-less="%s"><h2><a href="/worksheets/tools/%s/">%s</a></h2><ul class="apt">' % (h(X['more_t']), h(X['less']), code, h(X['btn']))
        block += ''.join('<li><a href="%s">%s<b>%s</b>%s</a></li>' % (u, icon(i), h(t), '<i><img src="/worksheets/assets/flags/%s.svg" width="20" height="15" alt="" loading="lazy">%s</i>' % (f, h(NAME[f])) if f else '') for u, i, t, f in cards)
        money = ''
        if mon:
            money = '<section class="apt-s oth" id="money" data-more="%s" data-less="%s"><h2><a href="/worksheets/tools/%s/#money">%s</a></h2><ul class="apt">' % (h(X['more_m']), h(X['less']), code, h(X['mbtn']))
            money += ''.join('<li><a href="/worksheets/tools/%s/%s/%s">%s<b>%s</b></a></li>' % (code, g, '?c=' + mon['cur'] if mon['cur'] != X['mgroups'][0]['cur'] else '', icon(g), h(X['tools'][g]['n'])) for g in mon['tools']) + '</ul></section>'
        s = put(s, 'ap-tools', games + block + '</ul></section>' + money + js, '<div class="feats">')
    else:
        s = put(s, 'ap-tools', '<section class="apt-s oth" id="tools"><h2>便利ツール</h2><div class="sgrid"><a class="scard" href="https://www.eigo-duke.com/teach/toolindex.html"><b>便利ツール一覧</b><span>タイマー・計算・プリント作成など（英語漬け.com）</span></a></div></section>' + js, '<div class="feats">')
    open(p, 'w', encoding='utf8', newline='').write(s); n += 1
print(n, 'pages')

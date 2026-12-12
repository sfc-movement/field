#!/usr/bin/env python3
"""SFC 영역운동 홈페이지 생성기.

데이터:  _data/site.json      선언문, 18개 영역
         _data/areas.json     네 영역(색, 로고, 소개, 영역장 인사)
         _data/posts/*.json   게시물(스케치·홍보). 이슈 승인 시 publish.py가 만든다.
결과물:  index.html, <영역>/index.html, <영역>/<게시물>/index.html

실행:    python3 .github/scripts/build.py   (저장소 루트에서)
"""
import datetime as dt
import glob
import hashlib
import html
import json
import os
SFC_LOGO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfc-logo.svg"), encoding="utf-8").read().strip()

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
IG = "https://www.instagram.com/{}/"
KST = dt.timezone(dt.timedelta(hours=9))
esc = html.escape


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


SITE = load("_data/site.json")
AREAS = load("_data/areas.json")
POSTS = sorted((load(os.path.relpath(p, ROOT)) for p in glob.glob(os.path.join(ROOT, "_data/posts/*.json"))),
               key=lambda p: (p["date"], p.get("issue", 0)), reverse=True)
CSS_V = hashlib.md5(open(os.path.join(ROOT, "assets/field.css"), "rb").read()).hexdigest()[:8]
FB_V = hashlib.md5(open(os.path.join(ROOT, "assets/feedback.js"), "rb").read()).hexdigest()[:8]
TODAY = dt.datetime.now(KST).date().isoformat()


def area_of(slug):
    return next(a for a in AREAS if a["slug"] == slug)


def date_label(d):
    y, m, day = d.split("-")
    return f"{int(y)}년 {int(m)}월 {int(day)}일"


def is_upcoming(p):
    return p["kind"] == "홍보" and p["date"] >= TODAY


SHAPES = """  <div class="hero-shapes" aria-hidden="true">
    <svg class="heart" viewBox="0 0 100 92"><path fill="#5f6db8" d="M50 90 C20 66 0 50 0 27 C0 11 12 0 27 0 C37 0 45 6 50 14 C55 6 63 0 73 0 C88 0 100 11 100 27 C100 50 80 66 50 90Z"/></svg>
    <svg class="circle" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="#17269b"/></svg>
  </div>"""

IG_ICON = ('<svg class="ig" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" '
           'stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/>'
           '<circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>')


def ig_link(handle, cls="ig-link"):
    return f'<a class="{cls}" href="{IG.format(handle)}" rel="noopener">{IG_ICON}@{esc(handle)}</a>'


# ───────────────────────── 상단 메뉴 (대학청년사역부 홈페이지와 같은 방식) ─────────────────────────
ALL_FIELDS = ["영역일반", "언론", "통일", "농촌", "웹/IT", "바른교회", "자연과학", "공학", "선교",
              "미디어", "사회변혁", "노동", "구제와봉사", "교육", "의료", "직장", "예술", "환경"]


def topnav(root):
    live = {a["name"]: a for a in AREAS}
    fields = []
    for n in ALL_FIELDS:
        a = live.get(n)
        lab = n if n.endswith("일반") else n + "영역"
        if a:
            fields.append(f'<li><a class="on" href="{root}{a["slug"]}/" style="--c:{a.get("color", "#323c81")}"><i aria-hidden="true"></i>{esc(lab)}</a></li>')
        else:
            fields.append(f'<li><a class="soon" href="#" data-soon="{esc(lab)}">{esc(lab)}</a></li>')
    fields = "".join(fields)
    res = "".join(f'<li><a href="{root}about/{p}/">{esc(l)}</a></li>' for _, p, l in CATS)
    burger = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
              'stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>')
    return f"""<header class="topbar" id="topbar">
  <div class="topbar-in">
    <a class="tb-brand" href="{root}" aria-label="SFC 영역운동 홈"><span class="tb-logo" aria-hidden="true">{SFC_LOGO}</span><span class="tb-brand-t"><b>영역운동</b><small>SFC 영역협의체</small></span></a>
    <nav class="tb-nav" aria-label="주 메뉴">
      <ul class="tb-gnb">
        <li data-k="what"><a class="tb-t" href="{root}what/">영역운동이란?</a></li>
        <li data-k="res" class="has-sub"><button type="button" class="tb-t" aria-expanded="false">영역운동자료</button>
          <ul class="tb-sub"><li><a href="{root}about/">전체</a></li>{res}</ul></li>
        <li data-k="news" class="has-sub"><button type="button" class="tb-t" aria-expanded="false">모임안내/사역스케치</button>
          <ul class="tb-sub"><li><a href="{root}meetings/">모임안내</a></li><li><a href="{root}sketches/">사역스케치</a></li></ul></li>
        <li data-k="fields" class="has-sub"><button type="button" class="tb-t" aria-expanded="false">영역협의체</button>
          <div class="tb-sub tb-fields"><a class="tb-home" href="{root}">영역협의체 홈</a><ul>{fields}</ul>
          <p class="tb-note">진하게 보이는 네 영역은 영역장이 세워진 영역이에요</p></div></li>
      </ul>
    </nav>
    <button type="button" class="tb-burger" aria-label="메뉴 열기" aria-expanded="false" aria-controls="tb-drawer">{burger}</button>
  </div>
  <nav class="tb-drawer" id="tb-drawer" aria-label="전체 메뉴">
    <a class="tb-d-link" href="{root}what/">영역운동이란?</a>
    <details><summary>영역운동자료</summary><ul><li><a href="{root}about/">전체</a></li>{res}</ul></details>
    <details><summary>모임안내/사역스케치</summary><ul><li><a href="{root}meetings/">모임안내</a></li><li><a href="{root}sketches/">사역스케치</a></li></ul></details>
    <details><summary>영역협의체</summary><a class="tb-home" href="{root}">영역협의체 홈</a><ul class="tb-fields-m">{fields}</ul></details>
  </nav>
</header>
"""


NAV_JS = """<script>
{
  const bar = document.getElementById('topbar'); if (bar) {
    const items = [...bar.querySelectorAll('.tb-gnb > li')];
    const path = location.pathname;
    const cur = /\\/what\\//.test(path) ? 'what' : /\\/about\\//.test(path) ? 'res' :
                /\\/(meetings|sketches)\\//.test(path) ? 'news' : /\\/guide\\//.test(path) ? '' : 'fields';
    items.forEach(li => { if (li.dataset.k === cur) li.classList.add('cur'); });
    // 강조 바: 누른 메뉴 아래로 미끄러지듯 이동하고, 그 메뉴의 하위메뉴를 고정해서 열어 둔다
    const gnb = bar.querySelector('.tb-gnb');
    const ink = document.createElement('li'); ink.className = 'tb-ink'; ink.setAttribute('aria-hidden', 'true'); gnb.append(ink);
    let sel = null;
    const place = () => {
      items.forEach(x => x.classList.toggle('sel', x === sel));
      gnb.classList.toggle('picking', !!sel);
      if (!sel) { ink.style.opacity = 0; return; }
      if (!ink.style.width) { ink.style.transition = 'none'; requestAnimationFrame(() => ink.style.transition = ''); }
      ink.style.left = sel.offsetLeft + 'px'; ink.style.width = sel.offsetWidth + 'px'; ink.style.opacity = 1;
    };
    const shut = li => { li.classList.remove('open'); const b = li.querySelector('button'); if (b) b.setAttribute('aria-expanded', 'false'); };
    const close = except => { items.forEach(li => { if (li !== except) shut(li); }); if (!except) { sel = null; place(); } };
    items.filter(li => li.classList.contains('has-sub')).forEach(li => {
      const b = li.querySelector('button'); let t;
      const open = () => { clearTimeout(t); items.forEach(x => { if (x !== li && x !== sel) shut(x); }); li.classList.add('open'); b.setAttribute('aria-expanded', 'true'); };
      if (matchMedia('(hover: hover)').matches) {
        li.addEventListener('mouseenter', () => { if (!sel || sel === li) open(); });
        li.addEventListener('mouseleave', () => { if (sel !== li) t = setTimeout(() => shut(li), 150); });
      }
      b.addEventListener('click', () => {
        if (sel === li) { shut(li); sel = null; place(); return; }
        if (sel) shut(sel);
        open(); sel = li; place();
      });
    });
    place(); addEventListener('resize', place); document.fonts && document.fonts.ready.then(place);
    document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
    document.addEventListener('click', e => { if (!bar.contains(e.target)) close(); });
    const burger = bar.querySelector('.tb-burger'), drawer = bar.querySelector('.tb-drawer');
    burger.addEventListener('click', () => { const o = drawer.classList.toggle('open'); burger.setAttribute('aria-expanded', o); burger.setAttribute('aria-label', o ? '메뉴 닫기' : '메뉴 열기'); });
    const ds = [...drawer.querySelectorAll('details')];
    ds.forEach(d => d.addEventListener('toggle', () => { if (d.open) ds.forEach(x => { if (x !== d) x.open = false; }); }));
    const di = {res: 0, news: 1, fields: 2}[cur]; if (di !== undefined && ds[di]) ds[di].open = true;
    bar.addEventListener('click', e => {
      const a = e.target.closest('[data-soon]'); if (!a) return; e.preventDefault();
      const t = document.querySelector('.toast'); if (!t) return;
      t.textContent = a.dataset.soon + '은 아직 영역장이 세워지지 않았어요'; t.classList.add('show');
      clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 2400);
    });
  }
}
</script>
"""


SITE_URL = "https://sfc-movement.github.io/field/"
ARR = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ARL = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4"/></svg>'
ARD = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M4 9l4 4 4-4"/></svg>'


def head(title, desc, a, image=None):
    img = image or SITE_URL + "assets/img/og-default.jpg"
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{esc(img)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#323c81">
  <link rel="icon" href="{a}img/field-logo.png">
  <link rel="apple-touch-icon" href="{a}img/apple-touch-icon.png">
  <link rel="stylesheet" href="{a}fonts/pretendard/pretendard.css">
  <link rel="stylesheet" href="{a}field.css?v={CSS_V}">
</head>
<body>
{topnav((a[:-len("assets/")] or "./") if a.endswith("assets/") else a + "../")}"""


def foot(a):
    pre = (a[:-len("assets/")] or "./") if a.endswith("assets/") else a + "../"
    area_links = "".join(f'<a href="{pre}{x["slug"]}/">{x["name"]}영역</a>' for x in AREAS)
    cat_links = "".join(f'<a href="{pre}about/{path}/">{label}</a>' for _, path, label in CATS)
    return f"""  <section class="chan" aria-label="영역운동 채널">
    <div class="chan-in">
      <h2>영역운동 채널</h2>
      <div class="chan-list">
        <a class="ch ch-cyam" href="https://sfc-movement.github.io/cyam/" target="_blank" rel="noopener">
          <span class="ch-sym" aria-hidden="true">{SFC_LOGO}</span>
          <span class="ch-t"><b>대학청년사역부</b><small>sfc-movement.github.io/cyam</small></span>
        </a>
        <a class="ch ch-ig" href="{IG.format('sfc_yeongyeog')}" target="_blank" rel="noopener">
          <span class="ch-sym" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5.5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1.1" class="dot"/></svg></span>
          <span class="ch-t"><b>영역운동 인스타그램</b><small>@sfc_yeongyeog</small></span>
        </a>
        <a class="ch ch-guide" href="{pre}guide/">
          <span class="ch-sym" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 20l1.5-5.2L16.2 4.1l3.7 3.7L9.2 18.5zM14 6.3l3.7 3.7"/></svg></span>
          <span class="ch-t"><b>영역장 글쓰기 안내</b><small>모임 홍보·스케치 올리기</small></span>
        </a>
      </div>
    </div>
  </section>
  <footer class="foot">
    <div class="foot-in">
      <div class="foot-brand">
        <img src="{a}img/field-logo.png" alt="" width="44" height="45" aria-hidden="true">
        <div><b>SFC 영역운동</b><small>전국학생신앙운동 영역협의체</small></div>
      </div>
      <div class="map">
        <div><h4>영역운동</h4><a href="{pre}">영역운동 홈</a><a href="{pre}what/">영역운동이란?</a><a href="{pre}guide/">글 올리는 방법</a><a href="https://sfc-movement.github.io/cyam/" target="_blank" rel="noopener">대학청년사역부</a></div>
        <div><h4>영역운동자료</h4><a href="{pre}about/">전체 보기</a>{cat_links}</div>
        <div><h4>소식과 기록</h4><a href="{pre}meetings/">모임안내</a><a href="{pre}sketches/">사역스케치</a></div>
        <div><h4>영역협의체</h4>{area_links}</div>
      </div>
    </div>
  </footer>
<div class="toast" role="status" aria-live="polite"></div>
<script>
{{
  const els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {{
    const io = new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}), {{ threshold: .1 }});
    els.forEach(el => io.observe(el));
  }} else {{ els.forEach(el => el.classList.add('in')); }}
  if (window.matchMedia('(max-width: 640px)').matches) {{
    document.querySelectorAll('.decl').forEach((d, i) => {{ if (i > 0) d.removeAttribute('open'); }});
  }}
  const btn = document.querySelector('.copy-link');
  if (btn) btn.addEventListener('click', () => {{
    const t = document.querySelector('.toast');
    const show = m => {{ t.textContent = m; t.classList.add('show'); setTimeout(() => t.classList.remove('show'), 2400); }};
    try {{ navigator.clipboard.writeText(location.href).then(() => show('링크를 복사했어요'), () => show('주소창의 링크를 복사해 주세요')); }}
    catch (e) {{ show('주소창의 링크를 복사해 주세요'); }}
  }});
}}
</script>
{NAV_JS}<script src="{a}feedback.js?v={FB_V}" defer></script>
</body>
</html>
"""


def thumb_of(p):
    if p.get("thumb"):
        return p["thumb"]
    return f"assets/img/shield-{p['area']}.png"


def post_card(p, prefix):
    a = area_of(p["area"])
    extra = f"<span>{esc(p['when'])}</span>" if p["kind"] == "홍보" and p.get("when") else f"<span>{date_label(p['date'])}</span>"
    return f"""    <a class="post reveal" href="{prefix}{p['path']}" style="--c:{a['color']}">
      <img class="post-thumb" src="{prefix}{thumb_of(p)}" alt="" loading="lazy">
      <span class="post-body">
        <span class="post-meta"><span class="chip">{a['name']}영역</span><span class="chip kind">{p['kind']}</span>{extra}</span>
        <span class="post-title">{esc(p['title'])}</span>
        <span class="post-sum">{esc(p['summary'])}</span>
      </span>
    </a>"""


# ───────────────────────── 홈 ─────────────────────────
def hub():
    o = [head("SFC 영역운동", "삶의 모든 영역이 하나님의 주권 아래 있음을 고백하며, 삶으로 드러내는 운동 — 의료·통일·환경·공학 영역의 소식", "assets/")]
    o.append(f"""  <header class="hero hub">
{SHAPES}
    <div class="hero-inner">
      <div class="hero-text">
        <h1>영역운동</h1>
        <p class="lead">삶의 모든 영역이 하나님의 주권 아래 있음을 고백하며, 삶으로 드러내는 운동</p>
        <div class="links">{ig_link('sfc_yeongyeog', 'ig-link light')}<a class="ghost" href="about/intro-lecture/">영역운동이란?</a><a class="ghost" href="about/">영역운동자료</a><a class="ghost" href="#declaration">선언문 읽기{ARD}</a></div>
      </div>
      <img class="hero-logo" src="assets/img/field-logo.png" alt="Student For Christ 영역운동 로고" width="414" height="420">
    </div>
  </header>
  <main>
  <section class="section">
    <div class="section-head"><h2>영역장이 세워진 네 영역</h2><p>카드를 눌러 각 영역으로 들어가 보세요</p></div>
    <div class="areas">""")
    for a in AREAS:
        n = sum(1 for p in POSTS if p["area"] == a["slug"])
        status = f"소식 {n}편" if n else "영역장 인사"
        o.append(f"""      <a class="area reveal" href="{a['slug']}/" style="--c:{a['color']}">
        <img class="area-shield" src="assets/img/shield-{a['slug']}.png" alt="" width="180" height="182" loading="lazy">
        <div class="area-body">
          <p class="area-title"><span class="area-name">{a['name']}영역</span><span class="area-code">{a['code']}</span></p>
          <p class="area-lead">{esc(a['lead'])}</p>
          <p class="area-people">{esc(a['leaders'])}</p>
          <p class="area-more">{status}{ARR}</p>
        </div>
      </a>""")
    o.append("""    </div>
  </section>""")
    upcoming = [p for p in POSTS if is_upcoming(p)]
    if upcoming:
        o.append("""  <section class="section">
    <div class="section-head"><h2>다가오는 모임</h2><p>모든 영역의 홍보</p></div>
    <div class="feed">""")
        o += [post_card(p, "") for p in sorted(upcoming, key=lambda p: p["date"])]
        o.append("    </div>\n  </section>")
    recent = [p for p in POSTS if not is_upcoming(p)][:8]
    o.append("""  <section class="section">
    <div class="section-head"><h2>최근 소식</h2><p>모든 영역의 홍보와 스케치</p></div>
    <div class="feed">""")
    if recent:
        o += [post_card(p, "") for p in recent]
    else:
        o.append('    <div class="empty"><b>아직 소식이 없어요</b>첫 글을 기다리고 있어요.</div>')
    o.append("""    </div>
  </section>
  <section class="section declaration reveal" id="declaration">
    <div class="decl-aside">
      <img src="assets/img/field-logo.png" alt="" aria-hidden="true" width="64" height="65">
      <h2>SFC 영역운동<br>선언문</h2>
      <p class="decl-sign">2025년, 영역협의체</p>
    </div>
    <div class="decl-list">""")
    for d in SITE["declaration"]:
        body = "".join(f"<p>{t}</p>" for t in d["paras"])
        o.append(f"""      <details class="decl" open>
        <summary><h3><span class="decl-num">{d['num']}.</span> {d['pre']}<mark>{d['key']}</mark>{d['post']}</h3></summary>
        <div class="decl-body">{body}</div>
      </details>""")
    o.append("""    </div>
  </section>""")
    active = {a["code"]: a for a in AREAS}
    chips = []
    for i, nm in enumerate(SITE["fields"], 1):
        code = f"F{i:02d}"
        if code in active:
            a = active[code]
            chips.append(f'<a class="fchip on" href="{a["slug"]}/" style="--c:{a["color"]}"><b>{code}</b>{nm}</a>')
        else:
            chips.append(f'<span class="fchip"><b>{code}</b>{nm}</span>')
    o.append(f"""  <section class="section">
    <div class="section-head"><h2>SFC의 열여덟 영역</h2><p>색이 있는 영역에 영역장이 세워져 있어요</p></div>
    <div class="fields reveal">{''.join(chips)}</div>
  </section>
  <section class="section">
    <div class="join reveal">
      <div>
        <h2>영역운동에 함께하고 싶다면</h2>
        <p>SFC 영역운동에 함께하고자 하는 운동원은 영역총무 대리 차수민 운동원에게 연락해 주세요. 영역협의체 인스타그램으로 메시지를 보내도 좋아요.</p>
      </div>
      <div class="links">{ig_link('sfc_yeongyeog', 'ig-link light')}</div>
    </div>
  </section>
  </main>""")
    o.append(foot("assets/"))
    return "\n".join(o)


# ───────────────────────── 영역 방 ─────────────────────────
def room(a):
    posts = [p for p in POSTS if p["area"] == a["slug"]]
    upcoming = sorted((p for p in posts if is_upcoming(p)), key=lambda p: p["date"])
    past = [p for p in posts if not is_upcoming(p)]
    o = [head(f"{a['name']}영역 · SFC 영역운동", a["lead"], "../assets/")]
    o.append(sband([(f"{a['code']} {a['name']}영역", None)], f"{a['name']}영역", "../",
                   band=a["band"], tabs=room_tabs(a["slug"], "../"), label="영역 메뉴",
                   shield=f'<img class="sband-shield" src="../assets/img/shield-{a["slug"]}.png" alt="SFC {a["name"]}영역 로고" width="180" height="182">'))
    o.append(f"""  <main class="room-main" style="--c:{a['color']}">
  <p class="page-lead">{esc(a['lead'])}</p>
  <aside class="room-side">
    <div class="side-card">
      <dl>
        <div><dt>영역 번호</dt><dd>{a['code']} {a['name']}영역</dd></div>
        <div><dt>인스타그램</dt><dd>{ig_link(a['ig'])}</dd></div>
      </dl>
      <nav class="side-nav" aria-label="이 페이지 안에서 이동"><a href="#letter">영역장 인사</a><a href="#upcoming">다가오는 모임</a><a href="#past">지나온 기록</a><a href="../">{ARL}영역운동 홈</a></nav>
    </div>
  </aside>
  <div class="room-content">""")
    msg = "\n".join(f"      <p>{t}</p>" for t in a["msg"])
    quote = ""
    if a.get("quote"):
        quote = f'\n      <blockquote><p>“{a["quote"]["text"]}”</p><cite>{a["quote"]["source"]}</cite></blockquote>'
    o.append(f"""  <section class="section" id="letter">
    <div class="section-head"><h2>영역장 인사</h2></div>
    <article class="letter reveal">
{msg}{quote}
    </article>
  </section>
  <section class="section" id="upcoming">
    <div class="section-head"><h2>다가오는 모임</h2></div>""")
    if upcoming:
        o.append('    <div class="feed">\n' + "\n".join(post_card(p, "../") for p in upcoming) + "\n    </div>")
    else:
        o.append('    <div class="empty reveal"><b>다음 모임 소식을 준비하고 있어요</b>홍보물이 올라오면 이곳에 먼저 보여요.</div>')
    o.append("""  </section>
  <section class="section" id="past">
    <div class="section-head"><h2>지나온 기록</h2></div>""")
    if past:
        o.append('    <div class="feed">\n' + "\n".join(post_card(p, "../") for p in past) + "\n    </div>")
    else:
        o.append('    <div class="empty reveal"><b>아직 기록이 없어요</b>모임이 끝나면 스케치가 이곳에 쌓여요.</div>')
    o.append(f"""  </section>
  <p class="back"><a href="../">{ARL}영역운동 홈으로</a></p>
  </div>
  </main>""")
    o.append(foot("../assets/"))
    return "\n".join(o)


# ───────────────────────── 게시물 ─────────────────────────
def article_head(p, a, pre):
    kind_label = "모임 스케치" if p["kind"] == "스케치" else "모임 안내"
    when = p.get("when") if p["kind"] == "홍보" and p.get("when") else date_label(p["date"])
    feed = ("모임안내", f"{pre}meetings/") if p["kind"] == "홍보" else ("사역스케치", f"{pre}sketches/")
    return sband([(f"{a['name']}영역", f"{pre}{a['slug']}/"), feed], p["title"], pre, band=a["band"],
                 extra=f'<p class="post-meta-line">{kind_label} · {esc(when)}</p>')


def article_end(p, a, pre):
    return f"""  <footer class="post-end reveal">
    <div class="links"><button type="button" class="copy-link">링크 복사</button><a class="ig-link" href="{IG.format(a['ig'])}" rel="noopener">{IG_ICON}@{esc(a['ig'])}</a></div>
    <p><a href="{pre}{a['slug']}/">{ARL}{a['name']}영역으로</a> · <a href="{pre}">영역운동 홈</a></p>
  </footer>"""


CONF_JS = """<script>
(() => {
  const tabs = [...document.querySelectorAll('.cf-tabs a')];
  const io = new IntersectionObserver(es => es.forEach(en => { if (!en.isIntersecting) return;
    tabs.forEach(a => a.getAttribute('href') === '#' + en.target.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')); }),
    { rootMargin: '-35% 0px -60% 0px' });
  tabs.forEach(a => { const s = document.querySelector(a.getAttribute('href')); s && io.observe(s); });
})();
(() => {
  const tr = document.getElementById('cftrack'); if (!tr) return;
  const ss = [...tr.children], cnt = document.getElementById('cfcount'); let i = 0;
  const go = n => { i = (n + ss.length) % ss.length; ss.forEach((s, k) => s.classList.toggle('on', k === i));
    const s = ss[i]; tr.style.transform = `translateX(${tr.parentNode.clientWidth / 2 - (s.offsetLeft + s.offsetWidth / 2)}px)`;
    cnt.textContent = `${i + 1} / ${ss.length}`; };
  document.getElementById('cfprev').onclick = () => go(i - 1); document.getElementById('cfnext').onclick = () => go(i + 1);
  ss.forEach((s, k) => s.onclick = () => go(k)); addEventListener('resize', () => go(i)); go(0);
})();
</script>"""


def conf_page(p):
    """대회·컨퍼런스 스케치: 본문은 _data/posts/<slug>.html 에 손으로 쓰고, 머리띠·바닥글만 여기서 붙인다."""
    a = area_of(p["area"])
    pre = "../../"
    og = SITE_URL + p["path"] + p["cover"] if p.get("cover") else (SITE_URL + p["thumb"] if p.get("thumb") else None)
    body = open(os.path.join(ROOT, "_data/posts", p["slug"] + ".html"), encoding="utf-8").read()
    body = body.replace("{ARR}", ARR).replace("{ARL}", ARL).replace("{IG_ICON}", IG_ICON)
    return "\n".join([head(f"{p['title']} · {a['name']}영역", p["summary"], pre + "assets/", og),
                      f'<main id="main" class="cf">\n{body}\n</main>', CONF_JS, foot(pre + "assets/")])


def sketch_page(p):
    if p.get("layout") == "conf":
        return conf_page(p)
    a = area_of(p["area"])
    pre = "../../"
    og = SITE_URL + p["path"] + p["cover"] if p.get("cover") else (SITE_URL + p["thumb"] if p.get("thumb") else None)
    o = [head(f"{p['title']} · {a['name']}영역", p["summary"], pre + "assets/", og)]
    o.append(article_head(p, a, pre))
    o.append(f'  <main class="post-main" style="--c:{a["color"]}">')
    if p.get("summary"):
        o.append(f'  <p class="page-lead">{esc(p["summary"])}</p>')
    if p.get("cover"):
        o.append(f'  <figure class="post-cover reveal"><img src="{esc(p["cover"])}" alt=""></figure>')
    for i, c in enumerate(p.get("cards", []), 1):
        o.append(f"""  <section class="pcard reveal">
    {f'<h2>{esc(c["title"])}</h2>' if c.get("title") else ''}
    {c['html']}
  </section>""")
    if p.get("gallery"):
        imgs = "".join(f'<img src="{esc(g)}" alt="" loading="lazy">' for g in p["gallery"])
        o.append(f'  <section class="pcard gallery reveal"><h2>모임 사진</h2><div class="gallery-grid">{imgs}</div></section>')
    if p.get("share"):
        li = "".join(f"<li>{esc(q)}</li>" for q in p["share"])
        o.append(f'  <section class="pcard share reveal"><h2>함께 나눠요</h2><ol>{li}</ol></section>')
    if p.get("prayer"):
        li = "".join(f"<li>{esc(q)}</li>" for q in p["prayer"])
        o.append(f'  <section class="pcard prayer reveal"><h2>함께 기도해요</h2><ol>{li}</ol></section>')
    o.append(article_end(p, a, pre))
    o.append("  </main>")
    o.append(foot(pre + "assets/"))
    return "\n".join(o)


def promo_page(p):
    a = area_of(p["area"])
    pre = "../../"
    og = SITE_URL + p["path"] + p["poster"] if p.get("poster") else (SITE_URL + p["thumb"] if p.get("thumb") else None)
    o = [head(f"{p['title']} · {a['name']}영역", p["summary"], pre + "assets/", og)]
    o.append(article_head(p, a, pre))
    o.append(f'  <main class="post-main promo" style="--c:{a["color"]}">')
    if p.get("summary"):
        o.append(f'  <p class="page-lead">{esc(p["summary"])}</p>')
    if p.get("poster"):
        o.append(f'  <figure class="post-poster reveal"><img src="{esc(p["poster"])}" alt="{esc(p["title"])} 포스터"></figure>')
    rows = []
    for label, key in (("일시", "when"), ("장소", "where"), ("입회비", "fee"), ("계좌", "account"), ("문의", "contact")):
        if p.get(key):
            rows.append(f"<div><dt>{label}</dt><dd>{esc(p[key])}</dd></div>")
    apply = ""
    if p.get("apply"):
        apply = f'<a class="apply-btn" href="{esc(p["apply"])}" rel="noopener">신청하기{ARR}</a>'
    o.append(f"""  <section class="pcard info reveal">
    <dl>{''.join(rows)}</dl>
    {apply}
  </section>""")
    if p.get("body_html"):
        o.append(f'  <section class="pcard reveal">{p["body_html"]}</section>')
    if p.get("gallery"):
        imgs = "".join(f'<img src="{esc(g)}" alt="" loading="lazy">' for g in p["gallery"])
        o.append(f'  <section class="pcard gallery reveal"><div class="gallery-grid">{imgs}</div></section>')
    o.append(article_end(p, a, pre))
    o.append("  </main>")
    o.append(foot(pre + "assets/"))
    return "\n".join(o)



# ───────────────────────── 글쓰기 안내 ─────────────────────────
NEW = "https://github.com/sfc-movement/field/issues/new?template="


def guide():
    lead = "양식을 채우고 사진을 끌어다 놓으면, 간사님 승인 뒤 몇 분 안에 페이지가 만들어져요."
    o = [head("글 올리는 방법 · SFC 영역운동", "영역장이 홈페이지에 홍보와 스케치를 직접 올리는 방법", "../assets/")]
    o.append(sband([("글 올리는 방법", None)], "홈페이지에 글 올리는 방법", "../"))
    o.append(f"""  <main class="post-main guide" style="--c:var(--navy)">
  <p class="page-lead">{esc(lead)}</p>
  <section class="pcard reveal">
    <span class="pcard-no">준비</span>
    <h2>GitHub 계정 하나만 있으면 돼요</h2>
    <p>글은 GitHub이라는 곳의 '이슈' 양식으로 올려요. 계정이 없다면 <a href="https://github.com/signup" rel="noopener">github.com/signup</a>에서 이메일로 무료 가입해 주세요. 휴대폰에서는 GitHub 앱을 깔면 더 편해요.</p>
  </section>
  <section class="pcard reveal">
    <span class="pcard-no">01</span>
    <h2>양식을 골라요</h2>
    <div class="guide-btns">
      <a class="apply-btn" href="{NEW}1-sketch.yml" rel="noopener"><svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 5.5h2.2l1.2-1.8h4.2l1.2 1.8h2.2v7h-11z"/><circle cx="8" cy="8.8" r="2.2"/></svg>모임 스케치 올리기</a>
      <a class="apply-btn alt" href="{NEW}2-promo.yml" rel="noopener"><svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 6.5v3h2l5 3v-9l-5 3zM12 6a2.5 2.5 0 0 1 0 4"/></svg>모임 홍보 올리기</a>
      <a class="apply-btn ghosty" href="{NEW}3-greeting.yml" rel="noopener"><svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 13l1-3.5L11 2.5l2.5 2.5L6.5 12z M9.5 4l2.5 2.5"/></svg>영역 소개·인사 바꾸기</a>
      <a class="apply-btn deep" href="{NEW}4-about.yml" rel="noopener"><svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 4.5C6.5 3.4 4.5 3 2.5 3v9.5c2 0 4 .4 5.5 1.5 1.5-1.1 3.5-1.5 5.5-1.5V3c-2 0-4 .4-5.5 1.5zM8 4.5V14"/></svg>'영역운동자료' 글 올리기</a>
    </div>
    <ul>
      <li><strong>스케치</strong>: 이미 한 모임의 기록. 카드 여러 장으로 된 페이지가 돼요.</li>
      <li><strong>홍보</strong>: 앞으로 있을 모임. 모임 날짜가 지나면 자동으로 '지나온 기록'으로 옮겨져요.</li>
      <li><strong>영역운동자료</strong>: 기고문·강의안(선언문은 '영역운동이란?' 메뉴에 올라가요). <code>#</code>으로 장을, <code>##</code>으로 카드를 나눠요.</li>
    </ul>
  </section>
  <section class="pcard reveal">
    <span class="pcard-no">02</span>
    <h2>칸을 채우고 사진을 넣어요</h2>
    <p>사진은 칸 안에 <strong>끌어다 놓거나 붙여 넣으면</strong> 돼요. 휴대폰에서는 칸을 누른 뒤 아래쪽 클립(📎) 버튼으로 사진을 고르세요.</p>
    <p>스케치의 <strong>내용 카드</strong>는 이렇게 써요. <code>##</code>으로 시작하는 줄마다 새 카드가 생겨요.</p>
    <pre>## 창조 세계는 우리의 이해를 넘어선다
하나님은 어떤 것도 똑같이 지으시지 않으셨어요.

&gt; 인상 깊은 문장은 이렇게 인용해요. (p.27)

## 우리가 할 수 있는 일
- 자가용 자제
- 텃밭 가꾸기</pre>
    <p>빈 줄은 문단 나누기, <code>- </code>는 목록, <code>**굵게**</code>는 강조예요.</p>
  </section>
  <section class="pcard reveal">
    <span class="pcard-no">03</span>
    <h2>제출하면 끝, 승인을 기다려요</h2>
    <p>맨 아래 <strong>Create</strong>(또는 Submit new issue)를 누르면 접수돼요. 간사님이 확인하고 승인하면 몇 분 안에 홈페이지에 올라가고, 이슈에 <strong>페이지 링크가 담긴 댓글</strong>이 달려요. GitHub 알림으로도 받을 수 있어요.</p>
  </section>
  <section class="pcard reveal">
    <span class="pcard-no">04</span>
    <h2>고치거나 내리고 싶을 때</h2>
    <ul>
      <li><strong>고치기</strong>: 내가 올린 이슈를 열어 본문 오른쪽 위 <code>···</code> → <strong>Edit</strong>로 고친 뒤, 간사님께 "다시 승인해 주세요"라고 댓글을 남겨요.</li>
      <li><strong>내리기</strong>: 이슈에 "내려 주세요"라고 댓글을 남기면 간사님이 내려 드려요.</li>
    </ul>
  </section>
  <section class="pcard prayer reveal" style="--c:#323c81">
    <h2>올리기 전에 꼭 확인해요</h2>
    <ol>
      <li>공개 웹페이지예요. 전화번호 같은 개인정보는 넣지 말아 주세요. 문의는 인스타그램이나 오픈채팅 링크로요.</li>
      <li>얼굴이 나온 사진은 본인 동의를 받은 것만 올려요.</li>
      <li>책 내용은 짧은 인용만, 나머지는 우리 말로 정리해요.</li>
    </ol>
  </section>
  <details class="pcard admin reveal">
    <summary><h2>관리자용: 승인하는 방법</h2></summary>
    <ul>
      <li>새 이슈가 오면 내용을 확인하고, 오른쪽 <strong>Labels</strong>에서 <code>승인</code>을 붙이면 자동으로 게시되고 이슈가 닫혀요.</li>
      <li>수정 후 다시 게시: 이슈를 다시 열고(Reopen) <code>승인</code> 라벨을 뗐다가 다시 붙여요.</li>
      <li>내리기: <code>삭제</code> 라벨을 붙여요.</li>
      <li>저장소 쓰기 권한이 있는 사람이 붙인 라벨만 처리돼요.</li>
    </ul>
  </details>
  <footer class="post-end reveal"><p><a href="../">{ARL}영역운동 홈</a> · <a href="https://github.com/sfc-movement/field/issues" rel="noopener">올라온 글 목록(이슈)</a></p></footer>
  </main>""")
    o.append(foot("../assets/"))
    return "\n".join(o)


# ───────────────────────── 영역운동자료 (책모임과 같은 카드 덱) ─────────────────────────
ABOUT = sorted((load(os.path.relpath(p, ROOT)) for p in glob.glob(os.path.join(ROOT, "_data/about/*.json"))),
               key=lambda x: (x.get("order", 999), x["date"], x.get("issue", 0)))

# 메뉴(분류): 종류(kind) 값으로 나눈다. 옛 값 '자료'→선언문, '소개글'→기고문
# 영역운동 선언문은 '영역운동이란?'(what/) 메뉴로 옮겼다. 영역운동자료에는 기고문·강의안만 남는다.
DECL = [a for a in ABOUT if a.get("kind") in ("선언문", "자료")]
ABOUT = [a for a in ABOUT if a not in DECL]
CATS = [("기고문", "essays", "기고문"), ("강의안", "lectures", "영역운동 강의안")]
def cat_of(a):
    k = a.get("kind", "")
    return "선언문" if k in ("선언문", "자료") else "강의안" if k == "강의안" else "기고문"
def cat_info(c):
    return next(x for x in CATS if x[0] == c)

DECK_JS = """<script>
{
  const bar = document.querySelector('.deck-progress span');
  if (bar) {
    const on = () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + Math.min(1, h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')'; };
    window.addEventListener('scroll', on, { passive: true }); on();
  }
  const cur = document.querySelector('.lnb [aria-current]');
  if (cur) cur.scrollIntoView({ block: 'nearest', inline: 'center' });
}
</script>
"""


def about_band(cur_slug, pre, cur_cat=None):
    """cur_slug: 글 페이지일 때 글 slug / cur_cat: 메뉴 페이지일 때 분류 이름"""
    if cur_slug and not cur_cat:
        cur_cat = cat_of(next(a for a in ABOUT if a["slug"] == cur_slug))
    t = [("전체", f"{pre}about/", not cur_slug and not cur_cat)] + [(label, f"{pre}about/{path}/", c == cur_cat) for c, path, label in CATS]
    return sband([("영역운동자료", f"{pre}about/" if (cur_slug or cur_cat) else None)], "영역운동자료", pre,
                 tabs=t, label="자료 분류",
                 title_tag="p" if (cur_slug or cur_cat) else "h1")


def about_index(cat=None):
    """cat=None 이면 전체, 아니면 그 분류만 카드로 보여 준다."""
    pre = "../" if cat is None else "../../"
    label = "영역운동자료" if cat is None else cat_info(cat)[2]
    items = [a for a in ABOUT if cat is None or cat_of(a) == cat]
    o = [head(f"{label} · SFC 영역운동", "영역운동 기고문과 강의안", pre + "assets/")]
    o.append(about_band(None, pre, cat))
    o.append('  <main class="deck-list">')
    if cat:
        o.append(f'    <h1 class="deck-list-title">{esc(label)}</h1>')
    else:
        o.append('    <p class="page-lead">영역운동 기고문과 강의안을 모았어요</p>')
    if not items:
        o.append(f'    <div class="empty"><b>아직 올라온 {esc(label if cat else "글")}이 없어요</b><span>곧 채워질 거예요.</span></div>')
    for a in items:
        o.append(dtile(a, pre))
    o.append('  </main>')
    o.append(foot(pre + "assets/"))
    return "\n".join(o).replace("</body>", DECK_JS + "</body>")


def dtile(a, pre, chip=None):
    n = sum(1 for c in a.get("cards", []))
    by = a.get("author_label") or a.get("sign") or ""
    return f"""    <a class="dtile reveal" href="{pre}{a['path']}">
      {f'<img class="dtile-ph" src="{pre}{a["path"]}{esc(a["author_photo"])}" alt="" width="64" height="64" loading="lazy">' if a.get("author_photo") else f'<img class="dtile-ph mark" src="{pre}assets/img/field-logo.png" alt="" width="64" height="64" loading="lazy">'}
      <span class="dtile-body">
        <span class="dtile-meta"><span class="chip">{esc(chip or cat_info(cat_of(a))[2])}</span>{f'<span class="dtile-venue">{esc(a["venue"])} 기고</span>' if a.get("venue") else ''}<span>카드 {n}장</span></span>
        <span class="dtile-title">{esc(a['title'])}</span>
        <span class="dtile-sum">{esc(a['summary'])}</span>
        {f'<span class="dtile-by">{esc(by)}</span>' if by else ''}
      </span>
      <span class="dtile-go" aria-hidden="true">{ARR}</span>
    </a>"""


def about_page(i, decl=False):
    group = DECL if decl else ABOUT
    a = group[i]
    pre = "../../"
    if decl:
        cat_key, cat_path, cat_label = "선언문", None, "영역운동 선언문"
    else:
        cat_key = cat_of(a)
        _, cat_path, cat_label = cat_info(cat_key)
    n_cards = len(a.get("cards", []))
    by_parts = []
    if a.get("venue"):
        by_parts.append(f"{a['venue']} 기고")
    if a.get("author_label"):
        by_parts.append(a["author_label"])
    by_parts.append(f"카드 {n_cards}장")
    rby = f'<p class="rby"><span class="piece">{esc(cat_label)}</span>{esc(" · ".join(by_parts))}</p>'
    if decl:
        tabs = None
        crumbs = [("영역운동이란?", f"{pre}what/"), (cat_label, f"{pre}what/#declarations")]
        o = [head(f"{a['title']} · 영역운동이란?", a["summary"], pre + "assets/")]
    else:
        tabs = [("전체", f"{pre}about/", False)] + [(label, f"{pre}about/{path}/", c == cat_key) for c, path, label in CATS]
        crumbs = [("영역운동자료", f"{pre}about/"), (cat_label, f"{pre}about/{cat_path}/")]
        o = [head(f"{a['title']} · 영역운동자료", a["summary"], pre + "assets/")]
    o.append(sband(crumbs, a["title"], pre, tabs=tabs, extra=rby, label="자료 분류"))
    chapters = []
    for c in a.get("cards", []):
        if c.get("chapter") and c["chapter"] not in chapters:
            chapters.append(c["chapter"])
    chips = "".join(f'<li><a href="#ch-{k + 1}">{esc(ch)}</a></li>' for k, ch in enumerate(chapters))
    head_parts = []
    if a.get("summary"):
        head_parts.append(f'      <p class="rsum">{esc(a["summary"])}</p>')
    if chips:
        head_parts.append(f'      <ul class="rtoc">{chips}</ul>')
    rhead = ('    <section class="rhead" aria-label="요약과 목차">\n' + "\n".join(head_parts) + "\n    </section>") if head_parts else ""
    cover = f'    <figure class="post-cover reveal"><img src="{esc(a["cover"])}" alt=""></figure>\n' if a.get("cover") else ""
    o.append(f"""  <div class="deck-progress" aria-hidden="true"><span></span></div>
  <main class="deck">
{cover}{rhead}""")
    cur, n = None, 0
    for c in a.get("cards", []):
        if c.get("chapter") and c["chapter"] != cur:
            cur = c["chapter"]
            o.append(f'    <h2 class="dchapter reveal" id="ch-{chapters.index(cur) + 1}">{esc(cur)}</h2>')
        n += 1
        o.append(f"""    <section class="dcard reveal{' key' if c.get('key') else ''}">
      <span class="dcard-no">{n:02d}</span>
      {f'<h2>{esc(c["title"])}</h2>' if c.get('title') else ''}
      {c['html']}
    </section>""")
    if a.get("share"):
        li = "".join(f"<li>{esc(q)}</li>" for q in a["share"])
        o.append(f'    <section class="dcard dshare reveal"><h2>함께 나눠요</h2><ol>{li}</ol></section>')
    if a.get("prayer"):
        li = "".join(f"<li>{esc(q)}</li>" for q in a["prayer"])
        o.append(f'    <section class="dcard dprayer reveal"><h2>함께 기도해요</h2><ol>{li}</ol></section>')
    prev_ = group[i - 1] if i > 0 else None
    next_ = group[i + 1] if i + 1 < len(group) else None
    nav = (f'<a href="{pre}{prev_["path"]}"><small>{ARL}이전 글</small>{esc(prev_["title"])}</a>' if prev_ else "<span></span>") + \
          (f'<a class="next" href="{pre}{next_["path"]}"><small>다음 글{ARR}</small>{esc(next_["title"])}</a>' if next_ else "<span></span>")
    o.append(f"""    <footer class="dcard dend reveal">
      {f'<img class="dend-ph" src="{esc(a["author_photo"])}" alt="{esc(a.get("sign") or a.get("author_label") or "")}" width="96" height="96">' if a.get("author_photo") else ''}
      <p class="dend-sign">{esc(a.get('sign') or '함께 읽어 주셔서 고맙습니다.')}</p>
      <div class="links"><button type="button" class="copy-link">링크 복사</button><a class="ig-link" href="{pre}{'what/' if decl else 'about/'}">{'선언문 모두 보기' if decl else '전체 글 보기'}</a></div>
      {f'<nav class="dend-nav">{nav}</nav>' if (prev_ or next_) else ''}
    </footer>
  </main>""")
    o.append(foot(pre + "assets/"))
    return "\n".join(o).replace("</body>", DECK_JS + "</body>")




# ───────────────────────── 하위 페이지 색띠 (대학청년사역부 sub-hero와 같은 구성) ─────────────────────────
def sband(crumbs, title, pre, lead="", tabs=None, band=None, extra="", shield="", title_tag="h1", label="하위 메뉴"):
    """crumbs: [(이름, 주소 또는 None)] · tabs: [(이름, 주소, 현재여부)]"""
    cr = [f'<a href="{pre}">홈</a>']
    for name, href in crumbs:
        cr.append('<span aria-hidden="true">›</span>' + (f'<a href="{href}">{esc(name)}</a>' if href else f'<span>{esc(name)}</span>'))
    lnb = ""
    if tabs:
        lnb = f'<nav class="lnb" aria-label="{esc(label)}">' + "".join(
            f'<a class="piece" href="{h}"' + (' aria-current="page"' if cur else '') + f'>{esc(n)}</a>' for n, h, cur in tabs) + "</nav>"
    style = f' style="--band:{band}"' if band else ""
    return f"""  <header class="sband{' has-lnb' if tabs else ''}{' has-shield' if shield else ''}"{style}>
    <div class="sband-in">
      <div class="sband-text">
        <nav class="crumb" aria-label="현재 위치">{''.join(cr)}</nav>
        <{title_tag} class="sband-title">{esc(title)}</{title_tag}>
        {f'<p class="sband-lead">{esc(lead)}</p>' if lead else ''}
        {extra}
      </div>
      {shield}
      {lnb}
    </div>
  </header>"""


def room_tabs(cur_slug, pre):
    return [(f"{x['name']}영역", f"{pre}{x['slug']}/", x["slug"] == cur_slug) for x in AREAS]


def news_tabs(cur, pre):
    return [("모임안내", f"{pre}meetings/", cur == "홍보"), ("사역스케치", f"{pre}sketches/", cur == "스케치")]

# ───────────────────────── 영역운동이란? · 모임안내 · 사역스케치 ─────────────────────────
def page_hero(title, pre, kind=None):
    return sband([(title, None)] if not kind else [("모임안내/사역스케치", None)], title, pre,
                 tabs=news_tabs(kind, pre) if kind else None, label="모임안내·사역스케치")


def what_page():
    pre = "../"
    lead = "삶의 모든 영역이 하나님의 주권 아래 있음을 고백하며, 삶으로 드러내는 운동"
    o = [head("영역운동이란? · SFC 영역운동", "영역운동을 소개합니다", pre + "assets/")]
    o.append(page_hero("영역운동이란?", pre))
    tiles = "\n".join(dtile(a, pre, "영역운동 선언문") for a in DECL)
    o.append(f"""  <main class="deck-list">
    <p class="page-lead">{esc(lead)}</p>
    <h2 class="deck-list-title" id="declarations">영역운동 선언문</h2>
{tiles}
  </main>""")
    o.append(foot(pre + "assets/"))
    return "\n".join(o).replace("</body>", DECK_JS + "</body>")


def feed_page(kind):
    pre = "../"
    if kind == "홍보":
        title, lead = "모임안내", "영역마다 준비한 모임과 행사를 안내해요"
        items = [p for p in POSTS if p["kind"] == "홍보"]
        up = sorted((p for p in items if is_upcoming(p)), key=lambda p: p["date"])
        past = [p for p in items if not is_upcoming(p)]
        groups = [("다가오는 모임", up, "아직 예정된 모임이 없어요"), ("지난 모임", past, None)]
    else:
        title, lead = "사역스케치", "영역마다 함께한 모임과 사역을 기록해요"
        items = [p for p in POSTS if p["kind"] == "스케치"]
        groups = [("사역스케치", items, "아직 올라온 스케치가 없어요")]
    o = [head(f"{title} · SFC 영역운동", lead, pre + "assets/")]
    o.append(page_hero(title, pre, kind))
    o.append(f'  <main>\n  <p class="page-lead">{esc(lead)}</p>')
    for h, ps, empty in groups:
        if not ps and not empty:
            continue
        o.append(f"""  <section class="section">
    <div class="section-head"><h2>{esc(h)}</h2><p>모든 영역</p></div>
    <div class="feed">""")
        o += [post_card(p, pre) for p in ps] if ps else [f'    <div class="empty"><b>{esc(empty)}</b>영역장 글쓰기로 첫 글을 올려 주세요.</div>']
        o.append("    </div>\n  </section>")
    o.append("  </main>")
    o.append(foot(pre + "assets/"))
    return "\n".join(o)


REDIRECT = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>이동 중…</title>
<link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}"></head>
<body><p><a href="{to}">새 주소로 이동합니다</a></p></body></html>
"""


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write("index.html", hub())
    write("guide/index.html", guide())
    write("what/index.html", what_page())
    write("meetings/index.html", feed_page("홍보"))
    write("sketches/index.html", feed_page("스케치"))
    write("about/index.html", about_index())
    for c, path, _ in CATS:
        write(f"about/{path}/index.html", about_index(c))
    for i, a in enumerate(ABOUT):
        write(a["path"] + "index.html", about_page(i))
    for i, a in enumerate(DECL):
        write(a["path"] + "index.html", about_page(i, decl=True))
        if a["path"].startswith("what/"):  # 옛 주소(about/…) 살려 두기
            write(f"about/{a['slug']}/index.html", REDIRECT.format(to=f"../../{a['path']}"))
    write("about/manifesto/index.html", REDIRECT.format(to="../../what/#declarations"))
    for a in AREAS:
        write(f"{a['slug']}/index.html", room(a))
    for p in POSTS:
        if p.get("external"):
            continue
        write(p["path"] + "index.html", sketch_page(p) if p["kind"] == "스케치" else promo_page(p))
    for i in range(1, 5):  # 처음 공유된 책모임 주소 살려 두기
        write(f"environment/week{i}.html", REDIRECT.format(to=f"2026-11-bookclub/week{i}.html"))
    print(f"built: home, {len(AREAS)} areas, {len(POSTS)} posts")


if __name__ == "__main__":
    main()

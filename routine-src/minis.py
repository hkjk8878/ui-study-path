# 단계 카드 안에 넣는 작은 화면 그림 (Figma 화면을 단순하게 그린 HTML)
# 블록 글에서 '그림:키' 한 줄로 부른다. 앱 폭 420에 맞춰 최대 360px.
import html
E = html.escape

BLUE = '#0D99FF'      # Figma 선택 색
HL = '#E5F4FF'        # 선택 줄 바탕
LINE = '#E6E6E6'
SUB = '#6B7280'
INK = '#1F2937'
NEW = '#15803D'       # 새 이름 글자
OLD = '#9CA3AF'       # 옛 이름 글자

# 이름이 사는 곳 4가지 — 색으로 구분 (카드 위 ‘어디’ 칩과 같은 색)
PLACE = {
    '변수 창': ('#7C3AED', '#F3E8FF'),
    '레이어 패널': ('#1D4ED8', '#DBEAFE'),
    '글자 스타일': ('#047857', '#D1FAE5'),
    '속성': ('#B45309', '#FEF3C7'),
    '캔버스': ('#374151', '#F3F4F6'),
    '앱 기입표': ('#374151', '#F3F4F6'),
}
def place_color(text):
    for k, v in PLACE.items():
        if text.startswith(k) or k in text.split(' ›')[0]:
            return v
    return PLACE['캔버스']

def chip(text, fg, bg, bold=True):
    return (f'<span style="display:inline-block;padding:2px 8px;border-radius:999px;background:{bg};color:{fg};'
            f'font-size:.85em;{"font-weight:700;" if bold else ""}white-space:nowrap">{E(text)}</span>')

def win(title, body, place=None):
    fg, bg = PLACE.get(place, ('#374151', '#F3F4F6')) if place else ('#374151', '#F3F4F6')
    return (f'<div style="max-width:360px;border:1px solid #D1D5DB;border-radius:8px;overflow:hidden;background:#fff;'
            f'font-size:13px;line-height:1.4;margin:6px 0;box-shadow:0 1px 2px rgba(0,0,0,.06)">'
            f'<div style="display:flex;align-items:center;gap:6px;padding:5px 8px;background:{bg};border-bottom:1px solid {LINE};color:{fg};font-weight:700">'
            f'<span style="width:8px;height:8px;border-radius:4px;background:{fg}"></span>{E(title)}</div>{body}</div>')

def rename(old, new):
    """옛 이름 → 새 이름 (더블클릭해서 바꾸는 칸)"""
    return (f'<span style="color:{OLD};text-decoration:line-through">{E(old)}</span>'
            f' <span style="color:{SUB}">→</span> '
            f'<span style="color:{NEW};font-weight:700;border:1.5px solid {BLUE};border-radius:3px;padding:0 3px;background:#fff">{E(new)}</span>')

def tag(text):
    return f'<span style="margin-left:auto;font-size:11px;color:#fff;background:#F97316;border-radius:4px;padding:0 5px;white-space:nowrap">{E(text)}</span>'

def row(left, right='', hl=False, note='', indent=0):
    bg = HL if hl else '#fff'
    return (f'<div style="display:flex;align-items:center;gap:8px;padding:4px 8px {4}px {8 + indent * 14}px;'
            f'border-bottom:1px solid #F3F4F6;background:{bg}">'
            f'<span style="min-width:0;flex:1">{left}</span>'
            + (f'<span style="color:{SUB};white-space:nowrap">{right}</span>' if right else '')
            + (tag(note) if note else '') + '</div>')

def sw(hexv):
    return f'<span style="display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid #D1D5DB;background:#{hexv};vertical-align:-2px;margin-right:4px"></span>'

def ic(kind):
    """레이어 패널 아이콘: # Frame · T 글자 · ◆ 원본 · ◇ Instance · ❖ 세트"""
    m = {'frame': '#', 'text': 'T', 'comp': '◆', 'inst': '◇', 'set': '❖'}
    col = '#7C3AED' if kind in ('comp', 'inst', 'set') else SUB
    return f'<span style="display:inline-block;width:14px;text-align:center;color:{col};font-weight:700;margin-right:4px">{m[kind]}</span>'

def caption(t):
    return f'<div style="font-size:12px;color:{SUB};margin:-2px 0 6px">{E(t)}</div>'

MINI = {}
def mini(key):
    def deco(fn):
        MINI[key] = fn; return fn
    return deco

# ───────────── 오늘 바꾸는 이름은 4군데에 산다
@mini('name_map')
def name_map():
    def cell(num, place, where, what, ex):
        fg, bg = PLACE[place]
        return (f'<div style="border:2px solid {fg};border-radius:8px;padding:6px 8px;background:{bg}">'
                f'<div style="display:flex;gap:6px;align-items:center"><b style="color:{fg}">{num} {E(place)}</b></div>'
                f'<div style="font-size:12px;color:{INK};margin-top:2px">{E(where)}</div>'
                f'<div style="font-size:12px;margin-top:4px"><b>바꾸는 것:</b> {E(what)}</div>'
                f'<div style="font-size:12px;color:{SUB}">예: {ex}</div></div>')
    grid = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:8px">'
            + cell('①', '변수 창', '맨 왼쪽 세로 아이콘 줄 → Variables 아이콘', '컬렉션 이름 · 변수 이름', rename('spacing/2', 'space/200'))
            + cell('②', '글자 스타일', '캔버스 빈 곳 클릭 → 오른쪽 Text styles', '글자 스타일 이름 + 크기 · 굵기', rename('caption', 'body/small'))
            + cell('③', '레이어 패널', '화면 왼쪽 Layers 목록', '레이어(칸 · 글자) 이름', rename('actions', 'button-group'))
            + cell('④', '속성', '부품 세트 선택 → 오른쪽 Properties', '속성 이름 · 값 이름', rename('Type', 'variant'))
            + '</div>')
    fig = ('<div style="display:grid;grid-template-columns:70px 1fr 90px;gap:4px;padding:8px 8px 0;font-size:11px;text-align:center">'
           f'<div style="border:2px solid {PLACE["레이어 패널"][0]};border-radius:4px;height:70px;padding-top:4px;color:{PLACE["레이어 패널"][0]}">③ Layers</div>'
           f'<div style="border:1px dashed #D1D5DB;border-radius:4px;height:70px;padding-top:4px;color:{SUB};position:relative">캔버스'
           f'<div style="position:absolute;left:12px;top:22px;border:2px solid {PLACE["변수 창"][0]};border-radius:4px;background:#fff;padding:2px 6px;color:{PLACE["변수 창"][0]}">① Variables 창</div></div>'
           f'<div style="display:flex;flex-direction:column;gap:4px"><div style="border:2px solid {PLACE["속성"][0]};border-radius:4px;height:33px;color:{PLACE["속성"][0]}">④ Properties</div>'
           f'<div style="border:2px solid {PLACE["글자 스타일"][0]};border-radius:4px;height:33px;color:{PLACE["글자 스타일"][0]}">② Text styles</div></div></div>')
    return win('Figma 화면 — 이름이 사는 4군데', fig + grid)

# ───────────── ⓐ 컬렉션 이름
@mini('var_collections')
def var_collections():
    left = (row('<b>Collections</b>')
            + row('Primitives', '그대로')
            + row(rename('Segmantic', 'Semantic'), hl=True, note='더블클릭')
            + row('Size', '그대로'))
    return win('① 변수 창 (Variables) — 왼쪽 컬렉션 목록', left, '변수 창')

# ───────────── ⓑ Size 변수
@mini('var_size')
def var_size():
    b = (row('<b>Name</b>', '<b>Value</b>')
         + row(rename('spacing/1', 'space/100'), '4', hl=True, note='이름 칸 더블클릭')
         + row(rename('spacing/2', 'space/200'), '8')
         + row(rename('spacing/4', 'space/400'), '16')
         + row(rename('radius/md', 'radius/200'), '8')
         + row(rename('border/width', 'border-width/default'), '2'))
    return win('① 변수 창 › Size 컬렉션 — 값을 보고 이름을 정한다', b, '변수 창') + caption('이름 숫자 = 값 ÷ 4 × 100 (8 → 200, 16 → 400). 값 칸은 건드리지 않는다')

# ───────────── ⓒ Primitives 그룹
@mini('var_groups')
def var_groups():
    groups = (row('<b>Groups</b>')
              + row('All')
              + row(f'<span style="color:{OLD}">color</span> <span style="color:{SUB};font-size:11px">(끌어낸 뒤 빈 그룹 삭제)</span>', indent=0)
              + row('green', indent=1, note='끌어서 All 아래로')
              + row(rename('netral', 'gray'), indent=1, hl=True, note='더블클릭'))
    rows = (row('<b>Name</b>', '<b>Value</b>')
            + row(rename('green/50', 'green/300'), sw('D2E077') + 'D2E077', hl=True)
            + row(rename('green/100', 'green/400'), sw('A4C263') + 'A4C263')
            + row(rename('green/200', 'green/500'), sw('6DC458') + '6DC458'))
    return (win('① 변수 창 › Primitives — 왼쪽 Groups', groups, '변수 창')
            + win('① 변수 창 › Primitives — 오른쪽 이름 칸', rows, '변수 창')
            + caption('밝을수록 작은 숫자. 값(색)은 그대로라 Semantic 쪽 연결도 그대로 따라온다'))

# ───────────── ⓓ Semantic 변수 이름 + 새로 만들기
@mini('var_color')
def var_color():
    b = (row('<b>Name</b>', '<b>Value</b>')
         + row(rename('bg/screen/screen', 'background/default/default'), sw('C49A6C'), hl=True, note='더블클릭')
         + row(rename('border/strong', 'border/default/default'), sw('645552'))
         + row(rename('status/error', 'border/danger/default'), sw('CF4843')))
    return win('① 변수 창 › Semantic 컬렉션 — 이름만 바꾼다', b, '변수 창') + caption('값 칸(색 동그라미)은 누르지 않는다 → 가리키던 색이 그대로 남는다')

@mini('var_create')
def var_create():
    b = (row('<b>Name</b>', '<b>Value</b>')
         + row(f'<span style="color:{NEW};font-weight:700">background/danger/default</span>', sw('CF4843') + 'red/500', hl=True, note='새로 만듦')
         + f'<div style="padding:6px 8px;color:{BLUE};font-weight:700">+ Create variable</div>')
    fill = (row('<b>Fill</b>')
            + row(sw('CF4843') + 'background/danger/default', '⁘', hl=True, note='점 4개 아이콘'))
    return (win('① 변수 창 › Semantic — 맨 아래 + Create variable → Color', b, '변수 창')
            + win('④ 오른쪽 Design 패널 — 삭제 버튼(Type=danger) 선택 뒤 Fill 칸', fill, '속성'))

# ───────────── ⓔ-1 글자 스타일
@mini('text_style_edit')
def text_style_edit():
    lst = (row('<b>Text styles</b>')
           + row('Aa ' + rename('subheading', 'heading/medium'), hl=True, note='오른쪽 버튼 → Edit style')
           + row('Aa ' + rename('body/base', 'body/medium'))
           + row('Aa ' + rename('caption', 'body/small'))
           + row('Aa ' + rename('button', 'label/medium')))
    def fld(k, v):
        return (f'<div style="display:flex;gap:6px;align-items:center;padding:3px 8px"><span style="width:76px;color:{SUB}">{E(k)}</span>'
                f'<span style="flex:1;border:1.5px solid {BLUE};border-radius:4px;padding:1px 6px;font-weight:700;color:{NEW}">{E(v)}</span></div>')
    edit = fld('Name', 'heading/medium') + fld('Size', '20') + fld('Line height', '28') + fld('Weight', 'Bold')
    return (win('② 캔버스 빈 곳 클릭 → 오른쪽 Text styles', lst, '글자 스타일')
            + win('② Edit style 창 — 이름과 값 4칸을 표대로', edit, '글자 스타일')
            + caption('이름만 바꾸면 크기는 예전 값이 남는다 → Size · Line height · Weight도 같은 창에서 맞춘다'))

# ───────────── ⓔ-2 toast · dialog 안 레이어
@mini('layer_dialog')
def layer_dialog():
    b = (row(ic('comp') + 'toast', note='그대로')
         + row(ic('comp') + 'dialog ▾', hl=False)
         + row(ic('frame') + rename('actions', 'button-group'), indent=1)
         + row(ic('text') + rename('할 일을 삭제할까요?', 'title'), indent=1, hl=True, note='질문 문장')
         + row(ic('text') + rename('‘치킨 먹기’가 사라져요.', 'description'), indent=1, note='설명 문장'))
    return win('③ 레이어 패널 (화면 왼쪽 Layers)', b, '레이어 패널') + caption('T 줄 = 글자 레이어. Figma가 입력한 문장을 이름으로 붙여 둔 것 → 이름만 바꾸고 화면 글자는 그대로')

# ───────────── ⓔ-3 화면 레이어
@mini('layer_screens')
def layer_screens():
    b = (row(ic('frame') + '수정-기본 ▾')
         + row(ic('frame') + 'content ▾', indent=1)
         + row(ic('inst') + rename('field', 'text-field'), indent=2, hl=True, note='4개 Ctrl+클릭 → Ctrl+R')
         + row(ic('frame') + '목록 ▾')
         + row(ic('frame') + 'content ▾', indent=1)
         + row(ic('inst') + rename('행-1', 'item-1'), indent=2, note='더블클릭')
         + row(ic('inst') + rename('행-2', 'item-2'), indent=2))
    return win('③ 레이어 패널 — ‘화면’ 페이지', b, '레이어 패널')

# ───────────── ⓕ 속성 이름
@mini('props_rename')
def props_rename():
    p = (row('<b>Properties</b>')
         + row(rename('Type', 'variant'), 'primary · secondary · tertiary · danger', hl=True, note='줄 클릭')
         + row(rename('State', 'state'), 'default · hover …')
         + row(rename('Label', 'label'), 'T'))
    def fld(k, v):
        return (f'<div style="display:flex;gap:6px;align-items:center;padding:3px 8px"><span style="width:60px;color:{SUB}">{E(k)}</span>'
                f'<span style="flex:1">{v}</span></div>')
    pop = fld('Name', rename('Type', 'variant')) + fld('Values', rename('Primary', 'primary') + '<br>' + rename('Secondary', 'secondary') + '<br>' + rename('Tertiary', 'tertiary'))
    return (win('④ button 세트 선택 → 오른쪽 Design 패널 Properties', p, '속성')
            + win('④ 뜨는 창 — 이름과 값 이름', pop, '속성'))

# ───────────── 1단계 결과 모습
def _card(inner, border='#645552', bg='#F3E5C2', w=300):
    return f'<div style="width:{w}px;max-width:100%;border:2px solid {border};border-radius:8px;background:{bg};padding:10px;display:flex;flex-direction:column;gap:8px;font-size:12px">{inner}</div>'
def _lbl(name):
    return f'<span style="font-size:10px;color:{BLUE};font-weight:700">{E(name)}</span>'

@mini('rule_row')
def rule_row_fig():
    r = (f'<div style="border:1px dashed {BLUE};padding:4px;display:flex;gap:16px">{_lbl("rule-row")}'
         '<span style="width:96px;font-weight:700">언제 쓰나</span><span style="flex:1">화면의 행동(저장 · 추가 · 삭제)</span></div>')
    return win('캔버스 — 다 만들면 (가로로 두 글자)', f'<div style="padding:8px">{r}</div>', '캔버스')

@mini('dodont')
def dodont_fig():
    def btn(t, prim):
        return (f'<span style="display:inline-block;padding:4px 10px;border-radius:6px;border:1.5px solid #645552;'
                f'background:{"#6DC458" if prim else "#F3E5C2"};color:{"#fff" if prim else "#1F2937"};font-weight:700">{t}</span>')
    do = f'<div style="border:1px solid #D1D5DB;border-radius:6px;padding:6px;background:#fff">{_lbl("do")}<div>○ 맞는 예</div><div style="display:flex;gap:6px;margin:4px 0">{btn("취소",0)}{btn("저장",1)}</div><div>primary는 한 화면에 하나</div></div>'
    dont = f'<div style="border:2px solid #CF4843;border-radius:6px;padding:6px;background:#fff">{_lbl("dont")}<div>✕ 틀린 예</div><div style="display:flex;gap:6px;margin:4px 0">{btn("확인",1)}{btn("저장",1)}</div><div>primary가 둘</div></div>'
    return win('캔버스 — 다 만들면 (dont만 빨간 테두리)', f'<div style="padding:8px;display:flex;flex-direction:column;gap:6px">{do}{dont}</div>', '캔버스')

@mini('guide_card')
def guide_card_fig():
    rows = ''.join(f'<div style="display:flex;gap:10px"><b style="width:70px">{a}</b><span>{b}</span></div>' for a, b in
                   [('언제 쓰나', '화면의 행동'), ('쓰지 않을 때', '이동만 할 때'), ('상태', 'default · hover …'), ('문구', '동사로')])
    inner = (f'{_lbl("button-guide")}<b style="font-size:15px">button 규칙</b>'
             f'<div style="border:1px dashed {BLUE};padding:4px;display:flex;flex-direction:column;gap:3px">{_lbl("rule-table")}{rows}</div>'
             f'<div style="border:1px dashed {BLUE};padding:4px;display:flex;gap:4px">{_lbl("examples")} do · dont</div>')
    return win('캔버스 — button-guide 완성 모습', f'<div style="padding:8px">{_card(inner)}</div>', '캔버스')

@mini('settings_screen')
def settings_fig():
    def r(t):
        return (f'<div style="display:flex;align-items:center;gap:8px;border:1px dashed {BLUE};padding:6px">{_lbl("settings-row")}'
                f'<span style="flex:1">{t}</span><span style="width:40px;height:22px;border:2px solid #CF4843;border-radius:4px"></span></div>')
    inner = (f'<div style="border:1px dashed {BLUE};padding:4px;display:flex;gap:6px;align-items:center">{_lbl("header")}<b>←</b><b style="font-size:15px">설정</b></div>'
             f'<div style="display:flex;flex-direction:column;gap:6px">{r("알림")}{r("완료한 할 일 숨기기")}</div>')
    return win('캔버스 — 설정 화면 완성 모습 (빨간 칸 = 아직 없는 toggle)', f'<div style="padding:8px">{_card(inner, bg="#C49A6C", w=230)}</div>', '캔버스')

# ═════════════ 11/24 · 11/25 그림 ═════════════
PLACE.setdefault('Prototype 탭', ('#BE185D', '#FCE7F3'))

def _phone(title, rows, w=150, extra='', fs=11):
    """작은 휴대폰 화면: rows = [(체크, 글자, 줄긋기, 강조)]"""
    r = ''
    for chk, t, strike, hl in rows:
        box = (f'<span style="display:inline-grid;place-items:center;width:14px;height:14px;border:2px solid #6DC458;border-radius:3px;'
               f'background:{"#6DC458" if chk else "#fff"};color:#fff;font-size:10px">{"✓" if chk else ""}</span>')
        st = 'text-decoration:line-through;color:#6B7280;' if strike else ''
        r += (f'<div style="display:flex;gap:6px;align-items:center;padding:5px 6px;border:1.5px solid {"#0D99FF" if hl else "#645552"};'
              f'border-radius:6px;background:#F3E5C2;margin-top:5px;white-space:nowrap">{box}<span style="{st}">{E(t)}</span></div>')
    return (f'<div style="width:{w}px;border:1px solid #9CA3AF;border-radius:10px;background:#C49A6C;padding:6px;font-size:{fs}px;position:relative;overflow:hidden;min-height:150px">'
            f'<div style="font-weight:700;color:#fff;font-size:10px">{E(title)}</div>{r}{extra}</div>')

def _arrow(t):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:10px;color:#BE185D;'
            f'text-align:center;min-width:44px">→<br>{t}</div>')

@mini('done_frames')
def done_frames():
    a = _phone('목록-미완료', [(0, '치킨 먹기', 0, 1), (0, '우유 사기', 0, 0), (0, '운동하기', 0, 0)], w=135)
    b = _phone('목록-완료됨', [(0, '우유 사기', 0, 0), (0, '운동하기', 0, 0), (1, '치킨 먹기', 1, 1)], w=135)
    body = f'<div style="display:flex;gap:4px;padding:8px;align-items:stretch">{a}{_arrow("item-1 누르면<br>Smart animate<br>Ease out<br>150ms")}{b}</div>'
    return win('캔버스 — 다 만들면 (파란 테두리 = item-1)', body, '캔버스') + caption('두 화면 모두 행 레이어 이름이 item-1 · item-2 · item-3 → 같은 이름끼리 자리를 옮겨 움직인다')

@mini('list_layers')
def list_layers():
    b = (row(ic('frame') + '목록 ▾')
         + row(ic('frame') + 'header ▸', indent=1)
         + row(ic('frame') + 'content ▾', indent=1)
         + row(ic('inst') + 'item-1', '치킨 먹기', indent=2, hl=True)
         + row(ic('inst') + 'item-2', '우유 사기', indent=2)
         + row(ic('inst') + rename('todo/row', 'item-3'), '운동하기', indent=2, note='이렇게 남았으면 더블클릭'))
    return win('레이어 패널 — ‘화면’ 페이지 목록', b, '레이어 패널')

@mini('type_settings')
def type_settings():
    ty = (row('<b>Typography</b>')
          + row('body/medium', '<span style="border:1.5px solid #0D99FF;border-radius:3px;padding:0 4px">⚙</span>', hl=True, note='Type settings'))
    pop = (row('<b>Basics</b> · <span style="color:#9CA3AF">Details</span>')
           + row('Decoration', '— &nbsp; U &nbsp; <span style="border:1.5px solid #0D99FF;border-radius:3px;padding:0 4px;text-decoration:line-through">S</span>', hl=True, note='Strikethrough'))
    return (win('오른쪽 Design 패널 — 치킨 먹기 글자 선택 뒤', ty, '속성')
            + win('뜨는 창 Type settings', pop, '속성'))

@mini('move_item')
def move_item():
    b = (row(ic('frame') + 'content ▾')
         + row(ic('inst') + 'item-2', '우유 사기', indent=1)
         + row(ic('inst') + 'item-3', '운동하기', indent=1)
         + f'<div style="height:0;border-top:2px solid #0D99FF;margin:0 8px 0 22px"></div>'
         + row(ic('inst') + 'item-1', '치킨 먹기', indent=1, hl=True, note='여기로 끌어 놓기'))
    return win('레이어 패널 — 목록-완료됨 content', b, '레이어 패널') + caption('파란 가로선이 item-3 아래에 보일 때 놓는다. content 밖으로 나가면 Ctrl+Z')

@mini('proto_interaction')
def proto_interaction():
    def fld(k, v, hl=False):
        return row(f'<span style="color:{SUB}">{E(k)}</span>', f'<b style="color:{NEW if hl else INK}">{E(v)}</b>', hl=hl)
    b = (fld('Trigger', 'On click') + fld('Action', 'Navigate to') + fld('도착(Destination)', '목록-완료됨', True)
         + fld('Animation', 'Smart animate', True) + fld('이징', 'Ease out') + fld('시간', '150ms', True))
    return win('Prototype 탭 › Interactions 줄을 눌러 뜨는 창', b, 'Prototype 탭')

@mini('after_delay')
def after_delay():
    def fld(k, v, hl=False):
        return row(f'<span style="color:{SUB}">{E(k)}</span>', f'<b style="color:{NEW if hl else INK}">{E(v)}</b>', hl=hl)
    b = (fld('Trigger', 'After delay · 1ms', True) + fld('Action', 'Navigate to') + fld('도착', '목록-삭제됨', True)
         + fld('Animation', 'Smart animate · Ease out · 200ms', True))
    return win('Prototype 탭 — 목록-삭제직후 Frame 선택 뒤 + 를 눌러 뜨는 창', b, 'Prototype 탭') + caption('Frame 자체에 거는 연결이라 안쪽 레이어는 아무것도 선택하지 않는다')

@mini('delete_flow')
def delete_flow():
    toast = lambda y: (f'<div style="position:absolute;left:6px;right:6px;top:{y}px;background:#F3E5C2;border:1.5px solid #645552;'
                       'border-radius:5px;padding:2px 4px;display:flex;gap:3px;justify-content:space-between;white-space:nowrap;font-size:7px;left:3px;right:3px"><span>삭제했어요</span><b>되돌리기</b></div>')
    a = _phone('목록-삭제직후', [(0, '우유 사기', 0, 0), (0, '운동하기', 0, 0)], w=100,
               extra=toast(170) + '<div style="position:absolute;left:6px;top:120px;font-size:8px;color:#fff">↓ toast는 화면 밖</div>', fs=9)
    b = _phone('목록-삭제됨', [(0, '우유 사기', 0, 0), (0, '운동하기', 0, 0)], w=100, extra=toast(122), fs=9)
    c = _phone('목록', [(0, '치킨 먹기', 0, 1), (0, '우유 사기', 0, 0), (0, '운동하기', 0, 0)], w=100, fs=9)
    body = (f'<div style="display:flex;gap:2px;padding:8px;align-items:stretch;font-size:10px">{a}{_arrow("1ms 뒤<br>Smart<br>Ease out<br>200")}'
            f'{b}{_arrow("되돌리기<br>Smart<br>Ease in<br>and out<br>250")}{c}</div>')
    return win('캔버스 — 확인창 ‘삭제’ 다음에 이어지는 3화면', body, '캔버스') + caption('목록-삭제직후는 사용자가 거의 못 보는 화면: toast 출발 자리만 화면 아래 바깥으로 둔다')

def _badge(n, bg, fg):
    return (f'<span style="display:inline-grid;place-items:center;width:20px;height:20px;border-radius:10px;background:#{bg};'
            f'color:#{fg};font-size:11px;font-weight:700;flex:none">{n}</span>')

@mini('annotation_variants')
def annotation_variants():
    v = [('action', '6DC458', 'FFFFFF', '누르면 어디로 · 몇 ms'), ('condition', '645552', 'F3E5C2', '입력 조건 · 기본값'),
         ('error', 'CF4843', 'FFFFFF', '오류 문구와 위치'), ('accessibility', '6B7280', 'FFFFFF', '라벨 · 누르는 크기')]
    rows_ = ''.join(f'<div style="display:flex;gap:6px;align-items:flex-start;padding:5px 8px;border-bottom:1px solid #F3F4F6">'
                    f'{_badge(i + 1, bg, fg)}<span style="flex:1">{E(d)}</span><span style="font-size:10px;color:{BLUE};font-weight:700">variant={k}</span></div>'
                    for i, (k, bg, fg, d) in enumerate(v))
    return win('캔버스 — annotation 세트 (variant 4개)', rows_, '캔버스') + caption('왼쪽 동그라미 = badge(안에 number 글자), 오른쪽 글 = description 글자')

@mini('annotation_props')
def annotation_props():
    p = (row('<b>annotation</b> ◇', note='Instance 선택')
         + row('variant', 'action ▾', hl=True)
         + row('number', '1')
         + row('description', '제목은 꼭 입력 · 최대 40자')
         + row('show description', '● 켬'))
    return win('오른쪽 Design 패널 — annotation Instance 속성', p, '속성') + caption('화면 위 번호 표시는 같은 부품에서 show description만 끈 것')

@mini('spec_done')
def spec_done():
    marks = (f'<div style="position:absolute;right:4px;top:30px">{_badge(1, "645552", "F3E5C2")}</div>'
             f'<div style="position:absolute;left:4px;top:30px">{_badge(8, "6B7280", "FFFFFF")}</div>'
             f'<div style="position:absolute;right:4px;top:62px">{_badge(2, "645552", "F3E5C2")}</div>'
             f'<div style="position:absolute;left:4px;bottom:28px">{_badge(6, "6DC458", "FFFFFF")}</div>'
             f'<div style="position:absolute;right:4px;bottom:28px">{_badge(5, "6DC458", "FFFFFF")}</div>')
    field = lambda t, y: f'<div style="position:absolute;left:26px;right:26px;top:{y}px;border:1.5px solid #645552;border-radius:5px;background:#fff;padding:2px 4px">{t}</div>'
    phone = (f'<div style="width:120px;height:170px;border:1px solid #9CA3AF;border-radius:10px;background:#C49A6C;position:relative;font-size:9px;flex:none">'
             f'<div style="padding:5px;color:#fff;font-weight:700">← 할 일 추가</div>{field("제목을 입력하세요", 30)}{field("09:00", 62)}'
             f'<div style="position:absolute;left:26px;right:26px;bottom:8px;display:flex;gap:4px"><span style="flex:1;background:#6B7280;color:#fff;border-radius:4px;text-align:center">취소</span>'
             f'<span style="flex:1;background:#6DC458;color:#fff;border-radius:4px;text-align:center">저장</span></div>{marks}</div>')
    notes = ''.join(f'<div style="display:flex;gap:4px;align-items:flex-start;margin-bottom:3px">{_badge(n, bg, fg)}<span>{E(t)}</span></div>'
                    for n, bg, fg, t in [(1, '645552', 'F3E5C2', '제목 필수 · 최대 40자'), (2, '645552', 'F3E5C2', '시간 기본값 없음'),
                                         (3, '645552', 'F3E5C2', '저장 버튼 늘 누를 수 있음'), (4, 'CF4843', 'FFFFFF', '빈 제목 오류 문구'),
                                         (5, '6DC458', 'FFFFFF', '저장 → 목록 맨 아래'), (6, '6DC458', 'FFFFFF', '취소 → 입력값 버림'),
                                         (7, '645552', 'F3E5C2', '빈 목록 문구'), (8, '6B7280', 'FFFFFF', '라벨 · 버튼 48')])
    body = (f'<div style="padding:8px"><div style="border:1px dashed {BLUE};border-radius:8px;background:#F3E5C2;padding:8px;display:flex;gap:10px;font-size:10px">'
            f'{phone}<div style="flex:1;min-width:0">{_lbl("notes")}{notes}</div></div></div>')
    return win('캔버스 — 명세-할 일 추가 완성 모습 (‘전달’ 페이지)', body, '캔버스') + caption('왼쪽 = 추가-기본 화면 + 번호 표시, 오른쪽 = notes(annotation 8개)')

# ═════════════ 11/27~ UI 따라 만들기 그림 ═════════════
def _shot(title, w=110, op=1.0, dashed=False, lock=False):
    """회색 덩어리로 그린 화면 (원본 캡처 · 내 화면 공통). 특정 앱 모양이 아니라 위치만 보여 준다."""
    bars = ''.join(f'<div style="height:{h}px;margin:{m}px 8px 0;border-radius:4px;background:{c}"></div>'
                   for h, m, c in ((10, 8, '#9CA3AF'), (22, 6, '#4B5563'), (26, 8, '#D1D5DB'), (26, 6, '#D1D5DB'), (26, 6, '#D1D5DB')))
    bd = '2px dashed #0D99FF' if dashed else '1px solid #9CA3AF'
    lk = '<span style="float:right">🔒</span>' if lock else ''
    return (f'<div style="width:{w}px;min-height:170px;border:{bd};border-radius:10px;background:#fff;opacity:{op};padding-bottom:8px">'
            f'<div style="font-size:9px;color:#374151;padding:3px 6px;border-bottom:1px solid #E5E7EB">{E(title)}{lk}</div>{bars}</div>')

@mini('copy_canvas')
def copy_canvas():
    a = _shot('원본 (캡처 · 390)', lock=True)
    b = _shot('내 화면 ○○-기본 (Frame 390×844)', dashed=True)
    s1 = f'<div style="display:flex;gap:10px;padding:8px;align-items:flex-start">{a}{_arrow("④ 오른쪽에<br>새로 만듦")}{b}</div>'
    over = (f'<div style="position:relative;width:110px;height:200px;margin:8px auto">'
            f'<div style="position:absolute;inset:0">{_shot("원본", lock=True)}</div>'
            f'<div style="position:absolute;left:4px;top:3px">{_shot("내 화면 50%", op=.5, dashed=True)}</div></div>')
    return (win('캔버스 — ①~④ 다 하면 (나란히)', s1, '캔버스')
            + win('캔버스 — ⑤ 겹쳐 보기 (내 화면 투명도 50%)', over, '캔버스')
            + caption('어긋난 만큼 두 겹으로 보인다. 여백 → 간격 → 글자 순서로 맞춘다'))

# ───────────── 11/25 전체 흐름 한 장 — 다 만든 예시
@mini('flow_example')
def flow_example():
    groups = [
        ('Discover', '넓게 조사', '#1D4ED8', '#DBEAFE', [('조사', '인터뷰 메모 · 관찰 기록', '나와 팀 → 진짜 문제 찾기', '')]),
        ('Define', '좁혀서 정하기', '#1D4ED8', '#DBEAFE', [('문제 정의', '문제 정의 1장 · 성공 기준', '팀 · 기획자 → 무엇을 풀지', '')]),
        ('Develop', '넓게 만들어 보기', '#047857', '#D1FAE5', [
            ('아이디어', '스케치 · 비교표', '팀 → 어느 안으로 갈지', ''),
            ('설계(와이어)', '흐름도 · 와이어', '기획자 · 개발자 → 화면 순서', ''),
            ('화면 완성', '디자인 시안 · 컴포넌트', '개발자 → 만들 화면', ''),
            ('테스트', '테스트 결과 · 문제 목록', '팀 → 무엇을 고칠지', '')]),
        ('Deliver', '좁혀서 완성', '#047857', '#D1FAE5', [
            ('개발 전달', '명세 · 주석', '개발자 → 그대로 구현', ''),
            ('출시·측정', '바뀐 점 공지 · 측정 결과', '사용자 · 팀 → 잘 됐는지', '')]),
    ]
    def dia(l, r, fg, bg):
        half = lambda t: (f'<div style="flex:1;display:grid;place-items:center;font-size:11px;font-weight:700;color:{fg}">{E(t)}</div>')
        return (f'<div style="position:relative;width:150px;height:60px">'
                f'<div style="position:absolute;left:52px;top:7px;width:46px;height:46px;transform:scale(2.2,.9) rotate(45deg);'
                f'background:{bg};border:1.5px solid {fg}"></div>'
                f'<div style="position:absolute;inset:0;display:flex">{half(l)}<div style="width:0;border-left:1.5px dashed {fg};margin:6px 0"></div>{half(r)}</div></div>')
    svg = (f'<div style="display:flex;justify-content:center;gap:4px;padding:8px 0 4px">'
           f'{dia("Discover", "Define", "#1D4ED8", "#DBEAFE")}{dia("Develop", "Deliver", "#047857", "#D1FAE5")}</div>'
           f'<div style="display:flex;justify-content:space-around;font-size:11px;color:{SUB};padding:4px 10px 6px">'
           '<span>넓힘 → 좁힘 (문제)</span><span>넓힘 → 좁힘 (해결)</span></div>')
    rows = ''
    for g, gk, fg, bg, stages in groups:
        rows += (f'<div style="margin:6px 8px 0;padding:3px 8px;border-radius:6px;background:{bg};color:{fg};font-weight:700;font-size:12px">'
                 f'{E(g)} · {E(gk)}</div>')
        for name, doc, who, date in stages:
            rows += (f'<div style="display:flex;gap:6px;margin:4px 8px 0 16px;padding:5px 7px;border:1px solid {LINE};border-left:3px solid {fg};border-radius:6px">'
                     f'<div style="flex:1"><b>{E(name)}</b><div style="font-size:12px;color:{INK}">📄 {E(doc)}</div>'
                     f'<div style="font-size:12px;color:{SUB}">👀 {E(who)}</div></div>'
                     f'<div style="font-size:11px;color:{SUB};white-space:nowrap">{E(date)}</div></div>')
    return (win('예시 — 다 만든 흐름 한 장', svg + rows + '<div style="height:8px"></div>', '캔버스')
            + caption('📄 그 단계에서 나오는 문서 · 👀 누가 읽고 무엇을 정하나 — 실무에서 흔한 예'))

# ───────────── 11/25 읽는 사람별 문서 3장 — 다 만든 예시
def _board(name, who, body):
    return (f'<div style="margin:6px 8px;border:1px solid #D1D5DB;border-radius:8px;background:#fff">'
            f'<div style="display:flex;justify-content:space-between;padding:4px 8px;background:#F3F4F6;border-bottom:1px solid {LINE};font-size:12px">'
            f'<b>{E(name)}</b><span style="color:{SUB}">읽는 사람: {E(who)}</span></div><div style="padding:6px 8px;font-size:12px">{body}</div></div>')
def _kv(rows):
    return ''.join(f'<div style="display:flex;gap:6px;padding:2px 0;border-bottom:1px dashed {LINE}"><span style="width:52px;color:{SUB}">{E(k)}</span><span style="flex:1">{v}</span></div>' for k, v in rows)
def _btn(t, bg='#E5484D', fg='#fff'):
    return f'<span style="display:inline-block;padding:3px 12px;border-radius:6px;background:{bg};color:{fg};font-weight:700;font-size:11px">{E(t)}</span>'

@mini('doc3_example')
def doc3_example():
    f = _board('foundation · 기초 값', '디자이너 · 개발자', _kv([
        ('색', f'{sw("E5484D")} 삭제 버튼 #E5484D · {sw("2B2B2B")} 알림 바탕 #2B2B2B'),
        ('글자', '제목 20 Bold · 본문 14 Regular · 버튼 14 Bold'),
        ('간격', '화면 여백 16 · 할 일 줄 사이 8 · 버튼 안쪽 12'),
        ('모서리', '버튼 8 · 확인창 12 · 알림 12')]))
    c = _board('components · button', '디자이너 / 개발자 칸을 나눔',
        f'<div style="font-weight:700;margin-bottom:2px">디자이너 칸</div>'
        + _kv([('언제', '되돌릴 수 없는 동작(삭제)에만 빨간 버튼'), ('안 쓸 때', '저장 · 확인 같은 보통 동작'),
               ('○ / ✕', f'○ {_btn("삭제")} &nbsp; ✕ {_btn("확인")} ← 무엇을 하는지 모름')])
        + f'<div style="font-weight:700;margin:6px 0 2px">개발자 칸</div>'
        + _kv([('기본', '바탕 #E5484D · 글자 #FFFFFF · 높이 40'), ('누름', '내 파일에 없으면 ‘없음’'), ('비활성', '내 파일에 없으면 ‘없음’')]))
    shot = lambda t: f'<div style="width:70px;height:96px;border:1px solid #9CA3AF;border-radius:6px;background:#F3F4F6;font-size:9px;color:{SUB};padding:3px">{E(t)}</div>'
    p = _board('patterns · 삭제 흐름', '새 팀원 · 기획자',
        f'<div style="display:flex;gap:6px;margin-bottom:4px">{shot("삭제-확인창 50%")}{shot("목록-삭제됨 50%")}</div>'
        + _kv([('규칙 1', '삭제는 바로 지우지 않고 확인창을 띄운다'), ('규칙 2', '지운 뒤 알림은 화면 아래 · 4초'), ('규칙 3', '되돌리기 → 원래 자리로 돌아온다')]))
    return (win('예시 — 다 만든 문서 3장 (흰 판 3개)', f + c + p + '<div style="height:4px"></div>', '캔버스')
            + caption('숫자는 예시다. 내 화면에서 레이어를 클릭해 오른쪽 Design 패널에서 읽은 값으로 적는다'))

@mini('discard_example')
def discard_example():
    d = (f'<div style="margin:10px auto;width:220px;border-radius:12px;background:#fff;border:1px solid #D1D5DB;padding:12px;box-shadow:0 2px 6px rgba(0,0,0,.1)">'
         f'<div style="font-weight:700;font-size:13px">수정한 내용을 버릴까요?</div>'
         f'<div style="font-size:11px;color:{SUB};margin:2px 0 10px">버리면 되돌릴 수 없어요.</div>'
         f'<div style="display:flex;gap:6px">{_btn("취소", "#E5E7EB", "#111")}{_btn("버리기")}</div></div>')
    return (win('만들 것 — 수정 취소 확인창 (삭제 확인창과 같은 모양)', d, '캔버스')
            + caption('색 · 글자 · 간격 · 모서리를 원래 화면이 아니라 문서 3장만 보고 고른다'))

# ═════════════ 11/28 (11/26 밤 점검) ═════════════
@mini('grid_settings')
def grid_settings():
    p = (row('<b>Layout guide</b>', '+')
         + row('<span style="color:#E11D48">▦</span> Columns 4 (Stretch)', '👁', hl=True, note='앞 격자 아이콘 클릭')
         + '<div style="margin:6px 8px 8px;border:1px solid #D1D5DB;border-radius:6px;overflow:hidden">'
         + row('<b>Layout guide settings</b>')
         + row('종류 칸', 'Grid ▾ → <b>Columns</b>', hl=True, note='①')
         + row('Count', '<b>4</b>', note='②')
         + row('Type', 'Stretch ▾ (그대로)', note='③')
         + row('Margin', '<b>16</b> (⑤에서 잰 값)', note='④')
         + row('Gutter', '<b>16</b>', note='④')
         + '</div>')
    return win('오른쪽 Design 패널 › Layout guide 칸 (Frame 선택했을 때)', p, '캔버스') + caption('Margin · Gutter 칸은 Type이 Stretch일 때만 보인다. 숨기기 · 보이기 Shift+G')

@mini('type_compare')
def type_compare():
    def ph(title, lines, grid=False):
        g = ''.join(f'<div style="position:absolute;top:18px;bottom:0;left:{8 + i*26}px;width:20px;background:rgba(225,29,72,.10)"></div>' for i in range(4)) if grid else ''
        t = ''.join(f'<div style="font-size:{s}px;font-weight:{w};color:{c};margin:3px 8px 0;white-space:nowrap;position:relative">{E(x)}'
                    f'<span style="font-size:8px;color:#BE185D;font-weight:700;margin-left:3px">{lv}</span></div>' for x, s, w, c, lv in lines)
        return (f'<div style="width:112px;height:190px;border:1px solid #9CA3AF;border-radius:10px;background:#fff;position:relative;overflow:hidden;flex:none">'
                f'<div style="font-size:9px;padding:3px 6px;border-bottom:1px solid #E5E7EB;color:{SUB}">{E(title)}</div>{g}'
                f'<div style="height:52px;margin:6px 8px 0;border-radius:4px;background:#E5E7EB;position:relative"></div>{t}</div>')
    a = ph('분석-원본 (그리드)', [('브랜드명', 9, 400, SUB, '1'), ('상품 이름 두 줄', 11, 700, INK, '2'), ('15%', 12, 700, '#E11D48', '3'), ('29,900원', 13, 700, INK, '4'),
                              ('무료배송', 9, 700, '#2563EB', '5'), ('리뷰 1,204', 9, 400, SUB, '1')], grid=True)
    b = ph('재구성-단계줄임', [('브랜드명', 9, 400, SUB, '1'), ('상품 이름 두 줄', 11, 700, INK, '2'), ('15%', 13, 700, '#E11D48', '3'), ('29,900원', 13, 700, INK, '3'),
                               ('무료배송', 9, 400, '#2563EB', '1'), ('리뷰 1,204', 9, 400, SUB, '1')])
    body = f'<div style="display:flex;gap:6px;padding:8px;align-items:center">{a}{_arrow("비슷한<br>두 단계를<br>하나로")}{b}</div>'
    return (win('예시 — 글자 단계 5개 → 3개 (빨간 띠 = 4열 그리드)', body, '캔버스')
            + caption('분홍 숫자 = 글자 단계. 그림은 예시 모양이다. 내 캡처에서 직접 센다'))

@mini('fp_annotation')
def fp_annotation():
    lay = (row(ic('comp') + '<b>annotation</b>', '→ 가로 · Gap 8')
           + row(ic('frame') + 'badge', '24×24 · 가운데', indent=1)
           + row(ic('text') + 'number', '14 Bold · 흰색', indent=2)
           + row(ic('text') + 'description', '14 · W 260', indent=1))
    look = (f'<div style="display:flex;gap:8px;align-items:flex-start;padding:8px;border-top:1px solid {LINE}">'
            f'{_badge(1, "3A7D44", "FFFFFF")}<span style="font-size:12px">[동작] 삭제 → 확인창이 가운데 뜨고 뒤는 어두워진다</span></div>')
    return win('레이어 패널 — annotation 구조와 모양', lay + look, '레이어 패널')

@mini('fp_spec_done')
def fp_spec_done():
    def scr(title, inner, marks):
        m = ''.join(f'<div style="position:absolute;{pos}">{_badge(n, "3A7D44", "FFFFFF")}</div>' for n, pos in marks)
        return (f'<div style="width:78px;height:130px;border:1px solid #9CA3AF;border-radius:8px;background:#fff;position:relative;font-size:8px;flex:none">'
                f'<div style="padding:3px 4px;color:{SUB}">{E(title)}</div>{inner}{m}</div>')
    btn = lambda t, c, y: f'<div style="position:absolute;left:6px;right:6px;top:{y}px;background:{c};color:#fff;border-radius:3px;text-align:center;padding:2px 0">{E(t)}</div>'
    a = scr('상세', btn('삭제', '#E5484D', 104), [(1, 'right:-6px;top:96px'), (7, 'left:-6px;top:96px')])
    b = scr('삭제-확인창', btn('취소', '#9CA3AF', 104).replace('right:6px', 'right:42px') + btn('삭제', '#E5484D', 104).replace('left:6px', 'left:42px'),
            [(2, 'left:-6px;top:84px'), (3, 'right:-6px;top:84px'), (8, 'right:-6px;top:112px')])
    c = scr('목록-삭제됨', '<div style="position:absolute;left:4px;right:4px;top:100px;background:#2B2B2B;color:#fff;border-radius:3px;padding:2px 3px">삭제했어요 <b style="color:#7BD88F">되돌리기</b></div>',
            [(4, 'left:-6px;top:96px'), (5, 'right:-6px;top:96px'), (6, 'left:-6px;top:60px')])
    notes = ''.join(f'<div style="display:flex;gap:3px;align-items:center;margin-bottom:2px">{_badge(n, "3A7D44", "FFFFFF")}<span>{E(t)}</span></div>'
                    for n, t in [(1, '삭제 → 확인창'), (2, '취소 · 바깥 → 닫힘'), (3, '삭제 → 알림 250ms'), (4, '4초 뒤 사라짐'),
                                 (5, '되돌리기 → 원래 자리'), (6, '마지막 1개 → 빈 문구'), (7, '높이 48 · 글자 16'), (8, '빨강 + 글자')])
    body = (f'<div style="padding:8px;display:flex;flex-wrap:wrap;gap:8px;font-size:9px">{a}{b}{c}'
            f'<div style="flex:1;min-width:110px">{_lbl("notes")}{notes}</div></div>')
    return win('캔버스 — 전달 페이지 다 만든 모습', body, '캔버스') + caption('화면 위 번호 = notes의 같은 번호. 설명 글은 notes에만 쓴다')


# ───────────── 11/30 08:00 관찰 메모 — 잘 된 예시 (언제 지켜보고 언제 묻나)
@mini('observe_example')
def observe_example():
    rows = [('08:50', '지켜봄', '중심업무를 열고 시험 범위를 글자로 적음', '', ''),
            ('08:52', '지켜봄', '시험 앱을 열었다가 바로 닫음', '“이건 이따가…”', '? 왜 닫았나 → 나중에'),
            ('08:53', '지켜봄', '학생이 와서 질문 → 2분 응대', '', ''),
            ('08:56', '물어봄', '저장을 누르고 손이 멈춤(끝난 때)', '', '“아까 앱을 닫으셨는데 그때 무슨 생각이셨어요?”'),
            ('08:58', '마무리', '내가 본 순서를 말하고 맞는지 확인', '“네, 보통 그래요”', '')]
    head = ('<div style="display:grid;grid-template-columns:38px 44px 1fr;gap:4px;padding:4px 8px;'
            f'background:#F3F4F6;font-size:11px;font-weight:700;color:{SUB}"><span>시각</span><span>할 일</span><span>본 행동 · 한 말 · 후속 질문</span></div>')
    body = ''
    for t, k, act, say, q in rows:
        col = {'지켜봄': ('#374151', '#F3F4F6'), '물어봄': ('#B45309', '#FEF3C7'), '마무리': ('#047857', '#D1FAE5')}[k]
        body += (f'<div style="display:grid;grid-template-columns:38px 44px 1fr;gap:4px;padding:4px 8px;border-top:1px solid {LINE};font-size:12px">'
                 f'<span style="color:{SUB}">{t}</span><span>{chip(k, *col)}</span><span>{E(act)}'
                 + (f'<div style="color:#1D4ED8">{E(say)}</div>' if say else '')
                 + (f'<div style="color:#B45309">{E(q)}</div>' if q else '') + '</span></div>')
    return (win('예시 — 선생님이 시험 정보 올리는 10분 관찰 메모', head + body, '앱 기입표')
            + caption('궁금한 것은 ‘?’로 적어 두고, 일이 끝나 손이 멈출 때 묻는다. 예시 내용은 지어낸 것이다'))

# ───────────── 11/30 08:40 기준선 측정표 — 다 만든 모습 (탭 3개)
@mini('baseline_sheet')
def baseline_sheet():
    def tabs(on):
        return ('<div style="display:flex;gap:4px;padding:4px 8px;background:#F3F4F6;border-top:1px solid #E5E7EB;font-size:11px">'
                + ''.join(f'<span style="padding:1px 6px;border-radius:4px;{"background:#fff;font-weight:700;color:#047857" if t == on else "color:#6B7280"}">{E(t)}</span>'
                          for t in ('정의', '내 일(매일)', '관찰(올리기)', '관찰(동료)')) + '</div>')
    def grid(cols, rows):
        h = ''.join(f'<span style="font-weight:700;color:{SUB}">{E(c)}</span>' for c in cols)
        r = ''.join(''.join(f'<span>{E(v)}</span>' for v in row) for row in rows)
        return (f'<div style="display:grid;grid-template-columns:repeat({len(cols)},1fr);gap:3px 4px;padding:6px 8px;font-size:10px;line-height:1.3">{h}{r}</div>')
    a = grid(['날짜', '시험 수', '답안지 없이', '1개 시간 (있음 · 없음)', '단계 수', '늦게'],
             [['11/27', '○', '○', '○분 · ○분', '○', '○'], ['', '', '', '', '', '']])
    b = grid(['시각', '한 일(단계)', '도구', '바뀜', '멈춤 · 물음'],
             [['○:○', '중심업무 열기', '중심업무', '', ''], ['○:○', '시험 앱 열기', '시험 앱', '○', ''], ['합계', '단계 ○', '', '○번', '']])
    return (win('스프레드시트 — 내 일(매일) 탭', a + tabs('내 일(매일)'), '앱 기입표')
            + win('스프레드시트 — 관찰(올리기) 탭', b + tabs('관찰(올리기)'), '앱 기입표')
            + caption('○ 칸은 내가 잰 숫자를 넣는 자리다. 그림은 칸 일부만 줄여 그렸다 — 칸 이름은 카드 ② · ④대로. 정의 탭에는 1로 세는 기준이 들어간다'))

# ───────────── 11/30 22:00 키패드 레이어 구조
@mini('keypad_layers')
def keypad_layers():
    lay = (row(ic('frame') + '<b>keypad</b>', '↓ 세로 · Gap 0')
           + row(ic('frame') + 'keypad-row', '→ 가로 · Gap 0', indent=1)
           + row(ic('inst') + 'keypad-button ×3', 'W Fill', indent=2)
           + row(ic('frame') + 'keypad-row (×3 더)', 'Ctrl+D로 복제', indent=1))
    pad = ''.join(f'<span style="display:grid;place-items:center;height:22px">{E(k)}</span>' for k in '1 2 3 4 5 6 7 8 9 · 0 ←'.split())
    look = (f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px;padding:8px 30px;border-top:1px solid {LINE};font-size:13px;font-weight:700">{pad}</div>')
    return win('레이어 패널 — 키패드 다 만든 구조와 모양', lay + look, '레이어 패널')

# ───────────── 12/1 10:10 HTA 예시 (FigJam 스티키로 그린 모습)
@mini('hta_example')
def hta_example():
    def st(t, n='', red=False, bg='#FEF3C7'):
        bd = '1px solid #E5E7EB'
        if red: bg = '#FBCFE8'
        return (f'<div style="background:{bg};border:{bd};border-radius:4px;padding:4px 5px;font-size:10.5px;line-height:1.3;min-height:44px">'
                f'{E(t)}' + (f'<div style="color:{SUB};font-size:10px">{E(n)}</div>' if n else '') + '</div>')
    goal = (f'<div style="display:flex;justify-content:center;padding:8px 8px 0">'
            f'<div style="background:#DBEAFE;border:1px solid #93C5FD;border-radius:4px;padding:4px 10px;font-size:12px;font-weight:700">목표: 시험 정보 전하기</div></div>'
            f'<div style="text-align:center;color:{SUB};font-size:11px;line-height:1">│</div>')
    steps = (f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px;padding:0 8px 8px">'
             + st('1 중심업무에 범위 적기', 'P1-03')
             + st('2 답안지 폰으로 찍기', 'P1-06')
             + st('3 PC로 옮겨 앱에 올리기', 'P1-07 · 예상과 다름', red=True)
             + st('4 안 올린 날: 중심업무만', 'P1-09') + '</div>')
    return (win('예시 — FigJam CASE01 조사 › P1 HTA', goal + steps, '캔버스')
            + caption('파란 = 목표, 노랑 = 실제 단계(아래 작은 글자 = 근거 카드). 분홍 = 가설 2 예상과 다른 곳(스티키 색만 바꾼다). 내용은 지어낸 예시다'))

# ───────────── 12/4 08:00 과업 분석 틀 예시 (시트 HTA 탭 P1 칸을 목표 · 시작 · 단계 · 끝 · 계획으로 묶은 모습)
@mini('hta_parts_example')
def hta_parts_example():
    def bx(t, n='', bg='#FEF3C7', bd='#E5E7EB'):
        return (f'<div style="background:{bg};border:1px solid {bd};border-radius:4px;padding:4px 5px;font-size:10.5px;line-height:1.3;min-height:40px">'
                f'{E(t)}' + (f'<div style="color:{SUB};font-size:10px">{E(n)}</div>' if n else '') + '</div>')
    top = (f'<div style="display:flex;justify-content:center;padding:8px 8px 0">'
           f'<div style="background:#DBEAFE;border:1px solid #93C5FD;border-radius:4px;padding:4px 10px;font-size:12px;font-weight:700">목표: 시험 정보 올리기</div></div>'
           f'<div style="text-align:center;color:{SUB};font-size:11px;line-height:1.2">시작: 수업에서 시험을 냄 ↓</div>')
    steps = (f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px;padding:4px 8px">'
             + bx('1 시험 촬영', '질문 4') + bx('2~5 시험 찾기', '질문 1') + bx('6~14 시험 추가', '질문 1 · 4')
             + bx('15~19 업로드 확인', '질문 1 · 8') + '</div>')
    plan = (f'<div style="padding:0 8px 4px;font-size:10.5px"><span style="background:#E0E7FF;border-radius:3px;padding:1px 4px">계획</span> 그 반 시험이 이미 있으면 → 6~14 건너뜀</div>'
            f'<div style="padding:0 8px 8px">' + bx('끝: 언제 끝났다고 보나? → 표에 없음', bg='#FBCFE8') + '</div>')
    return (win('예시 — 시트 과업 분석(HTA) 탭 P1 순서를 틀에 맞춰 묶은 모습', top + steps + plan, '시트')
            + caption('파랑 = 목표, 노랑 = 단계 묶음(작은 글자 = 몇 번 질문 답), 보라 = 계획(순서를 정하는 규칙), 분홍 = 표에 없는 것. P1 칸 실제 내용을 묶은 예다'))

# ───────────── 12/5 09:00 정보가 많은 PC 화면 → 휴대폰 390 (다 만든 모습 예시)
@mini('dense_to_mobile')
def dense_to_mobile():
    # 왼쪽: PC 주 보기(7칸 표) — 회색 덩어리
    cols = ''
    ev = {1: [(18, 22)], 2: [(8, 14), (40, 16)], 4: [(26, 20)], 5: [(10, 12), (34, 12)]}
    for i in range(7):
        boxes = ''.join(f'<div style="position:absolute;left:2px;right:2px;top:{t}px;height:{h}px;background:#93C5FD;border-radius:2px"></div>'
                        for t, h in ev.get(i, []))
        cols += f'<div style="position:relative;flex:1;border-left:1px solid #E5E7EB;height:70px">{boxes}</div>'
    pc = (f'<div style="width:150px;border:1px solid #9CA3AF;border-radius:6px;background:#fff;font-size:9px">'
          f'<div style="padding:2px 5px;border-bottom:1px solid #E5E7EB;color:#374151">PC 주 보기 (캡처 · 원본)</div>'
          f'<div style="display:flex;padding:0 2px 3px">{cols}</div></div>')
    def li(t, a, b):
        return (f'<div style="display:flex;gap:5px;padding:3px 5px;border:1.5px dashed #0D99FF;border-radius:4px;margin:2px 4px;background:#fff">'
                f'<span style="color:{SUB}">{E(t)}</span><span><b>{E(a)}</b><br><span style="color:{SUB}">{E(b)}</span></span></div>')
    dt = lambda t: f'<div style="padding:3px 6px 0;color:{SUB};font-weight:700">{E(t)}</div>'
    ph = (f'<div style="width:150px;border:1px solid #9CA3AF;border-radius:10px;background:#F9FAFB;font-size:9px;padding-bottom:4px">'
          f'<div style="display:flex;justify-content:space-between;padding:4px 6px;border-bottom:1px solid #E5E7EB;font-weight:700;font-size:10px">'
          f'<span>12월 1주</span><span style="color:{BLUE}">오늘</span></div>'
          + dt('12월 1일 (화)') + li('14:30', '인터뷰 P1', '상담실') + dt('12월 2일 (수)') + li('09:00', '단어 시험', '3층 2반') + li('14:50', '인터뷰 P2', '상담실')
          + '</div>')
    top = f'<div style="display:flex;gap:6px;padding:8px;align-items:center">{pc}{_arrow("같은 정보를<br>390으로")}{ph}</div>'
    tree = (row(ic('frame') + '<b>일정 목록-기본</b>', '390 × 844')
            + row(ic('frame') + 'header', '가로 →', indent=1)
            + row(ic('frame') + 'content', '세로 ↓ · Fill', indent=1)
            + row(ic('text') + 'date-text', '12월 1일 (화)', indent=2)
            + row(ic('inst') + 'list-item', '시각 · 제목 · 장소', hl=True, indent=2)
            + row(ic('text') + 'date-text', '12월 2일 (수)', indent=2)
            + row(ic('inst') + 'list-item × 2', '', hl=True, indent=2))
    return (win('캔버스 — 다 만들면 (왼쪽 원본 · 오른쪽 새로 만든 화면)', top, '캔버스')
            + win('레이어 패널 — 같은 화면의 구조', tree, '레이어 패널')
            + caption('PC의 7칸 표가 휴대폰에서는 날짜별 목록이 된다. 파란 점선 = list-item 부품(◇ 같은 부품을 여러 번). 일정 내용은 지어낸 예시다'))

# ───────────── 12/5 13:00 지금 흐름(As-is) — 담당자별 3줄 그림 예시
@mini('asis_lanes_example')
def asis_lanes_example():
    def bx(t, n='', bg='#FFFFFF', bd='#9CA3AF'):
        return (f'<div style="background:{bg};border:1.5px solid {bd};border-radius:4px;padding:3px 4px;font-size:10px;line-height:1.25;min-width:52px">'
                f'{E(t)}' + (f'<div style="color:{SUB};font-size:9px">{E(n)}</div>' if n else '') + '</div>')
    ar = f'<span style="color:{SUB};font-size:11px">→</span>'
    red = f'<span style="color:#DC2626;font-weight:700;font-size:11px">→</span>'
    def lane(name, inner):
        return (f'<div style="display:flex;border-top:1px dashed #9CA3AF">'
                f'<div style="width:46px;flex:none;background:#F3F4F6;font-size:10px;font-weight:700;padding:4px">{E(name)}</div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:3px;align-items:center;padding:5px 4px">{inner}</div></div>')
    dia = ('<div style="width:26px;height:26px;transform:rotate(45deg);border:1.5px solid #7C3AED;background:#F3E8FF;margin:4px 6px;'
           'display:grid;place-items:center"><span style="transform:rotate(-45deg);font-size:8px">답지?</span></div>')
    t = lane('선생님', bx('시험 촬영', '1 · 질문 4') + ar + bx('시험 찾기', '2~5 · 질문 9') + ar + bx('시험 추가', '6~14 · 질문 9') + ar
             + bx('앱 꺼짐', '18 · 질문 9', bg='#FBCFE8', bd='#DB2777'))
    m = lane('나 (시험지)', bx('추가 시험 확인', '3') + ar + dia
             + bx('있음 4.1', '1분 8초') + bx('범위만 4.2', '3분 30초') + red + bx('중심업무만 4.4', '약 6분', bd='#DC2626') + bx('미기재 E', '학생이 와서'))
    c = lane('채점', bx('답지 보고 채점', '6.1') + bx('백지 답지 없음', '6.2 · 채점 막힘', bg='#FBCFE8', bd='#DB2777'))
    note = (f'<div style="font-size:10px;color:{SUB};padding:4px 6px 6px">선생님 ‘시험 추가’ → 내 ‘추가 시험 확인’으로 줄을 넘는 선 1개 = 정보가 넘어가는 곳</div>')
    return (win('예시 — FigJam CASE01 조사 › 지금 흐름 (줄 3개)', t + m + c + note, '캔버스')
            + caption('흰 상자 = 단계(작은 글자 = HTA 번호 · 근거), 보라 마름모 = 갈라지는 곳, 빨간 테두리 · 선 = 가장 오래 걸리는 길, 분홍 = 막히는 곳. 시트 HTA 탭 내용을 줄여 그린 예다'))

# ───────────── 12/7 어피니티 — 시트 가설 탭에서 묶는 모습 (F열 묶음 · H~K 묶음 정리)
@mini('affinity_sheet_example')
def affinity_sheet_example():
    def g(cols, rows, tmpl):
        h = ''.join(f'<span style="font-weight:700;color:{SUB}">{E(c)}</span>' for c in cols)
        r = ''
        for row_ in rows:
            for i, v in enumerate(row_):
                st = ''
                if isinstance(v, tuple): v, st = v
                r += f'<span style="{st}">{E(v)}</span>'
        return f'<div style="display:grid;grid-template-columns:{tmpl};gap:3px 5px;padding:6px 8px;font-size:10px;line-height:1.3">{h}{r}</div>'
    grp = 'background:#DBEAFE;border-radius:3px;padding:0 3px'
    idea = 'background:#F3F4F6;color:#6B7280;border-radius:3px;padding:0 3px'
    a = g(['행', '핵심 발견 (줄임)', '누구', 'G열 묶음'],
          [['13', '갤럭시에는 바로 찍기 기능이 없다', 'E', ('(내가 정함)', 'color:#9CA3AF')],
           ['15', '사진 확인 뒤 뒤로 가면 앱이 꺼진다', 'E', ('확인하려다 앱이 꺼져 다시 연다', grp)],
           ['18', '[추측] 답지 사진 칸을 맨 위로', '나', ('아이디어', idea)]],
          '22px 1fr 26px 1fr')
    b = g(['I 묶음 이름', 'J 줄 수', 'K 누구', 'L 표시'],
          [[('확인하려다 앱이 꺼져 다시 연다', grp), '1 (자동)', 'E', '1인 근거'],
           ['(내 묶음 2)', '', '', ''], ['(내 묶음 3)', '', '', '']],
          '1.6fr 44px 40px 1fr')
    return (win('시트 가설 탭 — 핵심 발견 줄마다 G열에 묶음 이름', a, '시트')
            + win('같은 탭 I~L열 — 묶음 정리 (J8칸 = 초점 질문)', b, '시트')
            + caption('파랑 = 한 묶음(같은 원인), 회색 = 해결 아이디어 줄(근거 수에 넣지 않음). 13행은 ‘사진’ 단어가 같아도 원인이 달라 다른 묶음이다. 묶음 하나만 예로 채웠다 — 나머지는 내가 정한다'))


@mini('problem_sheet_example')
def problem_sheet_example():
    def g(cols, rows, tmpl):
        h = ''.join(f'<span style="font-weight:700;color:{SUB}">{E(c)}</span>' for c in cols)
        r = ''.join(f'<span>{E(v)}</span>' for row_ in rows for v in row_)
        return f'<div style="display:grid;grid-template-columns:{tmpl};gap:3px 6px;padding:6px 8px;font-size:10px;line-height:1.35">{h}{r}</div>'
    a = g(['칸', '예 (시트 실제 줄로 쓴 후보 하나)'],
          [['I 후보', '갤럭시를 쓰는 E는 수업 사이에 올릴 때 사진첩을 거치고, 확인 뒤 앱이 꺼져 다시 열어야 해서 올리기를 미룬다'],
           ['J 영향', 'E 4분 · 18화면 · 멈춤 2 (관찰) ↔ A 2분 · 13화면 · 멈춤 1 (관찰)'],
           ['K 근거 줄', '13 · 15 · 17행 (E만)'],
           ['L 반례', '24행: 12/3 고친 뒤 E “잘 되고 편하다” · A(아이폰)는 바로 찍힘'],
           ['M 모르는 것', '고친 뒤 E가 실제로 더 올리는지 → 기준선 2주차(12/7~)로 확인']],
          '62px 1fr')
    return (win('시트 가설 탭 I20 아래 — 문제 후보 (12/8)', a, '시트')
            + caption('후보 하나 = 한 줄. 영향 숫자 뒤에 (관찰) · (말)을 붙여 어디서 나온 숫자인지 나눈다. 나머지 후보 2~4개는 내 묶음에서 내가 쓴다'))

# ───────────── 12/7 22:00 당근 채팅방 — 레이어 구조와 모양
@mini('chat_layers')
def chat_layers():
    lay = (row(ic('frame') + '<b>채팅방-기본</b>', '↓ 세로 · 390×844')
           + row(ic('frame') + 'header', '→ 가로 · W Fill', indent=1)
           + row(ic('frame') + 'content', '↓ 세로 · W · H Fill', indent=1)
           + row(ic('frame') + 'message-row', '→ 왼쪽 정렬 · W Fill', indent=2)
           + row(ic('inst') + 'chat-bubble', '상대 말', hl=True, indent=3)
           + row(ic('frame') + 'message-row', '→ 오른쪽 정렬 · W Fill', indent=2)
           + row(ic('inst') + 'chat-bubble', '내 말 · Fill만 바꿈', hl=True, indent=3)
           + row(ic('frame') + 'input-bar', '→ 가로 · W Fill', indent=1)
           + row(ic('frame') + 'text-field', 'W Fill', indent=2))
    def bub(t, right=False):
        bg = '#16A34A' if right else '#F3F4F6'; fg = '#fff' if right else INK
        j = 'flex-end' if right else 'flex-start'
        return (f'<div style="display:flex;justify-content:{j};border:1px dashed #C7D2FE;margin:2px 0">'
                f'<span style="background:{bg};color:{fg};border-radius:10px;padding:3px 8px;font-size:10px">{E(t)}</span></div>')
    look = (f'<div style="width:170px;margin:8px auto;border:1px solid #9CA3AF;border-radius:10px;overflow:hidden;font-size:10px">'
            f'<div style="padding:4px 6px;border-bottom:1px solid #E5E7EB;font-weight:700">상대 이름</div>'
            f'<div style="padding:4px 6px;min-height:90px">{bub("안녕하세요 아직 있나요?")}{bub("네 있어요", True)}{bub("몇 시에 가능하세요?")}{bub("7시요", True)}</div>'
            f'<div style="display:flex;gap:4px;align-items:center;padding:4px 6px;border-top:1px solid #E5E7EB">'
            f'<span style="width:14px;height:14px;border-radius:7px;background:#D1D5DB"></span>'
            f'<span style="flex:1;background:#F3F4F6;border-radius:10px;padding:2px 6px;color:#9CA3AF">메시지 보내기</span></div></div>')
    return (win('레이어 패널 — 다 만든 구조', lay, '레이어 패널')
            + win('캔버스 — 다 만든 모양 (점선 = message-row 폭)', look, '캔버스')
            + caption('말풍선 부품은 하나(◆ chat-bubble). 왼쪽 · 오른쪽은 감싼 줄 message-row의 정렬로, 내 말 색은 인스턴스 Fill만 바꾼다. 대화는 지어낸 예시다'))

# ───────────── 12/10 해결 아이디어 스케치 — 카드마다 결과 예시
def _paper(inner, w='100%'):
    return (f'<div style="width:{w};box-sizing:border-box;background:#FFFEF7;border:1px solid #D6D3C4;border-radius:3px;'
            f'padding:6px 8px;font-size:10.5px;line-height:1.45;font-family:inherit">{inner}</div>')

def _ph(lines, h=64, w=46):
    """손으로 대충 그린 휴대폰 화면 (lines = 화면 안 글자 줄)"""
    body = ''.join(f'<div style="border:1px solid #9CA3AF;border-radius:2px;padding:0 2px;margin:2px 0;font-size:7.5px;line-height:1.25;'
                   f'background:{bg}">{E(t)}</div>' for t, bg in lines)
    return (f'<div style="width:{w}px;height:{h}px;border:1.5px solid #374151;border-radius:6px;padding:4px 3px;box-sizing:border-box;'
            f'background:#fff;overflow:hidden;margin:0 auto">{body}</div>')

@mini('similar_app_memo_example')
def similar_app_memo_example():
    rows = [('카카오톡 사진 보내기', '사진을 고르면 그 자리에 바로 ‘전송’ 버튼이 뜬다 → 다른 화면으로 안 넘어간다'),
            ('당근 판매글 쓰기', '사진 · 제목 · 가격을 한 화면에서 위에서 아래로 채운다'),
            ('휴대폰 기본 캘린더', '새 일정을 누르면 오늘 날짜가 미리 골라져 있다')]
    body = ''.join(f'<div style="margin:2px 0"><b>{E(a)}</b><br><span style="color:{SUB}">{E(b)}</span></div>' for a, b in rows)
    return (win('예시 — 메모장 (앱마다 한 줄)', f'<div style="padding:6px 8px;font-size:11px;line-height:1.4">{body}</div>', '캔버스')
            + caption('캡처 3장 + 이 메모 3줄이면 끝. ③에서 아이디어가 막히면 이 방법을 가져다 그린다'))

@mini('hmw_paper_example')
def hmw_paper_example():
    q = [('시험 앱을 잊거나 미룬다', '어떻게 하면 선생님이 중심업무에 적을 때 시험 앱도 잊지 않고 올릴 수 있을까?'),
         ('반 · 날짜를 찾다 헤맨다', '어떻게 하면 선생님이 반과 날짜를 찾느라 헤매지 않고 바로 올릴 수 있을까?'),
         ('답지가 없으면 나와 L이 막힌다', '어떻게 하면 답지가 늦게 와도 나와 L이 시험 준비와 채점을 미루지 않을 수 있을까?')]
    inner = ''.join(f'<div style="margin:3px 0"><span style="color:{SUB};font-size:9.5px">문제 {i+1} · {E(p)}</span><br>'
                    f'<b>Q{i+1}. {E(t)}</b></div>' for i, (p, t) in enumerate(q))
    bad = (f'<div style="margin-top:5px;padding-top:4px;border-top:1px dashed #D6D3C4;font-size:9.5px">'
           f'<span style="color:#DC2626">✕ 어떻게 하면 <u>알림</u>으로 답지를 올리게 할까?</span> ← 답(알림)이 이미 정해져 있다</div>')
    return (win('예시 — 종이 맨 위에 적은 질문 3개', _paper(inner + bad), '캔버스')
            + caption('회색 작은 글자 = 사례 요약 5행에서 가져온 문제, 굵은 글자 = 종이에 적는 질문'))

@mini('crazy8_example')
def crazy8_example():
    cells = [
        ('오늘 수업 반이 맨 위', [('오늘 수업', '#DBEAFE'), ('중2 A반', '#fff'), ('중3 B반', '#fff'), ('전체 반 ▾', '#F3F4F6')]),
        ('내 반만 보기', [('내 반 4개', '#DBEAFE'), ('중2 A', '#fff'), ('중3 B', '#fff')]),
        ('올린 반은 체크', [('중2 A ✓', '#DCFCE7'), ('중3 B', '#fff'), ('고1 C ✓', '#DCFCE7')]),
        ('날짜는 오늘로 미리', [('사진', '#F3F4F6'), ('날짜: 오늘', '#DBEAFE'), ('올리기', '#1F2937')]),
        ('사진 먼저, 반은 나중', [('📷 찍기', '#F3F4F6'), ('반 고르기', '#fff'), ('끝', '#fff')]),
        ('최근 올린 반 다시', [('최근: 중2 A', '#DBEAFE'), ('다른 반', '#fff')]),
        ('반을 검색', [('🔍 중2', '#F3F4F6'), ('중2 A반', '#fff'), ('중2 B반', '#fff')]),
        ('한 화면에 다', [('반 ▾', '#fff'), ('날짜 ▾', '#fff'), ('사진 +', '#F3F4F6'), ('올리기', '#1F2937')]),
    ]
    grid = ''.join(
        f'<div style="border:1px dashed #B8B4A3;padding:4px 2px 3px;text-align:center">'
        f'<div style="font-size:8px;color:{SUB};text-align:left">{i+1}</div>'
        + _ph([(t, bg if bg != '#1F2937' else '#E5E7EB') for t, bg in ph])
        + f'<div style="font-size:8.5px;margin-top:2px;line-height:1.2">{E(name)}</div></div>'
        for i, (name, ph) in enumerate(cells))
    inner = (f'<div style="font-size:10px;font-weight:700;margin-bottom:4px">Q2. 반과 날짜를 헤매지 않고 바로 올리려면?</div>'
             f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:1px dashed #B8B4A3">{grid}</div>')
    return (win('예시 — A4 한 장, 질문 2를 8칸 채운 모습', _paper(inner), '캔버스')
            + caption('접은 선 = 점선 칸. 칸마다 1분, 휴대폰 화면 네모 + 글자 몇 개 + 아래 한 줄 이름. 이 정도로 대충 그리면 된다. 같은 방식으로 Q1 · Q3도 한 장씩'))

@mini('big_sketch_example')
def big_sketch_example():
    ph = (f'<div style="width:120px;border:2px solid #374151;border-radius:12px;padding:8px 6px;margin:0 auto;font-size:9.5px;line-height:1.3;background:#fff">'
          f'<div style="font-weight:700;margin-bottom:4px">답지 올리기</div>'
          f'<div style="border:1px solid #9CA3AF;border-radius:3px;padding:2px 4px;margin:3px 0;background:#DBEAFE">오늘 수업 반<br>중2 A ✓ · 중3 B</div>'
          f'<div style="border:1px solid #9CA3AF;border-radius:3px;padding:2px 4px;margin:3px 0">날짜: 오늘 (12/10)</div>'
          f'<div style="border:1px dashed #9CA3AF;border-radius:3px;height:34px;display:grid;place-items:center;margin:3px 0;color:{SUB}">📷 답지 사진</div>'
          f'<div style="background:#374151;color:#fff;border-radius:3px;text-align:center;padding:3px;margin-top:4px">올리기</div></div>')
    note = (f'<div style="margin-top:6px;font-size:10px"><b>이름:</b> 오늘 수업 반 먼저 (Q2 · 칸 1 + 3 + 4 합침)<br>'
            f'<b>무엇이 줄어드나:</b> 반 목록 스크롤과 날짜 고르는 화면 2개가 없어진다</div>')
    return (win('예시 — 새 종이에 크게 다시 그린 안 하나', _paper(ph + note), '캔버스')
            + caption('8칸 그림 몇 개를 합쳐도 된다. 화면 아래 두 줄(이름 · 무엇이 줄어드나)이 있으면 끝. 이렇게 3~4장'))

@mini('figjam_ideas_example')
def figjam_ideas_example():
    def card(t, s):
        return (f'<div style="display:flex;gap:5px;align-items:center;margin:3px 0">'
                f'<div style="width:46px;height:34px;background:#E5E7EB;border:1px solid #9CA3AF;display:grid;place-items:center;font-size:8px;color:{SUB}">종이 사진</div>'
                f'<div style="background:#FEF3C7;padding:3px 5px;font-size:9.5px;line-height:1.3">{E(t)}<br><span style="color:{SUB}">{E(s)}</span></div></div>')
    body = (f'<div style="margin:6px;border:1.5px solid #9CA3AF;border-radius:6px;padding:4px 6px">'
            f'<div style="font-size:10px;font-weight:700;color:{SUB}">아이디어</div>'
            + card('8칸 · Q1', '크레이지 8 한 장') + card('8칸 · Q2', '크레이지 8 한 장') + card('8칸 · Q3', '크레이지 8 한 장')
            + card('오늘 수업 반 먼저', 'Q2 · 반 · 날짜 화면 2개가 없어진다') + '</div>')
    return (win('예시 — FigJam ‘아이디어’ 섹션', body, '캔버스')
            + caption('왼쪽 = 올린 종이 사진, 오른쪽 노란 메모 = 이름 · 어느 질문인지. 8칸 3장 + 크게 그린 3~4장이 다 있으면 끝'))

# ───────────── 12/11 해결 방향 고르기 · 12/12 To-be · 화면 목록 (12/10 밤 점검) — 카드마다 결과 예시
def _grid(cols, rows, tmpl, fs=10):
    h = ''.join(f'<span style="font-weight:700;color:{SUB}">{E(c)}</span>' for c in cols)
    r = ''
    for row_ in rows:
        for v in row_:
            st = ''
            if isinstance(v, tuple): v, st = v
            r += f'<span style="{st}">{E(v)}</span>'
    return (f'<div style="display:grid;grid-template-columns:{tmpl};gap:3px 5px;padding:6px 8px;'
            f'font-size:{fs}px;line-height:1.3">{h}{r}</div>')

_PICK_COLS = ['안', '① 잊지 않게', '② 화면 5개 이하', '③ 1/8까지']
_PICK_ROWS = [
    ('반 목록형', '△ 목록에 ‘아직’이 보여 생각남', '○ 반 · 날짜 고르는 화면이 없음', '○ 지금 반 목록을 고쳐 씀', 'A'),
    ('만들기형', '△ 들어와야 보임', '△ 반은 한 번 고름', '○ 버튼 하나 더', 'B'),
    ('사진만 올리면 끝', '△', '○ 화면 2개', '× 사진에서 반 · 날짜 읽기 어려움', '버림'),
]
def _pick_table(stage):
    ok = 'color:#15803D;font-weight:700'
    rows = []
    for name, c1, c2, c3, res in _PICK_ROWS:
        if stage == 1:
            rows.append([name, '', '', ''])
        else:
            st = ''
            if stage == 3:
                st = ('background:#DCFCE7;border-radius:3px;padding:0 3px;font-weight:700' if res == 'A' else
                      'background:#DBEAFE;border-radius:3px;padding:0 3px;font-weight:700' if res == 'B' else
                      'color:#9CA3AF;text-decoration:line-through')
            rows.append([(name + (f' → {res}' if stage == 3 else ''), st), c1, c2, c3])
    return _grid(_PICK_COLS, rows, '1fr 1fr 1fr 1fr', 9.5)

@mini('pick_criteria_example')
def pick_criteria_example():
    crit = (f'<div style="font-size:10px;padding:4px 8px 0;color:{SUB}">'
            f'① = HMW 1 · 목표 답지 없음 38% → 10% 이하 (전후 비교 G5)<br>'
            f'② = HMW 2 · 3 · 목표 거친 화면 E 18 · A 13 → 5개 이하 (G13 · G14)<br>'
            f'③ = 1/8 출시까지 내가 앱에 만들 수 있나</div>')
    return (win('예시 — FigJam 아이디어 섹션 옆 표 (칸 이름만 채운 모습)', crit + _pick_table(1), '캔버스')
            + caption('줄 = 어제 크게 그린 안, 칸 = 기준 3개. 기준은 새로 지어내지 않고 HMW와 목표 숫자에서 가져온다'))

@mini('pick_score_example')
def pick_score_example():
    return (win('예시 — 칸마다 ○ · △ · × 와 이유 한 줄', _pick_table(2), '캔버스')
            + caption('이유가 없는 ○는 면접에서 설명할 수 없다. 화면 수는 12/10 테스트 화면 끝에 뜬 ‘화면 N개’가 있으면 그 숫자를 쓴다'))

@mini('pick_ab_example')
def pick_ab_example():
    return (win('예시 — A · B를 고른 뒤 (줄은 지우지 않는다)', _pick_table(3), '캔버스')
            + caption('초록 = A, 파랑 = B, 회색 줄 = 버린 안. A와 B는 올리는 순서가 다르다(반 먼저 ↔ 사진 먼저). 예시 안 이름 · 점수는 내 표로 바꾼다'))

@mini('decision_row_example')
def decision_row_example():
    g = _grid(['행', '날짜', '정할 것', '선택지', '고른 것', '이유', '결과'],
              [['17', '12/8', '문제 문장 확정 전 검토', '…', '…', '…', '…'],
               [('18', 'font-weight:700'), ('12/11', 'background:#FEF3C7'), ('해결 방향', 'background:#FEF3C7'),
                ('반 목록형 / 만들기형 / 사진만', 'background:#FEF3C7'), ('A 반 목록형 + B 만들기형', 'background:#FEF3C7'),
                ('②에서 화면이 가장 적고 1/8까지 가능', 'background:#FEF3C7'), ('(비워 둠)', 'color:#9CA3AF')],
               ['19', ('질문 수정 기록 ↓', 'color:#9CA3AF'), '', '', '', '', '']],
              '18px 30px 1fr 1fr 1fr 1fr 34px', 9)
    return (win('예시 — 시트 결정 기록 탭 18행', g, '시트')
            + caption('노란 칸 = 오늘 쓰는 곳. 결과 칸은 테스트(12/16~) 뒤에 채운다. 19행부터는 질문 수정 기록이라, 다음 결정은 19행 위에 행을 끼워 넣는다'))

def _lane(name, inner, w=40):
    return (f'<div style="display:flex;border-top:1px dashed #9CA3AF">'
            f'<div style="width:{w}px;flex:none;background:#F3F4F6;font-size:9.5px;font-weight:700;padding:4px">{E(name)}</div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:3px;align-items:center;padding:5px 4px">{inner}</div></div>')
def _bx(t, kind='', n=''):
    st = {'': ('#fff', '#9CA3AF', ''), 'new': ('#DCFCE7', '#15803D', ''), 'gone': ('#F9FAFB', '#D1D5DB', 'text-decoration:line-through;color:#9CA3AF'),
          'pink': ('#FBCFE8', '#DB2777', '')}[kind]
    return (f'<div style="background:{st[0]};border:1.5px solid {st[1]};border-radius:4px;padding:2px 4px;font-size:9.5px;line-height:1.25;{st[2]}">'
            f'{E(t)}' + (f'<div style="color:{SUB};font-size:8.5px">{E(n)}</div>' if n else '') + '</div>')
_AR = f'<span style="color:{SUB};font-size:10px">→</span>'

@mini('tobe_setup_example')
def tobe_setup_example():
    left = (f'<div style="flex:1;border:1px solid #D1D5DB;border-radius:4px;padding:4px;font-size:9px;background:#fff">'
            f'<b>화이트보드 · 지금 흐름</b><br><span style="color:{SUB}">사례 요약 12행 링크 · 보기만</span>'
            + _lane('선생님', _bx('촬영') + _AR + _bx('날짜 · 스크롤', 'pink') + _AR + _bx('반 선택', 'pink'), 34) + '</div>')
    right = (f'<div style="flex:1;border:1.5px solid #9CA3AF;border-radius:6px;padding:4px;font-size:9px;background:#fff">'
             f'<b>FigJam 섹션 · 바뀐 흐름 A</b>'
             + _lane('선생님', f'<span style="color:{SUB}">(여기에 그린다)</span>', 34)
             + _lane('나', f'<span style="color:{SUB}">답지 있음 길만</span>', 34)
             + _lane('채점', f'<span style="color:{SUB}">답지 보고 채점</span>', 34) + '</div>')
    return (win('예시 — 왼쪽 창 화이트보드, 오른쪽 창 FigJam', f'<div style="display:flex;gap:6px;padding:6px">{left}{right}</div>', '캔버스')
            + caption('화이트보드는 복사가 안 된다. 옆에 띄워 놓고 FigJam에 줄 3개만 새로 만든다'))

@mini('tobe_a_example')
def tobe_a_example():
    now = _lane('지금', _bx('촬영') + _AR + _bx('앱 · 날짜 · 스크롤', 'gone') + _AR + _bx('시험 추가 · 반 선택', 'gone') + _AR + _bx('사진첩에서 찾기', 'gone') + _AR + _bx('올리기'))
    a = _lane('A안', _bx('오늘 반 목록', 'new', '‘아직’ 반이 위') + _AR + _bx('+ → 사진 고르기', 'new') + _AR + _bx('확인 (반 · 날짜 채워짐)', 'new') + _AR + _bx('올리기'))
    left = _lane('남은 막힘', _bx('수업 끝나고 잊음', 'pink', 'HMW 1 · A로도 못 풂 → 메모'))
    return (win('예시 — 바뀐 흐름 A 선생님 줄', now + a + left, '캔버스')
            + caption('회색 줄은 비교용(지운 단계). 초록 = 바뀐 단계, 분홍 = 아직 남은 막힘. 예시는 12/10 후보 A(반 목록형)대로 그렸다 — 내가 고른 A로 바꾼다'))

@mini('tobe_b_example')
def tobe_b_example():
    b = _lane('B안', _bx('오늘 올린 시험 목록') + _AR + _bx('+ 만들기 → 사진 고르기', 'new') + _AR + _bx('반 고르기 (오늘 반만)', 'new') + _AR + _bx('날짜 자동', 'new') + _AR + _bx('올리기'))
    diff = (f'<div style="font-size:9.5px;color:{SUB};padding:3px 6px 6px">A = 반 먼저 → 사진 · B = 사진 먼저 → 반. 순서가 달라야 테스트에서 비교할 게 생긴다</div>')
    return (win('예시 — 바뀐 흐름 B 선생님 줄', b + diff, '캔버스')
            + caption('12/10 후보 B(만들기형)대로 그린 예. 반 고르는 화면이 하나 남는다는 점이 A와 다르다'))

@mini('tobe_compare_example')
def tobe_compare_example():
    t = (f'<div style="padding:6px 8px;font-size:10.5px;line-height:1.5">'
         f'<b>선생님이 거치는 화면</b> — 지금 E 18 · A 13 → <span style="background:#DCFCE7;padding:0 3px">A안 ○</span> → '
         f'<span style="background:#DBEAFE;padding:0 3px">B안 ○</span> (목표 5개 이하)<br>'
         f'<span style="color:{SUB}">○ = 바뀐 흐름에서 화면이 바뀌는 곳 수. 테스트 화면 끝 ‘화면 N개’가 있으면 그 숫자</span></div>')
    return (win('예시 — 세 그림 맨 위 한 줄', t, '캔버스')
            + caption('숫자는 내가 센 값으로 채운다. 목표(전후 비교 G13 · G14)보다 많으면 어느 상자 때문인지 한 마디'))

_SCR = [('오늘 반 목록', '○', '×', '반 · 수업 시간 · 올림/아직', '기본 · 빈(오늘 수업 없음) · 완료'),
        ('사진 미리보기', '○', '○', '고른 사진 · N장 올리기', '기본 · 올리는 중 · 오류'),
        ('확인', '○', '○', '반 · 날짜 · 시험 종류', '기본 · 빈 칸 오류'),
        ('반 고르기', '×', '○', '오늘 반만 · 검색칸', '기본 · 검색 결과 없음')]
def _scr_table(stage):
    rows = []
    for n, a, b, info, st in _SCR:
        rows.append([n, a, b] + ([info, st] if stage == 2 else ['', '']))
    return _grid(['화면', 'A', 'B', '보여 줄 정보', '상태'], rows, '1fr 16px 16px 1.2fr 1.2fr', 9)

@mini('screen_list_example')
def screen_list_example():
    return (win('예시 — FigJam 표, 화면 이름과 A · B만 채운 모습', _scr_table(1), '캔버스')
            + caption('흐름 상자 중 화면이 바뀌는 것만 줄로. 휴대폰 사진 고르기 창은 앱 화면이 아니라 줄에 넣지 않는다'))

@mini('screen_state_example')
def screen_state_example():
    return (win('예시 — 정보 · 상태까지 채운 모습', _scr_table(2), '캔버스')
            + caption('상태는 이 화면에서 실제로 생길 수 있는 것만. 누가 보나 칸은 표 맨 아래 한 줄로 따로 적어도 된다(선생님만 올림 · 나와 L은 보기만)'))

@mini('screen_check_example')
def screen_check_example():
    g = _grid(['HMW', '푸는 화면', '있나'],
              [['1 잊지 않기', '오늘 반 목록 ‘아직’ 표시', ('✓', 'color:#15803D;font-weight:700')],
               ['2 반 · 날짜 헤매지 않기', '확인 (반 · 날짜 채워짐)', ('✓', 'color:#15803D;font-weight:700')],
               ['3 사진 찾는 시간 줄이기', '+ → 바로 사진 고르기', ('✓', 'color:#15803D;font-weight:700')],
               ['(빠진 것)', '올린 뒤 고치기 · 지우기', ('없음 → 줄 추가', 'color:#DC2626')]],
              '1.2fr 1.3fr 70px', 9.5)
    return (win('예시 — 표 옆 메모 (빠진 것 확인)', g, '캔버스')
            + caption('질문마다 그 문제를 푸는 화면이 표에 있으면 ✓. 없으면 줄을 더하거나, 이번엔 안 푼다고 이유 한 줄'))

@mini('option_layers')
def option_layers():
    lay = (row(ic('frame') + '<b>메뉴 옵션 선택-기본</b>', '↓ · 390×844')
           + row(ic('frame') + 'header', '메뉴 이름 · 가격', indent=1)
           + row(ic('frame') + 'content', '↓ · W Fill · H Fill', indent=1)
           + row(ic('frame') + 'option-group', '↓ · W Fill', indent=2)
           + row(ic('text') + 'title', '가격 (필수)', indent=3)
           + row(ic('inst') + 'list-item × 2', 'W Fill', hl=True, indent=3)
           + row(ic('frame') + 'option-group', '추가 선택 (선택)', indent=2)
           + row(ic('frame') + 'bottom-bar', '→ · 담기 button W Fill', indent=1))
    item = (row(ic('comp') + '<b>list-item</b>', '→ 가로 · 세로 가운데', hl=True)
            + row(ic('frame') + 'radio-button / checkbox', '20×20', indent=1)
            + row(ic('text') + 'label', 'W Fill (가운데를 채움)', indent=1)
            + row(ic('text') + 'price', '+500원 · 오른쪽 끝', indent=1))
    look = (f'<div style="width:180px;margin:6px auto;border:1px solid #9CA3AF;border-radius:8px;font-size:10px;overflow:hidden">'
            f'<div style="padding:4px 6px;font-weight:700">가격 <span style="color:#DC2626;font-weight:400">필수</span></div>'
            f'<div style="display:flex;gap:4px;align-items:center;padding:2px 6px;border:1px dashed #C7D2FE"><span>◉</span><span style="flex:1">기본</span><span>9,000원</span></div>'
            f'<div style="display:flex;gap:4px;align-items:center;padding:2px 6px;border:1px dashed #C7D2FE"><span>○</span><span style="flex:1">곱빼기</span><span>+2,000원</span></div>'
            f'<div style="padding:4px 6px;font-weight:700">추가 선택 <span style="color:{SUB};font-weight:400">선택</span></div>'
            f'<div style="display:flex;gap:4px;align-items:center;padding:2px 6px;border:1px dashed #C7D2FE"><span>☐</span><span style="flex:1">치즈 추가</span><span>+500원</span></div>'
            f'<div style="background:#22C3C3;color:#fff;text-align:center;padding:4px;margin:4px 6px;border-radius:4px">담기</div></div>')
    return (win('list-item 부품 안', item, '레이어 패널')
            + win('레이어 패널 — 다 만든 화면 구조', lay, '레이어 패널')
            + win('캔버스 — 다 만든 모양 (점선 = list-item 한 줄)', look, '캔버스')
            + caption('label이 W Fill이라 가격이 늘 오른쪽 끝에 붙는다. 필수 줄은 radio-button, 선택 줄은 checkbox만 바꾼 같은 list-item. 메뉴 이름 · 가격은 지어낸 예다'))

@mini('weekly_case01_example')
def weekly_case01_example():
    g = _grid(['항목', '예'],
              [['이번 주 결과물', '지금 흐름 · HMW 3개 · A · B 테스트 화면 · 바뀐 흐름 A · B · 화면 목록'],
               ['넘친 블록 · 몇 분', '12/11 평가표 +20분'],
               ['못 끝낸 것 → 언제', 'B 흐름 → 12/13 오전 앞 30분'],
               ['사례에 쓸 결정', '문제: 반 · 날짜에서 헤맴 → 선택지: 반 목록형 · 만들기형 → 고른 이유: 화면 수 → 결과: 테스트 뒤'],
               ['채용 기준 빈 칸', '코드 프로토타입 → 12/10 테스트 화면으로 채움']],
              '86px 1fr', 9.5)
    return (win('예시 — 앱 ‘주간 회고’ 채운 모습', g, '앱 기입표')
            + caption('숫자 · 날짜는 예시다. 이번 주에 실제로 한 것으로 바꿔 적는다'))

# ═════════════ 12/11 밤 점검 — 12/13 와이어 A · 연결 · 앱 뜯어보기 ═════════════
GRAY = '#E5E5E5'
def _wf(name, body, w=104, hl=False, tag_=''):
    """회색 와이어 화면 한 장: 위에 Frame 이름, 안은 회색 상자와 실제 문구"""
    bd = BLUE if hl else '#9CA3AF'
    return (f'<div style="width:{w}px;flex:none">'
            f'<div style="font-size:8.5px;color:{SUB};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{E(name)}'
            + (f' <span style="color:#fff;background:{BLUE};border-radius:3px;padding:0 3px">{E(tag_)}</span>' if tag_ else '') + '</div>'
            f'<div style="border:1.5px solid {bd};border-radius:6px;background:#fff;padding:4px;min-height:150px;font-size:8.5px;line-height:1.3;display:flex;flex-direction:column;gap:3px">{body}</div></div>')
def _g(t, bold=False, h=None, center=False, dark=False):
    st = f'background:{"#6B7280" if dark else GRAY};color:{"#fff" if dark else INK};border-radius:3px;padding:2px 4px;'
    if h: st += f'min-height:{h}px;'
    if bold: st += 'font-weight:700;'
    if center: st += 'text-align:center;'
    return f'<div style="{st}">{E(t)}</div>'
def _gr(a, b='＋'):
    return (f'<div style="display:flex;justify-content:space-between;align-items:center;background:{GRAY};border-radius:3px;padding:2px 4px">'
            f'<span>{E(a)}</span><b>{E(b)}</b></div>')

def _wire_list(): return _g('오늘 시험 올리기', True) + _g('12/14(월) 오늘') + _gr('TPG 14:10 · 아직') + _gr('TPC 15:30 · 아직') + _gr('TPH 16:50 · 올림', '✓')
def _wire_preview(): return _g('TPG 답지 올리기', True) + _g('사진 2장', h=56, center=True) + _g('시험 종류: 단어') + _g('2장 올리기', center=True, dark=True)
def _wire_done(): return _g('TPG 올렸어요', True) + _g('12/14 · 단어 · 사진 2장', h=40) + _g('반 목록으로', center=True, dark=True)

@mini('wire_frames_example')
def wire_frames_example():
    sec = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px 6px 8px;background:#FAFAFA">'
           f'<div style="font-size:9.5px;font-weight:700;margin-bottom:4px">와이어 A <span style="color:{SUB};font-weight:400">(Section)</span></div>'
           f'<div style="display:flex;gap:6px">'
           + _wf('A-첫 화면', '', 58, hl=True) + _wf('A-반 화면', '', 58) + _wf('A-올리기', '', 58) + _wf('A-사진 편집', '', 58) + '</div></div>')
    lay = (row(ic('frame') + '<b>와이어 A</b>', 'Section') + row(ic('frame') + 'A-첫 화면', '390×844', indent=1, hl=True)
           + row(ic('frame') + 'A-반 화면', '390×844', indent=1) + row(ic('frame') + 'A-올리기', '390×844', indent=1) + row(ic('frame') + 'A-사진 편집', '390×844', indent=1))
    return (win('캔버스 — 섹션 안에 빈 화면 Frame (화면 목록 순서대로)', f'<div style="padding:6px">{sec}</div>', '캔버스')
            + win('레이어 패널 — 같은 모습', lay, '레이어 패널')
            + caption('Frame 이름 = A- + 화면 목록 표의 화면 이름. 화면 이름 · 개수는 예시다. 오늘은 답지를 올릴 때 지나가는 화면만 만든다'))

@mini('wire_gray_example')
def wire_gray_example():
    body = (f'<div style="display:flex;gap:6px;padding:6px;overflow:hidden">'
            + _wf('A-첫 화면', _wire_list()) + _wf('A-올리기', _wire_preview()) + _wf('A-사진 편집', _wa_edit()) + '</div>')
    return (win('예시 — 회색 상자 + 실제 문구로 채운 화면', body, '캔버스')
            + caption('버튼에 ‘확인’ · ‘다음’ 대신 하는 일을 그대로 쓴다(‘2장 올리기’). 반 이름 · 시간은 예시, 진한 회색 = 누르는 버튼'))

@mini('wire_state_example')
def wire_state_example():
    err = _g('TPG 답지 올리기', True) + _g('사진을 올리지 못했어요. 인터넷을 확인해 주세요', h=40) + _g('다시 올리기', center=True, dark=True)
    emp = _g('오늘 시험 올리기', True) + _g('12/13(일) 오늘') + _g('오늘은 수업이 없어요', h=50, center=True)
    body = (f'<div style="display:flex;gap:6px;padding:6px;overflow:hidden">'
            + _wf('A-올리기', _wire_preview()) + _wf('A-올리기-실패', err, hl=True) + _wf('A-첫 화면-수업 없음', emp, hl=True) + '</div>')
    return (win('예시 — 기본 화면을 복제해 내용만 바꾼 상태 화면 (파란 테두리)', body, '캔버스')
            + caption('상태 이름은 화면 목록 표 ‘상태’ 칸에서 그대로 가져온다. 상태 화면은 기본 화면 바로 아래에 둔다'))

@mini('wire_memo_example')
def wire_memo_example():
    g = _grid(['막히던 곳 (사례 요약 5행)', 'A에서는'],
              [['반 목록에서 멈춤 (E · A)', '오늘 수업 반만 보인다'],
               ['‘이미 올렸나’ 끝까지 스크롤', '반마다 올림 / 아직이 보인다'],
               ['날짜 고를 때 달력 탭과 헷갈림 (A)', '날짜 고르는 화면이 없다(오늘로 채워짐)'],
               [('거친 화면 수', 'font-weight:700'), ('지금 E 18 · A 13 → A안 ○ (목표 5, 전후 비교 G13 · G14)', 'font-weight:700')]],
              '1fr 1fr', 9.5)
    return (win('예시 — 섹션 와이어 A 안 메모', g, '캔버스')
            + caption('오른쪽 칸은 내가 그린 A대로 적는다. 못 푼 곳은 ‘A로도 못 풂’이라고 그대로 둔다'))

@mini('proto_start_example')
def proto_start_example():
    tabs = (f'<div style="display:flex;gap:10px;padding:4px 8px;border-bottom:1px solid {LINE};font-weight:700">'
            f'<span style="color:{OLD}">Design</span><span style="border-bottom:2px solid {INK}">Prototype</span></div>')
    b = (tabs + row('<b>Flow starting point</b>', f'<span style="border:1.5px solid {BLUE};border-radius:3px;padding:0 5px;font-weight:700">+</span>', hl=True, note='눌러서 추가')
         + row('▷ ' + rename('Flow 1', '답지 올리기'), indent=1))
    can = (f'<div style="padding:6px 8px;font-size:10px"><span style="background:{BLUE};color:#fff;border-radius:3px;padding:1px 5px">▷ 답지 올리기</span>'
           f'<div style="width:80px;height:60px;border:1.5px solid {BLUE};border-radius:6px;margin-top:3px;font-size:9px;padding:3px;color:{SUB}">A-첫 화면</div></div>')
    return (win('오른쪽 패널 — A-첫 화면 Frame을 선택한 뒤', b, 'Prototype 탭')
            + win('캔버스 — 성공하면 Frame 위에 파란 이름표', can, '캔버스')
            + caption('이름은 패널 칸이나 캔버스 이름표를 더블클릭해서 바꾼다(Figma 도움말 Create and manage prototype flows)'))

@mini('proto_link_example')
def proto_link_example():
    a = _wf('A-첫 화면', _g('오늘 시험 올리기', True) + f'<div style="display:flex;justify-content:space-between;align-items:center;background:{GRAY};border:1.5px solid {BLUE};border-radius:3px;padding:2px 4px"><span>TPG · 아직</span><b>＋</b></div>' + _gr('TPC · 아직'), 96)
    arr = (f'<div style="align-self:center;text-align:center;color:{BLUE};font-size:9px;min-width:40px">'
           f'<span style="display:inline-grid;place-items:center;width:14px;height:14px;border-radius:7px;background:{BLUE};color:#fff">+</span><br>──→<br>끌어 놓기</div>')
    bfr = _wf('A-올리기', _wire_preview(), 96, hl=True)
    def fld(k, v, hl=False):
        return row(f'<span style="color:{SUB}">{E(k)}</span>', f'<b style="color:{NEW if hl else INK}">{E(v)}</b>', hl=hl)
    pop = fld('Trigger', 'On click') + fld('Action', 'Navigate to') + fld('도착 Frame', 'A-올리기', True)
    return (win('캔버스 — TPG 줄 + 상자를 선택하면 오른쪽 끝에 파란 +', f'<div style="display:flex;gap:4px;padding:6px">{a}{arr}{bfr}</div>', '캔버스')
            + win('끌어 놓으면 뜨는 Interaction 창 — 이 세 칸인지 확인만', pop, 'Prototype 탭'))

@mini('proto_back_example')
def proto_back_example():
    t = (f'<div style="padding:6px 8px;font-size:10px;line-height:1.6">'
         f'<span style="color:{BLUE}">──→</span> 앞으로: 반 목록 → 올리기 → 완료<br>'
         f'<span style="color:#9333EA">←──</span> 뒤로: 올리기의 ‹ · 취소 → 반 목록<br>'
         f'<span style="background:{BLUE};color:#fff;border-radius:3px;padding:0 4px">▷ 올리기 실패</span> 두 번째 시작점: A-올리기-실패<br>'
         f'<span style="color:{BLUE}">──→</span> 오류 화면 ‘다시 올리기’ → 완료</div>')
    return (win('예시 — 다 이은 연결 (흐름 2개)', t, '캔버스')
            + caption('버튼 하나에는 On click 연결이 하나뿐이라 ‘올리기’에서 오류로 가는 선을 따로 못 만든다. 그래서 오류 화면을 두 번째 흐름의 시작점으로 둔다'))

@mini('proto_present_example')
def proto_present_example():
    side = (f'<div style="width:86px;flex:none;border-right:1px solid {LINE};padding:4px;font-size:9px">'
            f'<b>Flows</b><div style="background:{HL};padding:2px 3px;margin-top:3px">답지 올리기</div><div style="padding:2px 3px">올리기 실패</div></div>')
    scr = _wf('', _g('오늘 시험 올리기', True) + f'<div style="background:{GRAY};border:2px solid {BLUE};border-radius:3px;padding:2px 4px">TPG · 아직 ＋</div>' + _gr('TPC · 아직'), 100)
    memo = (f'<div style="font-size:9.5px;padding:4px 6px;align-self:center;color:{INK}">빈 곳을 누르면<br>누를 수 있는 곳에<br><b style="color:{BLUE}">파란 테두리</b>가 보인다</div>')
    note = (f'<div style="padding:5px 8px;font-size:10px;border-top:1px solid {LINE}">섹션 메모 예: 끝까지 0분 40초 · 누른 횟수 3번 '
            f'<span style="color:{SUB}">(지금 앱으로 올릴 때와 비교할 숫자)</span></div>')
    return (win('Present 화면 — 왼쪽 Flows 목록에서 흐름을 골라 누르기', f'<div style="display:flex;gap:6px;padding:6px">{side}{scr}{memo}</div>' + note, '캔버스')
            + caption('왼쪽 목록이 안 보이면 아래 막대 왼쪽 끝의 사이드바 버튼을 누른다. 시간 · 횟수는 예시다'))

@mini('tear_capture_example')
def tear_capture_example():
    shots = ''.join(f'<div style="width:52px;flex:none;text-align:center;font-size:8.5px"><div style="height:80px;border:1px solid #9CA3AF;border-radius:6px;background:#F9FAFB;'
                    f'display:grid;place-items:center;color:{SUB}">{E(t)}</div>캡처 {i}</div>' for i, t in enumerate(['글쓰기 +', '사진 고르기', '제목 · 가격', '자세한 설명', '올리기 전'], 1))
    return (win('예시 — 화면이 바뀔 때마다 캡처하고 번호를 붙인 모습', f'<div style="display:flex;gap:4px;padding:6px;overflow:hidden">{shots}</div>', '캔버스')
            + caption('화면 이름은 예시다. 실제로 지나간 화면 그대로 찍고, 마지막 ‘올리기’는 누르지 않는다'))

@mini('tear_answer_example')
def tear_answer_example():
    g = _grid(['질문', '내 답 (예시)'],
              [['어떤 문제를 풀려고', '물건 사진만 찍으면 팔 글이 빨리 써지게 — 캡처 2'],
               ['누구를 위한 것', '처음 파는 사람 — 캡처 3: 칸마다 예문이 있다'],
               ['다른 방법은', '추측: 사진에서 제목을 자동으로 채우기'],
               ['무엇을 포기했나', '한 화면에 칸이 많다 — 캡처 3 · 4'],
               ['무엇으로 성공을 쟀나', '추측: 글쓰기를 시작한 사람 중 올린 비율']],
              '1fr 1.6fr', 9.5)
    return (win('예시 — 앱 기입표 「뜯어보기」', g, '앱 기입표')
            + caption('답 끝에 근거 캡처 번호, 화면에서 못 본 것은 앞에 ‘추측:’. 답은 지어낸 예시다'))

@mini('tear_check_example')
def tear_check_example():
    g = _grid(['줄', '끝이 근거나 추측인가', '고친 뒤'],
              [['1', ('✓ 캡처 2', 'color:#15803D;font-weight:700'), ''],
               ['4', ('✗ “칸이 많다”만 있음', 'color:#DC2626'), '→ “… — 캡처 3 · 4”'],
               ['5', ('✓ 추측:', 'color:#15803D;font-weight:700'), '']],
              '24px 1fr 1fr', 9.5)
    return (win('예시 — 다섯 줄을 다시 읽고 고친 모습', g, '앱 기입표')
            + caption('근거 번호도 ‘추측:’도 없는 줄만 고친다'))


@mini('tobe_done_a')
def tobe_done_a():
    return ('<img src="/assets/examples/tobe-a.png" alt="바뀐 흐름 A 완성 예시" '
            'style="width:100%;max-width:360px;border:1px solid #D1D5DB;border-radius:8px;display:block;margin:6px 0">'
            + caption('12/12에 만든 바뀐 흐름 A. 크게 보려면 시트 사례 요약의 ‘A 그림’ 링크'))


@mini('screen_list_ai')
def screen_list_ai():
    return ('<img src="/assets/examples/screen-list-ai.png" alt="화면 목록 · 상태 AI 초안" style="width:100%;max-width:560px;border:1px solid #D1D5DB;border-radius:8px;display:block;margin:6px 0">'
            + caption('12/12 AI 초안. 테스트 화면 A · B 기준. 크게 보려면 시트 사례 요약의 ‘표 그림’ 링크'))


# ═════════════ 12/12 밤 점검 — 12/13 와이어 A · 연결, 12/14 와이어 B (새 블록 형식 ‘다 된 모습’) ═════════════
def _wa_first(): return _g('12/14(월) 오늘', True) + _gr('TPG 14:10', '＋') + _gr('TPC 15:30', '＋') + _g('TPH 16:50 · 올림 ✓')
def _wa_up(): return _g('TPG 답지 올리기', True) + _g('오늘 · 다음 · 다다음') + _g('사진 2장', h=40, center=True) + _g('2장 올리기', center=True, dark=True)
def _wa_edit(): return _g('사진 편집', True) + _g('사진', h=56, center=True) + _g('돌리기 · 자르기 · 그리기') + _g('다 했어요', center=True, dark=True)
def _wa_class(): return _g('TPG ▾', True) + _g('특이사항') + _g('이 날 시험 · 답지') + _g('학생 명단', h=30)

@mini('wire_a_done')
def wire_a_done():
    top = (f'<div style="display:flex;gap:5px">' + _wf('A-첫 화면', _wa_first(), 64) + _wf('A-반 화면', _wa_class(), 64)
           + _wf('A-올리기', _wa_up(), 64) + _wf('A-사진 편집', _wa_edit(), 64) + '</div>')
    st = (f'<div style="display:flex;gap:5px;margin-top:6px">'
          + _wf('A-올리기-올리는 중', _g('TPG 답지 올리기', True) + _g('올리는 중…', h=50, center=True), 64, hl=True)
          + _wf('A-올리기-실패', _g('TPG 답지 올리기', True) + _g('사진을 올리지 못했어요', h=40) + _g('다시 올리기', center=True, dark=True), 78, hl=True)
          + _wf('A-올리기-완료', _g('TPG 올렸어요', True) + _g('12/14 · 사진 2장', h=36) + _g('반 목록으로', center=True, dark=True), 78, hl=True) + '</div>')
    sec = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px 6px 8px;background:#FAFAFA;overflow:hidden">'
           f'<div style="font-size:9.5px;font-weight:700;margin-bottom:4px">와이어 A <span style="color:{SUB};font-weight:400">(Section)</span></div>{top}{st}</div>')
    return (win('다 된 모습 — 위 줄 기본 화면, 아래 줄 상태 화면(파란 테두리)', f'<div style="padding:6px">{sec}</div>', '캔버스')
            + caption('화면 이름은 화면 목록 표 이름 앞에 A-를 붙인다. 반 이름 · 시간은 예시이고, 실제 문구는 테스트 화면 A대로 쓴다'))

@mini('proto_a_done')
def proto_a_done():
    arr = lambda c=BLUE: f'<div style="align-self:center;color:{c};font-size:11px;flex:none">→</div>'
    line = (f'<div style="display:flex;gap:3px;align-items:flex-start">'
            f'<div><span style="background:{BLUE};color:#fff;border-radius:3px;padding:0 4px;font-size:8.5px">▷ 답지 올리기</span>{_wf("A-첫 화면", _wa_first(), 58)}</div>'
            + arr() + _wf('A-올리기', _wa_up(), 58) + arr() + _wf('A-사진 편집', _wa_edit(), 58) + arr()
            + _wf('A-올리기-완료', _g('TPG 올렸어요', True) + _g('반 목록으로', center=True, dark=True), 58) + '</div>')
    fail = (f'<div style="padding:4px 2px 0;font-size:9.5px"><span style="background:{BLUE};color:#fff;border-radius:3px;padding:0 4px">▷ 올리기 실패</span>'
            f' A-올리기-실패 → ‘다시 올리기’ → A-올리기-완료 &nbsp;<span style="color:#9333EA">← 화면마다 ‹ 뒤로</span></div>')
    return (win('다 된 모습 — 파란 화살표가 끊기지 않고, 흐름 이름표가 두 개', f'<div style="padding:6px;overflow:hidden">{line}{fail}</div>', '캔버스')
            + caption('Present로 눌렀을 때 처음부터 완료까지 멈추지 않으면 끝이다'))

@mini('wire_b_done')
def wire_b_done():
    b_first = _g('12/14(월) 오늘', True) + _g('TPH 16:50 · 올림 ✓') + _g('', h=40) + f'<div style="align-self:flex-end;background:#6B7280;color:#fff;border-radius:10px;padding:1px 6px">＋ 만들기</div>'
    b_pick = _g('반 고르기', True) + _g('반 검색') + _gr('TPG 14:10', '›') + _gr('TPC 15:30', '›') + _g('다른 반 펼치기')
    secA = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px;background:#FAFAFA"><div style="font-size:9px;font-weight:700">와이어 A</div>'
            f'<div style="display:flex;gap:4px">' + _wf('A-첫 화면', _wa_first(), 70) + _wf('A-올리기', _wa_up(), 70) + '</div></div>')
    secB = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px;background:#FAFAFA"><div style="font-size:9px;font-weight:700">와이어 B (A 복제)</div>'
            f'<div style="display:flex;gap:4px">' + _wf('B-첫 화면', b_first, 70, hl=True, tag_='바꿈') + _wf('B-반 고르기', b_pick, 70, hl=True, tag_='새') + _wf('B-올리기', _wa_up(), 70) + '</div></div>')
    memo = _grid(['', 'A', 'B'], [['화면 수', '4', '6'], ['누른 횟수', '○번', '○번'], ['걸린 시간', '○초', '○초']], '70px 1fr 1fr', 9.5)
    return (win('다 된 모습 — B는 첫 화면만 바꾸고 반 고르기 한 장을 더한다', f'<div style="display:flex;flex-direction:column;gap:6px;padding:6px;overflow:hidden">{secA}{secB}</div>', '캔버스')
            + win('두 섹션 사이 메모 — 둘 다 Present로 눌러 본 숫자', memo, '캔버스')
            + caption('화면 수 4 · 6은 테스트 화면 A · B에 나온 숫자다. 누른 횟수 · 시간은 직접 눌러 보고 적는다'))


# ═════════════ 12/13 밤 점검 — 12/15 올리기 화면 다듬기 · 확인 준비 · 빠른 확인 · 빠진 경우 (다 된 모습) ═════════════
def _wa_up_before(): return (_g('TPG 답지 올리기', True) + _g('오늘 · 다음 · 다다음') + _g('시험 내용 · 범위 · 교재', h=22)
                             + _g('사진', h=26, center=True) + _g('올리기 (흐리게 꺼짐)', center=True))
def _lab(t, red=False):
    return f'<div style="font-size:8px;color:{"#DC2626" if red else SUB};margin-bottom:-2px">{E(t)}</div>'
def _wa_up_after(): return (_g('TPG 답지 올리기', True) + _lab('날짜') + _g('오늘 · 다음 · 다다음')
                            + _lab('사진이나 내용 중 하나는 꼭 넣어 주세요', True) + _lab('내용') + _g('예: 단어 Day 12', h=18)
                            + _lab('답지 사진') + _g('＋ 사진', h=22, center=True)
                            + _lab('사진이나 내용을 넣으면 올릴 수 있어요') + _g('올리기', center=True, dark=True))

@mini('form_fix_done')
def form_fix_done():
    body = (f'<div style="display:flex;gap:6px;padding:6px;overflow:hidden">'
            + _wf('A-올리기-고치기 전', _wa_up_before(), 100) + _wf('A-올리기', _wa_up_after(), 112, hl=True, tag_='고침')
            + _wf('A-올리기-실패', _g('TPG 답지 올리기', True) + _g('사진을 올리지 못했어요. 인터넷 연결을 확인하고 다시 올려 주세요', h=44) + _g('다시 올리기', center=True, dark=True), 100, hl=True, tag_='고침') + '</div>')
    memo = _grid(['바뀐 곳', '이유'],
                 [['칸마다 위에 이름', '칸 안 흐린 글자는 입력하면 사라진다'],
                  ['꼭 넣을 것 한 줄', '사진이나 내용 중 하나만 있으면 된다는 걸 미리 안다'],
                  ['버튼 위 안내', '버튼이 왜 안 눌리는지 바로 안다'],
                  ['실패 문구', '무엇이 안 됐는지와 어떻게 하면 되는지를 같이 쓴다']], '1fr 1.4fr', 9.5)
    return (win('다 된 모습 — 왼쪽 고치기 전, 가운데 · 오른쪽 고친 화면(파란 테두리)', body, '캔버스')
            + win('두 화면 사이 메모 — 바뀐 곳과 이유', memo, '캔버스')
            + caption('문구는 예시다. B-올리기도 글자만 똑같이 고친다(지우고 다시 복제하면 연결이 끊긴다)'))

@mini('check_prep_done')
def check_prep_done():
    g = _grid(['', '메모'],
              [['과업', '“오늘 TPG 단어 시험 답지를 여기서 올린다고 생각하고 눌러 주세요”'],
               ['순서', 'E 선생님 A → B · A 선생님 B → A'],
               ['물을 것 1', '“어디서 멈칫하셨어요?”'],
               ['물을 것 2', '“지금 쓰시는 앱과 비교하면 어떠세요?”'],
               ['물을 것 3 (마지막)', '“둘 중 어느 쪽을 쓰시겠어요? 왜요?”'],
               ['폰에서 열림', 'A ✓ · B ✓ (안 열리면 노트북)']], '76px 1fr', 9.5)
    return (win('다 된 모습 — 휴대폰 메모 한 장', g, '앱 기입표')
            + caption('두 사람의 순서를 바꾸는 건 먼저 본 안이 늘 쉬워 보이는 걸 막으려는 것이다. 반 이름은 예시'))

@mini('quick_check_note')
def quick_check_note():
    g = _grid(['누구 · 안', '본 것 · 한 말'],
              [['E 선생님 · A안', '[멈춤] 반 화면에서 ＋를 찾음 (5초) · “여기서 바로 올리면 되는 거죠?”'],
               ['E 선생님 · B안', '‘＋ 만들기’ 바로 누름 · 반 고르기에서 검색칸 씀'],
               ['A 선생님 · B안', '[멈춤] 반 고르기에서 오늘 반이 위에 있는 걸 못 봄'],
               ['A 선생님 · A안', '“이게 더 빨라요. 반이 다 보이니까”']], '84px 1fr', 9.5)
    return (win('다 된 모습 — 근무 중 메모 (그대로 가설 탭 핵심 발견 맨 아래로)', g, '앱 기입표')
            + caption('멈춘 곳은 [멈춤], 하신 말은 따옴표로 그대로. 내 생각은 섞지 않는다. 내용은 지어낸 예시다'))

@mini('edge_case_done')
def edge_case_done():
    g = _grid(['AI가 낸 예외', '판단', '근거'],
              [['사진 올리기 실패', ('일어남', 'color:#15803D;font-weight:700'), '이미 상태 화면 있음'],
               ['같은 시험을 두 번 올림', ('일어남', 'color:#15803D;font-weight:700'), '인터뷰에서 ‘올렸는지 몰라 끝까지 내림’'],
               ['반을 잘못 고름 (B)', ('드묾', 'color:#B45309;font-weight:700'), '근거 한 번뿐 → 12/18 테스트에서 봄'],
               ['결제 실패', ('근거 없음', 'color:#DC2626'), '학원 앱에 결제가 없음']], '1.3fr 64px 1.4fr', 9.5)
    return (win('다 된 모습 — 앱 기입표 「실제로 생기나」', g, '앱 기입표')
            + caption('‘일어남’만 화면 목록 표에 더한다. 그림은 AI가 고치고, 와이어에 없는 상태 화면은 12/20 남은 화면 때 그린다. 판단은 예시다'))


# ═════════════ 12/14 밤 점검 — 12/16 테스트 계획 · 파일럿 (다 된 모습) ═════════════
@mini('test_plan_done')
def test_plan_done():
    plan = _grid(['', '테스트 계획 메모'],
                 [['과업 1', '“오늘 TPG 단어 시험 답지를 올려 주세요.”'],
                  ['과업 2', '“이미 올렸는지 확인하고, 빠진 반이 있으면 올려 주세요.”'],
                  ['누구 · 언제', 'T1 · T2 12/17 13:30, T3 12/18 13:30 (10분씩)'],
                  ['보는 순서', 'T1 A → B · T2 B → A · T3 A → B'],
                  ['물을 것', '“어디서 멈칫하셨어요?” · “지금 쓰시는 앱과 비교하면 어떠세요?”']], '70px 1fr', 9.5)
    table = _grid(['누구 · 안', '과업', '걸린 시간', '멈춘 곳', '도움 없이', '한 말'],
                  [['T1 · A', '1', '', '', '', ''], ['T1 · A', '2', '', '', '', ''], ['T1 · B', '1', '', '', '', ''],
                   [('… T3까지 12줄', 'color:#6B7280'), '', '', '', '', '']],
                  '58px 26px 1fr 1fr 1fr 1fr', 9)
    return (win('다 된 모습 1 — 휴대폰 메모 한 장 (과업 2개 · 순서)', plan, '앱 기입표')
            + win('다 된 모습 2 — AI가 만든 A · B 테스트 표 (형진 님은 칸만 확인)', table, '앱 기입표')
            + caption('보는 순서를 바꾸는 건 먼저 본 안이 늘 쉬워 보이는 걸 막으려는 것이다. 반 이름 · 날짜는 예시'))

@mini('pilot_done')
def pilot_done():
    g = _grid(['무엇을', '왜'],
              [['과업 2 “빠진 반이 있으면” → “오늘 수업한 반 중에 아직 안 올린 반을 찾아”', '“빠진 반이 뭐예요?” 하고 되물음'],
               ['물을 것 2개 → 1개', '과업까지 12분 걸려 10분을 넘김'],
               ['과업 1 · 2 사이에 첫 화면으로 돌아가기', '과업 2를 올리기 화면에서 시작해 헤맴']], '1.5fr 1fr', 9.5)
    return (win('다 된 모습 — 테스트 계획 메모 맨 아래 ‘파일럿으로 고친 점’', g, '앱 기입표')
            + caption('고친 점은 사례 페이지 테스트 방법 단락에 한 줄로 들어간다. 내용은 지어낸 예시다'))


# ═════════════ 12/15 일정 조정 — 저녁에 A 프로토타입 연결 · B 만들기형 3장 (형진 님 실제 와이어 A 화면 이름) ═════════════
def _arr(c=None, t='→'):
    return f'<div style="align-self:center;color:{c or BLUE};font-size:11px;flex:none">{t}</div>'

@mini('proto_a_real_done')
def proto_a_real_done():
    tag = lambda t: f'<span style="background:{BLUE};color:#fff;border-radius:3px;padding:0 4px;font-size:8.5px">▷ {E(t)}</span>'
    lst = _g('시험 목록', True) + _gr('TPG 14:10 · 아직', '＋') + _gr('TPC 15:30 · 아직', '＋') + _g('반 설정 ⚙', center=True)
    add = _g('시험 추가', True) + _g('반 · 날짜') + _g('시험 내용', h=18) + _g('다음', center=True, dark=True)
    up = _g('올리기', True) + _g('답지 사진', h=30, center=True) + _g('올리기', center=True, dark=True)
    line = (f'<div style="display:flex;gap:3px;align-items:flex-start"><div>{tag("답지 올리기")}{_wf("시험 목록", lst, 66)}</div>'
            + _arr() + _wf('시험 추가', add, 66) + _arr() + _wf('올리기', up, 66) + '</div>')
    pop = _g('재시험 대상 올릴까요?', True) + _g('취소 · 올리기', center=True)
    cls = _g('반 설정', True) + _g('내 반 고르기', h=22) + _g('저장', center=True, dark=True)
    extra = (f'<div style="display:flex;gap:6px;margin-top:6px;align-items:flex-start">'
             f'<div style="font-size:9px;color:{SUB};width:70px">시험 목록의 재시험 버튼 → <b style="color:#9333EA">Open overlay</b></div>'
             + _wf('재시험 창', pop, 70, hl=True, tag_='창') +
             f'<div style="font-size:9px;color:{SUB};width:60px">반 설정 ⚙ → Navigate to</div>' + _wf('반 설정', cls, 66) + '</div>')
    return (win('다 된 모습 — 와이어 A 섹션 (화면 이름은 내 파일 그대로)', f'<div style="padding:6px;overflow:hidden">{line}{extra}</div>', '캔버스')
            + caption('파란 화살표 = 누르면 넘어가는 연결. 재시험 창은 화면 위에 뜨는 창이라 Open overlay로 잇는다. 화면 안 문구는 예시다'))

@mini('overlay_link_example')
def overlay_link_example():
    def fld(k, v, hl=False):
        return row(f'<span style="color:{SUB}">{E(k)}</span>', f'<b style="color:{NEW if hl else INK}">{E(v)}</b>', hl=hl)
    pop = (fld('Trigger', 'On click') + fld('Action', 'Open overlay', True) + fld('도착 Frame', '재시험 창')
           + fld('Position', 'Center') + fld('Close when clicking outside', '체크', True))
    return (win('재시험 버튼에서 + 를 재시험 창으로 끌어 놓은 뒤 뜨는 Interaction 창', pop, 'Prototype 탭')
            + caption('Action 칸 Navigate to ▾ → Open overlay로 바꾸면 Position 칸이 나타난다. 창의 취소 버튼은 Interactions 칸 + → On click → Close overlay'))

@mini('b_make_three_done')
def b_make_three_done():
    first = _g('시험 목록', True) + _g('TPH 16:50 · 올림 ✓') + _g('', h=34) + f'<div style="text-align:right"><span style="background:#6B7280;color:#fff;border-radius:10px;padding:1px 6px">＋ 만들기</span></div>'
    pick = _g('사진 고르기', True) + _g('📷 찍기') + _g('최근 사진', h=40, center=True) + _g('다음', center=True, dark=True)
    conf = _g('확인', True) + _g('반 ▾ TPG') + _g('날짜 ▾ 오늘') + _g('사진 1장', h=18, center=True) + _g('올리기', center=True, dark=True)
    secB = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px;background:#FAFAFA">'
            f'<div style="font-size:9px;font-weight:700"><span style="background:{BLUE};color:#fff;border-radius:3px;padding:0 4px">▷ B 답지 올리기</span> 와이어 B</div>'
            f'<div style="display:flex;gap:3px;align-items:flex-start">' + _wf('B-첫 화면', first, 72, hl=True, tag_='A 복제') + _arr()
            + _wf('B-사진 고르기', pick, 72, hl=True, tag_='새') + _arr() + _wf('B-확인', conf, 72, hl=True, tag_='새') + '</div></div>')
    note = (f'<div style="font-size:9.5px;padding:4px 6px">A와 다른 점: A는 반 줄의 ＋에서 시작(반 → 사진), B는 ＋ 만들기에서 시작(사진 → 반 · 날짜). '
            f'반 설정 · 재시험 창은 A 것을 같이 쓰니 B에는 다시 그리지 않는다.</div>')
    return (win('다 된 모습 — 와이어 B 3장과 연결', secB + note, '캔버스')
            + caption('상자 · 버튼은 A에서 만든 컴포넌트를 Assets에서 끌어 쓴다. 문구는 예시다'))

@mini('upload_states_example')
def upload_states_example():
    red = lambda t: f'<div style="font-size:8px;color:#DC2626">{E(t)}</div>'
    redbox = lambda t, h: f'<div style="background:#F3F4F6;border:1.5px solid #DC2626;border-radius:3px;padding:2px 4px;min-height:{h}px">{E(t)}</div>'
    base = (_g('TPG 답지 올리기', True) + _lab('날짜') + _g('오늘') + _lab('내용') + _g('예: 단어 Day 12', h=16)
            + _lab('답지 사진') + _g('＋ 사진', h=22, center=True) + _lab('사진이나 내용을 넣으면 올릴 수 있어요')
            + _g('올리기 (흐리게)', center=True))
    miss = (_g('TPG 답지 올리기', True) + _lab('날짜') + _g('오늘') + _lab('내용') + redbox('', 16)
            + _lab('답지 사진') + redbox('＋ 사진', 22) + red('사진이나 내용 중 하나는 꼭 넣어 주세요') + _g('올리기 (흐리게)', center=True))
    fail = (_g('TPG 답지 올리기', True) + f'<div style="background:#FEE2E2;border-radius:3px;padding:2px 4px;font-size:8.5px">사진을 올리지 못했어요. 인터넷 연결을 확인하고 다시 올려 주세요</div>'
            + _lab('답지 사진') + _g('사진 2장 (그대로)', h=22, center=True) + _g('다시 올리기', center=True, dark=True))
    done = _g('TPG 답지를 올렸어요 ✓', True) + _g('', h=40) + _g('시험 목록으로', center=True, dark=True)
    body = (f'<div style="display:flex;gap:5px;padding:6px;overflow-x:auto">'
            + _wf('올리기-기본', base, 92) + _wf('올리기-빠짐', miss, 92, hl=True, tag_='새')
            + _wf('올리기-실패', fail, 92, hl=True, tag_='새') + _wf('올리기-완료', done, 80, hl=True, tag_='새') + '</div>')
    return (win('다 된 모습 — 올리기 화면 하나를 상황별로 4장', body, '캔버스')
            + caption('기본 = 처음 연 화면. 빠짐 = 사진 · 내용 둘 다 없이 올리기를 눌렀을 때(빨간 테두리 + 빨간 안내). 실패 = 인터넷이 끊겨 못 올렸을 때(넣은 사진은 그대로). 완료 = 다 올렸을 때. 이미 있는 화면은 다시 만들지 않는다'))

# ═════════════ 12/15 밤 점검 — 12/17 테스트 1일차 (준비 마무리 · T1 · T2 · AI 해석 점검) ═════════════
@mini('test_ready_done')
def test_ready_done():
    ok = 'color:#15803D;font-weight:700'
    chk = _grid(['점검', '결과'],
                [['A 흐름 ‘답지 올리기’ 과업 1 · 2', ('끝까지 눌림 ✓', ok)],
                 ['B 흐름 ‘B 답지 올리기’ 과업 1 · 2', ('끝까지 눌림 ✓', ok)],
                 ['A · B 같은 문구', ('‘답지 사진’ · ‘올리기’로 통일 ✓', ok)],
                 ['휴대폰에서 열기', ('Figma 앱에서 열림 ✓ (안 되면 노트북)', ok)]], '1.3fr 1fr', 9.5)
    card = _grid(['', '테스트 때 들고 갈 메모'],
                 [['과업 1', '“오늘 TPG 단어 시험 답지를 올려 주세요.”'],
                  ['과업 2', '“TPC 반 답지도 올렸는지 확인하고, 안 올렸으면 올려 주세요.”'],
                  ['순서', 'T1 A → B · T2 B → A'],
                  ['적을 것', '시작 · 끝 시각, [멈춤], 한 말은 “따옴표”']], '52px 1fr', 9.5)
    return (win('다 된 모습 1 — 오전 점검 결과', chk, '캔버스')
            + win('다 된 모습 2 — 휴대폰 메모 한 장', card, '앱 기입표')
            + caption('과업 문장은 어제 파일럿에서 고친 것을 그대로 옮긴다. 반 이름은 예시다'))

@mini('test_day1_done')
def test_day1_done():
    g = _grid(['누구 · 안', '과업', '걸린 시간', '실수 · 헷갈린 점', '도움 없이', '한 말'],
              [['E · A안', '1', '1분 40초', '', '예', '“바로 보이네”'],
               ['E · A안', '2', '0분 30초', '', '예', '“빨간 게 안 올린 거죠?”'],
               ['E · B안', '1', '2분 30초', '반 고르기에서 CDE 먼저 누름', '아니오', '“반은 어디서 골라요?”'],
               ['E · B안', '2', '1분 50초', 'BCD가 없어서 다시 찾음', '예', ''],
               [('… A 선생님(B안 → A안)까지 8줄', 'color:#6B7280'), '', '', '', '', '']],
              '50px 26px 1fr 1fr 40px 1fr', 8.5)
    return (win('다 된 모습 — 시트 A · B 테스트 표 E · A 선생님 줄', g, '앱 기입표')
            + caption('숫자 · 한 말은 지어낸 예시다. 메모는 테스트가 끝나고 10분 안에 옮긴다. 내 생각은 [대괄호]로 따로 적는다'))

@mini('ai_test_check_done')
def ai_test_check_done():
    g = _grid(['AI 지적', '기록 다시 보고', '판단'],
              [['두 명으로 “A가 빠르다”고 말할 수 없다', '맞음. E · A 두 분만 봄', ('‘아직 모름’으로 둠', 'color:#B45309;font-weight:700')],
               ['B를 먼저 본 A 선생님은 B가 처음이라 느렸을 수 있다', '맞음. 순서 영향 가능', ('12/29 테스트에서 다시 봄', 'color:#B45309;font-weight:700')],
               ['E 선생님이 “헷갈린다”고 했다', '기록에 없는 말', ('기각', 'color:#DC2626;font-weight:700')]],
              '1.3fr 1fr 0.8fr', 9)
    return (win('다 된 모습 — AI 지적과 내 판단', g, '앱 기입표')
            + caption('AI 지적마다 기록 원문을 다시 읽고 받아들일지 정한다. 내용은 예시다'))


# ═════════════ 12/16 밤 점검 — 12/18 테스트 2일차 (T1 · T2 정리 · T3) ═════════════
@mini('test_day1_sum_done')
def test_day1_sum_done():
    f = _grid(['날짜', '핵심 발견 (본 것만)', '누구'],
              [['12/17', 'B에서 반을 고르는 곳에서 멈추고 “반은 어디서 골라요?”라고 물었다', 'T1'],
               ['12/17', 'A에서는 반 줄의 ＋를 바로 눌렀다', 'T1 · T2'],
               ['12/17', 'B를 먼저 본 T2는 A로 넘어가서 더 빨랐다', 'T2']],
              '40px 1fr 46px', 9)
    n = _grid(['', 'A', 'B'],
              [['평균 걸린 시간', '1분 15초', '2분 10초'],
               ['멈춘 곳 (두 사람 합)', '1', '3'],
               ['도움 없이 끝낸 사람', '2명', '1명']],
              '1.2fr 1fr 1fr', 9.5)
    memo = (f'<div style="font-size:10px;padding:6px 8px;line-height:1.5">T3에서 지켜볼 곳: B에서 반을 고르는 화면. '
            f'T2처럼 두 번째로 본 안이 빨라지는지도 본다 (어젯밤 AI 점검 ‘아직 모름’).</div>')
    return (win('다 된 모습 1 — 가설 탭 핵심 발견 맨 아래 새 줄', f, '앱 기입표')
            + win('다 된 모습 2 — AI가 정리한 A · B 숫자 (확인만)', n, '앱 기입표')
            + win('다 된 모습 3 — 휴대폰 메모', memo, '앱 기입표')
            + caption('숫자와 문장은 지어낸 예시다. 두 사람 숫자라 아직 결론은 내리지 않는다'))

@mini('test_day2_done')
def test_day2_done():
    g = _grid(['누구 · 안', '과업', '걸린 시간', '멈춘 곳', '도움 없이', '한 말'],
              [[('T1 · T2', 'color:#6B7280'), ('어제 8줄', 'color:#6B7280'), '', '', '', ''],
               ['T3 · A', '1', '1분 20초', '0', '예', ''],
               ['T3 · A', '2', '0분 40초', '0', '예', '“여기 다 보이네요”'],
               ['T3 · B', '1', '2분 0초', '1 (반 고르기)', '예', ''],
               ['T3 · B', '2', '1분 10초', '1 (목록 끝까지)', '예', '[내 생각: 확인할 곳이 안 보임]']],
              '50px 26px 1fr 1fr 40px 1fr', 8.5)
    return (win('다 된 모습 — 시트 A · B 테스트 표에 T3 4줄 추가', g, '앱 기입표')
            + caption('숫자 · 한 말은 지어낸 예시다. 한 말은 “따옴표”, 내 생각은 [대괄호]로 따로 적는다'))

@mini('test_prep_html_done')
def test_prep_html_done():
    memo = _grid(['', '휴대폰 메모 한 장'],
                 [['과업 1', '“오늘 TPG 단어 시험 답지를 여기서 올려 주세요.”'],
                  ['과업 2', '“TPC 반 답지도 올렸는지 확인하고, 안 올렸으면 올려 주세요.”'],
                  ['A 주소', '[앱 주소]/test/a-class-list.html'],
                  ['B 주소', '[앱 주소]/test/b-create-button.html'],
                  ['순서', 'T1 A → B · T2 B → A (오늘 13:30) · T3 A → B (내일 13:30)'],
                  ['물을 것', '끝나고 “둘 중 어느 쪽이 더 편하셨어요? 왜요?” 하나만']], '52px 1fr', 9.5)
    msg = (f'<div style="padding:6px 8px;font-size:10px"><span style="background:#FEF3C7;border-radius:8px;padding:3px 7px;display:inline-block">'
           f'선생님, 오늘 1시 30분에 10분만 시간 괜찮으실까요? 시험 앱 올리는 화면 두 가지를 눌러 봐 주시면 돼요.</span></div>')
    return (win('다 된 모습 1 — 휴대폰 메모 (테스트 때 이것만 보고 진행)', memo, '앱 기입표')
            + win('다 된 모습 2 — 선생님께 보낸 확인 메시지 (예)', msg, '캔버스')
            + caption('테스트는 Figma가 아니라 이미 만든 테스트 화면 A · B(휴대폰 브라우저)로 한다. 반 이름 · 문장은 예시다'))

@mini('test_prep_wire_done')
def test_prep_wire_done():
    memo = _grid(['', '휴대폰 메모 한 장'],
                 [['과업 1', '“오늘 TPG 단어 시험 답지를 여기서 올려 주세요.”'],
                  ['과업 2', '“TPC 반 답지도 올렸는지 확인하고, 안 올렸으면 올려 주세요.”'],
                  ['언제', '12/18(금) 13:30부터 한 분씩 10분 (T1 → T2 → T3)'],
                  ['순서', 'T1 A → B · T2 B → A · T3 A → B'],
                  ['화면', '폰 테스트 링크 A · B (와이어 화면 그대로) — 12/18 아침에 붙여 넣기'],
                  ['물을 것', '끝나고 “둘 중 어느 쪽이 더 편하셨어요? 왜요?” 하나만']], '52px 1fr', 9.5)
    msg = (f'<div style="padding:6px 8px;font-size:10px"><span style="background:#FEF3C7;border-radius:8px;padding:3px 7px;display:inline-block">'
           f'선생님, 내일(금) 1시 30분 이후에 10분만 시간 괜찮으실까요? 시험 앱 올리는 화면 두 가지를 눌러 봐 주시면 돼요.</span></div>')
    return (win('다 된 모습 1 — 휴대폰 메모 (12/18 테스트 때 이것만 보고 진행)', memo, '앱 기입표')
            + win('다 된 모습 2 — 선생님께 보낸 확인 메시지 (예)', msg, '캔버스')
            + caption('테스트는 내가 만든 와이어 A · B 화면을 그대로 옮긴 폰 링크로 한다. 반 이름 · 문장은 예시다'))


# ═════════════ 12/17 01:10 — 테스트는 와이어를 옮긴 폰 링크로 ═════════════
@mini('phone_link_a_done')
def phone_link_a_done():
    caps = (f'<div style="display:flex;gap:5px;padding:6px;overflow-x:auto">'
            + _wf('A-시험 목록', _wire_list(), 86) + _wf('A-올리기', _wire_preview(), 86) + _wf('A-올리기-완료', _wire_done(), 80) + '</div>')
    phone = (f'<div style="display:flex;gap:10px;align-items:flex-start;padding:6px">'
             f'<div style="width:118px;border:2px solid #111;border-radius:14px;padding:5px;background:#fff">'
             f'<div style="font-size:8px;color:{SUB};background:{GRAY};border-radius:6px;padding:2px 4px;margin-bottom:4px;white-space:nowrap;overflow:hidden">🔒 …/test/a.html</div>'
             f'<div style="display:flex;flex-direction:column;gap:3px;font-size:8.5px">{_wire_list()}</div></div>'
             + _grid(['확인', '결과'], [['와이어와 같은 화면 · 문구', '✓'], ['과업 1 끝까지 눌림', '✓'], ['로그인 없이 열림', '✓']], '1fr 34px', 9.5) + '</div>')
    return (win('1 — Figma 와이어 Frame을 캡처해 AI 채팅에 붙인다', caps, '캔버스')
            + win('2 — 폰에서 링크를 열면 와이어와 같은 화면이 눌러진다', phone, '휴대폰')
            + caption('디자인은 Figma 와이어가 기준이다. 링크는 그 화면을 그대로 옮긴 테스트용이라 화면 · 문구를 새로 바꾸지 않는다. 주소는 예시다'))

@mini('test_ready_link_done')
def test_ready_link_done():
    ok = 'color:#15803D;font-weight:700'
    chk = _grid(['점검', '결과'],
                [['A 링크 과업 1 · 2', ('끝까지 눌림 ✓', ok)],
                 ['B 링크 과업 1 · 2', ('끝까지 눌림 ✓', ok)],
                 ['A · B 같은 문구', ('‘답지 사진’ · ‘올리기’로 통일 ✓', ok)],
                 ['내 폰 · 다른 폰에서 열기', ('로그인 없이 열림 ✓', ok)]], '1.3fr 1fr', 9.5)
    card = _grid(['', '테스트 때 들고 갈 메모'],
                 [['과업 1', '“테스트로 ABC 반 답지 한번 올려 주세요.”'],
                  ['과업 2', '“BCD 반 답지가 올라가 있는지 보고, 없으면 올려 주세요.”'],
                  ['링크', 'A …/test/a.html · B …/test/b.html'],
                  ['순서', 'E 선생님 A안 → B안 · A 선생님 B안 → A안']], '52px 1fr', 9.5)
    return (win('다 된 모습 1 — 오전 점검 결과', chk, '캔버스')
            + win('다 된 모습 2 — 휴대폰 메모 한 장', card, '앱 기입표')
            + caption('파일럿에서 고친 과업 문장을 그대로 옮긴다. 반 이름 · 주소는 예시다'))

@mini('b_three_png_done')
def b_three_png_done():
    first = _g('시험 목록', True) + _g('TPH 16:50 · 올림 ✓') + _g('', h=34) + f'<div style="text-align:right"><span style="background:#6B7280;color:#fff;border-radius:10px;padding:1px 6px">＋ 만들기</span></div>'
    pick = _g('사진 고르기', True) + _g('📷 찍기') + _g('최근 사진', h=40, center=True) + _g('다음', center=True, dark=True)
    conf = _g('확인', True) + _g('반 ▾ TPG') + _g('날짜 ▾ 오늘') + _g('사진 1장', h=18, center=True) + _g('올리기', center=True, dark=True)
    secB = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px;background:#FAFAFA">'
            f'<div style="font-size:9px;font-weight:700">와이어 B</div>'
            f'<div style="display:flex;gap:3px;align-items:flex-start">' + _wf('B-첫 화면', first, 72, hl=True, tag_='A 복제')
            + _wf('B-사진 고르기', pick, 72, hl=True, tag_='새') + _wf('B-확인', conf, 72, hl=True, tag_='새') + '</div></div>')
    files = _grid(['내려받기 폴더', ''], [['B-첫 화면.png', '✓'], ['B-사진 고르기.png', '✓'], ['B-확인.png', '✓']], '1fr 30px', 9.5)
    return (win('다 된 모습 1 — 와이어 B 3장 (Figma에서는 그리기만)', secB, '캔버스')
            + win('다 된 모습 2 — 내일 아침 b.html 만들 PNG 3장', files, '내려받기 폴더')
            + caption('상자 · 버튼은 A 컴포넌트를 Assets에서 끌어 쓴다. 반 설정 · 재시험 창은 A 것을 같이 쓰니 다시 그리지 않는다. 문구는 예시다'))

@mini('b_two_png_done')
def b_two_png_done():
    first = _g('시험 목록', True) + _g('TPH 16:50 · 올림 ✓') + _g('', h=34) + f'<div style="text-align:right"><span style="background:#6B7280;color:#fff;border-radius:10px;padding:1px 6px">＋ 만들기</span></div>'
    add = _g('시험 추가', True) + _g('반 고르기 ▾') + _lab('날짜') + _g('오늘') + _lab('답지 사진') + _g('＋ 사진 (사진첩)', h=22, center=True) + _g('올리기', center=True, dark=True)
    secB = (f'<div style="border:1.5px dashed #9CA3AF;border-radius:6px;padding:4px;background:#FAFAFA">'
            f'<div style="font-size:9px;font-weight:700">와이어 B</div>'
            f'<div style="display:flex;gap:5px;align-items:flex-start">' + _wf('B-첫 화면', first, 86, hl=True, tag_='A 복제')
            + _wf('B-시험 추가', add, 86, hl=True, tag_='A 복제') + '</div></div>')
    files = _grid(['내려받기 폴더', ''], [['B-첫 화면.png', '✓'], ['B-시험 추가.png', '✓']], '1fr 30px', 9.5)
    return (win('다 된 모습 1 — 와이어 B 2장 (둘 다 A 화면 복제해서 고침)', secB, '캔버스')
            + win('다 된 모습 2 — 내일 아침 b.html 만들 PNG 2장', files, '내려받기 폴더')
            + caption('사진은 A처럼 휴대폰 사진첩에서 고른다. 완료 · 반 설정 · 재시험 창 등 나머지는 A 화면을 그대로 쓴다. 문구는 예시다'))


# ═════════════ 12/17 밤 점검 — 12/19 A안 · B안 고르기 (E · A 선생님 두 분 테스트 뒤) ═════════════
@mini('pick_ab_done')
def pick_ab_done():
    f = _grid(['날짜', '핵심 발견 (본 것만)', '누구'],
              [['12/18', 'B안 시험 추가에서 반 칸을 비운 채 사진부터 넣으려 했다', 'E'],
               ['12/18', 'A안에서는 BCD 카드가 빨간색이라 안 올린 걸 바로 알았다', 'E · A']],
              '40px 1fr 44px', 9)
    n = _grid(['', 'A안', 'B안'],
              [['평균 걸린 시간 (초)', '45초', '70초'],
               ['평균 화면 수', '3', '5'],
               ['실수 · 헷갈림 (두 분 합)', '0번', '2번'],
               ['도움 없이 끝낸 분', '2명', '1명'],
               ['BCD 안 올린 걸 맞게 안 분', '2명', '1명']],
              '1.2fr 1fr 1fr', 9.5)
    hl = 'background:#FEF3C7'
    d = _grid(['날짜', '정할 것', '고른 것', '이유'],
              [[('12/11', 'color:#9CA3AF'), ('해결 방향', 'color:#9CA3AF'), ('A안 + B안 테스트', 'color:#9CA3AF'), ('…', 'color:#9CA3AF')],
               [('12/19', hl), ('A안 · B안 중 무엇으로', hl), ('A안 반 목록형', hl), ('두 분 모두 A안이 빠르고 실수 0 대 2, BCD도 둘 다 알아챔. B안의 ‘＋ 만들기’는 가져올 점', hl)]],
              '36px 1fr 1fr 1.6fr', 9)
    return (win('다 된 모습 1 — 가설 탭 핵심 발견 맨 아래 새 줄 (직접)', f, '시트')
            + win('다 된 모습 2 — AI가 정리한 두 분 숫자 (확인만)', n, '시트')
            + win('다 된 모습 3 — 결정 기록 탭 12/11 줄 아래 새 줄', d, '시트')
            + caption('노란 줄 = 오늘 쓰는 곳. 결과 칸은 출시 뒤에 채운다. 숫자 · 고른 안은 지어낸 예시라 실제 기록대로 고른다'))

@mini('fix_list_done')
def fix_list_done():
    ok, no = 'color:#15803D;font-weight:700', 'color:#DC2626;font-weight:700'
    g = _grid(['#', 'AI 초안 (고칠 곳 · 근거)', '내 판단'],
              [['1', '안 올린 반 카드를 맨 위로 — E · A 선생님 둘 다 BCD를 찾느라 목록을 내림', ('고침', ok)],
               ['2', '올리기 화면 날짜 칸을 더 눈에 띄게 — A 선생님이 날짜를 다시 확인함', ('고침', ok)],
               ['3', '날짜 칩에 요일 넣기 — 근거 없음', ('뺌: 기록에 없음', no)],
               ['4', 'B안의 ‘＋ 만들기’를 첫 화면에도 — 진 안에서 가져올 점', ('고침 (내가 더함)', ok)]],
              '18px 1fr 92px', 9)
    return (win('다 된 모습 — Figma 고른 안 섹션 옆 고칠 목록', g, '캔버스')
            + caption('두 분 다 실수하거나 헷갈린 곳 → 한 분 → 내 생각 순으로 번호. 뺀 줄 · 더한 줄과 이유가 사례의 ‘테스트로 고친 점’ 근거다. 내용은 예시다'))

@mini('test_summary_done')
def test_summary_done():
    s = (f'<div style="font-size:10px;padding:6px 8px;line-height:1.6">'
         f'E · A 선생님 두 분께 같은 과업 두 개를 A안과 B안으로 해 보게 하고, 보는 순서를 바꿔 가며 걸린 시간, 화면 수, 실수를 기록했다.<br>'
         f'A안은 평균 45초에 실수가 없었고 두 분 모두 안 올린 반을 바로 알아챘지만, B안은 70초에 실수가 2번 있었다.<br>'
         f'그래서 A안 반 목록형을 골랐고, 안 올린 반을 맨 위에 두는 것 등 네 가지를 고친다.</div>')
    m = _grid(['AI 초안에서 고친 것', '이유'],
              [['“크게 빨라졌다” → 숫자만 남김', '두 분 결과라 부풀리지 않는다']], '1fr 1fr', 9)
    return (win('다 된 모습 1 — 사례 요약 탭 ‘테스트 결과’ 칸', s, '시트')
            + win('다 된 모습 2 — 고친 점 한 줄', m, '앱 기입표')
            + caption('누구를 어떻게 · 숫자 · 고른 것과 고칠 점, 세 문장. 숫자는 지어낸 예시다'))

@mini('take_home_done')
def take_home_done():
    s = _grid(['정리 한 장', ''],
              [['문제', '처음 온 사람은 빈 좌석이 어디인지 몰라 한 바퀴 돈다'],
               ['결정 1', '첫 화면을 좌석 지도로 — 빈 자리가 바로 보이게'],
               ['결정 2', '예약은 좌석 누르고 한 번 더 확인 — 실수 예약 방지'],
               ['결정 3', '빈 좌석이 없을 때 대기 대신 가까운 열람실 안내'],
               ['화면', '좌석 지도 · 예약 확인 · 빈 좌석 없음 (3장)'],
               ['다음 확인', '실제로 2분 안에 끝나는지 한 명에게 시켜 보기']], '56px 1fr', 9.5)
    t = _grid(['단계', '계획', '실제'],
              [['문제 · 시나리오', '50분', '55분'], ['와이어 · 주요 화면', '110분', '120분 (지도 그리기)'], ['정리', '20분', '15분']], '1.2fr 50px 1fr', 9)
    return (win('다 된 모습 1 — Figma 마지막 Frame', s, '캔버스')
            + win('다 된 모습 2 — 넘긴 곳 적기', t, '앱 기입표')
            + caption('결정마다 이유가 한 줄씩 붙어 있으면 된다. 내용과 시간은 예시다'))


# ═════════════ 12/18 밤 점검 — 12/20 고른 안 보완 · 남은 화면 · 주간 기록 · 배민 뜯어보기 ═════════════
@mini('fix_wire_done')
def fix_wire_done():
    red = 'background:#FEE2E2;border-radius:3px;padding:2px 4px'
    before = _g('시험 목록', True) + _g('CDE · 올림') + _g('ABC · 아직') + f'<div style="{red}">BCD · 아직</div>'
    after = _g('시험 목록', True) + f'<div style="{red}">ABC · 아직 ＋</div>' + f'<div style="{red}">BCD · 아직 ＋</div>' + _g('CDE · 올림')
    sec = (f'<div style="display:flex;gap:8px;align-items:flex-start;padding:6px">'
           + _wf('A-첫 화면-테스트 전', before, 100) + _wf('A-첫 화면', after, 100, hl=True, tag_='고침 1')
           + '<div style="font-size:9px;align-self:center;color:#374151;line-height:1.5">고칠 목록<br><b>1 ✓</b> 안 올린 반 위로<br><b>2 ✓</b> 날짜 칸 강조<br>4 ✓ ＋ 만들기</div></div>')
    return (win('다 된 모습 — 고른 안 섹션 (테스트 전 화면은 왼쪽에 복사본으로)', sec, '캔버스')
            + caption('복사본 이름 끝에 -테스트 전을 붙여 두면 사례 페이지에 테스트 전 화면과 고친 화면을 나란히 넣을 수 있다. 화면 · 문구는 예시다'))

@mini('remain_list_done')
def remain_list_done():
    ok, no = 'color:#15803D;font-weight:700', 'color:#DC2626;font-weight:700'
    g = _grid(['화면 · 상태', 'Figma', '언제'],
              [['첫 화면', ('○', ok), '—'],
               ['올리기', ('○', ok), '—'],
               ['올리기-실패', ('×', no), '12/21 (상태라 뒤로)'],
               ['같은 시험 두 번 올림 (12/19 밤 더함)', ('×', no), '12/22'],
               ['재시험 올리기', ('×', no), '12/21 (핵심 화면 먼저)']],
              '1.5fr 44px 1fr', 9)
    return (win('다 된 모습 — 화면 목록 표 옆 ○ · × 와 만들 날짜', g, '시트 · 채팅')
            + caption('× 인 줄은 모두 날짜가 있어야 끝이다. 핵심 화면 먼저, 상태 화면은 뒤. 날짜 · 화면은 예시다'))

@mini('weekly_1220_example')
def weekly_1220_example():
    g = _grid(['항목', '예'],
              [['이번 주 결과물', '와이어 A · B, 폰 테스트 링크 2개, E · A 선생님 테스트 기록, A · B 결정, 고칠 목록, 고친 와이어'],
               ['넘친 블록 · 몇 분', '12/16 와이어 A +60분'],
               ['못 끝낸 것 → 언제', '올리기-실패 화면 → 12/21'],
               ['사례에 쓸 결정', '문제: 어느 안이 덜 헷갈리나 → 선택지: A안 · B안 → 고른 이유: 테스트 숫자 → 결과: 12/29 테스트에서 확인'],
               ['채용 기준 빈 칸', '사용성 테스트 경험 → 12/18 테스트로 채움']],
              '86px 1fr', 9.5)
    return (win('다 된 모습 — 앱 ‘주간 회고’ 채운 모습', g, '앱 기입표')
            + caption('숫자 · 날짜는 예시다. 이번 주에 실제로 한 것으로 바꿔 적는다'))

@mini('tear_baemin_example')
def tear_baemin_example():
    shots = ''.join(f'<div style="width:52px;flex:none;text-align:center;font-size:8.5px"><div style="height:80px;border:1px solid #9CA3AF;border-radius:6px;background:#F9FAFB;'
                    f'display:grid;place-items:center;color:{SUB}">{E(t)}</div>캡처 {i}</div>' for i, t in enumerate(['가게 메뉴', '메뉴 옵션', '담기 완료', '장바구니', '주문 전'], 1))
    g = _grid(['질문', '내 답 (예시)'],
              [['어떤 문제를 풀려고', '옵션을 고르고 바로 담아 주문을 빨리 끝내게 — 캡처 2'],
               ['누구를 위한 것', '여러 메뉴를 한 번에 시키는 사람 — 캡처 4'],
               ['다른 방법은', '추측: 담을 때마다 장바구니 화면으로 넘기기'],
               ['무엇을 포기했나', '옵션 화면이 길어 한 번에 안 보인다 — 캡처 2'],
               ['무엇으로 성공을 쟀나', '추측: 담기를 누른 사람 중 주문까지 간 비율']],
              '1fr 1.6fr', 9.5)
    return (win('다 된 모습 1 — 화면이 바뀔 때마다 캡처하고 번호 붙이기', f'<div style="display:flex;gap:4px;padding:6px;overflow:hidden">{shots}</div>', '휴대폰')
            + win('다 된 모습 2 — 앱 기입표 「뜯어보기」', g, '앱 기입표')
            + caption('주문하기는 누르지 않는다. 답 끝에 근거 캡처 번호, 화면에서 못 본 것은 앞에 ‘추측:’. 화면 이름과 답은 지어낸 예시다'))


# ═════════════ 12/19 저녁 형진 님 지적 — 12/19 22:00 · 12/20 블록을 실제 자료(teuim · 고칠 것 그림) 기준으로 ═════════════
@mini('edge_case_1219')
def edge_case_1219():
    g = _grid(['AI가 낸 예외 (그림에 화면 없음)', '형진 님 판단'],
              [['사진 올리는 중 인터넷이 끊김', ('일어남', 'color:#15803D;font-weight:700')],
               ['같은 반 · 같은 날에 시험을 두 번 올림', ('일어남', 'color:#15803D;font-weight:700')],
               ['다른 반에 잘못 올림', ('드묾', 'color:#B45309;font-weight:700')],
               ['학부모 결제 실패', ('근거 없음', 'color:#DC2626')]], '1.6fr 80px', 9.5)
    return (win('다 된 모습 — 채팅에서 AI 표에 판단만 단 모습', g, '채팅')
            + caption('판단은 학원에서 실제로 겪어 봤는지로 고른다. ‘일어남’만 남은 화면 목록에 들어간다. 줄 내용은 예시다'))

@mini('fix_wire_1220')
def fix_wire_1220():
    red = 'border-left:3px solid #E0483D;padding:2px 4px;margin:2px 0;background:#fff'
    grn = 'border-left:3px solid #2E9E55;padding:2px 4px;margin:2px 0;background:#fff'
    before = _g('오늘 반 목록', True) + _g('ABC          ＋') + _g('BCD          ＋') + _g('CDE          ＋')
    after = (_g('오늘 반 목록', True)
             + f'<div style="{red}">ABC  ⚙<br>[＋ 시험 추가] [시험 없음]</div>'
             + f'<div style="{red}">BCD  ⚙<br>[＋ 시험 추가] [시험 없음]</div>'
             + f'<div style="{grn}">CDE  ⚙ · 올림</div>')
    sec = (f'<div style="display:flex;gap:8px;align-items:flex-start;padding:6px">'
           + _wf('A-첫 화면-테스트 전', before, 104) + _wf('A-첫 화면', after, 120, hl=True, tag_='고침')
           + '<div style="font-size:9px;align-self:center;color:#374151;line-height:1.5">고칠 것 그림<br>① 반 카드 ✓<br>③ 시험 추가<br>④ 시험 수정<br>⑥ 사진 크게 보기</div></div>')
    return (win('다 된 모습 — Figma A 섹션 (테스트 전 복사본은 왼쪽)', sec, '캔버스')
            + caption('고친 화면이 teuim 실제 앱과 같으면 된다. 오른쪽 목록은 Figma용_실제앱_추가수정_1219_예외추가.png의 ‘고칠 것’ 네 묶음'))

@mini('remain_list_1220')
def remain_list_1220():
    g = _grid(['Frame 이름', '그림', '그릴 블록'],
              [['A-첫 화면-수업 없음 · 찾는 반 없음 · 공휴일', '②', '12/21 08:00'],
               ['A-첫 화면-메뉴 · 달력 창', '②', '12/21 08:00'],
               ['A-반 설정 (고치기) · A-고정 시험 만들기', '⑤', '12/21 09:00'],
               ['A-학생 창 · A-재시험 추가 창', '⑤', '12/21 09:00'],
               ['A-시험 추가-이미 있음 · 반 안 고름 · A-미루기-같은 날', '⑦', '12/21 10:10'],
               ['A-올리기-사진 실패 · A-첫 화면-저장 안 됨 · 연결 실패', '⑦', '12/21 10:10']],
              '1.8fr 30px 70px', 8.5)
    return (win('다 된 모습 — AI가 묶은 남은 와이어 목록', g, '채팅')
            + caption('그림 번호는 Figma용_실제앱_추가수정_1219_예외추가.png의 섹션 번호. 와이어를 다 그린 다음 12/22부터 디자인'))


# ═════════════ 12/19 밤 점검 — 12/21 A안 디자인 시작 (시각 방향 · UI 키트 · 첫 화면) ═════════════
@mini('visual_dir_1221')
def visual_dir_1221():
    kw = _grid(['키워드', '뜻 (화면에서 어떻게)', '가져올 레퍼런스'],
               [['한눈에 보임', '반 카드 색 띠와 반 이름이 먼저 보인다', '토스 홈 카드 굵은 제목'],
                ['차분함', '바탕은 흰색 · 회색, 색은 상태에만 쓴다', '당근 목록 화면 여백'],
                ['빨리 누름', '버튼 높이 48, 누르는 곳은 카드 아래 한 줄', '배민 장바구니 담기 버튼']],
               '70px 1.4fr 1fr', 9)
    st = ('<div style="display:flex;gap:6px;padding:4px 8px 8px;font-size:9px">'
          + ''.join(f'<span style="display:flex;align-items:center;gap:3px"><span style="width:12px;height:12px;border-radius:3px;background:{c}"></span>{E(t)}</span>'
                    for c, t in [('#2E9E55', '올림'), ('#E0483D', '안 올림'), ('#F08C2E', '재시험'), ('#9CA3AF', '시험 없음')])
          + '</div>')
    return (win('다 된 모습 — Figma ‘시각 방향’ Frame 한 장', kw + st, '캔버스')
            + caption('상태 색(초록 · 빨강 · 주황)은 테스트에서 확인한 것이라 그대로 두고, 나머지(바탕 · 글자 · 모서리)를 키워드로 정한다. 레퍼런스는 예시다'))

@mini('kit_1221')
def kit_1221():
    v = _grid(['변수 (Semantic)', '가리키는 값', '쓰는 곳'],
              [['background/success/default', 'green/500', '올린 반 띠'],
               ['background/danger/default', 'red/500', '안 올린 반 띠'],
               ['background/warning/default', 'orange/500', '재시험 띠'],
               ['background/surface/default', 'white', '카드 바탕'],
               ['text/default/default', 'gray/900', '반 이름'],
               ['space/400 · radius/200', '16 · 8', '카드 안 여백 · 모서리']],
              '1.6fr 70px 1fr', 8.5)
    c = ('<div style="display:flex;gap:6px;padding:6px 8px;font-size:9px;flex-wrap:wrap">'
         + ''.join(f'<span style="border:1px dashed #7C3AED;border-radius:4px;padding:2px 6px;color:#7C3AED">◆ {E(n)}</span>'
                   for n in ['button (시험 추가 · 날짜 칩)', 'search-field (반 검색)'])
         + '</div>')
    t = _grid(['텍스트 스타일', '크기/줄 간격'],
              [['heading/large', '24/32 Bold'], ['heading/medium', '20/28 Bold'], ['body/medium', '16/24 Regular'], ['body/small', '14/20 Regular'], ['label/medium', '16/16 Bold']],
              '1fr 1fr', 8.5)
    return (win('다 된 모습 1 — 변수 창 Semantic 컬렉션', v, '변수 창')
            + win('다 된 모습 2 — 텍스트 스타일 5개 · ‘키트’ 페이지 부품 2개', t + c, '캔버스')
            + caption('색 이름은 naming_guide 확정판(속성/역할/변형). 값은 예시라 12/24에 정한 시각 방향대로 넣는다'))

@mini('first_screen_1221')
def first_screen_1221():
    def card(name, col, body, dim=False):
        bg = '#F3F4F6' if dim else '#fff'
        bl = f'border-left:4px solid {col};' if col else ''
        return (f'<div style="{bl}background:{bg};border-radius:6px;padding:3px 5px;box-shadow:0 1px 2px rgba(0,0,0,.08);'
                f'{"color:#9CA3AF;" if dim else ""}"><b>{E(name)}</b> <span style="float:right">⚙</span><br>{body}</div>')
    btn = '<span style="border:1px solid #D1D5DB;border-radius:4px;padding:0 4px">＋ 시험 추가</span> <span style="border:1px solid #111;border-radius:4px;padding:0 4px">시험 없음</span>'
    hi = ('<div style="font-weight:700">2026년 12월 ▾ <span style="background:#111;color:#fff;border-radius:8px;padding:0 4px">오늘</span></div>'
          '<div style="background:#F3F4F6;border-radius:4px;padding:2px 4px;color:#6B7280">반 검색 (예: TPG, 티피지)</div>'
          + card('TWC · 5명', '#2E9E55', '시험 1개 올림')
          + card('TPA · 5명', '#E0483D', btn)
          + card('TPH 재시험', '#F08C2E', '김하나 · 박세나')
          + card('TPG · 5명', '', '✓ 오늘 시험 없음', dim=True))
    lo = _g('반 검색') + _g('TWC   ＋') + _g('TPA   ＋') + _g('TPH   ＋')
    sec = (f'<div style="display:flex;gap:8px;align-items:flex-start;padding:6px">'
           + _wf('시험 목록-기본 (wireframe)', lo, 96) + '<div style="align-self:center;font-size:14px">→</div>'
           + _wf('시험 목록-기본 (디자인 페이지)', hi, 170, hl=True, tag_='새로'))
    return (win('다 된 모습 — 디자인 페이지의 시험 목록-기본', sec, '캔버스')
            + caption('반 카드는 component 페이지 card-class를 복제한 키트 쪽 card-class 하나에 status 4가지(success 올림 · danger 안 올림 · retest 재시험 · none 시험 없음). 색 · 글자는 키트 변수와 스타일만 쓴다. 반 이름은 teuim 실제 앱 화면 기준 예시'))


# ═════════════ 12/19 20시 형진 님 — 와이어 다 그리고 디자인 (12/21 남은 와이어 · 상태 화면 디자인) ═════════════
def _wrow(names, w=78):
    return ('<div style="display:flex;gap:6px;align-items:flex-start;padding:6px;flex-wrap:wrap">'
            + ''.join(_wf(n, b, w) for n, b in names) + '</div>')

@mini('wire_state_1221')
def wire_state_1221():
    top = _g('12월 ▾        ●', True)
    red = 'background:#FEE2E2;border-radius:3px;padding:2px 4px'
    comp = 'border:1.5px dashed #7C3AED;border-radius:3px;padding:2px 4px;background:#fff;color:#5B21B6'
    names = [('A-첫 화면-수업 없음', top + _g('반 검색') + _g('empty-text', h=60, center=True)),
             ('A-첫 화면-검색 없음', top + _g('XYZ                ×') + _g('empty-text', h=60, center=True)),
             ('A-첫 화면-공휴일', top + f'<div style="{red}">banner · 공휴일</div>' + _g('TPA  ＋') + _g('TPG  ＋')),
             ('◆ menu (부품)', f'<div style="{comp}">메뉴 줄 1<br>메뉴 줄 2<br>메뉴 줄 3</div>'),
             ('◆ date-picker (부품)', f'<div style="{comp};text-align:center">‹ 2026년 12월 ›<br>▢▢▢▢▢▢▢<br>▢▢▢▢▢▢▢<br>…</div>')]
    return (win('다 된 모습 — 피드백 후 섹션 ② 3장 + component 페이지 부품 2개', _wrow(names, 62), '캔버스')
            + caption('Frame은 상태 3장뿐. menu · date-picker는 Frame 없이 부품으로 만들고 A-첫 화면에서 Open overlay로 띄운다. 이름은 Figma용_실제앱_추가수정_1220_이름표.png ②'))

@mini('wire_class_1221')
def wire_class_1221():
    comp = 'border:1.5px dashed #7C3AED;border-radius:3px;padding:2px 4px;background:#fff;color:#5B21B6'
    names = [('A-반 설정', _g('TPA 반 설정', True) + _g('학생 chip 5개') + f'<div style="{comp}">card-fixed-exam</div>' + _g('＋ 고정 시험')),
             ('A-고정 시험 만들기', _g('고정 시험', True) + _g('교재') + _g('요일 월 수 금') + _g('범위') + _g('저장', dark=True)),
             ('A-고정 시험 수정', _g('고정 시험', True) + _g('교재') + _g('요일 월 수 금') + _g('저장', dark=True) + '<div style="color:#E0483D;text-align:center">그만하기</div>'),
             ('dialog (학생 이름)', f'<div style="{comp}">김하나<br>반 옮기기<br>퇴원</div>'),
             ('dialog (재시험 추가)', f'<div style="{comp}">TPA 재시험<br>날짜<br>김하나 · 박세나</div>')]
    return (win('다 된 모습 — 피드백 후 섹션 ⑤ (점선 = 부품 · dialog, Frame 없음)', _wrow(names, 70), '캔버스')
            + caption('A-반 화면은 A-반 설정으로 이름만 바꾼다. 학생 이름 · 재시험 추가는 기존 dialog(폭 330)를 Open overlay로. 반 · 학생 이름은 예시'))

@mini('wire_edge_1221')
def wire_edge_1221():
    red = 'border:1.5px solid #E0483D;border-radius:3px;padding:2px 4px'
    dark = 'background:#374151;color:#fff;border-radius:3px;padding:2px 4px'
    org = 'background:#FFF4E5;border:1.5px solid #F08C2E;border-radius:3px;padding:2px 4px'
    names = [('A-시험 추가-같은 시험', _g('시험 추가', True) + f'<div style="{red}">banner · 이미 있는 시험</div>' + f'<div style="{dark}">toast</div>'),
             ('A-시험 추가-빠짐', _g('시험 추가', True) + f'<div style="{red}">chip state=error</div>'),
             ('A-시험 수정-같은 날', _g('미루기 dialog', True) + f'<div style="{dark}">toast · 같은 날</div>'),
             ('A-시험 추가-실패', _g('시험 추가', True) + f'<div style="{red}">photo-item state=error</div>'),
             ('A-첫 화면-저장 실패', _g('TPA  ＋') + f'<div style="{dark}">save-bar · 다시 시도</div>'),
             ('A-첫 화면-연결 실패', f'<div style="{org}">banner status=warning</div>' + _g('TPA  ＋'))]
    return (win('다 된 모습 — 피드백 후 섹션 ⑦ 예외 여섯 장', _wrow(names, 76), '캔버스')
            + caption('장마다 바뀌는 것은 하나뿐. A-시험 추가-실패는 기존 A-올리기-실패 이름만 바꾼 것. 이름은 Figma용_실제앱_추가수정_1220_이름표.png ⑦'))

@mini('state_design_1222')
def state_design_1222():
    sec = ('<div style="display:flex;gap:8px;align-items:flex-start;padding:6px">'
           + _wf('시험 목록-수업 없음 (wireframe)', _g('12월 ▾', True) + _g('이 날은 수업이 없어요', h=60, center=True), 96)
           + '<div style="align-self:center">→</div>'
           + _wf('시험 목록-수업 없음 (디자인)', '<b>2026년 12월 ▾</b><div style="background:#F3F4F6;border-radius:4px;padding:2px 4px;color:#6B7280">반 검색</div>'
                 '<div style="text-align:center;color:#6B7280;padding:24px 0">이 날은 수업이 없어요</div>', 120, hl=True, tag_='디자인'))
    return win('다 된 모습 — 와이어 → 디자인 (첫 화면 상태 화면 모두 같은 방식)', sec, '캔버스') + caption('디자인 페이지에서도 Frame 이름은 형진 님 wireframe 이름 그대로. 색 · 글자는 키트 변수와 스타일만')

@mini('state_design_1229')
def state_design_1229():
    t = ('<div style="display:flex;gap:6px;padding:6px;flex-wrap:wrap;font-size:9px">'
         '<span style="background:#111827;color:#fff;border-radius:6px;padding:4px 8px">같은 날이에요 · variant=primary</span>'
         '<span style="background:#E0483D;color:#fff;border-radius:6px;padding:4px 8px">저장 안 됨 · 다시 시도 · variant=danger</span></div>')
    return win('다 된 모습 — ◆ toast 부품 두 가지로 예외 여섯 장을 디자인', t, '캔버스') + caption('띠와 토스트를 부품 하나로 만들면 문구만 바꿔 끼운다. 문구는 예시')


@mini('compare_1222')
def compare_1222():
    g = _grid(['서비스', '올릴 곳 찾기', '올렸는지 보이나', '안 하면 알림'],
              [['클래스팅', '3번 (캡처 2)', '추측: 안 보임', '없음'],
               ['하이클래스', '2번 (캡처 5)', '읽음 수만', '추측: 없음'],
               ['구글 클래스룸', '4번 (캡처 8)', '과제만 표시', '마감 알림'],
               [('트임 A안', 'font-weight:700'), '1번 (반 카드 ＋)', '초록 · 빨강 띠', '아직 없음']],
              '64px 1fr 1fr 70px', 8.5)
    c = ('<div style="padding:4px 8px 8px;font-size:9px;border-left:3px solid #7C3AED;margin:0 8px 8px">한 줄 결론: 다른 앱은 올리는 곳이 메뉴 안쪽에 있어 몇 번 더 눌러야 했다. 그래서 A안은 그날 반 목록에서 바로 올리게 했다.</div>')
    return (win('다 된 모습 — 비교표와 한 줄 결론 (사진 올리기 단계 칸은 생략해 보임)', g + c, '채팅')
            + caption('칸 내용은 예시다. 직접 써 본 캡처 번호, 못 본 건 ‘추측:’. 형식은 CASE01/비슷한서비스_비교_방법_예시.png'))


# ═════════════ 12/21 밤 점검 — 12/23 핵심 화면 · 중간 점검 (형진 님 Frame 이름: CASE01/와이어바꿀것/*.png) ═════════════
@mini('core_screens_1223')
def core_screens_1223():
    inp = 'border:1px solid #D1D5DB;border-radius:4px;padding:2px 4px;background:#fff'
    chipd = 'background:#111;color:#fff;border-radius:8px;padding:0 4px'
    chipo = 'border:1px solid #D1D5DB;border-radius:8px;padding:0 4px'
    btn = 'background:#111;color:#fff;border-radius:4px;padding:3px;text-align:center;font-weight:700'
    add = ('<b>‹ TWC 시험 추가</b>'
           f'<div>어느 시험에 넣을까요<div style="{inp}">매주 · 뜯중 1200 Day 1 · 영단어만 쓰기</div></div>'
           f'<div>날짜 <span style="{chipd}">12/21(월)</span> <span style="{chipo}">12/23(수)</span></div>'
           '<div>답안지 <span style="display:inline-block;border:1px dashed #9CA3AF;border-radius:4px;width:34px;height:30px;text-align:center;line-height:30px">＋</span></div>'
           f'<div style="{btn}">올리기</div>')
    edit = ('<b>‹ TWC 시험 수정</b>'
            '<div style="color:#6B7280">2026-12-21(월)</div>'
            f'<div><b>매주 시험</b><br>뜯중 1200 Day 1<div style="{inp}">다음 수업으로 미루기</div><div style="{inp}">한동안 쉬기</div></div>'
            f'<div style="{btn}">저장</div>')
    re_ = ('<b>‹ TPH 재시험 추가</b>'
           f'<div>날짜 <span style="{chipd}">12/23(수)</span></div>'
           f'<div>학생 <span style="{chipd}">김하나 ✓</span> <span style="{chipo}">박세나</span></div>'
           f'<div style="{btn}">추가</div>')
    sec = ('<div style="display:flex;gap:6px;padding:6px;align-items:flex-start">'
           + _wf('시험 추가-기본', add, 108, hl=True) + _wf('시험 수정-기본', edit, 104, hl=True) + _wf('재시험-추가', re_, 96, hl=True) + '</div>')
    return (win('다 된 모습 — 디자인 페이지에 세 장 (키트 부품 · 변수만)', sec, '캔버스')
            + caption('Frame 이름은 형진 님 wireframe 이름 그대로. 칸 모양과 문구는 CASE01/와이어바꿀것 그림 기준 예시이고, 긴 교재 이름(워드마스터 중등 베이직 Day 1 · 영단어만 쓰기)으로 넘침을 본다'))

@mini('heuristic_1223')
def heuristic_1223():
    g = _grid(['원칙 (뜻)', '어느 화면 · 질문', 'AI 판정', '형진 님'],
              [['상태 가시성 (지금 어떤지 바로 보이나)', '시험 목록-기본 · 올렸는지 띠 색만으로 아나', '통과', '맞음'],
               ['오류 방지 (실수를 미리 막나)', '시험 추가-기본 · 날짜 없이 올리기가 눌리나', '고칠 것', ('고침: 날짜 없으면 올리기 꺼짐', 'color:#15803D;font-weight:700')],
               ['일관성 (같은 건 같은 모양인가)', '시험 수정-기본 · 저장 버튼이 시험 추가와 같은 부품인가', '고칠 것', ('아님: 일부러 다름(이유 한 줄)', 'color:#B45309')]],
              '1.2fr 1.4fr 52px 1fr', 8.5)
    return (win('다 된 모습 — 점검표 (AI 초안 → 형진 님 판단)', g, '채팅')
            + caption('AI 판정을 그대로 받지 않고, 고친 것과 안 고친 이유를 남긴다. 이 줄이 사례 페이지 ‘어떻게 다듬었나’ 근거다. 내용은 예시'))

@mini('toss_settings_1223')
def toss_settings_1223():
    hd = '<div style="font-size:8px;color:#6B7280;padding:3px 2px 1px">{}</div>'
    it = lambda t: f'<div style="display:flex;justify-content:space-between;padding:2px 3px;border-radius:3px;border:1.5px dashed #7C3AED;background:#fff"><span>{E(t)}</span><span>›</span></div>'
    dv = '<div style="height:5px;background:#F3F4F6;margin:2px -4px"></div>'
    body = ('<b>전체</b>' + hd.format('section-title · 내 정보') + it('계좌 관리') + it('알림 설정') + dv
            + hd.format('section-title · 보안') + it('비밀번호 바꾸기') + it('로그인 기록'))
    sec = '<div style="display:flex;gap:10px;padding:6px;align-items:flex-start">' + _wf('설정(전체 메뉴)-기본', body, 130, hl=True) + (
        '<div style="font-size:9px;line-height:1.5;padding-top:14px">점선 = ◇ list-item (Instance)<br>회색 굵은 줄 = divider<br>작은 회색 글자 = section-title<br>메뉴 이름은 예시</div></div>')
    return win('다 된 모습 — 묶음 제목 · 행 · 구분선이 반복되는 설정 목록', sec, '캔버스')


# ═════════════ 12/22 밤 점검 — 12/23 남은 와이어 ⑤ · ⑦ (형진 님 Frame 이름, CASE01/와이어바꿀것/*.png의 실제 문구) ═════════════
@mini('wire_class_1223')
def wire_class_1223():
    box = 'background:#fff;border:1px solid #9CA3AF;border-radius:3px;padding:2px 4px'
    new = 'border:1.5px solid #2563EB;border-radius:4px;padding:3px;display:flex;flex-direction:column;gap:3px'
    on = 'background:#111;color:#fff;border-radius:3px;padding:0 3px'
    off = 'border:1px solid #9CA3AF;border-radius:3px;padding:0 3px'
    days = ' '.join(f'<span style="{on if d in "월수금" else off}">{d}</span>' for d in '월화수목금')
    fixed = (_g('‹ TPV 고정 시험', True)
             + f'<div><b>교재</b><br><span style="{on}">워드마스터 중등 베이직</span> <span style="{off}">＋ 직접 적기</span></div>'
             + f'<div><b>요일</b><br>{days}</div>'
             + f'<div><b>종류</b><br><span style="{on}">영단어 → 뜻 번갈아</span></div>'
             + f'<div><b>다음 시험</b><br><span style="{off}">날짜 ▾</span> <span style="{off}">− Day 1 ＋</span></div>')
    foot = '<div style="display:flex;gap:3px"><div style="flex:1">' + _g('취소', center=True) + '</div><div style="flex:1">' + _g('저장', dark=True, center=True) + '</div></div>'
    cls = (_g('‹ TWC반 설정 ▼', True) + _g('특이사항')
           + '<div>학생 5명 · 김하나 이두리 …</div>'
           + f'<div style="{new}"><div style="{box};color:#6B7280">새 학생 이름 <b style="float:right;color:#111">추가</b></div></div>'
           + f'<div style="{new}"><b>고정 시험 1개</b><div style="{box}">다음 1 · <b>뜯중 1200</b><br>월 수 금 <span style="float:right">수정 ›</span></div><div style="{box};text-align:center">＋ 고정 시험 추가</div></div>')
    names = [('반 설정-기본', cls), ('고정 시험-만들기', fixed + foot),
             ('고정 시험-수정', fixed + foot + '<div style="color:#E0483D;text-align:center">이 고정 시험 그만하기</div>')]
    return (win('다 된 모습 — 피드백 후 섹션 Frame 3장', _wrow(names, 104), '캔버스')
            + caption('반 설정-기본은 파란 테두리 두 곳만 더한다. 고정 시험-수정은 만들기와 같고 맨 아래 빨간 글자만 있다. 크게 볼 때: 와이어바꿀것 폴더의 1_있는화면바꾸기_5.png · 2_새로추가_3.png'))

@mini('wire_edge_1223')
def wire_edge_1223():
    red = 'border:1.5px solid #E0483D;border-radius:3px;padding:2px 4px'
    rt = 'color:#E0483D;font-weight:700'
    toast = 'background:#374151;color:#fff;border-radius:3px;padding:2px 4px;text-align:center'
    org = 'background:#FFF4E5;border:1.5px solid #F08C2E;border-radius:3px;padding:2px 4px'
    dash = 'border:1px dashed #6B7280;border-radius:3px;padding:2px 4px'
    add = _g('‹ TWC 시험추가', True)
    top = _g('2026년 12월 ▾', True)
    names = [('시험 추가-같은 시험', add + f'<div style="{dash}"><b>TWC · 12/21(월)에 이미 있는 시험</b><br>뜯중 1200 Day 1</div>' + _g('날짜') + _g('답안지') + f'<div style="{toast}">있는 시험에 넣었어요</div>'),
             ('시험 추가-날짜 빠짐', add + f'<div style="{red}">날짜<br><span style="{rt}">날짜를 골라 주세요</span></div>' + _g('답안지') + f'<div style="{toast}">날짜를 골라주세요</div>'),
             ('시험 추가-실패', add + _g('날짜') + f'<div style="background:{GRAY};border-radius:3px;padding:2px 4px">답안지<div style="{red};{rt};width:26px;text-align:center">!</div><span style="{rt}">사진을 못 올렸어요 · 다시 올리기</span></div>' + f'<div style="{toast}">사진 실패 — 인터넷 연결을 확인해 주세요</div>'),
             ('시험 수정-같은 날', top + '<div style="background:#fff;border:1px solid #111;border-radius:4px;padding:4px"><b>어느 날로 미룰까요?</b><br>2026-12-21<br>취소 · <b>미루기</b></div>' + f'<div style="{toast}">같은 날이에요</div>'),
             ('시험 목록-연결 실패', top + f'<div style="{org}">⚠ 연결이 안 돼서 이 화면에서만 유지돼요</div>' + _g('반 검색') + _g('TWC · 5명') + _g('TPG · 5명')),
             ('시험 목록-저장 실패', top + _g('반 검색') + _g('TWC · 5명') + _g('TPG · 5명') + f'<div style="{org};margin-top:auto">⚠ 저장이 안 됐어요 · 자동으로 다시 저장 중 <b>[지금 다시]</b></div>')]
    return (win('다 된 모습 — 피드백 후 섹션 예외 화면 6장', _wrow(names, 104), '캔버스')
            + caption('장마다 색이 있는 곳만 바뀐다. 문구는 와이어바꿀것 폴더의 그림에 있는 것 그대로'))


@mini('wire_weekly_1223')
def wire_weekly_1223():
    on = 'background:#111;color:#fff;border-radius:3px;padding:0 3px'
    off = 'border:1px solid #9CA3AF;border-radius:3px;padding:0 3px'
    box = 'background:#fff;border:1px solid #9CA3AF;border-radius:3px;padding:2px 4px'
    note = 'color:#6B7280'
    add = _g('‹ TPV 시험추가', True)
    ed = _g('‹ TPV 시험수정', True)
    wk = f'<div><b>매주 시험</b><br>워드마스터 Day 1 · 영단어만</div>'
    names = [('시험 추가-매주 시험', add + f'<div><b>어느 시험에 넣을까요</b><br><span style="{off}">매주 · 워드마스터 Day 1</span><br><span style="{on}">＋ 새 시험</span></div>' + _g('날짜 칩 4개') + _g('답안지')),
             ('시험 추가-매주 고름', add + f'<div><b>어느 시험에 넣을까요</b><br><span style="{on}">매주 · 워드마스터 Day 1</span><br><span style="{off}">＋ 새 시험</span></div>' + '<div>날짜<br><b>2026-12-21(월)</b></div>' + _g('답안지')),
             ('시험 수정-매주', ed + '<div>날짜 2026-12-21(월)</div>' + wk + f'<div style="{box}">다음 수업으로 미루기</div><div style="{box}">한동안 쉬기</div>' + _g('메모 · 범위')),
             ('시험 수정-쉬기', ed + wk + f'<div style="{note}">언제부터 다시 보나요?</div><div style="{box}">2027-01-04(월) ▦</div>' + '<div style="display:flex;gap:3px"><div style="flex:1">' + _g('취소', center=True) + '</div><div style="flex:1">' + _g('이 날부터 다시 보기', dark=True, center=True) + '</div></div>'),
             ('시험 수정-미룸', ed + wk + f'<div style="{note}">이 날: 다음 수업으로 미뤘어요</div><div style="{box}">원래대로 이 날 보기</div>'),
             ('재시험-수정', _g('‹ TPH 재시험 수정', True) + f'<div><b>재시험 날짜</b><br><span style="{off}">12/21</span> <span style="{on}">12/23</span> <span style="{off}">12/28</span></div><div style="{note}">본 시험(12/21)은 그대로 두고, 이 재시험 날짜만 바뀌어요.</div>' + _g('답지') + '<div style="color:#E0483D;text-align:center">재시험 삭제</div>')]
    return (win('다 된 모습 — 피드백 후 섹션 Frame 6장', _wrow(names, 104), '캔버스')
            + caption('매주 시험이 있는 반만 나오는 화면이다. 실제 앱 그림: Figma용_실제앱_추가수정_1219.png ③ · ④, 재시험-수정은 와이어바꿀것 폴더 1_있는화면바꾸기_4.png'))


# ═════════════ 12/23 밤 점검 — 12/24 반 설정 · 고정 시험, 12/25 핵심 화면 · 크리틱 자료 (형진 님 12/21 · 12/22 Figma 캡처 기준) ═════════════
@mini('wire_class_1224')
def wire_class_1224():
    box = 'background:#fff;border:1px solid #9CA3AF;border-radius:3px;padding:2px 4px'
    new = 'border:1.5px solid #2563EB;border-radius:4px;padding:3px;display:flex;flex-direction:column;gap:3px'
    on = 'background:#111;color:#fff;border-radius:3px;padding:0 3px;white-space:nowrap'
    off = 'background:#fff;border:1px solid #9CA3AF;border-radius:3px;padding:0 3px;white-space:nowrap'
    sub = 'color:#6B7280;font-size:7.5px;margin-top:2px'
    sec = lambda t, body: f'<div style="background:#E5E7EB;border-radius:3px;padding:3px 4px;line-height:1.55"><b>{t}</b><br>{body}</div>'
    days = ' '.join(f'<span style="{on if d in "월수금" else off}">{d}</span>' for d in '월화수목금')
    def fixed(title, dates, day_name, day):
        return (_g('‹ ABC 고정시험', True)
                + sec('교재', f'<span style="{on}">뜯중 1200</span> <span style="{off}">뜯중 1800</span> <span style="{off}">+추가</span>')
                + sec('요일', days)
                + sec('종류', f'<span style="{on}">영단어→뜻 번갈아</span> <span style="{off}">뜻만</span>')
                + sec(title, dates + f'<div style="{sub}">{day_name}</div><span style="{off}">− {day} ＋</span>'
                      + f'<div style="{sub}">먼저 볼 것</div><span style="{on}">영단어</span> <span style="{off}">뜻</span>'))
    first = f'<span style="{on}">오늘</span> <span style="{off}">12/14(월)</span> <span style="{off}">다른 날짜</span>'
    nxt = f'<span style="{on}">12/14(월)</span> <span style="{off}">12/16(수)</span> <span style="{off}">다른 날짜</span>'
    foot = '<div style="display:flex;gap:3px"><div style="flex:1">' + _g('취소', center=True) + '</div><div style="flex:1">' + _g('저장', dark=True, center=True) + '</div></div>'
    cls = (_g('‹ TWC반 설정 ▼', True) + _g('특이사항')
           + '<div>학생 5명 · 김하나 이두리 …</div>'
           + f'<div style="{new}"><div style="{box};color:#6B7280">새 학생 이름 <b style="float:right;color:#111">추가</b></div></div>'
           + f'<div style="{new}"><b>고정 시험 1개</b><div style="{box}">다음 1 · <b>뜯중 1200</b><br>월 수 금 <span style="float:right">수정 ›</span></div><div style="{box};text-align:center">＋ 고정 시험 추가</div></div>')
    names = [('반 설정-기본', cls), ('반 설정-고정 시험 추가', fixed('첫 시험', first, '시작 Day', 'Day 1') + foot),
             ('반 설정-고정 시험 수정', fixed('다음 시험', nxt, '다음 Day', 'Day 5') + '<div style="color:#E0483D;text-align:center">이 고정 시험 그만하기</div>' + foot)]
    return (win('다 된 모습 — 피드백 후 섹션 Frame 3장', _wrow(names, 126), '캔버스')
            + caption('고정 시험 추가는 형진 님이 12/22 밤에 그린 화면에서 제목 굵기와 고른 표시만 맞춘 모습이다. 수정은 제목이 ‘다음 시험’이고 빨간 글자가 있다. 반 이름, 날짜, Day는 예시'))

@mini('core_screens_1225')
def core_screens_1225():
    on = 'background:#111;color:#fff;border-radius:3px;padding:0 3px;white-space:nowrap'
    off = 'background:#fff;border:1px solid #9CA3AF;border-radius:3px;padding:0 3px;white-space:nowrap'
    inp = 'background:#fff;border:1px solid #9CA3AF;border-radius:3px;padding:2px 3px'
    btn = 'background:#111;color:#fff;border-radius:4px;padding:3px;text-align:center;font-weight:700;flex:1'
    btn2 = 'background:#E5E7EB;border-radius:4px;padding:3px;text-align:center;flex:1'
    card = lambda t, body: f'<div style="border:1px solid #E5E7EB;border-radius:4px;padding:3px 4px;line-height:1.6"><b>{t}</b><br>{body}</div>'
    ph = lambda t, d='solid': f'<span style="display:inline-block;border:1px {d} #9CA3AF;border-radius:3px;width:27px;height:32px;text-align:center;line-height:32px;background:#fff">{t}</span>'
    date = card('날짜', f'<span style="{on}">12/21(월)</span> <span style="{off}">12/23(수)</span><br><span style="{off}">다른 날짜</span>')
    pics = ph('1') + ' ' + ph('2') + ' ' + ph('3') + ' ' + ph('＋', 'dashed')
    rng = card('교재/시험범위', f'<div style="{inp}">워드마스터 중등 베이직 Day 1 · 영단어만 쓰기</div>')
    add = '<b>‹ ABC 시험추가</b>' + date + card('답안지', pics) + rng + f'<div style="display:flex;gap:3px"><div style="{btn2}">취소</div><div style="{btn}">올리기</div></div>'
    edit = '<b>‹ ABC 시험수정</b>' + date + card('답안지', pics) + rng + '<div style="color:#E0483D;text-align:center;text-decoration:underline">시험 삭제</div>' + f'<div style="{btn}">저장</div>'
    re_ = ('<b>ABC 재시험 추가</b>' + card('날짜', f'<span style="{on}">12/23(수)</span>')
           + card('학생', f'<span style="{on}">김하나</span> <span style="{off}">박세나</span>')
           + f'<div style="display:flex;gap:3px"><div style="{btn2}">취소</div><div style="{btn}">추가</div></div>')
    sec = ('<div style="display:flex;gap:6px;padding:6px;align-items:flex-start;flex-wrap:wrap">'
           + _wf('시험 추가-기본', add, 138, hl=True) + _wf('시험 수정-기본', edit, 138, hl=True) + _wf('재시험-추가', re_, 110, hl=True) + '</div>')
    return (win('다 된 모습 — 디자인 페이지에 세 장', sec, '캔버스')
            + caption('칸과 순서는 형진 님 와이어 그대로 두고 색, 글자, 간격만 키트로 바꾼다. 긴 교재 이름과 사진 3장을 넣은 상태다. 반 이름과 학생 이름은 예시'))

@mini('critique_1225')
def critique_1225():
    ln = lambda k, v: f'<div style="display:flex;gap:6px"><b style="width:34px;flex:none">{k}</b><span>{v}</span></div>'
    img = lambda t: f'<div style="flex:1;border:1px solid #9CA3AF;border-radius:4px;background:#F3F4F6;height:62px;display:flex;align-items:center;justify-content:center;font-size:8px;text-align:center">{t}</div>'
    body = ('<div style="padding:8px;font-size:9px;line-height:1.5;display:flex;flex-direction:column;gap:5px">'
            '<b style="font-size:12px">시험 답지 올리기 앱 · 크리틱 요청</b>'
            + ln('사용자', '수업 사이에 폰으로 답지를 올리는 학원 선생님')
            + ln('과업', '오늘 답지를 안 올린 반을 찾아 사진을 올린다')
            + ln('제약', '지금 쓰는 앱을 고친다. 2027년 1월 8일 출시')
            + '<div style="display:flex;gap:5px">' + img('시험 목록-기본') + img('시험 추가-기본') + img('시험 수정-기본') + '</div>'
            '<div><b>봐 주셨으면 하는 것</b><br>1. 답지를 안 올린 반이 바로 눈에 들어오나요?<br>2. ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않나요?<br>3. 시험 추가 화면에서 무엇을 먼저 해야 할지 보이나요?</div></div>')
    return win('다 된 모습 — ‘크리틱 요청’ Frame 한 장', body, '캔버스')


# ═════════════ 12/24 밤 점검 — 12/25 키트 변수 보충 · 12/27 테스트 링크 확인 ═════════════
@mini('kit_1225')
def kit_1225():
    dot = lambda c: (f'<span style="display:inline-block;width:9px;height:9px;border-radius:2px;border:1px solid #D1D5DB;background:{c};vertical-align:-1px"></span>')
    rows = [('background/success/default', '#2E9E5B', 'green/500', '올린 반 띠'), ('background/danger/default', '#E5484D', 'red/500', '안 올린 반 띠'),
            ('background/warning/default', '#F08C2E', 'orange/500', '재시험 띠'), ('background/surface/default', '#FFFFFF', 'white', '카드 · 흰 버튼'),
            ('background/inverse/default', '#2B2B2B', 'gray/900', '검정 버튼'), ('background/neutral/default', '#F3F4F6', 'gray/100', '검색칸 · 취소 버튼'),
            ('text/default/default', '#2B2B2B', 'gray/900', '반 이름'), ('text/default/subtle', '#6B7280', 'gray/500', '시간 · 요일'),
            ('text/on-inverse/default', '#FFFFFF', 'white', '검정 버튼 글자'), ('text/danger/default', '#E5484D', 'red/500', '빨간 글자'),
            ('border/default/default', '#D1D5DB', 'gray/300', '테두리')]
    v = ('<div style="display:grid;grid-template-columns:1.6fr 74px 1fr;gap:3px 5px;padding:6px 8px;font-size:8.5px;line-height:1.3">'
         + ''.join(f'<b style="color:{SUB}">{t}</b>' for t in ('변수 (Semantic)', '가리키는 값', '쓰는 곳'))
         + ''.join(f'<span>{E(n)}</span><span>{dot(c)} {E(a)}</span><span>{E(u)}</span>' for n, c, a, u in rows) + '</div>')
    t = _grid(['텍스트 스타일', '크기/줄 간격'],
              [['heading/large', '24/32 Bold'], ['heading/medium', '20/28 Bold'], ['body/medium', '16/24 Regular'], ['body/small', '14/20 Regular'], ['label/medium', '16/16 Bold']],
              '1fr 1fr', 8.5)
    c = ('<div style="display:flex;gap:6px;padding:4px 8px 8px;font-size:9px;align-items:center;flex-wrap:wrap">'
         '<span style="background:#2B2B2B;color:#fff;border-radius:6px;padding:4px 10px;font-weight:700">저장</span>'
         '<span style="background:#fff;border:1px solid #D1D5DB;border-radius:6px;padding:4px 10px;font-weight:700">시험 없음</span>'
         '<span style="background:#F3F4F6;color:#6B7280;border-radius:6px;padding:4px 10px;flex:1">반 검색 (예: TPG, 티피지)</span></div>')
    return (win('다 된 모습 1 — 변수 창 Semantic 컬렉션', v, '변수 창')
            + win('다 된 모습 2 — 텍스트 스타일 5개 · 키트 페이지의 button과 search-field', t + c, '캔버스')
            + caption('상태 색 세 개는 실제 앱(teuim)에서 쓰는 색이다. 회색은 예시라 시각 방향에 맞춰 바꿔도 된다'))

@mini('app_check_1227')
def app_check_1227():
    r = lambda col, name, body: (f'<div style="border-left:4px solid {col};background:#E5E7EB;border-radius:6px;padding:3px 5px"><b>{name}</b><br>{body}</div>')
    b = '<span style="background:#fff;border-radius:4px;padding:0 4px">＋ 시험 추가</span>'
    phone = _wf('테스트 링크 (폰)', '<b>2026년 12월 ▾</b>' + r('#2E9E5B', 'ABC · 5명', '테스트 답지 1장') + r('#E5484D', 'BCD · 5명', b) + r('#F08C2E', 'ABC 재시험', '학생 1'), 112, hl=True)
    real = _wf('실제 앱 (폰)', '<b>2026년 12월 ▾</b>' + r('#E5484D', 'ABC · 5명', b) + r('#E5484D', 'BCD · 5명', b)
               + '<div style="color:#6B7280;margin-top:4px">테스트 답지가 안 보인다</div>', 112)
    t = _grid(['과업', '끝까지', '막힌 곳', '고쳤나'],
              [['1 시험 추가', '○', '없음', '—'], ['2 시험 수정', '○', '사진 추가 문구가 헷갈림', '○'], ['3 재시험 추가', '○', '날짜가 안 보임', '12/28에 다시']],
              '1fr 40px 1.3fr 1fr', 9)
    return (win('다 된 모습 1 — 테스트 답지는 테스트 링크에만', f'<div style="display:flex;gap:14px;padding:8px">{phone}{real}</div>', '캔버스')
            + win('다 된 모습 2 — 과업 확인 기입표 (예시)', t, '앱 기입표'))


# ═════════════ 12/25 밤 점검 — 12/28 테스트 준비 · 리뷰어 요청, 12/29 테스트 1일차 ═════════════
@mini('plan_1228')
def plan_1228():
    p = _grid(['', '누구', '언제', '폰'],
              [['U1', 'C 선생님', '12/29 13:30', '갤럭시'], ['U2', 'D 선생님', '12/29 13:40', '아이폰'],
               ['U3', 'F 선생님', '12/30 13:30', '갤럭시'], ['U4', 'G 선생님', '12/30 13:40', '아이폰'], ['U5', 'L 선생님', '12/31 13:30', '갤럭시']],
              '28px 1fr 1fr 1fr', 9.5)
    f = _grid(['과업', '고친 말', '왜 고쳤나'],
              [['1', '“오늘 수업하는 반 중에 …”', '‘안 올린 반’이 어디까지인지 헷갈려서'], ['2', '그대로', ''], ['3', '그대로', '']], '34px 1.2fr 1.2fr', 9.5)
    return (win('다 된 모습 1 — 부를 분', p, '앱 기입표') + win('다 된 모습 2 — 과업에서 고친 말', f, '앱 기입표')
            + caption('선생님 이름과 폰은 지어낸 예시다. 고칠 말이 없으면 ‘그대로’만 적는다'))

@mini('pilot_1228')
def pilot_1228():
    g = _grid(['과업', '걸린 시간', '되물은 말 · 멈춘 곳', '고칠 것'],
              [['1', '1분 10초', '“안 올라간 게 어떤 거야?”', '과업 문장'], ['2', '0분 40초', '사진 추가를 한참 찾음', '두고 본다'],
               ['3', '1분 50초', '학생을 고른 뒤 멈춤', '테스트 링크']], '30px 54px 1.4fr 1fr', 9.5)
    return (win('다 된 모습 — 파일럿 기록', g, '앱 기입표')
            + caption('숫자와 말은 지어낸 예시다. 화면이 불편해서 멈춘 것은 고치지 않고 선생님도 같은 곳에서 멈추는지 본다'))

@mini('memo_1228')
def memo_1228():
    m = _grid(['언제', '읽을 말'],
              [['시작', '“잘하시는지 보는 게 아니라 앱이 불편한 곳을 찾는 거예요. 이름 없이 메모만 할게요. 떠오르는 생각을 말하면서 해 주세요.”'],
               ['과업 1', '“오늘 수업하는 반 중에 답지가 안 올라간 반을 찾아서 답지를 올려 주세요.”'],
               ['과업 2', '“방금 올린 시험에 사진을 한 장 더 넣어 주세요.”'],
               ['과업 3', '“방금 올린 반의 학생 한 명이 시험을 다시 봐야 해요. 다음 수업 날에 다시 보게 해 주세요.”'],
               ['막히면', '“지금 무엇을 찾고 계세요?”'],
               ['끝나고', '“가장 헷갈렸던 곳은 어디였어요?” “수업 사이에 쓴다면 무엇이 걱정되세요?”']], '44px 1fr', 9.5)
    return win('다 된 모습 — 휴대폰 메모 한 장', m, '앱 기입표')

@mini('review_1228')
def review_1228():
    # 12/27 밤: 디자인 화면이 아직 없어 12/28엔 부탁만, 화면은 12/30에 보낸다
    g = _grid(['받는 사람', '부탁한 날', '화면 보낸 날', '답'], [['디자이너 지인', '12/28 카톡', '12/30', '기다림'], ['ADPList 멘토', '12/28 예약', '12/30', '1/3 저녁 상담']], '1.2fr 1fr 60px 1fr', 9.5)
    return (win('다 된 모습 1 — 리뷰 요청 기록', g, '앱 기입표') + caption('받는 사람과 날짜는 지어낸 예시다')
            + '<b>다 된 모습 2 — 색 후보 셋 중 하나로 정함 (12/27 AI 후보)</b>'
            '<img src="/assets/examples/design-color-1227.png" alt="트임시험 색 방향 후보 A · B · C" style="width:100%;max-width:640px;border:1px solid #D1D5DB;border-radius:8px;display:block;margin:6px 0">')

@mini('design_list_1229')
def design_list_1229():
    return ('<img src="/assets/examples/design-list-1227.png" alt="시험 목록-기본 디자인 예시" style="width:100%;max-width:280px;display:block;margin:6px auto">'
            + caption('12/27에 AI가 그린 예시(트임시험_디자인_v1_1227.png)다. 위쪽 요약 배지와 카드 안 글 배지는 12/28에 넣기로 정했을 때만 넣는다'))

@mini('ready_1229')
def ready_1229():
    ok = 'color:#15803D;font-weight:700'
    g = _grid(['점검', '결과'],
              [['테스트 링크가 처음 상태인가', ('안 올린 반이 빨간색으로 보임 ✓', ok)], ['내 폰에서 과업 3개', ('끝까지 됨 ✓', ok)],
               ['연습용 답지 사진 2장', ('카톡으로 보낼 준비 됨 ✓', ok)], ['휴대폰 메모', ('소리 내어 한 번 읽음 ✓', ok)]], '1fr 1.2fr', 9.5)
    return win('다 된 모습 — 테스트 직전 점검', g, '캔버스')

@mini('result_1229')
def result_1229():
    sub = 'color:#6B7280'
    g = _grid(['누구', '과업 1', '과업 2', '과업 3', '헷갈린 점'],
              [[('출시 전 E', sub), ('4분 · 18화면', sub), ('—', sub), ('—', sub), ('참고', sub)], [('출시 전 A', sub), ('2분 · 13화면', sub), ('—', sub), ('—', sub), ('참고', sub)],
               ['U1', '', '', '', ''], ['U2', '', '', '', ''], ['U3', '', '', '', ''], ['U4', '', '', '', ''], ['U5', '', '', '', '']],
              '52px 1.2fr 1fr 1fr 1fr', 9.5)
    d = '<div style="padding:6px 8px;font-size:9.5px;line-height:1.6"><b>테스트_1229</b> 폴더<br>U1-과업1.png<br>U1-과업3.png<br>U2-과업2.png</div>'
    return (win('다 된 모습 1 — 빈 결과표', g, '캔버스') + win('다 된 모습 2 — 캡처 폴더 (테스트 뒤)', d, '캔버스')
            + caption('출시 전 숫자는 시트 전후 비교 탭에 있는 실제 값이다. 과업마다 도움 없이 끝냈나 · 시간 · 화면 수를 한 칸에 적는다'))

@mini('test_1229')
def test_1229():
    g = _grid(['과업', '도움 없이', '시간 · 화면 수', '헷갈린 점', '한 말'],
              [['U1 · 1', '예', '0:48 · 4', '', '“빨간 거 누르면 되죠?”'], ['U1 · 2', '예', '0:35 · 3', '올린 시험을 어디서 여는지 찾음', ''],
               ['U1 · 3', '아니오', '1:50 · 6', '날짜 고르는 곳을 못 찾음', '“다음 수업이 언제더라?”'], [('U2도 3줄', 'color:#6B7280'), '', '', '', '']],
              '42px 40px 58px 1.2fr 1.2fr', 9)
    return (win('다 된 모습 — U1 · U2 기록 6줄', g, '앱 기입표')
            + caption('숫자와 말은 지어낸 예시다. 한 말은 “따옴표”, 내 생각은 [대괄호]로 적는다'))


# ═════════════ 12/26 밤 점검 — 12/30 · 12/31 테스트 2 · 3일차, 문제 목록, 고칠 방법 ═════════════
_EX = '숫자와 말은 지어낸 예시다. '

def _scene(name, who, said, mark='2026-12-30(수)'):
    bar = '<div style="background:#E5E7EB;border-radius:4px;padding:3px 5px;margin-top:3px">{}</div>'
    ph = _wf('재시험-추가', f'<b>ABC 재시험</b><div style="border:2px solid #E5484D;border-radius:4px;padding:2px 4px;margin-top:3px"><b>{E(mark)}</b></div>' + bar.format('학생 1 · 학생 2') + bar.format('재시험 추가'), 104)
    return (f'<div style="font-size:9.5px;line-height:1.45;width:160px"><b style="color:#7C3AED">{E(name)}</b>'
            f'<div style="display:flex;align-items:flex-start;gap:3px">{ph}<span style="color:#E5484D;font-size:18px;font-weight:700;margin-top:30px">←</span></div>'
            f'<div style="margin-top:4px">{E(who)}</div><div style="color:#1D4ED8">{E(said)}</div></div>')

@mini('sum_1230')
def sum_1230():
    g = _grid(['누구', '과업 1', '과업 2', '과업 3', '헷갈린 점'],
              [['U1', '○ 0:48 · 4', '○ 0:35 · 3', '✕ 1:50 · 6', '날짜 칸을 두 번 누름'], ['U2', '○ 0:55 · 4', '○ 0:41 · 3', '○ 1:20 · 5', '올린 뒤 다시 확인'],
               ['U3', '', '', '', ''], ['U4', '', '', '', ''], ['U5', '', '', '', '']], '28px 1fr 1fr 1fr 1.2fr', 9.5)
    s = '<div style="padding:8px">' + _scene('U1-과업3', 'U1이 날짜 바꾸는 곳을 못 찾고 멈춤', '“다음 수업이 언제더라?”') + '</div>'
    return (win('다 된 모습 1 — U1 · U2가 채워진 결과표', g, '캔버스') + win('다 된 모습 2 — Figma 테스트 결과 섹션', s, '캔버스')
            + caption(_EX + '○는 도움 없이 끝냄, ✕는 도와드림. 그 뒤는 시간과 화면 수다'))

@mini('ready_1230')
def ready_1230():
    ok = 'color:#15803D;font-weight:700'
    g = _grid(['점검', '결과'],
              [['되물은 낱말', ('과업 3에서 한 낱말만 바꿈 ✓', ok)], ['테스트 링크가 처음 상태인가', ('안 올린 반이 빨간색으로 보임 ✓', ok)],
               ['U3 · U4 선생님 시간', ('두 분 다 1시 30분 괜찮다고 하심 ✓', ok)], ['리뷰어에게 화면 보내기', ('크리틱 요청 링크 보냄, 시크릿 창에서 열림 ✓', ok)]], '1fr 1.3fr', 9.5)
    return win('다 된 모습 — U3 · U4 테스트 준비', g, '캔버스')

@mini('test_1230')
def test_1230():
    g = _grid(['과업', '도움 없이', '시간 · 화면 수', '헷갈린 점', '한 말'],
              [['U3 · 1', '예', '0:52 · 4', '', '“아, 빨간 반이 안 올린 거네”'], ['U3 · 2', '예', '0:44 · 3', '', ''],
               ['U3 · 3', '아니오', '2:05 · 7', 'U1과 같은 날짜 칸에서 멈춤', '“날짜는 어디서 바꿔요?”'], [('U4도 3줄', 'color:#6B7280'), '', '', '', '']],
              '42px 40px 58px 1.2fr 1.2fr', 9)
    return win('다 된 모습 — U3 · U4 기록 6줄', g, '앱 기입표') + caption(_EX + '한 말은 “따옴표”, 내 생각은 [대괄호]로 적는다')

@mini('daangn_rule_1230')
def daangn_rule_1230():
    def cap(t):
        line = '<div style="background:#E5E7EB;height:5px;border-radius:2px;margin:4px 0"></div>'
        return (f'<div style="font-size:8.5px"><div style="color:#7C3AED">{t}</div><div style="width:48px;height:82px;border:1px solid #9CA3AF;border-radius:5px;background:#fff;display:flex">'
                f'<div style="width:6px;background:rgba(229,72,77,.35)"></div><div style="flex:1;padding:4px 5px 4px 0"><b style="font-size:8px">제목</b>{line * 4}</div></div></div>')
    r = _grid(['규칙', '값', '몇 장'], [['좌우 여백', '16', '4장 중 4장'], ['제목 글자', '18 · 굵게', '4장 중 3장'], ['강조색', '주황, 누르는 버튼에만', '4장 중 4장'], ['버튼 모서리', '6', '4장 중 3장']], '56px 1fr 60px', 9)
    return (win('다 된 모습 — 03 당근-규칙 페이지', '<div style="display:flex;gap:7px;padding:8px 8px 2px">' + ''.join(cap(x) for x in ('홈', '동네생활', '글 상세', '채팅')) + '</div>'
                + '<div style="padding:4px 8px 0;font-size:9.5px;color:#7C3AED">규칙</div>' + r, '캔버스')
            + caption('빨간 띠가 R로 그려서 잰 좌우 여백이다. 값은 지어낸 예시라 직접 잰 값으로 적는다'))

@mini('sum_1231')
def sum_1231():
    g = _grid(['누구', '과업 1', '과업 2', '과업 3', '헷갈린 점'],
              [['U1', '○ 0:48 · 4', '○ 0:35 · 3', '✕ 1:50 · 6', '날짜 칸'], ['U2', '○ 0:55 · 4', '○ 0:41 · 3', '○ 1:20 · 5', '올린 뒤 다시 확인'],
               ['U3', '○ 0:52 · 4', '○ 0:44 · 3', '✕ 2:05 · 7', '날짜 칸'], ['U4', '○ 1:02 · 4', '✕ 1:30 · 6', '○ 1:15 · 5', '사진 추가'],
               [('합계', 'font-weight:700'), ('4명 중 4명', 'font-weight:700'), ('4명 중 3명', 'font-weight:700'), ('4명 중 2명', 'font-weight:700'), '']], '30px 1fr 1fr 1fr .8fr', 9.5)
    return win('다 된 모습 — 네 분이 채워진 결과표', g, '캔버스') + caption(_EX + '○는 도움 없이 끝냄, ✕는 도와드림')

@mini('problem_1231')
def problem_1231():
    red, gr = 'color:#DC2626;font-weight:700', 'color:#6B7280'
    g = _grid(['문제', '어느 화면', '막힌 분', '점수', '이유'],
              [['날짜 고르는 곳을 못 찾는다', '재시험-추가', 'U1 · U3', ('3', red), '두 분 다 물어보고 끝냄'], ['사진 더 넣는 버튼을 못 찾는다', '시험 수정-기본', 'U4', ('3', red), '도와드려야 끝냄'],
               ['올린 뒤 됐는지 다시 확인한다', '시험 목록-기본', 'U2', ('2', gr), '혼자 끝냄']], '1.4fr 1fr 46px 28px 1.1fr', 9)
    return win('다 된 모습 — 문제 목록', g, '앱 기입표') + caption(_EX + '점수가 높은 것부터 적는다')

@mini('fixplan_1231')
def fixplan_1231():
    box = '<div style="background:#E5E7EB;border-radius:4px;padding:3px 5px;margin-top:3px">{}</div>'
    a = _wf('재시험-추가 (지금)', '<b>ABC 재시험</b><div style="border:1.5px solid #E5484D;border-radius:4px;padding:3px 5px;margin-top:3px">2026-12-30(수)</div>' + box.format('학생 1 · 학생 2') + box.format('재시험 추가'), 116)
    b = _wf('재시험-추가 (고칠 방법)', '<b>ABC 재시험</b><div style="border:1.5px solid #2E9E5B;border-radius:4px;padding:3px 5px;margin-top:3px"><b>언제 다시 보나요?</b><br>[1/4(월)] [1/6(수)] [다른 날짜]</div>' + box.format('학생 1 · 학생 2') + box.format('재시험 추가'), 150, hl=True)
    g = _grid(['순서 · 문제', '고른 방법', '버린 방법', '이유', '언제'],
              [['1 날짜 고르는 곳', '다음 수업 날짜 버튼', '안내 문구', '문구는 바쁠 때 안 읽음', '1/1'], ['2 사진 더 넣는 버튼', '사진 옆에 ＋ 칸', '새 화면', '화면이 늘지 않음', '1/1']], '1.1fr 1fr .8fr 1.2fr 28px', 9)
    return (win('다 된 모습 1 — 고칠 방법 기입표', g, '앱 기입표')
            + win('이렇게 달라진다 (1/1에 Figma에서 고칠 모습)', f'<div style="display:flex;gap:10px;padding:8px">{a}{b}</div>', '캔버스')
            + caption('문제와 화면은 지어낸 예시다'))

@mini('test_1231')
def test_1231():
    g = _grid(['과업', '도움 없이', '시간 · 화면 수', '헷갈린 점', '한 말'],
              [['U5 · 1', '예', '1:10 · 5', '', '“저는 올릴 일은 없는데 쉽네요”'], ['U5 · 2', '예', '0:50 · 3', '', ''], ['U5 · 3', '예', '1:25 · 5', '', '“채점할 땐 사진이 커야 해요”']],
              '42px 40px 58px .8fr 1.5fr', 9)
    return win('다 된 모습 — U5 기록 3줄', g, '앱 기입표') + caption(_EX + '채점하는 분이면 맡은 일도 같이 적는다')

@mini('scope_1231')
def scope_1231():
    g = _grid(['고칠 것', '언제', '기록이 바뀌나', '이유'],
              [['재시험 날짜를 다음 수업 버튼으로', ('1/8', 'color:#15803D;font-weight:700'), '아니오', '3점이고 날짜 칸만 바꾸면 됨'], ['사진 옆 ＋ 칸', ('1/8', 'color:#15803D;font-weight:700'), '아니오', '3점이고 버튼 하나'],
               ['재시험 점수까지 저장', ('출시 뒤', 'color:#B45309;font-weight:700'), '예', '저장된 기록을 바꿔야 함'], ['반 이름 글자 키우기', ('안 넣기', 'color:#6B7280'), '아니오', '한 분만 말함']], '1.3fr 46px 56px 1.3fr', 9)
    return win('다 된 모습 — 실제 앱에 넣을 것', g, '앱 기입표') + caption('고칠 것은 지어낸 예시다')


# ═════════════ 12/28 밤 점검 — 12/29 22:00 시험 목록 상태 화면 (형진 님 12/28 캡처 · 실제 앱 문구) ═════════════
@mini('state_list_1229')
def state_list_1229():
    def scr(name, day, search, body):
        days = ''.join(f'<span style="color:{"#E5484D" if x == day else "#4E5968"}">{w}<br>{x}</span>' for w, x in zip('월화수목금토일', range(21, 28)))
        return (f'<div style="width:176px;font-size:9.5px;color:#4E5968"><div style="color:#7C3AED;margin-bottom:3px">{name}</div>'
                '<div style="background:#F2F4F6;border:1px solid #D1D6DB;border-radius:10px;padding:10px;min-height:210px">'
                '<b style="color:#191F28;font-size:12px">2026년 12월 ▾</b>'
                f'<div style="display:flex;justify-content:space-between;text-align:center;margin:8px 0">{days}</div>'
                f'<div style="background:#fff;border-radius:8px;padding:5px 7px;display:flex;justify-content:space-between">{search}</div>{body}</div></div>')
    empty = '<div style="text-align:center;padding:42px 0">{}</div>'
    ph = '<span>반 검색 (예: ABC)</span>'
    card = ('<div style="background:#fff;border-left:4px solid #D1D6DB;border-radius:8px;padding:7px;margin-top:7px"><b style="color:#191F28;font-size:11px">ABC · 5명</b><br>14:10-16:00 월금'
            '<div style="background:#E8F1EC;color:#3F735C;border-radius:6px;text-align:center;padding:4px;margin-top:5px;font-weight:700">＋ 시험 추가</div></div>')
    hol = '<div style="background:#FCEDEE;color:#191F28;border-radius:8px;padding:6px 7px;margin-top:7px"><b>성탄절</b> · 학원 쉬는 날이라 매주 시험은 안 나와요.</div>'
    row = (scr('시험 목록-수업 없음', 0, ph, empty.format('이 날은 수업이 없어요.'))
           + scr('시험 목록-찾는 반 없음', 0, '<span style="color:#191F28">zz</span><span>⊗</span>', empty.format('찾는 반이 없어요.'))
           + scr('시험 목록-공휴일', 25, ph, hol + card))
    return (win('다 된 모습 — 시험 목록 상태 화면 3장', f'<div style="display:flex;gap:12px;flex-wrap:wrap;padding:10px">{row}</div>', '캔버스')
            + caption('문구는 실제 앱에 있는 그대로다. 색은 B로 정했을 때의 예시다'))


# ═════════════ 12/29 밤 점검 — 12/30 첫 화면 디자인(12/29 변수 이름표) · 12/31 막힌 장면 ═════════════
@mini('design_card_1230')
def design_card_1230():
    im = lambda f, a, w: f'<img src="/assets/examples/{f}" alt="{a}" style="width:100%;max-width:{w}px;display:block;margin:6px 0">'
    bd = lambda bg, c, t: f'<span style="background:{bg};color:{c};border-radius:999px;padding:3px 10px;font-weight:700;font-size:12px">{t}</span>'
    row = lambda k, v: f'<div style="display:flex;gap:6px;align-items:center;margin:4px 0"><span style="width:62px;flex:none;font-size:10px;color:#4E5968">{k}</span>{v}</div>'
    b = ('<div style="padding:8px">' + row('이름표 색', bd('#FDECEC', '#E5484D', '안 올림') + bd('#E8F1EC', '#2EA65D', '✓ 올림') + bd('#FEF3E6', '#F08C1F', '재시험'))
         + row('고친 색', bd('#FDECEC', '#C62F34', '안 올림') + bd('#E8F1EC', '#1E7A44', '✓ 올림') + bd('#FEF3E6', '#A85408', '재시험')) + '</div>')
    return ('<b>다 된 모습 1 — 반 카드에 쓰는 변수 (디자인v1_Variables_이름표_1229.png)</b>' + im('design-vars-card-1229.png', '반 카드 색 예시', 300)
            + im('design-vars-table-1229.png', '부분마다 쓰는 변수', 560)
            + win('다 된 모습 2 — 배지 글자만 더 진하게', b, '캔버스') + caption('작은 글자는 바탕과 대비가 4.5:1은 돼야 읽기 편하다(웹 접근성 기준 WCAG AA)'))

@mini('design_list_1230')
def design_list_1230():
    return ('<b>다 된 모습 3 — 시험 목록-기본</b><img src="/assets/examples/design-list-1227.png" alt="시험 목록-기본 디자인 예시" style="width:100%;max-width:280px;display:block;margin:6px auto">'
            + caption('12/27에 AI가 그린 예시다. 칸과 순서는 형진 님 와이어를 따르고, 맨 위 요약 배지는 와이어에 없으니 넣지 않는다'))

@mini('ready_1230b')
def ready_1230b():
    ok = 'color:#15803D;font-weight:700'
    g = _grid(['점검', '결과'],
              [['내 폰에서 과업 3개', ('끝까지 됨, 처음 상태로 되돌림 ✓', ok)], ['연습용 답지 사진 2장', ('카톡으로 보낼 준비 됨 ✓', ok)],
               ['선생님 두 분 시간', ('두 분 다 1시 30분 괜찮다고 하심 ✓', ok)], ['리뷰어에게 화면 보내기', ('링크 보냄, 시크릿 창에서 열림 ✓', ok)]], '1fr 1.3fr', 9.5)
    img = '<div style="width:92px;flex:none;border:1px solid #9CA3AF;border-radius:4px;background:#F2F4F6;height:120px;display:flex;align-items:center;justify-content:center;font-size:9px;text-align:center">시험 목록-기본<br>디자인</div>'
    c = ('<div style="display:flex;gap:8px;padding:8px;font-size:9.5px;line-height:1.5">' + img + '<div><b style="font-size:11px">시험 답지 올리기 앱 · 크리틱 요청</b><br>사용자, 과업, 제약 한 줄씩<br><b>봐 주셨으면 하는 것</b><br>'
         '1. 안 올린 반이 바로 눈에 들어오나요?<br>2. ‘시험 추가’와 톱니가 헷갈리지 않나요?<br>3. 무엇을 먼저 눌러야 할지 보이나요?</div></div>')
    return win('다 된 모습 1 — 테스트 준비', g, '캔버스') + win('다 된 모습 2 — ‘크리틱 요청’ Frame', c, '캔버스')

@mini('scene_1231')
def scene_1231():
    s = '<div style="padding:8px">' + _scene('U1-과업3', 'U1이 날짜 바꾸는 곳을 못 찾고 멈춤. U3도 같은 곳', '“다음 수업이 언제더라?”') + '</div>'
    return win('다 된 모습 2 — Figma 테스트 결과 섹션', s, '캔버스') + caption(_EX)


# ───────────── 12/30 다시 짠 일정 (week8f) · 이름은 11/23 확정판 그대로 ─────────────
def _img8f(f, a, w):
    return f'<img src="/assets/examples/{f}" alt="{a}" style="width:100%;max-width:{w}px;border:1px solid #D1D5DB;border-radius:8px;display:block;margin:6px 0">'

@mini('vars_color_8f')
def vars_color_8f():
    return ('<b>다 된 모습 — Primitives · Semantic (디자인v1_Variables_이름표_확정판기준_1229.png 1 · 2번)</b>'
            + _img8f('design-vars-color-1230.png', '확정판 이름 색 변수표', 640)
            + caption('주황 ‘새로’ 표시는 확정판 규칙(속성/역할/변형)으로 새로 지은 이름이다. 이 표에 없는 이름은 만들지 않는다'))

@mini('vars_size_8f')
def vars_size_8f():
    g = _grid(['이름', '값', '쓰는 곳'], [['space/100 · 200 · 300 · 400 · 600', '4 · 8 · 12 · 16 · 24', '간격 · 안쪽 여백'],
              ['radius/200 · 300 · 400 · full', '8 · 12 · 16 · 9999', '칩 · 버튼 · 카드 · 알약 배지'],
              ['border-width/default · strong', '2 · 4', '테두리 · 카드 왼쪽 상태 띠'], ['icon-size/medium', '24', '아이콘']], '1.6fr 1fr 1.2fr', 9)
    return (win('다 된 모습 1 — Size 컬렉션', g, '캔버스')
            + '<b>다 된 모습 2 — 글자 스타일 (변수 아님)</b>' + _img8f('design-text-style-1230.png', '글자 스타일 8개', 420))

@mini('kit1_8f')
def kit1_8f():
    g = _grid(['부품', '바꾸는 곳', '연결할 변수'], [['button', '바탕 · 글자 · 모서리', 'background/brand/default · text/on-brand/default · radius/300'],
              ['button (보조)', '바탕 · 글자', 'background/neutral/default · text/neutral/default'],
              ['chip', '고름 · 안 고름', 'background/brand/default · background/neutral/subtle'],
              ['search-field', '바탕 · 글자 · 모서리', 'background/neutral/subtle · text/default/subtle · radius/300']], '0.9fr 1fr 2fr', 8.5)
    return win('다 된 모습 — component 페이지 부품에 변수 연결', g, '캔버스') + caption('부품 원본에 연결하면 wireframe · design 페이지의 Instance도 같이 바뀐다. 원본을 고치기 전에 component 페이지를 Ctrl+Alt+S로 버전 저장')

@mini('kit2_8f')
def kit2_8f():
    return ('<b>다 된 모습 — card-class 네 가지 상태와 쓰는 이름</b>' + _img8f('design-vars-card-1230.png', '반 카드 부분별 변수', 640)
            + caption('card-class status 값(success · danger · retest · none)은 그대로 두고, 띠 색만 border/success · danger · warning · neutral/default에 연결한다'))

@mini('first_8f')
def first_8f():
    return ('<b>다 된 모습 — 시험 목록-기본</b>' + _img8f('design-list-1227.png', '시험 목록-기본 디자인 예시', 260)
            + caption('12/27 AI 예시다. 칸과 순서는 형진 님 와이어 그대로, 색 · 간격만 변수로 바꾼다. 맨 위 요약 배지는 와이어에 없으니 넣지 않는다'))

def _screens8f(title, names, note):
    cells = ''.join(f'<div style="border:1px solid #D1D5DB;border-radius:6px;background:#F2F4F6;height:86px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:9px;padding:3px">{E(n)}</div>' for n in names)
    body = f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;padding:8px">{cells}</div>'
    return win(title, body, '캔버스') + caption(note)

@mini('core_8f')
def core_8f():
    return _screens8f('다 된 모습 — design 페이지 핵심 화면', ['시험 추가-기본', '시험 수정-기본', '재시험-추가', '재시험-수정'], 'wireframe Frame을 복제해 이름은 그대로 두고, 키트 부품 · 변수로만 바꾼다. Selection colors에 hex가 남지 않으면 성공')

@mini('weekly_8f')
def weekly_8f():
    return _screens8f('다 된 모습 — 매주 시험 화면 5장', ['시험 추가-매주 시험', '매주 고름', '시험 수정-매주', '쉬기', '미룸'], '와이어에서 복제 → 키트 부품으로 바꾼다. 칩은 chip, 아래 버튼은 button')

@mini('state_8f')
def state_8f():
    return _screens8f('다 된 모습 — 상태 · 오류 화면', ['시험 목록-빠짐', '-미룸 · -쉬기', '-수업 없음', '-찾는 반 없음', '-공휴일', '저장 실패 · 연결 실패 · 시험 추가-실패'],
                      '오류 상자는 시험 추가-실패의 빨간 상자 하나를 부품으로 만들어 세 화면에 같이 쓴다(background/danger/subtle · border/danger/default · text/danger/default)')

@mini('test_8f')
def test_8f():
    g = _grid(['과업 · 화면', '걸린 시간', '헤맨 횟수', '화면 수', '한 말'], [['1 안 올린 반 찾아 올리기 · 예전', '55초 · 70초', '1 · 2', '5 · 6', 'A: “어느 반이 안 했는지 몰라요”'],
              ['1 · 새 화면', '30초 · 35초', '0 · 0', '3 · 3', '-'], ['2 ○○반 오늘 시험 내용 찾기 · 예전', '40초 · 50초', '1 · 1', '4 · 4', '-'], ['2 · 새 화면', '15초 · 25초', '0 · 1', '2 · 3', 'E: “내 반이 어디 있는지 찾았어요”']], '1.5fr 0.8fr 0.7fr 0.6fr 1.3fr', 8)
    return win('다 된 모습 — 디자인 테스트 기록 (예시 숫자)', g, '캔버스') + caption('숫자는 예시다. 두 분 값을 · 로 나눠 적고, 인터뷰 기록 탭 42행 아래 빈 줄에 같은 칸으로 적는다. 새 탭은 만들지 않는다')


# ───────────── 12/30 밤 점검 (week8g) · 형진 님 12/30 Figma 파일(Case01_시험앱-design)의 실제 Frame · 부품 · 글자에 이름표 색을 입힌 모습 ─────────────
_C = dict(page='#F2F4F6', surf='#FFFFFF', brand='#3F735C', brand_s='#E8F1EC', neu='#F2F4F6', inv='#333D4B', t='#191F28', ts='#6B7684', tn='#4E5968',
          red='#E5484D', red_s='#FDECEC', red_t='#C4262C', ok='#2EA65D', ok_t='#1C7340', wa='#F08C1F', wa_s='#FEF3E6', wa_t='#A35400', none='#D1D6DB', link='#7FB3FF')

def _g8(t, bg, fg, st=''):
    return f'<span style="display:inline-block;background:{bg};color:{fg};border-radius:5px;padding:3px 5px;font-weight:700;text-align:center;{st}">{t}</span>'

def _btn8(t, on=True, st=''):
    return _g8(t, _C['brand'] if on else _C['neu'], '#fff' if on else _C['tn'], st)

def _sec8(title, body):
    return f'<div style="background:#fff;border-radius:8px;padding:6px;display:flex;flex-direction:column;gap:4px">' + (f'<b style="font-size:8.5px">{title}</b>' if title else '') + body + '</div>'

def _row8(*x, st=''):
    return f'<div style="display:flex;gap:3px;align-items:center;flex-wrap:wrap;{st}">' + ''.join(x) + '</div>'

def _inp8(t):
    return f'<div style="background:{_C["neu"]};color:{_C["tn"]};border-radius:5px;padding:4px 5px">{t}</div>'

def _ph8(name, head, body, foot='', w=158, h=0):
    hd = f'<div style="display:flex;justify-content:space-between;font-weight:700;font-size:9.5px;padding:1px 2px"><span>{head}</span></div>' if head else ''
    return (f'<div style="width:{w}px;flex:none"><div style="font-size:9px;color:#7C3AED;font-weight:700;margin-bottom:2px">{E(name)}</div>'
            f'<div style="background:{_C["page"]};color:{_C["t"]};border:1px solid #D1D5DB;border-radius:10px;padding:6px;display:flex;flex-direction:column;gap:5px;font-size:8px;line-height:1.35;min-height:{h}px">'
            f'{hd}{body}' + (f'<div style="display:flex;gap:4px;margin-top:auto;padding-top:4px">{foot}</div>' if foot else '') + '</div></div>')

def _sheet8(name, body, w=158):
    return (f'<div style="width:{w}px;flex:none"><div style="font-size:9px;color:#7C3AED;font-weight:700;margin-bottom:2px">{E(name)}</div>'
            f'<div style="background:#fff;color:{_C["t"]};border:1px solid #D1D5DB;border-radius:10px;padding:8px;display:flex;flex-direction:column;gap:5px;font-size:8px;line-height:1.35">{body}</div></div>')

def _wrap8(*x):
    return '<div style="display:flex;flex-wrap:wrap;gap:10px;padding:8px;align-items:flex-start">' + ''.join(x) + '</div>'

def _card8(status, body, badge=''):
    c = {'success': _C['ok'], 'danger': _C['red'], 'retest': _C['wa'], 'neutral': _C['none']}[status]
    return f'<div style="background:#fff;border-left:3px solid {c};border-radius:8px;padding:6px;display:flex;flex-direction:column;gap:4px"><div><b style="font-size:9px">ABC · 5명</b> <span style="color:{_C["ts"]};font-size:7px">Loopy T</span> {badge}</div>{body}</div>'

def _bdg(t, k):
    bg, fg = {'d': (_C['red_s'], _C['red_t']), 's': (_C['brand_s'], _C['ok_t']), 'w': (_C['wa_s'], _C['wa_t'])}[k]
    return f'<span style="background:{bg};color:{fg};border-radius:99px;padding:1px 5px;font-weight:700;font-size:7px">{t}</span>'

_TIME8 = f'<span style="color:{_C["tn"]}">14:10–16:00 월금</span>'

def _exam8():
    return (f'<div style="background:{_C["neu"]};border-radius:6px;padding:5px;display:flex;flex-direction:column;gap:3px"><div style="display:flex;gap:4px;align-items:center"><span style="width:14px;height:18px;background:#D1D6DB"></span>보카1800/unit5<span style="margin-left:auto;color:{_C["tn"]}">수정 ›</span></div>'
            + _row8(_g8('+재시험', _C['brand_s'], _C['brand']), f'<span style="color:{_C["tn"]}">없음</span>') + '</div>')

def _cards8(which):
    m = {'retest': _card8('retest', f'<span style="color:{_C["tn"]}">12/04(금) 시험</span>' + _row8(_g8('김짱아', _C['neu'], _C['tn'])), _bdg('재시험', 'w')),
         'success': _card8('success', _TIME8 + _exam8() + _row8(_g8('시험 없음', _C['neu'], _C['tn'], 'flex:1'), _g8('+ 시험 추가', _C['brand_s'], _C['brand'], 'flex:2')), _bdg('✓ 올림', 's')),
         'danger': _card8('danger', _TIME8 + _row8(_g8('시험 없음', _C['neu'], _C['tn'], 'flex:1'), _g8('+ 시험 추가', _C['brand_s'], _C['brand'], 'flex:2')), _bdg('안 올림', 'd')),
         'neutral': _card8('neutral', _TIME8 + f'<div style="background:{_C["inv"]};color:#fff;border-radius:6px;padding:4px 5px;display:flex">✓ 오늘 시험 없음<span style="margin-left:auto;color:{_C["link"]}">되돌리기</span></div>')}
    return ''.join(m[k] for k in which)

@mini('kit2_1231')
def kit2_1231():
    lab = lambda k: f'<div style="font-size:8px;color:#7C3AED;font-weight:700">status={k}</div>'
    def one(k): return f'<div style="width:158px;flex:none">{lab(k)}<div style="background:{_C["page"]};padding:5px;border-radius:8px;color:{_C["t"]};font-size:8px;line-height:1.35">{_cards8([k])}</div></div>'
    return win('다 된 모습 — card-class status 네 가지', _wrap8(one('danger'), one('success'), one('retest'), one('neutral')), '캔버스') + caption('12/30 Figma 파일의 카드 구성에 이름표 색을 입힌 모습이다. 글과 날짜는 예시')

@mini('list_1231')
def list_1231():
    days = ''.join(f'<span style="flex:1;text-align:center;{"background:" + _C["brand"] + ";color:#fff;border-radius:6px" if i == 0 else "color:" + _C["tn"]}">{d}<br><b>{n}</b></span>' for i, (d, n) in enumerate(zip('월화수목금토일', range(14, 21))))
    b = f'<div style="display:flex">{days}</div>' + _inp8('🔍 반 검색 (예: ABC, 에이비씨)') + _cards8(['retest', 'success', 'danger'])
    return win('다 된 모습 — 시험 목록-기본', _wrap8(_ph8('시험 목록-기본', '2026년 12월 ▾', b, w=190)), '캔버스') + caption('칸과 순서는 형진 님 화면 그대로 두고 색과 글자만 바꾼다')

def _dates8():
    return _row8(_btn8('오늘'), _btn8('12/14(월)', False), _btn8('12/16(수)', False), _btn8('12/18(금)', False))

def _photos8():
    p = lambda n: f'<span style="position:relative;width:38px;height:46px;background:#D1D6DB;border-radius:4px"><b style="position:absolute;left:3px;top:3px;width:9px;height:9px;border-radius:9px;background:{_C["inv"]};color:#fff;font-size:6px;text-align:center;line-height:9px">{n}</b><b style="position:absolute;right:3px;top:3px;width:9px;height:9px;border-radius:9px;background:{_C["inv"]};color:#fff;font-size:6px;text-align:center;line-height:9px">✕</b></span>'
    return _row8(p(1), p(2), f'<span style="width:38px;height:46px;background:{_C["neu"]};border-radius:4px;text-align:center;color:{_C["tn"]};font-size:7px;padding-top:12px;box-sizing:border-box">＋<br>사진추가</span>')

@mini('add_0101')
def add_0101():
    body = _sec8('날짜', _dates8() + _btn8('📅 다른 날짜', False)) + _sec8('답안지', _photos8()) + _sec8('교재/시험범위', _inp8('예: English bus5 / unit5'))
    a = _ph8('시험 추가-기본', '‹ ABC 시험추가', body, _btn8('취소', False, 'flex:1') + _btn8('올리기', True, 'flex:1'), h=230)
    e = _ph8('시험 수정-기본', '‹ ABC 시험수정', body + f'<div style="text-align:center;color:{_C["red_t"]}">시험 삭제</div>', _btn8('저장', True, 'flex:1'), h=230)
    return win('다 된 모습 — 시험 추가 · 수정', _wrap8(a, e), '캔버스') + caption('회색 칸(date-section · camera-section · task-section)이 흰 카드가 되고, 초록은 고른 날짜와 저장 · 올리기에만 쓴다')

@mini('retest_0101')
def retest_0101():
    def d(name, title, btn, extra='', err=''):
        return _sheet8(name, f'<b style="text-align:center;font-size:9px">{title}</b>' + _inp8('날짜 <span style="float:right">📅</span>') + _row8(_btn8('김짱아', not err), _btn8('김철수', False), _btn8('이형진', False)) + err
                       + _row8(_btn8('취소', False), _btn8(btn), st='justify-content:flex-end') + extra, 150)
    red = lambda t, a='center': f'<div style="text-align:{a};color:{_C["red_t"]}">{t}</div>'
    v = (f'<div style="width:110px;flex:none"><div style="font-size:9px;color:#7C3AED;font-weight:700;margin-bottom:2px">이미지 편집-자르기</div><div style="background:#191F28;border-radius:10px;padding:8px;height:120px;display:flex;flex-direction:column;justify-content:space-between;color:#fff;font-size:11px">'
         '<div style="height:82px;background:#D1D6DB;border:1px dashed #fff"></div><div style="display:flex;justify-content:space-between"><span>✕</span><span>⟲</span><span>⇋</span><span>✓</span></div></div></div>')
    return win('다 된 모습 — 재시험 창 세 장 · 사진 편집', _wrap8(d('재시험-추가', 'ABC 재시험', '재시험 추가'), d('재시험-추가 빠짐', 'ABC 재시험', '재시험 추가', err=red('학생을 한 명 이상 골라 주세요.', 'left')),
               d('재시험-수정', 'ABC 재시험 수정', '저장', red('재시험 삭제')), v), '캔버스') + caption('세 창은 같은 dialog 부품이라 색이 똑같이 보여야 한다. 날짜와 이름은 예시')

def _fixhead(tag=''):
    return f'<div style="width:36px;height:3px;border-radius:3px;background:{_C["none"]};margin:0 auto"></div><div style="color:{_C["tn"]}">{tag}ABC · 12/21(월) · 형진 중등 실력</div><b style="font-size:12px">Day13 · 뜻만 쓰기</b>'

@mini('fixed_0101')
def fixed_0101():
    ln = f'<div style="border-top:1px solid {_C["none"]};padding-top:4px;color:{_C["tn"]}">⚙ 고정 시험 설정</div>'
    a = _sheet8('고정시험-기본', _fixhead() + _row8(_btn8('한동안 쉬기', False, 'flex:1'), _btn8('다음 시간에 보기', True, 'flex:1')) + ln)
    b = _sheet8('고정시험-쉬는 중', _fixhead(_g8('쉬는 중', _C['neu'], _C['tn']) + ' ') + _btn8('오늘부터 다시 보기') + ln)
    c = _sheet8('고정시험-미룸', _fixhead() + f'<div style="background:{_C["inv"]};color:#fff;border-radius:5px;padding:4px 6px;display:flex">12/28(월)로 미뤘어요<span style="margin-left:auto;color:{_C["link"]}">되돌리기</span></div>' + ln)
    body = (_sec8('교재', _row8(_btn8('형진 보카 1200'), _btn8('형진 보카 1800', False), _btn8('+추가', False))) + _sec8('요일', _row8(*[_btn8(x, i == 0, 'padding:3px 7px') for i, x in enumerate('월화수목금')]))
            + _sec8('종류', _row8(_btn8('영단어→뜻 번갈아'), _btn8('뜻만', False))) + _sec8('다음 시험', _dates8() + _row8('Day', _g8('− &nbsp;Day13&nbsp; ＋', _C['neu'], _C['tn'])) + _row8('먼저 볼 것', _btn8('영단어'), _btn8('뜻', False))))
    e = _ph8('고정 시험-수정', '‹ ABC 고정시험', body + f'<div style="text-align:center;color:{_C["red_t"]}">고정 시험 삭제하기</div>', _btn8('취소', False, 'flex:1') + _btn8('저장', True, 'flex:1'))
    return win('다 된 모습 — 고정 시험 창 세 장 · 수정 화면', _wrap8(a, b, c, e), '캔버스') + caption('고정 시험-설정은 수정 화면에서 빨간 글자가 없고 제목이 ‘첫 시험’인 모습이다. 교재 이름과 날짜는 예시')

@mini('class_0101')
def class_0101():
    st = _sec8('특이사항', _inp8('예: oo는 시험 커트라인 70점')) + _sec8('학생', _row8(_btn8('김짱아', False), _btn8('김철수', False), _btn8('이형진', False)) + _row8(f'<span style="flex:1">{_inp8("새 학생 이름")}</span>', _g8('추가', _C['brand_s'], _C['brand'])))
    add = f'<div style="background:{_C["brand_s"]};color:{_C["brand"]};border-radius:5px;padding:5px;text-align:center;font-weight:700">＋ 고정 시험 추가</div>'
    have = f'<div style="background:{_C["neu"]};border-radius:6px;padding:5px"><div style="display:flex"><b>형진 보카 1800</b><span style="margin-left:auto;color:{_C["brand"]};font-weight:700">수정</span></div><span style="color:{_C["tn"]}">매주 월, 수 · 영단어→뜻 번갈아<br>다음 시험 12/28(월) · Day13</span></div>'
    ft = _btn8('취소', False, 'flex:1') + _btn8('저장', True, 'flex:1')
    head = f'<div style="color:{_C["tn"]}">14:10–16:00 월금 (Loopy T)</div>'
    m = _sheet8('학생 메뉴-기본', '<b style="text-align:center;font-size:9px">이형진</b>' + _row8(f'<span style="flex:1">{_inp8("ABC ▾")}</span>', _btn8('반 이동')) + f'<div style="display:flex;color:{_C["red_t"]}">퇴원<span style="margin-left:auto;color:{_C["tn"]}">취소</span></div>', 130)
    return win('다 된 모습 — 반 설정', _wrap8(_ph8('반 설정-기본', '‹ ABC반 설정', head + st + _sec8('고정 시험', add), ft), _ph8('반 설정-고정 시험 있음', '‹ ABC반 설정', head + st + _sec8('고정 시험', have + add), ft), m), '캔버스') + caption('고정 시험 삭제 · 반 이동 · 삭제 완료 세 장은 이 화면에 toast가 뜬 모습이다. 이름과 날짜는 예시')

@mini('critique_0101')
def critique_0101():
    b = lambda n: f'<div style="width:74px;height:110px;flex:none;border:1px solid #D1D5DB;border-radius:6px;background:#F2F4F6;display:flex;align-items:center;justify-content:center;text-align:center;font-size:9px">{n}</div>'
    c = ('<div style="display:flex;flex-wrap:wrap;gap:8px;padding:8px;font-size:10px;line-height:1.5">' + b('시험 목록<br>-기본') + b('시험 추가<br>-기본')
         + '<div style="flex:1;min-width:150px"><b style="font-size:11px">시험 답지 올리기 앱</b><br>학원 선생님이 수업 사이에 폰으로 씁니다<br><b>봐 주셨으면 하는 것</b><br>1. 안 올린 반이 바로 보이나요?<br>2. ‘시험 추가’와 톱니가 헷갈리지 않나요?<br>3. 무엇을 먼저 눌러야 할지 보이나요?</div></div>')
    return win('다 된 모습 — ‘크리틱 요청’ Frame', c, '캔버스')

@mini('viewer_0101')
def viewer_0101():
    def v(name, big, note):
        th = ''.join(f'<span style="width:22px;height:28px;background:#D1D6DB;border-radius:3px;{"outline:2px solid #fff" if i == 1 else "opacity:.55"}"></span>' for i in range(3))
        inner = (f'<div style="text-align:center;font-weight:700">2 / 3</div><div style="height:120px;background:#fff;color:#4E5968;border-radius:3px;overflow:hidden;font-size:{16 if big else 7}px;padding:5px;line-height:1.5">1. apple 사과<br>2. river 강<br>3. bright 밝은<br>4. carry 나르다</div>'
                 + (f'<div style="display:flex;gap:5px;justify-content:center">{th}</div>' if not big else '')
                 + _row8(_btn8('사진 저장', False, 'flex:1'), _btn8('닫기', True, 'flex:1')))
        return f'<div style="width:150px;flex:none"><div style="font-size:9px;color:#7C3AED;font-weight:700;margin-bottom:2px">{name}</div><div style="background:#191F28;color:#fff;border-radius:10px;padding:8px;display:flex;flex-direction:column;gap:6px;font-size:8px">{inner}</div><div style="font-size:9px;color:{SUB};margin-top:3px">{note}</div></div>'
    return win('다 된 모습 — 휴대폰으로 답지 보기', _wrap8(v('이미지 크게 보기-기본', False, '몇 번째 장인지, 고른 사진이 무엇인지 보인다'), v('이미지 크게 보기-확대', True, '두 손가락으로 키워도 버튼은 아래에 남는다')), '캔버스') + caption('답지 글자는 지어낸 예시다')

@mini('rule4_0101')
def rule4_0101():
    o = '#FF6F0F'
    b = (f'<div style="height:64px;background:#D1D6DB;border-radius:4px"></div><b style="font-size:11px">우리 동네 벼룩시장</b><span style="color:#6B7280">1/16(토) 오후 2시 · 중앙공원</span><span>안 쓰는 물건을 가져와 이웃과 나눠요. 참가비는 없어요.</span>'
         f'<span style="color:#6B7280">23명 참여 중</span><span style="background:{o};color:#fff;border-radius:4px;text-align:center;font-weight:700;padding:5px;margin-top:8px">참여하기</span>')
    ph = f'<div style="width:140px;flex:none"><div style="font-size:9px;color:#7C3AED;font-weight:700;margin-bottom:2px">동네 행사 상세</div><div style="border:1px solid #D1D5DB;border-radius:10px;padding:8px;display:flex;flex-direction:column;gap:4px;font-size:8px;background:#fff">{b}</div></div>'
    r = '<div style="flex:1;min-width:130px;font-size:10px;line-height:1.6"><b>쓴 규칙</b><br>좌우 여백은 규칙 그대로<br>제목은 규칙의 제목 글자<br>강조색은 ‘참여하기’에만<br><b>새로 정한 규칙</b><br>날짜와 장소는 제목 바로 아래 회색 글자</div>'
    return win('다 된 모습 — 규칙으로 만든 새 화면', _wrap8(ph, r), '캔버스') + caption('행사 내용과 값은 지어낸 예시다. 여백 · 글자 · 색은 12/31에 직접 잰 규칙 값을 쓴다')


# ───────────── 12/31 밤 점검 (week8h) · 1/2 상태 화면 · 문구 · PC · 접근성 · 크리틱 · 자체 점검 ─────────────
def _ban8(t, d):
    return f'<div style="background:{_C["red_s"]};border:1px solid {_C["red"]};color:{_C["red_t"]};border-radius:6px;padding:5px 6px;display:flex;gap:5px"><b>!</b><span><b>{t}</b><br>{d}</span></div>'

def _tst8(t):
    return f'<div style="background:{_C["inv"]};color:#fff;border-radius:6px;padding:5px 6px;display:flex;margin-top:auto">{t}<span style="margin-left:auto;color:{_C["link"]};white-space:nowrap">되돌리기</span></div>'

@mini('state_0102')
def state_0102():
    sr = f'<div style="background:#fff;color:{_C["ts"]};border-radius:6px;padding:4px 5px">🔍 반 검색 (예: ABC, 에이비씨)</div>'
    empty = lambda t: f'<div style="text-align:center;color:{_C["tn"]};padding:16px 0">{t}</div>'
    H = '2026년 12월 ▾'
    f = _ph8('시험 추가-실패', '‹ ABC 시험추가', _ban8('사진 업로드 실패', '인터넷 연결을 확인하고 다시 올려 주세요.') + _sec8('날짜', _dates8()) + _sec8('답안지', _photos8()), _btn8('취소', False, 'flex:1') + _btn8('올리기', True, 'flex:1'), h=190)
    s_ = _ph8('시험 목록-저장 실패', H, _ban8('저장 실패', '인터넷 연결을 확인하고 다시 저장해 주세요.') + sr + _cards8(['danger']), h=190)
    e = _ph8('시험 목록-수업 없음', H, sr + empty('이 날은 수업이 없어요.'), h=120)
    d = _ph8('시험 목록-시험 삭제 완료', H, sr + _cards8(['danger']) + _tst8('ABC 12/15(화) 시험을 지웠어요.'), h=150)
    return win('다 된 모습 — 실패 · 빈 화면 · 끝난 뒤', _wrap8(f, s_, e, d), '캔버스') + caption('실패는 제목 바로 아래 error-banner, 끝난 뒤는 아래쪽 toast로 통일한다. 문구는 형진 님 파일에 있는 그대로다')

@mini('copy_0102')
def copy_0102():
    g = _grid(['화면', '지금 문구', '고친 예'],
              [['시험 목록-연결 실패', '로딩 실패', ('시험을 불러오지 못했어요', 'color:#15803D;font-weight:700')],
               ['시험 추가-빠짐', '사진이나 내용 중 하나는 꼭 넣어주세요', ('사진이나 시험범위 중 하나를 넣어 주세요.', 'color:#15803D;font-weight:700')],
               ['시험 목록-찾는 반 없음', '찾는 반이 없어요.', ('찾는 반이 없어요. 반 이름을 다시 확인해 주세요.', 'color:#15803D;font-weight:700')]], '1fr 1.1fr 1.4fr', 9.5)
    return win('다 된 모습 — 고치기 전후 표', g, '앱 기입표') + caption('고친 예는 AI 초안이다. 캡처해 온 문구와 견줘 보고 형진 님이 정한다')

@mini('pc_0102')
def pc_0102():
    it = lambda n, k, b, on=False: f'<div style="background:#fff;border-left:3px solid {k};border-radius:6px;padding:5px;{"background:" + _C["brand_s"] if on else ""}"><b>{n}</b> {b}</div>'
    left = (f'<div style="width:112px;flex:none;display:flex;flex-direction:column;gap:5px"><b>12/16(수) 시험</b>' + it('ABC', _C['ok'], _bdg('올림', 's'), True) + it('BCD', _C['ok'], _bdg('올림', 's')) + it('CDE', _C['red'], _bdg('안 올림', 'd')) + '</div>')
    ans = ''.join(f'{i}. {w}<br>' for i, w in enumerate(['apple 사과', 'river 강', 'bright 밝은', 'carry 나르다'], 1))
    th = ''.join(f'<span style="width:20px;height:26px;background:#D1D6DB;border-radius:3px;{"outline:2px solid " + _C["brand"] if i == 0 else ""}"></span>' for i in range(3))
    right = (f'<div style="flex:1;min-width:0;background:#fff;border-radius:8px;padding:8px;display:flex;flex-direction:column;gap:6px"><div style="display:flex"><b>ABC · 보카1800/unit5</b><span style="margin-left:auto">1 / 3</span></div>'
             f'<div style="border:1px solid {_C["none"]};border-radius:4px;padding:8px;font-size:12px;line-height:1.7;max-width:170px;width:100%;box-sizing:border-box;margin:0 auto">{ans}</div><div style="display:flex;gap:5px;justify-content:center">{th}</div></div>')
    return (win('다 된 모습 — 시험 목록-PC (1280×800)', f'<div style="background:{_C["page"]};color:{_C["t"]};padding:8px;display:flex;gap:8px;font-size:8.5px">{left}{right}</div>', '캔버스')
            + caption('왼쪽에서 반을 고르면 오른쪽에 답지가 크게 나온다. 반 이름과 답지 글자는 예시'))

@mini('a11y_0102')
def a11y_0102():
    ok = 'color:#15803D;font-weight:700'; no = 'color:#B91C1C;font-weight:700'
    g = _grid(['글자 / 바탕', '대비', '판정 (4.5 이상)'],
              [['흰 글자 / 초록 버튼', '5.5', ('통과', ok)],
               ['초록 글자 / 연한 초록 버튼', '4.8', ('통과', ok)],
               ['안 올림 배지', '5.0', ('통과', ok)],
               ['올림 배지', '5.1', ('통과', ok)],
               ['재시험 배지', '5.0', ('통과', ok)],
               ['되돌리기 / toast', '5.1', ('통과', ok)],
               ['연한 회색 글자 / 흰 카드', '4.6', ('통과', ok)],
               ['연한 회색 글자 / 회색 화면 바탕', '4.2', ('고칠 것', no)]], '1.6fr 46px 1fr', 9.5)
    return win('색 대비는 AI가 미리 계산함', g, '채팅') + caption('12/30 Figma 파일의 변수 값으로 계산했다. 연한 회색 = text/default/subtle, 회색 화면 바탕 = background/default/default')

@mini('critique_fix_0102')
def critique_fix_0102():
    g = _grid(['지적', '판단', '이유', '고친 곳'],
              [['‘시험 없음’이 눌러도 되는 버튼인지 모르겠다', ('반영', 'color:#15803D;font-weight:700'), '매일 쓰는 버튼이라 헷갈리면 안 된다', 'card-class 버튼 줄'],
               ['시간표 탭을 맨 앞으로', ('안 함', 'color:#B45309;font-weight:700'), '선생님 두 분 다 시험 목록부터 보는 쪽을 좋아했다(12/18)', '없음']], '1.3fr 42px 1.4fr 1fr', 9)
    return win('다 된 모습 — 크리틱 정리', g, '앱 기입표') + caption('지적은 지어낸 예시다. 안 한 것도 이유를 남기면 면접에서 말할 거리가 된다')

@mini('heuristic_0102')
def heuristic_0102():
    g = _grid(['원칙 (뜻)', '어느 화면 · 질문', 'AI 판정', '형진 님'],
              [['상태 가시성 (지금 어떤지 바로 보이나)', '시험 목록-기본 · 올렸는지 띠와 배지로 아나', '통과', '맞음'],
               ['오류 방지 (실수를 미리 막나)', '시험 추가-기본 · 사진도 시험범위도 없이 올리기가 눌리나', '고칠 것', ('고침: 하나를 넣기 전에는 올리기 꺼짐', 'color:#15803D;font-weight:700')],
               ['일관성 (같은 건 같은 모양인가)', '시험 수정-기본 · 버튼이 하나뿐인데 괜찮나', '고칠 것', ('아님: 일부러 다름(이유 한 줄)', 'color:#B45309')]],
              '1.2fr 1.4fr 52px 1fr', 8.5)
    return win('다 된 모습 — 점검표 (AI 초안 → 형진 님 판단)', g, '채팅') + caption('고친 것과 안 고친 이유를 함께 남긴다. 내용은 예시')

@mini('weekly_0102')
def weekly_0102():
    g = _grid(['주차', '끝낸 것 (AI가 채팅 · 시트에서 정리)'],
              [['5주차 12/7~12/13', '문제 정의와 HMW 3개, A안 · B안 테스트 화면, 바뀐 흐름 그림, 화면 목록'],
               ['6주차 12/14~12/20', 'A안 와이어, 선생님 두 분 테스트(12/18), A안 선택(12/19), 시험 추가와 반 설정 버튼 나누기'],
               ['사례에 쓸 결정', '문제: 무엇을 올려야 할지 안 보인다 → 선택지: 반 목록형, 만들기형 → 고른 이유: 두 분 모두 그날 반이 한눈에 보인다고 함 → 결과: 반 목록형']], '92px 1fr', 9.5)
    return win('미리 정리해 둔 것', g, '앱 기입표')


# ───────────── 1/1 출시 1/11안 (week8i) · 최종_1231 그림 7장 ─────────────
def _f1231(i, t):
    return (f'<b>다 된 모습 — 최종_1231 그림 {i}번 ({t})</b>'
            f'<img src="/assets/examples/final-1231-{i}.png" alt="최종_1231 그림 {i}번" style="width:100%;max-width:680px;border:1px solid #D1D5DB;border-radius:8px;display:block;margin:6px 0">')
for _i, _t in [(1, '글꼴 · 글자 스타일'), (2, '글자 스타일 넣기'), (3, 'Size 컬렉션 · status-badge'), (4, '컴포넌트로 만들 것'), (5, '이름 정리'), (6, '색 변수 연결'), (7, '마지막 정리')]:
    MINI[f'f1231_{_i}'] = (lambda i=_i, t=_t: _f1231(i, t))

@mini('left_check_0103')
def left_check_0103():
    g = _grid(['확인', '끝남', '남음'], [['최종_1231 그림 1~7', '1 · 2 · 3 · 4 · 5 · 6', '7 (8px 글자 3개)'],
              ['피드백 후 화면 33장', '28장', '반 설정 5장'], ['PC 화면 · 답지 보기', '끝', '-']], '1.4fr 1fr 1fr', 9)
    return win('다 된 모습 — 남은 양 메모 (예시)', g, '캔버스') + caption('남은 것이 1/4 밤 30분(22:30~23:00)에 끝나면 1/11 출시 그대로, 아니면 채팅에 알려서 1/15 출시로 할지 정한다')


# ───────────── 1/1 밤 점검 (week8k) · 1/4 프로토타입 · 테스트 링크 · 주간 기록 ─────────────
@mini('proto_0104')
def proto_0104():
    def row(name, *st):
        s = '<span style="color:#2563EB;font-weight:700">→</span>'.join(
            f'<span style="border:1px solid #D1D5DB;border-radius:6px;background:{_C["page"]};padding:7px 6px;text-align:center;font-size:9px;line-height:1.35">{x}</span>' for x in st)
        return f'<div style="margin:7px 8px"><div style="font-size:10px;font-weight:700;color:#2563EB;margin-bottom:3px">▶ {name}</div><div style="display:flex;flex-wrap:wrap;align-items:center;gap:5px">{s}</div></div>'
    b = (row('답지 올리기', '시험 목록<br>-기본', '시험 추가<br>-기본', '시험 목록<br>-올리기 완료') + row('사진 더 넣기', '시험 목록<br>-올리기 완료', '시험 수정<br>-기본', '시험 목록<br>-기본')
         + row('재시험 넣기', '시험 목록<br>-올리기 완료', '재시험-추가<br>(위에 뜨는 창)', '시험 목록-재시험<br>추가(다른 날)') + row('올리기 실패', '시험 추가<br>-실패', '시험 목록<br>-올리기 완료') + row('사진 안 넣음', '시험 추가<br>-빠짐', '시험 추가<br>-기본'))
    return win('다 된 모습 — Flow 다섯 개', b, '캔버스') + caption('▶ 옆 글자가 Flow 이름이고, 화면 이름은 형진 님 파일에 있는 그대로다')

@mini('link_0104')
def link_0104():
    ok = 'color:#15803D;font-weight:700'
    g = _grid(['내 폰에서 볼 것', '결과'], [['안 올린 반에 답지 올리기', ('끝까지 됨 ✓', ok)], ['올린 시험에 사진 더 넣기', ('끝까지 됨 ✓', ok)], ['재시험을 다음 수업 날로 넣기', ('끝까지 됨 ✓', ok)],
              ['Figma 디자인과 같은가', ('사진 칸 간격이 좁음 → 다시 요청', 'color:#C4262C;font-weight:700')], ['실제 앱에 연습 답지가 안 보이나', ('안 섞임 ✓', ok)]], '1.3fr 1fr', 9.5)
    return win('다 된 모습 — 테스트 링크 점검', g, '캔버스') + caption('결과는 예시다. 마지막 줄은 실제 앱을 열어 방금 올린 연습 답지가 없는지 본다')

@mini('weekly_0104')
def weekly_0104():
    g = _grid(['주차', '끝낸 것 (AI가 채팅 · 시트에서 정리)'],
              [['5주차 12/7~12/13', '문제 정의와 HMW 3개, A안 · B안 테스트 화면, 바뀐 흐름 그림, 화면 목록'],
               ['6주차 12/14~12/20', 'A안 와이어, 선생님 두 분 테스트(12/18), A안 선택(12/19), 시험 추가와 반 설정 버튼 나누기'],
               ['7주차 12/21~12/27', '남은 와이어, 고정 시험 화면, 디자인 색 방향 고르기 시작'],
               ['8주차 12/28~1/3', '와이어 마무리(12/29), 색 · 글자 변수와 글꼴, 반 카드 배지 결정(12/30), 출시 일정 다시 정함(1/1)'],
               ['결정 1', '문제: 무엇을 올려야 할지 안 보인다 → 선택지: 반 목록형, 만들기형 → 고른 이유: 두 분 모두 그날 반이 한눈에 보인다고 함 → 결과: 반 목록형'],
               ['결정 2', '문제: 처음 보는 사람이 시험 추가와 반 설정을 헷갈린다 → 선택지: 반 이름과 + 그대로, 버튼 나누기 → 고른 이유: 12/18 테스트에서 시험 추가 위치를 헤맴 → 결과: ⚙ 반 설정과 ‘＋ 시험 추가’로 나눔']], '92px 1fr', 9.5)
    return win('미리 정리해 둔 것', g, '앱 기입표') + caption('8주차는 1/1까지 정리했다. 1/2 · 1/3에 끝낸 것은 직접 더한다')


# ───────────── 1/1 밤 4/26 지원안 (week8l) ─────────────
def _t8l(title, cols, rows, tmpl, cap, fs=9.5, place='앱 기입표'):
    return win(title, _grid(cols, rows, tmpl, fs), place) + caption(cap)

MINI['dev_0104'] = lambda: _t8l('다 된 모습 — 개발자 확인 메모 (예시)', ['보여 준 것', '들은 말', '어떻게 할까'],
    [['시험 목록-기본 · 사진 여러 장', '사진 여러 장은 지금 저장 방식이면 느려질 수 있음', '1/5 명세에 “한 번에 최대 5장” 적기'],
     ['재시험-추가 (위에 뜨는 창)', '날짜 고르는 건 지금 코드로 가능', '그대로'],
     ['올리기 실패 화면', '실패 이유를 나눠 받기 어려움', '문구 하나로 합치기']], '1.1fr 1.3fr 1fr',
    '내용은 예시다. 어렵다고 한 것만 1/5 명세에 바로 적는다')
MINI['dev_0109'] = lambda: _t8l('다 된 모습 — 다시 확인 (예시)', ['1/4에 들은 것', '고친 것', '다시 본 결과'],
    [['사진 여러 장 느려짐', '최대 5장', ('됨 ✓', 'color:#15803D;font-weight:700')], ['실패 이유 나누기 어려움', '문구 하나로', ('됨 ✓', 'color:#15803D;font-weight:700')]],
    '1.2fr 1fr 0.8fr', '세 칸이 다 차면 1/12 ‘개발자 확인 기록 1장’의 재료가 된다')
MINI['devlog_0112'] = lambda: _t8l('다 된 모습 — 사례에 넣을 한 장', ['개발자가 말한 것', '내가 바꾼 것', '결과'],
    [['사진 여러 장은 느려질 수 있다', '한 번에 최대 5장 · 작게 줄여 올림', '출시 뒤 올리다 멈춘 일 없음'], ['실패 이유를 나눠 받기 어렵다', '실패 문구 하나 + 다시 올리기', '구현 하루 줄임']],
    '1.2fr 1.2fr 1fr', '표 한 장 + 고치기 전후 화면 두 장이면 된다. 실제 이름은 쓰지 않는다')
MINI['teacher_0115'] = lambda: _t8l('다 된 모습 — 선생님 의견으로 바꾼 과정', ['들은 말 (날짜)', '바꾼 것', '바꾼 뒤'],
    [['“어디를 눌러야 시험을 넣는지 모르겠어요” (12/18)', '⚙ 반 설정과 ＋ 시험 추가로 나눔', '1/6 테스트에서 안 헤맴'], ['“오늘 반이 한눈에 보여서 좋아요” (12/18)', '반 목록형 선택', '출시'], ['1/6 테스트에서 들은 말', '...', '...']],
    '1.4fr 1.2fr 1fr', '말은 시트 인터뷰 기록에서 그대로 가져온다. 선생님 이름 대신 E · A')
MINI['c01_two_0127'] = lambda: _t8l('다 된 모습 — 사례 ③ 뒤에 들어간 두 장', ['사례 순서', '넣은 것'],
    [['③ 무엇을 했나', '선택 과정 그림 (원래 있던 것)'], ['③-1 선생님 의견으로 바꾼 것', '1/15 표 한 장'], ['③-2 개발자와 맞춘 것', '1/12 표 한 장'], ['④ 결과', '1/25 결과 섹션']],
    '1fr 1.4fr', '두 장은 ③과 ④ 사이에 넣는다. 한 장마다 설명은 두 줄')
MINI['c01_last_0131'] = lambda: _t8l('다 된 모습 — 마지막 점검', ['확인', '결과'],
    [['결과가 잰 것(1/6 테스트 · 앱 기록 · 선생님 답)만인가', ('맞음 ✓', 'color:#15803D;font-weight:700')], ['예전 숫자(31개 중 11개)와 바로 비교한 문장이 없는가', ('없음 ✓', 'color:#15803D;font-weight:700')], ['처음 보는 사람 30초 뒤 “무슨 프로젝트?” 답', '“선생님 답지 올리는 앱 고친 거”'], ['학생 · 선생님 실명이 없는가', ('없음 ✓', 'color:#15803D;font-weight:700')]],
    '1.6fr 1fr', '답이 첫 줄과 다르면 첫 화면 문장을 고친다')
MINI['c02_check_0113'] = lambda: _t8l('다 된 모습 — 지금 화면 저장 (예시)', ['후보 앱', '해 본 일', '막힌 곳 (캡처)'],
    [['후보 1', '받은 기프티콘 등록 → 쓰러 가서 찾기', '등록 버튼이 안 보임 · 3번 들어가서 찾음'], ['후보 2', '...', '...']],
    '0.8fr 1.3fr 1.5fr', '후보 이름은 직접 쓴 것만. 화면은 휴대폰 캡처 그대로 폴더에 모은다')
MINI['c02_pick_0115'] = lambda: _t8l('다 된 모습 — 고른 앱과 이유', ['확인', '적을 것'],
    [['2~3명 확인', '과업을 주고 막힌 곳 · 걸린 시간'], ['불만 순위', '리뷰를 셌을 때 몇 번째로 많은 불만인가, 더 큰 불만을 안 고른 이유'], ['이용자 수', '숫자 · 기준 월 · 집계한 곳 · 기사 링크'], ['결정', '[고른 앱] · 고칠 기능 1개 · 안 고른 후보와 이유']],
    '0.9fr 2fr', '면접에서 “왜 이 앱?”에 이 표 하나로 답한다')
MINI['c02_drop'] = lambda: _t8l('다 된 모습 — 안 두 개와 버린 이유 1장', ['', 'A안', 'B안'],
    [['무엇을 바꿨나', '등록을 첫 화면 위로', '받은 선물함 안에 등록'], ['테스트에서 본 것', '3명 중 3명 바로 찾음', '3명 중 1명 찾음'], ['결정', ('고름', 'color:#15803D;font-weight:700'), ('버림: 찾는 데 오래 걸림', 'color:#C4262C;font-weight:700')]],
    '1fr 1.2fr 1.2fr', '내용은 예시다. 버린 안도 화면 한 장씩 같이 둔다')
MINI['c_reviewer'] = lambda: _t8l('다 된 모습 — 주 1회 확인 메모', ['날짜', '보여 준 것', '들은 말', '바꿀 것'],
    [['2/8', '선택안 와이어', '“등록한 뒤 어디로 가는지 모르겠어요”', '등록 완료 화면 추가'], ['3/1', '고해상도 전체', '...', '...']],
    '0.5fr 1fr 1.4fr 1fr', '같은 분에게 매주 보여 준다. 이분은 마지막 Maze 시험에는 넣지 않는다')
MINI['c02_clueify'] = lambda: _t8l('다 된 모습 — Clueify 예측 메모', ['화면', 'AI가 예측한 것', '내 판단'],
    [['등록 화면', '버튼 주목도 낮음', '맞음 → 색 대비 올림'], ['목록 화면', '글자 많음', '선생님 테스트 전이라 보류']],
    '0.9fr 1.2fr 1.2fr', 'AI 예측은 참고용이다. 사례에는 “예측 → 사람 테스트로 확인”으로 쓴다')
MINI['c_maze_make'] = lambda: _t8l('다 된 모습 — Maze 테스트 구성', ['순서', '넣을 것'],
    [['1', 'Figma 프로토타입 링크 (바꾼 뒤)'], ['2', '과업 2개 · 성공 화면 지정'], ['3', '끝 질문 1개: 어디가 제일 헷갈렸나요?'], ['4', '바꾸기 전 화면 기록은 1/13 캡처로 비교']],
    '0.4fr 2fr', 'Maze 무료는 한 달에 테스트 1개다. 이 달에는 이 테스트 하나만 만든다')
MINI['c_maze_result'] = lambda: _t8l('다 된 모습 — 전후 비교 (예시)', ['', '바꾸기 전', '바꾼 뒤 (Maze)'],
    [['과업 성공', '2/3명', '5/5명'], ['걸린 시간', '48초', '19초'], ['헤맨 화면 수', '4', '1']],
    '1fr 1fr 1fr', '숫자는 예시다. 사람 수와 잰 방법을 숫자 옆에 같이 적는다')
MINI['c03_family'] = lambda: _t8l('다 된 모습 — 개발자 가족 리뷰 메모', ['오류 상태', '들은 말', '바꿀 것'],
    [['다운로드 실패', '실패 이유를 앱이 다 알기 어려움', '문구 두 종류로 줄임'], ['결제 뒤 반영 늦음', '몇 분 걸릴 수 있음', '“반영 중” 상태 추가']],
    '1fr 1.3fr 1fr', '예시는 라프텔 후보 기준이다. CASE03 앱이 정해지면 그 앱 상태로 적는다')
MINI['weekly_8l'] = lambda: _t8l('다 된 모습 — 주간 기록', ['항목', '내용'],
    [['실제 걸린 시간 · 넘친 블록', '...'], ['못 끝낸 것', '...'], ['다음 주에 준비할 것', '...']], '1fr 2fr', '여유 주에도 세 줄은 적는다')

MINI['c01_result_0125'] = lambda: _t8l('다 된 모습 — 사례 ④ 결과 (예시)', ['무엇으로 확인했나', '결과', '적을 한계'],
    [['1/6 선생님 2명 · 예전 vs 새 화면', '안 올린 반 찾기 55초 → 30초 (E 기준)', '2명 · 한 번'], ['출시 후 2주 앱 기록', '개발자 가족 답에 따라 (못 뽑으면 아직 안 정함)', '학생 정보 없이 개수만'], ['2주 뒤 선생님께 물은 답', '“…”', '2명 의견']],
    '1.2fr 1.4fr 0.9fr', '숫자는 예시다. 예전 방식 숫자(31개 중 11개)는 따로 적고 “운영 방식이 바뀜”을 같이 쓴다')

MINI['fix3_0103'] = lambda: _t8l('다 된 모습 — 1/6 전에 꼭 고칠 것 3개', ['고칠 것', '다 되면'],
    [['status-badge 글자 · 카드 배지', '올림 카드에 ✓ 올림, 안 올린 카드에 안 올림 배지. 올린 카드에 재시험 글자 · 시험 없음 버튼 없음'],
     ['시험 목록-기본 반 이름', '카드 세 개가 ABC · BCD · CDE처럼 서로 다름'], ['calendar-day 선택된 모습', '오늘 날짜 칸이 선택된 모습으로 보임']],
    '1fr 2fr', '전후 그림은 CASE01 Figma 작업 채팅에 있다. 고친 .fig는 오늘 밤 21:30 블록에서 올린다')


# ───────────── 1/2 밤 점검 (week8p) · 1/2 전체 디자인 그림 · 1/6 전 고칠 것 전후 · 테스트 링크 확인 ─────────────
MINI['all_0102'] = lambda: ('<b>다 된 모습 — 전체디자인_0102.png (주요 화면 여덟 개)</b>' + _img8f('design-all-0102.png', '주요 화면 여덟 개에 색과 글자 스타일을 입힌 그림', 760)
                            + caption('1/2 낮 채팅에서 받은 그림이다. 색은 12/30 이름표 값이고, 다르게 정한 색이 있으면 그 색을 따른다'))
MINI['fix3b_0103'] = lambda: ('<b>다 된 모습 — 시험 목록-기본 (왼쪽 지금 · 오른쪽 고친 뒤)</b>' + _img8f('fix3-0103.png', '시험 목록-기본을 고치기 전과 고친 뒤', 560)
                              + caption('1/1 18:09 파일 기준이다. 고친 날짜 칸의 검정은 예시이고, 실제로는 초록(background/brand/default)을 넣는다'))

@mini('link2_0104')
def link2_0104():
    ok = 'color:#15803D;font-weight:700'
    g = _grid(['내 폰에서 볼 것', '새 화면', '예전 화면'],
              [['과업 1 안 올린 반을 찾아 답지 올리기', ('끝까지 됨 ✓', ok), ('끝까지 됨 ✓', ok)],
               ['과업 2 오늘 시험 내용 찾기', ('끝까지 됨 ✓', ok), ('끝까지 됨 ✓', ok)],
               ['처음 상태로 되돌리기', ('됨 ✓', ok), ('됨 ✓', ok)],
               ['Figma 화면과 같은가', ('사진 칸 간격이 좁음 → 다시 요청', 'color:#C4262C;font-weight:700'), '—'],
               ['실제 앱에 연습 답지가 안 보이나', ('안 섞임 ✓', ok), ('안 섞임 ✓', ok)]], '1.5fr 1.1fr 0.9fr', 9.5)
    return win('다 된 모습 — 테스트 링크 두 개 확인', g, '휴대폰 메모') + caption('결과는 예시다. 마지막 줄은 실제 앱을 열어 방금 올린 연습 답지가 없는지 본다')

# 11/23 밤 사용자와 정한 일정 변경 (11/24부터 적용)
# 1) 밀린 11/19~11/23 실습 중 기술 블록만 이번 주에 다시 넣는다(원래 블록은 기록으로 그대로 둔다).
#    '하루' 파일 이름 정리·문서 작업은 하지 않는다. 이름 기준은 CASE01 키트(12/21~)에서 처음부터 적용한다.
# 2) 월·수·금 22:00 'UI 따라 만들기'(11/27~4/16), 일 15:10 '앱 뜯어보기'(12/6~), 월 1회 토 15:10 '3시간 디자인 과제'.
#    이 블록들은 b.extra = True → validate.py 주간 시간 계산에서 뺀다(기존 루틴 시간은 그대로).
import copy, datetime as dt
from model import B
from detail import T

NAME_NOTE = ('파일 이름이 이 블록에 적힌 이름과 달라도(예: Type=Primary · field · 행-1) 바꾸지 않는다. '
             '파일에 보이는 이름을 그대로 고르고 넘어간다. 이름 정리는 12/21 CASE01 키트를 새로 만들 때 처음부터 확정판 이름으로 한다.')

# ---------- 앱 화면 보는 곳 (App Store 페이지 = 화면 사진이 바로 보인다) ----------
APPS = {
    'toss': ('토스', 'https://apps.apple.com/kr/app/id839333328'),
    'daangn': ('당근', 'https://apps.apple.com/kr/app/id1018769995'),
    'baemin': ('배달의민족', 'https://apps.apple.com/kr/app/id378084485'),
    '29cm': ('29CM', 'https://apps.apple.com/kr/app/id789634744'),
    'coupang': ('쿠팡', 'https://apps.apple.com/kr/app/id454434967'),
    'tide': ('Tide Guide', 'https://apps.apple.com/kr/app/id1406371071'),
    'moonlitt': ('Moonlitt', 'https://apps.apple.com/kr/app/id6444718902'),
    'guitarwiz': ('Guitar Wiz', 'https://apps.apple.com/kr/app/id6740015002'),
    'grug': ('grug', 'https://apps.apple.com/kr/app/id6751649802'),
    'structured': ('Structured', 'https://apps.apple.com/kr/app/id1499198946'),
    'gcal': ('Google 캘린더', 'https://apps.apple.com/kr/app/id909319292'),
}
ADA = {'tide': '2026 Apple Design Award 시각·그래픽 부문 수상', 'moonlitt': '2026 Apple Design Award 인터랙션 부문 수상',
       'guitarwiz': '2026 Apple Design Award 포용성 부문 수상', 'grug': '2026 Apple Design Award 즐거움 부문 수상',
       'structured': '2026 Apple Design Award 포용성 부문 최종 후보'}

def add_res(R):
    R['double_diamond'] = ('Design Council · The Double Diamond', 'https://www.designcouncil.org.uk/our-resources/the-double-diamond/', '문서 · 네 단계 설명 부분만')
    # 12/5 밤 점검: NN/g 페이지 확인(영상 5분 · Kara Pernice 2019 / 글 Maddie Brown 2023 ‘Avoiding 3 Common Pitfalls’)
    R['nng_affinity'] = ('NN/g · Affinity Diagramming (영상)', 'https://www.nngroup.com/videos/affinity-diagramming/', '영상 1개 · 5분 · 보기만 하는 설명')
    R['nng_affinity_pit'] = ('NN/g · Avoiding 3 Common Pitfalls of Affinity Diagramming', 'https://www.nngroup.com/articles/affinity-diagramming-pitfalls/', '글 · 함정 3가지(초점 질문 없음 · 키워드 맞추기 · 집단사고) · 읽기만')
    for k, (n, u) in APPS.items():
        R['app_' + k] = (f'{n} · App Store 화면 사진', u,
                         ADA.get(k, '화면 사진 6~10장 · 실제 화면은 내 휴대폰에서 캡처'))

# ---------- 1단계: 똑같이 만들기 (12회) ----------
S1 = [
    ('toss', '홈', '큰 숫자(잔액) 위계, 카드 사이 간격', '계좌 카드 행'),
    ('toss', '송금 금액 입력', '한 화면에 할 일 하나, 숫자 키패드와 아래 고정 버튼', '키패드 버튼'),
    ('daangn', '홈 목록', '목록 행(사진 · 제목 · 동네 · 가격) 컴포넌트', '상품 목록 행'),
    ('daangn', '상품 상세', '큰 사진 아래 정보 순서, 아래 고정 채팅 버튼', '아래 고정 바'),
    ('daangn', '채팅방', '말풍선 Auto layout, 아래 고정 입력창', '말풍선(내 것 · 상대 것)'),
    ('baemin', '가게 목록', '필터 칩 가로 스크롤, 가게 카드', '필터 칩'),
    ('baemin', '메뉴 옵션 선택', '필수 · 선택 옵션의 라디오 · 체크박스 상태', '옵션 행'),
    ('29cm', '상품 목록(2열)', '2열 그리드, 사진 비율, 글자 위계', '상품 카드'),
    ('29cm', '상품 상세', '사진 중심 레이아웃, 가격 · 할인 표시', '가격 묶음'),
    ('coupang', '장바구니', '정보가 많은 화면에서 가격 강조와 체크 묶음', '장바구니 상품 행'),
    ('toss', '주식 종목 화면', '차트와 숫자, 기간 탭', '기간 탭'),
    ('toss', '설정(전체 메뉴)', '설정 목록 패턴, 구분선과 묶음 제목', '설정 행'),
]
# ---------- 2단계: 규칙 찾기 → 원본에 없는 화면 ----------
S2_APPS = [('toss', '모임통장 설정'), ('daangn', '동네 행사 상세'), ('baemin', '포장 주문 완료'),
           ('29cm', '브랜드 소개'), ('coupang', '반품 신청 완료')]
# ---------- 3단계: 수상작 ----------
S3_ADA = [('tide', '시간대별 차트 화면', '데이터 시각화 · 차트 위 글자 배치'),
          ('moonlitt', '오늘의 달 화면', '정보를 줄인 첫 화면 · 큰 그래픽과 작은 숫자'),
          ('guitarwiz', '코드(chord) 상세', '큰 글자 · 대비 · 색 없이 구분하는 표시'),
          ('grug', '오늘의 문장 카드', '단순한 카드에 개성(손글씨 · 색 테마) 넣기'),
          ('structured', '하루 타임라인', '세로 타임라인 · 색 구분 · 끌어서 옮기는 일정')]

MEASURE = lambda: T(['재는 곳', '원본', '내 화면'],
                    ['화면 좌우 여백', '', ''], ['제목 글자 크기 · 굵기', '', ''],
                    ['본문 글자 크기', '', ''], ['반복 행 · 카드 사이 간격', '', ''], ['버튼 높이 · 모서리', '', ''])

# 부품 레이어 이름 (naming_guide 6장 · 8장: 무엇인지로, 영어 소문자-하이픈)
COMP_EN = {'계좌 카드 행': 'list-item', '키패드 버튼': 'keypad-button', '상품 목록 행': 'list-item', '아래 고정 바': 'bottom-bar',
           '말풍선(내 것 · 상대 것)': 'chat-bubble', '필터 칩': 'chip', '옵션 행': 'list-item', '상품 카드': 'card',
           '가격 묶음': 'price', '장바구니 상품 행': 'list-item', '기간 탭': 'tab', '설정 행': 'list-item', '반복되는 부분': 'card'}

def copy_block(n, app, screen, learn, comp, first=False, page=None):
    name, _ = APPS[app]
    page_arg = page
    en = COMP_EN.get(comp, 'card')
    page = page or f'{n:02d} {name}-{screen}'
    rows = []
    if first:
        rows.append(['⓪', '새 파일 (처음 한 번)', '어디: Figma 홈(파일 목록 화면) ¶ 오른쪽 위 + 버튼(또는 Create) → Design → 새 파일이 열린다 ¶ 맨 위 가운데 파일 이름 Untitled 클릭 → UI 따라 만들기 → Enter ¶ 다음 회차부터는 이 파일에 페이지만 더한다 ¶ 파일 이름이 UI 따라 만들기면 성공 (3분)'])
    rows += [
      ['①', '원본 캡처 놓기', f'어디: 휴대폰 → 캔버스 ¶ 휴대폰에서 {name} 앱 ‘{screen}’ 화면 캡처 ¶ 앱이 없으면: 위 ‘강의·자료’ App Store 화면 사진을 PC에서 저장 ¶ 캡처를 PC로: 카카오톡 ‘나와의 채팅’으로 보내고 PC 카톡에서 저장 ¶ 잔액 · 이름 같은 내 정보는 만들 때 다른 값으로 바꿔 쓴다 ¶ ' + (f'왼쪽 위 Pages의 Page 1 더블클릭 → {page} → Enter' if first else f'레이어 패널 맨 위 Pages 옆 + → 페이지 이름 {page} → Enter') + ' ¶ 저장한 캡처 파일을 캔버스로 끌어 놓기 ¶ 캔버스에 캡처가 보이면 성공 (5분)'],
      ['①-2', '캡처 크기 · 잠그기', '어디: 오른쪽 Design 패널 · 레이어 패널 ¶ 캡처 선택 → K(Scale 도구) → 오른쪽 Scale 칸의 W(폭) 칸 → 390 → Enter → 높이도 같은 비율로 바뀐다 ¶ W 칸이 안 보이면: Shift 누른 채 캡처 모서리를 끌어 폭 390에 맞춘다 ¶ 왜: 폭을 390으로 줄이면 캡처 위에서 잰 숫자가 Figma에 쓸 값(px)과 같아진다 ¶ V(이동 도구)로 돌아오기 ¶ 레이어 패널 캡처 이름 더블클릭 → 원본 → Enter ¶ 같은 줄에 마우스를 올리면 오른쪽 끝에 보이는 자물쇠 아이콘 클릭(또는 Ctrl+Shift+L) ¶ 캡처를 끌어도 안 움직이면 성공 (3분)'],
      ['②', '값 재기', '어디: 캔버스 · 앱 기입표 ¶ R → 캡처 왼쪽 끝에서 첫 글자 시작까지 끌기 → 오른쪽 W 칸 숫자 = 좌우 여백 ¶ 같은 방법으로 카드 · 행 사이 빈 곳 = 간격, 버튼 위아래 = 버튼 높이 ¶ 글자: T → 캡처 옆에 같은 문장 입력 → Typography 칸 글자 크기를 바꿔 가며 캡처 글자 높이와 맞추기 ¶ 글꼴은 Noto Sans KR(원본 글꼴은 대부분 유료라 비슷한 무료 글꼴로) ¶ 잰 값을 기입표 「결과 기록」 원본 칸에 적고 잰 사각형은 Delete ¶ 원본 칸 5줄이 다 차면 성공 (10분)'],
      ['③', f'{comp} 부품', f'어디: 캔버스 › 캡처 아래 빈 곳 ¶ 화면에서 두 번 이상 나오는 것: {comp} ¶ 그 안의 글자(T) · 아이콘 자리(O로 원) · 사각형(R)을 만든다 ¶ 모두 Shift+클릭 → Shift+A ¶ 오른쪽 Auto layout 칸 방향 → 가로(→) 또는 세로(↓) ¶ Gap 칸 → ②에서 잰 간격 · Padding 칸 → 잰 안쪽 여백 ¶ 레이어 이름 더블클릭 → {en} → Ctrl+Alt+K(Create component) ¶ 레이어 패널에서 {en} 앞이 ◆이면 성공 (15분)'],
      ['④', '화면 조립', '어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ 레이어 패널 Frame 이름 더블클릭 → ' + f'{screen}-기본' + ' → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) ¶ Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ 위에서부터 덩어리 하나씩 만들어 넣는다(글자 · 사각형을 Shift+A로 묶은 Frame) ¶ 반복되는 곳은 왼쪽 Assets 탭(Alt+2)에서 ◆ ' + en + '을 끌어 파란 가로선이 보일 때 놓기 ¶ 색: 칠할 레이어 선택 → I(스포이트) → 캡처의 같은 색 위 클릭 ¶ 덩어리 순서가 캡처와 같으면 성공 (17분)'],
      ['⑤', '겹쳐 비교', f'어디: 캔버스 ¶ {screen}-기본 이름표를 끌어 캡처 위에 맞춰 놓기 ¶ 선택한 채 숫자 5 키 → 투명도 50%(0 키 = 100%로 돌아옴) ¶ 두 겹으로 보이는 곳을 고친다: 여백 → 간격 → 글자 크기 순서 ¶ 기입표 「결과 기록」 내 화면 칸을 채운다 ¶ 글자 · 버튼 위치가 4px 안으로 겹치면 성공 (7분)'],
    ]
    if comp == '키패드 버튼':
        rows = rows[:3] + KEYPAD_ROWS(screen) + rows[5:]
    struct = None
    if comp == '상품 목록 행':   # 11/30 밤 점검: 공통 ③(한 방향으로만 묶기)대로 하면 사진과 글자 3줄이 한 줄로 쌓인다
        rows = rows[:3] + LISTROW_ROWS(screen) + rows[5:]
        struct = '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            [f'{screen}-기본', 'Vertical ↓', '390', '844', 'header · content · tab-bar'],
            ['content (화면 가운데)', 'Vertical ↓ · Gap 0', 'Fill', 'Fill', 'list-item 4개'],
            ['list-item (부품)', 'Horizontal → · 위쪽 정렬', 'Fill', 'Hug', 'leading(사진 사각형) · 글자 묶음 content'],
            ['글자 묶음 content', 'Vertical ↓', 'Fill', 'Hug', 'title · description · price 글자'])
    if comp == '말풍선(내 것 · 상대 것)':   # 12/5 밤 점검: 공통 ③ · ④대로 하면 내 말풍선이 오른쪽에 붙지 않고 입력창이 아래에 붙지 않는다
        rows = rows[:3] + CHAT_ROWS(screen) + [rows[5]]
        rows = [[r[0], r[1], r[2].replace('(10분)', '(9분)')] if r[0] == '②' else r for r in rows]
        rows = [[r[0], r[1], r[2].replace('(7분)', '(5분)')] if r[0] == '⑤' else r for r in rows]
        struct = '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            [f'{screen}-기본', 'Vertical ↓ · Gap 0', '390', '844', 'header · content · input-bar'],
            ['header', 'Horizontal →', 'Fill', 'Hug', '상대 이름 글자'],
            ['content', 'Vertical ↓ · Gap 잰 값', 'Fill', 'Fill', 'message-row 4~6줄'],
            ['message-row', 'Horizontal → · 왼쪽(상대) 또는 오른쪽(내 것) 정렬', 'Fill', 'Hug', 'chat-bubble 하나'],
            ['chat-bubble (부품)', 'Horizontal → · Padding 잰 값', 'Hug', 'Hug', 'message 글자'],
            ['input-bar', 'Horizontal → · 가운데 정렬', 'Fill', 'Hug', 'icon · text-field(W Fill)'])
    if comp == '아래 고정 바':   # 12/2 밤 점검: 공통 ③ · ④(세로로만 쌓기)대로 하면 바가 화면 아래에 붙지 않고, 버튼이 오른쪽 끝에 가지 않는다
        rows = rows[:3] + BOTTOMBAR_ROWS(screen) + rows[5:]
        struct = '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            [f'{screen}-기본', 'Vertical ↓ · Gap 0', '390', '844', 'product-image · content · bottom-bar'],
            ['product-image (사각형)', '–', 'Fill', '캡처에서 잰 사진 높이', '사진 자리'],
            ['content', 'Vertical ↓', 'Fill', 'Fill', '판매자 · 제목 · 설명 글자'],
            ['bottom-bar (부품)', 'Horizontal → · 가운데 정렬', 'Fill', 'Hug', 'icon · price(W Fill) · button'])
    if not first and n >= 3 and page_arg is None:
        rows = [['⓪', '파일 확인 (없을 때만)', '어디: Figma 홈(파일 목록 화면) ¶ 파일 UI 따라 만들기가 있으면 열고 ①로 ¶ 없으면: 오른쪽 위 + 버튼(또는 Create) → Design → 맨 위 가운데 파일 이름 Untitled 클릭 → UI 따라 만들기 → Enter (2분)']] + rows
    steps = [
        f'오늘 할 일: {name} ‘{screen}’ 화면을 똑같이 만든다 → 캡처 위에 50%로 겹쳐 본다 → 원본과 내 화면의 여백 · 간격 · 글자 크기를 비교한다.\n왜: 익히는 것 — {learn}. 연습용이라 포트폴리오에는 넣지 않는다.',
        ('새로 만드는 것: 파일 ‘UI 따라 만들기’, ' if first else '이미 있는 것: 파일 ‘UI 따라 만들기’(11/27에 만듦) · 새로 만드는 것: ') + f'페이지 {page}, 부품 {en}, 화면 Frame {screen}-기본' + (', 사진 자리 사각형 product-image' if comp == '아래 고정 바' else '')
        + (', 줄 Frame message-row, 입력창 input-bar' if comp == '말풍선(내 것 · 상대 것)' else ''),
        '그림:copy_canvas',
    ] + ([struct] if struct else []) + (['쓰지 않는 것: 실제 대화 내용 · 상대 이름 · 상품 사진. 말은 지어낸 말로 바꿔 만든다.', '그림:chat_layers'] if comp == '말풍선(내 것 · 상대 것)' else []) + [
        '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'], *rows),
        '결과 기록\n' + MEASURE(),
        '막히면: 그 기능 이름만 유튜브에서 찾아 5~10분 영상 하나만 본다(예: “Figma auto layout 가로 스크롤”). 강의를 처음부터 다시 듣지 않는다.',
    ]
    b = B('22:00-23:00', '훈련', f'UI 따라 만들기 {n} · {name} {screen}', ['app_' + app], steps,
          out=f'{name} {screen} 따라 만든 화면, 재기 표', chk='겹쳐 봤을 때 여백 · 간격 · 글자 크기가 원본과 같은가. 다른 곳이 남았다면 왜 다른지 한 줄.')
    b.why = '잘 만든 실제 화면을 같은 값으로 다시 만들면 Figma 조작이 손에 붙고, 간격 · 글자 위계 같은 규칙이 몸에 들어온다. 연습용이며 포트폴리오에는 넣지 않는다.'
    return b

# 11/30 밤 점검: 당근 목록 행은 사진(왼쪽) + 글자 3줄(오른쪽 세로)이라 두 단계로 묶는다
def LISTROW_ROWS(screen):
    return [
      ['③-1', '글자 3줄 묶음', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ T → 빈 곳 클릭 → 캡처 첫 상품 제목 입력 → Esc ¶ 같은 방법으로 글자 2개 더: 동네 · 올린 시간, 가격 ¶ 글자 크기: Typography 칸 → ②에서 맞춘 제목 · 본문 크기, 가격은 Bold ¶ 레이어 이름 더블클릭: 제목 → title · 동네 · 시간 → description · 가격 → price ¶ 세 글자 Shift+클릭 → Shift+A → Auto layout 칸 방향 → Vertical(↓) · Gap 칸 → 캡처에서 잰 줄 사이 ¶ 감싼 Frame 이름 더블클릭 → content → Enter ¶ 제목 · 동네 · 가격이 위에서부터 세로로 보이면 성공 (7분)'],
      ['③-2', 'list-item 부품', '어디: 캔버스 › ③-1 왼쪽 ¶ R → 빈 곳 끌기 → W · H 칸 → 캡처 사진 한 변을 R로 잰 값 · Corner radius 칸 → 잰 모서리 ¶ 사각형 이름 더블클릭 → leading → Enter ¶ leading과 content Shift+클릭 → Shift+A → 방향 → Horizontal(→) · Gap 칸 → 사진 ↔ 글자 사이 잰 값 ¶ 정렬 상자(점 9개) 왼쪽 위 점 → 글자가 사진 위쪽에 맞춰진다 ¶ Padding 칸 위아래 → 캡처 행 위아래 여백 · W 칸 → 390 ¶ content 선택 → W 칸 ▾ → Fill container ¶ 감싼 Frame 이름 더블클릭 → list-item → Ctrl+Alt+K(Create component) ¶ 왼쪽에 사진 사각형, 오른쪽에 글자 3줄 · 레이어 패널 list-item 앞이 ◆이면 성공 (8분)'],
      ['④-1', '화면 Frame · header', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ Frame 이름 더블클릭 → {screen}-기본 → Enter → Shift+A → 방향 ↓(Vertical) · Gap 0 ¶ 맨 위 줄: T → 캡처 왼쪽 위 동네 이름 입력 → Esc → Shift+A → 감싼 Frame 이름 더블클릭 → header → W 칸 ▾ Fill container · Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ header를 Frame 안 맨 위로 끌어 파란 가로선에서 놓기 (5분)'],
      ['④-2', 'content · tab-bar', '어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ Assets에서 ◆ list-item을 header 아래 빈 곳에 4번 끌어 놓기 ¶ 4개 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 0 → 감싼 Frame 이름 더블클릭 → content ¶ content를 {screen}-기본 안 header 아래 파란 선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container ¶ 왜: 가운데 content가 남는 높이를 다 차지해서 탭이 화면 맨 아래에 붙는다 ¶ 안의 list-item 4개 선택 → W 칸 ▾ → Fill container ¶ 아래 탭: T로 캡처 아래 탭 글자 5개 → 5개 Shift+클릭 → Shift+A → 방향 Horizontal(→) → 감싼 Frame 이름 더블클릭 → tab-bar → W Fill · Gap 칸 ▾ → Auto ¶ tab-bar를 content 아래 파란 선에서 놓기 ¶ 행 사이 얇은 구분선 · 글쓰기 떠 있는 버튼은 오늘 만들지 않는다 ¶ 위 동네 이름 → 상품 4줄 → 맨 아래 탭 5개 순서로 보이면 성공 (12분)'.format(screen=screen)],
    ]

# 12/2 밤 점검: 당근 상품 상세 = 위 큰 사진 · 가운데 글자 · 맨 아래 고정 바(하트 · 가격 · 채팅하기)
def BOTTOMBAR_ROWS(screen):
    return [
      ['③-1', '채팅하기 버튼', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ T → 빈 곳 클릭 → 채팅하기 입력 → Esc ¶ 글자 선택한 채 Shift+A → 글자를 감싼 Frame이 생긴다 ¶ 감싼 Frame 이름 더블클릭 → button → Enter ¶ Fill 칸 + → I(스포이트) → 캡처 버튼 바탕색 클릭 ¶ 글자 레이어 선택 → Fill 칸 → I → 캡처 버튼 글자색 클릭 ¶ button 선택 → Padding 칸 → 캡처에서 잰 버튼 안쪽 여백 · Corner radius 칸 → 잰 모서리 ¶ 색이 칠해진 채팅하기 버튼이 보이면 성공 (5분)'],
      ['③-2', 'bottom-bar 부품', '어디: 캔버스 › ③-1 버튼 왼쪽 ¶ O → Shift 누른 채 끌어 원 → W · H 칸 → 24 → 레이어 이름 더블클릭 → icon (하트 자리) ¶ T → 원과 버튼 사이 빈 곳 클릭 → 캡처의 가격 입력 → Esc → Typography 칸 굵기 → Bold → 레이어 이름 → price ¶ 왼쪽부터 원 · 가격 · 버튼 순서로 놓였는지 본다(Auto layout은 놓인 순서대로 묶는다) ¶ 셋 Shift+클릭 → Shift+A → Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → 잰 간격 ¶ 정렬 상자(점 9개) 가운데 점 → 세 개가 세로 가운데로 맞춰진다 ¶ Padding 칸 → 캡처 바의 위아래 · 좌우 여백 · W 칸 → 390 ¶ price 선택 → W 칸 ▾ → Fill container ¶ 왜: price가 남는 폭을 다 차지해서 버튼이 오른쪽 끝에 붙는다 ¶ 감싼 Frame 이름 더블클릭 → bottom-bar → Ctrl+Alt+K(Create component) ¶ 왼쪽에 하트 자리 · 가격, 오른쪽 끝에 버튼 · 레이어 패널 bottom-bar 앞이 ◆이면 성공 (10분)'],
      ['④-1', '화면 Frame · 사진 자리', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ Frame 이름 더블클릭 → {screen}-기본 → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 0 · Padding 칸 0 ¶ R → Frame 안 맨 위를 끌어 사각형 → W 칸 ▾ → Fill container · H 칸 → 캡처에서 R로 잰 사진 높이 ¶ 사각형 이름 더블클릭 → product-image → Enter ¶ 사진 위 ← · 홈 아이콘은 오늘 만들지 않는다 ¶ 화면 맨 위에 폭 가득 회색 사진 자리가 보이면 성공 (7분)'],
      ['④-2', 'content · bottom-bar 넣기', f'어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ T로 캡처 사진 아래 글자를 위에서부터: 판매자 이름 · 동네 → 상품 제목(Bold) → 카테고리 · 올린 시간 → 설명 2줄 ¶ 글자 모두 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 잰 줄 사이 · Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ 감싼 Frame 이름 더블클릭 → content ¶ content를 {screen}-기본 안 product-image 아래 파란 가로선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container ¶ 왜: content가 남는 높이를 다 차지해서 bottom-bar가 화면 맨 아래에 붙는다 ¶ Assets에서 ◆ bottom-bar를 content 아래 파란 가로선에서 놓기 → W 칸 ▾ → Fill container ¶ 잘못 들어갔으면 레이어 패널에서 bottom-bar를 {screen}-기본 안 맨 아래로 끌기 ¶ 위에서부터 사진 → 글자 → 맨 아래 가격 · 채팅하기 바 순서면 성공 (10분)'],
    ]

# 12/5 밤 점검: 당근 채팅방 = 맨 위 이름 줄 · 가운데 대화(상대 왼쪽 · 내 것 오른쪽) · 맨 아래 입력창
def CHAT_ROWS(screen):
    return [
      ['③-1', 'chat-bubble 부품', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ T → 빈 곳 클릭 → 캡처의 상대 말 한 줄을 지어낸 말로 입력 → Esc ¶ Typography 칸 글자 크기 → ②에서 맞춘 본문 크기 ¶ 레이어 이름 더블클릭 → message → Enter ¶ 글자 선택한 채 Shift+A → 글자를 감싼 Frame이 생긴다 ¶ Padding 칸 → 캡처 말풍선 안쪽 여백 · Corner radius 칸 → 잰 모서리 ¶ Fill 칸 + → I(스포이트) → 캡처의 상대 말풍선 바탕 클릭 ¶ 감싼 Frame 이름 더블클릭 → chat-bubble → Ctrl+Alt+K(Create component) ¶ 두 줄 넘는 긴 말은 오늘 넣지 않는다 ¶ 글자 둘레에 색 말풍선 · 레이어 패널 chat-bubble 앞이 ◆이면 성공 (6분)'],
      ['③-2', 'message-row (상대 · 내 것)', '어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ Assets에서 ◆ chat-bubble을 빈 곳에 끌어 놓기 ¶ 놓은 말풍선 선택한 채 Shift+A → 감싼 Frame 이름 더블클릭 → message-row ¶ Auto layout 칸 방향 → Horizontal(→) · W 칸 → 390 ¶ 정렬 상자(점 9개) 왼쪽 가운데 점 → 말풍선이 줄 왼쪽에 붙는다(상대 말) ¶ message-row 선택 → Ctrl+D → 복제한 줄의 정렬 상자 오른쪽 가운데 점 → 말풍선이 오른쪽에 붙는다(내 말) ¶ 오른쪽 줄 말풍선 선택 → Fill 칸 → I → 캡처의 내 말풍선 색 클릭 ¶ 그 안 글자를 더블클릭 → 내 말로 바꾸고 글자 Fill도 I로 캡처 글자색 ¶ 왜: 부품은 하나로 두고 색 · 글자만 바꾼다. 왼쪽 · 오른쪽은 감싼 줄의 정렬로 정한다 ¶ 왼쪽 회색 말풍선 줄 · 오른쪽 색 말풍선 줄이 보이면 성공 (7분)'],
      ['④-1', '화면 Frame · header', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ Frame 이름 더블클릭 → {screen}-기본 → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 0 · Padding 칸 0 ¶ T → 빈 곳 클릭 → 지어낸 상대 이름 → Esc → Shift+A → 감싼 Frame 이름 더블클릭 → header ¶ header Padding 칸 → 캡처 이름 줄에서 잰 여백 ¶ header를 {screen}-기본 안 맨 위로 끌어 파란 가로선에서 놓기 → W 칸 ▾ → Fill container ¶ 상품 정보 줄 · ⋮ 메뉴는 오늘 만들지 않는다 ¶ 화면 맨 위에 이름 줄이 보이면 성공 (4분)'],
      ['④-2', 'content (대화)', f'어디: 캔버스 · 레이어 패널 ¶ ③-2의 message-row 두 줄을 Ctrl+D로 늘려 캡처 순서대로 4~6줄(상대 · 내 것) ¶ 줄마다 말풍선 글자를 더블클릭 → 지어낸 말로 ¶ 줄 모두 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 캡처의 말풍선 사이 간격 · Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ 감싼 Frame 이름 더블클릭 → content ¶ content를 {screen}-기본 안 header 아래 파란 가로선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container ¶ 안의 message-row 모두 Shift+클릭 → W 칸 ▾ → Fill container ¶ 왜: 줄이 화면 폭을 다 차지해야 오른쪽 정렬한 내 말이 화면 오른쪽 끝에 붙는다 ¶ 상대 말은 왼쪽 · 내 말은 오른쪽에 보이면 성공 (9분)'],
      ['④-3', 'input-bar (입력창)', f'어디: 캔버스 › 채팅방-기본 Frame 아래 빈 곳 ¶ O → Shift 누른 채 끌어 원 → W · H 칸 24 → 레이어 이름 더블클릭 → icon (+ 자리) ¶ T → 원 오른쪽 옆 빈 곳 클릭 → 메시지 보내기 → Esc → Fill 칸 → I로 캡처 안내 글자 색 ¶ 글자 선택한 채 Shift+A → 감싼 Frame 이름 더블클릭 → text-field → Padding · Corner radius 칸 → 캡처 입력칸에서 잰 값 · Fill 칸 + → I로 입력칸 바탕 ¶ 원 · text-field Shift+클릭 → Shift+A → 방향 Horizontal(→) · Gap 칸 → 잰 간격 · 정렬 상자 가운데 점 ¶ 감싼 Frame 이름 더블클릭 → input-bar ¶ text-field 선택 → W 칸 ▾ → Fill container ¶ 왜: 입력칸이 남는 폭을 다 차지해 바가 화면 폭에 맞는다 ¶ input-bar를 content 아래 파란 가로선에서 놓기 → W 칸 ▾ → Fill container · Padding 칸 → 캡처 바의 여백 ¶ 잘못 들어갔으면 레이어 패널에서 input-bar를 {screen}-기본 안 맨 아래로 끌기 ¶ 위 이름 줄 → 가운데 대화 → 맨 아래 입력창 순서면 성공 (9분)'],
    ]

# 11/28 밤 점검: 키패드는 3×4 판이라 공통 ③ · ④(세로로만 쌓기)를 그대로 따르면 숫자 12개가 한 줄로 쌓인다 → 이 회차만 바꾼다
def KEYPAD_ROWS(screen):
    return [
      ['③-1', 'keypad-button 부품', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ T → 빈 곳 클릭 → 1 입력 → Esc ¶ 오른쪽 Typography 칸 글자 크기 → ②에서 맞춘 숫자 크기 ¶ 글자 선택한 채 Shift+A → 글자를 감싼 Frame이 생긴다 ¶ 오른쪽 Auto layout 칸 정렬 상자(점 9개) 가운데 점 → 숫자가 가운데 ¶ H 칸 → 캡처에서 R로 잰 키 한 칸 높이 ¶ 캡처의 키에 바탕색이 있으면: Fill 칸 + → I(스포이트) → 캡처 키 바탕 클릭 ¶ 레이어 이름 더블클릭 → keypad-button → Enter → Ctrl+Alt+K(Create component) ¶ 레이어 패널에서 keypad-button 앞이 ◆이면 성공 (8분)'],
      ['③-2', '키패드 3×4', '어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ Assets에서 ◆ keypad-button을 캔버스 빈 곳에 3번 끌어 놓기 ¶ 3개 Shift+클릭 → Shift+A → Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → 0 ¶ 감싼 Frame 이름 더블클릭 → keypad-row → Enter ¶ 안의 3개 Shift+클릭 → W 칸 ▾ → Fill container ¶ keypad-row 선택 → Shift+A → 한 번 더 감싼 Frame 이름 더블클릭 → keypad → Enter → Auto layout 칸 방향 → Vertical(↓) · Gap 칸 → 0 ¶ 레이어 패널에서 keypad-row 클릭 → W 칸 ▾ → Fill container → Ctrl+D 세 번 → keypad 안에 4줄 ¶ 숫자 글자를 글자가 선택될 때까지 더블클릭(인스턴스 안이라 2~3번) → 1 2 3 · 4 5 6 · 7 8 9 · 캡처의 맨 아랫줄로 바꾼다 ¶ 그림:keypad_layers ¶ 3칸씩 4줄 숫자판이 보이면 성공 (9분)'],
      ['④', '화면 조립', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ 레이어 패널 Frame 이름 더블클릭 → {screen}-기본 → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) ¶ 위쪽 덩어리(받는 사람 · 금액 글자)를 T로 만들고 Shift+A로 묶어 화면 안에 넣는다 → 그 덩어리 Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ 그 덩어리 H 칸 ▾ → Fill container ¶ 왜: 가운데 덩어리가 남는 높이를 다 차지해서 키패드와 버튼이 화면 아래에 붙는다 ¶ ③-2 keypad를 끌어 위 덩어리 아래 파란 가로선에서 놓기 → W 칸 ▾ → Fill container ¶ 버튼: T → 캡처 버튼 글자 → Shift+A → W Fill · H 칸 잰 높이 · Fill 칸 + → I로 캡처 버튼 색 · Corner radius 잰 값 → 캡처와 같은 자리(키패드 위 또는 아래)로 끌기 ¶ 위에서부터 덩어리 순서가 캡처와 같고 키패드가 화면 아래쪽에 있으면 성공 (15분)'],
    ]

def rule_block(n, app, new_screen, part):

    name, _ = APPS[app]
    if part == 1:
        steps = [f'{name} 화면 3~4장에서 반복되는 규칙(간격 · 글자 · 색 · 버튼)을 찾아 1장으로 정리한다. 다음 회차에 이 규칙만 보고 원본에 없는 ‘{new_screen}’ 화면을 만든다.',
                 '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
                   ['①', '캡처 4장', f'어디: 캔버스 ¶ {name} 앱 화면 4장 캡처(홈 · 목록 · 상세 · 완료 같은 서로 다른 화면) ¶ 페이지 {n:02d} {name}-규칙에 나란히 놓기 ¶ 4장이 한 줄로 보이면 성공 (5분)'],
                   ['②', '규칙 재기', '어디: 캔버스 ¶ 4장 모두에서 좌우 여백 · 행 간격 · 제목/본문 글자 크기 · 주 버튼 모양을 잰다 ¶ 4장에서 같은 값이 나오면 규칙, 다르면 왜 다른지 적는다 (30분)'],
                   ['③', '규칙 1장', '어디: 캔버스 ¶ 새 Frame ‘규칙’에 아래 표 내용을 글자로 옮긴다 ¶ 다음 회차에 이 Frame만 보고 만들 수 있으면 성공 (25분)']),
                 '찾은 규칙\n' + T(['종류', '규칙', '근거(몇 장 중 몇 장)'],
                   ['여백 · 간격', '', ''], ['글자 크기 · 굵기', '', ''], ['색(강조 · 바탕 · 회색)', '', ''], ['버튼 · 모서리', '', ''])]
        title = f'규칙 찾기 {n} · {name} 규칙 정리'
        out = f'{name} 규칙 1장'
    else:
        steps = [f'지난 회차의 {name} 규칙 1장만 보고 원본 앱에 없는 ‘{new_screen}’ 화면을 만든다. 원본 앱 화면은 보지 않는다.',
                 '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
                   ['①', '화면 내용 정하기', f'어디: 캔버스 ¶ ‘{new_screen}’에 들어갈 정보를 위에서 아래 순서로 5~7줄 적는다 ¶ 가장 중요한 정보 하나에 별표 (10분)'],
                   ['②', '화면 만들기', '어디: 캔버스 ¶ 390×844 Frame → 규칙 1장의 여백 · 간격 · 글자 · 버튼 값만 쓴다 ¶ 규칙에 없는 것이 필요하면 새로 정하고 규칙 1장에 추가한다 (35분)'],
                   ['③', '원본 옆에 놓고 보기', f'어디: 캔버스 ¶ 지난 회차 캡처 4장 옆에 놓는다 ¶ 같은 앱 화면처럼 보이면 성공, 튀는 곳이 있으면 1곳 고친다 (15분)']),
                 '확인\n' + T(['볼 것', '결과'], ['규칙에 없는 값을 쓴 곳', ''], ['같은 앱처럼 안 보이는 곳', ''], ['규칙 1장에 추가한 것', ''])]
        title = f'규칙 찾기 {n} · {name} 새 화면 ‘{new_screen}’'
        out = f'{new_screen} 화면, 보완한 규칙 1장'
    b = B('22:00-23:00', '훈련', title, ['app_' + app], steps, out=out,
          chk='원본에 없는 화면인데도 같은 앱 화면처럼 보이는가. 그렇게 보이는 이유를 규칙 이름으로 말할 수 있는가.')
    b.why = '규칙을 뽑아 새 화면에 적용할 수 있어야 남의 화면을 베끼는 단계를 넘어 내 화면을 만든다. 디자인 시스템 실무와 같은 생각 순서다.'
    return b

def ada_block(n, app, screen, learn):
    b = copy_block(n, app, screen, learn, '반복되는 부분', page=f'수상 {n:02d} {APPS[app][0]}-{screen}')
    name = APPS[app][0]
    b.title = f'수상작 따라 만들기 {n} · {name} {screen}'
    b.steps = (b.steps[0] + f' ({ADA[app]}.) 이 앱은 해외 앱이라 휴대폰에 없으면 App Store 화면 사진으로 한다.',) + tuple(b.steps[1:])
    b.why = '수상작은 국내 앱에 적은 시각 표현 · 움직임 · 접근성을 보여 준다. 무엇이 화면을 ‘완성도 있게’ 만드는지 값으로 확인한다.'
    return b

def redesign_block(n, cyc, part):
    if part == 1:
        steps = ['자주 쓰는 앱에서 불편했던 화면 1개를 고르고, 무엇이 왜 불편한지 근거와 함께 적는다. (이번 묶음 3회 중 1회)',
                 '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
                   ['①', '화면 고르기', '어디: 휴대폰 ¶ 최근 1주 안에 실제로 막히거나 헤맨 화면 1개를 캡처 ¶ 후보가 없으면 가족 · 친구 1명에게 “최근 앱 쓰다 짜증 났던 순간”을 묻는다 (10분)'],
                   ['②', '문제 적기', '어디: 캔버스 ¶ 캡처 옆에: 누가 · 무엇을 하려다 · 어디서 막혔나 ¶ 막힌 이유를 NN/g 10가지 원칙 중 하나로 이름 붙인다 (25분)'],
                   ['③', '바꿀 목표 1줄', '어디: 캔버스 ¶ “○○하는 사람이 △△를 □초 안에 끝낸다”처럼 잴 수 있는 목표 1줄 ¶ 목표가 숫자로 끝나면 성공 (25분)']),
                 '문제 정리\n' + T(['칸', '내용'], ['누가 · 무엇을 하려다', ''], ['막힌 곳 · 이유(원칙 이름)', ''], ['바꿀 목표(숫자로)', ''])]
        title, out = f'다시 설계하기 {cyc}-1 · 불편한 화면 고르기', '고른 화면, 문제 정리, 목표 1줄'
    elif part == 2:
        steps = ['지난 회차에 고른 화면을 내 방식으로 다시 설계한다. 2안을 만들어 비교한다.',
                 '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
                   ['①', '두 방향', '어디: 캔버스 ¶ 같은 문제를 푸는 서로 다른 방향 2개를 한 줄씩(예: 단계를 줄인다 / 순서를 바꾼다) (10분)'],
                   ['②', 'A안 · B안', '어디: 캔버스 ¶ 390×844 Frame 2개 ¶ 원래 앱의 글자 · 색 규칙은 지키고 구조만 바꾼다 (40분)'],
                   ['③', '고르기', '어디: 캔버스 ¶ 목표 1줄 기준으로 A · B 중 하나를 고르고 이유 1줄 (10분)'])]
        title, out = f'다시 설계하기 {cyc}-2 · A안 · B안', 'A안 · B안, 고른 이유'
    else:
        steps = ['고른 안을 한 사람에게 직접 해 보게 하고, 원래 화면과 비교해 결과를 1장으로 정리한다.',
                 '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
                   ['①', '해 보게 하기', '어디: 휴대폰(Figma 발표 링크) ¶ 가족 · 친구 1명에게 원래 화면과 내 화면에서 같은 일을 시키고 걸린 시간 · 멈춘 곳을 적는다 (25분)'],
                   ['②', '1장 정리', '어디: 캔버스 ¶ 문제 → 바꾼 것 → 결과(시간 · 멈춘 곳) → 남은 한계 4줄 ¶ 남이 이 1장만 보고 왜 바꿨는지 알면 성공 (35분)']),
                 '비교\n' + T(['볼 것', '원래 화면', '내 화면'], ['걸린 시간', '', ''], ['멈춘 곳', '', ''])]
        title, out = f'다시 설계하기 {cyc}-3 · 해 보게 하고 1장 정리', '비교 결과, 정리 1장(포트폴리오 후보)'
    b = B('22:00-23:00', '훈련', title, ['nng_heur'] if part == 1 else [], steps, out=out,
          chk='바꾼 이유가 “예뻐서”가 아니라 문제와 목표로 설명되는가.')
    b.why = '불편한 화면을 근거로 고치고 결과를 재는 연습은 면접의 “이 앱을 개선한다면?” 질문과 신입 과제 전형에 그대로 쓰인다. 이 단계의 1장 정리는 포트폴리오 부록 후보가 된다.'
    return b

# ---------- 일요일 앱 뜯어보기 ----------
TEAR = [('toss', '송금'), ('daangn', '판매글 쓰기'), ('baemin', '장바구니 담기'), ('29cm', '좋아요(찜)'),
        ('coupang', '주문 배송 조회'), ('toss', '만보기'), ('daangn', '동네 인증'), ('baemin', '배달 현황(라이더 위치)'),
        (None, '카카오톡 선물하기'), (None, '네이버 지도 길찾기'), ('toss', '주식 주문'), ('daangn', '채팅'),
        ('baemin', '리뷰 쓰기'), ('29cm', '검색'), ('coupang', '장바구니'), ('structured', '일정 끌어서 옮기기'),
        ('moonlitt', '달 위치 찾기(나침반)'), ('tide', '차트 종류 바꾸기'), ('guitarwiz', '색 없이 구분하는 표시')]

def tear_block(n, app, feat):
    name = APPS[app][0] if app else ''
    label = f'{name} {feat}'.strip()
    steps = [f'오늘 할 일: {label} 기능을 처음부터 끝까지 직접 써 보고 화면마다 캡처한다 → 5가지 질문에 답한다 → 답마다 캡처 화면 근거가 있는지 · 근거 없는 답은 추측인지 나눠 본다.\n'
             '왜: 면접의 “좋아하는 앱 기능을 분석해 보세요”에 문제 → 해결 → 지표 순서로 바로 답할 거리를 매주 하나씩 쌓는다. CASE01에서 내 해결안을 설명할 때도 같은 순서를 쓴다.',
             '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
               ['①', '직접 써 보기', f'어디: 휴대폰 ¶ {label} 기능을 처음 화면부터 끝 화면까지 한 번 써 본다 ¶ 돈 · 개인정보가 오가는 기능은 마지막 확인 화면까지만 가고 멈춘다(끝까지 하지 않아도 된다) ¶ 화면이 바뀔 때마다 캡처 · 앱이 없으면 위 ‘강의·자료’ App Store 화면 사진 (10분)'],
               ['②', '5가지 질문', '어디: 앱 기입표 「뜯어보기」 ¶ 질문마다 한 줄 답 + 근거 캡처 번호(예: 캡처 3) ¶ 화면에서 본 근거가 없는 답은 앞에 “추측:” (15분)'],
               ['③', '근거 확인', '어디: 앱 기입표 「뜯어보기」 ¶ 다섯 답을 다시 읽고 근거 캡처가 없는데 “추측:”도 없는 답을 찾아 고친다 ¶ 다섯 줄이 모두 근거 번호나 “추측:”으로 끝나면 성공 (5분)']),
             '답 예 (지어낸 예시): 무엇으로 성공을 쟀을까 → 추측: 이 기능을 시작한 사람 중 끝까지 마친 비율 · 걸린 시간 (근거 캡처 2: 한 화면에 할 일이 하나뿐이다)',
             '뜯어보기\n' + T(['질문', '내 답'], ['어떤 문제를 풀려고 만들었을까', ''], ['누구를 위한 것인가', ''],
                             ['다른 방법은 무엇이 있었을까', ''], ['무엇을 포기했을까', ''], ['무엇으로 성공을 쟀을까', ''])]
    b = B('15:10-15:40', '분석', f'앱 뜯어보기 {n} · {label}', ['app_' + app] if app else [], steps,
          out='뜯어보기 5문답(앱 기입표)', chk='답마다 화면에서 본 근거가 있는가, 추측은 추측이라고 적었는가.')
    b.why = '큰 회사 면접은 “좋아하는 앱의 기능을 분석해 보세요”처럼 문제 → 해결 → 지표로 생각하는지 본다. 매주 30분씩 쌓으면 바로 답할 거리가 된다.'
    return b

# ---------- 월 1회 3시간 과제 ----------
TASKS = [('2026-12-19', '동네 도서관 좌석 예약: 처음 온 사람이 빈 좌석을 2분 안에 예약한다'),
         ('2027-01-16', '모임 회비 나눠 내기: 5명이 각자 낼 돈을 확인하고 한 번에 보낸다'),
         ('2027-02-20', '부모님 약 먹을 시간 알림: 놓친 약을 가족이 알 수 있게 한다'),
         ('2027-03-20', '중고 거래 사기 의심 알리기: 거래 전에 위험 신호를 알아챈다')]

def task_block(n, prob):
    steps = [f'과제: {prob}. 3시간 안에 문제 정의부터 주요 화면까지 끝낸다. 시간 제한 과제 전형 연습이다.',
             '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
               ['①', '문제 · 가정', '어디: 메모장 ¶ 누가 · 언제 · 왜 이 일을 하나, 확인 안 된 가정 3개 (20분)'],
               ['②', '사용자 · 시나리오', '어디: 메모장 ¶ 주 사용자 1명과 성공 시나리오 1개, 실패 상황 2개 (30분)'],
               ['③', '흐름 · 와이어', '어디: 캔버스 ¶ 화면 흐름 1줄 → 회색 와이어 3~5장 (40분)'],
               ['④', '주요 화면 2~3장', '어디: 캔버스 ¶ 가장 중요한 화면만 완성도 있게 ¶ 오류 · 빈 상태 1장 포함 (70분)'],
               ['⑤', '정리 1장', '어디: 캔버스 ¶ 문제 → 결정 3개와 이유 → 화면 → 다음에 확인할 것 ¶ 3시간 안에 끝나면 성공 (20분)'])]
    b = B('15:10-18:10', '제작', f'3시간 디자인 과제 {n}', [], steps, out='과제 정리 1장, 주요 화면',
          chk='결정마다 이유가 있는가, 3시간을 넘기지 않았는가(넘겼다면 어디서).')
    b.why = '큰 회사 채용에는 짧은 시간 안에 문제를 정의하고 화면까지 내는 과제 전형이 있다. 시간을 재고 해 봐야 실전에서 시간 배분을 할 수 있다.'
    return b

def _evening_dates():
    d, out = dt.date(2026, 11, 27), []
    while d <= dt.date(2027, 4, 16):
        if d.weekday() in (0, 2, 4): out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out

def _sundays():
    d, out = dt.date(2026, 12, 6), []
    while d <= dt.date(2027, 4, 11):
        out.append(d.isoformat()); d += dt.timedelta(days=7)
    return out

def evening_plan():
    dates = _evening_dates(); plan = {}; i = 0
    for n, (app, scr, learn, comp) in enumerate(S1, 1):
        plan[dates[i]] = copy_block(n, app, scr, learn, comp, first=(n == 1)); i += 1
    n = 1
    while dates[i] <= '2027-01-29':
        app, new = S2_APPS[((n - 1) // 2) % len(S2_APPS)]
        plan[dates[i]] = rule_block(n, app, new, 1 if n % 2 else 2); i += 1; n += 1
    for k, (app, scr, learn) in enumerate(S3_ADA, 1):
        plan[dates[i]] = ada_block(k, app, scr, learn); i += 1
    cyc, part = 1, 1
    while i < len(dates):
        plan[dates[i]] = redesign_block(i, cyc, part); i += 1
        part += 1
        if part == 4: cyc, part = cyc + 1, 1
    return plan

def _find(weeks, date, t):
    for w in weeks:
        for d in w.days:
            if d.date == date:
                for b in d.blocks:
                    if b.t[:5] == t: return d, b
    raise KeyError((date, t))

def _day(weeks, date):
    for w in weeks:
        for d in w.days:
            if d.date == date: return d
    raise KeyError(date)

def _clone(weeks, date, t, new_t, note=True):
    _, b = _find(weeks, date, t)
    c = copy.deepcopy(b); c.t = new_t
    c.steps = tuple(c.steps)
    if note:
        c.steps = (c.steps[0], NAME_NOTE) + tuple(c.steps[1:]) if c.steps else (NAME_NOTE,)
    c.note = (f'원래 {date[5:].replace("-", "/")} 블록이다. 11/23 일정 조정으로 옮겼다.' + (' ' + c.note if c.note else '')).strip()
    return c

def _extra(b):
    b.extra = True
    return b

def apply(weeks):
    # --- 이번 주 재배치 ---
    tue = _day(weeks, '2026-11-24'); wed = _day(weeks, '2026-11-25')
    sat = _day(weeks, '2026-11-28'); sun = _day(weeks, '2026-11-29'); fri = _day(weeks, '2026-11-27')
    old_tue = {b.t[:5]: b for b in tue.blocks}
    old_wed = {b.t[:5]: b for b in wed.blocks}
    # 화: 밀린 프로토타입 + 강의 2개 + 원래 AI
    p = _clone(weeks, '2026-11-22', '09:00', '08:00-10:00')
    p.steps = tuple(x.replace('11/24 모션 블록', '11/25 모션 블록') for x in p.steps)
    l1 = _clone(weeks, '2026-11-23', '08:00', '10:10-10:30', note=False)
    l2 = _clone(weeks, '2026-11-20', '08:00', '10:30-11:00', note=False)
    ai = old_tue['22:00']
    ai.steps = tuple(s.replace('수요일에 쓸', '토요일에 쓸').replace('수요일 명세', '토요일 명세') for s in ai.steps)
    tue.blocks = [p, l1, l2, ai]
    tue.title = '밀린 실습 · 상세·수정·삭제 프로토타입'
    # 수: 원래 화요일 모션 3블록(시간 같음) + 저녁 강의 2개
    mo = []
    for t in ('08:00', '08:40', '10:10'):
        b = old_tue[t]
        b.steps = tuple(x.replace('11/22', '11/24') for x in b.steps)
        b.steps = (b.steps[0], NAME_NOTE) + tuple(b.steps[1:]) if t != '08:00' else b.steps
        b.note = ('원래 11/24 블록이다. 11/23 일정 조정으로 하루 미뤘다.' + (' ' + b.note if b.note else '')).strip()
        if t == '08:00' and 'nng_anim' not in b.res: b.res = tuple(b.res) + ('nng_anim',)
        mo.append(b)
    e1 = _extra(_clone(weeks, '2026-11-19', '08:00', '22:00-22:15', note=False))
    e2 = _extra(_clone(weeks, '2026-11-19', '08:15', '22:15-23:00', note=False))
    night_lessons(e1, e2)
    wed.blocks = mo + [e1, e2]
    wed.title = '상태를 알리는 모션 + 밤 강의 2개'
    # 토: 오후 '하루' 정리 대신 개발 전달 명세(원래 11/25)
    s0 = sat.blocks[0]
    h = old_wed['08:00']; h.t = '13:00-13:20'
    m = old_wed['08:20']; m.t = '13:20-15:00'
    m.steps = (m.steps[0], NAME_NOTE) + tuple(m.steps[1:])
    c = old_wed['10:10']; c.t = '15:10-16:00'; _extra(c)
    for b in (h, m, c):
        b.note = ('원래 11/25 블록이다. 11/23 일정 조정으로 토요일로 옮겼다.' + (' ' + b.note if b.note else '')).strip()
    sat.blocks = [s0, h, m, c]
    sat.title = 'UI 완성도 훈련 3회 + 개발 전달 명세'
    # 일: 오후 끝에 밀린 반응형 2블록
    r1 = _extra(_clone(weeks, '2026-11-20', '08:30', '15:10-16:40'))
    r2 = _extra(_clone(weeks, '2026-11-20', '10:10', '16:40-17:30'))
    sun.blocks = sun.blocks + [r1, r2]
    sun.title = sun.title + ' + 밀린 반응형 768·1280'
    rewrite_week(weeks)
    no_recording(weeks)
    wed_review(weeks)
    consent_block(weeks)
    mon_prep(weeks)
    week5(weeks)   # 11/29 밤 점검: mon_prep 뒤로(앞에 두면 mon_prep이 새 10:10 블록을 옛 글로 덮었다)
    week5b(weeks)
    week5c(weeks)  # 11/30 18:25 사용자 수정 요청 문서: 블록을 시트에 맞춤
    week5d(weeks)  # 11/30 20:24 P1 미룸: P1 12/1 · P2 12/2 · 관찰 12/3
    week5n(weeks)  # 11/30 밤 점검(자동): 정리 · 카드 · HTA · 가설 블록 다듬기 — 미룬 날짜에 맞춤
    week5e(weeks)  # 12/1 밤 점검: 사례 노트 → 시트 탭(가설 · 과업 분석(HTA)), 결과 예시, 12/3 AI 블록
    week5f(weeks)  # 12/2 08:27 사용자: 실무 기준으로 고친 시트(관찰 → 인터뷰 9~16번 · 핵심 발견 → 가설 탭)에 12/2~12/6 블록을 맞춤
    week5g(weeks)  # 12/2 밤 점검: 12/3 · 12/4를 시트 rev 279에 맞춤
    week5h(weeks)  # 12/3 밤 점검: 시트 rev 436(인터뷰 기록 번호 9 = 본 것 · 후속 질문 = 23행)에 맞춤, 12/5 업무 화면 · As-is 다시 씀
    week5i(weeks)  # 12/4 밤 점검: 12/6 블록을 시트 rev 436 줄 번호에 맞춤, 12/5 이름 바꾸기 줄 · 세션 수
    week6a(weeks)  # 12/5 밤 점검: 12/7 어피니티를 시트 가설 탭(F열 묶음 · H~K 묶음 정리 · I8 초점 질문)으로, FigJam 카드 · 옛 주제 예시 삭제
    week6b(weeks)  # 12/6 밤 점검: 시트 rev 519(G열 묶음 · I~L 묶음 정리 · J8 초점 질문 · I20 문제 후보)에 12/7 · 12/8 맞춤
    week6c(weeks)  # 12/7 17:31 사용자: 문제 정의를 오늘로 당김 · 블록 하나 = 결과물 하나
    week6d(weeks)  # 12/7 18:07 사용자 확정: 12/9~12/15 블록 하나 = 결과물 하나로 다시 씀
    # (week5b) 11/30 16시: 사용자 시트 일정(P1 화 · P2 수 · 관찰 목)에 맞춤
    # --- 저녁 · 주말 추가 블록 ---
    ev = evening_plan()
    for date, b in ev.items():
        d = _day(weeks, date); d.blocks.append(_extra(b))
    for n, date in enumerate(_sundays(), 1):
        app, feat = TEAR[(n - 1) % len(TEAR)]
        _day(weeks, date).blocks.append(_extra(tear_block(n, app, feat)))
    for n, (date, prob) in enumerate(TASKS, 1):
        _day(weeks, date).blocks.append(_extra(task_block(n, prob)))
    for b in _day(weeks, '2026-12-07').blocks:   # 12/7 18:00 문제 정의를 끼워 넣어도 22:00 기록 id가 밀리지 않게
        if b.t.startswith('22:00'): b.bid = 'w06d0b3'
    week6e(weeks)   # 12/7 18:26 사용자: 12/21 이후 CASE01을 12/16부터 당김(추가 블록이 붙은 뒤에 돌아야 빈 시간을 안다)
    week6f(weeks)   # 12/7 18:36 사용자: 당긴 12/16~12/20을 시험 앱 · 근무 중 테스트로 다시 씀
    week6g(weeks)   # 12/7 밤 점검: 12/8 성공 기준 · 12/8 AI 행 범위 · 12/9 As-is(화이트보드) · 12/9 배민 칩 구조
    week6h(weeks)   # 12/8 14:31 사용자: 성공 기준을 목표 3줄(30분)로 줄임
    week6i(weeks)   # 12/10 밤 점검: 12/11 · 12/12 카드마다 예시 그림 · 결정 기록 18행 · To-be FigJam · 메뉴 옵션 구조 · 12/21 이후 옛 주제 · 1월 사례 쓰기 순서
    week6j(weeks)   # 12/11 밤 점검: 12/13 와이어 A · 연결 · 뜯어보기 카드마다 예시 그림, A안 화면 이름, 오류 길 = 두 번째 흐름
    week6k(weeks); week6l(weeks)   # 12/12 14:03 사용자: 새 블록 형식(목적 · 넣을 곳 · 할 일 3개 · 다 된 모습 그림) — 12/12 09:00부터
    week6m(weeks)   # 12/12 밤 점검: 12/13 · 12/14 블록 전부 새 형식, 화면 이름 = 화면 목록 표, 12/14 B = A 복제 + 첫 화면 · 반 고르기만
    week6n(weeks)   # 12/13 밤 점검: 12/15 블록 전부 새 형식, 시험 추가 화면 → 올리기, AI 예외 표는 AI가 고치고 판단만
    week6o(weeks)   # 12/14 밤 점검: 12/16 블록 전부 새 형식, 기록 표는 AI가 만들고 확인만, 29CM 상세 아래 고정 바 · 가격 묶음
    week7a(weeks)   # 12/15 00:05 사용자 결정: 12/15 · 12/16 저녁에 A 프로토타입 연결 · B 3장, 따라 만들기 8 · 9와 AI 예외 찾기는 주말(12/19 · 12/20)로
    week7b(weeks)   # 12/15 밤 점검: 12/16 파일럿은 A로만(B는 그날 밤), 12/17 블록 전부 새 형식(목적 · 넣을 곳 · 할 일 3개 · 다 된 모습)
    week7c(weeks)   # 12/15 23:39 사용자 결정: 12/16 오전 = 와이어 A 마무리 + A 연결, 10:10 = 과업 · 선생님 부탁, 파일럿은 12/17 오전으로
    week7d(weeks)   # 12/16 밤 점검: 12/17 08:00 파일럿을 할 일 ①로, 12/18 블록 전부 새 형식(테스트 2일차)
    week7e(weeks)   # 12/17 00:35 사용자 요청: 12/16 못 한 것(과업 · 부탁 · 기록 표 · A 연결 · 빠른 확인 · B 3장)을 빼지 않고 12/17 · 18로 옮김
    week7f(weeks)   # 12/17 00:50 사용자 요청 ‘출시까지 마지막 점검’: 12/21~1/8 옛 주제(일정 변경 · 학부모) → 시험 앱, 녹화 → 메모, 사람 만나는 테스트 → 근무 중 13:30
    week7g(weeks)   # 12/17 00:51 사용자 결정: 테스트는 직접 만든 와이어 A · B 프로토타입으로 12/18 13:30에 세 분(T1~T3). 12/17 밤 B 3장, 12/17 13:30 E · A 빠른 확인, AI 해석 12/18 밤, 결정 12/19 그대로
    week7h(weeks)   # 12/17 01:05 사용자: Figma는 만드는 용도, 테스트는 따로 만든 폰 링크로. 12/31 출근, 채점은 PC(L은 폰일 수도), 12/10 AI · 12/11 따라 7 · 12/12 주간 기록 · 12/13 뜯어보기 2 안 함
    week7i(weeks)   # 12/17 13:28 사용자 지적: 12/17 13:30 E · A 빠른 확인이 12/18 아침 파일럿과 겹침 → 뺌
    week7j(weeks)   # 12/17 13:38 사용자: B는 A와 다른 화면 2장만(B-첫 화면 · B-시험 추가), 사진은 A처럼 사진첩
    week7k(weeks)   # 12/17 19:55 사용자: 12/18 테스트는 E · A 선생님 두 분(T1~T3 아님)
    week7l(weeks)   # 12/17 19:57 사용자: 12/18 과업은 하나(“테스트로 TPG 반 답지 한번 올려 주세요”)
    week7m(weeks)   # 12/17 밤 점검: 12/18 하루 제목, 12/19 낮 블록 전부 새 형식(E · A 선생님 두 분 · 과업 2개 기준)
    week7n(weeks)   # 12/17 22:45 사용자: 링크 반 이름 ABC · BCD · CDE, 멈춘 곳 → 실수 · 헷갈린 점, 시간 · 화면 수는 링크 기록
    week7o(weeks)   # 12/18 밤 점검: 12/19 ‘멈춘 곳’ → 실수 · 헷갈린 점 · BCD 알아챘나, 12/20 낮 블록 전부 새 형식
    week7p(weeks)   # 12/19 19:28 형진 님: 22:00 · 12/20 블록을 실제 자료(teuim · 고칠 것 그림) 기준, 할 일 · AI 요청 · 얻는 것만
    week7q(weeks)   # 12/19 밤 점검: 12/20 최신 예외추가 그림 · 남은 화면 요청문, 12/21 하루 전부 새 형식(시각 방향 · 키트 처음 만들기 · 첫 화면 · 토스 tab-group)
    week7r(weeks)   # 12/19 20시 형진 님: 와이어 다 그리고 디자인 → 12/21 남은 와이어 ② · ⑤ · ⑦, 디자인 하루씩 뒤로, 겹치는 블록 자리 사용, 하루 제목
    week7s(weeks)   # 12/20 밤 점검: 12/21 · 12/22 블록을 12/20 Figma 이름표(1220_이름표.png) 실제 이름에, 키트 페이지 · search-field · card-class 복제
    week7t(weeks)   # 12/21 밤 점검: 형진 님 실제 Frame 이름(CASE01/와이어바꿀것/*.png, 시험 목록-기본 등)으로 12/22 첫 화면 · 12/23 하루 전부 · 12/29 · 1/6 상태 디자인
    week7u(weeks)   # 12/22 00:05 형진 님: 12/20 · 12/21 못 함 + 12/23~27 시간 적음 → 12/29 테스트는 실제 앱으로, Figma 나머지는 1/1~1/9, 공부 블록은 1/10~1/24 주말 오후
    week7v(weeks)   # 12/22 00:11 형진 님: 12/22 오전은 9시까지만 → 와이어 하루 두 칸씩, 디자인 셋 12/24, 기록 정리 검토 1/2 저녁
    week7w(weeks)   # 12/22 밤 점검: 12/23 남은 와이어 ⑤ · ⑦을 형진 님 실제 Frame 이름 · 문구로, 12/24 키트는 있는 부품 복제 · 변수 창 새 위치 · card-class status 실제 값
    week7x(weeks)   # 12/23 00:10 형진 님: 매주 시험 와이어 12/23 아침 이어서, 12/23 · 12/24 밤 안 됨 → 와이어 끝 12/24 10시, 디자인 12/24 10:10부터, 반 설정 디자인 1/9
    week7y(weeks)   # 12/23 밤 점검: 12/24 고정 시험을 형진 님 실제 Frame(반 설정-고정 시험 추가)과 12/22 밤 결정대로, 시각 방향 50분, 12/25 핵심 화면 부품 복제 · 크리틱 자료 새 형식
    week7z(weeks)   # 12/24 밤 점검: 12/25 키트에 빠진 변수 4개 · 실제 앱 색 값, 12/27 테스트 과업 3개 초안 · 실제 기록과 섞이지 않는 테스트 링크 요청문
    week8a(weeks)   # 12/25 밤 점검: 12/28 테스트 계획 · 파일럿 · 고치기 · 리뷰어 요청, 12/29 낮 테스트 1일차를 새 형식 · 테스트 링크 · 과업 3개 기준으로
    week8b(weeks)   # 12/26 밤 점검: 12/30 · 12/31 아홉 블록(테스트 2 · 3일차, 정리, 문제 목록, 고칠 방법, 앱 반영 범위, 당근 규칙)을 새 형식 · 테스트 링크 · 과업 3개 기준으로
    week8c(weeks)   # 12/27 밤 점검: 디자인이 12/27에 색부터 시작됨 → 12/28 리뷰어는 부탁 먼저 + 색 정하기, 12/29 아침은 키트 색 + 시험 목록-기본, 12/30에 크리틱 링크 보내기
    week8d(weeks)   # 12/28 밤 점검: 테스트 링크가 아직 없을 때 12/29 아침 순서, 상태 화면은 실제 Frame 이름(찾는 반 없음) · 와이어 없는 공휴일, 재시험 날짜 예시를 실제 화면대로, 당근은 SEED 공식 문서와 견주기
    week8e(weeks)   # 12/29 밤 점검: 테스트 링크 · 디자인이 아직 없음 → 12/30 아침은 링크 요청 + 첫 화면 디자인(12/29 변수 이름표), 12/31은 몇 분이 했든 맞게
    week8f(weeks)   # 12/30 00시 형진 님 승인: 이미 한 테스트는 빼고 변수 → 키트 → 디자인 → 프로토타입 → 디자인 테스트 1/4 한 번 → 고치기 → 반영 → 1/8 출시
    week8g(weeks)   # 12/30 밤 점검: 12/31 · 1/1 블록을 형진 님 12/30 Figma 파일의 실제 페이지 · Frame · 부품 이름으로
    week8h(weeks)   # 12/31 밤 점검: 1/1은 최종_1231 그림 1~7 순서에 맞추고, 1/2 일곱 블록을 실제 화면 이름 · 새 형식으로
    week8i(weeks)   # 1/1 18시 형진 님 승인(가장 좋은 방법): 디자인 1/3 · 테스트 1/6 · 출시 1/11, CASE02 주제 · 모집 1/13~1/16로, CASE03 참여자 확정 3/6로
    week8j(weeks)   # 1/1 형진 님: CASE02는 처음부터 '상용 앱 하나를 골라 리디자인' → 주제 · 모집 · 조사 · 비교 블록 글을 고른 앱 기준으로
    week8k(weeks)   # 1/1 밤 점검: 1/2 밤 두 블록을 최종_1231 그림 4 · 5 전체와 맞추고, 1/3 화면 바꾸기 1에 화면 22장 표, 1/4 세 블록 새 형식, 옮긴 블록의 옛 날짜
    week8l(weeks)   # 1/1 밤 형진 님 일정 승인: 지원 4/26 · 늦어도 5/10. 1/4 개발자 먼저, CASE01 결과는 측정 뒤 1/25~1/31, 2/1 뒤 3주 늘림(CASE02 +2주 · CASE03 +1주)
    week8m(weeks)   # 1/1 밤 형진 님: 선생님마다 시험 직접 관리 → 1/6 과업 2개(예전 vs 새 화면) · 앱 기록 · 2주 뒤 묻기 · 예전 숫자와 바로 비교 금지
    week8n(weeks)   # 1/1 밤 형진 님 'CASE01 세부 일정대로': 1/2~1/31 대조(리뷰어 질문, U5 없앰, 기존 데이터 확인은 출시 전 1/9, 1/13 버린 안 문장 등)
    week8o(weeks)   # 1/1 밤 Figma 점검: 1/6 전 고칠 것 3개 → 1/3 12:00, .fig 올리기 1/3 21:30, 새 화면 링크 1/4, 리허설 1/5
    week8p(weeks)   # 1/2 밤 점검: 1/3 · 1/4를 1/2 전체 디자인 그림 · 1/6 과업 2개 · 링크 요청 순서에 맞춤
    for w in weeks:
        for d in w.days:
            if d.date >= '2026-11-24':
                d.blocks.sort(key=lambda b: (b.title.startswith('✓'), b.t))
            for b in d.blocks:
                if not hasattr(b, 'when'):
                    b.when = f'{d.date[5:]} {b.t[:5]}'


# ---------- 11/24 0시 수정: '하루' 파일 없이 새 빈 파일 '기능 연습'에서 하는 블록으로 다시 씀 ----------
CONSENT = ('동의는 두 번으로 나눠 받는다. ① 지금(인터뷰 · 관찰 전): 참여해 줄지, 이름 없이 메모로 정리해도 되는지만 묻는다. '
 '“일정 바뀔 때 전달하는 과정을 정리해서 좀 편하게 바꿔 보려고 하는데, 이름 없이 정리하고 제 디자인 공부 자료로도 쓸 수 있어요” 정도면 충분하다(이직 얘기는 하지 않아도 된다). '
 '녹음은 하지 않아도 된다 — 상대가 먼저 괜찮다고 할 때만 한다. 기록은 이 동의를 받은 뒤에 시작한다. '
 '② 마무리할 때(1월): 결과 화면을 포트폴리오에 공개해도 되는지 원장에게 묻는다. 학원 이름 · 로고 · 실제 학생 정보는 가린다. '
 '참여자가 2명이면 인터뷰 2회 + 같은 사람의 실제 업무 관찰로 채운다.')
FILE_NOTE2 = '이번 주 실습은 모두 ‘기능 연습’ 파일에서 한다(‘하루’ 파일은 열지 않는다).'
CONSENT2 = ('동의는 두 번 받는다. ① 지금: 참여해 줄지, 이름 없이 메모로 정리해도 되는지만 묻는다. 녹음은 하지 않는다(상대가 먼저 괜찮다고 할 때만). '
 '② 1월 마무리 때: 결과 화면을 포트폴리오에 써도 되는지 원장님께 묻는다(학원 이름 · 로고 · 학생 정보는 가린다).')
MEMO_NOTE = '기록은 메모로 한다: 중요한 말은 내 말로 바꾸지 말고 따옴표로 그대로, 본 것(행동)과 내 생각(해석)은 칸을 나눠, 끝나고 10분 안에 빠진 것을 채운다.'
REC = [
 ('| 기록 방법 | 녹음 + 기록 양식(11/29) |', '| 기록 방법 | 메모(기록 양식 11/29) · 녹음은 상대가 괜찮다고 할 때만 |'),
 ('녹음 동의를 받고 기록한다.', '참여 동의를 받고 메모로 기록한다(녹음은 하지 않아도 된다).'),
 ('다음 주 준비물(녹음기·동의서·기준선 측정표)', '다음 주 준비물(기록 양식·동의 안내·기준선 측정표)'),
 ('동의 안내문 인쇄·전송, 녹음 앱 시험, 기록 양식 복사', '동의 안내문 전송, 기록 양식 복사(메모할 종이 또는 노트북)'),
 ('| 녹음 앱 시험 녹음 10초 |', '| 기록 양식 칸(행동 · 한 말 · 내 해석) 준비 |'),
 ('목적 · 녹음 · 익명 처리 설명 → 동의 받기 → 녹음 시작', '목적 · 이름 없이 메모로 정리 설명 → 동의 받기 → 메모 시작(녹음은 상대가 괜찮다고 할 때만)'),
 ('C1 녹음을 들으며', 'C1 현장 메모를 보며'),
 ('녹음을 들으며 행동 / 그대로의 발언 / 내 해석을 다른 칸에 옮긴다.', '현장 메모를 보며 행동 / 그대로의 발언 / 내 해석을 다른 칸에 옮긴다(끝나고 10분 안에 빠진 것을 채운다).'),
 ('정리 방법 (녹음 앱 → 메모장 또는 스프레드시트)', '정리 방법 (현장 메모 → 메모장 또는 스프레드시트)'),
 ('· 순서 — 녹음을 1.25배로 들으며 행동·말만 먼저 적는다 → 다 듣고 해석 칸을 채운다', '· 순서 — 메모에서 행동·말만 먼저 옮긴다 → 다 옮긴 뒤 해석 칸을 채운다(녹음했다면 1.25배로 들으며 빠진 말을 채운다)'),
 ('녹음, 현장 메모', '현장 메모(한 말은 따옴표로 그대로)'),
 ('C1 녹음·녹화', 'C1 현장 메모'), ('C2 녹음·녹화', 'C2 현장 메모'),
]

def no_recording(weeks):
    for w in weeks:
        for d in w.days:
            if d.date < '2026-11-24': continue
            for b in d.blocks:
                if any('휴대폰 녹음' in s for s in b.steps): continue
                def f(x):
                    for a, c in REC: x = x.replace(a, c)
                    return x
                had = any('녹음' in s for s in b.steps)
                b.steps = tuple(f(s) for s in b.steps)
                b.out, b.chk, b.note = f(b.out), f(b.chk), f(b.note or '')
                if had and b.t[:5] in ('08:00', '09:00') and any('동의 받기' in s for s in b.steps):
                    b.steps = (b.steps[0], MEMO_NOTE) + tuple(b.steps[1:])

FILE_NOTE = '이번 주 실습은 모두 새 파일 ‘기능 연습’ 하나에서 한다. ‘하루’ 파일은 열지 않는다. 화면은 화요일에 이 블록이 직접 만들게 하므로, 적힌 것과 다른 것이 파일에 있을 일이 없다.'
FILE_NOTE3 = ('쓰는 곳: 피그마실습 파일 › 261124_기능연습 페이지(11/24에 목록 · 상세 · 삭제-확인창 · 목록-삭제됨을 만든 곳). '
              '‘기능 연습’ 파일을 따로 만들었으면 그 파일 첫 페이지에서 한다. ‘하루’ 파일은 열지 않는다.')
ST = lambda *rows: T(['순서', '만드는 것', '하는 일 (시간)'], *rows)

def _new(t, kind, title, res, steps, out, chk, why, when_date):
    b = B(t, kind, title, res, steps, out=out, chk=chk)
    b.why = why
    b.when = f'{when_date[5:]} {t[:5]}*'
    return b

def tue_proto():
    steps = [
        '새 파일 ‘기능 연습’에 작은 할 일 화면 4장(목록 · 상세 · 삭제-확인창 · 목록-삭제됨)을 만들고, 삭제할 때 확인창이 뜨고 되돌리기 알림이 나오는 흐름을 연결한다.',
        FILE_NOTE,
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['목록', 'Vertical ↓ · Gap 8 · Padding 16', '390', '844', '제목 ‘할 일’ · list-item 3개(item-1~3)'],
            ['list-item (부품)', 'Horizontal → · Gap 12 · Padding 16 · 세로 가운데', 'Fill', 'Hug', 'checkbox(20×20 네모) · 할 일 글자'],
            ['상세', 'Vertical ↓ · Gap 16 · Padding 16', '390', '844', 'back(← 글자) · 제목 · 설명 · 삭제 button'],
            ['삭제-확인창', 'Vertical ↓ · Gap 16 · Padding 24', '320', 'Hug', '질문 · 설명 · button-group(취소 · 삭제)'],
            ['toast', 'Horizontal → · Padding 16 · Gap Auto(양끝)', '358', 'Hug', '‘삭제했어요’ · ‘되돌리기’']),
        '1단계 파일과 부품 (25분)\n' + ST(
            ['①', '새 파일', '어디: Figma 홈(파일 목록 화면) ¶ 오른쪽 위 + 버튼(또는 Create) → Design → 새 파일이 열림 ¶ 못 찾으면: 왼쪽 Drafts 클릭 → 빈 곳 마우스 오른쪽 → New design file ¶ 맨 위 가운데 파일 이름 Untitled 클릭 → 기능 연습 → Enter ¶ 파일 이름이 기능 연습이면 성공 (5분)'],
            ['②', 'button 부품', '어디: 캔버스 ¶ T → 빈 곳 클릭 → 삭제 → Esc → 오른쪽 Typography 크기 16 · 굵기 Bold · 글자 색 #FFFFFF ¶ 글자 선택한 채 Shift+A → 오른쪽 Auto layout 칸 Padding 좌우 16 · 위아래 14 ¶ Fill 칸 + → #E5484D ¶ Corner radius 8 ¶ 레이어 이름 더블클릭 → button ¶ Ctrl+Alt+K(Create component) ¶ 레이어 패널에서 button 앞이 ◆, 높이 약 48인 빨간 버튼이면 성공 (10분)'],
            ['③', 'list-item 부품', '어디: 캔버스 ¶ R → 빈 곳 끌기 → W 20 · H 20 → Fill 칸 − (지우기) → Stroke 칸 + → #8A8A8A · 굵기 2 → Corner radius 4 → 레이어 이름 checkbox ¶ T → 네모 오른쪽 클릭 → 우유 사기 → Esc → 크기 16 ¶ 네모 · 글자 Shift+클릭 → Shift+A → 방향 Horizontal(→) · Gap 12 · Padding 16 ¶ 정렬 상자(점 9개) 가운데 줄 왼쪽 점 ¶ 레이어 이름 더블클릭 → list-item ¶ Ctrl+Alt+K(Create component) ¶ 네모 + 글자가 가로로 붙은 ◆ list-item이면 성공 (10분)']),
        '2단계 화면 4장 (45분)\n' + ST(
            ['④', '목록', '어디: 캔버스 ¶ F → 빈 곳 끌기 → 오른쪽 W 390 · H 844 → 이름 목록 ¶ 목록 선택 → Shift+A → Vertical(↓) · Gap 8 · Padding 16 ¶ T → 목록 안 클릭 → 할 일 → 크기 24 · Bold ¶ 왼쪽 Assets 탭(Alt+2) → list-item을 끌어 제목 아래 파란 가로선이 보일 때 놓기 → 두 번 더 ¶ 제목 위로 들어갔으면 레이어 패널에서 끌어 제목 아래로 ¶ 셋 Shift+클릭 → W Fill ¶ 둘째 · 셋째 글자를 더블클릭해 운동 30분 · 책 10쪽 ¶ 레이어 이름 위부터 item-1 · item-2 · item-3 ¶ 제목 아래 할 일 3줄이 보이면 성공 (10분)'],
            ['⑤', '상세', '어디: 캔버스 ¶ 목록 이름표 클릭 → Ctrl+D → 이름 상세 ¶ 상세 안 item-1~3 Shift+클릭 → Delete ¶ 제목 더블클릭 → Ctrl+A → 우유 사기 ¶ T → 상세 안 클릭 → ← → 크기 24 → 레이어 패널에서 맨 위로 끌기 → 이름 back ¶ T → 퇴근길에 마트에서 → 크기 16 · 색 #6B6B6B → 제목 아래로 ¶ Assets → button을 끌어 맨 아래에 놓기 → W Fill ¶ 위부터 ← · 우유 사기 · 설명 · 빨간 삭제 버튼이면 성공 (10분)'],
            ['⑥', '삭제-확인창', '어디: 캔버스 ¶ F → 빈 곳 끌기 → 이름 삭제-확인창 → Shift+A → Vertical(↓) · Gap 16 · Padding 24 ¶ W 320 · H 칸 ▾ → Hug · Fill #FFFFFF · Corner radius 16 ¶ T → 할 일을 삭제할까요? → 크기 20 · Bold ¶ T → 목록에서 사라져요. → 크기 16 ¶ Assets → button 두 번 끌어 맨 아래 ¶ 두 버튼 Shift+클릭 → Shift+A → Horizontal(→) · Gap 8 → 이름 button-group → W Fill ¶ 두 버튼 W Fill ¶ 첫 버튼 글자 더블클릭 → 취소 → 그 버튼 Fill #EEEEEE · 글자 색 #222222 ¶ 질문 · 설명 · 회색 취소 + 빨간 삭제가 보이면 성공 (15분)'],
            ['⑦', '목록-삭제됨 · toast', '어디: 캔버스 ¶ 목록 이름표 클릭 → Ctrl+D → 이름 목록-삭제됨 → 안의 item-1 Delete ¶ 빈 곳에 T → 삭제했어요(색 #FFFFFF) · T → 되돌리기(Bold · 색 #7BD88F) ¶ 두 글자 Shift+클릭 → Shift+A → Horizontal(→) · Padding 16 · Gap 칸 ▾ → Auto ¶ W 358 · Fill #2B2B2B · Corner radius 12 · 이름 toast ¶ toast를 목록-삭제됨 안으로 끌어 넣기 → 오른쪽 Position 칸 Absolute position 아이콘(⊹) 켜기 → X 16 · Y 760 ¶ 할 일 2줄 아래쪽에 검은 알림이 떠 있으면 성공 (10분)']),
        '3단계 연결과 실행 (35분)\n' + ST(
            ['⑧', '연결 6개', '어디: Prototype 탭(오른쪽 패널 맨 위) ¶ 목록 안 item-1 선택 → 오른쪽 가장자리 동그라미 + 를 상세로 끌기 → On click · Navigate to ¶ 상세 back 선택 → + 를 목록으로 끌기 → 뜨는 창 Navigate to 칸 → Back ¶ 상세 삭제 버튼 → + 를 삭제-확인창으로 끌기 → Navigate to 칸 → Open overlay → Position Center · Close when clicking outside 체크 · Add background behind overlay 체크 ¶ 확인창 취소 버튼 선택 → Interactions 칸 + → On click → 동작 칸 Close overlay ¶ 확인창 삭제 버튼 → + 를 목록-삭제됨으로 끌기 → Navigate to ¶ toast 안 되돌리기 → + 를 목록으로 끌기 → Navigate to ¶ 파란 연결선 6개가 보이면 성공 (20분)'],
            ['⑨', 'Flow · 실행', '어디: Prototype 탭 ¶ 목록 이름표 클릭 → Flow starting point 칸 + → 이름 할 일 삭제 ¶ 오른쪽 위 ▶(Present) → 새 탭 ¶ 우유 사기 → 삭제 → 확인창이 가운데 뜸 → 취소(닫힘) → 다시 삭제 → 삭제 → 알림 → 되돌리기 → 목록 3줄 ¶ 아래 표를 채운다 ¶ 끝까지 막힘없이 돌면 성공 (15분)']),
        '경로 확인\n' + T(['경로', '결과(○ · 막힌 곳)'], ['목록 → 상세 → ← 목록', ''], ['삭제 → 확인창 → 취소', ''], ['삭제 → 확인창 바깥 누르기', ''], ['삭제 → 확인창 삭제 → 알림 → 되돌리기', '']),
    ]
    return _new('08:00-10:00', '제작', '기능 연습 파일 · 삭제 흐름 프로토타입', ['p_overlay'], steps,
        '기능 연습 파일(화면 4장 · 부품 3개), 연결 6개, 경로 확인 표',
        '확인창을 취소하면 아무것도 안 지워지고, 지운 뒤 되돌리기를 누르면 3줄로 돌아오는가.',
        '삭제처럼 되돌리기 어려운 동작에는 확인창과 되돌리기 알림을 두는 것이 기본이다. 작고 깨끗한 화면에서 연결 방법만 익힌다(원래 11/22 블록 내용).', '2026-11-24')

def tue_ai():
    steps = [
        '오늘 할 일: 오전에 Figma로 만든 삭제 흐름을 AI에게 HTML로 만들게 한다 → 잘 움직이는지 눌러 본다 → Figma와 다른 곳을 찾는다.\n채용 연결: 실제로 움직이는 시안(HTML)을 만들 줄 아는지 보는 회사가 늘고 있다.',
        '1단계 AI에게 줄 설명 쓰기 (15분 · 메모장)\nFigma에서 연결한 동작을 아래처럼 적는다. 내 Figma와 다르면 내 것으로 바꿔 적는다. 이 표는 토요일 개발 전달 명세에 그대로 쓴다\n' + T(['항목', '예'],
            ['삭제 버튼을 누르면', '가운데 확인창, 뒤는 어둡게'], ['확인창 바깥 · 취소', '창만 닫힘, 안 지워짐'],
            ['확인창에서 삭제', '목록에서 사라지고 아래에 알림'], ['알림이 떠 있는 시간', '4초'],
            ['되돌리기', '원래 자리로 돌아옴'], ['마지막 1개를 지우면', '‘할 일이 없어요’ 문구']),
        '2단계 AI에게 만들게 하기 (10분 · AI 채팅창)\n아래 문장을 그대로 보낸다 (끝에 1단계 표를 붙인다):\n“아래 조건으로 할 일 목록의 삭제 흐름을 HTML 파일 1개로 만들어 줘. 처음 할 일은 우유 사기 · 운동 30분 · 책 10쪽. 화면 폭 390px. 삭제 버튼은 빨간색 #E5484D, 알림 바탕은 #2B2B2B. [1단계 표를 그대로 붙여 넣기]”\n· 받은 코드: 메모장에 붙여 넣기 → 파일 이름 1124_AI.html로 저장(파일 형식 ‘모든 파일’) → 더블클릭하면 크롬으로 열린다',
        '3단계 해 보기 (20분 · 크롬)\n' + T(['조작', '결과'], ['삭제 → 확인창 바깥 누르기', ''], ['삭제 → 확인창 삭제 → 4초 기다리기', ''], ['삭제 → 되돌리기', ''], ['3개 모두 지우기', '']) + '\n· 받은 HTML을 크롬으로 열고 4가지를 직접 눌러 본다. 1단계 표대로 됐는지 결과 칸에 적는다 (예: 창만 닫힘, 안 지워짐 → 표대로 됨)',
        '4단계 Figma와 비교하기 (10분 · 메모장)\nFigma 오른쪽 위 ▶(Present)로 같은 4가지를 눌러 보고, HTML과 다르게 움직인 곳을 적는다 → 토요일 15:10 명세에서 쓴다\n· 고칠 곳은 AI에게 하나씩 고쳐 달라고 한다. 한꺼번에 고치면 무엇이 바뀌었는지 모른다',
        '기록 (5분 · 앱의 결과물 기입표 · 요청 횟수와 시간은 ‘확인·수정 기록’ 칸)\n' + T(['적을 것', '예'],
            ['AI에 맡긴 일', '삭제 흐름 HTML'], ['AI가 틀리거나 지나친 것', '되돌리기가 맨 아래에 붙음'], ['내가 내린 판단 · 근거', '조건 표에 ‘원래 자리’ 추가']) +
            '\n· 이 기록이 쌓여 사례의 ‘AI를 어떻게 썼나’ 단락과 면접 답이 된다',
    ]
    return _new('22:00-23:00', 'AI', '삭제 흐름을 실제로 동작하게', [], steps,
        'HTML, 다른 동작 목록, 요청 · 수정 횟수', '', '', '2026-11-24')

def wed_done():
    steps = [
        '목록을 두 장으로 복제해 ‘미완료’ · ‘완료됨’을 만들고, 할 일을 누르면 체크 · 흐려짐 · 맨 아래로 이동이 Smart animate로 움직이게 한다. 길이 150ms와 400ms를 비교해 하나를 고른다.',
        FILE_NOTE,
        '이미 있는 것: 기능 연습 파일 목록(11/24 08:00 ④ — item-1~3, item-1에 상세로 가는 연결)\n새로 만드는 것: 화면 Frame 목록-미완료 · 목록-완료됨, Flow 할 일 완료',
        ST(['①', '두 화면', '어디: 캔버스 › 기능 연습 ¶ 바꾸는 것: 레이어 패널 · Frame 이름 ¶ 목록 이름표 클릭 → Ctrl+D 두 번 ¶ 복제본 이름표 더블클릭 → 목록-미완료 · 다른 하나 → 목록-완료됨 ¶ 레이어 패널 목록-완료됨 ▸ item-1 ▸ checkbox 클릭 → 오른쪽 Fill 칸 + → 생긴 색 칸의 hex 숫자 클릭 → 3A7D44 → Enter ¶ 같은 item-1 ▸ 글자 레이어(우유 사기) 클릭 → 오른쪽 Fill 칸 hex 숫자 클릭 → A0A0A0 → Enter ¶ 레이어 패널에서 item-1 줄을 끌어 item-3 아래 파란 가로선에서 놓기 ¶ 목록-완료됨에서 우유 사기가 회색 글자 · 초록 네모로 맨 아래에 있으면 성공 (15분)'],
           ['②-1', '완료로 가기 · 150ms', '어디: 오른쪽 패널 맨 위 Prototype 탭 ¶ 왜: 복제한 item-1에는 화요일에 만든 ‘상세로 가는 연결’이 따라왔다 → 새로 만들지 않고 도착 화면만 바꾼다 ¶ 목록-미완료 안 item-1 선택 → 오른쪽 Interactions 칸의 연결 줄(상세) 클릭 ¶ 뜨는 Interaction 창 Trigger 칸 On click · Action 칸 Navigate to는 그대로 ¶ Destination 칸 상세 ▾ → 목록-완료됨 ¶ Animation 칸 Instant ▾ → Smart animate ¶ 그 아래 이징 칸 ▾ → Ease out ¶ 시간 칸 숫자 지우고 150 → Enter → 창 바깥 클릭 ¶ 연결 줄이 없으면: Interactions 칸 오른쪽 + → Action 칸 None ▾ → Navigate to → 위 Destination 줄부터 같게 ¶ item-1에서 목록-완료됨으로 파란 연결선이 보이면 성공 (10분)'],
           ['②-2', '되돌아가기 · Flow', '어디: Prototype 탭 ¶ 목록-완료됨 안 item-1(맨 아래 줄) 선택 → Interactions 칸 연결 줄 클릭 ¶ Destination 칸 ▾ → 목록-미완료 ¶ Animation 칸 ▾ → Smart animate → 이징 칸 Ease out → 시간 칸 150 ¶ 캔버스 빈 곳 클릭 → 목록-미완료 이름표 클릭 → Prototype 탭 Flow starting point 칸 옆 + ¶ 생긴 Flow 이름 더블클릭 → 할 일 완료 (복제로 따라온 Flow가 이미 있으면 그 이름을 바꾼다) ¶ 왜: 두 화면 레이어 이름(item-1)이 같아야 Smart animate가 같은 물체로 보고 움직인다 — 둘 다 목록을 복제했으므로 같다 ¶ 연결선 2개와 Flow 할 일 완료가 보이면 성공 (5분)'],
           ['③', '녹화 2개', '어디: ▶ Present ¶ 왼쪽 Flow 목록 할 일 완료 → Win+Alt+R(녹화 시작) → 우유 사기 누르기 → 다시 누르기 → Win+Alt+R(끝) ¶ Win+Alt+R이 안 되면: Win+Shift+R(캡처 도구) → Present 화면 영역 끌기 → 시작 ¶ Figma 탭으로 돌아와 목록-미완료 item-1 → Interactions 칸 연결 줄 클릭 → 시간 칸 150 → 400 ¶ 목록-완료됨 item-1도 같은 방법으로 400 ¶ 같은 방법으로 다시 녹화 ¶ 녹화 파일 2개가 생기면 성공 (25분)'],
           ['④', '고르기', '어디: 앱 기입표 ¶ 아래 표를 채우고 하나를 고른다 ¶ Figma 두 연결의 시간 칸을 고른 값으로 바꿔 둔다 ¶ 고른 값과 이유 한 줄이 있으면 성공 (15분)']),
        '비교\n' + T(['길이', '보기 느낌', '무엇이 어디로 갔는지 보이나'], ['150ms', '', ''], ['400ms', '', '']),
    ]
    return _new('08:40-10:00', '제작', '완료 전환 (기능 연습 파일)', ['smart'], steps,
        '전환 2안 녹화, 고른 값과 이유', '움직임이 “무엇이 어디로 갔는지”를 알려주는가, 꾸밈에 그치는가.',
        '움직임은 상태가 바뀐 것을 알려 줄 때 쓴다. 같은 화면에서 길이만 바꿔 비교하면 몇 ms가 알맞은지 직접 판단할 수 있다.', '2026-11-25')

def wed_undo():
    steps = [
        '삭제하면 알림이 화면 아래에서 올라오고, 4초 뒤 아래로 내려가며 사라지게 만든다. 화면 밖에 알림을 둔 화면을 한 장 더 만들고, 그 화면에서 1ms 뒤 자동으로 넘어가며 Smart animate로 움직이게 한다.',
        FILE_NOTE,
        ST(['①', '목록-삭제직후', '어디: 캔버스 › 기능 연습 ¶ 목록-삭제됨 이름표 클릭 → Ctrl+D → 이름 목록-삭제직후 ¶ 레이어 패널에서 목록-삭제직후 안 toast 클릭 → 오른쪽 Design 패널 위쪽 Y 칸 클릭 → 지금 숫자(760) 지우고 870 → Enter ¶ 왜: Y는 화면 Frame 맨 위에서 몇 px 아래에 있는지다. 화면 높이가 844라 아래 끝이 Y 844 → 870이면 알림 윗변이 아래 끝보다 26px 더 아래라 알림 전체가 화면 밖에 놓인다 ¶ Y 칸이 회색이라 안 바뀌면: toast 선택한 채 오른쪽 Position 칸 Absolute position 아이콘(⊹) 켜기 → 다시 870 ¶ 화면 밖으로 내렸는데 알림이 보이면: 목록-삭제직후 이름표 클릭 → 오른쪽 패널 Clip content 체크 ¶ 목록-삭제직후에 할 일 2줄만 있고 알림이 안 보이면 성공 (10분)'],
           ['②', '연결 바꾸기', '어디: 오른쪽 패널 맨 위 Prototype 탭 ¶ 왜: 목록-삭제직후는 사용자가 누르는 화면이 아니라 움직임 출발점이다. 1ms 뒤 자동으로 목록-삭제됨으로 넘어가며 toast가 아래(870)에서 원래 자리(760)로 올라온다 ¶ [삭제 버튼 도착지 바꾸기] 삭제-확인창 안 삭제 버튼 선택 → 오른쪽 Interactions 칸의 연결 줄 클릭 → 뜨는 Interaction 창 Destination 칸 ▾ → 목록-삭제직후 (Animation 칸은 Instant 그대로) ¶ [자동으로 넘어가기] 목록-삭제직후 이름표 클릭 → 오른쪽 Interactions 칸 오른쪽 + → 뜨는 Interaction 창 Trigger 칸 ▾ → After delay ¶ 같은 창 Delay 칸 → 1 입력 (1ms) ¶ 같은 창 Action 칸 None ▾ → Navigate to ¶ 새로 생긴 Destination 칸 ▾ → 목록-삭제됨 ¶ 새로 생긴 Animation 칸 Instant ▾ → Smart animate → 그 아래 이징 칸 ▾ → Ease out → 시간 칸 250 ¶ [되돌리기에 움직임] 목록-삭제됨 안 되돌리기 버튼 선택 → Interactions 칸의 연결 줄 클릭 → Interaction 창 Animation 칸 ▾ → Smart animate → 이징 칸 Ease out → 시간 칸 250 ¶ [4초 뒤 아래로 사라지기] 11/24 밤에 이미 했으면 건너뜀 ¶ 안 했으면: 목록-삭제됨 이름표 Ctrl+D → 이름 목록-삭제됨(되돌리기 사라짐) → 그 안 toast Y 칸 870 ¶ 목록-삭제됨 이름표 클릭 → Interactions 칸 + → Trigger 칸 ▾ → After delay → Delay 칸 4000 → Action 칸 None ▾ → Navigate to → Destination 칸 ▾ → 목록-삭제됨(되돌리기 사라짐) → Animation 칸 Instant ▾ → Smart animate → 이징 칸 Ease out → 시간 칸 250 ¶ 목록-삭제직후에서 목록-삭제됨으로 가는 파란 연결선이 보이면 성공 (15분)'],
           ['③', '실행 · 녹화', '어디: ▶ Present ¶ Flow 할 일 삭제 → 우유 사기 → 삭제 → 확인창 삭제 → 알림이 아래에서 올라오는지 → 4초 뒤 아래로 내려가며 사라지는지 → 다시 삭제 후 4초 안에 되돌리기 → 우유 사기가 돌아오는지 ¶ Win+Alt+R로 한 번 녹화 ¶ 아래 표를 채운다 (15분)'],
           ['④', '안 움직일 때', '어디: 레이어 패널 ¶ 알림이 그냥 나타나면: 목록-삭제직후와 목록-삭제됨의 toast 이름이 같은지 본다 → 다르면 같게 ¶ 연결이 안 되면: ② 셋째 줄 Trigger가 After delay인지 본다 (10분)']),
        'toast Y 값 — 두 화면 비교\n' + T(['화면', 'toast Y', '보이나'], ['목록-삭제직후', '870', '안 보임 (화면 아래 밖, 화면 높이 844)'], ['목록-삭제됨', '760', '보임 (화면 아래쪽)']),
        '왜: 목록-삭제직후(870)에서 목록-삭제됨(760)으로 Smart animate로 넘어가면, 같은 이름 toast가 그 차이만큼 아래에서 위로 올라온다.',
        '확인\n' + T(['볼 것', '결과'], ['알림이 아래에서 올라오나', ''], ['4초 뒤 아래로 내려가며 사라지나', ''], ['되돌리기 후 원래 자리로 오나', ''], ['250ms가 너무 빠르거나 느린가', '']),
    ]
    return _new('10:10-11:00', '제작', '삭제 → 되돌리기 움직임 (기능 연습 파일)', ['p_anim'], steps,
        '되돌리기 전환 녹화, 확인 표', '움직임이 “무엇이 어디로 갔는지”를 알려주는가.',
        '알림이 어디서 왔는지 보여야 사용자가 놓치지 않는다. 화면 밖에 두었다가 들어오게 하는 것이 Figma에서 가장 단순한 방법이다.', '2026-11-25')

def sat_grid(b):
    # 11/26 밤 점검: 옛 글 4줄 → 순서표. 파일은 11/27에 만든 ‘UI 따라 만들기’
    b.res = ('m3type', 'm2layout')
    b.steps = (
        '오늘 할 일: 정보가 많은 쇼핑 상품 상세 화면 1장에서 글자 단계 수 · 열 그리드 · 왼쪽 시작선을 잰다 → 같은 내용을 그대로 1장, 글자 단계를 하나 줄여 1장 만든다 → 두 장을 나란히 놓고 가격 · 상품 이름이 더 빨리 보이는 쪽을 비교한다.\n'
        '왜: 글자 단계가 많으면 무엇이 중요한지 흐려진다. 12월 CASE01 화면에서 글자 스타일을 몇 개 둘지 정할 때 이 판단을 쓴다.',
        '이미 있는 것: 파일 ‘UI 따라 만들기’(11/27 22:00에 만듦 — 없으면 ⓪) · 새로 만드는 것: 페이지 훈련3 글자-그리드, Frame 분석-원본 · 재구성-그대로 · 재구성-단계줄임',
        '그림:type_compare',
        '순서표\n' + ST(
            ['⓪', '파일 (없을 때만)', '어디: Figma 홈(파일 목록 화면) ¶ 오른쪽 위 + 버튼(또는 Create) → Design ¶ 맨 위 가운데 Untitled 클릭 → UI 따라 만들기 → Enter ¶ 파일이 있으면 건너뜀 (3분)'],
            ['①', '자료 훑기', '어디: 크롬 ¶ 위 ‘강의·자료’ Material 3 · Typography 클릭 ¶ 자료에서 알아 갈 것: 글자 역할 5가지 이름(Display · Headline · Title · Body · Label)과 역할마다 Large · Medium · Small 3단 ¶ Material 2 · Understanding layout 클릭 ¶ 자료에서 알아 갈 것: Columns(열) · Gutters(열 사이) · Margins(바깥 여백)의 뜻, 휴대폰 폭에서 열이 몇 개인지 ¶ 페이지가 안 열리면 건너뛰고 ② ¶ 세 단어 뜻을 말할 수 있으면 성공 (10분)'],
            ['②', '캡처 놓기', '어디: 휴대폰 → 캔버스 ¶ 쇼핑 앱(쿠팡 · 네이버 쇼핑 등) 상품 상세 화면 1장 캡처(사진 아래 이름 · 가격 · 할인 · 배송 · 리뷰가 보이게) ¶ 카카오톡 ‘나와의 채팅’으로 보내고 PC 카톡에서 저장 ¶ 레이어 패널 맨 위 Pages 옆 + → 훈련3 글자-그리드 → Enter ¶ 캡처 파일을 캔버스로 끌어 놓기 ¶ 캡처 선택 → K(Scale 도구) → 오른쪽 Scale 칸 W(폭) 칸 → 390 → Enter → V ¶ 레이어 이름 더블클릭 → 원본 ¶ 폭 390 캡처가 보이면 성공 (10분)'],
            ['③', '글자 단계 세기', '어디: 캔버스 · 앱 기입표 「글자 단계 표」 ¶ 캡처에서 크기나 굵기가 다른 글자 종류를 위에서부터 찾는다 ¶ 종류마다: T → 캡처 오른쪽 옆 빈 곳을 한 번 클릭(마우스 오른쪽 버튼 아님) → 캡처에 보이는 글자를 똑같이 타자로 입력 → Esc ¶ 오른쪽 Typography 칸 글자 크기 → 캡처 글자 높이와 같아질 때까지 바꾸기 ¶ 굵기 칸 → Regular 또는 Bold ¶ 기입표 한 줄: 단계 · 크기 · 굵기 · 쓰인 곳 · M3 이름에 대면 ¶ 기입표 줄 수 = 글자 단계 수 ¶ 단계 수를 셌으면 성공 (20분)'],
            ['④', '분석 Frame · 열 그리드', '어디: 레이어 패널 → 오른쪽 Layout guide 칸 ¶ 왜: 캡처(이미지)에는 그리드를 못 깐다 → 캡처를 Frame으로 감싼다 ¶ 레이어 패널 원본 클릭 → Ctrl+Alt+G(Frame selection) ¶ 감싼 Frame 이름 더블클릭 → 분석-원본 ¶ 분석-원본 선택 → 오른쪽 Layout guide 칸 + → 10px 격자가 깔린다 ¶ 생긴 줄 앞 격자 아이콘(Layout guide settings) 클릭 → 창 맨 위 종류 칸 Grid ▾ → Columns ¶ Count 칸 → 4 ¶ Type 칸 Stretch(그대로) → Margin 칸 → 16 · Gutter 칸 → 16 ¶ 그림:grid_settings ¶ 숨기기 · 보이기: Shift+G ¶ 빨간 세로 띠 4개가 보이면 성공 (15분)'],
            ['⑤', '여백 · 시작선 재기', '어디: 캔버스 › 분석-원본 · 앱 기입표 「그리드 재기」 ¶ R → 캡처 왼쪽 끝에서 첫 글자 시작까지 끌기 → 오른쪽 W 칸 숫자 = 바깥 여백 ¶ Layout guide settings 창 Margin 칸 → 이 숫자 ¶ 글자 · 사진의 왼쪽 시작선이 몇 개인지 센다(같은 세로선에서 시작하면 1개) ¶ 띠 안에 맞는 것 · 벗어난 것을 본다 ¶ 잰 사각형은 Delete ¶ 「그리드 재기」 4줄이 차면 성공 (15분)'],
            ['⑥', '재구성-그대로', '어디: 캔버스 › 분석-원본 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 → 이름 재구성-그대로 ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 12 ¶ Padding 칸 좌우 → ⑤에서 잰 바깥 여백 ¶ R → 맨 위 사진 자리(W Fill · H 280, 회색) ¶ ③에서 만든 글자를 위에서부터 하나씩 끌어 넣기(파란 가로선이 보일 때 놓기) ¶ 잘못 들어가면 레이어 패널에서 순서를 끌어 고친다 ¶ 캡처와 같은 순서 · 같은 글자 단계면 성공 (20분)'],
            ['⑦', '재구성-단계줄임', '어디: 캔버스 · Typography 칸 ¶ 재구성-그대로 이름표 클릭 → Ctrl+D → 이름 재구성-단계줄임 ¶ 「글자 단계 표」에서 가장 비슷한 두 단계를 고른다(예: 15 Bold와 16 Bold) ¶ 합칠 글자를 Shift+클릭 → Typography 칸 크기 · 굵기를 남길 단계 값으로 ¶ 대신 굵기나 색(회색)으로 구분이 필요하면 그 칸만 바꾼다 ¶ 글자 단계가 하나 줄었으면 성공 (15분)'],
            ['⑧', '두 장 비교', '어디: 캔버스 · 앱 기입표 「두 안 비교」 ¶ 두 Frame을 나란히 놓는다 ¶ 한 장씩 3초 보고 눈을 돌린 뒤 가격 · 상품 이름 위치가 바로 떠오르는지 ¶ 가족 · 친구가 있으면 한 번 물어본다 ¶ 4줄을 채우면 성공 (10분)']),
    )
    b.out = '글자 단계 표, 분석-원본(열 그리드), 재구성 2장과 비교'
    b.chk = '글자 단계를 하나 줄였을 때 무엇이 좋아지고 무엇이 나빠졌는지 화면을 가리키며 말할 수 있는가.'
    b.why = '열 그리드와 글자 단계는 화면이 정돈돼 보이는 가장 큰 이유다. 실제 앱 화면을 재 보고 단계를 줄여 보면, 내 화면에서 글자 스타일을 몇 개 둘지 근거를 갖고 정할 수 있다.'
    b.guide = ''

def sat_lesson(res):
    steps = [
        '오늘 할 일: Figma 공식 글에서 개발자가 화면에서 보는 것을 찾는다 → 11/24에 만든 삭제 흐름 화면(피그마실습 › 261124_기능연습 페이지)에서 그 값을 직접 읽어 8줄 체크리스트를 채운다 → 파일에 있는 값과 아직 안 정한 값을 비교해 ★를 붙인다.\n'
        '왜: 13:20 명세에 이 8줄을 그대로 주석으로 단다. 무료(Starter) 플랜에는 Dev Mode [개발자가 치수 · 코드를 보는 화면]가 없어서 개발자가 볼 값을 내가 직접 적어야 한다.',
        ST(['①', '문서 훑기', '어디: 크롬 ¶ 위 ‘강의·자료’ Guide to Dev Mode 제목 클릭 → 새 탭 ¶ Inspect 절만 읽기 ¶ 자료에서 알아 갈 것: 개발자가 보는 것 — 간격 · 크기, 색, 스타일 · 변수, 내보낼 그림(PNG · SVG), 주석 ¶ 글 위쪽 Who can use this feature 줄에 Starter가 없는 것도 본다 ¶ 개발자가 보는 것 3가지를 말할 수 있으면 성공 (6분)'],
           ['②', '값 읽기', '어디: 피그마실습 › 261124_기능연습 페이지 · 앱 기입표 「체크리스트」 ¶ 치수: 상세 안 삭제 button 클릭 → 오른쪽 W · H 칸 숫자 ¶ 색: 같은 버튼 Fill 칸 hex ¶ 글자: 버튼 안 글자 클릭 → Typography 칸 크기 · 굵기 ¶ 누르면 생기는 일 · 움직임 길이: 버튼 선택 → Prototype 탭 Interactions 칸 연결 줄 클릭 → Action · Animation 칸 값 ¶ 오류 · 빈 상태: 파일에 화면이 없으면 ‘없음 — 정해야 함’ ¶ 누르는 크기: 버튼 H 칸(48 이상이면 ○, Material 권장 48) ¶ 내보낼 그림: 아이콘 · 사진이 없으면 ‘없음’ ¶ 8줄이 다 차면 성공 (12분)'],
           ['③', '★ 표시', '어디: 앱 기입표 ¶ ‘없음 — 정해야 함’ 줄 끝에 ★ ¶ ★ 줄은 13:20 주석에서 정한다 (2분)']),
        '체크리스트\n' + T(['개발자가 찾는 것', '삭제 흐름에서 적을 값'], ['치수', ''], ['색', ''], ['글자 크기 · 굵기', ''], ['누르면 생기는 일', ''],
                         ['움직임 길이', ''], ['오류 · 빈 상태', ''], ['누르는 크기(접근성)', ''], ['내보낼 그림 · 아이콘', '']),
    ]
    return _new('13:00-13:20', '강의', '전달에 필요한 정보', res, steps, '전달 항목 체크리스트', '',
        '개발자가 다시 묻는 것은 대부분 빠진 상태 · 이름 없는 값 · 동작이다. 무엇을 적어야 하는지 먼저 정한다.', '2026-11-28')

def sat_spec():
    steps = [
        '오늘 할 일: 새 페이지 ‘전달’에 삭제 흐름 화면 3장을 복사하고, 직접 만든 annotation [주석] 부품으로 번호 주석 8개를 단다 → 주석만 보고 개발자가 물을 질문이 남는지 본다 → 남은 질문은 주석을 더해 채운다.\n'
        '왜: 개발 전달 명세는 신입 포트폴리오에서 실무 이해를 보여 주는 가장 확실한 증거다. Starter 플랜에는 Figma 주석 기능과 Dev Mode가 없어서, 실무 주석과 같은 모양(번호 + 설명)을 부품으로 만든다.',
        FILE_NOTE3,
        '이미 있는 것: 261124_기능연습 페이지의 상세 · 삭제-확인창 · 목록-삭제됨(11/24에 만듦) · 새로 만드는 것: 페이지 전달, 부품 annotation(안에 badge · number · description), Frame notes',
        '다 만들면\n그림:fp_spec_done',
        ST(['①', '전달 페이지', '어디: 레이어 패널 맨 위 Pages ¶ Pages 옆 + → 이름 전달 → Enter ¶ 261124_기능연습 페이지 클릭 → 상세 · 삭제-확인창 · 목록-삭제됨 이름표를 Shift+클릭 → Ctrl+C ¶ 전달 페이지 클릭 → 빈 곳 클릭 → Ctrl+V ¶ 전달 페이지에 화면 3장이 보이면 성공 (8분)'],
           ['②-1', 'badge (번호 동그라미)', '어디: 캔버스 › 전달 페이지 빈 곳 ¶ T → 빈 곳 클릭 → 1 → Esc ¶ 오른쪽 Typography 칸 크기 → 14 · 굵기 칸 → Bold ¶ Fill 칸 hex 클릭 → FFFFFF → Enter ¶ 레이어 이름 더블클릭 → number ¶ number 선택한 채 Shift+A → 감싼 Frame이 생긴다 ¶ 오른쪽 W 칸 → 24 · H 칸 → 24 ¶ Auto layout 칸 정렬 상자(점 9개) 가운데 점 ¶ Fill 칸 + → hex 3A7D44 · Corner radius 칸 → 12 ¶ 감싼 Frame 이름 → badge ¶ 초록 동그라미 안 흰 1이면 성공 (8분)'],
           ['②-2', 'annotation 부품', '어디: 캔버스 › badge 오른쪽 ¶ T → badge 오른쪽 옆 빈 곳을 한 번 클릭(마우스 오른쪽 버튼 아님) → 설명 입력 → Esc ¶ Typography 칸 크기 → 14 · Line height 칸 → 24 · 정렬 → 왼쪽 ¶ 왜: 줄 높이를 번호 동그라미(24)와 같게 해야 번호와 첫 줄 글자의 가운데가 맞는다 ¶ W 칸 → 260 (글이 길면 줄이 바뀐다) ¶ 레이어 이름 → description ¶ badge · description Shift+클릭 → Shift+A ¶ Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → 8 · 정렬 상자 위 줄 왼쪽 점 ¶ 감싼 Frame 이름 → annotation ¶ Ctrl+Alt+K(Create component) ¶ 그림:fp_annotation ¶ 레이어 패널에 ◆ annotation이 보이면 성공 (6분)'],
           ['③', '글자 속성 2개', '어디: 속성 › 오른쪽 Design 패널 ¶ 레이어 패널 ◆ annotation ▸ → badge ▸ → number 클릭 ¶ 오른쪽 맨 위 Text 칸(글자 1이 보이는 칸)에 마우스 올리기 → 오른쪽 끝 Apply variable/property 아이콘 클릭 ¶ 뜨는 창 Create variable/property → Create 칸 ▾ → Property ¶ Name 칸 → number → Create property ¶ description 글자도 같은 방법 → Name 칸 → description ¶ 아이콘을 못 찾으면: ◆ annotation 클릭 → 오른쪽 Properties 칸 ▾ → Text → Name 입력 → Create property → 글자 레이어 클릭 → 같은 아이콘으로 만든 속성 고르기 ¶ ◆ annotation 클릭 시 Properties 칸에 number · description 2줄이면 성공 (10분)'],
           ['④-1', '주석 8개 (notes)', '어디: 캔버스 › 전달 페이지 ¶ 왼쪽 Assets 탭(Alt+2) → annotation을 화면 3장 오른쪽 빈 곳에 끌어 놓기 ¶ 놓은 것 선택 → Ctrl+D 일곱 번 → 8개 ¶ 8개 Shift+클릭 → Shift+A → Auto layout 칸 방향 Vertical(↓) · Gap 칸 → 12 ¶ 감싼 Frame 이름 → notes ¶ 맨 위 것 클릭 → 오른쪽 Properties 칸 number → 1 · description → 아래 표 1번 문장 ¶ 2~8번도 같은 방법 ¶ notes에 1~8이 차례로 보이면 성공 (25분)'],
           ['④-2', '화면 위 번호', '어디: 캔버스 › 화면 3장 ¶ 아래 표 ‘붙일 곳’ 칸을 본다 ¶ notes 안 annotation 하나 ▸ → badge 클릭 → Ctrl+C ¶ 붙일 화면 이름표 클릭 → Ctrl+V → 표시할 요소 옆으로 끌기 ¶ 줄 사이로 끼어 들어가면: 오른쪽 Position 칸 Absolute position 아이콘(⊹) 켜기 → 다시 끌기 ¶ 붙인 badge 안 숫자 더블클릭 → 번호 입력 ¶ 화면 위 번호와 notes 번호가 같으면 성공 (15분)'],
           ['⑤', '버전 저장', '어디: 캔버스 ¶ Ctrl+Alt+S → 뜨는 창 Title 칸 → 명세 v1 → Save ¶ 파일 이름 옆 ▾ → Show version history → 오른쪽 목록에 명세 v1이 보이면 성공 (3분)'],
           ['⑥', '질문이 남나', '어디: 앱 기입표 「명세 확인」 ¶ 개발자라고 생각하고 주석만 읽는다 ¶ 떠오르는 질문을 적는다(예: 알림이 떠 있을 때 또 지우면?) ¶ 답이 주석에 없으면 notes 마지막 annotation 선택 → Ctrl+D → Properties 칸 number → 9 · description → 답 ¶ 질문마다 번호가 생기면 성공 (10분)']),
        '주석 8개 (값은 13:00 체크리스트에서 읽은 값과 다르면 읽은 값으로)\n' + T(['번호', '붙일 곳', '설명'],
            ['1', '상세 · 삭제 버튼', '[동작] 삭제 → 확인창이 가운데 뜨고 뒤는 어두워진다'],
            ['2', '삭제-확인창 · 취소 버튼', '[동작] 취소 · 확인창 바깥 → 창만 닫히고 안 지워진다'],
            ['3', '삭제-확인창 · 삭제 버튼', '[동작] 삭제 → 목록에서 사라지고 알림이 아래에서 250ms 올라온다'],
            ['4', '목록-삭제됨 · toast', '[조건] 알림은 4초 뒤 아래로 사라진다'],
            ['5', '목록-삭제됨 · 되돌리기', '[동작] 되돌리기 → 지운 할 일이 원래 자리로 돌아온다'],
            ['6', '목록-삭제됨 · 목록 아래 빈 곳', '[조건] 마지막 1개를 지우면 ‘할 일이 없어요’ 문구 (화면은 아직 없다 — 글로만 적는다)'],
            ['7', '상세 · 삭제 버튼', '[접근성] 버튼 높이 48 이상, 글자 16'],
            ['8', '삭제-확인창 · 삭제 버튼', '[접근성] 삭제는 빨간색 + ‘삭제’ 글자 — 색만으로 구분하지 않는다']),
    ]
    return _new('13:20-15:00', '제작', '주석 부품과 명세 페이지 (기능 연습 파일)', [], steps,
        'annotation 부품, 주석 8개가 달린 전달 페이지(명세 v1)', '명세만 읽고 “이 경우엔 어떻게 되나요?”라는 질문이 남지 않는가.',
        '개발 전달 명세는 신입 포트폴리오에서 실무 이해를 보여 주는 가장 확실한 증거다. 작은 흐름 하나로 형식을 먼저 익힌다.', '2026-11-28')

def sat_check():
    steps = [
        '오늘 할 일: 11/24 밤 AI로 만든 삭제 흐름 HTML을 다시 눌러 본다 → HTML에서 움직인 일이 13:20 전달 페이지 주석에 다 적혀 있는지 하나씩 확인한다 → 주석에 없는 동작은 주석을 더하고 명세 v2로 저장한다.\n'
        '용어: 명세 = 13:20에 만든 전달 페이지 전체(화면 3장 + 번호 주석). 주석 = 그 안의 번호 + 설명 하나하나. HTML = 11/24 밤 AI로 만든 파일(할일_삭제흐름.html 또는 1124_AI.html).\n'
        '왜: HTML을 “개발자가 만든 결과”라고 치고, 내 전달 페이지와 맞는지 대 본다. 개발이 끝난 뒤 QA [만든 것을 설명서와 대조하는 점검] 때 하는 일과 같다.',
        ST(['①', 'HTML 다시 눌러 보기', '어디: 크롬 › 11/24 HTML 파일 ¶ 파일 더블클릭 → 크롬에서 열림 ¶ 해 볼 것: 삭제 · 바깥 누르기 · 취소 · 4초 기다리기 · 되돌리기 · 3개 모두 지우기 · 체크박스 ¶ 움직인 일을 하나씩 메모 ¶ 파일이 없으면: AI 채팅창에 13:20 주석 8개를 붙여 “이대로 HTML 1개로 만들어 줘” → 메모장에 붙여 .html로 저장 (10분)'],
           ['②', '주석과 비교', '어디: 앱 기입표 「대조」 ¶ 메모한 동작 한 줄씩 적는다 ¶ 전달 페이지 주석에 그 동작이 있으면 그 번호, 없으면 ‘없음’ ¶ ‘없음’ 줄은 더할 주석 문장을 쓴다 ¶ 예: 체크박스 누르면 완료 표시 → 없음 → [동작] 체크박스 누르면 완료 표시 (이번 범위 아님 — 개발하지 않음) (15분)'],
           ['③', '주석 더하기', '어디: Figma 피그마실습 › 전달 페이지 notes ¶ notes 안 마지막 annotation 선택 → Ctrl+D ¶ 오른쪽 Properties 칸 number → 다음 번호 ¶ description 칸 → 표 ‘추가할 주석’ 문장 ¶ ‘없음’ 줄 수만큼 새 주석이 있으면 성공 (15분)'],
           ['④', '버전 저장', '어디: 캔버스 ¶ Ctrl+Alt+S → Title 칸 → 명세 v2 → Save ¶ 파일 이름 옆 ▾ → Show version history에 명세 v2가 보이면 성공 (5분)']),
        '대조\n' + T(['HTML에서 다르게 움직인 것', '명세에 있었나(번호)', '추가할 주석'], ['확인창이 떠 있는데 뒤 목록이 스크롤됨', '없음', '9 [동작] 확인창이 떠 있는 동안 뒤 화면은 움직이지 않는다'], ['', '', '']),
    ]
    return _new('15:10-16:00', '검증', '전달 페이지 주석 ↔ 11/24 HTML 비교', [], steps, '보완된 명세(v2)',
        '명세만 읽고 “이 경우엔 어떻게 되나요?”라는 질문이 남지 않는가.',
        '실제로 동작하는 것과 비교하면 명세에서 빠진 경우가 드러난다. 실무에서 개발 후 QA 때 하는 일과 같다.', '2026-11-28')

def sun_768():
    steps = [
        '오늘 할 일: 11/24에 만든 목록 · 상세를 태블릿 폭(768) 한 화면에 왼쪽 목록 · 오른쪽 상세로 놓는다 → 폭을 600 · 768 · 900으로 바꿔 본다 → 목록 폭은 그대로이고 상세만 늘고 주는지 비교한다.\n'
        '왜: 실무 화면은 폭이 하나가 아니다. 어느 칸을 고정하고 어느 칸을 늘릴지 정해 두면 어떤 폭에서도 깨지지 않는다. 12/31 CASE01 PC 화면에서 그대로 쓴다.',
        FILE_NOTE3,
        '이미 있는 것: 목록 · 상세 화면(11/24 08:00 ④ · ⑤) · 새로 만드는 것: 화면 Frame 목록-768, 그 안 Frame list · detail',
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['목록-768', 'Horizontal → · Gap 0', '768', '1024', 'list · detail'],
            ['list', 'Vertical ↓ · Gap 8 · Padding 16', '320 (고정)', 'Fill', '제목 · list-item 3개(item-1~3)'],
            ['detail', 'Vertical ↓ · Gap 16 · Padding 24', 'Fill', 'Fill', '제목 · 설명 · 삭제 button']),
        ST(['①', '목록-768 틀', '어디: 캔버스 › 261124_기능연습 페이지 빈 곳 ¶ F → 빈 곳 끌기 ¶ 오른쪽 W 칸 → 768 · H 칸 → 1024 ¶ 레이어 패널 Frame 이름 더블클릭 → 목록-768 → Enter ¶ 선택한 채 Shift+A → 오른쪽 Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → 0 · Padding 칸 → 0 ¶ 틀이 작게 줄어들면: W 칸 768 · H 칸 1024 다시 입력 ¶ 768×1024 빈 틀이 보이면 성공 (10분)'],
           ['②-1', 'list 붙이기', '어디: 레이어 패널 ¶ 목록 ▸ 펼치기 → 제목(할 일) 클릭 → item-3까지 Shift+클릭 → Ctrl+C ¶ 캔버스에서 목록-768 이름표 클릭 → Ctrl+V → 틀 안에 4개가 가로로 들어간다 ¶ 레이어 패널에서 붙인 4개 Shift+클릭 → Shift+A → 4개를 감싼 Frame이 생긴다 ¶ 감싼 Frame 이름 더블클릭 → list → Enter ¶ 왼쪽에 할 일 묶음이 생기면 성공 (8분)'],
           ['②-2', 'list 모양 잡기', '어디: 오른쪽 Design 패널 › Auto layout 칸 ¶ list 선택 → 방향 → Vertical(↓) · Gap 칸 → 8 · Padding 칸 → 16 ¶ W 칸 → 320 (Fixed 고정) ¶ H 칸 ▾ → Fill container ¶ item-1~3 Shift+클릭 → W 칸 ▾ → Fill container ¶ 왜: list는 폭 320으로 고정, 높이만 화면에 맞춘다 ¶ 왼쪽에 폭 320, 할 일 3줄이 세로로 보이면 성공 (12분)'],
           ['③', 'detail', '어디: 레이어 패널 → 오른쪽 Design 패널 ¶ 상세 ▸ 펼치기 → 제목(우유 사기) · 설명 · 삭제 button Shift+클릭 → Ctrl+C ¶ 목록-768 이름표 클릭 → Ctrl+V ¶ 붙인 3개 Shift+클릭 → Shift+A → 감싼 Frame 이름 → detail ¶ Auto layout 칸 방향 → Vertical(↓) · Gap 칸 → 16 · Padding 칸 → 24 ¶ W 칸 ▾ → Fill container · H 칸 ▾ → Fill container ¶ Fill 칸 + → hex 칸 → F7F7F7 → Enter ¶ detail이 list 왼쪽에 있으면: 레이어 패널에서 detail을 list 아래로 끌기 ¶ 왼쪽 할 일 목록 · 오른쪽 회색 상세면 성공 (25분)'],
           ['④', '폭 바꿔 보기', '어디: 오른쪽 W 칸 · 앱 기입표 「폭 확인」 ¶ 목록-768 이름표 클릭 → W 칸 → 600 → Enter ¶ list · detail을 하나씩 클릭해 W 칸 숫자를 기입표에 ¶ 같은 방법으로 768 · 900 ¶ 끝나면 W 칸 768로 되돌리기 ¶ list는 늘 320, detail만 280 → 448 → 580으로 바뀌면 성공 (20분)']),
        '폭 확인\n' + T(['전체 폭', 'list 폭', 'detail 폭'], ['600', '', ''], ['768', '', ''], ['900', '', '']),
    ]
    return _new('15:10-16:40', '제작', '768px 목록+상세 2단 (기능 연습 파일)', ['autolayout'], steps,
        '목록-768 화면, 폭 확인 표', '폭을 바꿨을 때 목록 폭은 320 그대로이고 상세만 늘고 주는가.',
        '실무 화면은 폭이 하나가 아니다. 고정할 칸과 늘릴 칸을 정해 두면 어떤 화면에서도 깨지지 않는다(원래 11/20 블록 내용).', '2026-11-29')

def sun_1280():
    steps = [
        '오늘 할 일: 목록-768을 복제해 1280으로 넓힌다 → 내용 묶음에 최대 폭 960을 주고 12열 그리드로 가운데에 있는지 확인한다 → 768 · 1024 · 1280 세 폭에서 목록 · 상세 폭을 비교한다.\n'
        '왜: PC 화면에서 내용이 끝까지 늘어나면 글줄이 너무 길어 읽기 어렵다. 최대 폭과 열 그리드는 12/31 CASE01 PC 화면에서 그대로 쓴다.',
        '이미 있는 것: 목록-768(15:10에 만듦) · 새로 만드는 것: 화면 Frame 목록-1280, 그 안 Frame content',
        ST(['①', '목록-1280', '어디: 캔버스 › 261124_기능연습 페이지 ¶ 목록-768 이름표 클릭 → Ctrl+D ¶ 복제본 이름 더블클릭 → 목록-1280 → Enter ¶ 오른쪽 W 칸 → 1280 → Enter ¶ 상세만 아주 넓어진 것이 보이면 성공 (5분)'],
           ['②', 'content 최대 폭', '어디: 레이어 패널 → 오른쪽 Design 패널 ¶ 목록-1280 ▸ 펼치기 → list · detail Shift+클릭 → Shift+A ¶ 감싼 Frame 이름 → content ¶ Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → 0 ¶ W 칸 ▾ → Fill container → 다시 W 칸 ▾ → Add max width… → 960 ¶ H 칸 ▾ → Fill container ¶ 목록-1280 이름표 클릭 → Auto layout 칸 정렬 상자(점 9개) 위 줄 가운데 점 ¶ 메뉴 이름이 다르면: W 칸 ▾ 목록에서 max(최대)가 든 항목 ¶ 양옆에 빈 곳, 내용이 가운데 960 폭이면 성공 (20분)'],
           ['③', '12열 그리드', '어디: 오른쪽 Design 패널 › Layout guide 칸 ¶ 목록-1280 선택 → Layout guide 칸 + → 10px 격자가 깔린다 ¶ 생긴 줄 앞 격자 아이콘(Layout guide settings) 클릭 → 창 맨 위 종류 칸 Grid ▾ → Columns ¶ Count 칸 → 12 ¶ Type 칸 Stretch(그대로) → Margin 칸 → 160 · Gutter 칸 → 24 ¶ 왜: Margin 160 = (1280 − 960) ÷ 2. 그리드 바깥 끝이 content 양끝과 겹쳐야 가운데 960이 맞다 ¶ 숨기기 · 보이기: Shift+G ¶ 빨간 세로 띠 12개 양끝이 content 양끝과 겹치면 성공 (10분)'],
           ['④', '세 폭 비교', '어디: 오른쪽 W 칸 · 앱 기입표 「세 폭 비교」 ¶ 768: 목록-768의 list · detail W 칸 숫자 ¶ 1024: 목록-1280 W 칸 → 1024 → list · detail 숫자 → 다시 1280 ¶ 1280: list · detail 숫자, 가운데 정렬 ○ · ✕ ¶ 3줄이 차면 성공 (15분)']),
        '세 폭 비교\n' + T(['화면', '목록 폭', '상세 폭', '가운데 정렬'], ['768', '', '', ''], ['1024(목록-1280 W만 바꿔 보기)', '', '', ''], ['1280', '', '', '']),
    ]
    return _new('16:40-17:30', '제작', '1280px와 너비 전환 (기능 연습 파일)', ['autolayout'], steps,
        '목록-1280 화면, 세 폭 비교 표', '1280에서 내용이 가운데 960 안에 머무는가.',
        'PC 화면에서 글줄이 너무 길면 읽기 어렵다. 최대 폭과 열 그리드는 CASE01 PC 화면(12/31)에서 그대로 쓴다.', '2026-11-29')

# ---------- 11/27 밤 점검: 11/29 오전 · 오후 조사 준비 블록을 순서표로 (시험 정보 전달 · 메모 기록) ----------
def sun_pilot(b):
    # 11/29 13:50 사용자 요청: 프로그램 조작이 아닌 블록은 짧게(카드당 2~4줄)
    b.res = ('nng_pilot',)
    b.steps = (
        '오늘 할 일: 질문지 v1로 가족 · 친구 1명과 연습 인터뷰 30분 → 이상했던 질문에 표시 → 그 질문만 고쳐 v2 문서를 만든다.\n'
        '왜: 진짜 인터뷰(12/1 P1 · 12/2 P2)는 한 번뿐이라 질문을 미리 시험해 본다. 오늘은 P1 · P2에게 묻지 않는다.',
        '상대가 시험 앱을 모르면: 질문 속 ‘시험 정보 · 앱’을 그 사람이 두 곳에 적는 일(예: 회사 일정을 메신저와 엑셀에)로 바꿔 묻는다. 보는 것은 답 내용이 아니라 질문이 잘 통하는지다.',
        ST(['①', '준비', '질문지 v1 문서 · 메모 종이(왼쪽 한 말, 오른쪽 내 생각)를 앞에 둔다 (5분)'],
           ['②', '연습 인터뷰', '첫마디: “말씀해 주시는 거 이름 없이 메모만 해도 괜찮을까요?” ¶ 질문지 순서대로 묻고, 질문 옆에 표시: ? 되물음 · ↓ 한 문장으로 끝남 · ! 내가 길게 설명 ¶ 30분이 되면 마무리 질문으로 (35분)'],
           ['③', '메모 채우기', '끝나자마자 빠진 말을 채운다. 들은 말은 따옴표로 그대로 (10분)'],
           ['④', '기입표', '「파일럿 기록」에 질문마다 걸린 분 · 표시 · 무슨 일이 있었나 (20분)'],
           ['⑤', '질문지 v2', '표시 붙은 질문만 고쳐 문서 ‘CASE01 질문지 v2’로 저장 ¶ 고친 질문마다 「질문 수정 표」 한 줄 ¶ 표시가 없으면 v1이 그대로 v2 (30분)'],
           ['⑥', '관찰 메모 연습', '상대가 휴대폰으로 평소 일 하나(예: 일정 등록)를 하는 것을 2분 보고, 본 행동 · 한 말 · 내 생각을 나눠 적는다. 12/3 관찰 연습 (10분)']),
    )
    b.out = '파일럿 기록, 질문지 v2'
    b.chk = '질문지 v2를 30분 안에 다 물을 수 있는가. 되물은 질문 · 한 문장으로 끝난 질문을 모두 고쳤는가.'
    b.why = '파일럿 없이 진짜 인터뷰에 들어가면 질문이 어렵거나 시간이 모자라 한 번뿐인 기회를 놓친다. 참여자가 2명뿐이라 더 중요하다.'

def sun_prep(b):
    b.steps = (
        '오늘 할 일: P1 · P2와 인터뷰 · 관찰 날짜를 정한다 → 기록 양식을 만든다 → 파일럿 메모 한 장면을 옮겨 칸이 맞는지 본다.\n'
        '왜: 날짜가 정해져야 12/1~12/3 조사가 열린다. 본 것 · 들은 말 · 내 생각을 나눠 적어야 사례에 근거로 쓸 수 있다.',
        '허락: 원장님 · 선생님 2명 참여 허락은 받았다. 메모 허락은 인터뷰 시작할 때 받는다.',
        ST(['①', '날짜 정하기', 'P1 · P2에게: “다음 주 ○요일 수업 없는 시간에 30분 괜찮으세요? 시험 올리시는 모습도 10분쯤 보고 싶어요” ¶ 「세션 일정」 3줄에 적기. 답이 없으면 ‘잠정’ (15분)'],
           ['②', '기록 양식', '구글 시트나 엑셀 새 파일 ‘CASE01 기록 양식’ ¶ 칸 5개: 시각 · 본 행동 · 한 말(그대로) · 내 생각 · 후속 질문 ¶ 탭 3개: P1 인터뷰 · P2 인터뷰 · 관찰 (25분)'],
           ['③', '한 장면 옮겨 보기', '파일럿 메모 한 장면을 양식 한 줄로 옮겨 「기록 양식」에 적는다 ¶ 파일럿을 아직 안 했으면 파일럿 뒤에 (10분)'],
           ['④', '사례 노트', '‘CASE01 사례 노트’ 6장에 날짜 적기 (5분)']),
    )
    b.out = '세션 일정 3개, CASE01 기록 양식'
    b.chk = '인터뷰 2회 · 관찰 1회 날짜가 상대 답으로 정해졌는가(아니면 잠정이라고 적었는가). 기록 양식에서 본 것과 내 생각이 다른 칸인가.'
    b.why = '조사는 날짜가 잡혀야 시작된다. 본 것과 해석을 나눈 양식은 인터뷰 결과를 근거로 쓰는 실무 기본 형식이다.'

def sun_weekly(b):
    b.steps = (
        '오늘 할 일: 실제 시간, 미완료 항목, 다음 주 준비물(기록 양식·동의 안내·기준선 측정표)을 확인한다 → 앱 ‘주간 회고’를 채운다 → 계획한 시간과 실제 걸린 시간을 비교해 다음 주에 줄일 곳 하나를 정한다.\n'
        '왜: 몇 주째 비어 있는 채용 기준 칸은 다음 주에 먼저 채우고, 결정 4줄은 사례 페이지와 면접 답의 뼈대가 된다.',
        '이름 점검: 이번 주는 하지 않는다. 기능 연습 · UI 따라 만들기는 연습 파일이고, 확정판 이름은 12/21 CASE01 키트부터 쓴다. 기입표 ‘이름 점검 결과’ 칸에는 ‘이번 주 없음’이라고 적는다.',
        ST(['①', '시간 돌아보기', '어디: 앱 기입표 「주간 기록」 ¶ 이번 주 블록 중 시간이 넘친 블록과 몇 분 넘쳤는지 ¶ 못 끝낸 것과 언제 할지 (15분)'],
           ['②', '다음 주 준비물', '어디: 앱 기입표 「주간 기록」 ¶ 있는지 하나씩 본다: 질문지 v2(오늘 09:00) · 기록 양식(오늘 13:00) · 선생님께 전할 7가지(11/26) · 기준선 기록(11/27부터 사례 노트 5장) ¶ 없는 것은 언제 만들지 적는다 (15분)'],
           ['③', '주간 회고', '어디: 앱 ‘주간 회고’ ¶ 채용 기준 중 채운 칸 · 빈 칸 ¶ 사례에 쓸 결정 1개를 4줄로: 문제 → 선택지 → 고른 이유 → 결과(예: 11/26 CASE01 주제를 시험 정보 전달로 고른 것) (20분)']),
    )

def rewrite_week(weeks):
    tue = _day(weeks, '2026-11-24'); wed = _day(weeks, '2026-11-25')
    sat = _day(weeks, '2026-11-28'); sun = _day(weeks, '2026-11-29')
    def rep(day, t, nb, extra=False):
        for i, b in enumerate(day.blocks):
            if b.t[:5] == t:
                if extra or getattr(b, 'extra', False): nb.extra = True
                day.blocks[i] = nb; return
        raise KeyError((day.date, t))
    rep(tue, '08:00', tue_proto()); rep(tue, '22:00', tue_ai())
    rep(wed, '08:40', wed_done()); rep(wed, '10:10', wed_undo())
    old = [b for b in sat.blocks if b.t[:5] == '13:00'][0]
    rep(sat, '13:00', sat_lesson(old.res)); rep(sat, '13:20', sat_spec()); rep(sat, '15:10', sat_check())
    rep(sun, '15:10', sun_768()); rep(sun, '16:40', sun_1280())
    tue.title = '기능 연습 파일 · 삭제 흐름 프로토타입'
    # 11/24 0시 사용자: 참여자 2명 가능, 이직 준비라 지금 포트폴리오 얘기로 허락받기 애매 → 동의를 두 번으로 나눔
    thu = _day(weeks, '2026-11-26')
    for b in thu.blocks:
        if b.t[:5] == '10:10':
            b.steps = thu_consent_steps()
        if b.t[:5] == '08:00':
            b.steps = thu_task_steps(); b.guide = '읽기만 하는 글 자료다.'
        if b.t[:5] == '08:40':
            b.steps = thu_pick_steps()
    fri = _day(weeks, '2026-11-27')
    for b in fri.blocks:
        if b.t[:5] == '08:00':
            b.steps = fri_lesson_steps(); b.guide = '읽기만 하는 글 자료다.'
        if b.t[:5] == '08:30':
            b.steps = fri_plan_steps()
        if b.t[:5] == '10:10':
            b.steps = fri_q_steps()
            b.chk = '“불편하신 점이 있나요?” 같은 일반 질문 대신 “가장 최근 시험을 내셨을 때 무엇부터 하셨어요?”처럼 실제 사례를 묻는가. 질문 수 × 3분이 30분 안인가.'
    s0 = sat.blocks[0]
    if s0.t[:5] == '09:00':
        sat_grid(s0)
    for b in sun.blocks:
        if b.t[:5] == '09:00': sun_pilot(b)
        elif b.t[:5] == '13:00': sun_prep(b)
        elif b.t[:5] == '14:10': sun_weekly(b)


# ---------- 11/24 밤 점검: 11/25 밤 강의 2개 · 11/26 강의 · 동의 블록 ----------
def night_lessons(e1, e2):
    e1.when = '11-25 22:00*'; e2.when = '11-25 22:15*'
    e1.guide = e2.guide = '보면서 메모하는 영상 강의다. 따라 만드는 실습이 아니다.'
    e1.why = '디자인 시스템은 문서가 있어야 남이 쓴다. 문서에 들어갈 항목을 알아 두면 12/21 CASE01 키트에 사용 규칙을 붙일 때 빠뜨리지 않는다.'
    e1.steps = (
        '영상 2개(Documentation 약 6분 · Processes 약 4분)를 보고, 다른 사람이 컴포넌트를 바로 쓰려면 문서에 무엇이 있어야 하는지 메모한다.',
        ST(['①', 'Documentation 영상', '어디: 크롬 › Figma Learn ¶ 위 ‘강의·자료’ 제목 클릭 → 새 탭 ¶ 페이지 안 Documentation 부분 영상 재생 (약 6분) ¶ 기입표 ‘문서에 꼭 있어야 하는 것’ 줄에 영상에서 본 항목 3개 ¶ 3개가 적히면 성공 (7분)'],
           ['②', 'Processes 영상', '어디: 같은 페이지 ¶ Processes 부분 영상 재생 (약 4분) ¶ 기입표 ‘팀이 시스템을 고치고 알리는 순서’ 줄에 한 줄 ¶ 한 줄이 적히면 성공 (5분)'],
           ['③', '내 것에 쓸 곳', '어디: 앱 기입표 ¶ 두 줄의 ‘내 작업 어디에 쓰나’ 칸에 ‘CASE01 키트 button 사용 규칙’처럼 한 줄씩 ¶ 두 칸이 차면 성공 (3분)']),
    )
    e2.why = '실무 팀이 디자인 시스템 파일을 어떻게 나누고 정리하는지 본다. 12/21 CASE01 키트를 새로 만들 때 페이지 · 스타일 · 컴포넌트 정리 기준이 된다.'
    e2.steps = (
        '이 강의는 따라 만드는 실습이 아니다. Habitz 팀이 디자인 시스템 파일을 만드는 과정을 보여 주는 영상(26분 31초)이다. 보면서 기입표를 채운다.',
        '영상 속 이름(Habitz 팀 이름)은 강의 예시 이름이다. 내 파일은 확정판 이름(button · variant=primary · heading/medium 등)을 그대로 쓴다 — 영상을 보고 이름 기준을 바꾸지 않는다.',
        ST(['①', '영상 보며 4줄', '어디: 크롬 › Figma Learn ¶ 위 ‘강의·자료’ 제목 클릭 → 새 탭 → 영상 재생 ¶ 기입표 4줄(페이지 나누기 / 색 · 글자 스타일 / 컴포넌트 이름 / 버튼 종류 · 상태 개수)의 ‘Habitz 팀은 어떻게 했나’ 칸을 보면서 채운다 ¶ 라이브러리 게시(Publish) 부분은 무료 플랜에서 못 쓰니 보기만 ¶ 4칸이 차면 성공 (32분)'],
           ['②', 'CASE01에 가져올 점', '어디: 앱 기입표 ¶ 4줄의 ‘CASE01 키트(12/21)에 가져올 점’ 칸에 한 줄씩 ¶ 이름은 Habitz 이름 대신 확정판 이름으로 적는다 ¶ 4칸이 차면 성공 (10분)'],
           ['③', '파일 열어 보기 (선택)', '어디: YouTube 영상 설명란 ¶ Habitz design system Community file 링크 → Open in Figma ¶ 시간이 남을 때만 (3분)']),
    )

def thu_task_steps():
    return (
        'NN/g 글 2개를 읽는다 → 기입표 3줄로 정리한다 → 인터뷰(말 듣기)와 관찰(직접 보기)을 비교해 CASE01에 쓸 방법을 정한다.',
        '과업 = 사용자가 끝내려는 일 하나(예: 수업 시간 변경 알리기). 시작 계기 · 목표 · 단계 · 끝나는 조건으로 나눠 본다.',
        ST(['①', 'Task Analysis 읽기', '어디: 크롬 › NN/g ¶ 위 ‘강의·자료’ NN/g · Task Analysis 제목 클릭 → 새 탭 ¶ 과업을 무엇으로 나누는지(시작 계기 · 목표 · 단계 등) 나오는 부분 읽기 ¶ 기입표 ‘과업 분석이란’ 줄 채우기 ¶ 한 줄이 적히면 성공 (15분)'],
           ['②', '조사 방법 표 읽기', '어디: 크롬 › NN/g ¶ ‘강의·자료’ UX Research Cheat Sheet 제목 클릭 ¶ 인터뷰(말 듣기)와 관찰(직접 보기)을 각각 언제 쓰는지 찾아 읽기 ¶ 기입표 ‘조사 방법 고르는 기준’ 줄 채우기 ¶ 한 줄이 적히면 성공 (13분)'],
           ['③', 'CASE01에 쓸 방법', '어디: 앱 기입표 ¶ ‘CASE01에 쓸 방법’ 줄에 ‘인터뷰 2회 + 같은 사람 업무 관찰’과 이유 한 줄 ¶ 세 줄이 모두 차면 성공 (12분)']),
    )

def thu_consent_steps():
    return (
        '참여자 목록 · 원장님께 보낼 메시지 · 동의 안내 1쪽을 쓴다 → 상대에게 그대로 보낼 수 있는 문장인지 소리 내어 읽어 본다 → 오늘 메시지를 보낸다. 참여자는 2명 예정이다.',
        CONSENT2,
        ST(['①', '참여자 목록', '어디: 앱 기입표 「참여자 목록」 ¶ 이 업무(수업 일정 변경 전달)를 실제로 하는 사람 2명 + 예비 1명 ¶ 이름 · 연락처는 적지 않고 P1 · P2 · P3 코드와 역할만 ¶ 가능한 시간대(다음 주 12/1~12/6) 한 줄씩 ¶ 3줄이 차면 성공 (10분)'],
           ['②', '원장님께 보낼 메시지', '어디: 앱 기입표 「원장님께 보낼 메시지」 ¶ 물어볼 것 2가지: 인터뷰 · 업무 관찰을 해도 되는지, 피해야 할 시간 · 장소 ¶ 예: “일정 바뀔 때 전달하는 과정을 좀 편하게 바꿔 보려고 해요. 이름 없이 정리해서 제 디자인 공부 자료로도 쓰려고요.” ¶ 이직 얘기와 포트폴리오 공개 허락은 지금 꺼내지 않는다(1월에) ¶ 2줄이 다 차면 성공 (15분)'],
           ['③', '동의 안내 1쪽', '어디: 앱 기입표 「동의 안내 1쪽」 ¶ 5줄(목적 · 기록 방법 · 이름 없이 정리 · 거절해도 됨 · 질문할 곳)을 상대에게 보낼 문장으로 채우기 ¶ 기록 방법 줄: ‘메모로만 기록, 녹음은 하지 않음(원하시면 말씀해 주세요)’ ¶ 5줄이 차면 성공 (20분)'],
           ['④', '보낼 준비', '어디: 휴대폰 메모 ¶ ②의 메시지를 복사해 오늘 안에 보낸다 ¶ 답이 오면 「원장님께 보낼 메시지」 답 칸에 날짜 ¶ 보낸 시각을 적으면 성공 (5분)']),
    )


# ---------- 11/24 23시 사용자: 11/25 블록을 11/24 오전에 미리 끝냄. 문서화 · 전체 흐름이 덜 와닿음 → 11/25 오전을 복습 실습으로 ----------
def wed_review(weeks):
    wed = _day(weeks, '2026-11-25')
    for i, b in enumerate(wed.blocks):          # 이미 한 블록: id 고정(기입 내용 유지), 시간 계산에서 뺌
        b.bid = f'w04d2b{i}'
        b.extra = True
        b.title = '✓ 11/24에 미리 함 · ' + b.title
    wed.blocks = [flow_map(), doc_pages(), doc_test()] + wed.blocks
    for i, b in enumerate(wed.blocks[:3]):
        b.bid = f'w04d2n{i}'
    wed.title = '전체 흐름 · 문서화 다시 잡기'

def flow_map():
    steps = [
        '오늘 할 일: 디자인 일이 처음부터 끝까지 어떤 순서로 가는지 아래 예시 그림으로 본다 → 내가 한 삭제 흐름 작업을 그 흐름에 올려 어느 단계를 건너뛰었는지 찾는다 → CASE01에서 단계마다 만들 문서를 적는다.\n왜: 다음 블록(문서 3장)과 토요일 개발 전달 명세가 이 흐름의 어디에 들어가는지 보려고. 면접 “작업 과정을 설명해 주세요”에 이 그림으로 답한다.',
        '자료(Double Diamond)에서 알아 갈 것은 네 단계 이름과 뜻뿐이다. 옮겨 적을 것은 없다. 다이아몬드가 두 개인 것은 넓혔다 좁혔다를 두 번 하기 때문이다.\n· Discover(넓게 조사): 사용자를 만나 불편한 점을 많이 모은다\n· Define(좁혀서 정하기): 모은 것 중 풀 문제 하나를 정한다\n· Develop(넓게 만들어 보기): 해결 방법을 여러 개 만들고 시험한다\n· Deliver(좁혀서 완성): 잘 되는 것 하나를 다듬어 내보낸다',
        ST(['①', '자료 보기', '어디: 크롬 ¶ 위 ‘강의·자료’ 제목 클릭 → 새 탭 ¶ 영어가 길면: 빈 곳 마우스 오른쪽 → 한국어로 번역 ¶ 다이아몬드 그림과 네 단계 설명만 본다 ¶ 네 단계를 한 줄씩 말할 수 있으면 성공 (10분)'],
           ['②', '예시 보기', '어디: 이 카드 ¶ 그림:flow_example ¶ 단계마다 📄 문서와 👀 읽는 사람을 보며 “이 문서가 없으면 다음 단계 사람이 무엇을 못 하나”를 하나씩 생각한다 ¶ 예: 문제 정의 1장이 없으면 아이디어 단계에서 무엇을 풀지 몰라 엉뚱한 화면을 만든다 (10분)'],
           ['③', '내 작업 대입하기', '어디: 앱 기입표 「단계별 문서」 ¶ 따라 그리지 않는다. 내 작업을 예시 흐름에 올려 본다 ¶ 11/20~11/24 삭제 흐름 작업은 어느 단계를 거쳤나: 화면 완성 → 테스트(AI HTML로 눌러 보기) → 토요일 개발 전달 ¶ 건너뛴 단계는 무엇인가: 조사 · 문제 정의 · 아이디어 — 그래서 “왜 삭제를 이렇게 만들었나”에 근거가 없다 ¶ 기입표 빈 6줄에는 CASE01에서 내가 그 단계에 만들 문서와 읽을 사람을 적는다 (CASE01 날짜: 조사 11/26~ · 테스트 1/4~ · 전달 1/11~) ¶ 8줄이 다 차고 건너뛴 단계를 한 줄로 말할 수 있으면 성공 (25분)'],
           ['④', '가리고 말해 보기', '어디: 기입표 ¶ 예시를 접고 조사부터 출시까지 “이 단계에서는 ○○가 나오고 △△가 읽고 □□를 정한다”를 말해 본다 ¶ 막힌 단계만 예시를 다시 본다 ¶ 8단계를 막힘없이 말하면 성공 (5분)']),
        '단계별 문서\n' + T(['단계', '나오는 문서 · 누가 읽나'],
            ['조사', '인터뷰 메모 · 관찰 기록 → 나와 팀(근거)'],
            ['문제 정의', ''], ['아이디어', ''], ['설계(와이어)', ''], ['화면 완성', ''], ['테스트', ''], ['개발 전달', ''], ['출시 · 측정', '']),
    ]
    b = B('08:00-08:50', '분석', '전체 흐름 한 장 (Double Diamond)', ['double_diamond'], steps,
          out='흐름 한 장(8단계 · 문서 · 날짜)', chk='단계마다 “이 문서를 누가 읽고 무엇을 결정하나”를 말할 수 있는가.')
    b.why = '문서는 따로 노는 숙제가 아니라 다음 단계 사람이 읽고 결정하는 자료다. 흐름 안에서 보면 무엇을 왜 적는지가 잡힌다. 면접의 “작업 과정을 설명해 주세요”에 이 한 장으로 답한다.'
    b.when = '11-25 08:00*'
    return b

def doc_pages():
    steps = [
        '오늘 할 일: 11/24에 만든 삭제 흐름 화면에서 값을 읽어 문서 3장(기초 값 · 부품 · 패턴)을 만든다 → 개발자가 이 문서만 보고 삭제 버튼을 만들 수 있는지 본다 → 디자이너가 보는 칸(언제 쓰나)과 개발자가 보는 칸(숫자)이 나뉘었는지 비교한다.\n왜: 11/24 강의 “문서는 읽는 사람마다 찾는 것이 다르다”를 내 화면으로 직접 만들어 본다. 실무 디자인 시스템 문서가 이 3층(기초 값 → 부품 → 패턴)이고, 12/21 CASE01 키트 문서도 같은 틀로 만든다.',
        '쓰는 파일: Figma ‘피그마실습’ 파일 › 페이지 ‘261124_기능연습’ — 11/24에 만든 목록 · 상세 · 삭제-확인창 · 목록-삭제됨 화면이 있는 곳. 새로 그릴 화면은 없다. 이 화면들에서 값을 읽는다.',
        ST(['①', '예시 보기', '어디: 이 카드 ¶ 그림:doc3_example ¶ 판 3장에 무엇이 들어가는지만 본다. 숫자는 예시라 내 파일 값과 다르다 (5분)'],
           ['②', '흰 판 3장', '어디: 피그마실습 › 261124_기능연습 페이지 오른쪽 빈 곳 ¶ F → 큰 Frame 3개를 나란히 그린다 ¶ 이름: foundation · components · patterns ¶ 모양 · 크기는 예시와 비슷하면 된다 (5분)'],
           ['③', 'foundation', '어디: 내 삭제 흐름 화면 → foundation 판 ¶ 값 찾는 법: 화면에서 그 레이어 클릭 → 오른쪽 Design 패널 숫자를 읽는다 ¶ 색: 삭제 버튼 · 알림 바탕의 Fill 칸 ¶ 글자: 제목 · 본문 · 버튼 글자의 크기 · 굵기 ¶ 간격: 화면 여백(X 칸) · 할 일 줄 사이(Gap 칸) · 버튼 안쪽(Padding 칸) ¶ 모서리: Corner radius 칸 ¶ 판에 T로 적고, 아래 표(앱 기입표)에도 같은 값을 적는다 ¶ 4종류가 다 적히면 성공 (15분)'],
           ['④', 'components', '어디: components 판 ¶ 제목 button ¶ 디자이너 칸 3줄: 언제 쓰나 · 쓰지 않을 때 · ○ 맞는 예 / ✕ 틀린 예 ¶ ○ ✕ 예: 내 삭제 버튼을 Ctrl+C → 판에 Ctrl+V 두 번 → ✕ 쪽 글자만 ‘확인’으로 ¶ 개발자 칸: 상태별 바탕색 · 글자색 · 높이 ¶ 내 파일에 기본 상태만 있으면 누름 · 비활성은 ‘없음’ ¶ 디자이너 칸과 개발자 칸이 나뉘어 보이면 성공 (25분)'],
           ['⑤', 'patterns', '어디: patterns 판 ¶ 제목 삭제 흐름 ¶ 삭제-확인창 · 목록-삭제됨 화면을 Ctrl+C → 판에 Ctrl+V → K 키 누르고 모서리를 끌어 반으로 줄인다 ¶ 규칙 3줄: 언제 확인창을 띄우나 · 알림은 몇 초 어디서 · 되돌리기 후 어디로 ¶ 화면 2장 + 규칙 3줄이 있으면 성공 (15분)']),
        'Foundation에 적을 것\n' + T(['종류', '기능 연습 파일에서 읽은 값'], ['색 (삭제 · 회색 버튼 · 알림 바탕 · 본문 글자)', ''], ['글자 (제목 · 본문 · 버튼)', ''], ['간격 (화면 여백 · 행 사이 · 버튼 안쪽)', ''], ['모서리 (버튼 · 확인창 · 알림)', '']),
    ]
    b = B('08:50-10:00', '제작', '읽는 사람별 문서 3장 (기능 연습 파일)', [], steps,
          out='문서 페이지(Foundation · Components · Patterns)', chk='디자이너 · 개발자 · 새 팀원이 각자 찾는 것을 이 3장에서 30초 안에 찾을 수 있는가.')
    b.why = '문서는 기초 → 부품 → 패턴 순서로 읽힌다. 어제 만든 작은 파일로 세 층을 한 번 끝까지 만들어 보면, 12/21 CASE01 키트 문서가 같은 틀로 바로 나온다.'
    b.when = '11-25 08:50*'
    return b

def doc_test():
    steps = [
        '오늘 할 일: 방금 만든 문서 3장만 보고 새 확인창 1장(수정 취소)을 만든다 → 막힌 곳을 아래 표에 적는다 → 문서에 빠진 규칙을 채우고 v1.1로 저장한다.\n왜: 문서가 잘 됐는지는 원래 화면을 안 보고도 똑같이 만들 수 있는지로 안다. 막힌 곳 = 문서에 빠진 것. 새 팀원이 들어오면 실무에서 똑같이 겪는 일이다.',
        ST(['①', '문서만 보고 만들기', '어디: 피그마실습 › 261124_기능연습 페이지 빈 곳 ¶ 삭제 흐름 화면들은 화면 밖으로 끌어 두어 안 보이게 한다 (문서 3장만 보이게) ¶ 그림:discard_example ¶ 색 · 글자 · 간격 · 모서리를 문서 판에서만 찾아 고른다 ¶ “이건 문서에 없는데?” 하고 막힐 때마다 아래 표에 한 줄 ¶ 확인창 1장이 다 되면 성공 (25분)'],
           ['②', '빈 곳 채우기', '어디: 문서 판 3장 ¶ 표에 적은 줄마다 해당 판에 규칙 한 줄을 추가한다 ¶ 예: 버리기도 되돌릴 수 없는 동작 → components 판 ‘언제 쓰나’에 “버리기에도 빨간 버튼” 추가 ¶ 표의 줄 수만큼 규칙이 늘면 성공 (15분)'],
           ['③', '변경 기록', '어디: 문서 판 옆 ¶ 작은 Frame 이름 changelog → T로 ‘v1.1 · 11/25 · 규칙 ○개 추가 · 이유: 문서만 보고 만들다 막힘’ ¶ Ctrl+Alt+S → Title 칸 문서 v1.1 → Save ¶ 파일 이름 옆 ▾ → Show version history에 문서 v1.1이 보이면 성공 (10분)']),
        '막힌 곳\n' + T(['막힌 곳', '문서에 없던 것', '추가한 규칙'], ['', '', ''], ['', '', ''], ['', '', '']),
    ]
    b = B('10:10-11:00', '검증', '문서만 보고 새 화면 만들기', [], steps,
          out='새 확인창 1장, 보완한 문서 v1.1, 변경 기록', chk='문서만 보고 원래 화면과 같은 규칙으로 만들어졌는가. 다르게 만든 곳은 문서에 없던 것인가.')
    b.why = '문서가 잘 됐는지는 남이 그것만 보고 똑같이 만들 수 있는지로 안다. 실무에서 새 팀원이 들어올 때 그대로 겪는 일이고, 변경 기록은 11/24 강의의 ‘릴리즈’를 작게 해 보는 것이다.'
    b.when = '11-25 10:10*'
    return b

def thu_pick_steps():
    return (
        '학원 업무 후보 3~5개를 표로 적는다 → 빈 칸 없이 채운다 → 기준 3개로 비교해 CASE01에서 다룰 업무 1개를 고른다. 기본 후보는 수업 일정 변경 전달이다.',
        ST(['①', '후보 적기', '어디: 앱 기입표 「업무 후보 비교」 ¶ 내가 아는 직원 업무 3~5개를 ‘후보 업무’ 칸에 ¶ 예시 줄(수업 일정 변경 전달)도 후보로 넣는다 ¶ 3줄 이상이면 성공 (15분)'],
           ['②', '칸 채우기', '어디: 앱 기입표 ¶ 줄마다 담당자 · 빈도 · 쓰는 도구 · 막히는 장면 · 관찰 가능(○ · ✕) ¶ 직접 본 적 없는 칸은 끝에 ‘(추측)’ — 밤 AI 블록에서 질문으로 바꾼다 ¶ 빈 칸이 없으면 성공 (40분)'],
           ['③', '1개 고르기', '어디: 앱 기입표 「고른 업무」 ¶ 기준: 자주 있고 · 내가 직접 볼 수 있고 · 4주 안에 바꿀 수 있는 것 ¶ 고른 업무와 이유 한 줄 ¶ 이유가 기준 3개로 설명되면 성공 (25분)']),
    )


# ---------- 11/25 밤 점검: 11/27 오전 3블록을 순서표로 (조사 계획 · 질문지) ----------
# 11/26 밤 점검: 주제가 ‘시험 정보 전달’로 정해져(11/26) 예시 · 기준선 · 시간(인터뷰 30분 · 관찰 10분)을 맞춤
def fri_lesson_steps():
    return (
        '오늘 할 일: GOV.UK 글 2개를 읽는다 → 기입표 3줄을 채운다 → 조사 질문(내가 알고 싶은 것)과 인터뷰 질문(선생님께 묻는 말)을 한 쌍으로 비교해 적는다.\n'
        '왜: 08:30 조사 계획과 10:10 질문지가 이 구분에서 시작한다. 조사 질문을 그대로 물으면 선생님은 짐작으로 답한다.',
        '예 (주제: 시험 정보 전달)\n' + T(['구분', '예'],
            ['조사 질문 (내가 알고 싶은 것)', '선생님이 시험 앱에 답안지를 안 올리는 때는 언제이고 왜인가'],
            ['인터뷰 질문 (선생님께 묻는 말)', '“가장 최근에 시험을 내신 날, 시험 정보를 어디에 어떻게 올리셨는지 처음부터 말씀해 주세요”']),
        ST(['①', '조사 계획 글 읽기', '어디: 크롬 › GOV.UK ¶ 위 ‘강의·자료’ GOV.UK · Plan user research 제목 클릭 → 새 탭 ¶ 영어가 길면: 페이지 빈 곳 마우스 오른쪽 → 한국어로 번역 ¶ Decide your objectives and approach 절만 읽기 ¶ 자료에서 알아 갈 것: Agree research questions(무엇을 알고 싶은지 먼저 정한다) · Choose relevant research activities(그 답을 얻을 방법을 고른다) ¶ 기입표 ‘조사 질문 vs 인터뷰 질문’ 줄에 위 예처럼 한 쌍 ¶ 한 줄이 적히면 성공 (10분)'],
           ['②', '인터뷰 글 읽기', '어디: 크롬 › GOV.UK ¶ ‘강의·자료’ GOV.UK · Using in-depth interviews 제목 클릭 ¶ Steps to follow 절의 Design the interview · Do the interview만 읽기 ¶ 자료에서 알아 갈 것: 열린 · 중립 질문(“어떻게 하세요?”)으로 묻는다 ¶ 피할 것 2가지: ‘보통 어떻게 해야 하나’ 같은 일반론 묻기, 내가 말을 많이 하기 ¶ 기입표 ‘심층 인터뷰에서 피할 것’ 줄에 이 2가지를 한 줄로 ¶ 두 가지가 적히면 성공 (12분)'],
           ['③', '질문지에 넣을 것', '어디: 앱 기입표 ¶ ‘질문지에 넣을 것’ 줄에 10:10 질문지에 꼭 넣을 것 한 줄 ¶ 예: 가장 최근 시험 하나를 처음부터 끝까지 묻기 ¶ 세 줄이 다 차면 성공 (8분)']),
    )

def fri_plan_steps():
    return (
        '오늘 할 일: 조사 계획 1쪽을 7칸으로 쓴다 → 알고 싶은 것 3개를 인터뷰 · 관찰로 답할 수 있는지 본다 → 기준선 4개마다 무엇을 1로 세는지 정한다.\n'
        '왜: 12/1~12/3 인터뷰 2회 · 관찰이 이 1쪽대로 간다. 사례의 ‘조사 방법’ 단락과 면접 “조사는 어떻게 설계했나요?”의 답이 된다.',
        '주제: 11/26에 고른 ‘시험 정보 전달’ — 선생님이 시험 정보를 중심업무(글자만)와 시험 앱(답안지 이미지) 두 곳에 올려야 해서 한쪽만 올리거나 안 올린다. '
        '기준선 = 바꾸기 전 지금 숫자. 지금 재 둬야 1월에 같은 방법으로 다시 재서 얼마나 나아졌는지 비교할 수 있다.',
        ST(['①', '알고 싶은 것 3개', '어디: 앱 기입표 「조사 계획 1쪽」 ¶ 11/26 「고른 업무」와 프로젝트 문서 ‘CASE01 사례 노트’ 4장 가설 표를 옆에 열어 둔다 ¶ ‘알고 싶은 것’ 칸에 조사 질문 3개 ¶ 예 1: 선생님이 시험 앱에 안 올리는 때와 그 이유 ¶ 예 2: 시험 정보를 두 곳에 올리는 데 실제로 몇 단계 · 몇 분 걸리나 ¶ 예 3: 앱에 올리면 내 일이 얼마나 줄어드는지 선생님이 아나 ¶ 3개 모두 내가 알고 싶은 것(선생님께 그대로 묻는 말이 아님)이면 성공 (25분)'],
           ['②', '대상 · 방법 · 일정', '어디: 앱 기입표 ¶ ‘대상 · 인원’ 칸: 매일 시험을 내는 선생님 2명(11/26 「참여자 목록」 P1 · P2, 예비 P3) ¶ ‘방법’ 칸: 인터뷰 2회(한 번에 30분) + 같은 분이 시험 정보를 올리는 모습 관찰(10분쯤) ¶ 왜: 11/26 원장님께 보낸 메시지의 시간(30분 · 10분)과 같아야 한다 ¶ ‘일정’ 칸: 인터뷰 12/1(P1) · 12/2(P2), 관찰 12/3 ¶ 원장님 답이나 참여자 가능한 시간이 다르면 그 날짜로 ¶ 세 칸이 차면 성공 (20분)'],
           ['③', '기록 · 동의', '어디: 앱 기입표 ¶ ‘기록 방법’ 칸: 메모 — 한 말은 따옴표로 그대로, 본 행동과 내 해석은 칸을 나눔(양식은 11/29에 만든다) ¶ 녹음은 하지 않는다(상대가 먼저 괜찮다고 할 때만) ¶ ‘동의’ 칸: 인터뷰 전 참여 · 이름 없이 메모(11/26 「선생님께 전할 7가지」), 1월에 포트폴리오 공개 허락(원장님) ¶ 두 칸이 차면 성공 (15분)'],
           ['④', '기준선 항목 4개', '어디: 앱 기입표 ¶ 아래 표를 보고 ‘기준선 측정 항목’ 칸에 4개 이름과 1로 세는 기준을 한 줄씩 ¶ 기준선은 내 일(시험지 만들기)에서 잰다 — 오늘부터 매일, 사례 노트 5장 표에 ¶ 11/30 측정표와 12/3 관찰에서도 이 기준 그대로 센다 ¶ 4개 모두 무엇을 1로 세는지 적히면 성공 (25분)'],
           ['⑤', '맞는지 보기', '어디: 앱 기입표 ¶ 알고 싶은 것 3개를 하나씩 보며 ‘방법’ 칸의 인터뷰 · 관찰 · 기준선으로 답을 얻을 수 있는지 본다 ¶ 못 얻는 것은 방법을 더하거나 질문을 바꾼다 ¶ 7칸이 다 차면 성공 (5분)']),
        '기준선 항목\n' + T(['항목', '단위', '1로 세는 기준'],
            ['답안지 없이 온 시험', '건', '그날 시험 중 시험 앱에 답안지 이미지가 없는 시험 1개'],
            ['시험지 1개 만드는 시간', '분', '시험 정보를 처음 연 순간 ~ 프린트가 끝난 순간'],
            ['단계 수', '번', '화면 · 도구에서 한 번 하는 일(예: 문제집 사이트 로그인 1, 교과서 찾기 1)'],
            ['늦게 안 · 늦게 만든 시험', '건', '출근 후 30분 안에 못 만든 시험 1개(학생이 와서야 안 시험 포함)']),
    )

def fri_q_steps():
    return (
        '오늘 할 일: 어젯밤 고친 질문으로 질문지 v1(5단계)을 쓴다 → 소리 내어 읽으며 유도 · 의견 질문을 찾는다 → 평소 의견을 묻는 질문과 최근 실제 사례를 묻는 질문을 비교해 고친다.\n'
        '왜: 12/1 · 12/2 인터뷰에 들고 갈 질문지다. 11/29 파일럿에서 한 번 돌려 보고 v2로 고친다.',
        ST(['①', '질문지 틀', '어디: 문서(Docs · 워드 · 메모장) ¶ 새 문서 이름 CASE01 질문지 v1 ¶ 제목 5개를 차례로: 도입 · 최근 사례 · 막힌 순간 · 우회 방법 · 마무리 ¶ 도입 밑 첫 줄: 11/26 「선생님께 전할 7가지」의 ③ 평가가 아님 문장 ¶ 제목 5개가 보이면 성공 (5분)'],
           ['②', '질문 채우기', '어디: 문서 ¶ 11/26 22:00 「AI 지적 검토」에서 채택한 고친 질문을 맞는 제목 밑에 옮긴다 ¶ 그 표가 비어 있으면: 아래 예시 질문부터 넣는다 ¶ 단계마다 1~3개, 모두 8~10개 ¶ 질문 끝에 괄호로 왜 묻나(예: (실제 단계)) ¶ 모든 질문에 괄호가 붙으면 성공 (25분)'],
           ['③', '질문 고치기', '어디: 문서 · 앱 기입표 「질문 수정 표」 ¶ 질문을 하나씩 소리 내어 읽는다 ¶ 평소 의견: “앱에 올리시나요?” ¶ 유도: “올리기 번거로우시죠?” ¶ 두 개를 한 번에: “언제, 어디에 올리세요?” ¶ 이런 질문이면 수정 표에 한 줄 → “가장 최근 시험을 내셨을 때 어떻게 하셨어요?”처럼 고치고 문서도 바꾼다 ¶ 유도 · 의견 질문이 남지 않으면 성공 (15분)'],
           ['④', '시간 맞추기', '어디: 문서 ¶ 질문 하나에 답 듣는 시간을 3분쯤으로 잡는다 ¶ 합계가 30분 안인지 본다(원장님께 말한 시간) ¶ 넘치면 우회 방법 · 막힌 순간 중 겹치는 질문부터 뺀다 ¶ 질문 수 × 3분이 30분 안이면 성공 (5분)']),
        '질문 예\n' + T(['단계', '질문 예', '왜 묻나'],
            ['도입', '“맡고 계신 반과 하루 수업 흐름을 간단히 말씀해 주세요”', '맥락'],
            ['최근 사례', '“가장 최근에 시험을 내신 날, 시험 정보를 어디에 어떻게 올리셨는지 처음부터 말씀해 주세요”', '실제 단계'],
            ['최근 사례', '“그날 답안지는 어떻게 하셨어요?”', '시험 앱 쓰는 정도'],
            ['막힌 순간', '“그중 시간이 오래 걸린 곳은요?”', '문제 지점'],
            ['우회 방법', '“앱에 못 올리신 날은 어떻게 하셨어요?”', '숨은 비용'],
            ['마무리', '“제가 안 여쭤본 중요한 게 있을까요?”', '놓친 것']),
    )


# ---------- 11/26 09:50 사용자: 동의 받을 때 정확히 무엇을 말하는지 몰라서 → 그대로 말할 문장으로 다시 씀 ----------
def consent_block(weeks):
    thu = _day(weeks, '2026-11-26')
    for b in thu.blocks:
        if b.t[:5] != '10:10':
            continue
        b.steps = (
            '오늘 할 일은 셋이다: 참여자 2명(+예비 1명) 정하기 → 원장님께 허락 메시지 보내기 → 선생님께 전할 7가지 준비. 주제는 오늘 고른 ‘시험 정보 전달’(시험 앱 · 중심업무에 시험 올리기)이다.',
            '동의는 두 번 받는다. ① 지금(인터뷰 · 관찰 전): 원장님 허락 + 선생님 참여 동의. ② 1월 마무리 때: 결과 화면을 포트폴리오에 써도 되는지 원장님께. 이직 얘기는 하지 않아도 된다 — 아래 문장은 모두 사실이라 그대로 말해도 된다.',
            '순서표\n' + ST(
                ['①', '참여자 고르기', '어디: 앱 기입표 「참여자 목록」 ¶ 매일 시험을 내는 선생님 중 2명 + 예비 1명 ¶ 가장 좋은 조합: 앱에 잘 올리는 분 1명 + 중심업무에만 적거나 안 올리는 분 1명(이유가 다를수록 배울 게 많다) ¶ 이름 대신 P1 · P2 · P3, 역할 · 앱 사용 정도만 적기 ¶ 3줄이 차면 성공 (10분)'],
                ['②', '원장님께 메시지', '어디: 휴대폰 메신저 + 앱 기입표 「원장님께 보낸 메시지」 ¶ 아래 ‘원장님께’ 예시를 내 말투로 고쳐 오늘 보낸다 ¶ 보낸 문장 · 답을 기입표에 ¶ 보낸 시각을 적으면 성공 (15분)'],
                ['③', '선생님께 전할 말', '어디: 앱 기입표 「선생님께 전할 7가지」 ¶ 아래 ‘선생님께’ 7가지를 내 말투로 한 줄씩 ¶ 소리 내어 1분 안에 말할 수 있으면 성공 ¶ 실제로 묻는 건 원장님 답을 받은 뒤(내일이나 다음 주 초) (20분)'],
                ['④', '동의 받는 법 정하기', '어디: 휴대폰 메모 ¶ 말로 전한 뒤 “괜찮으시면 그렇다고만 해 주세요”로 확인 → 그 자리에서 날짜 · 방법(말로 · 메시지)을 「참여자 목록」 동의 ① 칸에 ¶ 메시지로 받으면 그 메시지가 기록이 된다 (5분)']),
            '원장님께 (예시 · 메신저로 그대로 보내도 되는 문장)\n“원장님, 시험 앱이랑 중심업무에 시험 올리는 과정을 선생님들이 더 편하게 쓰실 수 있게 바꿔 보려고 합니다. 다음 주에 선생님 두 분께 30분 정도 평소에 시험을 어떻게 올리시는지 여쭤보고, 실제로 올리시는 모습을 10분 정도 옆에서 보려고 해요. 수업 없는 시간에만 하고, 이름 없이 메모로만 정리합니다. 진행해도 될까요? 피해야 할 시간이 있으면 알려 주세요.”',
            '선생님께 (7가지 · 말로 1분)\n' + T(['항목', '예시 문장'],
                ['① 목적', '“시험 앱이랑 중심업무에 시험 올리는 걸 더 편하게 바꿔 보려고 해요.”'],
                ['② 하는 일 · 시간', '“평소에 시험을 어떻게 올리시는지 30분 정도 여쭤보고, 실제로 올리시는 모습을 10분 정도 옆에서 볼게요. 수업 없으실 때 편한 시간으로요.”'],
                ['③ 평가가 아님', '“선생님이 잘하시는지 보는 게 아니라 앱이 불편한 곳을 찾는 거예요. 안 올리셨던 이유를 들으면 오히려 큰 도움이 돼요.”'],
                ['④ 기록 방법', '“제가 메모로만 적고 녹음은 안 해요. 이름 대신 번호로 적어요.”'],
                ['⑤ 어디에 쓰나', '“앱을 고치는 데 쓰고, 이름 없이 제 디자인 공부 자료로도 정리할 거예요.”'],
                ['⑥ 거절 · 중단 자유', '“싫으시면 안 하셔도 되고, 하다가 그만두셔도, 답하기 싫은 건 넘기셔도 괜찮아요. 전혀 불편하게 생각 안 해요.”'],
                ['⑦ 물어볼 곳', '“궁금한 거 있으시면 언제든 저한테 물어봐 주세요.”']),
            '왜 ③을 꼭 말하나: 앱을 만든 사람이 나라서, 선생님은 “안 올린 걸 혼내려나” 하고 좋은 말만 할 수 있다. 평가가 아니라고 먼저 말해야 진짜 이유를 듣는다.',
        )
        b.out = '참여자 목록(P1~P3), 원장님 메시지(보냄), 선생님께 전할 7가지'
        b.chk = '7가지를 1분 안에 말할 수 있는가. 상대가 거절해도 된다는 것을 분명히 들었는가.'


# ---------- 11/28 밤 점검: 11/30 오전 3블록을 CASE01 ‘시험 정보 전달’ · 기준선 4개(11/27)로 다시 씀 ----------
BASE4 = T(['항목', '단위', '1로 세는 기준'],
    ['답안지 없이 온 시험', '건', '그날 시험 중 시험 앱에 답안지 이미지가 없는 시험 1개'],
    ['시험지 1개 만드는 시간', '분', '시험 정보를 처음 연 순간 ~ 프린트가 끝난 순간'],
    ['단계 수', '번', '화면 · 도구에서 한 번 하는 일(예: 문제집 사이트 로그인 1, 교과서 찾기 1)'],
    ['늦게 안 · 늦게 만든 시험', '건', '출근 후 30분 안에 못 만든 시험 1개(학생이 와서야 안 시험 포함)'])

def mon_observe(b):
    b.res = ('nng_ci',)
    b.guide = '읽기만 하는 글 자료다(영상 없음 · 읽기 약 10분).'
    b.fig = ''
    b.steps = (
        '오늘 할 일: NN/g 글에서 관찰 중 언제 지켜보고 언제 묻는지 읽는다 → 아래 예시 관찰 메모로 맞게 이해했는지 확인한다 → 이번 주 세션의 ‘올리는 모습 보기’ 10분(오늘 13:30 P1 · 내일 P2)에서는 언제 묻고 언제 지켜볼지 정한다.\n'
        '왜: 관찰 중에 자꾸 물으면 선생님이 평소와 다르게 일하고 올리는 시간도 늘어난다. 이번 주 세션 메모와 면접 “조사는 어떻게 했나요?” 답에 쓴다.',
        '용어: 맥락 질문(Contextual Inquiry) = 일하는 자리에서 지켜보다가 궁금한 순간에 묻는 방법 · 직접 관찰 = 거의 묻지 않고 지켜만 보는 방법(일을 끊으면 안 될 때).',
        '자료에서 알아 갈 것: ① 언제 멈추고 묻나 ② 상대가 지금 끊기 곤란할 때는 어떻게 하나 ③ 끝날 때 무엇을 하나.',
        ST(['①', '글 읽기', '어디: 크롬 › NN/g ¶ 위 ‘강의·자료’ NN/g · Contextual Inquiry 제목 클릭 → 새 탭 ¶ How to Conduct Contextual Inquiry 절의 4-Part Session Structure로 내려간다 ¶ 3. The contextual interview · 4. The wrapup 두 부분만 읽는다 ¶ 영어가 길면: 페이지 빈 곳에서 마우스 오른쪽 버튼 → 한국어로 번역 ¶ 알아 갈 것 ①②③의 답을 찾으면 성공 (15분)'],
           ['②', '예시로 확인', '어디: 이 카드의 예시 그림 ¶ 그림:observe_example ¶ ‘지켜봄’ 줄과 ‘물어봄’ 줄이 어떻게 다른지 본다 ¶ 예시를 손으로 가리고 “언제 물었고 왜 그때였나”를 소리 내어 말해 본다 ¶ 막힘없이 말하면 성공 (7분)'],
           ['③', '내 관찰에 대입', '어디: 앱 기입표 「관찰 계획」 ¶ 오늘 13:30 P1 세션 ③을 떠올린다: 선생님이 수업 없는 시간에 답안지를 올리는 10분 ¶ 4줄마다 ‘이번 주 세션에서는’ 칸에 어떻게 할지 한 줄 ¶ 예: 올리는 중에는 묻지 않고 ?만 적는다 → 저장을 누른 뒤 묻는다 ¶ 왜: 중간에 물으면 올리는 시간이 늘어 08:40에 만드는 기준선 숫자가 틀어진다 ¶ 4줄이 차면 성공 (13분)'],
           ['④', '궁금한 것 표시법', '지켜보다 궁금한 것은 메모 그 줄 끝에 ?를 붙인다 → 올리기가 끝난 뒤 ? 붙은 줄만 묻는다 ¶ 11/29에 만든 ‘CASE01 기록 양식’에 후속 질문 칸이 있으면 거기에 적는다 (5분)']),
        '읽고 나서 맞춰 보기 (글에 있는 내용)\n' + T(['알아 갈 것', '글에 나온 답'],
            ['① 언제 멈추고 묻나', '이해 안 되는 행동을 했을 때, 내 해석이 맞는지 확인하고 싶을 때. 너무 자주 확인하면 행동이 바뀐다'],
            ['② 지금 끊기 곤란할 때', '상대가 “지금은 곤란”하다고 말하고 하던 일을 계속, 좋은 때 묻는다. 끊으면 안 되는 일은 거의 묻지 않는 직접 관찰'],
            ['③ 끝날 때', '메모를 보며 내가 이해한 과정을 말하고 맞는지 상대에게 확인한다']),
    )
    b.out = '관찰 계획 4줄'
    b.chk = '이번 주 세션의 올리는 모습 보기(10분)에서 언제 묻고 언제 지켜볼지 내 상황에 맞게 정했는가.'
    b.why = '관찰 중 끼어들면 상대가 평소와 다르게 일한다. 언제 묻고 언제 지켜볼지 미리 정해야 실제 모습과 정확한 시간을 볼 수 있다.'

def mon_baseline(b):
    b.fig = ''
    b.steps = (
        '오늘 할 일: 11/27에 정한 기준선 4개로 스프레드시트 측정표를 만든다 → 사례 노트 5장에 적은 날(없으면 오늘 일)을 한 줄 넣어 칸이 맞는지 확인한다 → 내 일 탭과 관찰(올리기) 탭의 ‘단계 수’가 같은 기준인지 비교한다.\n'
        '왜: 기준선 = 바꾸기 전 지금 숫자. 같은 표로 1월 출시 뒤 다시 재야 ‘답안지 없이 온 시험 ○건 → ○건’처럼 결과를 숫자로 말할 수 있다(사례 결과 단락 · 면접 답). 12/3 밤에는 이 표로 계산 HTML을 만든다.',
        '이미 있는 것: 기준선 4개와 1로 세는 기준(11/27 08:30 「조사 계획 1쪽」 ‘기준선 측정 항목’ 줄) · 프로젝트 문서 ‘CASE01 사례 노트’ 5장 표 · 새로 만드는 것: 스프레드시트 CASE01 기준선 측정표(탭 4개: 정의 · 내 일(매일) · 관찰(올리기) · 관찰(동료))',
        '그림:baseline_sheet',
        '기준선 4개 (11/27에 정한 것 — 기입표에 다르게 적었으면 내가 적은 것을 쓴다)\n' + BASE4,
        ST(['①', '정의 탭', '어디: 구글 시트 또는 엑셀 ¶ 새 파일 이름 CASE01 기준선 측정표 ¶ 아래 첫 탭 이름 더블클릭 → 정의 ¶ 1행 3칸: 항목 · 단위 · 1로 세는 기준 ¶ 11/27 기입표의 4개를 한 줄씩 옮긴다(안 적었으면 위 표) ¶ 왜: 1월에 다시 잴 때 이 탭만 보고 같은 방법으로 센다 ¶ 4줄이 보이면 성공 (15분)'],
           ['②', '내 일(매일) 탭', '어디: 같은 파일 › 아래 탭 줄의 + ¶ 탭 이름 → 내 일(매일) ¶ 1행 칸: 날짜 · 그날 시험 수 · 답안지 없이 온 시험 · 1개 시간(답안지 있음) · 1개 시간(답안지 없음) · 단계 수(답안지 없음) · 늦게 안 · 만든 시험 · 메모 ¶ 왜: 사례 노트 2장처럼 답안지가 있으면 3단계, 없으면 7단계 — 차이를 보려고 시간을 나눠 잰다 ¶ 8칸이 보이면 성공 (15분)'],
           ['③', '첫 줄 넣어 보기', '어디: 내 일(매일) 탭 · 프로젝트 문서 ‘CASE01 사례 노트’ 5장 ¶ 사례 노트 5장에 적은 날을 한 줄씩 옮긴다 ¶ 적은 날이 없으면: 지난 금요일(11/27)을 기억나는 만큼 적고 메모 칸에 ‘기억으로 적음’ ¶ 그것도 어려우면 빈 줄로 두고 오늘 일하면서 첫 줄을 채운다 ¶ 어느 칸에 넣을지 헷갈린 숫자가 있으면 정의 탭 기준을 더 자세히 고친다 ¶ 한 줄이 차거나 오늘 채울 줄이 준비되면 성공 (15분)'],
           ['④', '관찰 탭 2개', '어디: 같은 파일 › 탭 줄의 + ¶ 탭 이름 → 관찰(올리기) — 이번 주 P1 · P2 세션에서 선생님이 올리는 10분을 적는 곳 ¶ 1행 칸: 시각 · 한 일(단계) · 쓴 도구(중심업무 · 시험 앱 · 카메라 · 메신저) · 도구 바뀜(○) · 멈춤 · 다시 물음 · 메모 ¶ 맨 아래 합계 줄: 걸린 시간 · 단계 수 · 도구 바뀐 횟수 · 올린 곳(중심업무 ○✕ · 시험 앱 ○✕) ¶ 정의 탭에 한 줄 더: 관찰 올리는 시간 = 선생님이 시험 정보를 올리려고 첫 프로그램을 연 순간 ~ 마지막 저장을 누른 순간 ¶ 왜: 사례 노트 4장 가설 ‘업로드가 수업 사이에 번거롭다’를 시간 · 단계로 확인한다 ¶ 탭 하나 더: 내 일(매일) 탭 이름에서 마우스 오른쪽 버튼 → 복사(구글 시트 Duplicate · 엑셀 이동/복사 → 복사본 만들기) → 이름 관찰(동료) ¶ 왜: 수요일 P3 동료 관찰의 시험별 숫자를 내 일과 같은 칸으로 적어 비교한다 ¶ 관찰(올리기) 7칸 · 합계 줄과 관찰(동료) 탭이 보이면 성공 (20분)'],
           ['⑤', '두 탭 비교 · 기입', '어디: 앱 기입표 「기준선 측정표」 ¶ 내 일 탭과 관찰(올리기) 탭의 단계 수가 같은 기준(화면 · 도구에서 한 번 하는 일)인지 본다 → 다르면 정의 탭에 맞춘다 ¶ 기입표 6줄마다 1로 세는 기준 · 어느 탭 · 첫 값(없으면 비움) ¶ 6줄이 차면 성공 (15분)']),
    )
    b.out = 'CASE01 기준선 측정표(정의 · 내 일 · 관찰 탭 2개)'
    b.chk = '4개 항목과 관찰 2개 모두 시작과 끝, 무엇을 1로 세는지 적혀 있는가. 1월에 이 표만 보고 똑같이 다시 잴 수 있는가.'
    b.why = '“무엇을 보면 1로 센다”를 미리 정하지 않으면 잴 때마다 기준이 달라져 개선 전후를 비교할 수 없다.'

def mon_kit(b):
    b.res = ('gov_notes',)
    b.guide = '읽기만 하는 글 자료다(영상 없음). 녹음 · 영상 절은 읽지 않는다.'
    b.steps = (
        '오늘 할 일: 12/1 P1 인터뷰 · 12/2 P2 인터뷰 · 12/3 관찰에 들고 갈 것을 하나씩 준비한다 → 참여자에게 날짜를 다시 확인한다 → 준비물 목록과 실제로 손에 있는 것을 비교해 빠진 것을 오늘 채운다.\n'
        '왜: 참여자가 2명뿐이라 준비물 하나가 빠지면 다시 잡기 어려운 인터뷰를 놓친다.',
        '이미 있는 것: 질문지 v2(11/29 09:00) · CASE01 기록 양식 · 세션 일정(11/29 13:00) · 선생님께 전할 7가지 · 동의 안내 1쪽(11/26) · 기준선 측정표(오늘 08:40) · 새로 만드는 것: 없음(출력 · 메시지만)',
        '자료에서 알아 갈 것: 메모를 시작하기 전에 동의부터 받는다 · 메모는 내 해석보다 본 것 위주로 쓴다 · 이름 · 장소 같은 개인정보는 처음부터 적지 않는다.',
        ST(['①', '자료 읽기', '어디: 크롬 › GOV.UK ¶ 위 ‘강의·자료’ GOV.UK · Taking notes 제목 클릭 → 새 탭 ¶ Privacy and consent · Taking notes 두 절만 읽는다 ¶ 알아 갈 것 3가지를 글에서 찾으면 성공 (10분)'],
           ['②', '날짜 다시 확인', '어디: 휴대폰 메신저 · 앱 기입표 「세션 준비물 점검」 ¶ 11/29 「세션 일정」을 보고 P1에게: “내일(12/1) ○시 30분 인터뷰 그대로 괜찮으세요? 이름 없이 메모로만 정리해요.” ¶ P2에게도 12/2로 같은 문장 ¶ 관찰(12/3)할 선생님께: “12/3 시험 올리실 때 10분만 옆에서 봐도 될까요? 그때는 거의 말 걸지 않을게요.” ¶ 잠정이던 날짜는 오늘 확정한다 ¶ 원장님 답이 아직 없으면: 오늘 직접 여쭙고, 안 되면 날짜를 하루씩 미뤄 기입표 메모 칸에 적는다 ¶ 세 세션(P1 · P2 · 관찰) 모두 보낸 시각이 적히면 성공 (10분)'],
           ['③', '동의 안내', '어디: 앱 기입표(11/26 「동의 안내 1쪽」) · 휴대폰 메모 ¶ 기록 방법 줄이 ‘메모로만, 녹음 안 함’인지 본다 ¶ 인터뷰 시작 전에 보여 드릴 수 있게 휴대폰 메모에 붙여 두거나 1장 출력 ¶ 왜: 동의는 메모를 시작하기 전에 받는다 ¶ 바로 꺼낼 수 있으면 성공 (8분)'],
           ['④', '질문지 · 양식 출력', '어디: 프린터 또는 노트북 ¶ 질문지 v2를 2부(P1 · P2) 출력 ¶ 기록 양식: 종이면 P1 인터뷰 · P2 인터뷰 · 관찰 3장 출력, 노트북이면 탭 3개가 열리는지 본다 ¶ 관찰용으로 기준선 측정표 관찰(12/3) 탭도 1장 출력 ¶ 종이마다 맨 위에 코드 · 날짜 · 회차(예: P1 · 12/1 · 1회) ¶ 왜: 이름 대신 코드를 써야 개인정보가 남지 않는다 ¶ 출력물에 코드가 다 적히면 성공 (12분)'],
           ['⑤', '마지막 점검', '어디: 앱 기입표 「세션 준비물 점검」 ¶ 줄마다 ○ · ✕ ¶ ✕인 줄은 언제 채울지 한 줄 ¶ 펜 2개 · 시각을 볼 시계(휴대폰) 챙기기 ¶ 모든 줄이 ○이거나 채울 날이 적히면 성공 (10분)']),
    )
    b.out = '세션 준비물 점검 완료, 날짜 확인 메시지'
    b.chk = '12/1~12/3 세 세션 날짜를 상대에게 다시 확인했는가. 질문지 · 기록 양식 · 동의 안내가 모두 손에 있는가.'

def mon_prep(weeks):
    mon = _day(weeks, '2026-11-30')
    for b in mon.blocks:
        if b.t[:5] == '08:00': mon_observe(b)
        elif b.t[:5] == '08:40': mon_baseline(b)
        elif b.t[:5] == '10:10': mon_kit(b)


# ---------- 11/29 15:40 사용자: 5주차(11/30~12/6) 블록이 실제와 안 맞음 ----------
# 사용자는 13:00 출근. 인터뷰 · 관찰은 근무 중(선생님 수업 없는 시간)에만 할 수 있다 → 근무 중 세션은 extra 블록,
# 오전 08~11시(집)는 어제 세션 정리 · 분석 · 다음 세션 준비로 꽉 채운다. 주제는 '시험 정보 전달'(시험 앱 · 중심업무) — 학부모 · 카톡 · 수업 변경 예시는 쓰지 않는다.
MEMO_T = lambda: T(['시각', '본 것(행동)', '한 말(그대로)', '내 생각(따로)'],
                   ['13:42', '중심업무를 먼저 열고 범위를 텍스트로 적음', '“여기다 쓰면 다 된 줄 알았어요”', '앱에 또 올려야 하는 걸 모름?'])
ROUTE = '세션 날짜가 이 순서와 다르면, 세션 다음 날 아침에 그 사람 정리 블록을 하면 된다(순서만 바꿈).'

def _sess(t, title, steps, out, why, date):
    b = _new(t, '조사', title, [], steps, out, '한 말은 따옴표로 그대로, 본 것과 내 생각을 나눠 적었는가.', why, date)
    b.extra = True
    return b

def teacher_session(code, date):
    steps = [
        f'오늘 할 일: {code} 선생님과 30분 이야기 + 답안지 올리는 모습 10분 보기 → 한 말은 따옴표로 그대로 메모 → 시험 앱에 올린 날과 안 올린 날이 무엇이 달랐는지 비교해 듣는다.\n'
        '왜: 사례 노트 4장 가설(이중 작업 · 번거로움 · 좋은 점을 모름 · 낯섦) 중 무엇이 맞는지 가릴 첫 근거다. 사례 페이지 조사 단락과 면접 “조사는 어떻게 했나요?” 답에 쓴다.',
        f'근무 중 · 선생님 수업 없는 시간에 한다. {code} = 선생님(기록에는 이름 대신 번호). 휴대폰에 메모 양식(11/30 10:10에 준비한 것)을 열어 둔다. 녹음은 하지 않는다.',
        ROUTE,
        ST(['①', '시작 (2분)', '11/26에 준비한 ‘선생님께 전할 7가지’를 말하고 “괜찮으시면 그렇다고만 해 주세요” → 동의 시각을 메모 맨 위에'],
           ['②', '이야기 (15분)', '질문지 v2(11/29)가 있으면 그것으로, 없으면 아래 질문 5개를 순서대로 ¶ 답이 짧으면 “그때 어떻게 하셨어요?”로 한 번 더'],
           ['③', '올리는 모습 보기 (10분)', '“다음 시험 답안지를 평소처럼 올려 주세요” → 묻지 않고 지켜보며 시작 · 끝 시각, 연 화면, 멈춘 곳을 적는다 ¶ 지금 올릴 답안지가 없으면: “지난번에 올리신 것처럼 화면만 열어서 보여 주세요” ¶ 궁금한 것은 줄 끝에 ?만 붙이고 끝난 뒤에 “아까 ○○에서 멈추신 건 왜예요?”'],
           ['④', '끝 (3분)', '“제가 안 여쭤봤는데 하고 싶은 말 있으세요?” → 감사 ¶ 끝나고 10분 안에 빠진 말을 메모에 채운다']),
        '질문 5개\n' + T(['순서', '질문'],
           ['1', '“최근에 시험 앱에 답안지를 올리셨던 날 떠올려 주세요. 언제, 무엇으로(폰 · PC) 올리셨어요?”'],
           ['2', '“그날은 어떻게 올리게 됐어요?”'],
           ['3', '“중심업무에만 적거나 아무 데도 안 올리셨던 날은요? 그날은 뭐가 달랐어요?”'],
           ['4', '“두 군데(중심업무 · 시험 앱)에 적는 건 어떠세요? 하나만 한다면 어디에, 왜요?”'],
           ['5', '“올리실 때 가장 귀찮은 단계가 어디예요?”']),
        '메모 양식 (휴대폰 메모에 그대로)\n' + MEMO_T(),
    ]
    return _sess('13:30-14:00', f'근무 중 · 인터뷰 {code} (선생님 · 30분)', steps, f'{code} 현장 메모, 올리는 모습 시각 · 단계',
                 '“왜 안 올리세요?”가 아니라 올린 날과 안 올린 날을 비교해야 상황 때문인지 사람 때문인지 보인다. 올리는 모습을 직접 보면 말로는 안 나오는 막힘이 보인다.', date)

def colleague_session(date):
    steps = [
        '오늘 할 일: 동료(P3)가 시험지를 만드는 30분을 옆에서 보며 시험마다 걸린 분 · 단계를 적는다 → 질문 10분 → 답안지가 있는 시험과 없는 시험의 시간을 비교한다.\n'
        '왜: 내 불편이 나만의 것이 아니라는 두 번째 근거다. 기준선 측정표 관찰(동료) 탭 숫자가 된다.',
        '근무 중 · 동료가 시험지를 만드는 시간에 옆에서 본다. P3 = 같은 역할의 동료(기록에는 번호만). 녹음은 하지 않는다.',
        ROUTE,
        ST(['①', '시작 (2분)', '7가지 중 ①③④⑤⑥을 말하고 동의 → 메모 맨 위에 시각'],
           ['②', '보기 (30분)', '묻지 않고 지켜본다 ¶ 시험 하나마다 아래 표 한 줄: 답안지 있었나 · 걸린 분 · 연 사이트 · 다시 물은 사람'],
           ['③', '질문 (10분)', '“답안지가 없을 때 어떻게 하세요?” ¶ “시간이 제일 많이 드는 때가 언제예요?” ¶ “선생님께 따로 물어보는 건 어떤 경우예요?” ¶ 끝나고 10분 안에 메모 보충']),
        '시험별 기록\n' + T(['시험', '답안지(앱)', '걸린 분', '연 곳 · 단계', '다시 물은 사람'], ['1', '없음', '9', '중심업무 → 문제집 사이트 5단계 → 엑셀', '없음']),
    ]
    return _sess('13:30-14:10', '근무 중 · 관찰 P3 (동료 · 시험지 만들기 40분)', steps, 'P3 시험별 기록, 질문 답',
                 '내가 겪는 불편이 나만의 것인지 시험지 담당 모두의 것인지 확인한다. 동료의 실제 시간 · 단계가 기준선의 두 번째 근거가 된다.', date)

def followup_session(date):
    steps = ['오늘 할 일: 오늘 10:10 ‘빈 곳 찾기’에서 만든 후속 질문을 선생님 · 동료께 3~5분씩 묻는다 → 답을 그대로 적는다 → 앞서 들은 말과 같은지 다른지 본다.\n'
             '왜: 근거가 빈 단계를 채워야 다음 주 문제 정의가 추측이 아니라 근거로 선다.',
             '근무 중 · 선생님 · 동료께 각 3~5분. 오늘 10:10에 적은 후속 질문만 묻는다.',
             ST(['①', '묻기', '“지난번에 ○○라고 하셨는데, 그때 ○○는 어떻게 하셨어요?”처럼 그 사람이 한 말로 시작 ¶ 답은 따옴표로 그대로'],
                ['②', '적기', '아래 표에 질문 · 답 · 근거 카드 번호(새 카드면 P1-20처럼 이어서)']),
             '후속 질문 답\n' + T(['누구', '질문', '답(그대로)'], ['P1', '“올리실 때 폰으로 찍으세요, PC로 하세요?”', '“폰으로 찍어서 PC로 옮겨요”'])]
    return _sess('13:30-13:50', '근무 중 · 후속 질문 (사람마다 3~5분)', steps, '후속 질문 답',
                 '정리하다 보면 빈 곳이 꼭 생긴다. 짧게 바로 물어야 다음 주 문제 정의가 추측이 아니라 근거로 선다.', date)

def tidy(code, date, t='08:00-09:00'):
    steps = [f'오늘 할 일: 어제 {code} 세션 휴대폰 메모를 표로 옮긴다 → 본 것 · 한 말 · 내 생각이 다른 칸에 있는지 확인한다 → 올리는 모습 숫자를 기준선 측정표 관찰(올리기) 탭과 맞춰 본다.\n'
             '왜: 기억이 남아 있을 때 옮겨야 그대로의 말이 남는다. 이 표가 오늘 09:00 카드의 원본이다.',
             '이름 · 학생 정보 · 학원 이름은 적지 않는다(코드만).',
             ST(['①', '옮기기 (35분)', '어디: ‘CASE01 기록 양식’ 시트 ' + code + ' 탭(없으면 메모장) ¶ 메모를 위에서부터 한 줄씩 아래 표로 ¶ 본 것 · 한 말만 먼저 다 옮긴다'],
                ['②', '내 생각 (15분)', '다 옮긴 뒤 ‘내 생각’ 칸을 채운다 ¶ 사례 노트 4장 가설 중 관련된 것에 번호(가설1~4)를 붙인다'],
                ['③', '올리는 모습 숫자 (10분)', '올리기 시작 · 끝 시각 → 걸린 분, 연 화면 수, 멈춘 곳 수를 맨 아래 한 줄로 ¶ 같은 숫자를 기준선 측정표 관찰(올리기) 탭에도 (P2 · P3 날은 그 사람 숫자)']),
             f'{code} 정리\n' + MEMO_T()]
    return _new(t, '분석', f'{code} 메모 정리', [], steps, f'{code} 정리 표', '본 것과 내 생각이 한 칸에 섞이지 않았는가.',
                '기억이 남아 있을 때 옮겨야 그대로의 말이 남는다. 해석을 나중에 따로 붙여야 다음 주 문제 정의 때 근거와 추측을 구분할 수 있다.', date)

def cards(code, date, t, extra_task=''):
    steps = [f'오늘 할 일: {code} 정리 표 한 줄을 스티키 카드 한 장으로 만든다(사실 하나만) → 카드마다 누가 · 무엇을 · 어떻게가 있는지 확인한다 → 정리 표 줄 수와 카드 수를 맞춰 본다.\n'
             '왜: 카드로 쪼개야 여러 사람 말을 섞어 묶을 수 있다(12/7~ 묶기 · 문제 정의). 카드 번호가 사례 페이지 근거 표시가 된다.',
             f'카드 번호 {code}-01, {code}-02 …' + (' ' + extra_task if extra_task else ''),
             ST(['①-0', 'FigJam 파일 (없을 때만)', '어디: Figma 홈(파일 목록 화면) ¶ FigJam 파일 CASE01 조사가 이미 있으면 건너뛴다 ¶ 오른쪽 위 + 버튼(또는 Create) → FigJam → 새 보드가 열림 ¶ 맨 위 가운데 파일 이름 클릭 → CASE01 조사 → Enter ¶ 무료 플랜 파일 수 한도로 못 만들면: 이미 있는 FigJam 파일 빈 곳에 쓴다 (3분)'],
                ['①', '카드 만들기', '어디: FigJam 파일 CASE01 조사 ¶ S(스티키 노트) → 빈 곳 클릭 → 글자 입력 → Esc ¶ 색 바꾸기: 스티키 선택 → 위에 뜨는 도구 막대의 색 동그라미 → 노랑 = 본 것 · 한 말, 분홍 = 막힌 곳, 회색 = 내 생각 ¶ 첫 줄에 번호, 둘째 줄부터 내용 한 문장'],
                ['②', '좋은 카드인지', '“앱이 불편하다” ✕ → “답안지를 폰으로 찍고 PC로 옮겨서 올린다(P1-07)” ○ ¶ 누가 · 무엇을 · 어떻게가 있으면 좋은 카드']),
             '카드 예\n' + T(['번호', '색', '내용'], [f'{code}-01', '분홍', '중심업무에 적으면 끝난 줄 안다 “여기다 쓰면 다 된 줄 알았어요”'])]
    return _new(t, '분석', f'{code} 카드' + (' + 다른 점' if extra_task else ''), [], steps, f'{code} 카드', '카드 한 장에 사실 하나만 있는가.',
                '카드로 쪼개야 여러 사람 말을 섞어 묶을 수 있다(12/7~ 묶기 · 문제 정의).', date)

def hta_block(date):
    steps = ['오늘 할 일: P1이 시험 정보를 올리는 실제 순서를 HTA(목표 아래 단계를 나눈 그림)로 그린다 → 단계마다 근거 카드 번호가 있는지 확인한다 → 사례 노트 3장의 내가 예상한 순서와 다른 곳을 찾는다.\n'
             '왜: 말로 들은 순서와 실제 순서가 다른 곳이 문제의 위치다. 사례 페이지 ‘지금 과정’ 그림의 재료가 된다.',
             '용어: HTA(계층적 과업 분석) = 맨 위에 목표, 그 아래 목표를 이루는 단계를 차례로 나눠 적는 그림 · 사례 노트 3장 = 프로젝트 문서 ‘CASE01 사례 노트’의 과업 분석(내 쪽 시험지 준비 순서를 예상해 적은 것 — 1번 ‘시험 정보 받기’가 선생님이 올리는 일과 이어진다) · 4가지 경우 = 사례 노트 2장 표(중심업무 · 시험 앱에 올렸나 ○✕).',
             '그림:hta_example',
             ST(['①', '그리기 (30분)', '어디: FigJam CASE01 조사 › 09:00 카드 오른쪽 빈 곳 ¶ S로 스티키 → 맨 위에 목표 ‘시험 정보 전하기’ ¶ 그 아래 한 줄로 단계 스티키(왼쪽부터 순서대로) ¶ X(Connector) → 목표에서 단계로 끌어 잇기 ¶ 단계 스티키 끝에 근거 카드 번호(P1-07 등)'],
                ['②', '비교 (20분)', '사례 노트 3장 예상 순서 옆에 놓고 다른 곳을 빨간 동그라미 ¶ 4가지 경우(○○ · ○✕ · ✕○ · ✕✕) 중 이날 P1은 어디였는지 적기']),
             '다른 곳\n' + T(['단계', '예상', '실제(카드)'], ['답안지 올리기', 'PC에서 바로', '폰으로 찍어 PC로 옮김 (P1-07)'])]
    return _new('10:10-11:00', '분석', 'P1 실제 순서(HTA)', ['nng_task'], steps, 'P1 HTA, 예상과 다른 곳', '단계마다 근거 카드 번호가 있는가.',
                '말로 들은 순서와 실제 순서가 다른 곳이 문제의 위치다.', date)

def hyp_block(date, t='10:10-11:00', title='가설 1차 대조'):
    steps = ['오늘 할 일: 사례 노트 4장 가설 4개를 지금까지 카드와 대 본다 → 가설마다 맞다 · 아니다 · 아직 모름과 근거 카드 번호를 적는다 → 맞는 카드와 반대 카드 수를 비교한다.\n'
             '왜: 가설을 근거로 하나씩 지워 가야 다음 주 문제 정의가 “내 생각”이 아니라 “본 것”이 된다.',
             ST(['①', '판정', '가설마다 맞는 카드 · 반대 카드 번호를 적는다 ¶ 카드가 없으면 ‘아직 모름’ + 다음 세션에 물을 질문 한 줄'],
                ['②', '새 가설', '카드에서 처음 보이는 이유가 있으면 가설 5로 추가']),
             '가설 대조\n' + T(['가설', '판정', '근거 카드', '다음에 물을 것'], ['1 이중 작업이라 건너뜀', '맞다', 'P1-03, P2-05', '—'])]
    return _new(t, '분석', title, [], steps, '가설 판정 표', '판정마다 카드 번호가 있는가.',
                '가설을 근거로 하나씩 지워 가야 다음 주 문제 정의가 “내 생각”이 아니라 “본 것”이 된다.', date)

def week5(weeks):
    d = {x: _day(weeks, x) for x in ('2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-05', '2026-12-06')}
    def rep(date, t, nb):
        for i, b in enumerate(d[date].blocks):
            if b.t[:5] == t:
                d[date].blocks[i] = nb; return
        raise KeyError((date, t))
    # 월 11/30: 08:00 · 08:40 그대로(날짜 표현만), 10:10 세션 준비를 이번 계획으로
    for b in d['2026-11-30'].blocks:
        if b.t[:5] == '08:00':
            b.title = '관찰하며 묻는 법 (읽기)'
            b.steps = tuple(s.replace('12/3 내 관찰(선생님이 시험 정보를 올리는 10분)', '이번 주 근무 중 세션(선생님이 답안지를 올리는 10분)') for s in b.steps)
    rep('2026-11-30', '10:10', _new('10:10-11:00', '조사', '세션 준비 (질문 · 메모 양식 · 시간 잡기)', ['gov_notes'], [
        '오늘 할 일: 이번 주 세션 4개(월 P1 · 화 P2 · 수 P3 동료 관찰 · 목 후속 질문) 시간을 상대와 정한다 → 메모 양식 · 질문지 · 전할 7가지가 휴대폰에 있는지 확인한다 → 질문지 v2(11/29)와 세션 블록 질문을 비교해 빠진 것을 더한다.\n'
        '왜: 근무 중(13시 이후)에만 만날 수 있으니 시간을 먼저 못 박아야 이번 주에 세션이 다 끝난다. 오전 블록은 전날 세션 정리다.',
        '자료에서 알아 갈 것: 메모를 시작하기 전에 동의부터 받는다 · 메모는 내 해석보다 본 것 위주로 쓴다 · 이름 같은 개인정보는 처음부터 적지 않는다.',
        ST(['①', '자료 (10분)', '위 ‘강의·자료’ GOV.UK · Taking notes → Privacy and consent · Taking notes 두 절만 읽는다(녹음 · 영상 절은 읽지 않는다) ¶ 알아 갈 것 3가지를 글에서 찾는다'],
           ['②', '메모 양식 (10분)', '11/29에 만든 ‘CASE01 기록 양식’ 시트를 휴대폰에서 열어 본다 → 관찰 탭 이름을 P3 관찰로 ¶ 시트가 없거나 폰에서 쓰기 불편하면: 휴대폰 메모 3개(P1 · P2 · P3) 맨 위에 아래 메모 양식 머리줄 ¶ 11/26 ‘선생님께 전할 7가지’도 휴대폰 메모에 붙여 둔다'],
           ['③', '시간 잡기 (15분)', '11/29 「세션 일정」에 적은 날짜가 이번 주 계획과 같으면 확인 메시지만 ¶ 다르면 메신저: “이번 주 ○요일 수업 없는 시간에 30분 괜찮으실까요? 이름 없이 메모로만 정리해요.” ¶ 동료(P3)께는: “수요일에 시험지 만드실 때 30분만 옆에서 봐도 될까요?” ¶ 답을 아래 「세션 시간」 표에 ¶ 오늘 P1이 안 되면 13:30 블록은 정해진 날로 미룬다'],
           ['④', '질문 비교 (15분)', '질문지 v2와 오늘 13:30 P1 블록 질문 5개를 나란히 본다 ¶ v2에 없는 것(올린 날 · 안 올린 날 비교, 올리는 모습 보기)만 v2 끝에 더한다 ¶ 소리 내어 한 번 읽고 어색한 말투만 고친다 ¶ 동료용 질문 3개(수요일 P3 블록)도 한 번 읽는다']),
        '메모 양식\n' + MEMO_T(),
        '세션 시간\n' + T(['코드', '누구', '요일 · 시각'], ['P1', '선생님 A', '월 13:30']),
    ], '메모 양식, 세션 시간 표, 질문지 v2 보충', '세 분(P1 · P2 · P3) 모두 요일 · 시각이 정해졌는가(답이 없으면 언제 다시 물을지 적었는가).',
        '근무 시간에만 만날 수 있으니 시간을 먼저 못 박아야 이번 주에 세션이 다 끝난다.', '2026-11-30'))
    # 화 12/1
    rep('2026-12-01', '08:00', tidy('P1', '2026-12-01'))
    rep('2026-12-01', '09:00', cards('P1', '2026-12-01', '09:00-10:00'))
    rep('2026-12-01', '10:10', hta_block('2026-12-01'))
    # 수 12/2
    rep('2026-12-02', '08:00', tidy('P2', '2026-12-02'))
    rep('2026-12-02', '09:00', cards('P2', '2026-12-02', '09:00-10:00', 'P1과 반대로 말한 카드는 테두리를 빨갛게.'))
    rep('2026-12-02', '10:10', hyp_block('2026-12-02'))
    # 목 12/3
    rep('2026-12-03', '08:00', _new('08:00-09:30', '분석', 'P3 관찰 정리 + 기준선 관찰 탭', [], [
        '어제 동료 관찰 기록을 정리하고, 시험별 숫자를 기준선 측정표 ‘관찰(동료)’ 탭에 옮긴다.',
        ST(['①', '정리 (40분)', '시험별 기록을 측정표 관찰(동료) 탭으로 ¶ 질문 답은 메모 정리 표로(본 것 · 한 말 · 내 생각)'],
           ['②', '비교 (30분)', '아래 표: 답안지 있을 때와 없을 때 평균 분 · 단계 수 ¶ 내 일 탭(매일 기록)과 숫자가 비슷한지'],
           ['③', '카드 (20분)', 'P3-01부터 카드 · 막힌 곳은 분홍']),
        '있을 때 · 없을 때\n' + T(['경우', '시험 수', '평균 분', '평균 단계'], ['답안지 있음', '6', '3', '3'])],
        'P3 정리, 관찰 탭, 있을 때 · 없을 때 비교', '답안지 유무에 따른 차이가 숫자로 나왔는가.',
        '“답안지가 없으면 오래 걸린다”를 내 느낌이 아니라 동료의 실제 숫자로 보여 줄 수 있다.', '2026-12-03'))
    rep('2026-12-03', '09:30', _new('09:30-10:00', '분석', '말과 행동 차이', [], [
        'P1 · P2가 인터뷰에서 말한 순서와 올리는 모습(10분 보기)에서 본 순서가 다른 곳을 찾는다.',
        '차이\n' + T(['누구', '말한 것', '실제로 한 것', '카드'], ['P1', '“바로 올려요”', '폰으로 찍고 PC로 옮겨 5분', 'P1-07'])],
        '말과 행동 차이 표', '차이마다 카드 번호가 있는가.', '말과 행동이 다른 곳이 사용자가 의식하지 못하는 불편이다.', '2026-12-03'))
    rep('2026-12-03', '10:10', _new('10:10-11:00', '분석', '빈 곳 찾기 → 후속 질문', [], [
        '세 사람 카드를 놓고 근거가 없는 단계, 사람마다 다르게 말한 단계를 찾아 오늘 오후 후속 질문을 만든다.',
        ST(['①', '빈 곳 (30분)', 'P1 HTA · 가설 대조 표에서 ‘아직 모름’과 근거 카드 없는 단계를 모은다'],
           ['②', '질문 (20분)', '빈 곳마다 그 사람이 한 말로 시작하는 질문 한 줄 → 오늘 13:30 후속 질문 블록에 쓴다']),
        '후속 질문\n' + T(['누구', '빈 곳', '질문'], ['P2', '안 올린 날 이유 하나뿐', '“○요일엔 왜 중심업무에만 적으셨어요?”'])],
        '후속 질문 목록', '질문마다 그 사람이 한 말로 시작하는가.', '빈 곳을 바로 채워야 다음 주 문제 정의가 근거로 선다.', '2026-12-03'))
    # 금 12/4: 08:00 강의 그대로, 08:30 As-is, 10:10 가설 2차
    rep('2026-12-04', '08:30', _new('08:30-10:00', '분석', '현재 흐름(As-is) 그리기', [], [
        '시험 정보가 선생님에게서 시험지 · 채점까지 가는 지금 흐름을 담당자별 줄로 그린다. 단계마다 도구와 근거 카드 번호.',
        ST(['①', '줄 3개', '어디: FigJam CASE01 조사 ¶ 위에서부터 줄: 선생님 · 시험지 담당(나 · 동료) · 시험 시간(학생이 시험 보는 때, 끝점만)'],
           ['②', '단계 놓기 (50분)', '선생님: 답안지 준비 → 중심업무 적기 / 시험 앱 올리기 / 안 올림 ¶ 담당: 확인 → (없으면) 문제집 사이트 → 엑셀 → 프린트 → 채점 ¶ 단계마다 도구 · 카드 번호'],
           ['③', '갈래 (30분)', '4가지 경우(○○ · ○✕ · ✕○ · ✕✕)마다 갈라지는 지점을 마름모로 ¶ 가장 오래 걸리는 길에 빨간 선']),
        '흐름 예\n' + T(['줄', '단계', '도구', '카드'], ['선생님', '범위를 텍스트로 적음', '중심업무', 'P1-03'])],
        'As-is 흐름', '단계마다 근거 카드가 있는가. 가장 오래 걸리는 길이 보이는가.',
        '사례 페이지의 ‘지금은 이렇게 돌아간다’ 그림이 된다. 12/14 To-be 흐름과 나란히 놓고 줄어든 단계를 보여 준다.', '2026-12-04'))
    rep('2026-12-04', '10:10', hyp_block('2026-12-04', title='가설 2차 대조 + 사례 노트'))
    # 토 12/5 13:00 카드 보충: 개수 현실화
    for b in d['2026-12-05'].blocks:
        if b.t[:5] == '13:00':
            b.steps = tuple(s.replace('40장', '30장') for s in b.steps)
            b.out = b.out.replace('40장', '30장')
    # 일 12/6: 세션 없음 → 1주 정리
    rep('2026-12-06', '09:00', _new('09:00-11:00', '분석', '조사 1주 정리 → 사례 노트', [], [
        '이번 주 세션 · 카드 · 숫자를 사례 노트에 옮겨 다음 주 문제 정의를 준비한다. (사례 노트는 Claude에게 보내 주면 맞는 칸에 옮겨 준다)',
        ST(['①', '조사 요약 (40분)', '사례 노트 6장: 사람마다 핵심 발견 3줄(따옴표 그대로 + 카드 번호)'],
           ['②', '가설 판정 (30분)', '사례 노트 4장 결과 칸을 금요일 대조 표로 채움'],
           ['③', '문제 문장 다듬기 (40분)', '사례 노트 2장 문제 문장을 이번 주 근거로 고쳐 쓴다 ¶ 근거 카드 3개 이상 붙인다'],
           ['④', '결정 기록 (10분)', '이번 주에 정한 것(참여자 · 방법)을 7장에 한 줄씩'])],
        '사례 노트 2 · 4 · 6 · 7장 업데이트', '문제 문장에 근거 카드가 3개 이상 붙었는가.',
        '한 주 기록을 사례 노트에 모아 두면 포트폴리오를 쓸 때 다시 찾을 필요가 없다.', '2026-12-06'))
    rep('2026-12-06', '13:00', _new('13:00-14:00', '분석', '기준선 1주 집계', [], [
        '11/27부터 적은 매일 숫자 4개를 한 주로 모은다.',
        '1주 집계\n' + T(['항목', '합계', '비율 · 평균'], ['전체 시험', '240', '—'], ['답안지 없이 온 시험', '', ''], ['출근 후 30분 밖에서 만든 시험', '', ''], ['학생이 와서야 안 시험', '', ''])],
        '기준선 1주 표', '비율과 평균을 계산기로 다시 확인했는가.', '바꾸기 전 숫자다. 1월 출시 뒤 같은 표로 다시 재서 비교한다.', '2026-12-06'))
    rep('2026-12-06', '14:10', _new('14:10-15:00', '점검', '주간 기록', [], [
        '실제 시간, 못 한 세션, 다음 주 참여자 일정.',
        '주간 기록\n' + T(['항목', '내용'], ['세션 3개 다 했나', ''], ['다음 주에 더 물을 사람 · 질문', ''], ['이번 주 가장 놀란 발견', ''])],
        '주간 기록', '', '다음 주 문제 정의 전에 빠진 세션을 확인한다.', '2026-12-06'))
    # 근무 중 세션 (extra)
    d['2026-11-30'].blocks.append(teacher_session('P1', '2026-11-30'))
    d['2026-12-01'].blocks.append(teacher_session('P2', '2026-12-01'))
    d['2026-12-02'].blocks.append(colleague_session('2026-12-02'))
    d['2026-12-03'].blocks.append(followup_session('2026-12-03'))
    for x in ('2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03', '2026-12-06'):
        d[x].title = {'2026-11-30': '세션 준비 + 근무 중 인터뷰 P1', '2026-12-01': 'P1 정리 + 근무 중 인터뷰 P2',
                      '2026-12-02': 'P2 정리 + 근무 중 동료 관찰', '2026-12-03': 'P3 정리 + 근무 중 후속 질문',
                      '2026-12-06': '조사 1주 정리'}[x]


# ---------- 11/30 16시: 사용자 시트(CASE01 기록 양식, Claude 시트 Lxrpi77KCLYCkfbpPa6m4i)의 실제 일정에 맞춤 ----------
# 시트 '세션 일정': P1 인터뷰 12/1(화) · P2 인터뷰 12/2(수) · 관찰(P1 · P2 올리는 모습) + 채점 담당 확인 5분 12/3(목).
# 질문은 시트 '인터뷰 기록' 탭(질문지 v2 8개), 관찰은 '관찰' 탭, 매일 숫자는 '기준선(매일)' 탭(11/30 Claude가 추가).
SHEET = 'CASE01 기록 양식 시트'

def interview_session(code, date, t='13:30-14:00'):
    steps = [f'근무 중 · 선생님 수업 없는 시간 30분. {SHEET}의 ‘인터뷰 기록’ 탭을 휴대폰으로 열고 {code} 답 칸에 바로 적는다.',
             ST(['①', '시작 (2분)', '탭 맨 위 ‘시작 1 · 시작 2’ 문장을 그대로 말하고 동의 → 세션 일정 탭 상태 ‘확정’ · 메모 허락 ‘받음’ (공개 동의는 1월에 따로)'],
                ['②', '질문 8개 (25분)', '탭의 1~8번 순서대로 · 2번은 “이유가 뭐예요?”로 바꾸지 않는다 · 답이 한 단어면 ‘→ 이어서’를 바로 · 한 말은 “따옴표”, 내 생각은 [대괄호]'],
                ['③', '끝 (3분 + 10분)', '“올리시는 모습은 목요일에 10분만 볼게요” 약속 → 감사 ¶ 끝나고 10분 안에 탭 아래 ‘질문 밖 말 · 핵심 발견 · 후속 질문’ 3줄'])]
    return _sess(t, f'근무 중 · 인터뷰 {code} (선생님 30분)', steps, f'인터뷰 기록 탭 {code} 칸',
                 '올린 날과 안 올린 날을 실제 사례로 들어야 상황 때문인지 사람 때문인지 보인다.', date)

def observe_session(date):
    steps = [f'근무 중. P1 · P2 선생님이 답안지를 올리는 모습을 각 10분 보고, 채점 담당께 5분 묻는다. 기록은 {SHEET} ‘관찰’ 탭.',
             ST(['①', '올리는 모습 (각 10분)', '“다음 시험 답안지를 평소처럼 올려 주세요” → 묻지 않고 지켜본다 ¶ 관찰 탭 한 줄 = 행동 하나: 시각 · 누구 · 본 행동 · 한 말 ¶ 끝난 뒤에 “아까 ○○에서 멈추신 건 왜예요?” → 후속 질문 칸'],
                ['②', '채점 담당 (5분)', '세션 일정 탭 9행 메모의 질문 ①②③ 그대로 · 메모 허락 먼저 → 세션 일정 탭 H열에 ‘받음’'],
                ['③', '숫자 (5분)', '‘과업 측정’ 탭 P1 · P2 출시 전 줄: 시작 · 끝 시각(걸린 분 자동) · 거친 화면 수 · 멈춘 곳 · 도움 없이 끝냄 ¶ 같은 표로 1월 출시 뒤 다시 잰다'])]
    return _sess('13:30-14:10', '근무 중 · 관찰 (P1 · P2 올리는 모습 + 채점 담당 5분)', steps, '관찰 탭',
                 '말로 들은 순서와 실제로 올리는 순서가 다른 곳이 문제의 위치다.', date)

def prep_blocks(date):
    a = _new('08:00-09:00', '분석', '내 시험지 만들기 과정 쪼개기(HTA)', ['nng_task'], [
        '인터뷰 전에 내 일부터 단계로 쪼갠다. 사례 노트 3장 HTA를 내 실제 순서로 고친다.',
        ST(['①', '쪼개기 (40분)', '어디: FigJam CASE01 조사 ¶ 맨 위 목표 ‘그날 시험지 준비 · 채점’ → 단계 → 4가지 경우(○○ · ○✕ · ✕○ · ✕✕)마다 갈라지는 곳'],
           ['②', '숫자 붙이기 (20분)', '단계마다 대략 걸리는 분 · 문제집 사이트 단계 수를 적는다 ¶ 이 그림이 목요일 관찰과 비교할 기준'])],
        '내 HTA', '4가지 경우가 다 그려졌는가.', '내 과정을 먼저 그려 두면 선생님 · 채점 담당 이야기에서 다른 곳이 바로 보인다.', date)
    b = _new('09:00-10:00', '분석', '기준선 지난 며칠 채우기', [], [
        f'{SHEET} ‘기준선(매일)’ 탭에 11/27부터 기억 · 메모로 적을 수 있는 날을 채운다. 모르는 칸은 비워 둔다.',
        ST(['①', '채우기 (40분)', '날짜마다 답안지 있는 시험 · 답안지 없는 시험 · 미기재 시험 · 30분 밖에서 만든 시험 ¶ 시험 개수와 비율은 자동'],
           ['②', '오늘부터 (20분)', '퇴근 전 1분에 한 줄 적는 알림을 휴대폰에 맞춘다 ¶ 사례 노트 5장에 “측정 시작 11/27” 한 줄'])],
        '기준선 탭 채움', '모르는 칸을 추측으로 채우지 않았는가.', '바꾸기 전 숫자는 지나가면 다시 못 잰다.', date)
    c = _new('10:10-11:00', '조사', '인터뷰 연습', [], [
        f'{SHEET} ‘인터뷰 기록’ 탭 질문 8개를 소리 내어 두 번 읽고, 이어서 묻기를 연습한다.',
        ST(['①', '소리 내어 (20분)', '질문 8개를 그대로 읽기 → 내 말투로 바꾸고 싶은 곳은 ‘질문 수정 기록’ 탭에 한 줄'],
           ['②', '이어서 묻기 (30분)', '짧은 답 예 “그냥요” · “바빠서요”에 바로 할 말 2개씩 준비: “그때 어떻게 하셨어요?” · “조금만 더 말씀해 주세요”'])],
        '이어서 묻기 문장, 질문 수정 기록', '', '본 인터뷰는 한 번뿐이라, 짧은 답에서 멈추지 않게 미리 연습한다.', date)
    return a, b, c

def week5b(weeks):
    days = {x: _day(weeks, x) for x in ('2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-05', '2026-12-06')}
    for d in days.values():
        d.blocks = [b for b in d.blocks if not b.title.startswith('근무 중')]
    def setmorning(date, blocks):
        d = days[date]
        keep = [b for b in d.blocks if b.t[:2] in ('22',) or getattr(b, 'extra', False)]
        d.blocks = list(blocks) + keep
    # 11/30 16:47 사용자: P1 오늘(11/30) · P2 내일(12/1)로 앞당김. 관찰 12/3 · 후속 12/4 그대로
    setmorning('2026-12-01', [tidy('P1', '2026-12-01'), cards('P1', '2026-12-01', '09:00-10:00'), hta_block('2026-12-01')])
    setmorning('2026-12-02', [tidy('P2', '2026-12-02'), cards('P2', '2026-12-02', '09:00-10:00', 'P1과 반대로 말한 카드는 테두리를 빨갛게.'), hyp_block('2026-12-02')])
    mine = prep_blocks('2026-12-03')[:2]
    for b in mine:
        b.steps = tuple(t.replace('인터뷰 전에 내 일부터 단계로 쪼갠다.', '오후 관찰 전에 내 일을 단계로 쪼개 비교 기준을 만든다. P1 · P2 HTA와 나란히 둔다.') for t in b.steps)
    look = _new('10:10-11:00', '분석', '관찰 때 볼 곳 3개 정하기', [], [
        '오늘 할 일: 내 HTA와 P1 · P2 HTA(12/1 · 12/2)를 나란히 놓고, 말이 서로 다르거나 근거 카드가 없는 단계를 고른다 → 오후 관찰에서 지켜볼 곳 3개로 줄인다.\n왜: 볼 곳을 정하지 않으면 10분 동안 다 적다가 정작 멈추는 순간을 놓친다.',
        ST(['①', '비교 (30분)', '어디: FigJam CASE01 조사 ¶ 세 HTA에서 단계 이름이 다르거나 순서가 다른 곳에 노란 표시 ¶ 근거 카드 없는 단계에 ?'],
           ['②', '3개로 (20분)', '노란 표시 · ? 중에서 가설(사례 노트 4장)과 이어지는 것부터 3개 ¶ 볼 곳마다 “무엇을 보면 맞다고 할까” 한 줄 ¶ 과업 측정 탭 메모 칸이 아니라 아래 표에']),
        '볼 곳\n' + T(['#', '볼 곳(단계)', '이렇게 보이면 가설이 맞다', '관련 카드'], ['1', '답안지 사진을 앱에 올리는 단계', '폰에서 PC로 옮기느라 멈춘다', 'P1-05'])],
        '관찰 때 볼 곳 3개', '볼 곳마다 맞다고 볼 행동이 적혀 있는가.', '관찰은 무엇을 볼지 정했을 때 근거가 된다.', '2026-12-03')
    setmorning('2026-12-03', list(mine) + [look])
    d4 = days['2026-12-04']
    lec = [b for b in d4.blocks if b.t[:5] == '08:00'][0]
    obs = _new('08:30-10:00', '분석', '관찰 정리 + 말과 행동 차이', [], [
        '어제 관찰 탭을 정리하고, 인터뷰에서 말한 순서와 실제로 올린 순서가 다른 곳을 찾는다.',
        ST(['①', '정리 (40분)', '관찰 탭 행동마다 카드(O1-01…) · 채점 담당 답은 카드 G-01…'],
           ['②', '차이 (40분)', '아래 표 · 차이마다 카드 번호']),
        '차이\n' + T(['누구', '말한 것', '실제로 한 것', '카드'], ['P1', '“바로 올려요”', '폰으로 찍어 PC로 옮겨 5분', 'O1-04'])],
        '관찰 카드, 말과 행동 차이 표', '차이마다 카드 번호가 있는가.', '말과 행동이 다른 곳이 사용자가 의식하지 못하는 불편이다.', '2026-12-04')
    gap = _new('10:10-11:00', '분석', '빈 곳 찾기 → 후속 질문', [], [
        '세 사람 카드에서 근거 없는 단계, 사람마다 다르게 말한 단계를 찾아 오늘 오후 후속 질문을 만든다.',
        '후속 질문\n' + T(['누구', '빈 곳', '질문'], ['P2', '안 올린 날 이유 하나뿐', '“○요일엔 왜 중심업무에만 적으셨어요?”'])],
        '후속 질문 목록', '질문마다 그 사람이 한 말로 시작하는가.', '빈 곳을 바로 채워야 다음 주 문제 정의가 근거로 선다.', '2026-12-04')
    setmorning('2026-12-04', [lec, obs, gap])
    d5 = days['2026-12-05']
    for i, b in enumerate(d5.blocks):
        if b.t[:5] == '13:00':
            d5.blocks[i] = _new('13:00-14:00', '분석', '현재 흐름(As-is) 그리기', [], [
                '시험 정보가 선생님에게서 시험지 · 채점까지 가는 지금 흐름을 담당자별 줄(선생님 · 시험지 담당 · 채점)로 그린다. 단계마다 도구와 카드 번호.',
                ST(['①', '단계 놓기 (40분)', '어디: FigJam CASE01 조사 ¶ 4가지 경우마다 갈라지는 곳은 마름모 ¶ 가장 오래 걸리는 길에 빨간 선'],
                   ['②', '확인 (20분)', '근거 카드 없는 단계에 ? 표시'])],
                'As-is 흐름', '단계마다 근거 카드가 있는가.', '사례 페이지의 ‘지금은 이렇게 돌아간다’ 그림이 된다.', '2026-12-05')
    d6 = days['2026-12-06']
    for i, b in enumerate(d6.blocks):
        if b.t[:5] == '14:10':
            d6.blocks[i] = hyp_block('2026-12-06', t='14:10-15:00', title='가설 2차 대조')
    days['2026-11-30'].blocks.append(interview_session('P1', '2026-11-30', '17:00-17:30'))
    days['2026-12-01'].blocks.append(interview_session('P2', '2026-12-01'))
    days['2026-12-03'].blocks.append(observe_session('2026-12-03'))
    days['2026-12-04'].blocks.append(followup_session('2026-12-04'))
    for x in ('2026-12-01', '2026-12-02'):
        for b in days[x].blocks:
            b.steps = tuple(t.replace('올리는 모습 숫자 (10분)', '핵심 발견 (10분)').replace('올리기 시작 · 끝 시각 → 걸린 분, 연 화면 수, 멈춘 곳 수를 맨 아래 한 줄로', '인터뷰 기록 탭 아래 ‘핵심 발견’ 3줄을 다듬어 사례 노트 6장에 옮길 수 있게(한 말은 따옴표 그대로)').replace('어디: 메모장 또는 스프레드시트 탭 ', '어디: CASE01 기록 양식 시트 ‘인터뷰 기록’ 탭 → 정리용 새 탭 ') for t in b.steps)
    days['2026-11-30'].title = '관찰 준비와 기준선 측정표'
    days['2026-12-01'].title = 'P1 정리 + 근무 중 P2 인터뷰'
    days['2026-12-02'].title = 'P2 정리 + 가설 1차'
    days['2026-12-03'].title = '내 과정 쪼개기 + 근무 중 관찰'
    days['2026-12-04'].title = '관찰 정리 + 근무 중 후속 질문'


# --- 11/30 18:25 사용자 요청 문서(프로젝트 claude/루틴_수정요청_CASE01_1130-1206.md) ---
# 규칙: 블록은 시트(CASE01 기록 양식)에 없는 파일 · 탭 · 칸 · 예시 그림을 만들라고 하지 않는다. 기록은 시트에만.
SHEET_TABS = '세션 일정 · 기준선(매일) · 인터뷰 기록 · 관찰 · 과업 측정 · 질문 수정 기록'

def interview_session(code, date, t='13:30-14:10'):
    steps = [f'근무 중 · 선생님 수업 없는 시간. {SHEET} ‘인터뷰 기록’ 탭을 휴대폰으로 열고 맨 위 ‘순서’대로 한다. 질문 · 말할 문장 · 적는 곳은 모두 시트에 있다.',
             ST(['①', '시작 (2분)', '인터뷰 기록 탭 ‘시작 1 · 시작 2’를 그대로 말한다 ¶ 세션 일정 탭 ' + code + ' 줄: 상태 ‘확정’ · 메모 허락 ‘받음’'],
                ['②', '질문 1~8 (25분)', '인터뷰 기록 탭 1~8번 순서대로 ¶ 답은 ' + code + ' 답 칸: 한 말 “따옴표”, 내 생각 [대괄호]'],
                ['③', '올리는 모습 (10분)', '인터뷰 기록 탭 ‘올리는 모습’ 문장대로 ¶ 본 행동 → 관찰 탭(날짜 · 시각 · 누구 · 본 행동) ¶ 시작 · 끝 시각 · 멈춘 곳 → 과업 측정 탭 ' + code + ' 출시 전 줄 ¶ 오늘 올릴 시험이 없으면 12/3 관찰로 미룬다'],
                ['④', '마무리 · 끝나고 (3분 + 10분)', '인터뷰 기록 탭 ‘마무리’ 문장 ¶ 헤어진 뒤 10분 안에 탭 아래 3줄(질문 밖 말 · 핵심 발견 · 후속 질문)'])]
    return _sess(t, f'근무 중 · 인터뷰 {code} (질문 30분 + 올리는 모습 10분)', steps, f'시트 인터뷰 기록 {code} 칸 · 관찰 · 과업 측정',
                 '올린 날과 안 올린 날을 실제 사례로 들어야 상황 때문인지 사람 때문인지 보인다.', date)

def tidy(code, date, t='08:00-08:30'):
    steps = [f'오늘 할 일: 어제 적은 시트 ‘인터뷰 기록’ {code} 답 칸을 기억이 남아 있을 때 다듬는다. 새 표 · 새 탭은 만들지 않는다.',
             '이름 · 학생 정보 · 학원 이름은 적지 않는다(코드만).',
             ST(['①', '빠진 말 (10분)', f'{code} 답 칸에서 줄여 적은 말을 기억나는 만큼 채운다 ¶ 기억이 확실하지 않으면 [기억 불확실]'],
                ['②', '가설 번호 (10분)', '[내 생각]마다 사례 노트 4장 가설 번호(가설1~4)를 붙인다'],
                ['③', '끝나고 3줄 · 숫자 (10분)', f'탭 아래 질문 밖 말 · 핵심 발견 · 후속 질문 {code} 칸이 찼는지 ¶ 과업 측정 탭 {code} 줄 시작 · 끝 · 멈춘 곳이 비었으면 관찰 탭을 보고 채운다'])]
    return _new(t, '분석', f'{code} 기록 다듬기', [], steps, f'시트 인터뷰 기록 {code} 칸 완성', '한 말과 [내 생각]이 섞인 줄이 없는가.',
                '기억이 남아 있을 때 다듬어야 그대로의 말이 남는다. 이 칸이 카드의 원본이다.', date)

def observe_session(date):
    steps = [f'근무 중. 채점 담당 5분 확인 + 인터뷰 때 못 본 선생님의 올리는 모습 10분. 기록은 {SHEET} ‘관찰’ · ‘과업 측정’ 탭.',
             ST(['①', '채점 담당 (5분)', '세션 일정 탭 9행 메모의 질문 ①②③ 그대로 · 메모 허락 먼저 → 세션 일정 H열 ‘받음’ ¶ 답 → 관찰 탭(누구 = 채점 담당, 한 말 칸)'],
                ['②', '올리는 모습 (각 10분)', '인터뷰 때 이미 봤으면 건너뛴다 ¶ 인터뷰 기록 탭 ‘올리는 모습’ 문장대로 ¶ 관찰 탭 한 줄 = 행동 하나 ¶ 궁금한 건 후속 질문 칸에 ? → 저장 누른 뒤 묻고 답은 한 말 칸'],
                ['③', '숫자 (5분)', '과업 측정 탭 출시 전 줄: 날짜 · 시작 · 끝(걸린 분 자동) · 거친 화면 수 · 멈춘 곳 · 도움 없이 끝냄'])]
    return _sess('13:30-14:10', '근무 중 · 관찰 (채점 담당 5분 + 못 본 올리는 모습)', steps, '시트 관찰 · 과업 측정 탭',
                 '말과 실제 행동이 다른 곳이 사용자도 의식하지 못한 불편이다.', date)

def followup_session(date):
    steps = ['오늘 10:10에 만든 후속 질문만 P1 · P2 · 채점 담당께 3~5분씩 묻는다.',
             ST(['①', '묻기', '“지난번에 ○○라고 하셨는데, 그때 ○○는 어떻게 하셨어요?”처럼 그 사람이 한 말로 시작'],
                ['②', '적기', f'{SHEET} 관찰 탭에 한 줄: 날짜 · 시각 · 누구 · 한 말(그대로) · 후속 질문 칸에 물은 질문'])]
    return _sess('13:30-13:50', '근무 중 · 후속 질문 (사람마다 3~5분)', steps, '시트 관찰 탭',
                 '정리하다 보면 빈 곳이 꼭 생긴다. 짧게 바로 물어야 다음 주 문제 정의가 근거로 선다.', date)

def week5c(weeks):
    days = {x: _day(weeks, x) for x in ('2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-06')}
    def rep(date, t, nb):
        for i, b in enumerate(days[date].blocks):
            if b.t[:5] == t:
                if getattr(b, 'extra', False): nb.extra = True
                if getattr(b, 'bid', None): nb.bid = b.bid
                days[date].blocks[i] = nb; return
        raise KeyError((date, t))
    rep('2026-11-30', '08:00', _new('08:00-08:40', '강의', '관찰하며 묻는 법 (읽기)', ['nng_ci'], [
        '오늘 할 일: NN/g 글에서 관찰 중 언제 지켜보고 언제 묻는지 읽는다 → 오늘 P1 세션의 ‘올리는 모습’ 10분에 적용한다.\n'
        '왜: 관찰 중에 자꾸 물으면 선생님이 평소와 다르게 일하고 올리는 시간도 늘어난다.',
        '용어: 맥락 질문(Contextual Inquiry) = 일하는 자리에서 지켜보다가 궁금한 순간에 묻는 방법 · 직접 관찰 = 거의 묻지 않고 지켜만 보는 방법.',
        ST(['①', '글 읽기 (15분)', '위 ‘강의·자료’ NN/g · Contextual Inquiry → 4-Part Session Structure 절의 3. The contextual interview · 4. The wrapup 두 부분만 ¶ 알아 갈 것: 언제 멈추고 묻나 · 끊기 곤란할 때 · 끝날 때 무엇을 하나'],
           ['②', '시트에 대입 (25분)', '올리는 중에는 묻지 않는다 → 궁금한 건 관찰 탭 ‘후속 질문’ 칸에 ? → 저장 누른 뒤 묻고 답은 ‘한 말’ 칸 ¶ 시트 칸과 맞추기: 지켜본 것 = 본 행동 · ? = 후속 질문 · 물어본 답 = 한 말 · 내 해석 = 내 생각']),
        '글에 나온 답: ① 이해 안 되는 행동 · 내 해석을 확인하고 싶을 때 묻는다(너무 자주 묻으면 행동이 바뀐다) ② 상대가 곤란하면 하던 일을 계속하게 두고 좋은 때 묻는다 ③ 끝날 때 내가 이해한 과정을 말하고 맞는지 확인한다 → 시트 인터뷰 기록 탭 ‘마무리’ 문장'],
        '관찰 탭 칸 쓰는 법', '본 행동과 내 생각을 다른 칸에 적을 수 있는가.',
        '관찰 중 끼어들면 상대가 평소와 다르게 일한다. 언제 묻고 언제 지켜볼지 미리 정해야 실제 모습과 정확한 시간을 볼 수 있다.', '2026-11-30'))
    rep('2026-11-30', '08:40', _new('08:40-10:00', '조사', '기준선 채우기 + 과업 측정 칸 확인', [], [
        f'새 파일을 만들지 않는다. {SHEET} ‘기준선(매일)’ 탭을 채우고 ‘과업 측정’ 탭 칸을 확인한다.\n'
        '왜: 바꾸기 전 숫자는 지나가면 다시 못 잰다. 1월 출시 뒤 같은 표로 다시 재서 전후를 비교한다.',
        ST(['①', '기준선 (40분)', '기준선(매일) 탭 맨 위 정의 4줄을 읽는다 ¶ 11/27 · 11/30 줄에 답안지 있는 · 답안지 없는 · 미기재 · 30분 밖 숫자 ¶ 모르는 칸은 비운다(추측으로 채우지 않는다) ¶ 시험 개수(자동) = 세 칸 합인지 확인'],
           ['②', '과업 측정 (20분)', '과업 측정 탭 맨 위 정의 4줄을 읽는다(시작 = 앱을 연 시각 · 끝 = 저장을 누른 시각) ¶ 칸만 확인, 오늘 P1 세션에서 채운다'],
           ['③', '퇴근 전 알림 (20분)', '휴대폰 알림: 퇴근 전 1분 기준선 한 줄 ¶ 사례 노트 5장에 “측정 시작 11/27” 한 줄'])],
        '기준선 탭 11/27 · 11/30 줄', '모르는 칸을 추측으로 채우지 않았는가.',
        '“무엇을 1로 센다”를 미리 정하지 않으면 잴 때마다 기준이 달라져 전후를 비교할 수 없다.', '2026-11-30'))
    rep('2026-11-30', '10:10', _new('10:10-11:00', '조사', '세션 준비 (시트 폰에서 써 보기 · 시간 잡기)', ['gov_notes'], [
        f'오늘 할 일: 인터뷰 때 쓸 {SHEET}를 휴대폰에서 한 번 써 본다 → 세션 일정 탭 시간 칸을 채운다.\n'
        '왜: 근무 중(13시 이후)에만 만날 수 있으니 시간을 먼저 정하고, 폰에서 적는 게 막히지 않아야 인터뷰 중 말을 놓치지 않는다.',
        ST(['①', '자료 (10분)', '위 ‘강의·자료’ GOV.UK · Taking notes → Privacy and consent · Taking notes 두 절만 ¶ 알아 갈 것: 동의 먼저 · 본 것 위주 · 개인정보는 처음부터 안 적기'],
           ['②', '폰에서 써 보기 (20분)', '휴대폰에서 시트를 연다 ¶ 인터뷰 기록 탭 P1 답 칸에 “시험”이라고 한 번 적고 지운다 ¶ 관찰 탭 · 과업 측정 탭도 한 칸씩 같은 방법으로 ¶ 질문은 탭에 있는 v2 8개 그대로(고치지 않는다)'],
           ['③', '시간 잡기 (20분)', '세션 일정 탭 날짜를 확인하고 상대에게 시간을 묻는다(탭 맨 위 ‘보낼 말’) ¶ 답을 받으면 시간 칸 · 상태 칸'])],
        '세션 일정 탭 시간 칸', 'P1 · P2 시간이 정해졌는가(답이 없으면 상태 ‘답 없음’).',
        '근무 시간에만 만날 수 있으니 시간을 먼저 못 박아야 이번 주에 세션이 다 끝난다.', '2026-11-30'))
    rep('2026-11-30', '17:00', interview_session('P1', '2026-11-30', '17:00-17:40'))
    rep('2026-12-01', '13:30', interview_session('P2', '2026-12-01'))
    rep('2026-12-01', '08:00', tidy('P1', '2026-12-01'))
    rep('2026-12-02', '08:00', tidy('P2', '2026-12-02'))
    for x, c in (('2026-12-01', 'P1'), ('2026-12-02', 'P2')):
        for b in days[x].blocks:
            if b.t[:5] == '09:00':
                b.t = '08:30-10:00'; b.when = f'{x[5:]} 08:30*'
                b.steps = tuple(s.replace(f'{c} 정리 표 한 줄을', f'시트 인터뷰 기록 {c} 답 칸의 사실 하나를').replace('정리 표 줄 수와 카드 수를 맞춰 본다', '답 칸에서 빠진 사실이 없는지 본다').replace('이 표가', '이 칸이') for s in b.steps)
            if b.t[:5] == '22:00':
                b.steps = tuple(s.replace('그날 아침 정리한 P1 정리 표(메모를 옮긴 것, 녹음 아님)', '시트 인터뷰 기록 탭 P1 답 칸(메모, 녹음 아님)') for s in b.steps)
    rep('2026-12-03', '13:30', observe_session('2026-12-03'))
    rep('2026-12-04', '13:30', followup_session('2026-12-04'))
    for b in days['2026-12-04'].blocks:
        b.steps = tuple(s.replace('관찰 탭 행동마다 카드(O1-01…) · 채점 담당 답은 카드 G-01…', '시트 관찰 탭 행동마다 카드(P1-O01 · P2-O01 …) · 채점 담당 답은 카드 G-01 …').replace('세 사람 카드', 'P1 · P2 · 채점 담당 카드') for s in b.steps)
    rep('2026-12-06', '13:00', _new('13:00-14:00', '분석', '기준선 1주 집계', [], [
        f'{SHEET} 기준선(매일) 탭 11/27~12/4 줄을 한 주로 모은다. 칸 이름은 시트와 같다.',
        ST(['①', '합계 (30분)', '칸마다 1주 합계 · 적은 날 수 · 하루 평균 ¶ 빈 날은 0이 아니라 빼고 센다'],
           ['②', '한 줄 (30분)', '사례 노트 5장: “1주 동안 시험 ○개 중 답안지 없음 ○% · 30분 밖 ○개” 한 줄']),
        '1주 집계\n' + T(['항목(기준선 탭 칸)', '1주 합계', '적은 날 수', '메모'], ['시험 개수', '', '', ''], ['답안지 있는 시험', '', '', ''], ['답안지 없는 시험', '', '', ''], ['미기재 시험', '', '', ''], ['30분 밖에서 만든 시험', '', '', ''], ['답안지 없음 비율', '', '', ''])],
        '1주 집계, 사례 노트 5장 한 줄', '빈 날을 0으로 세지 않았는가.', '1월 출시 뒤 같은 방법으로 집계해 전후를 비교한다.', '2026-12-06'))
    days['2026-11-30'].title = '관찰 준비 + 근무 중 P1 인터뷰'
    # 기록은 시트에만: 앱 기본 기입표(조사 기록 · 강의 메모 등)를 붙이지 않는다
    for x, d in days.items():
        for b in d.blocks:
            if (x == '2026-11-30' and b.t[:5] in ('08:00', '08:40', '10:10', '17:00')) or b.title.startswith('근무 중') or b.title.endswith('기록 다듬기') \
               or (x == '2026-12-03' and b.t[:5] in ('08:00', '09:00')):
                b.no_out = True


def week5d(weeks):
    # 11/30 20:24 사용자: P1이 바빠 11/30 → 12/1. P2 12/2 · 관찰 12/3 · 후속 12/4 (시트 세션 일정과 같게)
    days = {x: _day(weeks, x) for x in ('2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03')}
    for b in days['2026-11-30'].blocks:   # 오늘 블록 수 · 순서는 그대로 둔다(기록 id 보호)
        if b.t[:5] == '17:00':
            b.title = '근무 중 · P1 인터뷰 → 12/1로 미룸'
            b.steps = ('P1 선생님이 바빠 내일(12/1) 13:30 블록으로 옮겼다. 오늘은 할 것 없음.',
                       f'{SHEET} 세션 일정 탭: P1 날짜 12/1 · 상태 ‘잠정’(Claude가 고쳐 둠).')
            b.out = '없음'; b.chk = '세션 일정 탭 P1 날짜가 12/1인가.'
    def setmorning(date, blocks, sess):
        d = days[date]
        keep = [b for b in d.blocks if b.t[:2] == '22']
        d.blocks = list(blocks) + ([sess] if sess else []) + keep
    p = prep_blocks('2026-12-01')
    for b in p:
        b.steps = tuple(s.replace('11/27부터 기억 · 메모로 적을 수 있는 날을 채운다', '11/27부터 아직 빈 날을 기억 · 메모로 채운다') for s in b.steps)
    rp = [('질문 8개를 그대로 읽기 → 내 말투로 바꾸고 싶은 곳은 ‘질문 수정 기록’ 탭에 한 줄', '탭 맨 위 ‘순서’대로 시작 1 · 2 → 질문 1~8 → 올리는 모습 → 마무리 문장을 처음부터 끝까지 소리 내어 두 번 ¶ 질문은 고치지 않는다(v2 확정)'),
          ('질문 8개를 소리 내어 두 번 읽고, 이어서 묻기를 연습한다.', '맨 위 순서 · 문장 · 질문을 소리 내어 연습하고, 이어서 묻기를 준비한다.'),
          ('퇴근 전 1분에 한 줄 적는 알림을 휴대폰에 맞춘다 ¶ 사례 노트 5장에 “측정 시작 11/27” 한 줄', '어제 알림을 안 맞췄으면 퇴근 전 1분 알림 ¶ 폰에서 관찰 탭 · 과업 측정 탭을 열어 오늘 쓸 칸 위치를 확인'),
          ('이 그림이 목요일 관찰과 비교할 기준', '이 그림이 P1 · P2 이야기와 목요일 관찰을 비교할 기준')]
    for b in p:
        for x, y in rp:
            b.steps = tuple(s.replace(x, y) for s in b.steps)
    setmorning('2026-12-01', p, interview_session('P1', '2026-12-01'))
    setmorning('2026-12-02', [tidy('P1', '2026-12-02'), cards('P1', '2026-12-02', '08:30-10:00'), hta_block('2026-12-02')],
               interview_session('P2', '2026-12-02'))
    obs = [b for b in days['2026-12-03'].blocks if b.title.startswith('근무 중')][0]
    setmorning('2026-12-03', [tidy('P2', '2026-12-03'), cards('P2', '2026-12-03', '08:30-10:00', 'P1과 반대로 말한 카드는 테두리를 빨갛게.'), hyp_block('2026-12-03')], obs)
    for x in ('2026-12-02', '2026-12-03'):
        for b in days[x].blocks:
            b.steps = tuple(s.replace(' 정리 표 한 줄을', ' 기록의 사실 하나를').replace('정리 표 줄 수와 카드 수를 맞춰 본다', '답 칸에서 빠진 사실이 없는지 본다').replace('이 표가', '이 칸이') for s in b.steps)
            for c in ('P1', 'P2'):
                b.steps = tuple(s.replace(f'{c} 기록의 사실 하나를', f'시트 인터뷰 기록 {c} 답 칸의 사실 하나를') for s in b.steps)
    for d in days.values():
        for b in d.blocks:
            if b.title.startswith('근무 중') or b.title.endswith('기록 다듬기') or (d.date == '2026-12-01' and b.t[:5] in ('08:00', '09:00', '10:10')):
                b.no_out = True
    days['2026-11-30'].title = '관찰 준비와 기준선 (P1 인터뷰는 12/1로)'
    days['2026-12-01'].title = '인터뷰 준비 + 근무 중 P1 인터뷰'
    days['2026-12-02'].title = 'P1 정리 + 근무 중 P2 인터뷰'
    days['2026-12-03'].title = 'P2 정리 + 근무 중 관찰'

# --- 11/30 밤 점검: 12/1 · 12/2 블록 ---
def week5n(weeks):
    d1 = _day(weeks, '2026-12-01'); d2 = _day(weeks, '2026-12-02'); d3 = _day(weeks, '2026-12-03')
    # 11/30 20:24 P1 미룸 뒤: P1 정리 12/2 · P2 정리 12/3 · P1 원문 AI 요약은 12/1 밤
    for d, c in ((d1, 'P1'), (d2, 'P1'), (d3, 'P2')):
        for b in d.blocks:
            t = b.t[:5]
            if t == '08:00' and b.title.endswith('기록 다듬기'):
                b.steps = tuple(s.replace('다듬는다. 새 표 · 새 탭은 만들지 않는다.', '다듬는다 → 한 말과 [내 생각]이 섞인 줄이 없는지 본다. 새 표 · 새 탭은 만들지 않는다.')
                                 .replace('이 비었으면 관찰 탭을 보고 채운다', '이 비었으면 관찰 탭을 보고 채운다(올리는 모습을 12/3으로 미뤘으면 비워 둔다)') for s in b.steps)
                b.steps = (b.steps[0], f'{c} 인터뷰를 아직 못 했으면: 이 블록과 08:30 카드는 인터뷰 다음 날 아침에 한다. 오늘은 기준선(매일) 탭 빈 날만 채운다.') + tuple(b.steps[1:])
            if t == '08:30':
                other = '중심업무에 적으면 끝난 줄 안다 “여기다 쓰면 다 된 줄 알았어요”'
                new = other if c == 'P1' else '수업 끝나고 쉬는 시간에 폰으로 올린다 “쉬는 시간 말고는 못 해요”'
                b.steps = tuple(s.replace('답 칸의 사실 하나를 스티키 카드 한 장으로 만든다(사실 하나만)', '답 칸과 관찰 탭 ' + c + ' 줄의 사실을 하나씩 스티키 카드 한 장에 옮긴다')
                                 .replace('| 카드 만들기 |', '| 카드 만들기 (65분) |').replace('| 좋은 카드인지 |', '| 좋은 카드인지 (20분) |')
                                 .replace(f'{c}-01 | 분홍 | ' + other, f'{c}-01 | 분홍 | ' + new)
                                 .replace('P1과 반대로 말한 카드는 테두리를 빨갛게.', 'P1과 반대로 말한 카드는 번호 뒤에 ↔P1-03처럼 반대 카드 번호를 적는다(스티키에는 테두리 색 기능이 없다).')
                                 .replace('어디: FigJam 파일 CASE01 조사 ¶', '어디: FigJam 파일 CASE01 조사 ¶ ' + ('빈 곳 왼쪽 위부터 ¶' if c == 'P1' else 'P1 카드 아래 빈 곳 ¶')) for s in b.steps)
                b.steps = tuple(s for s in b.steps if not s.startswith('카드 예')) + ('카드 예 (지어낸 예시 · 그대로 쓰지 않는다)\n' + T(['번호', '색', '내용'], [f'{c}-01', '분홍', new]),)
            if t == '10:10' and b.title.startswith('P1 실제 순서'):
                b.why = '내가 예상한 순서(가설 2)와 P1의 실제 순서가 다른 곳이 문제의 위치다.'
                b.steps = (
                    '오늘 할 일: P1이 답안지를 올리는 순서를 HTA(목표 아래 단계를 나눈 그림)로 그린다 → 단계마다 근거 카드 번호가 있는지 확인한다 → 사례 노트 4장 가설 2의 예상 순서(답안지 찍기 → 앱 열기 → 업로드)와 다른 곳을 찾는다.\n'
                    '왜: 내가 예상한 순서와 실제 순서가 다른 곳이 문제의 위치다. 사례 페이지 ‘지금 과정’ 그림의 재료가 된다.',
                    '용어: HTA(계층적 과업 분석) = 맨 위에 목표, 그 아래 목표를 이루는 단계를 차례로 나눠 적는 그림 · 4가지 경우 = 사례 노트 2장 표(중심업무 · 시험 앱에 올렸나 ○✕). 위 자료(NN/g)는 12/4 08:00에 읽는다. 오늘은 아래 예시 그림만 본다.',
                    '올리는 모습을 아직 못 봤으면(12/3으로 미룸): 인터뷰에서 말한 순서로만 그리고, 12/3 관찰 뒤 다른 곳을 표시한다.',
                    '그림:hta_example',
                    ST(['①', '그리기 (30분)', '어디: FigJam CASE01 조사 › 08:30 P1 카드 오른쪽 빈 곳 ¶ S → 빈 곳 클릭 → 맨 위에 목표 ‘시험 정보 전하기’ → Esc ¶ 그 아래 한 줄로 단계 스티키(왼쪽부터 순서대로) ¶ 선은 긋지 않아도 된다(위 = 목표, 아래 = 단계 위치로 충분) ¶ 단계 스티키 둘째 줄에 근거 카드 번호(P1-07 등) ¶ 목표 아래 단계가 왼쪽부터 순서대로 보이면 성공'],
                       ['②', '비교 (20분)', '가설 2 예상 순서(찍기 → 앱 열기 → 업로드)와 다른 단계: 스티키 선택 → 색 동그라미 → 분홍 ¶ 4가지 경우(○○ · ○✕ · ✕○ · ✕✕) 중 P1이 말한 최근 날은 어디였는지 목표 스티키 옆에 한 줄']),
                    '다른 곳\n' + T(['단계', '예상(가설 2)', '실제(카드)'], ['답안지 올리기', '찍어서 바로 앱에 올림', '폰으로 찍어 PC로 옮김 (P1-07)']))
            if t == '10:10' and b.title.startswith('가설'):
                b.steps = tuple(s.replace('| ① | 판정 |', '| ① | 판정 (35분) |').replace('| ② | 새 가설 |', '| ② | 새 가설 (15분) |')
                                 .replace('가설마다 맞는 카드 · 반대 카드 번호를 적는다', '어디: FigJam CASE01 조사(P1 · P2 카드) → 앱 기입표 ¶ 가설마다 맞는 카드 · 반대 카드 번호를 적는다 ¶ 두 사람 모두 맞는 카드가 있고 반대 카드가 없으면 → 맞다 ¶ 반대 카드만 있으면 → 아니다 ¶ 한 사람뿐이거나 둘 다 있으면 → 아직 모름') for s in b.steps)
            if t == '22:00' and b.kind == 'AI':
                b.steps = tuple(s.replace('① P1 인터뷰 원문의 줄마다 번호를 붙인다(1, 2, 3…)', '① 시트 인터뷰 기록 탭 P1 답 칸을 복사해 메모장에 붙이고 줄마다 번호(1, 2, 3…)')
                                 .replace('P1 · 학생A로 바꾼다 학원 이름도 지운다', 'P1 · 학생A로 바꾼다. 학원 이름 · 과목처럼 누군지 알 수 있는 말도 지운다') for s in b.steps)


# --- 12/1 밤 점검: CASE01 자료는 시트 하나(사용자 결정 12/1) · 짧게 써도 결과 예시 ---
def week5e(weeks):
    d2 = _day(weeks, '2026-12-02'); d3 = _day(weeks, '2026-12-03'); d4 = _day(weeks, '2026-12-04')
    for d, c in ((d2, 'P1'), (d3, 'P2')):
        for b in d.blocks:
            t = b.t[:5]
            if t == '08:00' and b.title.endswith('기록 다듬기'):
                b.steps = tuple(s.replace('| ① | 빠진 말 (10분) | ' + c + ' 답 칸에서',
                                          '| ① | 빠진 말 (10분) | 답을 종이 · 휴대폰 메모에 적었으면 먼저 ' + c + ' 답 칸에 옮긴다 ¶ ' + c + ' 답 칸에서')
                                 .replace('[내 생각]마다 사례 노트 4장 가설 번호(가설1~4)를 붙인다',
                                          '[내 생각]마다 시트 ‘가설’ 탭 가설 번호를 붙인다(예: [바빠서 미루는 듯 · 가설 2])')
                                 .replace('후속 질문 ' + c + ' 칸이 찼는지 ¶',
                                          '후속 질문 ' + c + ' 칸이 찼는지 ¶ 핵심 발견은 가설 탭 아래 ‘핵심 발견’ 표 ' + c + ' 줄에도 한 줄(날짜 · 발견 · 관련 가설 · 한 말) ¶') for s in b.steps)
                b.steps = tuple(b.steps) + ('다듬은 예 (지어낸 예시 · 그대로 쓰지 않는다): 다듬기 전 ‘바빠서 나중에’ → 다듬은 뒤 ‘“수업 끝나면 바로 다음 수업이라 나중에 올려요” [쉬는 시간이 없어서 미루는 듯 · 가설 2]’',)
            if t == '08:30':
                b.steps = tuple(s.replace('카드 번호 ' + c + '-01, ' + c + '-02 …',
                                          '카드 번호: 답 칸 사실은 ' + c + '-01, ' + c + '-02 … · 관찰 탭 줄은 ' + c + '-O01, ' + c + '-O02 …') for s in b.steps)
            if t == '10:10' and b.title.startswith('P1 실제 순서'):
                b.steps = tuple(s.replace('사례 노트 4장 가설 2의 예상 순서', '시트 ‘가설’ 탭 가설 2의 예상 순서')
                                 .replace('4가지 경우 = 사례 노트 2장 표(중심업무 · 시험 앱에 올렸나 ○✕)',
                                          '경우별로 가는 길 = 시트 ‘과업 분석(HTA)’ 탭 맨 아래 표 4줄(앱에 답지 있음 · 앱에 범위만 · 중심업무에만 · 둘 다 없음)')
                                 .replace('4가지 경우(○○ · ○✕ · ✕○ · ✕✕) 중 P1이 말한 최근 날은 어디였는지 목표 스티키 옆에 한 줄',
                                          '‘경우별로 가는 길’ 4줄 중 P1이 말한 최근 날은 어느 줄인지 목표 스티키 옆에 한 줄 ¶ 가장 큰 차이 하나 → 시트 가설 탭 ‘핵심 발견’ 표 P1 줄(관련 가설 2)') for s in b.steps)
            if t == '10:10' and b.title.startswith('가설'):
                b.no_out = True
                b.out = '시트 가설 탭 결과 · 근거 칸'
                b.chk = '결과마다 근거 칸에 카드 번호가 있는가.'
                b.steps = (
                    '오늘 할 일: 시트 ‘가설’ 탭 가설 1~4를 P1 · P2 카드와 대 본다 → 결과 칸(아직 · 맞음 · 일부 맞음 · 틀림)과 근거 칸(카드 번호 · 짧은 한 말)을 채운다 → 두 사람 카드가 같은 쪽인지 다른 쪽인지 비교한다.\n'
                    '왜: 가설을 근거로 하나씩 지워 가야 다음 주 문제 정의가 “내 생각”이 아니라 “본 것”이 된다. 이 탭이 사례 페이지 ‘가설 → 발견’ 부분이 된다.',
                    '새 표는 만들지 않는다. 적는 곳은 시트 가설 탭뿐이다.',
                    ST(['①', '판정 (35분)', '어디: FigJam CASE01 조사(P1 · P2 카드) → 시트 가설 탭 ¶ 가설마다 맞는 카드 · 반대 카드 번호를 근거 칸에 적는다 ¶ 두 사람 모두 맞는 카드가 있고 반대 카드가 없으면 → 맞음 ¶ 맞는 카드와 반대 카드가 둘 다 있으면 → 일부 맞음 ¶ 반대 카드만 있으면 → 틀림 ¶ 한 사람 카드뿐이거나 카드가 없으면 → 아직 + 인터뷰 기록 탭 맨 아래 ‘후속 질문’ 칸에 물을 것 한 줄'],
                       ['②', '새 가설 (15분)', '카드에서 처음 보이는 이유가 있으면 가설 표 아래 빈 줄(6행)에 5번으로 추가 · 결과는 아직']),
                    '채운 예 (지어낸 예시 · 그대로 쓰지 않는다): 가설 1 · 결과 일부 맞음 · 근거 “P1-03 ‘중심업무에 쓰면 끝난 줄 알았어요’ / ↔ P2-05 ‘둘 다 올려요’”')
            if t == '22:00' and b.kind == 'AI':
                b.title = '출시 전 · 후 비교 도구 (AI)'
                b.out = '1203_전후비교.html, 시트와 비교한 표'
    for b in d4.blocks:
        b.steps = tuple(s.replace('시트 관찰 탭 행동마다 카드(P1-O01 · P2-O01 …)', '시트 관찰 탭에서 아직 카드가 없는 줄(12/3 관찰 등)마다 카드(P1-O01 · P2-O01 …)').replace('5분 | O1-04 |', '5분 | P1-O04 |') for s in b.steps)


# --- 12/2 08:27 사용자: 시트를 실무 기준으로 고쳤다(관찰 탭 → 인터뷰 기록 9~16번, 핵심 발견 → 가설 탭, HTA · 결정 기록 · 사용법 탭)
#     → 12/2~12/6 CASE01 블록을 지금 시트에 맞춘다. 적는 곳은 시트뿐(FigJam 카드 없음, 흐름 그림만 FigJam).
IV = '인터뷰 기록'

def _tidy2(c, date, col):
    return _new('08:00-08:30', '분석', f'{c} 기록 다듬기', [], [
        f'오늘 할 일: 어제 적은 시트 ‘{IV}’ 탭 {c} 칸({col}열)을 기억이 남아 있을 때 다듬는다. 새 표 · 새 탭은 만들지 않는다. 규칙은 ‘사용법’ 탭 2행.',
        ST(['①', '빠진 말 (10분)', f'종이 · 휴대폰에 적은 게 있으면 {col}열로 옮긴다 ¶ 비어 있는 번호(특히 1 · 2번)는 기억나는 만큼 · 확실하지 않으면 [기억 불확실]'],
           ['②', '나누기 (10분)', '한 말은 “따옴표”, 내 생각은 [대괄호 · 가설 번호] ¶ 올리는 모습은 13번 ‘본 것’ 줄로(9번 칸에 적었으면 옮긴다) · 시각을 모르면 [시각 모름] ¶ 10 · 11번 시각이 없으면 비워 두고 12/3 관찰에서 잰다'],
           ['③', '끝나고 3줄 (10분)', '22 질문 밖 말 · 23 핵심 발견 · 24 후속 질문 ¶ 10 · 11번이 비었으면 24번에 “12/3 올리는 모습 다시 보기”']),
        '다듬은 예 (지어낸 예시): 다듬기 전 ‘사진 찾느라 오래’ → 다듬은 뒤 ‘“찍어 놓은 사진을 다시 찾아야 해요” [사진첩을 거치는 단계가 하나 더 · 가설 2]’'],
        f'시트 {IV} {c} 칸 다듬기', '한 칸에 한 말과 [내 생각]이 섞이지 않았는가.', '기억이 남아 있을 때 다듬어야 그대로의 말이 남는다. 이 칸이 핵심 발견의 원본이다.', date)

def _find2(c, date, col, other=False):
    steps = [f'오늘 할 일: {IV} 탭 {c} 칸({col}열)의 사실을 ‘가설’ 탭 아래 ‘핵심 발견’ 표에 한 줄씩 옮기고 관련 가설 번호를 단다.\n'
             '왜: 사실 하나 = 한 줄로 나눠야 두 사람을 같은 줄에서 비교하고, 가설을 근거로 판정할 수 있다(GOV.UK · NN/g: 노트 하나에 관찰 하나).',
             ST(['①', '뽑기 (35분)' if other else '뽑기 (40분)', f'{col}열 1~24번에서 사실 하나 = 한 줄 ¶ 날짜(세션 날) · 핵심 발견(내 말로 한 문장) · 누구 {c} · 관련 가설 · 한 말(따옴표 그대로) ¶ 이미 적은 줄은 이 형식에 맞게 다듬는다 ¶ {c} 줄 6~10개가 보통'],
                ['②', '가설 잇기 (20분)' if other else '가설 잇기 (30분)', '줄마다 관련 가설 1~4 ¶ 어디에도 안 맞으면 관련 가설 칸에 ‘새’ → 12/3 10:10에 새 가설로 다룬다'],
                *([['③', 'P1과 다른 점 (15분)', 'P1 줄과 반대로 말한 줄은 핵심 발견 앞에 ↔ (예: ↔ P1과 달리 중심업무가 더 번거롭다)'],
                   ['④', 'P2 올리는 순서 (20분)', '과업 분석(HTA) 탭 31행 아래 표 P2 칸: 1 · 4 · 5 · 8 · 13번에서 단계를 순서대로 · 칸 끝에 근거 줄(#4) · 근거 없으면 [추정]']] if other else
                  [['③', '확인 (20분)', '한 말 칸이 따옴표 그대로인지 · 한 줄에 사실이 둘이면 나눈다 · 날짜 칸이 세션 날인지']])),
             '채운 예 (P1 실제 답에서): 12/1 | 찍어 둔 사진을 사진첩에서 다시 찾아 올려야 해서 오래 걸린다 | P1 | 2 | “찍어놓은 사진을 다시 찾아야하고…”']
    return _new('08:30-10:00', '분석', f'{c} 핵심 발견' + (' + P1과 다른 점' if other else ''), [], steps,
                f'가설 탭 핵심 발견 {c} 줄', '줄마다 한 말과 관련 가설이 있는가.', '이 표가 가설 판정과 사례 페이지 ‘발견’ 부분의 근거가 된다.', date)

def _order_p1(date):
    return _new('10:10-11:00', '분석', 'P1 올리는 순서 (HTA 탭)', [], [
        '오늘 할 일: P1이 시험 정보를 올리는 순서를 ‘과업 분석(HTA)’ 탭 31행 아래 ‘선생님 올리는 순서’ 표 P1 칸에 단계별로 적는다 → 가설 2 예상과 다른 곳을 찾는다.\n'
        '왜: 내가 예상한 순서와 실제 순서가 다른 곳이 문제의 위치다. 12/5 지금 흐름(As-is) 그림의 재료가 된다.',
        '용어: HTA(계층적 과업 분석) = 목표 아래 단계를 차례로 나눈 것. 위쪽 표는 내(받는 쪽) HTA, 31행 아래는 선생님(올리는 쪽) 순서.',
        ST(['①', '단계 (30분)', f'{IV} 1 · 4 · 5 · 8 · 13번 P1 칸에서 올리는 단계를 순서대로 한 칸씩 ¶ 칸 끝에 근거 줄(#4) ¶ 근거 없이 짐작한 단계는 [추정] ¶ 행이 모자라면 아래에 추가'],
           ['②', '비교 (20분)', 'F열 메모의 가설 2 예상(답지 찍기 → 앱 열기 → 업로드)과 다른 단계 → E열 ‘다른 곳’ ¶ 가장 큰 차이 하나 → 가설 탭 핵심 발견에 한 줄(P1 · 관련 가설 2)']),
        '채운 예 (P1 실제 답에서): 2 | 답지 찍기 | 갤럭시 카메라로 찍어 둔다 (#4) | | 앱에서 바로 못 찍는다 → 사진첩을 거침'],
        'HTA 탭 선생님 올리는 순서 P1 칸', '단계마다 근거 줄 번호나 [추정]이 있는가.', '예상과 실제가 다른 단계가 해결안이 들어갈 자리다.', date)

def _iv_session(c, date, col):
    return _sess('13:30-14:10', f'근무 중 · 인터뷰 {c} (질문 30분 + 올리는 모습 10분)', [
        f'근무 중 · 선생님 수업 없는 시간. 시트 ‘{IV}’ 탭을 휴대폰으로 열고 {c} 칸({col}열)에 0번부터 순서대로. 진행 규칙은 ‘사용법’ 탭 5~7행.',
        ST(['①', '0 시작 (2분)', '0번 문장 그대로 → 세션 일정 탭 메모 허락 ‘받음’'],
           ['②', '1~8 질문 (25분)', '2번은 “이유가 뭐예요?”로 바꾸지 않기 · 답이 한 단어면 ‘→ 이어서’ 바로'],
           ['③', '9~16 올리는 모습 (10분)', '9번 문장 → 보는 동안 묻지 않기 ¶ 10 연 시각 · 11 저장 시각(12 걸린 분 자동) ¶ 13 본 것 한 줄씩 시각과 함께, 멈추면 [멈춤], 궁금하면 끝에 ? ¶ 저장 뒤 ? 물어 14번 ¶ 15 [멈춤] 수 · 16 도움 없이 끝냈나 ¶ 올릴 시험이 없으면 12/3'],
           ['④', '17 마무리 + 끝나고 (3분 + 10분)', '17번 문장으로 내가 이해한 것 확인 ¶ 헤어진 뒤 10분 안에 22 · 23 · 24번 ¶ 핵심 발견 한 줄은 가설 탭에도 ¶ 세션 일정 상태 ‘확정’']),
        '13번 본 것 예 (지어낸 예시): 13:42 사진첩 열기 · 13:43 [멈춤] 오늘 찍은 사진 찾기 · 13:45 업로드 · 13:46 저장 ?(왜 확대해 보셨나)'],
        f'시트 {IV} {c} 칸', '올린 날과 안 올린 날을 실제 사례로 들어야 상황 때문인지 사람 때문인지 보인다.', date)

def week5f(weeks):
    days = {x: _day(weeks, x) for x in ('2026-12-02', '2026-12-03', '2026-12-04', '2026-12-05', '2026-12-06')}
    def rep(date, t, nb):
        for i, b in enumerate(days[date].blocks):
            if b.t[:5] == t:
                if getattr(b, 'extra', False): nb.extra = True
                if getattr(b, 'bid', None): nb.bid = b.bid
                nb.no_out = True
                days[date].blocks[i] = nb; return
        raise KeyError((date, t))
    # 12/2 (오늘): 블록 수 · 순서는 그대로(기록 id 보호)
    rep('2026-12-02', '08:00', _tidy2('P1', '2026-12-02', 'D'))
    rep('2026-12-02', '08:30', _find2('P1', '2026-12-02', 'D'))
    rep('2026-12-02', '10:10', _order_p1('2026-12-02'))
    rep('2026-12-02', '13:30', _iv_session('P2', '2026-12-02', 'E'))
    # 12/3
    rep('2026-12-03', '08:00', _tidy2('P2', '2026-12-03', 'E'))
    rep('2026-12-03', '08:30', _find2('P2', '2026-12-03', 'E', other=True))
    rep('2026-12-03', '10:10', _new('10:10-11:00', '분석', '가설 1차 판정', [], [
        '오늘 할 일: ‘가설’ 탭 가설 1~4를 핵심 발견 표(P1 · P2 줄)와 기준선 숫자에 대 본다 → 결과 칸(아직 · 맞음 · 일부 맞음 · 틀림)과 근거 칸을 채운다.\n'
        '왜: 가설을 근거로 하나씩 지워 가야 다음 주 문제 정의가 “내 생각”이 아니라 “본 것”이 된다. 이 탭이 사례 페이지 ‘가설 → 발견’ 부분이다.',
        ST(['①', '판정 (35분)', '판정 규칙은 사용법 탭 23행 ¶ 근거 칸: 핵심 발견 줄 요지 + 한 말 짧게 · 기준선 숫자(가설 1 ← 중심업무만, 가설 2 ← 범위만, 1주 집계 P~R열) ¶ 아직이면 인터뷰 기록 24번 후속 질문 칸에 물을 것 한 줄'],
           ['②', '새 가설 (15분)', '핵심 발견에서 관련 가설이 ‘새’인 줄이 있으면 가설 표 빈 줄(6행)에 5번 · 결과는 아직']),
        '채운 예 (지어낸 예시): 가설 2 | 일부 맞음 | P1 “찍어놓은 사진을 다시 찾아야” · ↔ P2 “쉬는 시간에 바로 올려요” · 범위만 1건'],
        '시트 가설 탭 결과 · 근거 칸', '결과마다 근거 칸에 핵심 발견이나 숫자가 있는가.', '근거 없는 판정은 면접에서 가장 먼저 무너진다.', '2026-12-03'))
    rep('2026-12-03', '13:30', _sess('13:30-14:10', '근무 중 · 관찰 (채점 담당 5분 + 올리는 모습 다시)', [
        f'근무 중. 기록은 시트 ‘{IV}’ 탭뿐.',
        ST(['①', '채점 담당 (5분)', f'{IV} 탭 맨 아래 ‘채점 담당 확인’ C1~C4 그대로 · 답은 D열 ¶ 세션 일정 탭 채점 담당 메모 허락 ‘받음’'],
           ['②', '올리는 모습 (각 10분)', '10 · 11번이 빈 사람(P1은 시각 없음)만 ¶ 같은 9~16번 칸에 적고 칸 앞에 ‘12/3’ ¶ 보는 동안 묻지 않기 · [멈춤] · ? 규칙은 인터뷰 때와 같다'],
           ['③', '정리 (5분)', '과업 측정 탭 출시 전 줄이 자동으로 찼는지 · 세션 일정 상태 ‘확정’']),
        '본 것 예 (지어낸 예시): 12/3 14:02 앱 열기 · 14:03 [멈춤] 반 고르기 · 14:05 사진 확대 안 됨 ?'],
        '시트 인터뷰 기록 · 과업 측정 탭', '말과 실제 행동이 다른 곳이 사용자도 의식하지 못한 불편이다.', '2026-12-03'))
    # 12/4
    rep('2026-12-04', '08:30', _new('08:30-10:00', '분석', '말과 행동 차이', [], [
        f'오늘 할 일: 사람마다 {IV} 1~8번(말한 것)과 13번(본 것)을 나란히 보고 다른 곳을 찾는다 → 가설 탭 핵심 발견에 ‘말≠행동’ 줄로 · HTA 탭 올리는 순서의 [추정]을 본 것으로 고친다.',
        ST(['①', '차이 (40분)', 'P1 · P2 각각: 1번에서 말한 순서 vs 13번 본 순서 ¶ 다르면 핵심 발견 줄 앞에 말≠행동 · 한 말 칸에는 말한 쪽 따옴표'],
           ['②', '채점 담당 (20분)', 'C2~C4 답을 핵심 발견에 한 줄씩(누구 = 채점 담당) ¶ 내 HTA 6.2(백지 답지 없음)와 같은지'],
           ['③', '순서 고치기 (30분)', 'HTA 탭 31행 아래 표: [추정] 단계를 13번 본 것으로 바꾸고 근거 줄을 #13으로 · E열 다른 곳 갱신']),
        '채운 예 (지어낸 예시): 말≠행동 · “바로 올려요”라고 했지만 실제로는 사진첩에서 2분 찾음 | P2 | 2 | “바로 올려요”'],
        '가설 탭 말≠행동 줄 · HTA 탭 순서', '말≠행동 줄마다 13번 근거가 있는가.', '사람은 자기 행동을 정확히 말하지 못한다. 차이가 가장 강한 근거다(NN/g: 말보다 행동).', '2026-12-04'))
    rep('2026-12-04', '10:10', _new('10:10-11:00', '분석', '빈 곳 찾기 → 후속 질문', [], [
        '오늘 할 일: 근거가 모자란 곳을 찾아 오늘 오후에 물을 질문을 사람마다 3개 이하로 만든다.',
        ST(['①', '빈 곳 (25분)', '가설 탭 결과 ‘아직’ · HTA 탭 [추정] 단계 · 핵심 발견 중 P1 · P2가 반대(↔)인 줄'],
           ['②', '질문 (25분)', f'{IV} 24번 후속 질문 칸에 사람마다 3개 이하 · 채점 담당은 채점 담당 확인 표 E열(메모) ¶ “지난번에 ○○라고 하셨는데, 그때 ○○는 어떻게 하셨어요?”처럼 그 사람이 한 말로 시작']),
        '질문 예 (지어낸 예시): “지난번에 쉬는 시간에 올린다고 하셨는데, 어제는 언제 올리셨어요?”'],
        '인터뷰 기록 24번 후속 질문', '질문마다 그 사람이 한 말로 시작하는가.', '정리하다 보면 빈 곳이 꼭 생긴다. 바로 물어야 다음 주 문제 정의가 근거로 선다.', '2026-12-04'))
    rep('2026-12-04', '13:30', _sess('13:30-13:50', '근무 중 · 후속 질문 (사람마다 3~5분)', [
        f'오늘 10:10에 적은 {IV} 24번 질문만 묻는다.',
        ST(['①', '묻기', '그 사람이 한 말로 시작 · 답이 짧으면 “그때 어떻게 하셨어요?”'],
           ['②', '적기', '같은 24번 칸 질문 뒤에 → 답 “한 말 그대로” ¶ 새 사실은 가설 탭 핵심 발견에 한 줄(날짜 12/4)'])],
        '인터뷰 기록 24번 칸', '정리하다 보면 빈 곳이 꼭 생긴다. 짧게 바로 물어야 다음 주 문제 정의가 근거로 선다.', '2026-12-04'))
    # 12/5 흐름 그림: 그림만 FigJam, 재료는 시트
    for b in days['2026-12-05'].blocks:
        if b.t[:5] == '13:00':
            b.steps = ('시험 정보가 선생님에게서 시험지 · 채점까지 가는 지금 흐름을 담당자별 줄(선생님 · 나(시험지) · 채점)로 그린다. 재료는 시트 과업 분석(HTA) 탭 두 표 · 기준선 칸별로 가는 길.',
                       ST(['①', '단계 놓기 (40분)', '어디: FigJam CASE01 조사(그림만 여기) ¶ 선생님 줄 = HTA 탭 31행 아래 순서 · 내 줄 = 위쪽 1~6 · E 예외 ¶ 기준선 5칸(답지 있음 · 범위만 · 중심업무만 · 미기재)으로 갈라지는 곳은 마름모 ¶ 가장 오래 걸리는 길(중심업무만 약 6분)에 빨간 선'],
                          ['②', '확인 (20분)', '단계마다 HTA 번호나 근거 줄(#13) · 근거 없는 단계에 ? ¶ 완성 그림 캡처를 사례 요약 탭 ‘사례 흐름’ 칸 옆 메모에 링크']),
                       '그림 예 (지어낸 예시): 선생님 줄 [답지 찍기] → [사진첩 찾기 ?] → [앱 업로드] … 내 줄 ◇앱에 답지? → 있음 [4.1 1분 8초] / 범위만 [4.2 3분 30초]')
            b.no_out = True; b.out = 'FigJam 지금 흐름 그림'
        if b.t[:5] == '14:10':
            b.steps = tuple(s.replace('세션 수·카드 수·기준선 측정 수', '세션 수 · 핵심 발견 줄 수 · 기준선 적은 날 수') for s in b.steps)
    rep('2026-12-06', '09:00', _new('09:00-11:00', '분석', '조사 1주 정리 → 사례 요약', [], [
        '오늘 할 일: 이번 주 근거로 시트 ‘사례 요약’ 탭을 채운다(문제 · 조사 결과) → 결정 기록을 남긴다. 다음 주 문제 정의의 출발점이다.',
        ST(['①', '조사 결과 (40분)', '가설 탭 핵심 발견에서 사람마다 가장 중요한 줄 3개 → 사례 요약 ‘조사 결과 (12/6)’ 칸에 요지 + 한 말 짧게'],
           ['②', '문제 다시 (40분)', '‘문제 (11/26 정의)’를 이번 주 근거로 고쳐 ‘문제 (12/6 다시)’ 칸에 ¶ 누가 · 언제 · 무엇이 막히나 · 근거(핵심 발견 · 기준선 숫자) 3개 이상'],
           ['③', '결정 기록 (30분)', '이번 주 정한 것(P1 날짜 변경, 관찰을 인터뷰 9~16번에 합침, 기준선 5칸 등) → 결정 기록 탭 한 줄씩(문제 · 선택지 · 고른 것 · 이유)']),
        '문제 예 (지어낸 예시): 갤럭시폰 선생님은 앱에서 바로 찍을 수 없어 사진첩을 거쳐야 해서, 수업 사이에 올리지 못하고 중심업무에만 적는다(P1 #4 · 중심업무만 2건/주).'],
        '사례 요약 탭 조사 결과 · 문제 (12/6)', '문제 문장마다 근거가 3개 이상인가.', '근거가 붙은 문제 문장이 사례 페이지의 첫 장이다.', '2026-12-06'))
    rep('2026-12-06', '13:00', _new('13:00-14:00', '분석', '기준선 1주 집계', [], [
        '오늘 할 일: 기준선(매일) 탭 P~R열 ‘1주 집계’(자동)를 확인하고 한 줄로 정리한다.',
        ST(['①', '확인 (30분)', '시작일 11/27 · 끝일 12/4인지 ¶ 빈 날이 있으면 기억 · 메모로 채울 수 있는지(모르면 비움) ¶ 적은 날 수가 칸마다 같은지'],
           ['②', '한 줄 (30분)', '사례 요약 ‘기준선 1주 (12/6)’ 칸: “○일 동안 고정 뺀 시험 ○개 중 답지 없음 ○% (범위만 ○ · 중심업무만 ○ · 미기재 ○) · 아침 평균 ○분”']),
        '한 줄 예 (지어낸 예시): 4일 동안 고정 뺀 시험 8개 중 답지 없음 63% (범위만 1 · 중심업무만 2 · 미기재 2) · 아침 평균 25분'],
        '사례 요약 기준선 1주 한 줄', '빈 날을 0으로 세지 않았는가.', '1월 출시 뒤 같은 방법으로 집계해 전후를 비교한다.', '2026-12-06'))
    rep('2026-12-06', '14:10', _new('14:10-15:00', '분석', '가설 2차 판정', [], [
        '오늘 할 일: 12/4 후속 질문 답과 1주 집계까지 넣어 가설 탭 결과 · 근거 칸을 다시 판정한다.',
        ST(['①', '판정 (35분)', '규칙은 사용법 탭 23행 · 12/3 판정과 달라진 가설은 근거 칸 끝에 (12/6 바뀜: 이유)'],
           ['②', '새 가설 (15분)', '이번 주 새로 보인 이유가 있으면 5번 이후로 추가 · 결과 아직']),
        '채운 예 (지어낸 예시): 가설 1 | 맞음 | P1 · P2 모두 중심업무가 익숙 · 중심업무만 2건/주 (12/6 바뀜: P2 인터뷰로 반대 근거 없음)'],
        '가설 탭 결과 · 근거', '바뀐 판정에 이유가 적혀 있는가.', '판정이 바뀐 과정 자체가 면접에서 조사 역량의 근거가 된다.', '2026-12-06'))


# --- 12/2 밤 점검: 12/3 · 12/4 블록을 시트 rev 279에 맞춤 ---
#  · HTA 탭 31행 아래 표 근거 표기 = ‘질문 4’(시트 머리글 · 사용자가 적은 방식), ‘#4’ 아님
#  · 인터뷰 기록 10 · 11번은 시각 칸(과업 측정 탭이 자동으로 가져감) → 날짜 ‘12/3’은 13번 칸 앞에만
#  · 관련 가설 없음 = ‘새’ 또는 빈 칸(사용법 22행)
#  · 12/4 08:00 강의: As-is는 12/5, 이해 블록 형식(예시 그림 + 내 작업에 대입)
def week5g(weeks):
    d3 = _day(weeks, '2026-12-03'); d4 = _day(weeks, '2026-12-04'); d5 = _day(weeks, '2026-12-05')
    def fix(b, pairs):
        out = []
        for s in b.steps:
            for a, z in pairs:
                s = s.replace(a, z)
            out.append(s)
        b.steps = tuple(out)
    for b in d3.blocks:
        t = b.t[:5]
        if t == '08:30':
            fix(b, [('어디에도 안 맞으면 관련 가설 칸에 ‘새’ → 12/3 10:10에 새 가설로 다룬다',
                     '어디에도 안 맞으면 관련 가설 칸에 ‘새’ → 10:10에 새 가설로 다룬다'),
                    ('과업 분석(HTA) 탭 31행 아래 표 P2 칸: 1 · 4 · 5 · 8 · 13번에서 단계를 순서대로 · 칸 끝에 근거 줄(#4) · 근거 없으면 [추정]',
                     '과업 분석(HTA) 탭 31행 아래 표 D열(P2 칸): 인터뷰 1 · 4 · 5 · 8 · 13번 P2 답에서 단계를 33행부터 한 칸에 하나씩 ¶ 칸 끝에 몇 번 질문 답인지(P1 칸처럼 ‘질문 4’) · 답에 없고 짐작이면 [추정] ¶ B열 단계 이름은 P1 기준이라 P2와 달라도 된다 · 줄이 모자라면 53행부터 이어서')])
        if t == '10:10':
            fix(b, [('핵심 발견에서 관련 가설이 ‘새’인 줄이 있으면', '핵심 발견에서 관련 가설이 ‘새’이거나 빈 줄이 있으면')])
        if t == '13:30':
            fix(b, [('같은 9~16번 칸에 적고 칸 앞에 ‘12/3’',
                     '같은 9~16번 칸에 적는다 ¶ 10 · 11번 칸에는 시각만(예: 14:02) · 날짜 ‘12/3’은 13번 본 것 칸 맨 앞에만 ¶ 왜: 10 · 11번은 과업 측정 탭이 걸린 분을 계산하는 칸이라 글자가 섞이면 계산이 안 된다'),
                    ('과업 측정 탭 출시 전 줄이 자동으로 찼는지 · 세션 일정 상태 ‘확정’',
                     '과업 측정 탭 출시 전 줄(2 · 3행) 시작 · 끝 · 걸린 분이 자동으로 찼는지 ¶ 거친 화면 수(H열)만 직접 · 세션 일정 탭 관찰 · 채점 담당 줄 상태 ‘확정’')])
    for b in d4.blocks:
        t = b.t[:5]
        if t == '08:00' and b.kind == '강의':
            b.title = '과업 분석 다시 보기 (NN/g 글)'
            b.why = '목표 → 단계 → 순서를 정하는 규칙(계획)으로 나눠 보면, 선생님 순서에서 빠졌거나 짐작한 단계가 보인다. 오늘 08:30 말과 행동 비교의 기준이 된다.'
            b.out = '앱 기입표 강의 메모'
            b.guide = '글로 된 자료다(영상 없음). 위 그림은 시트 P1 칸 실제 내용을 틀에 맞춰 묶은 예다.'
            b.steps = (
                '오늘 할 일: NN/g 글에서 과업 분석이 무엇을 나누는지 읽는다 → 아래 예시 그림과 시트 과업 분석(HTA) 탭 P1 순서를 나란히 본다 → 빠진 것(목표 · 언제 시작하나 · 언제 끝났다고 보나)을 찾는다.\n'
                '왜: 오늘 08:30 말과 행동 비교, 12/5 지금 흐름(As-is) 그림이 이 틀을 그대로 쓴다.',
                '자료에서 알아 갈 것: 과업을 목표 · 시작하는 일 · 단계 · 끝난 상태로 나누는 법, 단계 순서를 정하는 규칙(계획). 영상이 아니라 글이다(밤 점검 때 페이지를 열어 보지 못했다 — 글에 이 말이 없으면 아래 예시 그림으로 대신한다).',
                '그림:hta_parts_example',
                ST(['①', '읽기 (15분)', '위 자료 링크 → 글에서 과업 분석을 나누는 부분 · HTA(계층적 과업 분석) 부분까지 ¶ 목표 · 시작하는 일 · 단계 · 끝난 상태 · 계획에 해당하는 문장을 기입표 「과업 분석 틀」에 한 줄씩'],
                   ['②', '내 시트에 대입 (15분)', '시트 과업 분석(HTA) 탭 31행 아래 P1 순서(1~20줄)를 본다 ¶ 목표 · 시작하는 일(수업에서 시험을 낸 뒤) · 끝난 상태(업로드 확인)가 표에 있나? ¶ 없는 것은 F열 메모에 한 줄 · 위쪽 내 HTA처럼 계획 줄(“없으면 6 → 7 …”)이 필요한 곳 한 곳 표시']),
                '대입 예 (지어낸 예시): 끝난 상태가 없다 → ‘18 앱이 종료됨’ 뒤 다시 켜기를 반복하니 언제 끝났는지가 사람마다 다를 수 있다')
        if t == '08:30':
            b.steps = (b.steps[0] + '\n왜: 사람은 자기 행동을 정확히 말하지 못한다. 말과 본 것이 다른 곳이 가장 강한 근거다.',
                       '13번(본 것)이 빈 사람은 비교를 건너뛰고 10:10 빈 곳 찾기에 넣는다(P1은 9번 칸에 적은 본 것을 써도 된다).') + tuple(b.steps[1:])
            fix(b, [('[추정] 단계를 13번 본 것으로 바꾸고 근거 줄을 #13으로', '[추정] 단계를 13번 본 것으로 바꾸고 칸 끝을 ‘질문 13’으로')])
        if t == '10:10':
            b.steps = (b.steps[0] + '\n왜: 빈 곳을 그대로 두면 다음 주 문제 정의가 짐작이 된다. 오늘 오후 13:30 후속 질문에서 바로 묻는다.',) + tuple(b.steps[1:])
        if t == '13:30':
            b.steps = (b.steps[0] + ' 왜: 기억이 남아 있을 때 짧게 물어야 답이 정확하다.',) + tuple(b.steps[1:])
    for b in d5.blocks:
        if b.t[:5] == '13:00':
            fix(b, [('단계마다 HTA 번호나 근거 줄(#13)', '단계마다 HTA 번호나 근거(질문 13)')])


# --- 12/3 밤 점검: 시트 rev 436에 맞춤 ---
#  · 인터뷰 기록 번호가 바뀜: 9 본 것 · 10 연 시각 · 11 저장 시각 · 12 걸린 분 · 13 저장 뒤 ? 답 · 14 멈춘 횟수 · 15 도움 없이 · 16 마무리
#    끝나고 3줄(질문 밖 말 · 핵심 발견 · 후속 질문)은 번호 없이 21 · 22 · 23행. → 12/4 블록의 ‘13번 본 것’ · ‘24번 후속 질문’을 고친다.
#  · HTA 탭 선생님 순서 규칙(사용법 24행): 기준은 9번 본 것, 보지 못한 단계만 인터뷰 답에서 + (말)
#  · 12/5 09:00 업무용 화면: 옛 4줄 글 → 순서표(구글 캘린더 주 보기 → 390 일정 목록, 앱과 비교)
#  · 12/5 13:00 As-is: 줄 3개 그림 예시 · FigJam 파일 없을 때만 · 근거 ‘질문 9’
def gcal_block(b):
    b.title = '정보가 많은 업무용 화면 → 휴대폰 390'
    b.res = ('app_gcal',)
    b.steps = (
        '오늘 할 일: PC 업무 화면(구글 캘린더 주 보기) 1장에서 정보를 세고 → 같은 정보를 휴대폰 폭 390 화면 1장으로 다시 만든다 → 구글 캘린더 휴대폰 앱 화면과 비교해 무엇을 남기고 접었는지 본다.\n'
        '왜: 넓은 화면의 정보를 좁은 폭으로 옮길 때 무엇을 남기고 접을지 정하는 것이 업무용 앱 디자인의 핵심이다. CASE01 시험 앱(선생님이 휴대폰으로 올림)이 바로 이 경우다.',
        '이미 있는 것: 파일 ‘UI 따라 만들기’(11/27에 만듦 — 없으면 ⓪) · 새로 만드는 것: 페이지 훈련4 업무 화면, 부품 list-item, 화면 Frame 일정 목록-기본 · 일정 목록-오늘만',
        '쓰지 않는 것: 학원 중심업무 · 시험 앱 화면(학생 이름이 보인다). 연습용이라 포트폴리오에는 넣지 않는다.',
        '그림:dense_to_mobile',
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['일정 목록-기본', 'Vertical ↓ · Gap 0', '390', '844', 'header · content'],
            ['header', 'Horizontal → · Padding 16', 'Fill', 'Hug', '‘12월 1주’ 글자(W Fill) · ‘오늘’ 글자'],
            ['content', 'Vertical ↓ · Gap 0', 'Fill', 'Fill', 'date-text · list-item 2~3개를 날짜마다'],
            ['list-item (부품)', 'Horizontal → · Gap 12 · Padding 좌우 16 위아래 12', 'Fill', 'Hug', 'leading(시각) · content(제목 2줄)']),
        '순서표\n' + ST(
            ['⓪', '파일 (없을 때만)', '어디: Figma 홈(파일 목록 화면) ¶ 파일 UI 따라 만들기가 있으면 열고 ① ¶ 없으면: 오른쪽 위 + 버튼(또는 Create) → Design → 맨 위 가운데 Untitled 클릭 → UI 따라 만들기 → Enter (2분)'],
            ['①', 'PC 화면 캡처', '어디: 크롬 → Figma 캔버스 ¶ calendar.google.com → 오른쪽 위 보기 칸 ▾ → 주 ¶ 이번 주 일정이 3개보다 적으면 빈 칸을 클릭해 지어낸 일정을 더 넣는다(단어 시험 · 회의 등) ¶ 개인 일정이 보이면 캡처 뒤 회색 사각형으로 가린다 ¶ Win+Shift+S → 캘린더 화면을 끌어 캡처 ¶ Figma 레이어 패널 맨 위 Pages 옆 + → 훈련4 업무 화면 → Enter ¶ 캔버스 빈 곳 클릭 → Ctrl+V ¶ 레이어 이름 더블클릭 → 원본 → 마우스를 올리면 보이는 자물쇠 클릭 ¶ 캔버스에 주 보기 캡처가 보이면 성공 (12분)'],
            ['②', '정보 세기', '어디: 캔버스 › 원본 · 앱 기입표 「정보 세기」 ¶ 캡처에 보이는 정보 종류를 위에서부터 센다(날짜 · 요일 · 시각 · 일정 이름 · 장소 · 색 · 오늘 표시 · 이동 버튼 …) ¶ 종류마다 기입표 한 줄: PC에서 보이는 방식 · 휴대폰에서 남김/접음/뺌 · 이유 ¶ 상태(오늘 · 지난 일정)를 무엇으로 보여 주나도 한 줄 ¶ 8줄이 차면 성공 (15분)'],
            ['③-1', 'list-item 글자 3개', '어디: 캔버스 › 원본 아래 빈 곳 ¶ T → 빈 곳 클릭 → 09:00 입력 → Esc → 오른쪽 Typography 칸 크기 14 → 레이어 이름 더블클릭 → leading ¶ T → 09:00 오른쪽 옆 빈 곳 클릭 → 단어 시험 → Esc → 크기 16 · 굵기 칸 Bold → 이름 title ¶ T → 단어 시험 아래 빈 곳 클릭 → 3층 2반 → Esc → 크기 14 → Fill 칸 색 → 6B7280(회색) → 이름 description ¶ 글자 3개가 보이면 성공 (5분)'],
            ['③-2', 'list-item 묶기', '어디: 캔버스 · 오른쪽 Auto layout 칸 ¶ title · description Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 2 → 감싼 Frame 이름 더블클릭 → content ¶ leading · content Shift+클릭 → Shift+A → 방향 Horizontal(→) · Gap 칸 12 ¶ Padding 칸 좌우 16 · 위아래 12 ¶ 정렬 상자(점 9개) 왼쪽 위 점 → 시각이 제목 줄과 맞는다 ¶ W 칸 → 390 ¶ content 선택 → W 칸 ▾ → Fill container → 안의 title도 선택 → W 칸 ▾ → Fill container ¶ 왜: 제목이 길어도 오른쪽으로 넘치지 않고 줄이 바뀐다 ¶ 바깥 Frame 이름 더블클릭 → list-item → Ctrl+Alt+K(Create component) ¶ 레이어 패널 list-item 앞이 ◆, 왼쪽 시각 · 오른쪽 제목 두 줄이면 성공 (10분)'],
            ['④-1', 'header', '어디: 캔버스 › 원본 오른쪽 빈 곳 ¶ T → 클릭 → 12월 1주 → Esc → 크기 20 · Bold ¶ T → 오른쪽 옆 빈 곳 클릭 → 오늘 → Esc → 크기 14 ¶ 두 글자 Shift+클릭 → Shift+A → Horizontal(→) · Padding 칸 16 ¶ 12월 1주 선택 → W 칸 ▾ → Fill container ¶ 바깥 Frame 이름 → header ¶ 왼쪽 큰 글자 · 오른쪽 끝 ‘오늘’이면 성공 (5분)'],
            ['④-2', 'content (날짜별 목록)', '어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ T → 12월 1일 (화) → 크기 14 · Bold · 색 6B7280 → 이름 date-text ¶ Assets 탭 ◆ list-item을 date-text 아래로 끌어 놓기 → 일정 2개면 한 번 더 ¶ 놓은 list-item 안 글자를 캔버스에서 더블클릭 → 캡처의 시각 · 일정 이름 · 장소로 바꾼다 ¶ date-text 선택 → Ctrl+D → 다음 날짜로 바꾸고 그 아래에 list-item ¶ 날짜 2~3개가 되면 모두 Shift+클릭 → Shift+A → Vertical(↓) · Gap 칸 0 → 이름 content ¶ list-item을 모두 Shift+클릭 → W 칸 ▾ → Fill container ¶ 날짜 아래에 일정 줄이 쌓이면 성공 (15분)'],
            ['④-3', '화면 Frame에 넣기', '어디: 캔버스 · 레이어 패널 ¶ F → 빈 곳 끌기 → W 칸 390 · H 칸 844 → 이름 일정 목록-기본 ¶ 선택한 채 Shift+A → Vertical(↓) · Gap 칸 0 · Padding 칸 0 ¶ header를 Frame 안 맨 위로 끌어 파란 가로선이 보일 때 놓기 → W 칸 ▾ Fill container ¶ content를 header 아래 파란 가로선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container ¶ 잘못 들어갔으면 레이어 패널에서 header → content 순서로 끌어 고친다 ¶ 위에 header, 아래에 날짜별 일정 목록이 보이면 성공 (10분)'],
            ['⑤', '부품 바꿔 보기', '어디: 캔버스 › list-item 원본(◆) ¶ 일정 목록-기본 이름표 클릭 → Ctrl+D → 이름 일정 목록-오늘만 → 오늘이 아닌 날짜 묶음 Delete ¶ ③-2에서 만든 ◆ list-item 원본 선택 → Padding 칸 위아래 12 → 16 ¶ 두 화면의 일정 줄이 함께 높아지면 성공 → Ctrl+Z로 되돌려도 된다 ¶ 왜: 원본 하나를 고쳐 모든 화면이 함께 바뀌는 것이 부품을 쓰는 이유다 (8분)'],
            ['⑥', '앱과 비교', '어디: 휴대폰 · 앱 기입표 「앱과 비교」 ¶ 구글 캘린더 앱 → 왼쪽 위 메뉴(☰) → 일정 보기 캡처 · 앱이 없으면 위 ‘강의·자료’ App Store 화면 사진 ¶ 내 일정 목록-기본 옆에 놓고 3줄: 같게 한 것 · 다르게 한 것 · 앱이 남긴/뺀 정보 ¶ 3줄이 차면 성공 (13분)']),
        '막히면: 그 기능 이름만 유튜브에서 찾아 5~10분 영상 하나만 본다(예: “Figma auto layout fill container”). 강의를 처음부터 다시 듣지 않는다.',
    )
    b.out = '정보 세기 표, 일정 목록 2장(list-item 부품), 앱과 비교 3줄'
    b.chk = '휴대폰 화면에서 뺀 정보와 접은 정보가 무엇이고 왜 그랬는지 화면을 가리키며 말할 수 있는가.'
    b.why = '정보가 많은 PC 화면을 휴대폰 폭으로 옮기면서 남길 것 · 접을 것을 고르고, 같은 부품을 반복해 목록을 만든다. 면접 질문 “컴포넌트를 어떻게 나눴나요?”와 CASE01 시험 앱 화면에 그대로 쓴다.'
    b.guide = ''

def week5h(weeks):
    d4 = _day(weeks, '2026-12-04'); d5 = _day(weeks, '2026-12-05')
    for b in d4.blocks:
        t = b.t[:5]
        if t == '08:00' and b.kind == '강의':
            b.out = '앱 기입표 과업 분석 틀'
        if t == '08:30':
            b.steps = (
                f'오늘 할 일: 사람마다 {IV} 1~8번(말한 것)과 9번(올리는 모습에서 본 것)을 나란히 보고 다른 곳을 찾는다 → 가설 탭 핵심 발견에 ‘말≠행동’ 줄로 적는다 → HTA 탭 선생님 올리는 순서의 출처를 맞춘다.\n'
                '왜: 사람은 자기 행동을 정확히 말하지 못한다. 말과 본 것이 다른 곳이 가장 강한 근거다(NN/g: 말보다 행동).',
                f'{IV} 탭 번호(12/3 기준): 9 본 것 · 10 연 시각 · 11 저장 시각 · 13 저장 뒤 물어본 답 · 14 멈춘 횟수. 끝나고 줄(질문 밖 말 · 핵심 발견 · 후속 질문)은 번호 없이 21~23행.',
                ST(['①', '차이 (40분)', 'P1 · P2 각각: 1 · 3 · 4번에서 말한 순서 · 오래 걸린다는 곳 vs 9번 본 것 ¶ 다르면 가설 탭 핵심 발견 맨 아래 빈 줄에 한 줄: 날짜 12/4 · 핵심 발견 앞에 말≠행동 · 누구 · 관련 가설 · 한 말(말한 쪽 따옴표) ¶ 같으면 적지 않는다'],
                   ['②', '채점 담당 (20분)', f'{IV} 맨 아래 C2~C4의 D열 답을 핵심 발견에 한 줄씩(누구 = 채점 담당) ¶ HTA 탭 위쪽 6.2(채점 · 백지 답지 없음)와 같은지 → 다르면 6.2 메모 칸(G열)에 한 줄 ¶ D열이 비어 있으면(12/3에 못 했으면) 건너뛰고 10:10 질문에 넣는다'],
                   ['③', '순서 출처 맞추기 (30분)', 'HTA 탭 31행 아래 표(33~52행) · 규칙은 사용법 24행(기준은 9번 본 것) ¶ P1 칸(C열)은 출처가 있으니 그대로 · 9번에도 보이는 단계만 끝에 ‘· 질문 9’ 덧붙이기 ¶ 36행 ‘짐룬1’은 ‘질문1’ 오타 ¶ P2 칸(D열)은 출처가 비어 있다 → 9번에 있는 단계는 끝에 ‘질문 9’, 인터뷰 답에서만 나온 단계는 ‘(말)’ ¶ 본 것과 말이 다르면 F열 메모에 한 줄']),
                '채운 예 (시트 답에서 보이는 후보 · 그날만 그랬을 수 있으니 직접 확인): 날짜 12/4 · 핵심 발견 ‘말≠행동 사진첩에서 찾아 올리는 게 오래 걸린다고 했지만, 본 날은 사진찍기로 바로 찍었다’ · 누구 P2 · 관련 가설 2 · 한 말 “사진첩에서 해당하는 시험지를 찾아서 올리는 것 까지 시간이 오래 소요 됩니다.”')
            b.out = '가설 탭 말≠행동 줄 · HTA 탭 출처'
            b.chk = '말≠행동 줄마다 9번(본 것) 근거가 있는가.'
        if t == '10:10':
            b.steps = (
                '오늘 할 일: 근거가 모자란 곳을 찾아 오늘 오후에 물을 질문을 사람마다 3개 이하로 만든다.\n'
                '왜: 빈 곳을 그대로 두면 다음 주 문제 정의가 짐작이 된다. 오늘 오후 13:30 후속 질문에서 바로 묻는다.',
                ST(['①', '빈 곳 (25분)', '가설 탭 결과 칸: 근거가 한 사람뿐인 가설(사용법 23행 기준이면 ‘아직’) ¶ 핵심 발견 중 누구 칸이 빈 줄 · [추측]으로 끝난 줄(사실인지 내 생각인지 확인할 것만) ¶ 08:30에 찾은 말≠행동 후보 · P1 · P2가 반대(↔)인 줄'],
                   ['②', '질문 (25분)', f'{IV} ‘후속 질문’ 줄(23행) P1 칸(D열) · P2 칸(E열)에 사람마다 3개 이하 ¶ 채점 담당은 맨 아래 채점 담당 확인 표 E열(메모) · C2~C4가 비어 있으면 C1~C4를 그대로 묻는다 ¶ “지난번에 ○○라고 하셨는데, 그때 ○○는 어떻게 하셨어요?”처럼 그 사람이 한 말로 시작']),
                '질문 예 (지어낸 예시): “관찰 때는 사진을 바로 찍으셨는데, 수업 중에 미리 찍어 두실 때는 어떻게 올리세요?”')
            b.out = f'{IV} 후속 질문 줄(23행)'
        if t == '13:30':
            b.steps = (
                f'오늘 10:10에 적은 {IV} ‘후속 질문’ 줄(23행) 질문만 묻는다. 왜: 기억이 남아 있을 때 짧게 물어야 답이 정확하다.',
                ST(['①', '묻기', '그 사람이 한 말로 시작 · 답이 짧으면 “그때 어떻게 하셨어요?”'],
                   ['②', '적기', '같은 칸 질문 뒤에 → 답 “한 말 그대로” ¶ 새 사실은 가설 탭 핵심 발견에 한 줄(날짜 12/4)'],
                   ['③', '채점 담당 (비었을 때만 · 5분)', f'{IV} 맨 아래 C1~C4가 비어 있으면 지금 묻는다 · C1 메모 허락 → 세션 일정 탭 5행 H열 ‘받음’ · 상태 ‘확정’']))
            b.out = f'{IV} 후속 질문 줄 · 채점 담당 확인'
    for b in d5.blocks:
        t = b.t[:5]
        if t == '09:00':
            gcal_block(b)
        if t == '13:00':
            b.title = '지금 흐름(As-is) 그리기'
            b.steps = (
                '오늘 할 일: 시험 정보가 선생님 → 나(시험지) → 채점까지 가는 지금 흐름을 담당자별 3줄 그림으로 그린다 → 상자마다 시트 근거가 있는지 확인한다 → 가장 오래 걸리는 길과 막히는 곳을 표시한다.\n'
                '왜: 사례 페이지 ‘지금 흐름’ 그림이다. 12/6 문제 다시 쓰기와 다음 주 해결안이 이 그림에서 어디를 고칠지 고른다.',
                '재료: 시트 과업 분석(HTA) 탭 — 선생님 줄 = 31행 아래 표(33~52행) · 내 줄 = 위쪽 1~6 · E · 갈라지는 길 = ‘기준선 칸별로 가는 길’(23~28행). 그림만 FigJam, 글은 시트에 그대로 둔다.',
                '그림:asis_lanes_example',
                ST(['⓪', 'FigJam 파일 (없을 때만 · 3분)', '어디: Figma 홈(파일 목록 화면) ¶ FigJam 파일 CASE01 조사가 있으면 열고 ① ¶ 없으면: 오른쪽 위 + 버튼(또는 Create) → FigJam → 맨 위 파일 이름 클릭 → CASE01 조사 → Enter'],
                   ['①', '줄 3개 (7분)', '어디: FigJam 캔버스 · 아래 도구 막대 ¶ Section(섹션) 도구 → 가로로 길게 끌기 → 섹션 이름 더블클릭 → 선생님 ¶ 같은 방법으로 아래에 나 (시험지) · 채점 ¶ 세 줄이 위아래로 쌓이면 성공'],
                   ['②', '단계 상자 (25분)', '어디: FigJam › 각 줄 ¶ Shape(도형) 도구 → 네모 → 줄 안 클릭 → 단계 이름 입력 ¶ 선생님 줄: 33~52행을 4~6칸으로 묶기(시험 촬영 → 시험 찾기 → 시험 추가 → 업로드 확인 → 앱 꺼짐 · 다시 켜기) ¶ 내 줄: 위쪽 1 → 2 → 3 · 채점 줄: 6.1 · 6.2 ¶ 상자 안 둘째 줄에 근거: HTA 번호 · 질문 9(본 것) · (말)'],
                   ['③', '갈라지는 길 · 선 (15분)', '어디: FigJam › 내 줄 ¶ Shape 도구 → 마름모 → ‘3 추가 시험 확인’ 오른쪽에 놓고 답지? 입력 ¶ 마름모 뒤 상자 4개: 있음 4.1 · 범위만 4.2/4.3 · 중심업무만 4.4 · 미기재 E(HTA 25~28행 걸린 시간 같이) ¶ 상자에 마우스를 올리면 가장자리에 생기는 점을 끌어 다음 상자에 놓으면 연결선 ¶ 선생님 ‘시험 추가’ → 내 ‘3 추가 시험 확인’으로 줄을 넘는 선 1개'],
                   ['④', '표시 · 링크 (10분)', '가장 오래 걸리는 길(중심업무만 약 6분, HTA 27행) 선 선택 → 위에 뜨는 막대 색 → 빨강 ¶ 막히는 곳(18 앱 꺼짐 · 6.2 채점 막힘)은 분홍 스티키 ¶ 근거 없는 상자에 ? ¶ 오른쪽 위 Share → Copy link → 시트 사례 요약 탭 12행 ‘사례 흐름’ C열(빈 칸)에 붙여 넣기']))
            b.out = 'FigJam 지금 흐름 그림 · 사례 요약 12행 C열 링크'
            b.chk = '상자마다 근거(HTA 번호 · 질문 9 · (말))가 있는가.'
        if t == '14:10' and b.title.startswith('주간 기록'):
            b.steps = tuple(s.replace('세션 수 · 핵심 발견 줄 수 · 기준선 적은 날 수와 실제 시간을 적는다. 다음 주 추가 세션을 확정한다.', '다음 주에 더 볼 사람 · 날짜가 있으면 시트 세션 일정 탭에 줄을 더한다.') for s in b.steps)
            b.steps = ('오늘 할 일: 이번 주 숫자(세션 3번 · 핵심 발견 줄 수 · 기준선 적은 날 수)와 실제 걸린 시간을 적고 → 이름 점검 → 앱 ‘주간 회고’를 채운다.',) + tuple(b.steps)
    d5.title = 'UI 완성도 훈련 4회 · 업무용 화면 + 지금 흐름(As-is)'


# --- 12/4 밤 점검: 시트 rev 436 (12/3과 같음) ---
#  · 12/5 09:00: ‘→ 이름 ○○’ 줄을 ‘레이어 이름 더블클릭 → ○○’로(무엇의 이름인지), 구글 캘린더 앱 메뉴 이름 ‘일정’
#  · 12/5 13:00: ④ 카드 ‘어디:’ · 14:10 세션 수(P1 · P2 · 관찰 · 후속 질문)
#  · 12/6 09:00 · 13:00 · 14:10: 맨 위 ‘왜:’ · 시트 줄 번호(사례 요약 5 · 13 · 14행, 기준선 Q2 · R2 · 6 · 7행, 인터뷰 기록 23행, 가설 6행)
#    결정 기록 칸(날짜 · 문제 · 선택지 · 고른 것 · 이유)과 이미 적힌 12/1 기준선 5칸 줄은 다시 적지 않게, 9~16 → 9~15번(사용법 5행)
#    예시를 지금 시트 값에 맞춤(1주 집계 3일 · 13개 · 62%, 가설 3 P1 ↔ P2)
def week5i(weeks):
    d5 = _day(weeks, '2026-12-05'); d6 = _day(weeks, '2026-12-06')
    for b in d5.blocks:
        t = b.t[:5]
        if t == '09:00':
            out = []
            for x in b.steps:
                for a, z in [(' → 이름 title', ' → 레이어 이름 더블클릭 → title'), (' → 이름 description', ' → 레이어 이름 더블클릭 → description'),
                             (' → 이름 date-text', ' → 레이어 이름 더블클릭 → date-text'), (' → 이름 content', ' → 감싼 Frame 이름 더블클릭 → content'),
                             (' → 이름 일정 목록-기본', ' → 레이어 패널 Frame 이름 더블클릭 → 일정 목록-기본'),
                             (' → 이름 일정 목록-오늘만', ' → 레이어 패널 Frame 이름 더블클릭 → 일정 목록-오늘만'),
                             ('바깥 Frame 이름 → header', '바깥 Frame 이름 더블클릭 → header'),
                             ('왼쪽 위 메뉴(☰) → 일정 보기 캡처', '왼쪽 위 메뉴(☰) → 일정(날짜별 목록 보기) → 화면 캡처')]:
                    x = x.replace(a, z)
                out.append(x)
            b.steps = tuple(out)
        if t == '13:00':
            b.steps = tuple(x.replace('| ④ | 표시 · 링크 (10분) | 가장 오래', '| ④ | 표시 · 링크 (10분) | 어디: FigJam › 선 · 시트 사례 요약 탭 ¶ 가장 오래') for x in b.steps)
        if t == '14:10' and b.title.startswith('주간 기록'):
            b.steps = tuple(x.replace('이번 주 숫자(세션 3번 · 핵심 발견 줄 수 · 기준선 적은 날 수)', '이번 주 숫자(세션 4번: P1 · P2 인터뷰 · 12/3 관찰 · 12/4 후속 질문 / 가설 탭 핵심 발견 줄 수 / 기준선 적은 날 수)') for x in b.steps)
    def rep(t, nb):
        for i, b in enumerate(d6.blocks):
            if b.t[:5] == t:
                if getattr(b, 'extra', False): nb.extra = True
                if getattr(b, 'bid', None): nb.bid = b.bid
                nb.no_out = True
                d6.blocks[i] = nb; return
        raise KeyError(t)
    rep('09:00', _new('09:00-11:00', '분석', '조사 1주 정리 → 사례 요약', [], [
        '오늘 할 일: 이번 주에 찾은 사실로 시트 ‘사례 요약’ 탭의 조사 결과(13행) · 문제(5행) 칸을 채운다 → 문제 문장에 근거가 3개 이상 붙었는지 확인한다 → 11/26에 쓴 문제와 무엇이 달라졌는지 비교한다.\n'
        '왜: 근거가 붙은 문제 문장이 사례 페이지의 첫 장이고, 다음 주 해결안을 고르는 기준이 된다.',
        ST(['①', '조사 결과 정리 (40분)', '어디: 시트 › 가설 탭 아래쪽 ‘핵심 발견’ 표 (10~27행)'
                ' ¶ ‘누구’ 칸이 빈 줄이 있으면 E · A · 나 중 하나로 채운다'
                ' ¶ ‘관련 가설’ 칸이 빈 줄(지금 23 · 25 · 26 · 27행)은 맞는 가설 번호를 적고, 맞는 가설이 없으면 ‘새’라고 적는다'
                ' ¶ E · A · 나 각각에서 가장 중요한 줄을 3개씩 고른다. 중요한 줄 = 시험 앱에 답지가 안 올라오는 이유를 바로 보여 주는 줄'
                ' ¶ 고른 줄을 사례 요약 탭 13행 ‘조사 결과 (12/6)’ B열에 적는다. 한 항목 = 가설 결과(맞음 · 일부 맞음) + 요지 + 한 말 짧게'
                ' ¶ 13행에 이미 초안이 있으면 새로 쓰지 말고 빠진 것만 더한다'
                ' ¶ 왜: 13행이 사례 페이지의 ‘조사 결과’ 부분이 되고, ② 문제 문장의 근거도 여기서 가져온다.'],
           ['②', '문제 다시 쓰기 (40분)', '어디: 시트 › 사례 요약 탭 5행 ‘문제 (12/6 다시)’ B열'
                ' ¶ 4행 ‘문제 (11/26 정의)’를 먼저 읽고, 이번 주 조사와 맞지 않거나 빠진 곳을 찾는다'
                ' ¶ 5행 B열 문장을 고쳐 쓴다(지금 적힌 초안에서 시작). 다 쓰면 아래 5가지가 문장에 있는지 하나씩 본다'
                ' ¶ 누가 막히나 — 예: 선생님 E · A(올리는 쪽), 나(시험지 만들기 · 채점)'
                ' ¶ 언제 막히나 — 예: 수업 사이 짧은 시간에 올릴 때, 출근 직후 시험지를 만들 때'
                ' ¶ 무엇에서 막히나 — 예: 시험 앱을 잊음, 반 선택, ‘이미 올렸나’ 확인하려는 스크롤'
                ' ¶ 문장 끝 괄호에 근거 3개 이상 — 가설 탭 핵심 발견 행 번호(예: 21행) · 인터뷰 번호(예: A #2) · 기준선 숫자(예: 답지 없음 35%)'
                ' ¶ 맨 끝에 11/26과 다른 점 하나 — 예: (11/26과 다른 점: 번거로움보다 시험 앱이 덜 중요하게 느껴지는 게 컸다)'
                ' ¶ 왜: 근거가 없는 문제 문장은 면접에서 “그건 짐작 아닌가요?”라는 질문을 받는다. 11/26과 다른 점은 조사로 생각이 바뀌었다는 증거다.'],
           ['③', '결정 기록 결과 칸 채우기 (30분)', '어디: 시트 › 결정 기록 탭 F열 ‘결과’ (2~16행)'
                ' ¶ 이번 주에 정한 것은 이미 10~16행에 적혀 있다. 새 줄은 쓰지 않아도 된다'
                ' ¶ F열 ‘결과’가 빈 줄을 찾아, 그 결정으로 실제로 어떻게 됐는지 한 줄씩 적는다'
                ' ¶ 예: 6행(선생님 2명 인터뷰) → E 12/1 · A 12/2 · L 12/3에 마침. 두 사람이 달라 가설 3을 일부 맞음으로 판정할 수 있었다'
                ' ¶ 예: 12행(기준선 5칸) → 1주 집계에서 중심업무만 7 · 범위만 1이 나와 가설 1 쪽이 힘을 얻었다'
                ' ¶ 아직 결과를 모르는 줄은 비워 둔다'
                ' ¶ 왜: 면접에서 결정을 말하면 “그래서 어떻게 됐어요?”를 꼭 묻는다. 결과 칸이 그 답이다.']),
        '다 쓴 문제 문장 예 (Claude가 시트에 적힌 사실로 쓴 예 · 그대로 베끼지 말고 내 말로): 선생님(E · A)은 수업 사이에 시험 정보를 올릴 때, 학부모에게 알림이 가는 중심업무에는 꼭 적지만 직원만 보는 시험 앱은 잊거나 반 선택 · ‘이미 올렸나’ 스크롤에서 막혀 빠뜨린다. 그래서 1주 동안 선생님이 정한 시험 31개 중 11개(35%)가 앱에 답지 없이 왔고, 그날 출근 직후 나는 단어 시험 답을 사이트에서 찾거나(답지가 있을 때의 약 3배 시간) 백지 시험은 채점을 못 했다. (근거: 가설 탭 23 · 21 · 26행, A #2, 기준선 1주 35%) (11/26과 다른 점: 11/26에는 ‘두 곳에 올려야 해서 번거롭다’고 봤는데, 조사해 보니 시험 앱이 덜 중요하게 느껴지는 것과 올리는 화면의 반 선택 · 스크롤이 더 큰 원인이었다)'],
        '사례 요약 탭 5 · 13행, 결정 기록 탭', '문제 문장마다 근거가 3개 이상인가.', '근거가 붙은 문제 문장이 사례 페이지의 첫 장이다.', '2026-12-06'))
    rep('13:00', _new('13:00-14:00', '분석', '기준선 1주 집계', [], [
        '오늘 할 일: 기준선(매일) 탭 오른쪽 ‘주간 집계 (월~금 · 자동)’ 1주차 값을 확인한다 → 사례 요약 14행 한 줄과 숫자가 같은지 본다 → 중심업무만과 범위만을 비교해 가설 1 · 2 중 어느 쪽이 힘을 얻는지 본다.\n'
        '왜: 출시 전 숫자다. 1월 출시 뒤 같은 칸으로 다시 집계해 전후를 비교하고, 오늘 14:10 가설 판정의 숫자 근거가 된다.',
        ST(['①', '확인 (10분)', '어디: 시트 › 기준선(매일) 탭 Q열 ‘1주차’(11/30 월 ~ 12/4 금) ¶ 적은 날 5 · 시험 개수 51 · 답지 없음 비율 35%인지 본다 ¶ 주는 월~금으로 자동으로 묶인다. 다음 주(12/7~)부터 매일 적으면 오른쪽 ‘2주차’ 칸이 저절로 찬다'],
           ['②', '한 줄 (10분)', '어디: 시트 › 사례 요약 탭 14행 ‘기준선 1주 (12/6)’ B열 ¶ 이미 적혀 있다. Q열 숫자와 다른 곳만 고친다'],
           ['③', '가설과 비교 (10분)', '가설 1 = ‘중심업무만’이 많으면 힘을 얻음 · 가설 2 = ‘범위만’이 많으면 힘을 얻음 ¶ 1주차는 중심업무만 7 · 범위만 1 → 가설 1 쪽이 힘을 얻는다 ¶ 가설 탭 가설 1 · 2 근거 칸 끝에 이 숫자 한 줄이 있는지 본다(12/6 Claude가 적어 둠) ¶ 다 했으면 14:10으로']),
        '채운 예 (시트 실제 값): 5일 동안 선생님이 정한 시험 31개 중 11개(35%)가 답지 없음 (중심업무만 7 · 미기재 3 · 범위만 1) · 아침 평균 25분'],
        '사례 요약 14행 기준선 한 줄 · 가설 근거 숫자', '빈 날을 0으로 세지 않았는가.', '1월 출시 뒤 같은 방법으로 집계해 전후를 비교한다.', '2026-12-06'))
    rep('14:10', _new('14:10-15:00', '분석', '가설 2차 판정', [], [
        '오늘 할 일: 12/4 후속 질문 답 · 채점 담당 답 · 오늘 13:00 숫자를 넣어 가설 탭 가설 1~4의 결과 · 근거 칸을 다시 판정한다 → 12/3 판정과 달라진 곳을 표시한다.\n'
        '왜: 근거로 판정을 바꾼 과정이 면접에서 조사 역량을 보여 주는 근거가 되고, 다음 주 문제 정의에서 어느 가설을 풀지 정한다.',
        ST(['①', '새 근거 모으기 (10분)', '인터뷰 기록 탭 21행 ‘후속 질문’ D · E열의 답 · 맨 아래 L 확인 C2~C4 D열 답(12/3 받음 · 가설 탭 28행에 한 줄) · 가설 탭 24 · 25행(12/4 E 반응 · 요청) · 오늘 13:00 숫자 ¶ 비어 있으면 그 근거 없이 판정한다'],
           ['②', '판정 (25분)', '가설 1~4 결과 칸(D열) 규칙은 사용법 23행: 두 사람 다 맞음 → 맞음 · 맞음과 반대 섞임 → 일부 맞음 · 반대만 → 틀림 · 한 사람뿐 → 아직 ¶ 12/3 판정과 달라진 가설은 근거 칸(E열) 끝에 (12/6 바뀜: 이유)'],
           ['③', '새 가설 (15분)', '핵심 발견에서 관련 가설 칸이 빈 줄(지금 23행 ‘직원만 보는 앱이라 중요도가 낮다’)이 새 가설 후보 ¶ 가설로 삼을 것만 가설 탭 6행(5번)에 · 결과 칸 아직 · 확인 방법 한 칸']),
        '채운 예 (지금 시트 답 기준 · 판정은 내가 다시 한다): 가설 3 → 일부 맞음 · 근거: P1은 모름 ↔ P2는 같은 자리에서 일해 봐서 앎 (12/6 그대로: 두 사람이 반대라 사용법 23행 기준 일부 맞음)'],
        '가설 탭 결과 · 근거 · 5번', '바뀐 판정에 이유가 적혀 있는가.', '판정이 바뀐 과정 자체가 면접에서 조사 역량의 근거가 된다.', '2026-12-06'))


# --- 12/5 밤 점검: 12/7 어피니티 3블록 (시트 rev 436 + Claude가 가설 탭에 칸 이름만 추가: F9 묶음 · H8 초점 질문 · H9~K9 묶음 정리)
#  · FigJam 카드는 쓰지 않는다 → 핵심 발견 한 줄 = 카드 한 장. 묶음 이름은 가설 탭 F열, 묶음 정리는 H~K열.
#  · 옛 주제 예시(연락처 · 강사 확인 · 일정 변경) 삭제. 08:00은 이해 블록(예시 그림 + 내 표에 대입).
def week6a(weeks):
    d7 = _day(weeks, '2026-12-07')
    for w in weeks:   # 주 소개 글: FigJam 카드 대신 시트 핵심 발견 줄
        if w.n == 6:
            fx = lambda x: x.replace('원문 카드를 묶어', '가설 탭 핵심 발견 줄을 묶어').replace('근거 카드 번호', '근거 줄(가설 탭 행 번호)').replace('카드 번호', '핵심 발견 줄').replace('근거 번호', '근거 줄')
            w.goal = fx(w.goal)
            w.outputs = [(a, fx(b)) for a, b in w.outputs]
    def rep(t, nb, no_out=True):
        for i, b in enumerate(d7.blocks):
            if b.t[:5] == t:
                if getattr(b, 'extra', False): nb.extra = True
                if getattr(b, 'bid', None): nb.bid = b.bid
                nb.no_out = no_out
                d7.blocks[i] = nb; return
        raise KeyError(t)
    lec = _new('08:00-08:30', '강의', '어피니티 다이어그램과 함정 (NN/g 영상 · 글)', ['nng_affinity', 'nng_affinity_pit'], [
        '오늘 할 일: NN/g 영상 · 글에서 묶을 때 빠지는 함정 3가지를 본다 → 아래 예시 그림과 시트 가설 탭 핵심 발견 표를 나란히 본다 → 내 표에서 함정에 걸릴 곳과 내 초점 질문을 정한다.\n'
        '왜: 08:30 묶기를 같은 단어끼리가 아니라 같은 원인끼리 하기 위한 기준이다. 12/8 문제 후보표가 이 묶음에서 나온다.',
        '용어: 어피니티 다이어그램 = 사실 한 줄씩을 원인이 같은 것끼리 묶어 반복되는 문제를 찾는 방법. 초점 질문 = 묶기 전에 정하는 ‘무엇을 알고 싶은가’ 한 문장.',
        '자료에서 알아 갈 것: 함정 3가지 — 초점 질문 없이 묶기 · 같은 단어끼리 묶기(키워드 맞추기) · 한 사람 생각으로 쏠리기(집단사고). 묶음 이름은 동사가 든 짧은 문장으로.',
        '그림:affinity_sheet_example',
        ST(['①', '영상 · 글 (13분)', '어디: 위 ‘강의·자료’ 링크 ¶ 영상(5분)은 보기만 ¶ 글은 함정 3가지 제목 아래만 읽는다 ¶ 함정마다 글에서 한 줄 → 앱 기입표 「어피니티 함정」'],
           ['②', '내 표에 대입 (12분)', '어디: 시트 가설 탭 핵심 발견(10행부터) ¶ 키워드 맞추기: ‘사진’이 든 줄(13 · 14 · 15 · 16행)을 단어만 보고 한 묶음에 넣으면 원인이 몇 개 섞이나? ¶ 집단사고: 혼자 묶을 때는 남의 의견 대신 내 생각에 쏠린다. [추측]이 붙은 줄에 끌려갈 곳은? ¶ 각각 기입표 ‘내 핵심 발견 표에서는’ 칸에 한 줄'],
           ['③', '초점 질문 (5분)', '어디: 시트 가설 탭 J8칸(‘초점 질문 (12/7)’ 오른쪽) ¶ 내 CASE01에서 알고 싶은 것 한 문장 ¶ 해결책 단어(자동 인식 · 알림 · 버튼)가 들어가면 다시 쓴다']),
        '대입 예 (지어낸 예시): 키워드 맞추기 → ‘사진’ 줄을 한데 넣으면 “갤럭시에서 바로 못 찍음”과 “확인하려다 앱이 꺼짐”이 섞여 원인 둘이 하나로 보인다',
        '초점 질문 모양 (NN/g 글의 예): “왜 더 많은 사용자가 로그인하지 않는가?” — 내 질문은 내 주제로 내가 쓴다'],
        '앱 기입표 어피니티 함정 · 가설 탭 J8 초점 질문', '함정마다 내 표에서 걸릴 곳을 한 줄로 말할 수 있는가, 초점 질문에 해결책 단어가 없는가.',
        '초점 질문 없이 묶으면 ‘사진’ · ‘달력’ 같은 단어끼리 모여 원인이 안 보인다. 질문을 먼저 정해야 원인별로 묶인다.', '2026-12-07')
    lec.guide = '영상 1개(5분)와 글 1개를 보고 읽기만 하는 자료다(따라 하는 실습 아님). 위 그림은 시트 실제 줄로 묶음 하나만 채운 예다.'
    rep('08:00', lec, no_out=False)
    rep('08:30', _new('08:30-10:00', '분석', '핵심 발견 묶기 (가설 탭 G열)', [], [
        '오늘 할 일: 가설 탭 핵심 발견 줄마다 G열 ‘묶음 (12/7)’에 묶음 이름을 단다 → 같은 원인끼리 모였는지 초점 질문(J8)으로 확인한다 → 같은 단어로만 모인 묶음이 없는지 비교한다.\n'
        '왜: 핵심 발견 19줄(10~28행)이 원인 3~5개로 줄어야 12/8 문제 후보표를 쓸 수 있다. 묶음 이름이 그대로 문제 후보 문장이 된다.',
        '재료: 시트 가설 탭 핵심 발견(10행부터 맨 아래 줄까지). FigJam 카드는 쓰지 않는다 — 핵심 발견 한 줄 = 카드 한 장. 묶음 이름은 G열, 묶음 정리는 I~L열, 초점 질문은 J8칸(12/6 밤 점검 때 칸 이름만 넣어 둠 · F열 ‘처리’는 내가 적은 칸이라 그대로 둔다).',
        '그림:affinity_sheet_example',
        ST(['①', '빠진 사실 넣기 (15분)', '인터뷰 기록 탭 19행(질문 밖 말) · 15행(13번 물어본 답) · 21행(후속 질문 답)에서 핵심 발견에 아직 없는 사실만 ¶ 가설 탭 핵심 발견 맨 아래 빈 줄에 한 줄씩: 날짜 · 핵심 발견 · 누구 · 관련 가설 · 한 말 ¶ 이미 있는 사실과 같은 말이면 넣지 않는다'],
           ['②', '아이디어 줄 먼저 빼기 (10분)', '내가 떠올린 해결 아이디어 줄(지금 18 · 22행처럼 ‘~하면 좋겠다 · 필요해 보인다’로 끝난 줄)은 G열에 아이디어 ¶ 21행은 ‘E · A 둘 다 끝까지 스크롤한다’는 본 것이 들어 있어 아이디어로 빼지 않고 묶는다 ¶ 왜: 아이디어는 근거가 아니라 묶음 수에 넣지 않는다 · 12/14 주 해결안 후보로 쓴다'],
           ['③', '묶기 (40분)', '남은 줄을 위에서부터 하나씩: 앞에 쓴 묶음과 원인이 같으면 같은 이름 · 아니면 새 이름 ¶ F열 처리 칸에 ‘고침’이 있는 줄(13 · 15 · 25행)도 묶는다. 고쳤어도 그동안 안 올린 이유의 근거다 ¶ 묶음 이름은 “~해서 ~하게 된다”처럼 동사가 든 문장 ¶ ‘사진’ · ‘달력’처럼 단어만 같고 원인이 다르면 다른 묶음 ¶ 한 줄에 원인이 둘이면(예: 17행 스크롤 · 앱 꺼짐) 줄을 나누지 말고 G열에 묶음 이름 두 개를 ‘ / ’로 이어 적는다(줄 수는 두 묶음에 모두 들어간다 · 행 번호가 바뀌지 않게)'],
           ['④', '묶음 정리 표 (20분)', 'I열 ‘묶음 이름’(10행부터)에 G열에 쓴 이름을 하나씩(아이디어는 빼고) ¶ J열 줄 수는 자동으로 센다 · 0이면 G열과 글자가 다른 것 → G열 이름을 복사해 붙인다 ¶ 묶음이 6개를 넘으면 원인이 같은 것끼리 합친다 ¶ 묶음 3~5개 · J열에 0이 없으면 성공']),
        '묶은 예 (시트 실제 줄로 만든 한 묶음 · 나머지는 내가 정한다): 15행 ‘사진 확인 뒤 뒤로 가면 앱이 꺼진다’ → 묶음 ‘확인하려다 앱이 꺼져 다시 연다’ ↔ 13행 ‘갤럭시에 바로 찍기 없음’은 ‘사진’이 같아도 원인이 달라 다른 묶음'],
        '가설 탭 G열 묶음 · I~J열 묶음 정리', '묶음마다 같은 원인끼리인가, 단어만 같아 모인 묶음은 없는가.',
        '묶음 이름이 ‘~해서 ~하게 된다’ 문장이면 단어 모음이 아니라 원인과 결과가 된다. 그것이 문제 정의로 이어진다.', '2026-12-07'))
    rep('10:10', _new('10:10-11:00', '분석', '묶음 점검 → 강한 묶음 고르기', [], [
        '오늘 할 일: 묶음마다 줄 수와 누가 말했는지를 센다 → 한 사람 말뿐이거나 [추측]뿐인 묶음을 표시한다 → 근거가 강한 묶음과 12/6에 쓴 ‘문제 (12/6 다시)’ 문장을 비교한다.\n'
        '왜: 한 사람만 한 말은 그 사람 사정일 수 있다. 근거 수를 세 두면 12/8 문제 후보표에서 강한 문제부터 쓴다.',
        ST(['①', '누구 · 표시 (20분)', '가설 탭 K열 ‘누구’: 그 묶음 줄들의 누구 칸을 모아 E · A · L · 나 중에서 적는다 ¶ L열 ‘표시’: 한 사람뿐이면 1인 근거 · 나(HTA)뿐이면 내 기록만 · 줄이 모두 [추측]이면 추측만 · 둘 이상이면 비움'],
           ['②', '기준선 숫자 붙이기 (10분)', '묶음이 기준선 칸(범위만 · 중심업무만 · 미기재)과 이어지면 L열 끝에 숫자 ¶ 숫자는 12/6 13:00에 사례 요약 14행에 적은 1주 집계 값(예: 중심업무만 7건/5일)'],
           ['③', '어제 쓴 문제 문장 점검 (20분)', '어디: 사례 요약 탭 5행 ↔ 가설 탭 L열'
                ' ¶ 하려는 것: 어제 쓴 문제 문장이 튼튼한 근거 위에 있는지 본다'
                ' ¶ 묶음을 하나씩 보며, 그 내용이 5행 문장에 들어 있는지 찾는다'
                ' ¶ 문장에 있는데 근거가 약하면(한 사람 말뿐 · 추측뿐) → L열 표시 맨 앞에 ? = 썼지만 아직 확실하지 않음'
                ' ¶ 문장에 없는데 근거가 강하면(두 사람 이상) → L열 표시 맨 앞에 ★ = 문장에 빠진 중요한 것'
                ' ¶ 둘 다 아니면 아무것도 붙이지 않는다'
                ' ¶ ★ · ? 기호는 L열(표시)에만 쓴다. I열(묶음 이름)에 붙이면 J열 줄 수가 제대로 안 세어진다'
                ' ¶ 예: ‘사진을 따로 찍고 찾아서 올리느라 시간 소요’(E · 나) → 5행에 없고 두 사람 → ★'
                ' ¶ 왜: ★ 묶음은 내일 문제 후보표에 꼭 넣고, ? 묶음은 더 확인할 것으로 적는다.']),
        '채운 예 (지어낸 예시): I ‘확인하려다 앱이 꺼져 다시 연다’ · J 1 · K E · L 1인 근거 → 문제 문장에 들어 있으니 L열을 ? 1인 근거로'],
        '가설 탭 I~L 묶음 정리(누구 · 표시 · ★ · ?)', '묶음마다 누구와 표시가 있는가, ★ · ? 이유를 한 줄로 말할 수 있는가.',
        '한 사람만 한 말은 그 사람 사정일 수 있다. 근거 수를 세 두면 강한 문제와 약한 문제를 나눌 수 있다.', '2026-12-07'))


# --- 12/6 밤 점검: 12/8 문제 후보 · 반례 · AI 반대 의견을 시트(rev 519)로 다시 씀
#  · 사용자가 가설 탭 F열을 ‘처리’로 쓰고 12/5에 넣어 둔 H~K 칸을 비워서, Claude가 빈 칸에 다시 넣음:
#    G9 ‘묶음 (12/7)’ · I8 초점 질문(J8에 적음) · I9~L9 묶음 정리 · I19~M20 ‘문제 후보 (12/8)’ 표, 용어 · 칸 뜻 탭 17 · 18행.
#  · 옛 글(FigJam 후보표 · 근거 카드 · P1 · 앱 기입표) 삭제. 참여자 이름은 시트 기준 E · A · L.
def week6b(weeks):
    import aiplan as AP
    d8 = _day(weeks, '2026-12-08')
    def rep(t, nb, no_out=True):
        for i, b in enumerate(d8.blocks):
            if b.t[:5] == t:
                if getattr(b, 'extra', False): nb.extra = True
                if getattr(b, 'bid', None): nb.bid = b.bid
                nb.no_out = no_out
                d8.blocks[i] = nb; return
        raise KeyError(t)
    rep('08:00', _new('08:00-10:00', '분석', '문제 후보표 (가설 탭 I20 아래)', [], [
        '오늘 할 일: 어제 만든 묶음(가설 탭 I~L열)에서 문제 후보 3~5개를 골라 같은 탭 ‘문제 후보 (12/8)’ 표에 한 줄씩 쓴다 → 후보마다 근거 줄이 2개 이상인지 확인한다 → 12/6에 쓴 문제 문장(사례 요약 5행)과 비교해 빠진 후보를 찾는다.\n'
        '왜: 문제 하나를 정하기 전에 후보를 나란히 놓아야 12/9에 “왜 이 문제인가”를 근거로 고를 수 있다. 이 표가 사례 페이지 ‘문제 정의’의 재료다.',
        '적는 곳: 시트 가설 탭 I20 아래 표(칸: I 후보 · J 영향 · K 근거 줄 · L 반례 · M 아직 모르는 것). 반례 칸은 10:10에 채운다.',
        '그림:problem_sheet_example',
        ST(['①', '후보 고르기 (20분)', '어디: 시트 › 가설 탭 I~L열 묶음 정리'
                ' ¶ L열 표시에 ★가 있는 묶음, 줄 수(J열)가 2 이상인 묶음부터 고른다'
                ' ¶ 3~5개가 되게 고른다. 원인이 같은 묶음 둘은 후보 하나로 합친다'
                ' ¶ 1인 근거 · 추측만 묶음도 중요해 보이면 후보로 쓰고, M열에 무엇을 더 확인할지 적는다'],
           ['②', '후보 문장 쓰기 (40분)', '어디: 가설 탭 I21부터 아래로 I열'
                ' ¶ 한 후보 = 한 문장: 누가 · 언제 · 무엇에서 막혀서 · 어떻게 되나'
                ' ¶ 예: 갤럭시를 쓰는 E는 수업 사이에 올릴 때 사진첩을 거치고 확인 뒤 앱이 꺼져 올리기를 미룬다'
                ' ¶ 해결책 단어(자동 인식 · 알림 · 버튼)는 넣지 않는다. 그건 다음 주 해결안에서 다룬다'],
           ['③', '영향 · 근거 (30분)', '어디: 가설 탭 J · K열'
                ' ¶ J열 영향: 숫자가 있으면 숫자, 없으면 한 말을 짧게'
                ' ¶ 숫자는 전후 비교 탭 출시 전 값(E 4분 · 18화면, A 2분 · 13화면)과 사례 요약 14행(답지 없음 35%)에서 가져온다'
                ' ¶ 숫자 뒤에 어디서 나왔는지: 내가 본 것 = (관찰), 들은 것 = (말). 예: 일주일에 2~3번 (말, L)'
                ' ¶ K열 근거 줄: 가설 탭 핵심 발견 행 번호를 쓴다(예: 13 · 15 · 17행)'
                ' ¶ 근거 줄이 1개뿐이면 M열에 ‘근거 1줄’이라고 적어 둔다'],
           ['④', '어제 표시한 ★ · ? 옮기기 (20분)', '어디: 가설 탭 L열(묶음 표시) → I열(후보 문장)'
                ' ¶ 어제(12/7) L열에서 ★ 붙인 묶음이 후보 문장으로 들어갔는지 본다. 빠졌으면 후보로 하나 더 쓴다'
                ' ¶ ? 붙인 묶음으로 쓴 후보는 M열 ‘아직 모르는 것’에 무엇을 더 확인할지 적는다 (예: E 한 명만 말함 → A에게도 묻기)'
                ' ¶ 후보 3~5줄에 I · J · K열이 다 차 있으면 성공']),
        '채운 예: 위 그림의 한 줄은 시트 실제 줄(13 · 15 · 17 · 24행, 전후 비교 탭 숫자)로 Claude가 쓴 예다. 나머지 후보는 내 묶음에서 내가 쓴다.'],
        '가설 탭 문제 후보 (12/8) 표 I~K · M열', '후보마다 근거 줄이 2개 이상인가(1개면 M열에 적었나), 영향 숫자에 (관찰) · (말)이 붙었나.',
        '후보를 나란히 놓아야 “왜 이 문제인가”를 근거로 고를 수 있다.', '2026-12-08'))
    rep('10:10', _new('10:10-11:00', '분석', '반례 찾기 (가설 탭 L열)', [], [
        '오늘 할 일: 후보마다 ‘이 문제가 없었던 경우’를 시트에서 찾아 L열 반례에 적는다 → 반례 때문에 후보 문장을 좁혀야 하는지 본다 → 반례가 있는 후보와 없는 후보를 비교한다.\n'
        '왜: 반례를 스스로 찾아 둔 문제는 면접의 “다른 선생님은 괜찮지 않나요?”에 답할 수 있다. 12/9 우선순위를 정할 때 반례가 많은 후보는 뒤로 간다.',
        '반례를 찾는 곳 (시트 실제 예)\n' + T(['찾는 곳', '예'],
            ['인터뷰 기록 11행 E · A 비교', 'A(아이폰)는 사진 찍기가 바로 되고 뒤로 가도 앱이 안 꺼짐 → 갤럭시 후보의 반례'],
            ['기준선(매일) 6행 (12/4 금)', '백지 14개가 모두 답지 있음 → 답지 없음은 요일마다 다르다'],
            ['인터뷰 기록 8행 A 칸', '“저는 없었습니다(시험지를 많이 내지 않음)” → 따로 알려 달라는 연락은 E만'],
            ['가설 탭 24행', '12/3 고친 뒤 E “잘 되고 편하다” → 고친 뒤에는 그 문제가 없다']),
        ST(['①', '반례 찾기 (25분)', '어디: 위 표의 네 곳 + 가설 탭 핵심 발견 전체'
                ' ¶ 후보 하나씩: 같은 상황인데 막히지 않은 사람 · 날 · 경우가 있었나 본다'],
           ['②', '반례 적기 (15분)', '어디: 가설 탭 L열'
                ' ¶ 찾았으면: 행 번호 + 한 줄 (예: 인터뷰 기록 11행 · A는 앱이 안 꺼짐)'
                ' ¶ 못 찾았으면: 못 찾음(미확인)'
                ' ¶ 반례 때문에 후보가 좁아지면 I열 문장을 고친다 (예: 선생님 → 갤럭시를 쓰는 선생님)'],
           ['③', '아직 모르는 것 (10분)', '어디: 가설 탭 M열'
                ' ¶ 반례를 못 찾았거나 근거가 1줄인 후보는 무엇을 물으면 알 수 있는지 한 줄'
                ' ¶ 예: A는 시험 앱을 잊은 적이 있나? → 12/9 후속 확인에서 묻는다'
                ' ¶ 후보마다 L열이 차 있으면(못 찾음 포함) 성공'])],
        '가설 탭 L · M열', '후보마다 반례 칸이 차 있는가(못 찾음 포함), 반례로 좁힌 후보 문장을 고쳤는가.',
        '반례를 먼저 찾아 두면 면접에서 반대 질문에 근거로 답할 수 있다.', '2026-12-08'))
    for b in d8.blocks:
        if b.t[:5] == '22:00' and b.kind == 'AI':
            b.title = '문제 후보표에 대한 반대 의견 (AI)'
            b.out = '반대 의견 검토표'
            b.why = '혼자 보면 내 결론에 유리하게 읽게 된다. AI에게 반대 역할을 맡겨 약한 곳을 찾고, 받아들일지는 시트의 원래 줄을 열어 직접 판단한다.'
            b.steps = (
                AP.H('가설 탭 문제 후보표와 핵심 발견 표를 AI에 주고 반대 의견을 받는다 → 지적마다 시트의 그 행을 다시 열어 맞는지 확인한다 → 받아들인 지적과 버린 지적을 비교한다.',
                     '결정의 근거를 말하는 능력. 면접 단골 질문 “왜 이 문제를 골랐나요?”에 근거로 답하게 되고, 사례의 ‘AI를 어떻게 썼나’ 단락이 된다.'),
                AP.S(1, '자료 준비', 10, '시트 · 메모장',
                     '① 가설 탭 핵심 발견 표(9행부터 맨 아래 줄, A~E열)를 복사해 메모장에 붙인다',
                     '② 복사하면 시트 행 번호가 따라오지 않는다 → 메모장에서 줄마다 맨 앞에 시트 행 번호(10, 11 …)를 적는다',
                     '③ 같은 탭 문제 후보 표(I20부터 아래, I~M열)를 복사해 그 아래에 붙인다',
                     '· 올리기 전에: E · A · L은 그대로 두고, 학원 이름 · 학생 이름 · 반 이름이 있으면 지운다'),
                AP.S(2, 'AI로 반대 의견 받기', 10, 'AI 채팅창',
                     AP.P('너는 이 조사 결과에 반대하는 동료 디자이너야. 아래 ‘문제 후보’ 표와 ‘핵심 발견’ 표를 보고 ① 근거 행이 1개뿐이거나 한 사람 말뿐인 후보 ② 영향을 부풀린 곳(들은 말을 본 것처럼 쓴 숫자) ③ 반례가 있을 법한데 비어 있는 곳을 표(후보 | 지적 | 다시 볼 행 번호)로 찾아 줘. 칭찬은 빼고, 표에 없는 행 번호는 지어내지 마.')),
                AP.S(3, 'AI 지적 검토', 30, '시트를 옆에 열고',
                     '① 지적마다 AI가 댄 행 번호를 시트에서 연다',
                     '② 그 행이 없거나 내용이 다르면 → 기각(이유: AI가 지어냄)',
                     '③ 행 내용이 지적과 맞으면 → 받아들임 → 시트 후보 표에서 해당 칸을 고친다(예: 근거 1줄이면 M열에 적기)',
                     AP.T(['지적', '다시 본 행', '받아들임 · 기각', '이유'],
                          ['후보 2는 E 말뿐', '가설 탭 17 · 21행', '받아들임', '21행은 A도 함 → 근거 줄에 21행 추가']),
                     '· AI가 고친 문장을 그대로 쓰지 않는다. 받아들일지와 고친 문장은 내가 정한다'),
                AP.REC('반대 의견 내기', '시트에 없는 행 번호를 근거로 듦', '행을 열어 확인해 지적 5개 중 2개만 받아들임', '2번 · 0번 · 60분'))


def week6c(weeks):
    # 12/7 17:31 사용자: 인터뷰가 끝났으니 문제 정의를 오늘로 당기고 하루씩 앞당긴다.
    # 새 기준: 블록 하나 = 끝나면 손에 쥐는 결과물 하나.
    d7 = _day(weeks, '2026-12-07')
    for i, b in enumerate(d7.blocks):          # 오늘 기록 id 고정(새 블록이 끼어도 밀리지 않게) · 22:00은 apply 끝에서
        if not getattr(b, 'bid', None):
            b.bid = f'w06d0b{i}'
    pd = _new('18:00-19:30', '분석', '문제 정의 확인 (이미 있음 · 10분)', [], [
        '오늘 할 일: 문제 정의는 12/6에 이미 썼다(시트 ‘한눈에’ 탭 7번 = 사례 요약 5행). 새로 쓰지 않는다. 오늘 만든 묶음과 어긋나는 곳만 고친다.\n'
        '왜: 이미 한 일을 다시 쓰면 시간만 든다. ‘한눈에’ 탭에서 ‘완료’인 단계는 확인만 한다.',
        ST(['①', '확인 (10분)', '어디: 시트 › 한눈에 (포폴 순서) 탭 7번 줄 ¶ 오늘 ★ 묶음(사진을 따로 찍고 찾아서 · 시험 · 반 · 날짜 헤맴 · 우선순위에서 밀림)이 문장에 다 있는지 본다 ¶ 빠진 게 있으면 사례 요약 5행에 그 말만 더한다 · 다 있으면 끝 ¶ 남은 시간은 쉬거나 내일 블록을 미리 본다'])],
        '사례 요약 5행 (확인만)', '오늘 ★ 묶음이 문제 문장에 다 들어 있는가.',
        '이미 쓴 문제 정의는 다시 쓰지 않고 확인만 한다.', '2026-12-07')
    pd.no_out = True; pd.extra = True; pd.bid = 'w06d0x1'
    d7.blocks.append(pd)

    d8 = _day(weeks, '2026-12-08')
    keep = [b for b in d8.blocks if getattr(b, 'extra', False) or b.t[:2] >= '13']
    sc = _new('08:00-11:00', '분석', '성공 기준 (전후 비교 탭에 목표 숫자)', [], [
        '오늘 할 일: 어제 확정한 문제 문장에서 줄이고 싶은 것을 고른다 → 전후 비교 탭 지표마다 목표 숫자를 적는다 → 1/8 출시 뒤 같은 표로 잴 수 있는지 확인한다.\n'
        '왜: 목표 숫자가 있어야 “얼마나 좋아졌나요?”에 답할 수 있고, 다음 주 해결안을 고르는 기준이 된다.',
        ST(['①', '지표 고르기 (40분)', '어디: 시트 › 전후 비교 탭 5~18행'
                ' ¶ 어제 문제 문장의 ‘무엇에서 막혀서’와 ‘그래서’에 이어지는 지표에 표시한다'
                ' ¶ 예: 답지를 빠뜨린다 → 5행 답지 없음 비율 · 헤맨다 → 11~16행 걸린 분 · 화면 수 · 멈춘 곳'
                ' ¶ 문제와 이어지지 않는 지표는 목표를 비워 둔다'],
           ['②', '목표 숫자 적기 (80분)', '어디: 전후 비교 탭 G4칸에 ‘목표’라고 적고, G5부터 지표마다'
                ' ¶ 지금 값(B열)을 보고 1/8 뒤 바라는 값을 적는다. 예: 답지 없음 33% → 10% 이하'
                ' ¶ 목표 옆 H열에 왜 그 숫자인지 한 줄. 예: 고정 시험처럼 ‘선생님이 깜빡해도’ 빠지지 않게'
                ' ¶ 걸린 분 · 화면 수는 지금 값의 절반 정도를 목표로 잡고, 근거는 ‘E 18화면 중 시험 찾기 · 확인이 반’처럼 HTA에서'
                ' ¶ 왜: 근거 없는 목표는 면접에서 “왜 10%인가요?”에 막힌다'],
           ['③', '잴 수 있나 확인 (40분)', '어디: 전후 비교 탭 · 기준선(매일) 탭'
                ' ¶ 목표마다 1월에 같은 방법으로 잴 수 있는지 본다(기준선 매일 기록 · 과업 측정 25~26행)'
                ' ¶ 잴 수 없는 목표는 지운다'
                ' ¶ 사례 요약 탭 5행 아래에 ‘성공 기준’ 한 줄로 옮겨 적는다. 예: 답지 없음 33% → 10% 이하, 올리기 4분 → 2분 이하']),
        '결과 예 (지어낸 예시): G5 10% 이하 · H5 선생님이 깜빡해도 앱이 답지를 받게 · G11 2분 이하 · H11 시험 찾기 · 확인 단계를 줄이면 반으로 줄어든다(HTA)'],
        '전후 비교 탭 G · H열 목표와 이유', '목표마다 지금 값 · 바라는 값 · 이유가 있고, 1월에 같은 방법으로 잴 수 있는가.',
        '숫자로 된 목표가 있어야 결과를 말할 수 있다.', '2026-12-08')
    sc.no_out = True
    d8.blocks = [sc] + keep
    import aiplan as AP
    for b in d8.blocks:
        if b.t.startswith('22:00') and b.kind == 'AI':
            b.title = '문제 문장에 대한 반대 의견 (AI)'
            b.out = '반대 의견 검토표'
            b.steps = (
                AP.H('어제 확정한 문제 문장(사례 요약 5행)과 가설 탭 핵심 발견 표를 AI에 주고 반대 의견을 받는다 → 지적마다 시트의 그 행을 다시 열어 맞는지 확인한다 → 받아들인 지적과 버린 지적을 비교한다.',
                     '결정의 근거를 말하는 능력. 면접 단골 질문 “왜 이 문제를 골랐나요?”에 근거로 답하게 되고, 사례의 ‘AI를 어떻게 썼나’ 단락이 된다.'),
                AP.S(1, '자료 준비', 10, '시트 · 메모장',
                     '① 사례 요약 탭 5행 문제 문장을 복사해 메모장 맨 위에 붙인다',
                     '② 가설 탭 핵심 발견 표(9행부터 맨 아래 줄, A~E열)를 복사해 그 아래에 붙인다',
                     '③ 복사하면 시트 행 번호가 따라오지 않는다 → 줄마다 맨 앞에 시트 행 번호(10, 11 …)를 적는다',
                     '· 올리기 전에: E · A · L은 그대로 두고, 학원 이름 · 학생 이름 · 반 이름이 있으면 지운다'),
                AP.S(2, 'AI로 반대 의견 받기', 10, 'AI 채팅창',
                     AP.P('너는 이 조사 결과에 반대하는 동료 디자이너야. 맨 위 ‘문제 문장’과 아래 ‘핵심 발견’ 표를 보고 ① 문장 속 주장 중 근거 행이 1개뿐이거나 한 사람 말뿐인 부분 ② 영향을 부풀린 곳(들은 말을 본 것처럼 쓴 숫자) ③ 핵심 발견에는 있는데 문장에 빠진 중요한 사실을 표로 찾아 줘. 표 칸은 지적 · 다시 볼 행 번호. 칭찬은 빼고, 표에 없는 행 번호는 지어내지 마.')),
                AP.S(3, 'AI 지적 검토', 30, '시트를 옆에 열고',
                     '① 지적마다 AI가 댄 행 번호를 시트에서 연다',
                     '② 그 행이 없거나 내용이 다르면 → 기각(이유: AI가 지어냄)',
                     '③ 행 내용이 지적과 맞으면 → 받아들임 → 사례 요약 5행 문장에서 그 부분을 고친다',
                     AP.T(['지적', '다시 본 행', '받아들임 · 기각', '이유'],
                          ['‘사진 찾느라’는 E 말뿐', '가설 탭 16행', '기각', '16행은 E와 나 둘 다 겪음']),
                     '· AI가 고친 문장을 그대로 쓰지 않는다. 받아들일지와 고친 문장은 내가 정한다'),
                AP.REC('반대 의견 내기', '시트에 없는 행 번호를 근거로 듦', '행을 열어 확인해 지적 5개 중 2개만 받아들임', '2번 · 0번 · 60분'))


def week6d(weeks):
    # 12/7 18:07 사용자 확정: 블록 하나 = 결과물 하나, 하루씩 당김(12/9~12/15). 실무 단계(반례 · 비슷한 앱 · HMW · 평가 기준 · 상태 정의)는 합친 블록 안에 남김.
    import aiplan as AP
    def setday(date, new):
        d = _day(weeks, date)
        keep = [b for b in d.blocks if getattr(b, 'extra', False) or b.kind == 'AI' or '주간 기록' in b.title]
        for b in new:
            if not getattr(b, 'extra', False): b.no_out = True
        d.blocks = new + keep
        return d
    W = '왜: '
    # 12/9 수 — As-is 다듬기 + 조사 요약
    asis = _new('08:00-09:00', '분석', 'As-is 흐름 다듬기 (FigJam)', [], [
        '오늘 할 일: 12/5에 그린 지금 흐름 그림에 12/7 문제 문장의 막히는 곳을 표시한다 → 상자마다 근거가 있는지 확인한다 → 처음 보는 사람이 30초 안에 알아보는지 본다.\n'
        '왜: 사례 페이지의 ‘지금은 이렇게 돌아간다’ 그림이다. 다음 주 바뀐 흐름(To-be)과 나란히 놓고 비교한다.',
        ST(['①', '열기 (5분)', '어디: FigJam › CASE01 조사 › 지금 흐름'
                ' ¶ 12/5에 그린 세 줄(선생님 · 나 · 채점)이 다 있는지 본다'
                ' ¶ 빠진 상자가 있으면 시트 과업 분석(HTA) 탭을 보고 그 상자만 더 그린다'],
           ['②', '막히는 곳 표시 (35분)', '어디: 같은 그림'
                ' ¶ 12/7 문제 문장에 나온 막히는 곳(시험 앱을 미룸 · 사진을 찾아 올림 · 시험 · 반 · 날짜를 찾다 헤맴)에 해당하는 상자를 분홍으로 칠한다'
                ' ¶ 분홍 상자 옆에 근거 한 줄을 붙인다. 예: 묶음 ‘우선순위에서 밀린다’ · A #2'
                ' ¶ 결과가 나타나는 상자(내 줄 4.2 · 채점 6.2)에 숫자를 붙인다. 예: 3분 30초 · 답지 없음 35%'],
           ['③', '알아보기 쉽게 (20분)', '어디: 같은 그림'
                ' ¶ 상자 글자를 다섯 단어 안으로 줄인다'
                ' ¶ 그림 맨 위에 제목 한 줄을 쓴다. 예: 지금 — 선생님이 답지를 빠뜨리면 나와 L이 막힌다'
                ' ¶ 왜: 면접관은 그림을 오래 보지 않는다. 어디서 막히는지가 먼저 보여야 한다']),
        ], 'FigJam 지금 흐름 완성본', '분홍 상자마다 근거가 붙어 있고, 제목만 읽어도 문제가 보이는가.', '이미 그린 그림이라 다듬기만 한다.', '2026-12-09')
    summ = _new('09:00-11:00', '분석', '조사 결과 확인 (이미 정리됨 · 20분)', [], [
        '오늘 할 일: 조사 결과는 12/7에 묶음으로 정리돼 있다(시트 ‘한눈에’ 탭 5번 = 사례 요약 13행). 새로 쓰지 않는다. 읽어 보고 사실과 다른 곳만 고친다.\n'
        '왜: 이미 한 일을 다시 쓰지 않는다. 포트폴리오에 넣을 때 고르면 된다.',
        ST(['①', '확인 (20분)', '어디: 시트 › 한눈에 (포폴 순서) 탭 5번 줄 ¶ ①~⑤가 내가 들은 · 본 것과 맞는지 읽는다 ¶ 틀린 곳은 사례 요약 13행에서 고친다 · 맞으면 끝 ¶ 소리 내어 30초: “조사해 보니 ○○ 때문에 답지를 빠뜨렸고, 그래서 ○○가 막혔다” ¶ 남은 시간은 쉬거나 다음 블록을 미리 본다'])],
        '사례 요약 13행 (확인만)', '13행만 읽고 5행 문제 문장이 왜 나왔는지 30초로 말할 수 있는가.', '이미 정리한 조사 결과는 다시 쓰지 않고 확인만 한다.', '2026-12-09')
    setday('2026-12-09', [asis, summ])
    # 12/10 목 — 아이디어 스케치
    sk = _new('08:00-11:00', '제작', '해결 아이디어 스케치 (종이 → FigJam)', [], [
        '오늘 할 일: 비슷한 앱에서 단계를 줄인 방법을 본다 → 문제 문장으로 ‘어떻게 하면 ~할까?’ 질문 3개를 만든다 → 질문마다 스케치를 여러 개 그려 FigJam에 모은다.\n'
        '왜: 처음 떠오른 안 하나로 가면 “다른 안은 생각해 봤나요?”에 답할 수 없다. 내일 이 스케치들 중에서 고른다.',
        '용어: HMW(How Might We) = 문제를 ‘어떻게 하면 ~할 수 있을까?’ 하는 질문으로 바꿔 아이디어를 내기 시작하는 방법이다. 따로 읽을 문서는 없다.',
        ST(['①', '비슷한 앱 보기 (30분)', '어디: 내 휴대폰'
                ' ¶ 사진을 빨리 올리는 앱 2개(예: 당근 판매글 쓰기 · 카카오톡 사진 보내기)와 날짜를 고르는 앱 1개(예: 휴대폰 기본 캘린더)를 연다'
                ' ¶ ‘사진 올리기’와 ‘날짜 · 대상 고르기’ 화면을 캡처한다'
                ' ¶ 앱마다 단계를 줄인 방법 한 줄을 메모한다. 예: 카톡은 사진을 고르면 바로 보내기 버튼이 뜬다'
                ' ¶ 그림:similar_app_memo_example'],
           ['②', 'HMW 질문 3개 (20분)', '어디: 종이 맨 위'
                ' ¶ 시트 사례 요약 5행(문제 정의)에 나온 문제 세 가지를 질문 하나씩으로 바꿔 적는다'
                ' ¶ 문제 1 시험 앱을 잊거나 미룬다 → 어떻게 하면 선생님이 중심업무에 적을 때 시험 앱도 잊지 않고 올릴 수 있을까?'
                ' ¶ 문제 2 반 · 날짜 · ‘이미 올렸나’를 찾다 헤맨다(13~18화면) → 어떻게 하면 선생님이 반과 날짜를 찾느라 헤매지 않고 바로 올릴 수 있을까?'
                ' ¶ 문제 3 답지가 없으면 나와 L이 막힌다 → 어떻게 하면 답지가 늦게 와도 나와 L이 시험 준비와 채점을 미루지 않을 수 있을까?'
                ' ¶ 예문을 그대로 써도 되고 내 말로 바꿔도 된다'
                ' ¶ 질문에 ‘알림’ · ‘자동’ · ‘버튼’ 같은 해결 방법을 넣지 않는다. 넣는 순간 그 방법 하나만 떠오른다'
                ' ¶ 그림:hmw_paper_example'],
           ['③', '8칸 빨리 그리기 (30분)', '어디: A4 종이 3장'
                ' ¶ A4를 반으로 세 번 접었다 펴면 8칸이 생긴다. 질문 하나에 종이 한 장을 쓴다'
                ' ¶ 종이 맨 위에 질문을 적고, 1분에 한 칸씩 그 질문을 풀 아이디어를 휴대폰 화면처럼 대충 그린다(8분이면 8칸, 이 방법을 크레이지 8이라 한다)'
                ' ¶ 예(질문 2): 1칸 사진을 찍으면 오늘 수업한 반이 맨 위에 뜬다 · 2칸 내 반만 보인다 · 3칸 이미 올린 반에는 체크가 보인다'
                ' ¶ 잘 그리지 않아도 된다. 네모와 글자면 충분하다. 생각이 막히면 ①에서 본 앱 방법을 가져와 그린다'
                ' ¶ 질문 3개를 다 하면 종이 3장, 아이디어 24개가 나온다'
                ' ¶ 그림:crazy8_example'],
           ['④', '좋은 것 다시 그리기 (50분)', '어디: 새 종이'
                ' ¶ 24개 중 괜찮은 아이디어 3~4개를 골라 휴대폰 화면 한 장 크기로 크게 다시 그린다'
                ' ¶ 화면 아래에 두 줄: 아이디어 이름, 무엇이 줄어드나. 예: 반 · 날짜를 고르는 화면 두 개가 사라진다'
                ' ¶ 그림:big_sketch_example'],
           ['⑤', 'FigJam에 모으기 (30분)', '어디: FigJam › CASE01 조사 › 새 섹션 ‘아이디어’'
                ' ¶ 종이를 사진 찍어 올린다(휴대폰 사진을 PC로 옮겨 캔버스에 끌어 놓기)'
                ' ¶ 사진마다 옆에 아이디어 이름과 어느 질문(Q1~Q3)인지 한 줄'
                ' ¶ 그림:figjam_ideas_example']),
        ], 'FigJam 아이디어 섹션(크레이지 8 세 장 + 크게 그린 3~4장)', 'HMW 3개에 해결책 단어가 없고, 크게 그린 안마다 ‘무엇이 줄어드나’가 있는가.', '여러 안을 그린 뒤 고르는 것이 실무 순서다.', '2026-12-10')
    setday('2026-12-10', [sk])
    # 12/11 금 — 방향 고르기
    pick = _new('08:00-11:00', '분석', '해결 방향 고르기 (평가표 · 결정 기록)', [], [
        '오늘 할 일: 평가 기준 3개를 정한다 → 어제 크게 그린 안 3~4개에 점수를 매긴다 → 1위를 A, 성격이 다른 2위를 B로 고르고 결정 기록에 남긴다.\n'
        '왜: 면접 단골 질문 “왜 이 안을 골랐나요?”의 답이다. A와 B는 다음 주 와이어 두 안이 된다.',
        ST(['①', '평가 기준 3개 (20분)', '어디: FigJam › 아이디어 섹션 옆, 표 도구(Table)로 표 만들기'
                ' ¶ 기준 1: 성공 기준(12/8) 숫자를 줄이나 — 답지 없음 · 올리는 데 걸린 분'
                ' ¶ 기준 2: 선생님 단계가 줄어드나 — 지금 E 18화면 · A 13화면'
                ' ¶ 기준 3: 1/8까지 내가 앱에 만들 수 있나'],
           ['②', '점수 매기기 (60분)', '어디: 같은 표'
                ' ¶ 줄 = 안, 칸 = 기준. ○ · △ · × 로 적고 칸마다 이유 한 줄'
                ' ¶ 예: 사진 먼저 찍기 → 기준 2 ○ (반 · 날짜 화면 2개가 사라짐)'],
           ['③', 'A · B 고르기 (50분)', '어디: 같은 표'
                ' ¶ 점수가 가장 좋은 안 = A'
                ' ¶ A와 단계 순서나 화면 수가 다른 안 = B. 색만 다르면 비교할 게 없다'
                ' ¶ 버린 안도 줄을 지우지 않고 ‘버림 · 이유’를 남긴다'],
           ['④', '결정 기록 (30분)', '어디: 시트 › 결정 기록 탭 17행 (16행 다음 빈 줄)'
                ' ¶ 날짜 12/11 · 문제 ‘해결 방향’ · 선택지 = 후보 안들 · 고른 것 = A(+B) · 이유 = 평가표 요약 · 결과는 비워 둔다']),
        ], 'FigJam 평가표 · 결정 기록 탭 17행', '안마다 기준 3개 점수와 이유가 있고, A와 B가 단계에서 다른가.', '고른 이유가 남아야 사례가 된다.', '2026-12-11')
    setday('2026-12-11', [pick])
    # 12/12 토 — To-be 흐름 + 화면 목록 (14:10 주간 기록은 그대로)
    tobe = _new('09:00-11:00', '제작', 'To-be 흐름 A · B (FigJam)', [], [
        '오늘 할 일: 지금 흐름 그림을 복사해 A안 · B안대로 바꾼다 → 줄어든 단계를 표시한다 → 지금 · A · B의 단계 수를 비교한다.\n'
        '왜: 사례 페이지에서 ‘지금 → 바뀐 뒤’를 나란히 보여 주는 그림이다. 단계가 얼마나 줄었는지가 한눈에 보여야 한다.',
        ST(['①', '복사 (10분)', '어디: FigJam › CASE01 조사 › 지금 흐름'
                ' ¶ 지금 흐름 섹션을 선택 → 복사 → 아래에 붙인다 → 섹션 이름 더블클릭 → 바뀐 흐름 A'],
           ['②', 'A로 바꾸기 (55분)', '어디: 바뀐 흐름 A'
                ' ¶ 선생님 줄 상자를 A안 순서대로 고친다'
                ' ¶ 없어진 단계 상자는 지운다. 바뀐 상자는 초록으로 칠한다'
                ' ¶ 분홍(막히는 곳) 상자가 아직 남아 있으면 A가 그 문제를 못 푼다는 뜻이다. 옆에 메모'],
           ['③', 'B도 같은 방법 (45분)', '어디: 바뀐 흐름 B (①처럼 한 번 더 복사)'
                ' ¶ B안 순서대로 고친다. A와 단계 순서나 수가 달라야 한다'],
           ['④', '비교 한 줄 (10분)', '어디: 세 그림 맨 위'
                ' ¶ 예: 선생님 단계 — 지금 18화면 → A 8화면 → B 10화면']),
        ], 'FigJam 바뀐 흐름 A · B', '줄어든 단계가 보이고, 분홍 상자가 어떻게 됐는지 알 수 있는가.', '바뀐 흐름이 있어야 화면 목록이 나온다.', '2026-12-12')
    scr = _new('13:00-14:00', '제작', '화면 목록 · 상태 (FigJam 표)', [], [
        '오늘 할 일: A · B 흐름에서 필요한 화면을 뽑는다 → 화면마다 보여 줄 정보와 상태(빈 · 오류 · 올리는 중 · 완료)를 적는다 → A · B에 빠진 화면이 없는지 비교한다.\n'
        '왜: 와이어를 그릴 때 빠지는 화면이 없게 하는 목록이다. 상태를 미리 정해 두면 앱을 직접 만들 때 오류 화면을 빠뜨리지 않는다.',
        ST(['①', '화면 뽑기 (20분)', '어디: FigJam › 바뀐 흐름 A · B 옆, 표 도구(Table)'
                ' ¶ 표 칸: 화면 · A · B · 보여 줄 정보 · 상태 · 누가 보나'
                ' ¶ 흐름 상자 중 화면이 필요한 것만 한 줄씩. 예: 시험 추가 · A ○ · B ○'],
           ['②', '정보 · 상태 (30분)', '어디: 같은 표'
                ' ¶ 보여 줄 정보 예: 반 · 날짜 · 시험 종류(단어 · 백지) · 답지 사진'
                ' ¶ 상태 예: 기본 · 빈(오늘 시험 없음) · 오류(사진 올리기 실패) · 올리는 중 · 완료'
                ' ¶ 누가 보나 예: 선생님만 올림 · 나와 L은 보기만'],
           ['③', '빠진 것 확인 (10분)', '어디: 같은 표'
                ' ¶ 문제 문장의 막히는 곳마다 그 문제를 푸는 화면이 표에 있는지 본다']),
        ], 'FigJam 화면 목록 · 상태 표', '화면마다 정보와 상태가 적혀 있는가.', '상태를 미리 정하면 개발 중 질문이 준다.', '2026-12-12')
    setday('2026-12-12', [tobe, scr])
    # 12/13 일 — 와이어 A (15:10 앱 뜯어보기는 그대로)
    wa = _new('09:00-11:00', '제작', '와이어프레임 A 화면 (Figma)', [], [
        '오늘 할 일: 어제 화면 목록대로 A안 화면을 회색 상자와 실제 문구로 그린다 → 상태 화면(오류 · 완료)까지 만든다 → 막히던 곳이 어떻게 줄었는지 화면 옆에 적는다.\n'
        '왜: 색을 정하기 전에 흐름이 맞는지 먼저 본다. 실제 문구를 쓰는 건 글이 이해를 크게 좌우하기 때문이다.',
        '새로 만드는 것: Figma 파일 CASE01 디자인 · Section 와이어 A · 화면 Frame 이름 = A-화면 이름(예: A-시험 추가), 상태 화면 = A-화면 이름-상태(예: A-시험 추가-오류)',
        ST(['⓪', '파일 (5분 · 없을 때만)', '어디: Figma 홈(파일 목록 화면)'
                ' ¶ 오른쪽 위 + 버튼(또는 Create) → Design → 맨 위 가운데 파일 이름 클릭 → CASE01 디자인 → Enter'],
           ['①', '섹션 · 화면 틀 (15분)', '어디: Figma 캔버스 · 아래 도구 막대'
                ' ¶ Section 도구(Shift+S) → 캔버스에 크게 끌기 → 섹션 이름 더블클릭 → 와이어 A'
                ' ¶ Frame 도구(F) → 섹션 안에 끌기 → 오른쪽 Design 패널 W 칸 390 · H 칸 844'
                ' ¶ 레이어 패널에서 Frame 이름 더블클릭 → A-화면 이름 → 화면 목록 수만큼 복사(Ctrl+D)'],
           ['②', '회색 뼈대 (70분)', '어디: 각 Frame'
                ' ¶ 상자는 사각형(R) 회색, 글자는 Text(T)로 실제 문구'
                ' ¶ 예: ‘확인’ 대신 ‘중2A 단어 시험 답지 올리기’'
                ' ¶ 색 · 아이콘 · 글꼴은 고민하지 않는다'],
           ['③', '상태 화면 (25분)', '어디: 화면 목록에 오류 · 완료가 있는 화면'
                ' ¶ 그 Frame 선택 → Ctrl+D → 이름 끝에 -오류 · -완료 → 내용만 바꾼다'
                ' ¶ 예: A-시험 추가-오류 = ‘사진을 올리지 못했어요. 다시 올리기’'],
           ['④', '메모 (5분)', '어디: 섹션 안 빈 곳, Text(T)'
                ' ¶ 막히던 곳(반 · 날짜 찾기 · 사진 찾기)이 A에서 어떻게 줄었는지 한 줄']),
        ], 'Figma CASE01 디자인 › 와이어 A', '화면 목록의 화면과 상태가 다 있고, 실제 문구로 쓰였는가.', '와이어는 빨리 그리고 빨리 고친다.', '2026-12-13')
    wal = _new('13:00-15:00', '제작', '와이어프레임 A 연결 (프로토타입)', [], [
        '오늘 할 일: A 화면을 눌러 넘어가게 연결한다 → 취소 · 오류 길까지 잇는다 → 처음부터 끝까지 눌러 막히는 곳이 없는지 본다.\n'
        '왜: 눌러 볼 수 있어야 선생님께 보여 주고 테스트할 수 있다.',
        ST(['①', '시작점 (10분)', '어디: 첫 화면 Frame 선택 → 오른쪽 패널 위 Prototype 탭'
                ' ¶ Flow starting point 옆 + → 이름 답지 올리기'],
           ['②', '화면 잇기 (50분)', '어디: Prototype 탭이 켜진 상태의 캔버스'
                ' ¶ 버튼 선택 → 가장자리에 생기는 + 를 다음 화면 Frame으로 끌어 놓기'
                ' ¶ 뜨는 Interaction 창에서 Trigger 칸 On click · Action 칸 Navigate to 인지 본다(끌어 놓으면 이렇게 채워진다)'],
           ['③', '취소 · 오류 길 (30분)', '어디: 같은 화면들'
                ' ¶ 뒤로 · 취소 버튼도 앞 화면으로 잇는다'
                ' ¶ 올리기 버튼에서 -오류 화면으로 가는 길도 하나 만든다(테스트 때 보여 주기용)'],
           ['④', '눌러 보기 (20분)', '어디: 오른쪽 위 ▷ (Present · 발표 모드)'
                ' ¶ 처음부터 끝까지 눌러 본다. 아무 데나 누르면 누를 수 있는 곳이 파랗게 깜빡인다'
                ' ¶ 멈추는 화면 = 연결이 빠진 곳 → 돌아가서 잇는다'
                ' ¶ 끝까지 누르는 데 걸린 시간을 재서 섹션 메모에 적는다(지금 E 4분과 비교)']),
        ], '눌러 볼 수 있는 와이어 A', '처음부터 완료까지, 취소 · 오류 길까지 막힘 없이 눌리는가.', '연결해야 테스트할 수 있다.', '2026-12-13')
    setday('2026-12-13', [wa, wal])
    # 12/14 월 — 와이어 B
    wb = _new('08:00-11:00', '제작', '와이어프레임 B (화면 + 연결)', [], [
        '오늘 할 일: A와 같은 과업을 B안으로 그리고 연결한다 → 처음부터 끝까지 눌러 본다 → A와 화면 수 · 누른 횟수 · 걸린 시간을 비교한다.\n'
        '왜: 두 안을 비교해야 “왜 A(또는 B)인가요?”에 근거로 답할 수 있다.',
        ST(['①', '섹션 · 화면 틀 (10분)', '어디: Figma › CASE01 디자인'
                ' ¶ 와이어 A 옆에 Section → 이름 와이어 B, Frame 이름은 B-화면 이름'],
           ['②', '회색 뼈대 (70분)', '어디: 와이어 B Frame들'
                ' ¶ 12/13 ②③과 같은 방법. 문구 · 데이터는 A와 똑같이 쓴다(그래야 비교가 된다)'],
           ['③', '연결 (50분)', '어디: Prototype 탭'
                ' ¶ 12/13 오후 ①~③과 같은 방법. 시작점 이름도 답지 올리기'],
           ['④', 'A와 비교 (30분)', '어디: 두 섹션 사이 빈 곳, Text(T)'
                ' ¶ A · B를 각각 처음부터 끝까지 눌러 본다'
                ' ¶ 한 줄씩: 화면 수 · 누른 횟수 · 걸린 시간. 예: A 5화면 · 7번 · 40초 / B 6화면 · 9번 · 55초']),
        ], '눌러 볼 수 있는 와이어 B · A와 비교 메모', 'A와 같은 문구로 만들었고, 비교 숫자 세 가지가 있는가.', '비교 숫자가 선택의 근거다.', '2026-12-14')
    setday('2026-12-14', [wb])
    # 12/15 화 — 입력 화면 점검 + 확인 준비 + 근무 중 확인
    form = _new('08:00-10:00', '제작', '입력 화면 점검 (A · B 공통)', ['w3_instr'], [
        '오늘 할 일: W3C 문서에서 입력 칸 안내 원칙을 본다 → A · B의 시험 추가 화면에 적용한다 → 고치기 전과 후를 비교한다.\n'
        '왜: 시험 추가는 입력 화면이라, 칸 이름 · 필수 표시 · 오류 문구가 헷갈리면 선생님이 또 멈춘다.',
        '자료에서 알아 갈 것: 입력 칸마다 보이는 이름(칸 안 흐린 글자만으로 두지 않기) · 필수 칸 표시 · 형식 안내는 칸 위에 미리.',
        ST(['①', '자료 (20분)', '어디: 위 ‘강의·자료’ 링크'
                ' ¶ 필수 표시 · 안내문 부분만 읽는다. 코드는 건너뛴다'],
           ['②', '적용 (80분)', '어디: Figma › 와이어 A · B의 시험 추가 화면'
                ' ¶ 칸마다 이름이 칸 밖에 보이는지 본다. 없으면 칸 위에 이름을 단다'
                ' ¶ 꼭 넣어야 하는 칸(반 · 날짜 · 답지 사진)에 필수 표시'
                ' ¶ 오류 화면 문구를 ‘무엇이 잘못됐나 + 어떻게 고치나’로 쓴다. 예: 답지 사진이 없어요. 사진을 올려 주세요'],
           ['③', '전후 비교 (20분)', '어디: 고친 화면 옆'
                ' ¶ 고치기 전 화면을 복사해 옆에 두고 바뀐 곳에 메모']),
        ], '와이어 A · B 시험 추가 화면 수정', '칸마다 보이는 이름 · 필수 표시 · 고치는 법이 든 오류 문구가 있는가.', '입력 화면은 문구 하나로 멈춤이 생긴다.', '2026-12-15')
    prep = _new('10:10-11:00', '조사', '선생님 확인 준비 (보여 줄 것 · 물을 것)', [], [
        '오늘 할 일: 오후에 E · A에게 5분씩 보여 줄 화면과 질문을 정한다 → 휴대폰에서 프로토타입이 열리는지 확인한다.\n'
        '왜: 짧은 확인이라 준비가 없으면 의견(“좋네요”)만 듣고 끝난다.',
        ST(['①', '보여 줄 것 (15분)', '어디: Figma › 와이어 A · B'
                ' ¶ 과업 하나: 오늘 낸 단어 시험 답지 올리기. A 먼저, 다음 B'],
           ['②', '물을 것 (20분)', '어디: 휴대폰 메모'
                ' ¶ 해 보시게 한 뒤에만 묻는다: “어디서 멈칫하셨어요?” · “지금 쓰시는 것과 비교하면 어떠세요?”'
                ' ¶ “어느 게 좋으세요?”는 마지막에 한 번만. 이유를 꼭 묻는다'],
           ['③', '휴대폰에서 열기 (15분)', '어디: Figma 오른쪽 위 Share → Copy link → 내 휴대폰으로 보내 열어 본다'
                ' ¶ 안 열리면 노트북 화면으로 보여 준다']),
        ], '보여 줄 과업 · 질문 메모', '과업 하나와 행동을 묻는 질문이 있는가.', '짧을수록 준비가 필요하다.', '2026-12-15')
    chk = _sess('13:30-13:45', '근무 중 · 선생님 빠른 확인 (E · A 각 5분)', [
        '오늘 할 일: E · A에게 와이어 A · B로 답지 올리기를 해 보게 한다 → 멈춘 곳과 한 말을 메모한다 → 지금 앱과 비교한 말을 듣는다.\n'
        '왜: 화면을 다듬기 전에 방향이 맞는지 실제 사용자에게 확인한다.',
        ST(['①', '해 보기 (각 3분)', '“오늘 단어 시험 답지를 여기서 올린다고 생각하고 눌러 주세요” → 묻지 않고 본다 ¶ 멈춘 곳에 [멈춤], 한 말은 “따옴표”'],
           ['②', '묻기 (각 2분)', '오전에 정한 질문 순서대로 ¶ 끝나고 10분 안에 가설 탭 핵심 발견 맨 아래 줄에 한 줄씩 옮긴다']),
        ], '가설 탭 핵심 발견 새 줄(12/15)', '바로 쓸 수 있는 행동 근거를 얻는다.', '2026-12-15')
    setday('2026-12-15', [form, prep, chk])
    # AI 22:00 — 12/10 넓히기 · 12/15 예외 찾기 (CASE01에 맞춤)
    for date, key in (('2026-12-10', 'w'), ('2026-12-15', 'e')):
        for b in _day(weeks, date).blocks:
            if b.t.startswith('22:00') and b.kind == 'AI':
                if key == 'w':
                    b.title = '해결안 넓히기와 거르기 (AI)'
                    b.why = '혼자 그린 안만 보면 놓치는 방향이 있다. AI로 안을 넓히고, 고르는 건 내 평가 기준으로 한다.'
                    b.out = '해결안 거르기 표'
                    b.steps = AP.widen('CASE01 문제 정의(사례 요약 5행)', ex=('사진 먼저 찍으면 반 · 날짜 자동 채움', '헤매는 단계를 바로 줄임'))
                else:
                    b.title = 'A · B의 빠진 경우 찾기 (AI)'
                    b.why = '사진 올리기 실패 · 같은 시험 두 번처럼 드문 경우는 그릴 때 빠뜨리기 쉽다. AI로 후보를 넓히고 실제로 생기는지는 시트로 판단한다.'
                    b.out = '예외 목록'
                    b.steps = (
                        AP.H('바뀐 흐름 A · B와 화면 목록 · 상태 표에서 빠진 예외를 AI로 찾고, 실제로 일어나는지는 시트 기록으로 판단한다.',
                             '예외 상황 설계 — 실무 전달 품질의 기준이다. 앱을 직접 만들 때 오류 화면을 빠뜨리지 않게 된다.'),
                        AP.S(1, '예외 찾기', 10, 'AI 채팅창',
                             '① FigJam 화면 목록 · 상태 표를 캡처해 붙인다(학원 · 학생 이름은 가린다)',
                             AP.P('아래 화면 목록과 상태 표에서 빠진 예외를 찾아 표로 정리해 줘. 표 칸은 예외 · 언제 생기나 · 사용자에게 보여야 할 것. 예: 사진 올리기 실패, 같은 시험 두 번 올림, 반을 잘못 고름, 인터넷 끊김.')),
                        AP.S(2, '실제로 생기나', 25, '시트 가설 탭 · 인터뷰 기록',
                             AP.T(['예외', '시트에서 확인', '판단'], ['같은 시험 두 번 올림', '', ''], ['반을 잘못 고름', '', '']),
                             '· 판단: 일어남(행 번호) · 드묾 · 근거 없음'),
                        AP.S(3, '상태 표에 넣기', 10, 'FigJam · Figma', '‘일어남’만 상태 표에 줄을 더하고, 와이어에 그 상태 화면이 없으면 내일 만든다'),
                        AP.REC('빠진 예외 찾기', '학원에 없는 ‘결제 실패’를 넣음', '시트에 근거 없어 기각', '1번 · 0번 · 45분'))


def week6e(weeks):
    # 12/7 18:26 사용자: “당기자! 일단 당겨 보고 안 되면 밀게.”
    # 요일 · 시간 틀을 지키려고 12/23 이후 CASE 블록을 그대로 7일(같은 요일) 앞당긴다.
    # 12/16~12/22 옛 블록은 지운다: 12/9~12/15에서 이미 하는 것(To-be · 화면 목록 · 와이어 A · B · 연결 · 확인)이고,
    # 12/21~12/22 키트 v0 · A · B 중간 해상도는 와이어로 먼저 테스트하고 고른 안만 키트 v1(12/28 → 12/21)에서 만든다.
    # 저녁 추가 블록 · AI(22:00) · 근무 중 세션은 원래 날짜에 둔다(주간 기록은 주 내용과 같이 당김). 마지막 주(4/12~4/18)는 여유 주.
    import datetime as dt
    def fixed(b): return getattr(b, 'extra', False) or b.kind == 'AI'
    alld = [d for w in weeks for d in w.days if d.date >= '2026-12-16']
    case = {}
    for d in alld:
        case[d.date] = sorted([b for b in d.blocks if not fixed(b)], key=lambda b: b.t)
        d.blocks = [b for b in d.blocks if fixed(b)]
    for d in alld:
        src = (dt.date.fromisoformat(d.date) + dt.timedelta(days=7)).isoformat()
        if src in case:
            d.blocks += case[src]
        else:
            wk = dt.date.fromisoformat(d.date).weekday() >= 5
            has_rec = any('주간 기록' in b.title for b in d.blocks)
            slots = (['09:00-11:00', '13:00-14:00'] + ([] if has_rec else ['14:10-15:00'])) if wk else ['08:00-10:00', '10:10-11:00']
            for t in slots:
                b = _new(t, '점검', '여유 (밀린 블록 하기)', [], [
                    '오늘 할 일: 앞에서 밀린 블록이 있으면 한다 → 없으면 포트폴리오 페이지를 다시 읽고 고칠 곳을 적는다.\n'
                    '왜: 12/7에 일정을 한 주 당기면서 생긴 여유 주다. 일정이 밀리면 여기서 받는다.'],
                    '밀린 블록 결과물', '밀린 블록이 없어졌는가.', '일정이 밀릴 때를 위한 여유.', d.date)
                b.no_out = True
                d.blocks.append(b)
    # 주 소개 글도 한 주씩 당긴다(W8부터). 마지막 주는 여유 주.
    ws = [w for w in weeks if w.n >= 8]
    for a, b in zip(ws, ws[1:]):
        a.goal, a.outputs = b.goal, b.outputs
    ws[-1].goal = '여유 주 — 12/7에 일정을 한 주 당기면서 생겼다. 밀린 블록을 하고, 없으면 포트폴리오를 다듬는다.'
    ws[-1].outputs = [('밀린 블록 결과물', '밀린 것이 없는가')]


def week6f(weeks):
    # 12/7 18:36 사용자: 당긴 12/16~12/20을 시험 앱 기준 · 근무 중 테스트로 다시 쓰고, 가독성(한 줄 = 한 문장 + 예) 지킨다.
    import aiplan as AP
    def setday(date, new):
        d = _day(weeks, date)
        keep = [b for b in d.blocks if getattr(b, 'extra', False) or b.kind == 'AI']
        for b in new:
            if not getattr(b, 'extra', False): b.no_out = True
        d.blocks = new + keep
    TB = '인터뷰 기록 탭 맨 아래 새 표'
    plan = _new('08:00-10:00', '조사', '테스트 계획 (과업 · 질문 · 잴 것)', [], [
        '오늘 할 일: 와이어 A · B로 시킬 과업과 물을 질문, 잴 숫자를 정한다 → 시트에 기록 표를 만든다 → 12/15 확인에서 나온 말과 겹치지 않는지 본다.\n'
        '왜: 무엇을 재는지 정해 두지 않으면 테스트가 “좋네요”로 끝난다. 이 계획이 A · B 중 하나를 고르는 근거가 된다.',
        ST(['①', '참여자 정하기 (20분)', '어디: 휴대폰 메모'
                ' ¶ 12/15에 와이어를 이미 본 E · A가 아닌 선생님 3명을 고른다 = T1 · T2 · T3'
                ' ¶ 기록에는 실명을 쓰지 않고 T1 · T2 · T3라고만 쓴다'
                ' ¶ 내일 13:30 · 모레 13:30에 10분씩 시간을 부탁한다. 메모만 하고 녹음은 하지 않는다고 말한다'],
           ['②', '과업 2개 (30분)', '어디: 같은 메모'
                ' ¶ 과업 1 = 오늘 낸 단어 시험 답지 올리기'
                ' ¶ 과업 2 = 이미 올렸는지 확인하고 빠진 반 하나 더 올리기'
                ' ¶ 과업 문장에 버튼 이름을 넣지 않는다. 예: ‘시험 추가를 누르세요’ (×) → ‘중2A 단어 시험 답지를 올려 주세요’ (○)'],
           ['③', '잴 것 · 물을 것 (40분)', '어디: 같은 메모'
                ' ¶ 잴 것: 걸린 시간 · 멈춘 곳(5초 넘게 멈추거나 되돌아간 곳) · 도움 없이 끝냈나'
                ' ¶ 끝나고 물을 것: “어디서 멈칫하셨어요?” · “지금 쓰시는 앱과 비교하면 어떠세요?”'
                ' ¶ A · B 순서는 사람마다 바꾼다. T1 = A 먼저 · T2 = B 먼저 · T3 = A 먼저'],
           ['④', '기록 표 만들기 (30분)', f'어디: 시트 › {TB}'
                ' ¶ 표 이름은 A · B 테스트. 첫 줄(제목): 참여자 · 안 · 과업 · 걸린 시간 · 멈춘 곳 · 도움 없이 · 한 말'
                ' ¶ T1 · T2 · T3 × A · B × 과업 2개 = 12줄을 미리 만든다'
                ' ¶ 새 표를 만들었으니 칸 뜻을 ‘용어 · 칸 뜻’ 탭에 한 줄 더한다']),
        ], '테스트 계획 메모 · 시트 A · B 테스트 표', '과업 문장에 버튼 이름이 없고, 잴 것 세 가지가 표 칸에 있는가.', '재는 것을 먼저 정해야 비교가 된다.', '2026-12-16')
    pilot = _new('10:10-11:00', '조사', '파일럿 (한 번 미리 해 보기)', [], [
        '오늘 할 일: 가족이나 지인 한 명에게 과업 2개를 시켜 본다 → 과업 문장 · 시간이 맞는지 본다 → 헷갈린 곳만 고친다.\n'
        '왜: 진짜 테스트에서 과업 문장이 이상하면 다시 할 수 없다.',
        ST(['①', '해 보기 (25분)', '어디: 휴대폰 프로토타입(12/15에 연 링크)'
                ' ¶ 한 사람에게 과업 1 · 2를 시키고 오전에 정한 대로 잰다'
                ' ¶ 해 줄 사람이 없으면 내가 처음 보는 사람처럼 직접 해 보고 시간을 잰다'],
           ['②', '고치기 (25분)', '어디: 테스트 계획 메모'
                ' ¶ 과업 문장을 다시 물어본 곳 = 문장이 헷갈린 곳 → 고친다'
                ' ¶ 한 사람 10분을 넘으면 질문을 줄인다']),
        ], '고친 테스트 계획', '과업 문장을 되묻는 일 없이 10분 안에 끝나는가.', '한 번 미리 해 봐야 실수가 준다.', '2026-12-16')
    setday('2026-12-16', [plan, pilot])
    def sess(code, date, order):
        return _sess('13:30-13:50', f'근무 중 · A · B 테스트 {code} (한 사람 10분)', [
            f'오늘 할 일: {code} 선생님에게 와이어 {order} 순서로 과업 2개를 시킨다 → 시간 · 멈춘 곳을 잰다 → 끝나고 두 안을 비교한 말을 듣는다.\n'
            '왜: 어느 안이 실제로 덜 막히는지 숫자로 보려는 것이다.',
            ST(['①', '시작 (1분)', f'“이름 없이 메모만 할게요. 녹음은 안 해요. 앱이 맞는지 보는 거라 틀려도 괜찮아요.” ¶ 허락하면 메모 맨 위에 {code} · 허락 · 시각'],
               ['②', '과업 (7분)', '과업 문장을 읽어 주고 묻지 않고 본다 ¶ 시작 · 끝 시각, 멈춘 곳에 [멈춤], 한 말은 “따옴표”'],
               ['③', '묻기 (2분)', '계획한 질문 두 개만 묻는다 ¶ 끝나고 10분 안에 시트 A · B 테스트 표 해당 줄에 옮긴다']),
            ], f'시트 A · B 테스트 표 {code} 줄', '한 말과 내 생각(대괄호)을 나눠 적었는가.', date)
    rec1 = _new('08:00-11:00', '분석', '테스트 준비 마무리 (프로토타입 · 기록 표 점검)', [], [
        '오늘 할 일: 어제 파일럿에서 고친 과업으로 프로토타입을 처음부터 끝까지 눌러 본다 → 기록 표 12줄이 다 있는지 본다 → 막히는 연결이 있으면 고친다.\n'
        '왜: 오후 테스트에서 프로토타입이 멈추면 그 결과는 쓸 수 없다.',
        ST(['①', 'A · B 눌러 보기 (60분)', '어디: Figma › CASE01 디자인 › 와이어 A · B, 오른쪽 위 ▷(Present)'
                ' ¶ 과업 1 · 2를 A로 한 번, B로 한 번 끝까지 눌러 본다'
                ' ¶ 멈추는 화면이 있으면 Prototype 탭에서 그 버튼 연결을 다시 잇는다'],
           ['②', '문구 맞추기 (60분)', '어디: 와이어 A · B 화면'
                ' ¶ A와 B에서 같은 정보는 같은 문구인지 본다. 다르면 비교가 안 된다'
                ' ¶ 예: A ‘답지 사진’ · B ‘답안 이미지’ → 둘 다 ‘답지 사진’'],
           ['③', '휴대폰 점검 (50분)', '어디: 내 휴대폰에서 Figma 링크'
                ' ¶ 휴대폰에서 A · B가 열리고 눌리는지 본다'
                ' ¶ 안 되면 노트북으로 보여 줄 준비(충전 · 화면 밝기)를 한다']),
        ], '끝까지 눌리는 A · B', 'A · B 둘 다 과업 1 · 2가 끝까지 눌리는가.', '오후 테스트를 위한 마지막 점검.', '2026-12-17')
    setday('2026-12-17', [rec1, sess('T1 · T2', '2026-12-17', 'A → B / B → A')])
    sum12 = _new('08:00-11:00', '분석', 'T1 · T2 결과 정리 (핵심 발견 줄)', [], [
        '오늘 할 일: 어제 T1 · T2 기록을 사실 한 줄씩으로 옮긴다 → A · B의 숫자를 나란히 적는다 → 오늘 T3에서 더 볼 것을 정한다.\n'
        '왜: 오늘 오후 T3 전에 무엇이 아직 모르는 것인지 알아야 한다.',
        ST(['①', '사실 옮기기 (70분)', '어디: 시트 › 가설 탭 핵심 발견 맨 아래 빈 줄'
                ' ¶ 한 줄 = 사실 하나. 예: T1은 A의 반 고르기에서 멈춤 (12/17)'
                ' ¶ 누구 칸 = T1 · T2, 관련 가설 칸 = 맞는 가설 번호 또는 ‘새’'],
           ['②', '숫자 비교 (50분)', '어디: 시트 A · B 테스트 표 옆 빈 칸'
                ' ¶ 안마다 평균 걸린 시간 · 멈춘 곳 수 · 도움 없이 끝낸 사람 수를 적는다'
                ' ¶ 예: A 45초 · 멈춤 1 · 2명 / B 70초 · 멈춤 3 · 1명'],
           ['③', 'T3에서 볼 것 (40분)', '어디: 휴대폰 메모'
                ' ¶ T1 · T2가 다르게 행동한 곳 하나를 고른다. 예: 사진 먼저 찍기를 T1은 바로 찾고 T2는 못 찾음'
                ' ¶ T3에서는 그곳을 특히 지켜본다(묻지 않고)']),
        ], '가설 탭 새 핵심 발견 줄 · A · B 숫자 비교', '사실 한 줄마다 누구 · 날짜가 있고 A · B 숫자가 나란히 있는가.', '정리하면서 다음 관찰을 정한다.', '2026-12-18')
    setday('2026-12-18', [sum12, sess('T3', '2026-12-18', 'A → B')])
    pickab = _new('09:00-11:00', '분석', 'T3 정리 · A와 B 중 고르기', [], [
        '오늘 할 일: T3 기록을 옮긴다 → 세 사람 숫자로 A · B를 비교한다 → 하나를 고르고 결정 기록에 남긴다.\n'
        '왜: 면접 질문 “왜 이 안을 골랐나요?”에 테스트 숫자로 답하게 된다.',
        ST(['①', 'T3 옮기기 (30분)', '어디: 가설 탭 핵심 발견 · A · B 테스트 표'
                ' ¶ 어제와 같은 방법으로 사실 한 줄씩, 숫자는 표에'],
           ['②', '비교 (40분)', '어디: A · B 테스트 표 옆 숫자 비교 칸'
                ' ¶ 세 사람 평균으로 다시 적는다'
                ' ¶ 세 사람 중 두 사람 이상이 같은 곳에서 멈췄으면 그 안의 문제로 본다'],
           ['③', '고르기 · 기록 (50분)', '어디: 결정 기록 탭 맨 아래 빈 줄'
                ' ¶ 날짜 12/19 · 문제 ‘A · B 중 무엇으로’ · 선택지 A / B · 고른 것 · 이유(숫자) · 결과는 비움'
                ' ¶ 진 안에서 좋았던 점이 있으면 이유 칸에 ‘가져올 것’으로 같이 적는다']),
        ], '결정 기록 새 줄(A · B 선택)', '고른 이유에 세 사람 숫자가 들어 있는가.', '테스트 숫자로 고른다.', '2026-12-19')
    fixlist = _new('13:00-14:00', '분석', '고른 안 고칠 목록', [], [
        '오늘 할 일: 테스트에서 멈춘 곳을 고칠 목록으로 바꾼다 → 진 안에서 가져올 점을 더한다 → 내일 고칠 순서를 정한다.\n'
        '왜: 목록이 있어야 내일 보완을 빠뜨림 없이 끝낸다.',
        ST(['①', '목록 (40분)', '어디: Figma › CASE01 디자인, 고른 안 섹션 옆 Text(T)'
                ' ¶ 한 줄 = 고칠 곳 하나 + 근거. 예: 반 고르기 버튼을 위로 — T1 · T3 멈춤'],
           ['②', '순서 (20분)', '어디: 같은 목록'
                ' ¶ 두 사람 이상 멈춘 곳 → 한 사람 → 내 생각 순으로 번호를 단다']),
        ], '고칠 목록(번호 순서)', '줄마다 근거가 있는가.', '내일 보완의 순서표.', '2026-12-19')
    sumdoc = _new('14:10-15:00', '분석', '테스트 요약 한 장 (사례 요약 탭)', [], [
        '오늘 할 일: 테스트를 세 줄로 요약해 사례 요약 탭에 넣는다 → 문제 문장(5행)과 이어지는지 본다.\n'
        '왜: 사례 페이지의 ‘두 안을 테스트해서 골랐다’ 부분이다.',
        ST(['①', '세 줄 (40분)', '어디: 시트 › 사례 요약 탭 19행 ‘테스트 결과’ B열'
                ' ¶ 1줄: 누구를 · 어떻게 (선생님 3명, 과업 2개, A · B 순서 바꿔서)'
                ' ¶ 2줄: 숫자 (예: A 45초 · 멈춤 1 / B 70초 · 멈춤 3)'
                ' ¶ 3줄: 그래서 고른 것과 고칠 점'],
           ['②', '확인 (10분)', '어디: 사례 요약 탭 5행 · 19행'
                ' ¶ 고른 안이 5행 문제 문장의 막히는 곳을 줄였다고 말할 수 있는지 본다']),
        ], '사례 요약 탭 테스트 결과 세 줄', '누구 · 숫자 · 결정이 다 있는가.', '테스트 단락의 재료.', '2026-12-19')
    setday('2026-12-19', [pickab, fixlist, sumdoc])
    fix = _new('09:00-11:00', '제작', '고른 안 보완 (Figma)', [], [
        '오늘 할 일: 어제 고칠 목록을 번호 순서대로 고친다 → 고친 화면을 처음부터 끝까지 눌러 본다 → 고치기 전 화면과 나란히 둔다.\n'
        '왜: 테스트에서 나온 문제를 고친 흔적이 사례의 ‘개선 과정’이 된다.',
        ST(['①', '고치기 (90분)', '어디: Figma › CASE01 디자인 › 고른 안 섹션'
                ' ¶ 고치기 전 화면을 먼저 복사(Ctrl+D)해 옆에 두고 이름 끝에 -테스트 전'
                ' ¶ 목록 1번부터 고친다'],
           ['②', '눌러 보기 (30분)', '어디: 오른쪽 위 ▷(Present)'
                ' ¶ 과업 1 · 2를 처음부터 끝까지 눌러 본다']),
        ], '고친 와이어 · 테스트 전 화면 나란히', '목록의 두 사람 이상 멈춘 곳이 모두 고쳐졌는가.', '고친 흔적이 개선 과정이다.', '2026-12-20')
    rest = _new('13:00-14:00', '제작', '남은 화면 목록 (디자인 전 마지막 점검)', [], [
        '오늘 할 일: 12/12 화면 목록과 고친 와이어를 대 본다 → 아직 안 그린 화면 · 상태를 적는다 → 다음 주 디자인 순서를 정한다.\n'
        '왜: 다음 주부터 색 · 글자를 입히는 디자인 단계라, 빠진 화면이 있으면 그때 다시 와이어로 돌아와야 한다.',
        ST(['①', '대 보기 (40분)', '어디: FigJam 화면 목록 · 상태 표 ↔ Figma 고른 안'
                ' ¶ 표의 화면 · 상태마다 Figma에 그 화면이 있는지 ○ · × 로 표시'],
           ['②', '순서 (20분)', '어디: 같은 표 옆'
                ' ¶ × 인 것을 다음 주 디자인 순서에 넣는다. 핵심 화면 먼저, 상태 화면은 뒤']),
        ], '남은 화면 · 상태 목록', '× 인 화면마다 언제 만들지 정했는가.', '디자인 전 빠진 화면 확인.', '2026-12-20')
    d20 = _day(weeks, '2026-12-20')
    wr = [b for b in d20.blocks if '주간 기록' in b.title]
    setday('2026-12-20', [fix, rest] + wr)
    for b in _day(weeks, '2026-12-17').blocks:
        if b.t.startswith('22:00') and b.kind == 'AI':
            b.title = '테스트 기록 해석 점검 (AI)'
            b.out = '해석 점검표'
            b.why = '테스트를 직접 한 사람은 원하는 결과 쪽으로 읽기 쉽다. AI에게 반대로 읽게 하고, 받아들일지는 기록을 다시 보고 내가 정한다.'
            b.steps = (
                AP.H('오늘 T1 · T2 기록을 AI에 주고, 내 해석과 다르게 읽히는 곳을 찾게 한다 → 기록 원문으로 다시 확인한다.',
                     '근거로 판단하는 능력. 면접 질문 “테스트 결과를 어떻게 해석했나요?”의 답이 된다.'),
                AP.S(1, '자료 준비', 5, '시트 · 메모장', '① 시트 A · B 테스트 표 T1 · T2 줄을 복사한다', '· 학원 · 학생 이름이 있으면 지운다'),
                AP.S(2, 'AI에게 묻기', 10, 'AI 채팅창',
                     AP.P('아래는 두 사람에게 A안 · B안으로 같은 과업을 시킨 기록이야. ① 두 사람 결과로는 말할 수 없는 결론 ② 순서(A 먼저 · B 먼저) 때문일 수 있는 차이 ③ 내 메모 중 해석이 섞인 곳을 찾아 줘. 칭찬은 빼고.')),
                AP.S(3, '검토', 30, '시트를 옆에 열고',
                     '① 지적마다 원래 기록 줄을 다시 읽는다',
                     '② 맞으면 내일 정리에서 그 결론을 ‘아직 모름’으로 둔다',
                     '③ 기록과 다르면 기각하고 이유를 남긴다'),
                AP.REC('테스트 기록 해석 점검', '기록에 없는 행동을 지어냄', '원래 줄을 다시 읽고 기각', '1번 · 0번 · 45분'))


def week6g(weeks):
    # 12/7 밤 점검(시트 rev 539): 12/8 성공 기준을 ‘재료 · 쓸 곳 · 예’ 카드로(사례 요약 6행 덮어쓰기 지시 삭제),
    # 12/8 AI 핵심 발견 행 범위(9~28행 · A~G열), 12/9 As-is를 실제 위치(화이트보드, 사례 요약 12행 링크)로,
    # 12/9 22:00 배민 가게 목록을 칩 줄 · card 구조로(공통 ③ · ④대로 하면 칩이 세로로 쌓인다).
    import aiplan as AP
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
    # --- 12/8 08:00 성공 기준 ---
    sc = _new('08:00-11:00', '분석', '성공 기준 (전후 비교 탭 G · H열)', [], [
        '오늘 할 일: 전후 비교 탭에서 목표를 둘 줄을 고른다 → G열에 1/8 출시 뒤 바라는 숫자, H열에 그 숫자를 고른 이유를 적는다 → 1월에 같은 방법으로 잴 수 있는지 확인한다.\n'
        '왜: 목표 숫자가 있어야 1월에 “얼마나 좋아졌나요?”에 답할 수 있다. 12/11 해결 방향을 고를 때 첫째 기준도 이 숫자다.',
        '끝나면 손에 쥐는 것: 전후 비교 탭 G열 목표 · H열 이유, 그리고 한눈에 탭 8번 줄(11행) 한 줄 요약.',
        ST(['①', '칸 이름 달기 (10분)', '쓸 곳: 전후 비교 탭 G4칸에 ‘목표 (12/8)’, H4칸에 ‘이유’라고 적는다'
                ' ¶ 쓸 곳: 용어 · 칸 뜻 탭 19행 A칸에 ‘목표 · 이유 (12/8)’, B칸에 ‘전후 비교 탭 G열 = 1/8 뒤 바라는 값, H열 = 그 숫자를 고른 이유’라고 적는다'
                ' ¶ 왜: 새 칸을 만들면 뜻을 남겨야 1월에 다시 봐도 헷갈리지 않는다'],
           ['②', '목표를 둘 줄 고르기 (30분)', '재료: 사례 요약 5행 문제 문장'
                ' ¶ 쓸 곳: 전후 비교 탭 5~18행 중 문제 문장에 나온 결과와 이어지는 줄'
                ' ¶ 예: 문장의 ‘35%가 답지 없이 왔다’ → 5행 답지 없음 비율'
                ' ¶ 예: 문장의 ‘13~18개 화면을 거친다’ → 13행 E 거친 화면 수 · 14행 A 거친 화면 수'
                ' ¶ 예: 문장의 ‘단어 시험 약 3배 시간’ → 8행 아침 시험지 준비 평균'
                ' ¶ 문장과 이어지지 않는 줄은 G칸을 비워 둔다. 10행 기록한 날은 참고 줄이라 늘 비운다'],
           ['③', '목표 숫자와 이유 (80분)', '재료: 전후 비교 탭 B열(지금 값, 자동) · 기준선(매일) 탭 · 과업 분석(HTA) 탭 33~52행'
                ' ¶ 쓸 곳: 고른 줄의 G칸에 목표, H칸에 이유 한 줄'
                ' ¶ 목표는 이미 있었던 좋은 경우나 없앨 수 있는 단계를 근거로 정한다. 감으로 반을 잡지 않는다'
                ' ¶ 예 (시트 사실): 기준선 탭 12/4는 선생님 시험 14개가 모두 답지 있음 → 답지 없음 0%인 날이 실제로 있었다'
                ' ¶ 예 (시트 사실): HTA 5번 · 15~17번은 ‘이미 올렸나’ 스크롤 확인 단계 → 이 단계가 없어지면 그만큼 화면이 준다'
                ' ¶ 예 (시트 사실): 단어 시험은 답지 있으면 1분 8초, 범위만 있으면 3분 30초(가설 탭 11행)'
                ' ¶ 17 · 18행(도움 없이 끝냈나)은 목표를 ‘예 유지’로 적는다'],
           ['④', '1월에 잴 수 있나 (30분)', '재료: 전후 비교 탭 F열 ‘숫자가 오는 곳’'
                ' ¶ F열이 ‘기준선(매일) 탭’이면 → 지금처럼 매일 적으면 1/8부터 C열에 저절로 나온다'
                ' ¶ F열이 ‘아래 과업 측정 표’면 → 1월에 E · A가 올리는 모습을 다시 봐야 25 · 26행이 찬다'
                ' ¶ 1월에 다시 볼 수 없을 것 같으면 그 줄 H칸 끝에 ‘(1월 측정 못 하면 뺌)’을 붙인다'],
           ['⑤', '한 줄 요약 (20분)', '쓸 곳: 한눈에 (포폴 순서) 탭 11행 C칸(지금 ‘아직 없음’ 글)을 목표 두세 개 한 줄로 바꾸고, E칸 ‘할 일’을 ‘완료’로 바꾼다'
                ' ¶ 예 (지어낸 예시 · 내 숫자로 쓴다): 답지 없음 33% → 15% 이하 · E 거친 화면 18 → 10 이하 · 아침 준비 27분 → 20분 이하'
                ' ¶ 소리 내어 한 번: “목표는 ○○였고, 근거는 ○○입니다”']),
        '결과 예 (지어낸 예시 · 내 숫자와 내 말로 다시 쓴다): G5 15% 이하 · H5 12/4처럼 답지가 다 온 날이 이미 있었다 / G13 10 이하 · H13 HTA 5번 · 15~17번 스크롤 확인 단계를 없애면 이만큼 준다'],
        '전후 비교 탭 G · H열 목표와 이유', '목표마다 지금 값 · 바라는 값 · 시트 근거가 있고, 1월에 같은 방법으로 잴 수 있는가.',
        '숫자로 된 목표가 있어야 결과를 말할 수 있다.', '2026-12-08')
    sc.no_out = True
    d8 = _day(weeks, '2026-12-08')
    old = find('2026-12-08', '08:00')
    if old is not None:
        sc.bid = getattr(old, 'bid', None)
        d8.blocks[d8.blocks.index(old)] = sc
    if not sc.bid: del sc.bid
    ai = find('2026-12-08', '22:00')
    if ai is not None and ai.kind == 'AI':
        ai.steps = tuple(s.replace('② 가설 탭 핵심 발견 표(9행부터 맨 아래 줄, A~E열)를 복사해 그 아래에 붙인다',
                                   '② 가설 탭 핵심 발견 표를 9행 제목 줄부터 마지막으로 적은 줄(지금 28행)까지, A열부터 G열(묶음)까지 복사해 그 아래에 붙인다')
                         if isinstance(s, str) else s for s in ai.steps)
    # --- 12/9 08:00 As-is (화이트보드) ---
    asis = _new('08:00-09:00', '분석', 'As-is 흐름 다듬기 (화이트보드)', [], [
        '오늘 할 일: 12/6에 그린 지금 흐름 그림에서 문제 문장의 막히는 곳 세 군데를 분홍으로 칠한다 → 분홍 상자마다 근거가 적혀 있는지 확인한다 → 그림 맨 위 설명 글이 문제 문장과 같은 숫자를 말하는지 비교한다.\n'
        '왜: 사례 페이지의 ‘지금은 이렇게 돌아간다’ 그림이다. 12/12 바뀐 흐름(To-be)과 나란히 놓고 무엇이 줄었는지 보여 준다.',
        '어디: 화이트보드 ‘지금 흐름 (As-is)’ — 링크는 시트 사례 요약 12행. FigJam이 아니다.',
        '이미 있는 것: 선생님 · 나 · 채점 세 줄, 분홍 상자 3개(갤럭시 앱 꺼짐 · 미기재 · 백지 채점), 주황 상자 1개(가장 긴 길). 새로 그리지 않는다.',
        ST(['①', '우선순위에서 밀린다 (15분)', '재료: 사례 요약 5행 첫 문장(중심업무는 쓰지만 시험 앱은 잊는다)'
                ' ¶ 쓸 곳: 선생님 줄 아래 상자 ‘중심업무에는 꼭 적음 → 시험 앱은 잊거나 나중에’'
                ' ¶ 상자를 눌러 선택하고, 뜨는 메뉴에서 색을 분홍으로 바꾼다'
                ' ¶ 색 메뉴가 안 보이면: 상자 글 맨 앞에 [막힘]이라고 적는다'
                ' ¶ 예: 근거 (질문 2 · 3)이 이미 상자에 있으니 그대로 둔다'],
           ['②', '시험 · 반 · 날짜에서 헤맨다 (15분)', '재료: 가설 탭 20 · 21 · 26행(달력 탭 헷갈림 · 끝까지 스크롤 · 반 선택에서 멈춤)'
                ' ¶ 쓸 곳: 선생님 줄 둘째 상자 ‘앱 켜기 → 날짜 고르기 → 스크롤…’과 셋째 상자 ‘시험 추가 → 반 선택에서 둘 다 멈춤…’'
                ' ¶ 두 상자를 ①처럼 분홍으로 바꾼다'
                ' ¶ 예: 상자 끝 괄호에 근거가 HTA 번호뿐이면 ‘· 가설 21 · 26행’을 더한다'],
           ['③', '사진을 따로 찍고 찾는다 (10분)', '재료: 가설 탭 13 · 14행(갤럭시는 사진첩을 거친다)'
                ' ¶ 쓸 곳: 선생님 줄 첫 상자 ‘수업 중 답지 촬영 (… 사진첩에 저장)’'
                ' ¶ 이 상자를 분홍으로 바꾼다. 12/3에 고친 오류 상자(‘12/3 고침’)는 색을 그대로 둔다'],
           ['④', '설명 글 숫자 맞추기 (15분)', '재료: 사례 요약 5행 숫자(35% · 13~18화면 · 단어 시험 약 3배 · L 주 2~3번)'
                ' ¶ 쓸 곳: 그림 제목 바로 아래 설명 글'
                ' ¶ 숫자가 5행과 다르면 5행 숫자로 고친다. 설명 글에 사진 이야기가 없으면 ‘사진을 따로 찾아 올려야 한다’ 한 마디를 더한다'
                ' ¶ 끝나면 시트 한눈에 탭 9행(6번 지금 흐름 그림) E칸 ‘초안 (내가 확인)’을 ‘완료’로 바꾼다']),
        '다 된 모습: 선생님 줄 상자 4개가 분홍(우선순위 · 헤맴 2개 · 사진), 분홍마다 괄호 근거, 제목과 설명만 읽어도 어디서 막히는지 보인다.'],
        '화이트보드 지금 흐름 완성본', '문제 문장의 막히는 곳 세 군데가 모두 분홍이고, 분홍마다 근거가 붙어 있는가.', '이미 그린 그림이라 다듬기만 한다.', '2026-12-09')
    asis.no_out = True
    d9 = _day(weeks, '2026-12-09')
    old = find('2026-12-09', '08:00')
    if old is not None:
        if getattr(old, 'bid', None): asis.bid = old.bid
        d9.blocks[d9.blocks.index(old)] = asis
    # --- 12/9 22:00 UI 따라 만들기 6 · 배민 가게 목록 ---
    cb = find('2026-12-09', '22:00')
    if cb is not None and '가게 목록' in cb.title:
        scr = '가게 목록'
        rows = [
          ['⓪', '파일 확인 (없을 때만)', '어디: Figma 홈(파일 목록 화면) ¶ 파일 UI 따라 만들기가 있으면 열고 ①로 ¶ 없으면: 오른쪽 위 + 버튼(또는 Create) → Design → 맨 위 가운데 파일 이름 Untitled 클릭 → UI 따라 만들기 → Enter (2분)'],
          ['①', '원본 캡처 놓기', '어디: 휴대폰 → 캔버스 ¶ 휴대폰에서 배달의민족 앱 ‘가게 목록’ 화면 캡처(음식 종류 하나를 눌렀을 때 나오는 목록) ¶ 앱이 없으면: 위 ‘강의·자료’ App Store 화면 사진을 PC에서 저장 ¶ 캡처를 PC로: 카카오톡 ‘나와의 채팅’으로 보내고 PC 카톡에서 저장 ¶ 레이어 패널 맨 위 Pages 옆 + → 페이지 이름 06 배달의민족-가게 목록 → Enter ¶ 저장한 캡처 파일을 캔버스로 끌어 놓기 ¶ 캔버스에 캡처가 보이면 성공 (5분)'],
          ['①-2', '캡처 크기 · 잠그기', '어디: 오른쪽 Design 패널 · 레이어 패널 ¶ 캡처 선택 → K(Scale 도구) → 오른쪽 Scale 칸의 W(폭) 칸 → 390 → Enter → 높이도 같은 비율로 바뀐다 ¶ W 칸이 안 보이면: Shift 누른 채 캡처 모서리를 끌어 폭 390에 맞춘다 ¶ 왜: 폭을 390으로 줄이면 캡처 위에서 잰 숫자가 Figma에 쓸 값(px)과 같아진다 ¶ V(이동 도구)로 돌아오기 ¶ 레이어 패널 캡처 이름 더블클릭 → 원본 → Enter ¶ 같은 줄에 마우스를 올리면 오른쪽 끝에 보이는 자물쇠 아이콘 클릭(또는 Ctrl+Shift+L) ¶ 캡처를 끌어도 안 움직이면 성공 (3분)'],
          ['②', '값 재기', '어디: 캔버스 · 앱 기입표 ¶ R → 캡처 왼쪽 끝에서 첫 글자 시작까지 끌기 → 오른쪽 W 칸 숫자 = 좌우 여백 ¶ 같은 방법으로 칩 사이 · 가게 사이 빈 곳 = 간격, 칩 위아래 = 칩 높이 ¶ 글자: T → 캡처 옆에 같은 문장 입력 → Typography 칸 글자 크기를 바꿔 가며 캡처 글자 높이와 맞추기 ¶ 글꼴은 Noto Sans KR(원본 글꼴은 대부분 유료라 비슷한 무료 글꼴로) ¶ 잰 값을 기입표 「결과 기록」 원본 칸에 적고 잰 사각형은 Delete ¶ 원본 칸 5줄이 다 차면 성공 (10분)'],
          ['③-1', 'chip 부품', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ T → 빈 곳 클릭 → 캡처의 첫 칩 글자(예: 배달팁) 입력 → Esc ¶ 글자 선택한 채 Shift+A → 글자를 감싼 Frame이 생긴다 ¶ Padding 칸 → 캡처 칩의 안쪽 여백 · Corner radius 칸 → 잰 모서리 ¶ Stroke 칸 + → I(스포이트) → 캡처 칩 테두리 클릭 ¶ 감싼 Frame 이름 더블클릭 → chip → Ctrl+Alt+K(Create component) ¶ 테두리 둥근 칩 · 레이어 패널 chip 앞이 ◆이면 성공 (5분)'],
          ['③-2', 'chip-group (칩 한 줄)', '어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ Assets에서 ◆ chip을 빈 곳에 5번 끌어 놓기 ¶ 5개 Shift+클릭 → Shift+A → Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → ②에서 잰 칩 사이 ¶ 감싼 Frame 이름 더블클릭 → chip-group ¶ 칩 글자를 하나씩 더블클릭(인스턴스 안이라 2~3번) → 캡처 순서대로 바꾼다 ¶ 칩 5개가 가로 한 줄로 보이면 성공 (5분)'],
          ['③-3', 'card 부품 (가게 하나)', '어디: 캔버스 › ③-2 아래 빈 곳 ¶ R → 빈 곳 끌기 → W · H 칸 → 캡처 가게 사진을 R로 잰 값 → 사각형 이름 더블클릭 → store-image ¶ T → 지어낸 가게 이름 입력 → Esc → 굵기 Bold → 레이어 이름 더블클릭 → title ¶ T → 별점 · 배달 시간 줄 입력 → Esc → 레이어 이름 더블클릭 → description ¶ title · description Shift+클릭 → Shift+A → 방향 Vertical(↓) → 감싼 Frame 이름 더블클릭 → content ¶ store-image · content Shift+클릭 → Shift+A → 캡처에서 사진이 글자 위에 있으면 Vertical(↓), 왼쪽에 있으면 Horizontal(→) · Gap 칸 → 사진과 글자 사이 잰 값 ¶ 사진이 위에 있는 카드면: 감싼 Frame W 칸 → 390에서 좌우 여백 둘을 뺀 값 → store-image 선택 → W 칸 ▾ → Fill container(사진이 카드 폭을 꽉 채운다) ¶ 감싼 Frame 이름 더블클릭 → card → Ctrl+Alt+K(Create component) ¶ 캡처와 같은 자리에 사진 · 가게 이름 · 설명 줄 · 레이어 패널 card 앞이 ◆이면 성공 (10분)'],
          ['④-1', '화면 Frame · header', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ Frame 이름 더블클릭 → {scr}-기본 → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 → 잰 간격 · Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ T → 캡처 맨 위 제목(음식 종류 이름) 입력 → Esc → Shift+A → 감싼 Frame 이름 더블클릭 → header → {scr}-기본 안 맨 위 파란 가로선에서 놓기 ¶ 제목 줄 아래 음식 종류 탭 · 광고 배너는 오늘 만들지 않는다 (5분)'],
          ['④-2', 'chip-group · content 넣기', f'어디: 캔버스 · 레이어 패널 · Assets 탭 ¶ chip-group을 끌어 header 아래 파란 가로선에서 놓기 → W 칸 ▾ → Fill container ¶ 칩이 화면 오른쪽 끝을 넘으면 잘린 채로 둔다 ¶ 왜: 화면 Frame이 밖으로 나간 부분을 잘라서, 실제 앱처럼 ‘옆으로 더 있다’로 보인다 ¶ Assets에서 ◆ card를 chip-group 아래에 3번 끌어 놓기 → 3개 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 잰 가게 사이 → 감싼 Frame 이름 더블클릭 → content ¶ content W 칸 ▾ → Fill container, 안의 card 3개도 W Fill ¶ 잘못 들어갔으면 레이어 패널에서 header → chip-group → content 순서로 끌어 맞춘다 ¶ 위에서부터 제목 → 칩 한 줄(오른쪽 끝 잘림) → 가게 3개 순서면 성공 (8분)'],
          ['⑤', '겹쳐 비교', f'어디: 캔버스 ¶ {scr}-기본 이름표를 끌어 캡처 위에 맞춰 놓기 ¶ 선택한 채 숫자 5 키 → 투명도 50%(0 키 = 100%로 돌아옴) ¶ 두 겹으로 보이는 곳을 고친다: 여백 → 간격 → 글자 크기 순서 ¶ 기입표 「결과 기록」 내 화면 칸을 채운다 ¶ 글자 · 칩 위치가 4px 안으로 겹치면 성공 (7분)'],
        ]
        struct = '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            [f'{scr}-기본', 'Vertical ↓', '390', '844', 'header · chip-group · content'],
            ['chip-group', 'Horizontal →', 'Fill', 'Hug', 'chip 5개(넘치면 화면 끝에서 잘림)'],
            ['chip (부품)', 'Horizontal → · Padding 잰 값', 'Hug', 'Hug', '칩 글자'],
            ['content', 'Vertical ↓', 'Fill', 'Hug', 'card 3개'],
            ['card (부품)', '캡처대로 ↓ 또는 →', 'Fill', 'Hug', 'store-image · 글자 묶음 content(title · description)'])
        cb.steps = [
            '오늘 할 일: 배달의민족 ‘가게 목록’ 화면을 똑같이 만든다 → 캡처 위에 50%로 겹쳐 본다 → 원본과 내 화면의 여백 · 간격 · 글자 크기를 비교한다.\n'
            '왜: 익히는 것 — 화면 밖으로 이어지는 칩 한 줄, 반복되는 가게 card. 연습용이라 포트폴리오에는 넣지 않는다.',
            '이미 있는 것: 파일 ‘UI 따라 만들기’(11/27에 만듦) · 새로 만드는 것: 페이지 06 배달의민족-가게 목록, 부품 chip · card, 줄 Frame chip-group, 화면 Frame 가게 목록-기본',
            '그림:copy_canvas',
            struct,
            '쓰지 않는 것: 실제 가게 이름 · 음식 사진. 가게 이름은 지어내고, 사진은 회색 사각형으로 둔다. 손가락으로 옆으로 넘기는 동작(프로토타입 스크롤)은 오늘 하지 않는다.',
            '순서표\n' + T(['순서', '만드는 것', '하는 일 (시간)'], *rows),
            '결과 기록\n' + MEASURE(),
            '막히면: 그 기능 이름만 유튜브에서 찾아 5~10분 영상 하나만 본다(예: “Figma auto layout horizontal chips”). 강의를 처음부터 다시 듣지 않는다.',
        ]


def week6h(weeks):
    # 12/8 14:31 사용자: “전후 비교에 목표 없는데? 목표가 필요한 거야?” → 성공 기준을 30분짜리 3줄로 줄인다.
    d = _day(weeks, '2026-12-08')
    for b in d.blocks:
        if b.t.startswith('08:00'):
            b.title = '성공 기준 (전후 비교 탭에 목표 3줄)'
            b.steps = (
                '오늘 할 일: 전후 비교 탭에 ‘목표’ 칸을 새로 만들고, 세 줄에만 1월에 바라는 숫자를 적는다.\n'
                '왜: 출시 전 · 후 숫자는 시트가 자동으로 내지만, 목표가 없으면 1월 결과가 좋은 건지 판단할 기준이 없다. 30분이면 된다.',
                ST(['①', '칸 만들기 (5분)', '쓸 곳: 전후 비교 탭 G4칸에 ‘목표’, H4칸에 ‘이유’ (지금은 없는 칸이라 새로 만든다)'],
                   ['②', '목표 세 줄 (20분)', '쓸 곳: G · H열의 5행 · 13행 · 14행만'
                        ' ¶ 5행 답지 없음 비율 — 지금 33% → 예: 10% 이하'
                        ' ¶ 13 · 14행 거친 화면 수 — 지금 E 18 · A 13 → 예: 8 이하'
                        ' ¶ 이유 예: 12/4처럼 답지가 다 올라온 날이 실제로 있었다 · ‘이미 올렸나’ 스크롤 단계를 없앤다(HTA)'],
                   ['③', '끝 (5분)', '나머지 줄의 G칸은 비워 둔다. 숫자는 내 판단으로 정하고, 위 예는 참고만 ¶ 남는 시간은 밀린 블록을 하거나 쉰다']),
            )
            b.out = '전후 비교 탭 G · H열 목표 3줄'
            b.chk = '5 · 13 · 14행에 목표와 이유가 있는가.'


def week6i(weeks):
    # 12/10 밤 점검(구글 시트 기준): 12/11 해결 방향 고르기 · 12/12 To-be · 화면 목록에 카드마다 결과 예시 그림,
    # 결정 기록 다음 빈 줄 17 → 18행(17행 = 12/8 검토), 기준을 HMW · 목표 숫자(전후 비교 G5 10% · G13 · G14 5개)에 맞춤,
    # As-is는 화이트보드라 복사가 안 됨 → To-be는 FigJam에 새로, 12/11 22:00 메뉴 옵션 구조(label Fill · 필수/선택 줄),
    # 12/21 이후 옮긴 CASE01 블록의 옛 주제 · 날짜, 1월 사례 쓰기를 ‘문제 → 근거 → 무엇을 했나 → 결과’로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    # --- 12/11 08:00 해결 방향 고르기 ---
    pk = find('2026-12-11', '08:00')
    pk.title = '해결 방향 고르기 (평가표 · 결정 기록)'
    pk.steps = (
        '오늘 할 일: 기준 3개로 평가표를 만든다 → 어제 크게 그린 안 3~4개에 ○ · △ · ×와 이유를 적는다 → A안 · B안을 골라 결정 기록에 남긴다.\n'
        '왜: 면접에서 꼭 나오는 “왜 이 안을 골랐나요?”에 대한 답이다. A · B는 12/13부터 그릴 와이어 두 안이 된다.',
        '이미 있는 것: HMW 3개(사례 요약 18행) · 목표(전후 비교 G5 답지 없음 10% 이하 · G13 · G14 거친 화면 5개 이하) · 12/10 후보 A 반 목록형 · B 만들기형. 새로 만드는 것: FigJam 평가표, 결정 기록 18행.',
        ST(['①', '평가 기준 3개 (20분)', '어디: FigJam › CASE01 조사 › 아이디어 섹션 옆 · 아래 도구 막대 표(Table)'
                ' ¶ 줄 = 어제 크게 그린 안, 칸 = 기준 3개로 표를 만든다'
                ' ¶ 기준 ① 잊지 않게 하나 — 재료: HMW 1 · 목표 답지 없음 38% → 10% 이하'
                ' ¶ 기준 ② 화면이 5개 이하로 줄어드나 — 재료: HMW 2 · 3 · 지금 E 18 · A 13화면'
                ' ¶ 기준 ③ 1/8 출시까지 내가 앱에 만들 수 있나'
                ' ¶ 그림:pick_criteria_example'],
           ['②', '점수 매기기 (60분)', '어디: 같은 표'
                ' ¶ 칸마다 ○ · △ · × 하나와 이유 한 줄. 예: 반 목록형 · ② ○ — 반 · 날짜를 고르는 화면이 없다'
                ' ¶ 12/10 테스트 화면(A · B)을 만들었으면 휴대폰으로 한 번씩 올려 보고, 끝에 뜬 ‘화면 N개’를 ② 칸 이유에 쓴다'
                ' ¶ 그림:pick_score_example'],
           ['③', 'A · B 고르기 (40분)', '어디: 같은 표'
                ' ¶ ○가 가장 많은 안 = A, A와 올리는 순서가 다른 안 = B (색 · 글자만 다르면 테스트에서 비교할 게 없다)'
                ' ¶ 12/10에 정한 A 반 목록형 · B 만들기형과 같으면 그대로 확정, 다르면 어느 쪽으로 갈지 정하고 이유 한 줄'
                ' ¶ 버린 안은 지우지 않고 ‘버림 · 이유’를 남긴다'
                ' ¶ 그림:pick_ab_example'],
           ['④', '결정 기록 (30분)', '재료: ③ 평가표'
                ' ¶ 쓸 곳: 시트 결정 기록 탭 18행(17행 12/8 검토 다음 빈 줄). 칸: 날짜 · 정할 것 · 선택지 · 고른 것 · 이유 · 결과'
                ' ¶ 예: 12/11 · 해결 방향 · 반 목록형 / 만들기형 / 사진만 · A 반 목록형 + B 만들기형 · ②에서 화면이 가장 적고 1/8까지 가능 · (결과는 테스트 뒤)'
                ' ¶ 쓸 곳: 사례 요약 18행 맨 끝에 한 줄 ‘고른 방향 (12/11): A … · B …’'
                ' ¶ 끝나면 전체 순서 탭 9번 줄(12행) E칸 ‘할 일’ → ‘초안’'
                ' ¶ 그림:decision_row_example']),
        '다 된 모습: 안마다 기준 3개 칸이 다 차 있고, A · B 줄에 색, 버린 줄에 이유, 결정 기록 18행이 채워져 있다.',
    )
    pk.out = 'FigJam 평가표 · 결정 기록 18행 · 사례 요약 18행 한 줄'
    pk.chk = '안마다 기준 3개 점수와 이유가 있고, A와 B는 올리는 순서가 다른가.'
    # --- 12/11 22:00 배민 메뉴 옵션 — 공통 ③ · ④대로 하면 가격이 이름 바로 옆에 붙고 필수 · 선택 묶음이 없다 ---
    ob = find('2026-12-11', '22:00')
    scr = '메뉴 옵션 선택'
    opt_rows = [
        ['③', 'list-item 부품 (옵션 한 줄) (12분)', '어디: 캔버스 › 캡처 아래 빈 곳'
            ' ¶ R → 빈 곳 끌기 → W · H 칸 20 · Corner radius 칸 10(동그라미) · Stroke 칸 + → 사각형 이름 더블클릭 → radio-button'
            ' ¶ T → 동그라미 오른쪽 옆 빈 곳 클릭 → 캡처 첫 옵션 이름 입력 → Esc → 레이어 이름 더블클릭 → label'
            ' ¶ T → label 오른쪽 옆 빈 곳 클릭 → 캡처 옵션 가격(예: +2,000원) 입력 → Esc → 레이어 이름 더블클릭 → price'
            ' ¶ 왼쪽부터 동그라미 · label · price 순서로 놓고 셋 Shift+클릭 → Shift+A → Auto layout 칸 방향 Horizontal(→) · Gap 칸 → ②에서 잰 동그라미와 글자 사이'
            ' ¶ 정렬 상자(점 9개) 왼쪽 가운데 점 → 셋이 세로 가운데로 맞는다'
            ' ¶ 감싼 Frame 이름 더블클릭 → list-item → W 칸 → 390에서 좌우 여백 둘을 뺀 값'
            ' ¶ label 선택 → W 칸 ▾ → Fill container → 가격이 줄 오른쪽 끝으로 밀린다'
            ' ¶ list-item 선택 → Ctrl+Alt+K(Create component)'
            ' ¶ 왼쪽 동그라미 · 가운데 이름 · 오른쪽 끝 가격, 레이어 패널 list-item 앞이 ◆이면 성공'
            ' ¶ 그림:option_layers'],
        ['④-1', '화면 Frame · header (5분)', f'어디: 캔버스 › 캡처 오른쪽'
            f' ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 → Frame 이름 더블클릭 → {scr}-기본 → Enter'
            ' ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 0 · Padding 칸 좌우 → ②에서 잰 좌우 여백'
            ' ¶ T → 지어낸 메뉴 이름 입력 → Esc → 굵기 Bold ¶ T → 기본 가격 입력 → Esc'
            ' ¶ 두 글자 Shift+클릭 → Shift+A → 방향 Vertical(↓) → 감싼 Frame 이름 더블클릭 → header → 화면 Frame 안 맨 위 파란 선에서 놓기'
            ' ¶ 화면 맨 위에 메뉴 이름과 가격이 보이면 성공'],
        ['④-2', 'option-group 두 개 · content (12분)', '어디: 캔버스 · 왼쪽 Assets 탭(Alt+2)'
            ' ¶ T → ‘가격’ 입력 → Esc → Bold → 레이어 이름 더블클릭 → title'
            ' ¶ Assets에서 ◆ list-item을 title 아래에 2번 끌어 놓기 → title과 두 줄 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 잰 줄 사이 → 감싼 Frame 이름 더블클릭 → option-group'
            ' ¶ 같은 방법으로 ‘추가 선택’ option-group을 하나 더 만든다'
            ' ¶ 추가 선택 줄은 체크박스: 그 줄 동그라미를 더블클릭(인스턴스 안이라 2~3번) → Corner radius 칸 → 4(네모가 된다) → 레이어 이름 더블클릭 → checkbox'
            ' ¶ 필수 첫 줄 동그라미 → Fill 칸 + → I(스포이트) → 캡처의 고른 색'
            ' ¶ option-group 둘 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 묶음 사이 잰 값 → 감싼 Frame 이름 더블클릭 → content → header 아래 파란 선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container'
            ' ¶ 잘못 들어갔으면 레이어 패널에서 header → content 순서로 끌어 맞춘다'
            ' ¶ 가격 묶음(동그라미 2줄) 아래 추가 선택 묶음(네모 2줄)이 보이면 성공'],
        ['④-3', 'bottom-bar · 담기 (3분)', '어디: 캔버스 › 화면 Frame 아래 빈 곳'
            ' ¶ T → 담기 입력 → Esc → Shift+A → 감싼 Frame 이름 더블클릭 → button → Fill 칸 + → I → 캡처 버튼 색'
            ' ¶ 선택한 채 Shift+A 한 번 더 → 감싼 Frame 이름 → bottom-bar → 화면 Frame 안 content 아래 파란 선에서 놓기 → W 칸 ▾ Fill container'
            ' ¶ button 선택 → W 칸 ▾ Fill container'
            ' ¶ content가 H Fill이라 담기 바가 화면 맨 아래에 붙으면 성공'],
    ]
    def _row(r): return '| ' + ' | '.join(r) + ' |'
    new_steps = []
    for s in ob.steps:
        if s.startswith('이미 있는 것:'):
            s = f'이미 있는 것: 파일 ‘UI 따라 만들기’(11/27에 만듦) · 새로 만드는 것: 페이지 07 배달의민족-메뉴 옵션 선택, 부품 list-item(radio-button · label · price), 묶음 Frame option-group · bottom-bar, 화면 Frame {scr}-기본'
            new_steps.append(s)
            continue
        if s.startswith('순서표'):
            lines = s.split('\n')
            out, done = [], False
            for ln in lines:
                if ln.startswith('| ③ ') or ln.startswith('| ④ '):
                    if not done:
                        out += [_row(r) for r in opt_rows]; done = True
                    continue
                out.append(ln)
            assert done
            new_steps.append('만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
                [f'{scr}-기본', 'Vertical ↓ · Gap 0', '390', '844', 'header · content · bottom-bar'],
                ['content', 'Vertical ↓', 'Fill', 'Fill', 'option-group 2개'],
                ['option-group', 'Vertical ↓', 'Fill', 'Hug', 'title · list-item 2줄'],
                ['list-item (부품)', 'Horizontal → · 세로 가운데', '고정 값', 'Hug', 'radio-button · label(W Fill) · price'],
                ['bottom-bar', 'Horizontal →', 'Fill', 'Hug', 'button(W Fill)']))
            new_steps.append('\n'.join(out))
            continue
        if s.startswith('막히면:'):
            s = s.replace('“Figma auto layout 가로 스크롤”', '“Figma auto layout fill container”')
        new_steps.append(s)
    ob.steps = new_steps
    # --- 12/12 09:00 To-be 흐름 A · B ---
    tb = find('2026-12-12', '09:00')
    tb.title = 'To-be 흐름 A · B (FigJam)'
    tb.steps = (
        '오늘 할 일: 지금 흐름을 옆에 띄워 놓고 A안 · B안의 바뀐 흐름을 FigJam에 그린다 → 없어진 단계와 남은 막힘을 표시한다 → 지금 · A · B의 화면 수를 비교한다.\n'
        '왜: 사례 페이지에서 ‘지금 → 바뀐 뒤’를 나란히 보여 주는 그림이다. 무엇이 줄었는지가 한눈에 보여야 한다.',
        '이미 있는 것: 화이트보드 ‘지금 흐름 (As-is)’(링크 = 사례 요약 12행, 12/9 다듬음) · 어제 고른 A · B(결정 기록 18행). 새로 만드는 것: FigJam › CASE01 조사 › 섹션 바뀐 흐름 A · 바뀐 흐름 B.',
        ST(['①', '섹션 만들기 (10분)', '어디: FigJam › CASE01 조사 · 브라우저 다른 창에 화이트보드'
                ' ¶ 화이트보드는 FigJam으로 복사가 안 된다. 옆 창에 띄워 놓고 보기만 한다'
                ' ¶ FigJam 아래 도구 막대 Section(Shift+S) → 아이디어 섹션 아래 빈 곳 끌기 → 섹션 이름 더블클릭 → 바뀐 흐름 A'
                ' ¶ 섹션 왼쪽에 줄 이름 3개를 글자로 적는다: 선생님 · 나 · 채점'
                ' ¶ 그림:tobe_setup_example'],
           ['②', 'A 그리기 (55분)', '재료: 어제 크게 그린 A 종이 · (있으면) 테스트 화면 A'
                ' ¶ 선생님 줄: A안에서 선생님이 하는 순서대로 상자를 놓는다(도구 막대 도형 → 사각형 → 글자 입력). 바뀐 단계 상자는 초록'
                ' ¶ 지금 흐름의 분홍 상자 4개를 하나씩 보며, A에서 없어졌으면 그대로 두고, 남아 있으면 분홍 상자로 옮겨 그리고 옆에 ‘A로도 못 풂’ 메모'
                ' ¶ 나 · 채점 줄: 답지가 미리 올라왔을 때 길만 그린다(시험지 1분 8초 · 답지 보고 채점)'
                ' ¶ 그림:tobe_a_example'],
           ['③', 'B 그리기 (45분)', '어디: 섹션 바뀐 흐름 A 선택 → Ctrl+D(복제) → 섹션 이름 더블클릭 → 바뀐 흐름 B'
                ' ¶ 선생님 줄만 B안 순서대로 고친다. A와 순서나 상자 수가 달라야 한다'
                ' ¶ 그림:tobe_b_example'],
           ['④', '비교 한 줄 (10분)', '쓸 곳: 두 섹션 맨 위 글자 한 줄'
                ' ¶ 선생님이 거치는 화면 수 — 지금 E 18 · A 13 → A안 ○ → B안 ○ (목표 5개 이하, 전후 비교 G13 · G14)'
                ' ¶ ○ = 바뀐 흐름에서 화면이 바뀌는 상자 수. 테스트 화면 끝 ‘화면 N개’가 있으면 그 숫자'
                ' ¶ 그림:tobe_compare_example']),
        '다 된 모습: 섹션 두 개, 선생님 줄에 초록 상자, 남은 분홍 상자마다 메모, 맨 위에 화면 수 비교 한 줄.',
    )
    tb.out = 'FigJam 바뀐 흐름 A · B'
    tb.chk = '없어진 단계와 남은 분홍 상자가 보이고, 화면 수 비교 한 줄이 있는가.'
    # --- 12/12 13:00 화면 목록 · 상태 ---
    sc = find('2026-12-12', '13:00')
    sc.steps = (
        '오늘 할 일: A · B 흐름에서 화면이 바뀌는 곳을 표로 뽑는다 → 화면마다 보여 줄 정보와 상태를 적는다 → HMW 3개마다 푸는 화면이 있는지 확인한다.\n'
        '왜: 12/13 와이어를 그릴 때 빠지는 화면이 없게 하는 목록이다. 상태(빈 · 오류 · 올리는 중)를 미리 정해 두면 앱을 만들 때 오류 화면을 빠뜨리지 않는다.',
        ST(['①', '화면 뽑기 (20분)', '재료: 오전에 그린 바뀐 흐름 A · B 선생님 줄'
                ' ¶ 쓸 곳: FigJam 바뀐 흐름 B 오른쪽, 도구 막대 표(Table). 칸 = 화면 · A · B · 보여 줄 정보 · 상태'
                ' ¶ 상자 중 앱 화면이 바뀌는 것만 한 줄씩. 휴대폰 사진 고르기 창은 앱 화면이 아니라 넣지 않는다'
                ' ¶ 예: 오늘 반 목록 · A ○ · B ×'
                ' ¶ 그림:screen_list_example'],
           ['②', '정보 · 상태 (30분)', '쓸 곳: 같은 표 넷째 · 다섯째 칸'
                ' ¶ 보여 줄 정보 예: 반 · 수업 시간 · 올림/아직 · 시험 종류(단어 · 백지) · 답지 사진'
                ' ¶ 상태 예: 기본 · 빈(오늘 수업 없음) · 올리는 중 · 오류(사진 올리기 실패) · 완료'
                ' ¶ 표 아래 한 줄: 누가 보나 — 선생님만 올림 · 나와 L은 보기만'
                ' ¶ 그림:screen_state_example'],
           ['③', '빠진 것 확인 (10분)', '재료: 사례 요약 18행 HMW 1~3'
                ' ¶ 쓸 곳: 표 옆 메모. 질문마다 그 문제를 푸는 화면 이름을 적고, 없으면 표에 줄을 더하거나 ‘이번엔 안 푼다 · 이유’ 한 줄'
                ' ¶ 그림:screen_check_example']),
    )
    sc.out = 'FigJam 화면 목록 · 상태 표'
    sc.chk = '화면마다 정보와 상태가 있고, HMW 3개마다 푸는 화면(또는 안 푸는 이유)이 있는가.'
    # --- 12/12 14:10 주간 기록 ---
    wk = find('2026-12-12', '14:10')
    st = list(wk.steps)
    st[0] = ('이번 주 결과물(As-is 완성 · HMW · 스케치 · A/B 결정 · To-be · 화면 목록)이 다 있는지, 실제 걸린 시간과 넘친 블록을 적는다. '
             '다음 주 와이어 A · B(12/13~)와 테스트 계획(12/16) 전에 결정 기록 18행을 한 번 다시 읽는다.')
    st.append('그림:weekly_case01_example')
    wk.steps = st
    # --- 12/21 이후 옮긴 CASE01 블록: 옛 주제 · 날짜 · 이름 ---
    def rep(date, t, pairs):
        b = find(date, t)
        def r(s):
            for a, z in pairs: s = s.replace(a, z)
            return s
        before = '\n'.join(map(str, b.steps)) + (b.out or '')
        b.steps = [r(s) if isinstance(s, str) else s for s in b.steps]
        b.title = r(b.title); b.out = r(b.out or '')
        assert '\n'.join(map(str, b.steps)) + b.out != before, (date, t)
        return b
    priv = ('실제 이름·전화번호·학생 정보는 지우거나 P1 · 학생A로 바꾼다', '실제 이름·전화번호·학생 정보는 지우거나 E · A · 학생1로 바꾼다')
    card = ('원문 카드 · 자료를 옆에 열고', '시트 인터뷰 기록 · 가설 탭을 옆에 열고')
    rep('2026-12-24', '22:00', [priv, card, ('| P2 2단계 |', '| A 9번 |')])
    rep('2026-12-25', '09:30', [('상담 직원 · 강사 · 학부모', '시험을 올리는 선생님(E · A) · 받는 나 · 채점 L'),
                               ('수업 시간 변경을 알리고 확인받기', '선생님이 시험 답지를 앱에 올리기'),
                               ('기존 학원 도구에 반영 · 1/15 출시', '지금 쓰는 시험 앱을 고침 · 1/8 출시'),
                               ('전달 대상 확인이 필요해 보이나', '반 · 날짜가 미리 채워진 게 바로 보이나')])
    rep('2026-12-27', '09:00', [('일정 변경 · 전달 확인 · 필수 누락 – 오류 · 전달 실패 · 취소', '답지 올리기 · 올린 시험 확인 · 사진 올리기 – 오류 · 취소'),
                               ('일정 변경-필수 누락', '확인-오류'),
                               ('예외 경로(필수 누락, 전달 실패, 취소)', '예외 경로(반 · 날짜 빈 칸, 사진 올리기 실패, 취소)')])
    rep('2026-12-31', '22:00', [priv, ('| 출결 목록 | 날짜 · 학생 · 상태 · 메모 | 상담 직원 |', '| 시험 목록 | 날짜 · 반 · 시험 종류 · 답지 사진 | 선생님 올림 · 나와 L 보기 |'),
                               ('1/15까지 되나', '1/8까지 되나'),
                               ('| 변경 알림 묶음 | 꼭 필요 | 다시 묻기 횟수와 바로 연결 |', '| 반 · 날짜 미리 채우기 | 꼭 필요 | 거친 화면 수(목표 5개)와 바로 연결 |')])
    rep('2027-01-05', '22:00', [priv, card])
    rep('2027-01-15', '10:10', [('일정 변경 전달 시간을 줄인 출시 사례', '답지 없이 오는 시험을 줄인 시험 앱 개선 사례')])
    rep('2027-01-19', '22:00', [('원문 카드', '시트 인터뷰 기록 원문')])
    # --- 1월 사례 쓰기: 문제 → 근거 → 무엇을 했나 → 결과 (재료 = 시트 칸) ---
    FMT = ('사례 쓰는 순서 (문제 → 근거 → 무엇을 했나 → 결과)\n' + T(['순서 · 쓸 것', '재료 (시트)'],
        ['① 문제 — 누가 어디서 무엇 때문에 막혔나 (3줄)', '사례 요약 5행 문제 (12/8 확정)'],
        ['② 근거 — 숫자 1개 + 들은 말 1줄', '사례 요약 13 · 14행 (35% · 18화면 · E “까먹었습니다”)'],
        ['③ 무엇을 했나 — 안 몇 개 → 기준 → 고른 안 → 테스트', '결정 기록 18행 · 사례 요약 18 · 19행 · Figma'],
        ['④ 결과 — 출시 전 → 후 숫자 + 잰 방법 · 날 수', '전후 비교 탭 B · C열 · 10행 기록한 날'],
        ['끝 — 배운 것 · 한계 2줄', '사례 요약 22행']) +
        '\n· 한 단락 3줄 안. 그림마다 무엇을 보여 주는지 한 줄. 첫 화면 맨 위에는 ④ 결과 숫자를 한 줄로 먼저 보여 준다')
    for date in ('2027-01-10', '2027-01-11', '2027-01-12', '2027-01-13', '2027-01-14'):
        for b in _day(weeks, date).blocks:
            if getattr(b, 'extra', False) or b.kind == 'AI': continue
            b.steps = [FMT if (isinstance(s, str) and s.startswith('사례 섹션 쓰는 형식')) else s for s in b.steps]
    b = find('2027-01-10', '09:00')
    b.steps = ['사례 페이지 순서를 ‘문제 → 근거 → 무엇을 했나 → 결과’로 정하고, 순서마다 넣을 그림을 고른다. 재료는 시트 전체 순서 탭(1~15번)에 이미 있다 — 새로 쓰지 않고 고르기만 한다.',
               '어디서: 시트 전체 순서 탭 · Figma\n' + T(['순서', '넣을 그림'],
                   ['① 문제', '지금 흐름 (화이트보드, 사례 요약 12행)'], ['② 근거', '기준선 1주 숫자 · 인터뷰 한 줄'],
                   ['③ 무엇을 했나', '스케치 → 평가표 → A/B → 테스트'], ['④ 결과', '전후 비교 표 · 최종 화면'], ['끝 배운 것', '-'])]
    rep('2027-01-11', '08:00', [('기준선과 같은 방식으로 실제 처리 장면 1~2회를 관찰하고 측정표를 채운다. 직원 2명에게 짧게 “바뀐 뒤 어떤가요? 지난번 사례를 말해 주세요”를 묻는다.',
                                 'E · A가 1/8 이후 시험 정보를 올리는 모습을 12/1 · 12/2와 같은 방법(시작 · 끝 시각 · 거친 화면 수 · 멈춘 곳)으로 잰다. 기록은 전후 비교 탭 과업 측정 24 · 25행(출시 후 줄). 끝나고 한 마디: “바뀐 뒤 달라진 게 있나요? 지난번 올린 때를 말해 주세요.”'),
                                ('5주차 측정표의 같은 항목 · 같은 기준(1로 세는 기준)으로 잰다.', '멈춘 곳 = 5초 넘게 멈추거나 되돌아가거나 물은 곳(전후 비교 탭 21행 기준 그대로).')])
    rep('2027-01-11', '10:10', [('5주차 계산 HTML에 값을 넣고 기준선과 비교한다.', '전후 비교 탭은 자동이다. 출시 후(C열) · 변화(D열)를 읽고 목표(G열)와 비교한다.'),
                                ('| 처리 시간 | 94초(2회) | 70초(5명) | 51초(2명) | -27% |', '| 답지 없음 비율 | 38% (9일) | – | ○% (○일) | ○%p |')])
    rep('2027-01-12', '08:00', [('| 좋아진 것 | 처리 시간 6분 10초 → ○분 | 측정 2회 |', '| 좋아진 것 | 거친 화면 E 18 → ○ · A 13 → ○ | 과업 측정 24 · 25행 |')])
    for t, a in (('10:10', '“출시와 결과” 섹션을 쓴다'),):
        rep('2027-01-12', t, [(a, '④ 결과를 쓴다(전후 비교 탭 숫자)')])
    rep('2027-01-13', '08:00', [('사례 섹션 1~3을 쓴다: 한 줄 결과 / 문제와 근거(원문 인용 1~2줄) / 내 역할(직접 한 것과 AI·동료 도움을 구분).',
                                 '① 문제 · ② 근거를 쓴다(사례 요약 5 · 13 · 14행에서 고르기). 끝에 내 역할 한 줄(직접 한 것 / AI 도움 구분).')])
    rep('2027-01-13', '10:10', [('섹션 4를 쓴다: 스케치 12개 → 평가 → A/B → 테스트 → 선택 과정을 그림 1장과 설명 3줄로.',
                                 '③ 무엇을 했나(앞부분)를 쓴다: 스케치 24개 → 평가표 → A/B → 테스트 → 고른 안을 그림 1장과 설명 3줄로(결정 기록 18행).')])
    rep('2027-01-14', '08:00', [('섹션 5~6을 쓴다: 핵심 화면 3~4장(상태 포함), 수정 전후 2쌍과 근거.',
                                 '③ 무엇을 했나(뒷부분)를 쓴다: 핵심 화면 3~4장(상태 포함), 테스트 뒤 고친 전후 2쌍과 근거.')])
    rep('2027-01-14', '10:10', [('섹션 8을 쓴다: 다시 한다면 바꿀 것 2개와 남은 과제.', '끝 단락(배운 것 · 한계)을 쓴다: 다시 한다면 바꿀 것 2개와 남은 과제(사례 요약 22행).')])
    rep('2026-12-29', '22:00', [('원문 카드', '시트 기록')])
    rep('2027-01-03', '13:00', [('| 처리 시간 | 94초(2회) | 70초(5명) | 51초(2명) | -27% |', '| 거친 화면 수 | E 18 · A 13 (12/1 · 12/2) | ○ (12/17 · 12/18 테스트) | ○ (고친 뒤 다시) | ○개 줄어듦 |')])
    for d_ in ('2027-01-05', '2027-01-06', '2027-01-07'):
        rep(d_, '10:10', [('| 수업 시간 변경 → 저장 | 목록 맨 위에 ‘변경됨’ 표시 |', '| 오늘 반 목록에서 + → 사진 고르기 → 올리기 | 그 반이 ‘올림’으로 바뀐다 |')])
    rep('2027-01-08', '10:10', [('5주차 측정표와 같은 방식으로 기록할 시점을 정한다.', '출시 뒤 숫자를 잴 때를 정한다. 기준선(매일)은 1/8 출근부터 그대로 적고, E · A 올리는 모습(과업 측정)은 근무 중에 잰다.'),
                                ('| 1/18 오전 | 5주차 측정표 그대로 · 실제 처리 1~2회 관찰 | 나 |', '| 1/8부터 매일 | 기준선(매일) 탭 그대로 | 나 |\n| 출시 후 첫 근무 주 | E · A 올리는 모습 → 전후 비교 24 · 25행 | 나 (근무 중) |')])
    rep('2027-01-16', '13:00', [('상담 직원은 변경 한 건에 6분을 쓴다', '선생님 시험 35%가 답지 없이 와서, 나는 단어 시험 하나에 3분 30초를 더 쓴다')])
    rep('2027-01-19', '22:00', [('| 측정표: 평균 94초 → 51초(5회) | 처리 시간이 평균 94초에서 51초로 줄었다(5회 측정) |', '| 전후 비교 탭: 답지 없음 38% → ○% (출시 후 ○일) | 답지 없이 온 시험이 38%에서 ○%로 줄었다(출시 후 ○일 기록) |')])
    for d_, t_, o_ in (('2027-01-13', '08:00', '사례 ① 문제 · ② 근거'), ('2027-01-13', '10:10', '사례 ③ 무엇을 했나 (앞부분)'),
                       ('2027-01-14', '08:00', '사례 ③ 무엇을 했나 (뒷부분)'), ('2027-01-14', '10:10', '사례 끝 단락 (배운 것 · 한계)'),
                       ('2027-01-12', '10:10', '사례 ④ 결과')):
        find(d_, t_).out = o_


def week6j(weeks):
    # 12/11 밤 점검(구글 시트 읽기만): 12/13 와이어 A · 연결 · 앱 뜯어보기에 카드마다 결과 예시 그림,
    # 예시 화면 이름을 A안(반 목록형)에 맞춤(옛 ‘A-시험 추가’), 재료(12/12 화면 목록 표 · 결정 기록 18행 · 테스트 화면 A) 명시,
    # 오류 길은 버튼 하나에 On click이 하나뿐이라 두 번째 흐름 시작점으로(Figma 도움말 Create and manage prototype flows · Play your prototypes).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    wa = find('2026-12-13', '09:00')
    wa.steps = (
        '오늘 할 일: 어제 만든 화면 목록 표대로 A안 화면을 회색 상자와 실제 문구로 그린다 → 상태 화면(빈 · 오류 · 완료)도 만든다 → 막히던 곳이 A에서 어떻게 줄었는지 섹션에 적는다.\n'
        '왜: 색을 고르기 전에 흐름이 맞는지부터 본다. 12/16 파일럿 · 12/17 테스트에서 선생님이 이 화면을 눌러 본다. 버튼에 ‘확인’ 대신 실제 문구를 써야 선생님이 무슨 화면인지 바로 안다.',
        '용어: 와이어프레임 = 색 · 아이콘 없이 회색 상자와 글자만으로 그린 화면 뼈대. 무엇이 어디에 있고 무엇을 누르는지만 정한다.',
        '이미 있는 것: FigJam 화면 목록 · 상태 표(12/12 13:00) · 결정 기록 18행의 A안 · (만들었으면) 테스트 화면 A(12/10). 새로 만드는 것: Figma 파일 CASE01 디자인 · 섹션 와이어 A · 화면 Frame ‘A-화면 이름’ · 상태 Frame ‘A-화면 이름-상태’.',
        ST(['①', '섹션 · 화면 틀 (20분)', '어디: Figma › CASE01 디자인 캔버스'
                ' ¶ 파일이 없으면 먼저: Figma 홈 오른쪽 위 + 버튼(또는 Create) → Design → 맨 위 가운데 파일 이름 클릭 → CASE01 디자인 → Enter'
                ' ¶ 아래 도구 막대 Section(Shift+S) → 캔버스 빈 곳에 크게 끌기 → 섹션 이름 더블클릭 → 와이어 A'
                ' ¶ 아래 도구 막대 Frame(F) → 섹션 안에 끌기 → 오른쪽 Design 패널 W 칸 390 · H 칸 844'
                ' ¶ 레이어 패널에서 Frame 이름 더블클릭 → 화면 목록 첫 줄 이름 앞에 A-를 붙여 입력(예: A-오늘 반 목록)'
                ' ¶ 그 Frame 선택 → Ctrl+D(복제) → 이름 바꾸기를 화면 목록에서 A가 ○인 줄 수만큼 한다'
                ' ¶ 섹션 안에 화면 목록 순서대로 빈 Frame이 왼쪽부터 놓이면 성공'
                ' ¶ 그림:wire_frames_example'],
           ['②', '회색 뼈대 (65분)', '재료: 화면 목록 표 ‘보여 줄 정보’ 칸 · (있으면) 테스트 화면 A'
                ' ¶ 상자: R(사각형) → Frame 안에 끌기 → Fill 칸 색 → E5E5E5(연한 회색)'
                ' ¶ 글자: T → 상자 위 클릭 → 실제 문구 입력 → Esc'
                ' ¶ 문구 예: ‘확인’ 대신 ‘2장 올리기’, ‘목록’ 대신 ‘TPG 14:10 · 아직’'
                ' ¶ 화면마다 맨 위 제목 · 가운데 내용 · 아래 누를 버튼만 놓는다. 색 · 아이콘 · 글꼴은 정하지 않는다'
                ' ¶ A가 ○인 화면이 모두 회색 상자와 실제 문구로 차 있으면 성공'
                ' ¶ 그림:wire_gray_example'],
           ['③', '상태 화면 (25분)', '재료: 화면 목록 표 ‘상태’ 칸'
                ' ¶ 상태가 있는 화면 Frame 선택 → Ctrl+D → 레이어 패널에서 이름 끝에 -빈 · -오류 · -완료 중 하나를 붙인다 → 안 내용만 바꾼다'
                ' ¶ 예: A-사진 미리보기-오류 = ‘사진을 올리지 못했어요’ + 버튼 ‘다시 올리기’'
                ' ¶ 예: A-오늘 반 목록-빈 = ‘오늘은 수업이 없어요’'
                ' ¶ 상태 Frame은 기본 화면 바로 아래에 둔다'
                ' ¶ 그림:wire_state_example'],
           ['④', '메모 (10분)', '쓸 곳: 섹션 와이어 A 안 빈 곳, T로 글자'
                ' ¶ 재료: 사례 요약 5행에서 막히던 곳 세 가지(반 목록에서 멈춤 · ‘이미 올렸나’ 스크롤 · 날짜 고를 때 달력 탭과 헷갈림)'
                ' ¶ 셋이 A에서 어떻게 됐는지 한 줄씩. 못 푼 곳은 ‘A로도 못 풂’'
                ' ¶ 마지막 줄: 거친 화면 수 지금 E 18 · A 13 → A안 ○ (목표 5, 전후 비교 G13 · G14)'
                ' ¶ 그림:wire_memo_example']),
        '다 된 모습: 섹션 와이어 A 안에 화면 목록의 A 화면이 모두 있고, 상태 화면이 그 아래에, 메모 네 줄이 옆에 있다.',
    )
    wa.out = 'Figma CASE01 디자인 › 와이어 A'
    wa.chk = '화면 목록의 A 화면과 상태가 다 있고, 버튼 · 제목이 실제 문구인가.'
    wal = find('2026-12-13', '13:00')
    wal.steps = (
        '오늘 할 일: 오전에 그린 A 화면을 눌러 넘어가게 잇는다 → 뒤로 · 오류 길까지 잇는다 → 처음부터 끝까지 눌러 막히는 곳이 없는지 본다.\n'
        '왜: 12/16 파일럿 · 12/17 테스트에서 선생님이 직접 눌러 본다. 연결이 하나 빠지면 테스트가 그 자리에서 멈춘다.',
        '용어: 프로토타입 = 그린 화면을 실제 앱처럼 눌러 넘어가게 이은 것. 흐름(Flow) = 시작 화면 하나에서 출발하는 연결 묶음.',
        '이미 있는 것: 와이어 A 화면 · 상태 Frame(오늘 09:00). 새로 만드는 것: 흐름 ‘답지 올리기’ · ‘올리기 실패’, 화면 사이 연결.',
        ST(['①', '시작점 (10분)', '어디: 오른쪽 패널 맨 위 Prototype 탭'
                ' ¶ 캔버스에서 첫 화면 Frame 이름(예: A-오늘 반 목록)을 클릭해 선택'
                ' ¶ 오른쪽 패널 맨 위 Design 옆 Prototype 탭 클릭'
                ' ¶ Flow starting point 줄 오른쪽 + 클릭 → 생긴 Flow 1 이름 더블클릭 → 답지 올리기 → Enter'
                ' ¶ 캔버스의 첫 화면 위에 파란 이름표 ‘답지 올리기’가 보이면 성공'
                ' ¶ 그림:proto_start_example'],
           ['②', '화면 잇기 (50분)', '어디: Prototype 탭이 켜진 캔버스'
                ' ¶ 누를 상자(예: TPG 줄의 + 상자)를 클릭해 선택 → 오른쪽 끝에 파란 동그라미 + 가 생긴다'
                ' ¶ + 를 누른 채 다음 화면 Frame(예: A-사진 미리보기)까지 끌어 놓는다 → 파란 화살표 선이 생긴다'
                ' ¶ 뜨는 Interaction 창에서 Trigger 칸 On click · Action 칸 Navigate to · 도착 칸 화면 이름이 맞는지만 보고 창 밖 빈 곳 클릭'
                ' ¶ 같은 방법으로 화면 목록 순서대로 완료 화면까지 잇는다'
                ' ¶ 첫 화면부터 완료 화면까지 파란 선이 끊기지 않으면 성공'
                ' ¶ 그림:proto_link_example'],
           ['③', '뒤로 · 오류 길 (30분)', '어디: 같은 캔버스'
                ' ¶ 화면마다 ‹ 뒤로 · 취소 상자를 선택 → + 를 앞 화면 Frame으로 끌어 놓기'
                ' ¶ 오류 화면: 상자 하나에는 On click 연결을 하나만 걸 수 있어 ‘올리기’ 버튼에서 오류로 가는 선은 따로 못 만든다'
                ' ¶ 그래서 A-사진 미리보기-오류 Frame 선택 → Flow starting point + → 이름 올리기 실패'
                ' ¶ 오류 화면의 ‘다시 올리기’ 버튼 → + 를 완료 화면으로 끌어 놓기'
                ' ¶ 그림:proto_back_example'],
           ['④', '눌러 보기 (20분)', '어디: 위 도구 막대 Present(▷) · 단축키 Ctrl+Alt+Enter'
                ' ¶ 캔버스 빈 곳을 한 번 클릭해 선택을 풀고 Present를 누르면 새 탭에 Present 화면이 열린다'
                ' ¶ 왼쪽 Flows 목록에서 답지 올리기 → 처음부터 끝까지 누른다. 빈 곳을 누르면 누를 수 있는 곳에 파란 테두리가 보인다'
                ' ¶ 멈추는 화면 = 연결이 빠진 곳 → Figma 탭으로 돌아가 잇는다'
                ' ¶ 올리기 실패 흐름도 한 번 누른다'
                ' ¶ 섹션 메모에 한 줄: 끝까지 걸린 시간 · 누른 횟수 (지금 E 4분 · A 2분, 전후 비교 11 · 12행)'
                ' ¶ 그림:proto_present_example']),
        '다 된 모습: 흐름 두 개(답지 올리기 · 올리기 실패)가 처음부터 끝까지 막힘 없이 눌리고, 섹션 메모에 시간 · 누른 횟수가 있다.',
    )
    wal.out = '눌러 볼 수 있는 와이어 A (흐름 2개)'
    wal.chk = '두 흐름이 처음부터 끝까지, 뒤로 가기까지 막힘 없이 눌리는가.'
    tb = [b for b in _day(weeks, '2026-12-13').blocks if b.t.startswith('15:10')][0]
    pics = {'| ① |': 'tear_capture_example', '| ② |': 'tear_answer_example', '| ③ |': 'tear_check_example'}
    new = []
    for s in tb.steps:
        if isinstance(s, str) and s.startswith('순서표'):
            ls = []
            for ln in s.split('\n'):
                for k, v in pics.items():
                    if ln.startswith(k):
                        ln = ln[:ln.rstrip().rfind('|')].rstrip() + f' ¶ 그림:{v} |'
                ls.append(ln)
            s = '\n'.join(ls)
            assert s.count('그림:tear_') == 3
        new.append(s)
    tb.steps = new
    # 일 제목(옛 계획 이름)을 실제 블록에 맞춤
    _day(weeks, '2026-12-13').title = '와이어프레임 A · 연결'
    _day(weeks, '2026-12-12').title = 'To-be 흐름 · 화면 목록'


def week6k(weeks):
    # 12/12 사용자 요청: 블록은 목적 한 줄 + 넣을 곳(포트폴리오 › 사례 페이지 › 단계) + 할 일 3개 이하 + 다 된 모습 그림.
    # 따라 하는 조작(Figma · FigJam)만 따로 자세히. 행 번호 · 칸 이름 · ‘재료/쓸 곳’ 나열 금지.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    tb = find('2026-12-12', '09:00')
    tb.title = '바뀐 흐름 A · B 그리기'
    tb.why = 'A안·B안으로 바꾸면 선생님 일이 얼마나 줄어드는지 한눈에 보이게 한다.'
    tb.purpose_label = '목적'
    tb.place = '포트폴리오 › 사례 페이지 › 9 해결안'
    tb.steps = (
        '① 지금 흐름 그림을 옆에 띄우고, 선생님 줄에 A안 순서대로 상자를 놓는다. 바뀐 단계는 초록.\n'
        '② 지금 흐름에서 없어진 단계는 점선, A안으로도 남는 문제는 분홍으로 적는다.\n'
        '③ A를 복사해 B안으로 고치고, 맨 위에 화면 수 한 줄을 쓴다(테스트 HTML 끝 “화면 N개”).',
        '다 된 모습 (A안 · B도 같은 모양으로 한 장 더)\n그림:tobe_done_a',
        'FigJam 조작\n'
        '섹션: 아래 도구 막대 Section(Shift+S) → 빈 곳 끌기 → 이름 더블클릭\n'
        '상자: 도형 → 사각형 → 글자 입력 · 색은 위 막대에서\n'
        '복사: 섹션 선택 → Ctrl+D',
    )
    tb.out = 'FigJam 바뀐 흐름 A · B (두 장)'
    # chk는 기록 칸 라벨이라 그대로 둔다(verify_past)


def week6l(weeks):
    # 12/12 14:25 사용자: 오늘 블록 셋 다 새 형식으로(13:00 화면 목록 · 14:10 주간 기록). 기록 칸(chk · out 표)은 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    b = find('2026-12-12', '13:00')
    b.title = '화면 목록 · 상태 확인 (AI 초안)'
    b.why = '내일 와이어를 그릴 때 빠지는 화면이 없도록 화면과 상태를 정해 둔다. 표는 AI가 테스트 화면을 보고 초안으로 만들었으니, 형진 님은 맞는지 판단만 한다.'
    b.purpose_label = '목적'
    b.place = '포트폴리오 › 사례 페이지 › 9 해결안 (나중에 11 디자인 · 개발 전달에도 씀)'
    b.steps = (
        '① 아래 AI 초안을 보고 빠진 화면이나 필요 없는 화면이 있는지 본다. 시트 사례 요약 맨 아래 ‘표 그림’ 링크로 크게 볼 수 있다.\n'
        '② 화면마다 적힌 상태가 실제로 생기는지, 빠진 상태(예: 사진이 너무 커서 실패)가 없는지 본다.\n'
        '③ 고칠 곳과 이유를 채팅에 적는다. AI가 표를 고치고, ‘AI 초안에서 내가 고친 것’은 사례 페이지에 그대로 쓴다. 면접에서 AI를 어디에 쓰고 무엇을 직접 판단했는지 설명하는 근거가 된다.',
        '다 된 모습 (AI 초안)\n그림:screen_list_ai')
    b.out = 'FigJam 화면 목록 · 상태 표'

    w = find('2026-12-12', '14:10')
    w.why = '이번 주에 만든 것과 걸린 시간을 정리해서, 다음 주 와이어 작업 전에 빠진 것을 먼저 잡는다.'
    w.purpose_label = '목적'
    w.place = '루틴 앱 › 주간 회고 (결정 4줄은 나중에 포트폴리오 › 사례 페이지 › 9 해결안에 씀)'
    w.steps = (
        '① 이번 주 결과물이 다 있는지 확인한다. 지금 흐름 그림, HMW 세 가지, A · B 테스트 화면, 바뀐 흐름 A · B, 화면 목록이다. 없는 건 아래 표 ‘못 끝낸 것’에 적는다.\n'
        '② 실제 걸린 시간과 시간이 넘친 블록, 다음 주에 준비할 것을 아래 표에 적는다.\n'
        '③ 앱 ‘주간 회고’에 이번 주에 내린 결정 하나를 문제, 선택지, 고른 이유, 결과 순서로 네 줄 쓴다. 예를 들어 선생님이 반과 날짜를 고르다 헤매서, 반 목록형과 만들기형 중 화면 수가 적은 쪽을 보고, 두 안을 12/17 · 18 선생님 테스트로 가리기로 했다는 식이다.',
        '다 된 모습\n그림:weekly_case01_example',
        'Figma 이름 점검 (이번 주 Figma로 만든 게 있을 때만, 5분. FigJam만 썼으면 표에 ‘해당 없음’)\n'
        'Ctrl+F → Frame, Group, Rectangle을 차례로 검색 → 나온 레이어를 더블클릭해서 이름을 바꾼다\n'
        '화면 Frame은 ‘화면-상태’(추가-오류), 나머지 레이어는 영어 소문자와 하이픈(more-button)')


def week6m(weeks):
    # 12/12 밤 점검: 12/13 · 12/14 블록 전부를 12/12 새 형식(목적 · 넣을 곳 · 할 일 3개 이하 · 다 된 모습 그림 · Figma 조작만 자세히)으로.
    # 화면 이름은 12/12 화면 목록 표(AI 초안 수정 8)대로: A-첫 화면 · A-반 화면 · A-올리기 · A-사진 편집, 상태는 A-올리기-올리는 중 · -실패 · -완료.
    # 12/14 와이어 B는 형진 님 12/12 확정(A · B는 첫 화면만 다르고 B에만 반 고르기)대로 A를 복제해 바꾸는 블록으로. 기록 칸(chk · 표)은 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    wa = find('2026-12-13', '09:00')
    wa.title = '와이어프레임 A 그리기 (Figma)'
    wa.why = '선생님이 12/17 테스트에서 눌러 볼 A안 화면을 Figma로 직접 그린다. 와이어는 신입 포트폴리오에서 손으로 만든 파일로 보여 줘야 하는 결과물이다.'
    wa.purpose_label = '목적'
    wa.place = '포트폴리오 › 사례 페이지 › 9 해결안 (와이어)'
    wa.steps = (
        '① 테스트 화면 A에서 답지를 올릴 때 지나가는 화면(첫 화면, 반 화면, 올리기, 사진 편집)을 Figma에 회색 상자로 그린다. 이름은 화면 목록 표 이름 앞에 A-를 붙인다.\n'
        '② 버튼과 제목에는 ‘확인’ 같은 말 대신 실제 문구를 쓴다. 예를 들어 ‘2장 올리기’, ‘TPG 14:10’처럼 테스트 화면 A에 있는 말 그대로 쓴다.\n'
        '③ 올리기 화면을 복제해서 올리는 중, 실패, 완료 상태를 만든다. 올린 시험 열기와 재시험 올리기는 12/20 남은 화면 때 그린다.',
        '다 된 모습\n그림:wire_a_done',
        '용어: 와이어프레임은 색과 아이콘 없이 회색 상자와 글자로만 그린 화면 뼈대다. 무엇이 어디 있고 무엇을 누르는지만 정한다.',
        'Figma 조작 (따라 하기)\n' + ST(['①', '섹션 · 화면 틀 (20분)', '어디: Figma › CASE01 디자인 캔버스'
                ' ¶ 파일이 없으면 먼저: Figma 홈 오른쪽 위 + 버튼(또는 Create) → Design → 맨 위 가운데 파일 이름 클릭 → CASE01 디자인 → Enter'
                ' ¶ 아래 도구 막대 Section(Shift+S) → 캔버스 빈 곳에 크게 끌기 → 섹션 이름 더블클릭 → 와이어 A'
                ' ¶ 아래 도구 막대 Frame(F) → 섹션 안에 끌기 → 오른쪽 Design 패널 W 칸 390 · H 칸 844'
                ' ¶ 레이어 패널에서 Frame 이름 더블클릭 → A-첫 화면 → Enter'
                ' ¶ 그 Frame 선택 → Ctrl+D(복제)를 세 번 → 이름을 A-반 화면 · A-올리기 · A-사진 편집으로 바꾼다'
                ' ¶ 섹션 안에 빈 Frame 네 개가 왼쪽부터 놓이면 성공'
                ' ¶ 그림:wire_frames_example'],
           ['②', '회색 상자와 문구 (65분)', '어디: 와이어 A 섹션 안 Frame'
                ' ¶ 상자: R(사각형) → Frame 안에 끌기 → 오른쪽 Fill 칸 색 → E5E5E5(연한 회색)'
                ' ¶ 글자: T → 상자 위 클릭 → 실제 문구 입력 → Esc'
                ' ¶ 화면마다 맨 위 제목, 가운데 내용, 아래 누를 버튼만 놓는다. 색 · 아이콘 · 글꼴은 정하지 않는다'
                ' ¶ 네 화면이 모두 회색 상자와 실제 문구로 차 있으면 성공'
                ' ¶ 그림:wire_gray_example'],
           ['③', '상태 화면 (25분)', '어디: A-올리기 Frame 바로 아래'
                ' ¶ A-올리기 Frame 선택 → Ctrl+D → 레이어 패널에서 이름을 A-올리기-올리는 중으로 바꾸고 안 내용만 바꾼다'
                ' ¶ 같은 방법으로 A-올리기-실패(‘사진을 올리지 못했어요’ + 버튼 ‘다시 올리기’), A-올리기-완료를 만든다'
                ' ¶ 상태 Frame 세 개가 A-올리기 아래에 한 줄로 놓이면 성공'
                ' ¶ 그림:wire_state_example']),
    )
    wa.out = 'Figma CASE01 디자인 › 와이어 A'

    wal = find('2026-12-13', '13:00')
    wal.title = '와이어프레임 A 연결 (프로토타입)'
    wal.why = '오전에 그린 A 화면을 실제 앱처럼 눌러 넘어가게 이어서, 12/16 파일럿과 12/17 테스트에서 선생님이 멈추지 않고 끝까지 누를 수 있게 한다.'
    wal.purpose_label = '목적'
    wal.place = '포트폴리오 › 사례 페이지 › 9 해결안 (눌러 보는 프로토타입)'
    wal.steps = (
        '① A-첫 화면에 흐름 시작점 ‘답지 올리기’를 만들고, 답지를 올리는 순서대로 A-올리기-완료까지 잇는다.\n'
        '② 화면마다 ‹ 뒤로를 앞 화면에 잇는다. 버튼 하나에는 클릭 연결을 하나만 걸 수 있어서, 실패 화면은 두 번째 흐름 ‘올리기 실패’로 따로 만든다.\n'
        '③ Present로 두 흐름을 처음부터 끝까지 눌러 보고, 끝까지 걸린 시간과 누른 횟수를 섹션 안에 한 줄 적는다.',
        '다 된 모습\n그림:proto_a_done',
        '용어: 프로토타입은 그린 화면을 눌러 넘어가게 이은 것이고, 흐름(Flow)은 시작 화면 하나에서 출발하는 연결 묶음이다.',
        'Figma 조작 (따라 하기)\n' + ST(['①', '시작점 (10분)', '어디: 오른쪽 패널 맨 위 Prototype 탭'
                ' ¶ 캔버스에서 A-첫 화면 Frame 이름을 클릭해 선택'
                ' ¶ 오른쪽 패널 맨 위 Design 옆 Prototype 탭 클릭'
                ' ¶ Flow starting point 줄 오른쪽 + 클릭 → 생긴 Flow 1 이름 더블클릭 → 답지 올리기 → Enter'
                ' ¶ 첫 화면 위에 파란 이름표 ‘답지 올리기’가 보이면 성공'
                ' ¶ 그림:proto_start_example'],
           ['②', '화면 잇기 (50분)', '어디: Prototype 탭이 켜진 캔버스'
                ' ¶ 누를 상자(예: TPG 줄의 ＋)를 클릭해 선택 → 오른쪽 끝에 파란 동그라미 + 가 생긴다'
                ' ¶ + 를 누른 채 다음 화면 Frame(예: A-올리기)까지 끌어 놓으면 파란 화살표가 생긴다'
                ' ¶ 뜨는 Interaction 창에서 Trigger 칸 On click · Action 칸 Navigate to · 도착 Frame 이름이 맞는지만 보고 창 밖 빈 곳 클릭'
                ' ¶ 같은 방법으로 A-사진 편집, A-올리기-완료까지 잇는다'
                ' ¶ 첫 화면부터 완료까지 파란 화살표가 끊기지 않으면 성공'
                ' ¶ 그림:proto_link_example'],
           ['③', '뒤로 · 실패 흐름 (30분)', '어디: 같은 캔버스'
                ' ¶ 화면마다 ‹ 상자를 선택 → + 를 앞 화면 Frame으로 끌어 놓기'
                ' ¶ A-올리기-실패 Frame 선택 → Prototype 탭 Flow starting point + → 이름 올리기 실패'
                ' ¶ 실패 화면의 ‘다시 올리기’ 버튼 → + 를 A-올리기-완료로 끌어 놓기'
                ' ¶ 그림:proto_back_example'],
           ['④', '눌러 보기 (20분)', '어디: 위 도구 막대 Present(▷) · 단축키 Ctrl+Alt+Enter'
                ' ¶ 캔버스 빈 곳을 한 번 클릭해 선택을 풀고 Present를 누르면 새 탭에 Present 화면이 열린다'
                ' ¶ 왼쪽 Flows 목록에서 답지 올리기를 고르고 처음부터 끝까지 누른다. 빈 곳을 누르면 누를 수 있는 곳에 파란 테두리가 보인다'
                ' ¶ 멈추는 화면은 연결이 빠진 곳이니 Figma 탭으로 돌아가 잇는다. 올리기 실패 흐름도 한 번 누른다'
                ' ¶ 그림:proto_present_example']),
    )

    tb = find('2026-12-13', '15:10')
    tb.purpose_label = '목적'
    tb.place = '면접 답 준비 (포트폴리오에는 넣지 않음, 앱 뜯어보기 기록으로 쌓음)'
    tb.why = '“좋아하는 앱 기능을 분석해 보세요” 같은 면접 질문에 문제, 해결, 지표 순서로 바로 답할 거리를 매주 하나씩 쌓는다.'
    keep = [s for s in tb.steps if isinstance(s, str) and (s.startswith('답 예') or s.startswith('뜯어보기'))]
    assert len(keep) == 2
    tb.steps = (
        '① 당근에서 판매글 쓰기를 처음부터 끝까지 써 보면서 화면이 바뀔 때마다 캡처한다. 마지막 ‘올리기’는 누르지 않는다(10분).\n'
        '② 아래 다섯 질문에 한 줄씩 답하고, 답 끝에 근거 캡처 번호를 붙인다. 화면에서 못 본 것은 앞에 ‘추측:’을 쓴다(15분).\n'
        '③ 다섯 줄을 다시 읽고 근거 번호도 ‘추측:’도 없는 줄을 고친다(5분).',
        '다 된 모습\n그림:tear_capture_example\n그림:tear_answer_example',
        *keep,
    )

    wb = find('2026-12-14', '08:00')
    wb.title = '와이어프레임 B 그리기 · A와 비교'
    wb.why = 'B안 와이어를 만들어 A와 같은 조건에서 눌러 보고, 12/19에 한 안을 고를 때 쓸 숫자를 미리 잡아 둔다.'
    wb.purpose_label = '목적'
    wb.place = '포트폴리오 › 사례 페이지 › 9 해결안 (A · B 비교)'
    wb.steps = (
        '① 와이어 A 섹션을 통째로 복제해 와이어 B로 바꾼다. A와 B는 첫 화면만 다르니, B-첫 화면은 답지를 올린 반만 보이고 오른쪽 아래에 ‘＋ 만들기’ 버튼이 있게 고친다.\n'
        '② B에만 있는 B-반 고르기 화면을 새로 그리고, 첫 화면 ‘＋ 만들기’ → 반 고르기 → 올리기 순서로 연결을 다시 잇는다. 나머지 화면과 문구는 A와 똑같이 둔다(그래야 비교가 된다).\n'
        '③ Present로 A와 B를 같은 반(예: TPG)으로 끝까지 눌러 보고, 화면 수와 누른 횟수, 걸린 시간을 두 섹션 사이에 적는다. 테스트 화면에서는 A 4화면, B 6화면이었다.',
        '다 된 모습\n그림:wire_b_done',
        'Figma 조작 (따라 하기)\n' + ST(['①', '섹션 복제 · 이름 (15분)', '어디: Figma › CASE01 디자인 캔버스'
                ' ¶ 와이어 A 섹션 이름표를 클릭해 선택 → Ctrl+D → 복제된 섹션을 오른쪽 빈 곳으로 끌기'
                ' ¶ 섹션 이름 더블클릭 → 와이어 B'
                ' ¶ 레이어 패널에서 B 섹션 안 Frame 이름 앞의 A-를 B-로 하나씩 바꾼다(이름 더블클릭)'
                ' ¶ 복제하면 연결(파란 화살표)도 같이 따라온다. Prototype 탭에서 흐름 이름표가 ‘답지 올리기 2’처럼 보이면 B 답지 올리기로 바꾼다'
                ' ¶ 그림:wire_b_done'],
           ['②', 'B-첫 화면 · 반 고르기 (60분)', '어디: 와이어 B 섹션'
                ' ¶ B-첫 화면에서 아직 안 올린 반 줄을 선택 → Delete. 올린 반 줄만 남긴다'
                ' ¶ R로 오른쪽 아래에 동그란 상자 → 글자 ‘＋ 만들기’ (진한 회색 = 누르는 버튼)'
                ' ¶ B-첫 화면 Frame 선택 → Ctrl+D → 이름 B-반 고르기 → 안 내용을 반 검색, 오늘 오는 반, 다른 반 펼치기로 바꾼다'
                ' ¶ B-반 고르기를 B-첫 화면과 B-올리기 사이로 옮긴다'
                ' ¶ 그림:wire_b_done'],
           ['③', '연결 다시 잇기 (35분)', '어디: Prototype 탭'
                ' ¶ B-첫 화면 ‘＋ 만들기’ 선택 → + 를 B-반 고르기로 끌어 놓기'
                ' ¶ B-반 고르기의 TPG 줄 선택 → + 를 B-올리기로 끌어 놓기'
                ' ¶ 지운 반 줄에 걸려 있던 연결은 같이 사라진다. 첫 화면부터 완료까지 화살표가 끊기지 않으면 성공'
                ' ¶ 그림:proto_link_example'],
           ['④', 'A와 비교 (30분)', '어디: Present 화면 → 두 섹션 사이 빈 곳, T로 글자'
                ' ¶ Flows 목록에서 답지 올리기(A)를 끝까지 누르고, 화면 수 · 누른 횟수 · 걸린 시간을 센다'
                ' ¶ B 답지 올리기도 같은 반으로 똑같이 센다'
                ' ¶ 두 섹션 사이에 세 줄로 적는다. 예: 화면 수 A 4 · B 6'
                ' ¶ 그림:proto_present_example']),
    )
    wb.out = '눌러 볼 수 있는 와이어 B · A와 비교 메모'
    _day(weeks, '2026-12-14').title = '와이어프레임 B · A와 비교'

    cp = find('2026-12-14', '22:00')
    cp.purpose_label = '목적'
    cp.place = '연습용 (포트폴리오에는 넣지 않음)'
    cp.why = '잘 만든 실제 화면을 같은 값으로 다시 만들면 Figma 조작이 손에 붙고, 2열 그리드와 사진 비율, 글자 위계 같은 규칙을 몸으로 익힌다.'
    rest = [s for s in cp.steps if isinstance(s, str) and (s.startswith('순서표') or s.startswith('결과 기록') or s.startswith('막히면'))]
    assert len(rest) == 3
    rest[0] = rest[0].replace('순서표', 'Figma 조작 (따라 하기)', 1)
    # 2열: 공통 ④대로 card를 세로 Auto layout에 넣으면 한 줄에 하나씩 쌓인다 → 두 장을 가로 줄 product-row로 묶는 카드 추가
    ls = rest[0].split('\n'); i = next(k for k, l in enumerate(ls) if l.startswith('| ④ |'))
    ls.insert(i + 1, '| ④-2 | 2열 줄 만들기 | 어디: 캔버스 › 상품 목록(2열)-기본 ¶ 왜: 세로 Auto layout에 card를 바로 넣으면 한 줄에 하나씩 쌓여 1열이 된다 '
              '¶ Assets 탭에서 ◆ card를 두 번 끌어 캔버스 빈 곳에 놓기 → 두 개 Shift+클릭 → Shift+A → Auto layout 칸 방향 →(Horizontal) · Gap 칸 → ②에서 잰 카드 사이 간격 '
              '¶ 감싼 Frame 이름 더블클릭 → product-row ¶ card 하나씩 선택 → 오른쪽 W 칸 ▾ → Fill container (두 장이 반씩 나눠 가짐) '
              '¶ product-row 선택 → W 칸 ▾ → Fill container → 화면 Frame 안 덩어리 아래로 끌어 파란 가로선이 보일 때 놓기 '
              '¶ product-row 선택 → Ctrl+D로 줄을 캡처에 보이는 만큼 늘린다 ¶ 카드가 두 장씩 나란히, 줄이 아래로 쌓이면 성공 (가운데 덩어리 시간 안에서) |')
    rest[0] = '\n'.join(ls)
    cp.steps = (
        '① 29CM ‘상품 목록(2열)’ 화면을 캡처해 Figma에 놓고, 여백과 간격, 글자 크기를 잰다.\n'
        '② 상품 카드를 부품으로 만들고, 2열로 놓아 화면을 똑같이 만든다.\n'
        '③ 내 화면을 캡처 위에 50%로 겹쳐 보고, 다른 곳을 고친 뒤 아래 표에 원본과 내 값을 적는다.',
        '다 된 모습\n그림:copy_canvas',
        *rest,
    )


def week6n(weeks):
    # 12/13 밤 점검: 12/15 블록 전부를 12/12 새 형식(목적 · 넣을 곳 · 할 일 3개 이하 · 다 된 모습 그림 · 따라 하는 조작만 자세히)으로.
    # ‘시험 추가 화면’ → 화면 목록 표 이름 ‘올리기’(테스트 화면 A: 날짜 · 내용 · 답지 사진, 사진이나 내용 중 하나 + 날짜가 있어야 올리기가 켜짐).
    # 22:00 AI: ‘FigJam 화면 목록 · 상태 표’ → 12/12 AI 초안 표 그림(시트 사례 요약 ‘해결안 후보’ 칸 링크). 표 고치기는 AI, 형진 님은 판단만.
    # 기록 칸(chk · 기입표 단계 이름 ‘실제로 생기나’ · AP.REC)은 그대로.
    import aiplan as AP
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    f = find('2026-12-15', '08:00')
    f.title = '올리기 화면 칸 · 안내 문구 다듬기 (A · B 공통)'
    f.why = '선생님이 올리기 화면에서 무엇을 넣어야 하는지, 버튼이 왜 안 눌리는지 몰라 멈추지 않게 한다. 12/17 테스트 전에 문구 때문에 생기는 멈춤을 먼저 없앤다.'
    f.purpose_label = '목적'
    f.place = '포트폴리오 › 사례 페이지 › 9 해결안 (와이어 다듬기 전후)'
    f.steps = (
        '① W3C 문서에서 칸 이름, 꼭 넣을 칸 표시, 안내 문구 부분만 읽는다. 코드는 건너뛴다(20분).\n'
        '② A-올리기를 복제해 ‘고치기 전’으로 옆에 두고, 원래 화면을 고친다. 칸마다 이름을 칸 위에 달고, 사진이나 내용 중 하나는 꼭 넣어야 한다는 안내와 올리기 버튼이 꺼져 있을 때 이유를 한 줄씩 보이게 한다(60분).\n'
        '③ A-올리기-실패 문구를 ‘무엇이 안 됐는지 + 어떻게 하면 되는지’로 고치고, B-올리기 · B-올리기-실패도 글자만 똑같이 고친다. 두 화면 사이에 바뀐 곳과 이유를 적는다(40분).',
        '다 된 모습\n그림:form_fix_done',
        '용어: 플레이스홀더(placeholder)는 칸 안에 흐리게 보이는 예시 글자다. 입력을 시작하면 사라지기 때문에 칸 이름 대신 쓰면 안 된다.',
        'Figma 조작 (따라 하기)\n' + ST(['①', '고치기 전 복사본 (5분)', '어디: Figma › CASE01 디자인 › 와이어 A 섹션'
                ' ¶ A-올리기 Frame 이름을 클릭해 선택 → Ctrl+D → 복제본을 섹션 밖 오른쪽 빈 곳으로 끌기'
                ' ¶ 레이어 패널에서 복제본 이름 더블클릭 → A-올리기-고치기 전 → Enter'
                ' ¶ 왜: 원래 A-올리기에 걸린 연결(파란 화살표)을 그대로 두려고 복제본을 ‘전’으로 쓴다'],
           ['②', '칸 이름 · 안내 줄 (55분)', '어디: 원래 A-올리기 Frame'
                ' ¶ 칸 이름: T → 칸 바로 위 클릭 → 날짜 · 내용 · 답지 사진 입력 → Esc (글자 크기는 칸 글자보다 작게)'
                ' ¶ 칸 위 이름이 Auto layout 안에 들어가면 파란 가로선이 칸 위에 보일 때 놓는다. 엉뚱한 곳에 들어가면 레이어 패널에서 칸 바로 위로 끌어 옮긴다'
                ' ¶ 꼭 넣을 것: 내용 칸 위에 T로 ‘사진이나 내용 중 하나는 꼭 넣어 주세요’ → 오른쪽 Fill 칸 색 → DC2626(빨강)'
                ' ¶ 버튼 안내: 올리기 버튼 바로 위에 T로 ‘사진이나 내용을 넣으면 올릴 수 있어요’'
                ' ¶ 칸마다 이름이 위에 보이고, 빨간 안내 한 줄과 버튼 위 안내가 있으면 성공'],
           ['③', '실패 문구 · B에 똑같이 (40분)', '어디: A-올리기-실패 → 와이어 B 섹션'
                ' ¶ A-올리기-실패 안 문구 더블클릭 → ‘사진을 올리지 못했어요. 인터넷 연결을 확인하고 다시 올려 주세요’'
                ' ¶ B-올리기 · B-올리기-실패도 같은 글자로 고친다. Frame을 지우고 다시 복제하면 연결이 끊기니 글자만 고친다'
                ' ¶ T로 두 화면(고치기 전 · 고친 뒤) 사이에 ‘바뀐 곳 → 이유’를 네 줄 적는다'
                ' ¶ 그림:form_fix_done']),
    )
    f.out = '와이어 A · B 올리기 화면 수정 · 전후 메모'

    p = find('2026-12-15', '10:10')
    p.title = '선생님 확인 준비 (과업 · 질문 · 폰에서 열기)'
    p.why = '오후 5분 확인에서 “좋네요” 같은 인상 말고, 선생님이 실제로 어디서 멈추는지를 보려고 과업과 질문을 미리 정해 둔다.'
    p.purpose_label = '목적'
    p.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (12/17 테스트 전 빠른 확인)'
    p.steps = (
        '① 과업 한 문장을 정한다. 예를 들어 “오늘 TPG 단어 시험 답지를 여기서 올린다고 생각하고 눌러 주세요”처럼 쓰고, E 선생님은 A안 먼저, A 선생님은 B안 먼저 보여 드린다(15분).\n'
        '② 물을 것 세 개를 폰 메모에 적는다. “어디서 멈칫하셨어요?”와 “지금 쓰시는 앱과 비교하면 어떠세요?”는 해 보신 뒤에 묻고, “둘 중 어느 쪽을 쓰시겠어요? 왜요?”는 맨 마지막에 한 번만 묻는다(20분).\n'
        '③ 와이어 A · B 프로토타입이 폰에서 열리는지 확인한다. 안 열리면 노트북 화면으로 보여 드린다(15분).',
        '다 된 모습\n그림:check_prep_done',
        '용어: 과업(task)은 “이걸 해 주세요” 하고 맡기는 일 하나다. 화면을 설명하지 않고 과업만 드려야 선생님이 혼자 어디서 막히는지 보인다.',
        'Figma 조작 (따라 하기)\n' + ST(['①', '프로토타입 링크 (10분)', '어디: Figma › CASE01 디자인'
                ' ¶ 캔버스 빈 곳을 한 번 클릭해 선택을 푼다 → 위 도구 막대 Present(▷)'
                ' ¶ 새 탭의 Present 화면 오른쪽 위 Share prototype → 공유 창에서 Copy link'
                ' ¶ 공유 창 접근 칸이 링크가 있는 누구나 볼 수 있게 되어 있는지 본다(안 되어 있으면 폰에서 로그인을 요구한다. 칸 이름은 확인 필요)'],
           ['②', '폰에서 열기 (5분)', '어디: 카카오톡 나와의 채팅'
                ' ¶ 복사한 링크를 붙여 보내고 폰에서 연다'
                ' ¶ 왼쪽 위 메뉴의 Flows에서 답지 올리기(A)와 B 답지 올리기를 각각 골라 첫 화면이 뜨면 성공']),
    )

    c = find('2026-12-15', '13:30')
    c.why = '화면을 더 다듬기 전에 실제 선생님이 A · B에서 어디서 멈추는지 직접 본다. 12/17 테스트 전에 크게 막히는 곳을 고칠 수 있다.'
    c.purpose_label = '목적'
    c.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (빠른 확인)'
    c.steps = (
        '① 오전에 정한 과업 문장을 읽어 드리고, 끝날 때까지 말없이 본다. 멈춘 곳에는 [멈춤], 하신 말은 따옴표로 그대로 메모한다(각 3분).\n'
        '② 오전에 정한 질문을 순서대로 묻는다(각 2분).\n'
        '③ 끝나고 10분 안에 메모를 가설 탭 핵심 발견 표 맨 아래에 한 줄씩 옮긴다. 본 것과 내 생각은 섞지 않는다.',
        '다 된 모습\n그림:quick_check_note',
    )

    a = find('2026-12-15', '22:00')
    a.why = '사진 올리기 실패나 같은 시험을 두 번 올리는 것처럼 드물게 생기는 경우는 그릴 때 빠뜨리기 쉽다. AI로 후보를 넓게 찾고, 실제로 생기는지는 조사 기록으로 판단한다.'
    a.purpose_label = '목적'
    a.place = '포트폴리오 › 사례 페이지 › 9 해결안 (나중에 11 디자인 · 개발 전달의 상태 목록)'
    a.steps = (
        '① 화면 목록 · 상태 표 그림과 바뀐 흐름 A · B 그림을 AI 채팅에 붙이고, 아래 요청문으로 빠진 예외를 찾는다. 그림은 시트 사례 요약 ‘해결안 후보’ 칸의 링크에 있다(10분).\n'
        '② AI가 낸 예외마다 인터뷰 기록과 가설 탭을 보고 ‘일어남 · 드묾 · 근거 없음’ 중 하나로 판단해 아래 기입표에 적는다(25분).\n'
        '③ ‘일어남’만 골라 채팅에 보내면 AI가 화면 목록 표에 더한다. 와이어에 없는 상태 화면은 12/20 남은 화면 때 그린다. 마지막으로 AI 활용 기록을 적는다(15분).',
        '다 된 모습\n그림:edge_case_done',
        AP.S(1, '예외 찾기', 10, 'AI 채팅창',
             '그림을 붙이기 전에 학원 · 학생 이름은 가린다',
             AP.P('아래 화면 목록 · 상태 표와 흐름 그림에서 빠진 예외를 찾아 표로 정리해 줘. 표 칸은 예외, 언제 생기나, 사용자에게 보여야 할 것. 예: 사진 올리기 실패, 같은 시험 두 번 올림, 반을 잘못 고름, 인터넷 끊김.')),
        AP.S(2, '실제로 생기나', 25, '시트 인터뷰 기록 · 가설 탭',
             AP.T(['예외', '시트에서 확인', '판단'], ['같은 시험 두 번 올림', '', ''], ['반을 잘못 고름', '', '']),
             '판단은 일어남(근거 줄), 드묾, 근거 없음 중 하나'),
        AP.REC('빠진 예외 찾기', '학원 앱에 없는 ‘결제 실패’를 넣음', '시트에 근거가 없어 뺌', '1번 · 0번 · 45분'),
    )


def week6o(weeks):
    # 12/14 밤 점검: 12/16 블록 전부를 12/12 새 형식(목적 · 넣을 곳 · 할 일 3개 이하 · 다 된 모습 그림 · 따라 하는 조작만 자세히)으로.
    # 08:00 테스트 계획: 12/15 확인 준비와 겹치는 과업 · 질문은 ‘어제 것을 고쳐 확정’으로. 시트 기록 표는 형진 님이 직접 만들지 않고 AI에게 맡기고 칸만 확인
    #   (12/12 형진 님: 표 · 그림 작업은 AI, 판단만 / 시트가 복잡해서 싫어함). 12/17 이후 블록이 가리키는 이름 ‘A · B 테스트 표’는 그대로 둔다.
    # 22:00 29CM 상품 상세: 공통 ③ · ④대로 하면 아래 구매 바가 화면 아래에 붙지 않고, 가격 묶음은 ‘두 번 이상 나오는 것’이 아니다 → PRICE_ROWS.
    # 12/15 13:30: 제목에 ‘가설’이 들어가 엉뚱한 ‘가설 표’ 기입표가 붙어 있었다 → no_out(기록은 시트 핵심 발견 줄).
    # 기록 칸 라벨(chk)은 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    find('2026-12-15', '13:30').no_out = True

    _day(weeks, '2026-12-16').title = '테스트 계획 · 파일럿'
    tp = find('2026-12-16', '08:00')
    tp.why = '12/17 · 18 선생님 테스트에서 A와 B를 같은 조건으로 재야 12/19에 숫자로 한 안을 고를 수 있다. 무엇을 잴지 미리 정하지 않으면 테스트가 “좋네요”로 끝난다.'
    tp.purpose_label = '목적'
    tp.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트 방법 한 단락)'
    tp.steps = (
        '① 어제 빠른 확인 메모를 보고 과업 문장을 두 개로 확정한다. 과업 1은 오늘 낸 단어 시험 답지 올리기, 과업 2는 이미 올렸는지 확인하고 빠진 반 하나 더 올리기다. 어제 선생님이 되물은 말이 있으면 그 부분을 고치고, 문장에는 버튼 이름을 넣지 않는다(40분).\n'
        '② E · A 선생님이 아닌 선생님 세 분(T1 · T2 · T3)께 12/17 · 18 13:30에 10분씩 부탁하고, A와 B를 보는 순서를 사람마다 바꿔 정한다(30분).\n'
        '③ 채팅에 “A · B 테스트 기록 표 만들어 줘”라고 보내면 AI가 시트 인터뷰 기록 탭 맨 아래에 표를 만든다. 형진 님은 칸이 걸린 시간, 멈춘 곳, 도움 없이 끝냈나, 한 말 네 가지인지만 확인한다(20분).',
        '다 된 모습\n그림:test_plan_done',
        '용어: 멈춘 곳은 5초 넘게 손이 멈추거나, 앞 화면으로 되돌아가거나, “이거 어디 눌러요?”처럼 물은 곳이다. 전후 비교 탭의 과업 측정과 같은 기준이라 나중에 숫자를 나란히 놓을 수 있다.',
        '과업 문장 예\n'
        '좋은 예: “오늘 TPG 단어 시험 답지를 올려 주세요.”\n'
        '나쁜 예: “＋ 버튼을 눌러 시험을 추가해 주세요.” 버튼 이름을 알려 주면 선생님이 혼자 찾는 모습을 볼 수 없다.',
    )
    tp.out = '테스트 계획 메모 · 시트 A · B 테스트 표'

    pl = find('2026-12-16', '10:10')
    pl.title = '파일럿 (테스트 한 번 미리 해 보기)'
    pl.why = '진짜 테스트는 선생님 한 분당 한 번뿐이라 과업 문장이 헷갈리거나 10분을 넘기면 다시 할 수 없다. 먼저 한 사람에게 해 보고 문장과 시간을 고친다.'
    pl.purpose_label = '목적'
    pl.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (파일럿으로 고친 점 한 줄)'
    pl.steps = (
        '① 가족이나 지인 한 명에게 폰으로 프로토타입을 열어 주고 과업 1 · 2를 시킨다. 오전에 정한 대로 시간과 멈춘 곳을 재고, 해 줄 사람이 없으면 처음 보는 사람이라 생각하고 직접 해 본다(25분).\n'
        '② 상대가 과업 문장을 되물은 곳은 문장이 헷갈린 곳이니 고치고, 10분을 넘겼으면 질문을 하나 줄인다(20분).\n'
        '③ 고친 점을 테스트 계획 메모 맨 아래에 “무엇을 → 왜” 한 줄로 남긴다. 사례 페이지에 파일럿으로 고친 점으로 그대로 쓴다(5분).',
        '다 된 모습\n그림:pilot_done',
        '용어: 파일럿(pilot)은 진짜 테스트 전에 한 번 미리 해 보는 연습 테스트다. 화면이 아니라 과업 문장과 진행 순서를 점검하는 게 목적이다.',
    )

    cp = find('2026-12-16', '22:00')
    cp.purpose_label = '목적'
    cp.place = '연습용 (포트폴리오에는 넣지 않음)'
    cp.why = '잘 만든 쇼핑 앱 상세 화면을 같은 값으로 다시 만들면 Figma 조작이 손에 붙고, 큰 사진 아래 정보 순서와 할인 가격 표시, 아래 고정 버튼 같은 규칙을 몸으로 익힌다.'
    rest = [s for s in cp.steps if isinstance(s, str) and (s.startswith('순서표') or s.startswith('결과 기록') or s.startswith('막히면'))]
    assert len(rest) == 3
    ls = rest[0].split('\n')
    i3 = next(k for k, l in enumerate(ls) if l.startswith('| ③ |'))
    i4 = next(k for k, l in enumerate(ls) if l.startswith('| ④ |'))
    assert i4 == i3 + 1
    ls[i3:i4 + 1] = [T(['a', 'b', 'c'], r).split('\n')[1] for r in PRICE_ROWS('상품 상세')]
    rest[0] = '\n'.join(ls).replace('순서표', 'Figma 조작 (따라 하기)', 1)
    cp.steps = (
        '① 29CM ‘상품 상세’ 화면을 캡처해 Figma에 놓고, 여백과 간격, 글자 크기를 잰다.\n'
        '② 할인율과 판매가, 원래 가격을 한 줄로 묶은 가격 부품과 아래 구매 바를 만들고, 큰 사진 아래에 정보를 쌓아 화면을 똑같이 만든다.\n'
        '③ 내 화면을 캡처 위에 50%로 겹쳐 보고, 다른 곳을 고친 뒤 아래 표에 원본과 내 값을 적는다.',
        '다 된 모습\n그림:copy_canvas',
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['상품 상세-기본', 'Vertical ↓ · Gap 0', '390', '844', 'product-image · content · bottom-bar'],
            ['product-image (사각형)', '–', 'Fill', '잰 사진 높이', '사진 자리'],
            ['content', 'Vertical ↓', 'Fill', 'Fill', '브랜드 · 상품 이름 글자 · price'],
            ['price (부품)', 'Horizontal → · 아래쪽 정렬', 'Hug', 'Hug', '할인율 · 판매가 · 원래 가격 글자'],
            ['bottom-bar', 'Horizontal → · 가운데 정렬', 'Fill', 'Hug', 'icon · button(W Fill)']),
        *rest,
    )


# 12/14 밤 점검: 29CM 상품 상세 = 위 큰 사진 · 가운데 브랜드 · 이름 · 가격 묶음(할인율 · 판매가 · 원래 가격) · 맨 아래 고정 바(하트 · 구매하기)
def PRICE_ROWS(screen):
    return [
      ['③-1', '가격 묶음 부품 price', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ T → 빈 곳 클릭 → 캡처의 할인율(예: 20%) 입력 → Esc → Fill 칸 → I(스포이트) → 캡처 할인율 글자색 클릭 ¶ 같은 방법으로 판매가 글자(Typography 칸 굵기 → Bold)와 원래 가격 글자(Fill → I로 캡처의 회색)를 만든다 ¶ 원래 가격에 취소선: 글자 선택 → Typography 칸 오른쪽 Type settings 아이콘 → Decoration 줄 → Strikethrough (메뉴 이름은 확인 필요) ¶ 왼쪽부터 할인율 · 판매가 · 원래 가격 순서로 놓였는지 본다(Auto layout은 놓인 순서대로 묶는다) ¶ 셋 Shift+클릭 → Shift+A → Auto layout 칸 방향 → Horizontal(→) · Gap 칸 → 잰 간격 ¶ 정렬 상자(점 9개) 아래 가운데 점 → 크기가 다른 글자들의 아랫줄이 맞는다 ¶ 감싼 Frame 이름 더블클릭 → price → Ctrl+Alt+K(Create component) ¶ 빨간 할인율, 굵은 판매가, 줄 그은 회색 원래 가격이 한 줄이고 레이어 패널 price 앞이 ◆이면 성공 (8분)'],
      ['③-2', '아래 구매 바 bottom-bar', '어디: 캔버스 › price 아래 빈 곳 ¶ T → 구매하기 입력 → Esc → 글자 선택한 채 Shift+A → 감싼 Frame 이름 더블클릭 → button ¶ button Fill 칸 + → I → 캡처 버튼 바탕색 · 글자 Fill → I → 캡처 버튼 글자색 · Padding 칸 → 잰 버튼 안쪽 여백 ¶ 정렬 상자 가운데 점 → 글자가 버튼 가운데로 ¶ O → Shift 누른 채 끌어 원 → W · H 칸 24 → 레이어 이름 더블클릭 → icon (하트 자리) → button 왼쪽에 놓기 ¶ icon · button Shift+클릭 → Shift+A → 방향 Horizontal(→) · Gap 칸 → 잰 간격 · 정렬 상자 가운데 점 · Padding 칸 → 캡처 바의 여백 ¶ 감싼 Frame 이름 더블클릭 → bottom-bar ¶ button 선택 → W 칸 ▾ → Fill container ¶ 왜: 버튼이 남는 폭을 다 차지해서 하트 옆으로 길게 늘어난다 ¶ 왼쪽 하트 자리, 오른쪽에 넓은 구매하기 버튼이 보이면 성공 (7분)'],
      ['④-1', '화면 Frame · 사진 자리', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ Frame 이름 더블클릭 → {screen}-기본 → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 0 · Padding 칸 0 ¶ R → Frame 안 맨 위를 끌어 사각형 → W 칸 ▾ → Fill container · H 칸 → 캡처에서 R로 잰 사진 높이 ¶ 사각형 이름 더블클릭 → product-image → Enter ¶ 화면 맨 위에 폭 가득 회색 사진 자리가 보이면 성공 (5분)'],
      ['④-2', 'content · bottom-bar 넣기', f'어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ T로 캡처 사진 아래 글자를 위에서부터 만든다: 브랜드 이름 → 상품 이름 ¶ Assets에서 ◆ price를 상품 이름 아래에 끌어 놓기 ¶ 브랜드 · 상품 이름 · price Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 잰 줄 사이 · Padding 칸 좌우 → ②에서 잰 좌우 여백 ¶ 감싼 Frame 이름 더블클릭 → content ¶ content를 {screen}-기본 안 product-image 아래 파란 가로선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container ¶ 왜: content가 남는 높이를 다 차지해서 bottom-bar가 화면 맨 아래에 붙는다 ¶ ③-2의 bottom-bar를 content 아래 파란 가로선에서 놓기 → W 칸 ▾ → Fill container ¶ 잘못 들어갔으면 레이어 패널에서 bottom-bar를 {screen}-기본 안 맨 아래로 끌기 ¶ 쿠폰 · 배송 · 리뷰 줄은 시간이 남을 때만 content에 더한다 ¶ 위에서부터 사진 → 브랜드 · 이름 · 가격 → 맨 아래 구매하기 바 순서면 성공 (12분)'],
    ]


def week7a(weeks):
    # 12/15 00:05 형진 님 결정(‘따라 만들기만 테스트 뒤로’): 와이어 A만 끝났고 A 프로토타입 · B는 아직.
    # 12/15 22:00(AI 예외 찾기) → A 프로토타입 연결, 12/16 22:00(따라 만들기 9) → B 만들기형 3장 · 연결.
    # 옮긴 블록: AI 예외 찾기 → 12/19 22:00, 따라 만들기 8(12/14 못 함) → 12/20 16:00, 따라 만들기 9 → 12/20 17:10 (모두 extra, 주간 시간 계산에서 뺌).
    # 테스트(12/17 · 18) · A/B 결정(12/19) · 출시(1/8) 날짜는 그대로. 테스트 과업 · 질문은 12/15 10:10 · 12/16 08:00에 이미 있어 새로 넣지 않는다.
    # 12/14 22:00 원래 블록은 지난 기록이라 그대로 둔다(복사본만 옮김). 화면 이름은 형진 님 실제 와이어 A(시험 목록 · 시험 추가 · 올리기 · 재시험 창 · 반 설정).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def move(date, t, new_date, new_t):
        b = find(date, t)
        c = copy.deepcopy(b); c.t = new_t
        c.when = f'{date[5:]} {t}'          # 기입표(forms2)는 원래 날짜 키를 따라간다
        c.extra = True
        c.note = (f'원래 {date[5:].replace("-", "/")} {t} 블록이다. 12/15 일정 조정(A 프로토타입 · B 먼저)으로 옮겼다.' + (' ' + c.note if c.note else '')).strip()
        if hasattr(c, 'bid'): del c.bid
        _day(weeks, new_date).blocks.append(c)
        return c

    move('2026-12-15', '22:00', '2026-12-19', '22:00-23:00')
    move('2026-12-14', '22:00', '2026-12-20', '16:00-17:00')
    move('2026-12-16', '22:00', '2026-12-20', '17:10-18:10')

    a = _new('22:00-23:00', '제작', 'A안 프로토타입 연결 (시험 목록 → 시험 추가 → 올리기)', [], [
        '① 와이어 A의 시험 목록 화면에 흐름 시작점 ‘답지 올리기’를 만들고, 시험 목록 → 시험 추가 → 올리기 순서로 잇는다(30분).\n'
        '② 재시험 버튼은 재시험 창이 화면 위에 뜨게(Open overlay), 반 설정 버튼은 반 설정 화면으로 잇는다. 화면마다 ‹ 뒤로도 앞 화면에 잇는다(15분).\n'
        '③ Present로 처음부터 끝까지 눌러 보고, 멈추는 곳이 있으면 빠진 연결을 잇는다(15분).',
        '다 된 모습\n그림:proto_a_real_done',
        '용어: 프로토타입은 그린 화면을 눌러 넘어가게 이은 것이다. 흐름(Flow)은 시작 화면 하나에서 출발하는 연결 묶음이고, Present 화면 왼쪽 목록에 이름으로 보인다.',
        '오늘 상황: 와이어 A는 다 그렸다(12/14). 화면 이름은 내 파일에 있는 이름 그대로 쓴다. 아래 표의 이름과 다르면 내 파일 이름을 따른다.',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '시작점 (5분)', '어디: Figma › CASE01 디자인 › 와이어 A 섹션 · 오른쪽 패널 맨 위 Prototype 탭'
                ' ¶ 캔버스에서 시험 목록 Frame 이름을 클릭해 선택 → 오른쪽 패널 맨 위 Design 옆 Prototype 탭 클릭'
                ' ¶ Flow starting point 줄 오른쪽 + 클릭 → 생긴 Flow 1 이름 더블클릭 → 답지 올리기 → Enter'
                ' ¶ 시험 목록 위에 파란 이름표 ‘답지 올리기’가 보이면 성공 ¶ 그림:proto_start_example'],
            ['②', '앞으로 잇기 (25분)', '어디: Prototype 탭이 켜진 캔버스'
                ' ¶ 시험 목록에서 누를 상자(예: TPG 줄의 ＋)를 클릭해 선택 → 오른쪽 끝에 파란 동그라미 + 가 생긴다'
                ' ¶ + 를 누른 채 시험 추가 Frame까지 끌어 놓으면 파란 화살표가 생긴다'
                ' ¶ 뜨는 Interaction 창에서 Trigger 칸 On click · Action 칸 Navigate to · 도착 Frame 이름만 확인하고 창 밖 빈 곳 클릭'
                ' ¶ 같은 방법으로 시험 추가의 다음(또는 올리기) 버튼 → 올리기 Frame'
                ' ¶ 화면마다 ‹ 상자를 선택 → + 를 앞 화면 Frame으로 끌어 놓기'
                ' ¶ 시험 목록부터 올리기까지 파란 화살표가 끊기지 않으면 성공 ¶ 그림:proto_link_example'],
            ['③', '재시험 창 · 반 설정 (15분)', '어디: 같은 캔버스'
                ' ¶ 시험 목록의 재시험 버튼 선택 → + 를 재시험 창 Frame으로 끌어 놓기'
                ' ¶ Interaction 창 Action 칸 Navigate to ▾ → Open overlay → Position 칸 Center → Close when clicking outside 체크'
                ' ¶ 재시험 창의 취소 버튼 선택 → 오른쪽 Interactions 칸 + → On click → Action 칸 Close overlay'
                ' ¶ 시험 목록의 반 설정 버튼 → + 를 반 설정 Frame으로 끌어 놓기(Navigate to) → 반 설정의 ‹ 는 시험 목록으로'
                ' ¶ 재시험 창으로 가는 화살표와 반 설정으로 가는 화살표가 보이면 성공 ¶ 그림:overlay_link_example'],
            ['④', '눌러 보기 (15분)', '어디: 위 도구 막대 Present(▷)'
                ' ¶ 캔버스 빈 곳을 한 번 클릭해 선택을 풀고 Present를 누르면 새 탭에 Present 화면이 열린다'
                ' ¶ 왼쪽 Flows 목록에서 답지 올리기를 고르고 시험 목록 → 시험 추가 → 올리기, 재시험 창 열고 닫기, 반 설정 다녀오기를 차례로 누른다'
                ' ¶ 빈 곳을 누르면 누를 수 있는 곳에 파란 테두리가 보인다. 멈추는 화면은 연결이 빠진 곳이니 Figma 탭으로 돌아가 잇는다'
                ' ¶ 세 길이 모두 멈추지 않으면 성공 ¶ 그림:proto_present_example']),
    ], '와이어 A 프로토타입(흐름 ‘답지 올리기’)', '시험 목록부터 올리기까지, 재시험 창 열고 닫기, 반 설정 다녀오기가 Present에서 멈추지 않는가.',
       '12/17 · 18 선생님 테스트는 눌러 보는 화면이 있어야 할 수 있다. 와이어 A를 눌러 넘어가게 이어 둔다.', '2026-12-15')
    a.why = '12/17 · 18 선생님 테스트는 눌러 볼 수 있는 화면이 있어야 한다. 그린 와이어 A를 오늘 이어 둔다.'
    a.purpose_label = '목적'
    a.place = '포트폴리오 › 사례 페이지 › 9 해결안 (A안 흐름 그림)'

    bb = _new('22:00-23:00', '제작', 'B안 만들기형 3장 · 연결 (A 컴포넌트 다시 쓰기)', [], [
        '① 와이어 A 옆에 섹션 와이어 B를 만들고, A의 시험 목록을 복제해 B-첫 화면으로 고친다. 올린 시험만 남기고 오른쪽 아래에 ‘＋ 만들기’ 버튼을 둔다(20분).\n'
        '② B-사진 고르기, B-확인(반 · 날짜 고르기 + 올리기) 두 장을 새로 그린다. 상자와 버튼은 A에서 만든 컴포넌트를 Assets에서 끌어 쓴다(25분).\n'
        '③ ＋ 만들기 → 사진 고르기 → 확인 순서로 잇고 흐름 이름을 ‘B 답지 올리기’로 한 뒤, Present로 한 번 끝까지 눌러 본다(15분).',
        '다 된 모습\n그림:b_make_three_done',
        '왜 B를 만드나: 결정 기록 12/11 줄에 “A · B 둘 다 12/17 · 18 선생님 테스트에서 비교하고 12/19에 고른다”고 적었다. A가 낫다는 건 아직 내 판단이고, 선생님이 둘 다 눌러 봐야 “왜 A인가”에 근거가 생긴다.',
        'B에서 A와 다른 건 올리는 순서뿐이다. A는 반 줄의 ＋에서 시작하고(반 → 사진), B는 ＋ 만들기에서 시작한다(사진 → 반 · 날짜). 반 설정 · 재시험 창은 A 것을 같이 쓰니 B에는 그리지 않는다.',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', 'B-첫 화면 (20분)', '어디: Figma › CASE01 디자인 캔버스'
                ' ¶ 아래 도구 막대 Section(Shift+S) → 와이어 A 섹션 오른쪽 빈 곳에 끌기 → 섹션 이름 더블클릭 → 와이어 B'
                ' ¶ 와이어 A의 시험 목록 Frame 이름 클릭 → Ctrl+D → 복제본을 와이어 B 섹션 안으로 끌기 → 레이어 패널에서 이름 더블클릭 → B-첫 화면'
                ' ¶ B-첫 화면 안에서 아직 안 올린 반 줄을 선택 → Delete. 올린 반 줄만 남긴다'
                ' ¶ 오른쪽 아래 버튼: A에서 만든 버튼 컴포넌트를 왼쪽 Assets 탭(Alt+2)에서 끌어 놓고, 글자를 더블클릭해 ＋ 만들기로 바꾼다'
                ' ¶ 와이어 B 섹션 안에 올린 반 줄과 오른쪽 아래 ＋ 만들기가 보이면 성공'],
            ['②', 'B-사진 고르기 · B-확인 (25분)', '어디: 와이어 B 섹션'
                ' ¶ B-첫 화면 Frame 선택 → Ctrl+D 두 번 → 이름을 B-사진 고르기 · B-확인으로 바꾸고 안 내용을 지운다'
                ' ¶ B-사진 고르기: 제목 ‘사진 고르기’ · 찍기 상자 · 최근 사진 큰 회색 상자 · 아래 ‘다음’ 버튼'
                ' ¶ B-확인: 제목 ‘확인’ · 반 고르기 칸(▾) · 날짜 칸(오늘) · 고른 사진 작은 상자 · 아래 ‘올리기’ 버튼'
                ' ¶ 칸과 버튼은 A의 올리기 화면에서 쓴 컴포넌트를 Assets에서 끌어 쓴다(새로 그리지 않는다)'
                ' ¶ B-첫 화면 → B-사진 고르기 → B-확인 순서로 왼쪽부터 놓이면 성공'],
            ['③', '연결 · 눌러 보기 (15분)', '어디: Prototype 탭 → Present(▷)'
                ' ¶ B-첫 화면 Frame 선택 → Flow starting point + → 이름 B 답지 올리기'
                ' ¶ ＋ 만들기 선택 → + 를 B-사진 고르기로 끌기 → 다음 버튼 → B-확인으로 → B-확인의 올리기 → A의 올리기 완료 화면이 있으면 그곳으로, 없으면 B-첫 화면으로'
                ' ¶ 화면마다 ‹ 를 앞 화면으로'
                ' ¶ Present 왼쪽 Flows에서 B 답지 올리기를 골라 끝까지 눌러 멈추지 않으면 성공 ¶ 그림:b_make_three_done']),
    ], '와이어 B 3장 · 흐름 ‘B 답지 올리기’', 'B-첫 화면 → 사진 고르기 → 확인이 Present에서 멈추지 않고, A 컴포넌트를 다시 썼는가.',
       '같은 시험을 A로 한 번, B로 한 번 올려 보게 해야 테스트에서 비교가 된다.', '2026-12-16')
    bb.why = '12/17 · 18 테스트에서 선생님이 같은 시험을 A로 한 번, B로 한 번 올려 봐야 화면 수와 멈춘 곳을 비교할 수 있다.'
    bb.purpose_label = '목적'
    bb.place = '포트폴리오 › 사례 페이지 › 9 해결안 (B안 · A와 비교)'

    for date, nb in (('2026-12-15', a), ('2026-12-16', bb)):
        d = _day(weeks, date)
        for i, b in enumerate(d.blocks):
            if b.t.startswith('22:00'):
                d.blocks[i] = nb; break
        else:
            raise KeyError(date)

    # 오늘(12/15) 낮 블록: 프로토타입 · B가 아직 없을 때 어떻게 하는지 한 줄
    def add_note(date, t, line):
        b = find(date, t)
        st = tuple(b.steps)
        b.steps = (st[0], line) + st[1:]
    f = find('2026-12-15', '08:00')
    f.title = '올리기 화면을 상황별로 만들기 (기본 · 빠짐 · 실패 · 완료)'
    f.why = '선생님은 넣을 것을 빠뜨리거나 인터넷이 끊겼을 때 무엇을 해야 할지 몰라 멈춘다. 12/17 테스트 전에 상황마다 보일 화면을 정해 둔다.'
    f.purpose_label = '목적'
    f.place = '포트폴리오 › 사례 페이지 › 9 해결안 (올리기 화면 상태)'
    f.steps = (
        '① 와이어 A의 올리기 화면을 ‘올리기-기본’으로 다듬는다. 칸마다 이름이 위에 있게 하고, 버튼 위에 버튼이 언제 켜지는지 한 줄 쓴다(40분).\n'
        '② 올리기-기본을 복제해 ‘올리기-빠짐’ · ‘올리기-실패’ · ‘올리기-완료’를 오른쪽에 나란히 만든다. 화면마다 바꿀 것은 아래 표대로(60분).\n'
        '③ 네 장을 왼쪽부터 다시 보고, 문구가 “무엇이 안 됐나 + 어떻게 하면 되나”인지 확인한다(20분).',
        '다 된 모습\n그림:upload_states_example',
        '화면마다 바꿀 것\n' + T(['화면', '이렇게 만든다'],
            ['올리기-기본 (처음 연 화면)', '칸 위 이름: 날짜 · 내용 · 답지 사진. 버튼 위 회색 한 줄: 사진이나 내용을 넣으면 올릴 수 있어요. 올리기 버튼은 흐리게'],
            ['올리기-빠짐 (사진 · 내용 둘 다 없이 올리기를 눌렀을 때)', '내용 칸 · 사진 칸 테두리를 빨강(DC2626)으로. 그 아래 빨간 한 줄: 사진이나 내용 중 하나는 꼭 넣어 주세요'],
            ['올리기-실패 (인터넷이 끊겨 못 올렸을 때)', '맨 위 빨간 바탕 한 줄: 사진을 올리지 못했어요. 인터넷 연결을 확인하고 다시 올려 주세요. 넣은 사진은 그대로 둔다. 버튼 글자: 다시 올리기'],
            ['올리기-완료 (다 올렸을 때)', '제목: TPG 답지를 올렸어요. 버튼: 시험 목록으로']),
        '이미 만든 화면이 있으면(12/14 와이어 A에 실패 · 완료 화면을 만들었으면) 새로 만들지 않고 위 표대로 글자만 맞춘다. 화면 이름은 내 파일 규칙(화면-상태) 그대로 쓴다.',
        'B는 내일(12/16 밤) A를 복제해서 만들기 때문에 오늘 고친 것이 그대로 따라간다. 오늘은 A만 한다.',
        'Figma에서 하는 것\n' + ST(
            ['①', '복제 · 이름', '올리기 Frame 이름을 클릭해 선택 → Ctrl+D → 복제본을 오른쪽으로 끌기 ¶ 레이어 패널에서 이름 더블클릭 → 올리기-빠짐 ¶ 실패 · 완료도 같은 방법'],
            ['②', '빨간 테두리', '칸 상자 선택 → 오른쪽 Design 패널 Stroke 칸 + → 색 칸에 DC2626 → 굵기 1.5'],
            ['③', '빨간 안내 줄', 'T → 칸 바로 아래 클릭 → 문구 입력 → Esc → Fill 칸 색 → DC2626 ¶ Auto layout 안이라 파란 가로선이 칸 아래에 보일 때 놓는다']),
    )
    f.out = '와이어 A 올리기 화면 4장 (기본 · 빠짐 · 실패 · 완료)'
    add_note('2026-12-15', '10:10', '오늘 상황: A 프로토타입은 오늘 밤, B는 12/16 밤에 만든다. ③ 폰에서 열기는 A 와이어 화면(Figma 앱이나 노트북)으로 확인만 하고, 프로토타입 링크는 12/17 아침 테스트 준비 때 다시 확인한다.')
    add_note('2026-12-15', '13:30', '오늘 상황: 아직 눌러 넘어가는 화면이 없다. A 와이어 화면을 폰이나 노트북으로 한 장씩 넘겨 보여 드리고 “여기서 무엇을 누르시겠어요?”로 묻는다. B는 12/17 테스트에서 처음 보여 드린다.')


def week7b(weeks):
    # 12/15 밤 점검. 12/16 10:10 파일럿: B는 그날 22:00에 만들어서 오전에는 A 프로토타입만 있다 → A로만 해 보게.
    # 12/17 블록 전부를 12/12 새 형식으로(목적 · 넣을 곳 · 할 일 3개 이하 · 다 된 모습 그림). 근무 중 세션 · AI 블록 시간은 그대로, 기록 칸 라벨(chk)도 그대로.
    # 하루 제목 ‘To-be 흐름 A·B’는 12/7 당기기 전 옛 이름 → 테스트 1일차.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    pl = find('2026-12-16', '10:10')
    st = list(pl.steps)
    old = '① 가족이나 지인 한 명에게 폰으로 프로토타입을 열어 주고 과업 1 · 2를 시킨다.'
    assert old in st[0]
    st[0] = st[0].replace(old, '① 가족이나 지인 한 명에게 폰으로 A 프로토타입을 열어 주고 과업 1 · 2를 시킨다. B는 오늘 밤에 만드니 파일럿은 A로만 한다.')
    pl.steps = tuple(st)

    _day(weeks, '2026-12-17').title = 'A · B 테스트 1일차 (T1 · T2)'

    pr = find('2026-12-17', '08:00')
    pr.title = '테스트 준비 마무리 (A · B 끝까지 눌러 보기)'
    pr.purpose_label = '목적'
    pr.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트 방법 단락)'
    pr.why = '오후 테스트에서 프로토타입이 중간에 멈추거나 A와 B 문구가 다르면, 선생님이 막힌 게 화면 때문인지 연결 실수 때문인지 알 수 없어 결과를 쓸 수 없다.'
    pr.steps = (
        '① A 흐름 ‘답지 올리기’와 B 흐름 ‘B 답지 올리기’로 과업 1 · 2를 처음부터 끝까지 눌러 보고, 멈추는 곳은 연결을 다시 잇는다. 어젯밤 B를 다 못 만들었으면 이 시간에 마저 만든다(60분).\n'
        '② A와 B에서 같은 것을 가리키는 말이 같은지 본다. 예를 들어 A는 ‘답지 사진’인데 B는 ‘답안 이미지’라면 둘 다 ‘답지 사진’으로 맞춘다. 문구가 다르면 비교가 안 된다(60분).\n'
        '③ 휴대폰에서 두 흐름이 열리는지 확인하고, 어제 파일럿에서 고친 과업 문장과 보는 순서(T1 A → B, T2 B → A)를 휴대폰 메모 한 장에 옮긴다. 휴대폰에서 안 열리면 노트북을 충전해 둔다(50분).',
        '다 된 모습\n그림:test_ready_done',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '흐름 골라 눌러 보기', '어디: Figma › CASE01 디자인 · 위 도구 막대 Present(▷)'
                ' ¶ 캔버스 빈 곳을 한 번 클릭해 선택을 풀고 Present → 새 탭이 열린다'
                ' ¶ 왼쪽 Flows 목록에서 답지 올리기를 골라 과업 1 · 2를 누르고, 다음에 B 답지 올리기를 골라 같은 과업을 누른다'
                ' ¶ 빈 곳을 누르면 누를 수 있는 곳에 파란 테두리가 보인다. 아무 데도 안 넘어가는 화면이 연결이 빠진 곳이다'
                ' ¶ 두 흐름 모두 마지막 화면까지 가면 성공'],
            ['②', '빠진 연결 잇기', '어디: Figma 탭 · 오른쪽 패널 Prototype 탭'
                ' ¶ 멈춘 화면에서 누를 버튼을 선택 → 오른쪽 끝 파란 동그라미 + 를 다음 화면 Frame까지 끌어 놓기'
                ' ¶ Interaction 창에서 Trigger 칸 On click, Action 칸 Navigate to인지만 확인하고 창 밖 빈 곳 클릭'
                ' ¶ Present 탭으로 돌아가 R(처음부터 다시)로 다시 눌러 본다'],
            ['③', '휴대폰에서 열기', '어디: Figma 오른쪽 위 Share 버튼'
                ' ¶ Present 화면 오른쪽 위 Share prototype → Copy link → 휴대폰 메신저 ‘나에게 보내기’로 보낸다'
                ' ¶ 휴대폰에서 링크를 열어 두 흐름이 눌리면 성공 (메뉴 이름은 확인 필요)']),
    )
    pr.out = '끝까지 눌리는 A · B와 테스트 메모 한 장'

    t1 = find('2026-12-17', '13:30')
    t1.purpose_label = '목적'
    t1.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (T1 · T2 결과)'
    t1.why = 'A와 B 중 어느 쪽이 선생님에게 실제로 덜 막히는지 걸린 시간과 멈춘 곳으로 확인한다. 12/19에 한 안을 고를 근거가 된다.'
    t1.steps = (
        '① 시작할 때 “이름 없이 메모만 할게요. 녹음은 안 하고, 앱을 시험하는 거라 틀려도 괜찮아요”라고 말씀드리고 허락을 받는다.\n'
        '② 과업 문장을 읽어 드리고, T1은 A → B, T2는 B → A 순서로 하게 한다. 묻지 않고 지켜보면서 시작 · 끝 시각, 멈춘 곳은 [멈춤], 한 말은 “따옴표”로 적는다(한 사람 7분).\n'
        '③ “둘 중 어느 쪽이 더 편하셨어요? 왜요?” 하나만 묻고, 끝나고 10분 안에 시트 A · B 테스트 표에 옮긴다.',
        '다 된 모습\n그림:test_day1_done',
        '용어: 멈춘 곳은 5초 넘게 손이 멈추거나, 앞 화면으로 되돌아가거나, “이거 어디 눌러요?”처럼 물은 곳이다. 선생님이 물으면 바로 알려 드리지 말고 “어디일 것 같으세요?”로 되묻는다.',
    )

    ai = find('2026-12-17', '22:00')
    ai.purpose_label = '목적'
    ai.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (AI로 해석을 점검한 점)'
    ai.why = '테스트를 직접 한 사람은 원하는 결과 쪽으로 읽기 쉽다. AI에게 반대로 읽게 하고, 받아들일지는 기록을 다시 보고 내가 정한다.'
    keep = [s for s in ai.steps if isinstance(s, str) and s.startswith('기록 (')]
    assert len(keep) == 1
    ai.steps = (
        '① 시트 A · B 테스트 표에서 T1 · T2 줄을 복사해 학원 · 학생 이름을 지우고, 아래 요청문과 함께 AI 채팅창에 붙여 넣는다(15분).\n'
        '② AI 지적마다 기록 원문을 다시 읽는다. 맞으면 그 결론을 ‘아직 모름’으로 두고 내일 T3 결과와 같이 보며, 기록과 다르면 기각하고 이유를 한 줄 남긴다(35분).\n'
        '③ 앱 기입표에 AI가 틀린 것과 내 판단을 적는다. 면접 질문 “테스트 결과를 어떻게 해석했나요?”의 답이 된다(10분).',
        '다 된 모습\n그림:ai_test_check_done',
        '그대로 붙여 넣을 요청문\n'
        '“아래는 두 사람에게 A안과 B안으로 같은 과업을 시킨 기록이야. ① 두 사람 결과로는 말할 수 없는 결론 ② 보는 순서(A 먼저, B 먼저) 때문일 수 있는 차이 ③ 내 메모 중 해석이 섞인 곳을 찾아 줘. 칭찬은 빼고.”',
        keep[0],
    )


def week7c(weeks):
    # 12/15 23:39 형진 님 결정(‘내일 줄여서 다시 짜기’): 12/15에 와이어 A 마무리가 계속 늘어나 E · A 빠른 확인 · A 프로토타입을 못 했다.
    # 12/16 08:00 테스트 계획 → 와이어 A 마무리(테스트 화면만) + A 프로토타입 연결(12/15 22:00 블록 내용).
    # 12/16 10:10 파일럿 → 과업 2개 · 선생님 3분께 부탁 · 기록 표(테스트 계획을 줄임). 파일럿은 12/17 08:00 맨 앞 15분.
    # E · A 빠른 확인은 뺀다(12/15 지난 블록은 그대로). 테스트 12/17 · 18, 결정 12/19, 출시 1/8 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def put(date, t, nb):
        d = _day(weeks, date)
        for i, b in enumerate(d.blocks):
            if b.t.startswith(t):
                if getattr(b, 'bid', None): nb.bid = b.bid
                d.blocks[i] = nb; return
        raise KeyError((date, t))

    src = find('2026-12-15', '22:00')
    a = copy.deepcopy(src); a.t = '08:00-10:00'; a.when = '12-16 08:00*'
    a.title = '와이어 A 마무리 · A 프로토타입 연결'
    first, *rest = a.steps
    a.steps = (
        '① 와이어 A는 테스트에 쓰는 화면만 마무리한다: 시험 목록 · 시험 추가 · 올리기(기본 · 빠짐 · 실패 · 완료) · 재시험 창 · 반 설정. 하다가 새로 보이는 할 일은 캔버스 옆 메모에 한 줄씩 적고 12/20 남은 화면 때 한다(30분).\n'
        '② 시험 목록에 흐름 시작점 ‘답지 올리기’를 만들고 시험 목록 → 시험 추가 → 올리기로 잇는다. 재시험 창은 Open overlay, 반 설정은 Navigate to, 화면마다 ‹ 뒤로도 잇는다(60분).\n'
        '③ Present로 처음부터 끝까지 눌러 보고 멈추는 곳을 잇는다(30분).',
        '오늘 상황: 12/15에 와이어를 다듬다 시간이 다 갔다. 12/17 13:30 테스트에 필요한 건 눌러 볼 수 있는 A · B 화면과 과업 문장뿐이다. 그래서 오늘은 더 예쁘게 다듬지 않고 잇는 데 시간을 쓴다.',
        *[x for x in rest if not (isinstance(x, str) and x.startswith('오늘 상황:'))],
    )
    a.out = '와이어 A 테스트 화면 마무리 · 흐름 ‘답지 올리기’'
    a.chk = '시험 목록부터 올리기까지, 재시험 창 열고 닫기, 반 설정 다녀오기가 Present에서 멈추지 않는가. 새로 생긴 할 일은 메모로만 남겼는가.'
    put('2026-12-16', '08:00', a)

    tp = find('2026-12-16', '08:00')  # 위에서 바꿨으니 원래 테스트 계획은 week6o 글을 다시 쓴다
    plan = _new('10:10-11:00', '분석', '테스트 과업 2개 · 선생님께 부탁 (과업 = 맡길 일)', [], [
        '① 테스트 때 선생님께 맡길 일(과업) 두 개를 문장으로 정한다. 버튼 이름은 넣지 않는다(20분).\n'
        '② E · A 선생님이 아닌 선생님 세 분(T1 · T2 · T3)께 12/17 · 18 13:30에 10분씩 부탁하고, A와 B를 보는 순서를 사람마다 바꿔 정한다(15분).\n'
        '③ 채팅에 “A · B 테스트 기록 표 만들어 줘”라고 보내면 AI가 시트 인터뷰 기록 탭 맨 아래에 표를 만든다. 칸이 걸린 시간 · 멈춘 곳 · 도움 없이 끝냈나 · 한 말 네 가지인지만 본다(15분).',
        '다 된 모습\n그림:test_plan_done',
        '용어: 과업은 테스트할 때 “이걸 해 주세요” 하고 맡기는 일 하나다. 선생님이 혼자 하시는 걸 보면서 어디서 멈추는지, 몇 분 걸리는지 적는다.',
        '과업 문장 (이대로 써도 된다)\n' + T(['과업', '문장'],
            ['과업 1', '오늘 TPG 단어 시험 답지를 여기서 올려 주세요.'],
            ['과업 2', 'TPC 반 답지도 올렸는지 확인하고, 안 올렸으면 올려 주세요.']),
        '나쁜 예: “＋ 버튼을 눌러 시험을 추가해 주세요.” 버튼 이름을 알려 주면 선생님이 혼자 찾는 모습을 볼 수 없다.',
        '보는 순서\n' + T(['누구', '순서'], ['T1 (12/17)', 'A → B'], ['T2 (12/17)', 'B → A'], ['T3 (12/18)', 'A → B']),
        '파일럿(미리 한 번 해 보기)은 12/17 아침 테스트 준비 맨 앞에서 15분만 한다.',
    ], '과업 문장 2개 · 선생님 세 분 약속 · 시트 A · B 테스트 표', '과업 문장에 버튼 이름이 없고, T1 · T2 · T3 시간과 보는 순서가 정해졌는가.',
       '무엇을 맡기고 무엇을 잴지 먼저 정해야 A와 B를 같은 조건으로 비교할 수 있다.', '2026-12-16')
    plan.why = '12/17 · 18 테스트에서 A와 B를 같은 일로 시켜 봐야 12/19에 숫자로 한 안을 고를 수 있다.'
    plan.purpose_label = '목적'
    plan.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트 방법 한 단락)'
    put('2026-12-16', '10:10', plan)

    # 형진 님 12/15 23:39 “필요한 걸 빼지 마”: 못 한 E · A 빠른 확인은 빼지 않고 12/16 13:30(근무 중)으로 옮긴다. 오전에 이은 A로만.
    q = copy.deepcopy(find('2026-12-15', '13:30')); q.t = '13:30-13:45'; q.extra = True
    q.when = '12-15 13:30'
    q.note = ('원래 12/15 13:30 블록이다. 12/15에 와이어 마무리가 늦어 12/16으로 옮겼다.' + (' ' + q.note if q.note else '')).strip()
    q.steps = tuple(x for x in q.steps if not (isinstance(x, str) and x.startswith('오늘 상황:')))
    q.steps = (q.steps[0], '오늘 상황: 오전에 이은 A 프로토타입으로만 보여 드린다. B는 오늘 밤에 만들고 12/17 테스트에서 처음 보여 드린다. 과업 문장은 10:10에 정한 과업 1을 쓴다.') + q.steps[1:]
    q.bid = 'w07d2n0'   # 끼워 넣어도 22:00 B 블록 id(w07d2b2)가 밀리지 않게
    find('2026-12-16', '22:00').bid = 'w07d2b2'
    _day(weeks, '2026-12-16').blocks.append(q)

    r = find('2026-12-17', '08:00')
    st = [x.replace('어제 파일럿에서 고친 과업 문장', '파일럿에서 고친 과업 문장') if isinstance(x, str) else x for x in r.steps]
    st.insert(1, '먼저 파일럿 15분: 가족이나 지인에게 폰으로 A를 열어 주고 과업 1을 시켜 본다(없으면 처음 보는 사람이라 생각하고 직접). 문장을 되물으면 그 부분을 고친다. 그만큼 아래 ① · ②를 조금씩 줄인다.')
    r.steps = tuple(st)


def week7d(weeks):
    # 12/16 밤 점검. 12/17 08:00: week7c가 파일럿을 할 일 ①②③ 뒤에 ‘먼저 …’로 붙여서 순서가 거꾸로 보였다 → 할 일 3개 안에 넣어 다시 씀.
    # 12/18 블록 전부를 12/12 새 형식으로. 하루 제목 ‘저해상도 와이어 A’는 12/7 당기기 전 옛 이름 → 테스트 2일차.
    # 08:00 숫자 비교는 AI에게 맡기고(12/12 형진 님: 표 작업은 AI, 판단만) 핵심 발견 줄은 직접 쓴다(본 사람이 써야 하는 근거).
    # 22:00 쿠팡 장바구니: 공통 ③ · ④대로 하면 아래 결제 바가 화면 아래에 붙지 않는다 → CART_ROWS. 시간 · 기록 칸 라벨(out · chk)은 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    pr = find('2026-12-17', '08:00')
    figma = [x for x in pr.steps if isinstance(x, str) and x.startswith('Figma 조작')]
    assert len(figma) == 1
    pr.steps = (
        '① 먼저 파일럿을 15분만 한다. 가족이나 지인에게 폰으로 A를 열어 주고 과업 1을 시켜 보고, 해 줄 사람이 없으면 처음 보는 사람이라 생각하고 직접 해 본다. 과업 문장을 되물은 곳은 문장이 헷갈린 곳이니 바로 고친다(25분).\n'
        '② A 흐름 ‘답지 올리기’와 B 흐름 ‘B 답지 올리기’로 과업 1 · 2를 끝까지 눌러 보고, 멈추는 곳은 다시 잇는다. A와 B에서 같은 것을 가리키는 말도 하나로 맞춘다. 예를 들어 A는 ‘답지 사진’인데 B는 ‘답안 이미지’라면 둘 다 ‘답지 사진’으로 바꾼다. 어젯밤 B를 다 못 만들었으면 이 시간에 마저 만든다(95분).\n'
        '③ 휴대폰에서 두 흐름이 열리는지 확인하고, 고친 과업 문장과 보는 순서(T1 A → B, T2 B → A)를 휴대폰 메모 한 장에 옮긴다. 휴대폰에서 안 열리면 노트북을 충전해 둔다(50분).',
        '다 된 모습\n그림:test_ready_done',
        '용어: 파일럿(pilot)은 진짜 테스트 전에 한 번 미리 해 보는 연습 테스트다. 화면보다 과업 문장과 진행 순서가 헷갈리지 않는지 보는 게 목적이다.',
        figma[0],
    )

    _day(weeks, '2026-12-18').title = 'A · B 테스트 2일차 (T3)'

    sm = find('2026-12-18', '08:00')
    sm.title = 'T1 · T2 결과 정리 (핵심 발견 · A · B 숫자)'
    sm.purpose_label = '목적'
    sm.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (발견 단락)'
    sm.why = '어제 본 것을 오늘 오후 T3 전에 정리해 둬야, T3에서 무엇이 아직 모르는 것인지 알고 그 부분을 지켜볼 수 있다.'
    sm.steps = (
        '① 어제 T1 · T2 메모를 다시 읽고, 본 것만 한 줄에 하나씩 가설 탭 핵심 발견 맨 아래에 적는다. 예를 들어 “T1은 B에서 반을 고르는 곳에서 멈췄다 (12/17)”처럼 쓰고, 내 생각은 넣지 않는다. 직접 본 사람이 써야 근거가 된다(80분).\n'
        '② 채팅에 “A · B 테스트 표로 T1 · T2 숫자 나란히 정리해 줘”라고 보내면 AI가 표 옆에 안마다 걸린 시간, 멈춘 곳 수, 도움 없이 끝낸 사람 수를 적는다. 형진 님은 메모와 숫자가 맞는지만 확인한다(30분).\n'
        '③ 어젯밤 AI 점검에서 ‘아직 모름’으로 둔 것과 T1 · T2가 다르게 행동한 곳을 보고, 오늘 T3에서 특히 지켜볼 곳 하나를 휴대폰 메모에 적는다(40분).',
        '다 된 모습\n그림:test_day1_sum_done',
        '본 것과 생각 나누기: “반 목록에서 10초 멈췄다”는 본 것이고, “반이 많아서 헷갈린 것 같다”는 내 생각이다. 핵심 발견 줄에는 본 것만 쓰고, 생각은 ③ 메모에 “T3에서 확인”으로 남긴다.',
    )

    t3 = find('2026-12-18', '13:30')
    t3.purpose_label = '목적'
    t3.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (T3 결과)'
    t3.why = 'T1 · T2만으로는 순서 때문인지 안 때문인지 가릴 수 없다. T3까지 같은 과업으로 재야 12/19에 한 안을 고를 근거가 생긴다.'
    t3.steps = (
        '① 시작할 때 “이름 없이 메모만 할게요. 녹음은 안 하고, 앱을 시험하는 거라 틀려도 괜찮아요”라고 말씀드리고 허락을 받는다.\n'
        '② 과업 문장을 읽어 드리고 A → B 순서로 하게 한다. 묻지 않고 지켜보면서 시작 · 끝 시각, 멈춘 곳은 [멈춤], 한 말은 “따옴표”로 적는다. 오전에 정한 지켜볼 곳은 더 자세히 본다(7분).\n'
        '③ “둘 중 어느 쪽이 더 편하셨어요? 왜요?” 하나만 묻고, 끝나고 10분 안에 시트 A · B 테스트 표에 옮긴다.',
        '다 된 모습\n그림:test_day2_done',
        '용어: 멈춘 곳은 5초 넘게 손이 멈추거나, 앞 화면으로 되돌아가거나, “이거 어디 눌러요?”처럼 물은 곳이다. 선생님이 물으면 바로 알려 드리지 말고 “어디일 것 같으세요?”로 되묻는다.',
    )

    cp = find('2026-12-18', '22:00')
    cp.purpose_label = '목적'
    cp.place = '연습용 (포트폴리오에는 넣지 않음)'
    cp.why = '상품이 여러 개 쌓이는 장바구니를 같은 값으로 다시 만들면, 체크 상자와 사진, 가격이 한 줄에 놓이는 목록 행과 아래에 붙는 결제 바를 손으로 익힌다.'
    rest = [x for x in cp.steps if isinstance(x, str) and (x.startswith('순서표') or x.startswith('막히면'))]
    assert len(rest) == 2
    ls = rest[0].split('\n')
    i3 = next(k for k, l in enumerate(ls) if l.startswith('| ③ |'))
    i4 = next(k for k, l in enumerate(ls) if l.startswith('| ④ |'))
    assert i4 == i3 + 1
    ls[i3:i4 + 1] = [T(['a', 'b', 'c'], r).split('\n')[1] for r in CART_ROWS('장바구니')]
    rest[0] = '\n'.join(ls).replace('순서표', 'Figma 조작 (따라 하기)', 1)
    cp.steps = (
        '① 쿠팡 ‘장바구니’ 화면을 캡처해 Figma에 놓고, 여백과 간격, 글자 크기를 잰다.\n'
        '② 체크 상자와 상품 사진, 이름 · 가격을 한 줄에 놓은 상품 행 부품과 아래 결제 바를 만들고, 상품 행을 쌓아 화면을 똑같이 만든다.\n'
        '③ 내 화면을 캡처 위에 50%로 겹쳐 보고, 다른 곳을 고친 뒤 기입표에 원본과 내 값을 적는다.',
        '다 된 모습\n그림:copy_canvas',
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['장바구니-기본', 'Vertical ↓ · Gap 0', '390', '844', 'header · list · bottom-bar'],
            ['header', 'Horizontal →', 'Fill', 'Hug', '제목 글자 · 전체 선택 checkbox'],
            ['list', 'Vertical ↓', 'Fill', 'Fill', 'list-item 여러 개'],
            ['list-item (부품)', 'Horizontal → · 위쪽 정렬', 'Fill', 'Hug', 'checkbox · 사진 · 글자 묶음(W Fill)'],
            ['bottom-bar', 'Horizontal → · 가운데 정렬', 'Fill', 'Hug', '총 금액 글자 · button(W Fill)']),
        *rest,
    )


# 12/16 밤 점검: 쿠팡 장바구니 = 위 제목 · 전체 선택, 가운데 상품 행(체크 · 사진 · 이름 · 가격 · 수량) 여러 개, 맨 아래 고정 결제 바(총 금액 · 구매하기)
def CART_ROWS(screen):
    return [
      ['③-1', '상품 행 부품 list-item', '어디: 캔버스 › 캡처 아래 빈 곳 ¶ R → Shift 누른 채 끌어 정사각형 → W · H 칸 20 → 레이어 이름 더블클릭 → checkbox ¶ R → 캡처 상품 사진 크기로 끌기 → 레이어 이름 더블클릭 → product-image ¶ T로 상품 이름 · 가격 · 수량 글자를 위에서부터 만든다(가격은 Typography 칸 굵기 → Bold) ¶ 세 글자 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 잰 줄 사이 → 감싼 Frame 이름 더블클릭 → info ¶ 왼쪽부터 checkbox · product-image · info 순서로 놓였는지 본다(Auto layout은 놓인 순서대로 묶는다) ¶ 셋 Shift+클릭 → Shift+A → 방향 Horizontal(→) · Gap 칸 → 잰 간격 · Padding 칸 → 잰 안쪽 여백 ¶ 정렬 상자(점 9개) 위 왼쪽 점 → 체크 · 사진 · 글자의 윗줄이 맞는다 ¶ info 선택 → W 칸 ▾ → Fill container ¶ 감싼 Frame 이름 더블클릭 → list-item → Ctrl+Alt+K(Create component) ¶ 왼쪽 체크, 가운데 사진, 오른쪽 이름 · 가격 · 수량이 한 줄이고 레이어 패널 list-item 앞이 ◆이면 성공 (10분)'],
      ['③-2', '아래 결제 바 bottom-bar', '어디: 캔버스 › list-item 아래 빈 곳 ¶ T → 구매하기 입력 → Esc → 글자 선택한 채 Shift+A → 감싼 Frame 이름 더블클릭 → button ¶ button Fill 칸 + → I(스포이트) → 캡처 버튼 바탕색 · 글자 Fill → I → 캡처 버튼 글자색 · Padding 칸 → 잰 버튼 안쪽 여백 · 정렬 상자 가운데 점 ¶ T → 캡처의 총 금액 글자 입력 → button 왼쪽에 놓기 ¶ 총 금액 · button Shift+클릭 → Shift+A → 방향 Horizontal(→) · Gap 칸 → 잰 간격 · 정렬 상자 가운데 점 · Padding 칸 → 캡처 바의 여백 ¶ 감싼 Frame 이름 더블클릭 → bottom-bar ¶ button 선택 → W 칸 ▾ → Fill container ¶ 왜: 버튼이 남는 폭을 다 차지해서 총 금액 옆으로 길게 늘어난다 ¶ 왼쪽 총 금액, 오른쪽에 넓은 구매하기 버튼이 보이면 성공 (6분)'],
      ['④-1', '화면 Frame · header', f'어디: 캔버스 › 캡처 오른쪽 ¶ F → 빈 곳 끌기 → 오른쪽 W 칸 390 · H 칸 844 ¶ Frame 이름 더블클릭 → {screen}-기본 → Enter ¶ 선택한 채 Shift+A → Auto layout 칸 방향 ↓(Vertical) · Gap 칸 0 · Padding 칸 0 ¶ T → 장바구니 입력, Ctrl+D로 checkbox 하나 복제 → 둘 Shift+클릭 → Shift+A → 방향 Horizontal(→) · Padding 칸 좌우 → ②에서 잰 좌우 여백 → 감싼 Frame 이름 더블클릭 → header ¶ header를 {screen}-기본 안에 끌어 놓기 → W 칸 ▾ → Fill container ¶ 화면 맨 위에 장바구니 제목 줄이 폭 가득 보이면 성공 (5분)'],
      ['④-2', 'list · bottom-bar 넣기', f'어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ Assets에서 ◆ list-item을 캔버스 빈 곳에 캡처 상품 수만큼(보통 3개) 끌어 놓기 ¶ 셋 Shift+클릭 → Shift+A → 방향 Vertical(↓) · Gap 칸 → 잰 행 사이 → 감싼 Frame 이름 더블클릭 → list ¶ list를 {screen}-기본 안 header 아래 파란 가로선에서 놓기 → W · H 칸 ▾ 둘 다 Fill container ¶ 왜: list가 남는 높이를 다 차지해서 bottom-bar가 화면 맨 아래에 붙는다 ¶ list 안 list-item마다 W 칸 ▾ → Fill container ¶ ③-2의 bottom-bar를 list 아래 파란 가로선에서 놓기 → W 칸 ▾ → Fill container ¶ 잘못 들어갔으면 레이어 패널에서 bottom-bar를 {screen}-기본 안 맨 아래로 끌기 ¶ 상품마다 이름 · 가격 글자는 Instance 안 글자를 더블클릭해 캡처대로 바꾼다 ¶ 위에서부터 제목 줄 → 상품 행 3개 → 맨 아래 결제 바 순서면 성공 (11분)'],
    ]


def week7e(weeks):
    # 12/17 00:35 형진 님 요청(“오늘 못 한 거 내일로 조율해서 일정 관리해 줘”): 12/16은 와이어 A 전체를 0시 30분에 끝내느라 나머지를 못 했다.
    # 테스트는 이미 만든 테스트 화면 HTML(test/a-class-list.html · test/b-create-button.html)로 한다 → Figma 프로토타입이 없어도 12/17 13:30 테스트 가능.
    # 12/17 08:00-09:00 = 테스트 준비(과업 2개 · 선생님 확인 · 기록 표 · 파일럿 · 폰에서 열기), 09:10-11:00 = A 프로토타입 연결(12/16 08:00에서).
    # 12/18 13:50 = E · A 빠른 확인(12/16 13:30에서), 12/18 22:00 = B 3장(12/16 22:00에서), 따라 만들기 10 → 12/20 22:00.
    # 테스트 12/17 · 18, 결정 12/19, 출시 1/8 그대로. 필요한 건 빼지 않고 옮긴다(12/15 형진 님).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def moved(b, date_from, t_from, new_t, why):
        c = copy.deepcopy(b); c.t = new_t
        c.note = (f'원래 {date_from[5:].replace("-", "/")} {t_from} 블록이다. {why}' + (' ' + c.note if c.note else '')).strip()
        c.steps = tuple(x for x in c.steps if not (isinstance(x, str) and x.startswith('오늘 상황:')))
        return c
    WHY = '12/16에 와이어 A 전체를 마무리하느라 못 해서 옮겼다.'
    LINKS = '테스트 화면 주소: A = [앱 주소]/test/a-class-list.html · B = [앱 주소]/test/b-create-button.html (휴대폰 브라우저로 연다. Figma 프로토타입이 아니다)'

    d17 = _day(weeks, '2026-12-17'); d18 = _day(weeks, '2026-12-18'); d20 = _day(weeks, '2026-12-20')
    find('2026-12-17', '13:30').bid = 'w07d3b1'; find('2026-12-17', '22:00').bid = 'w07d3b2'
    find('2026-12-18', '22:00')  # 아래에서 교체

    # 12/17 08:00-09:00 테스트 준비
    old = find('2026-12-17', '08:00')
    prep = _new('08:00-09:00', '분석', '테스트 준비 (과업 2개 · 선생님 확인 · 파일럿)', [], [
        '① 과업 문장 두 개를 휴대폰 메모에 적고, T1 · T2 선생님께 오늘 13:30, T3 선생님께 내일 13:30에 10분 괜찮은지 메시지를 보낸다(15분).\n'
        '② 채팅에 “A · B 테스트 기록 표 만들어 줘”라고 보내면 AI가 시트 인터뷰 기록 탭 맨 아래에 표를 만든다. 칸이 걸린 시간 · 멈춘 곳 · 도움 없이 끝냈나 · 한 말 네 가지인지만 본다(10분).\n'
        '③ 파일럿: 가족이나 지인에게 휴대폰으로 테스트 화면 A를 열어 주고 과업 1을 시켜 본다(없으면 직접). 문장을 되물으면 고친다. 마지막으로 A · B 주소가 휴대폰에서 열리는지 본다(30분).',
        '다 된 모습\n그림:test_prep_html_done',
        '용어: 과업은 테스트할 때 “이걸 해 주세요” 하고 맡기는 일 하나다. 선생님이 혼자 하시는 걸 보면서 어디서 멈추는지, 몇 분 걸리는지 적는다. 파일럿은 진짜 테스트 전에 한 번 미리 해 보는 것이다.',
        LINKS,
        '과업 문장 (이대로 써도 된다)\n' + T(['과업', '문장'],
            ['과업 1', '오늘 TPG 단어 시험 답지를 여기서 올려 주세요.'],
            ['과업 2', 'TPC 반 답지도 올렸는지 확인하고, 안 올렸으면 올려 주세요.']),
        '보는 순서\n' + T(['누구', '순서'], ['T1 (12/17 13:30)', 'A → B'], ['T2 (12/17 13:30)', 'B → A'], ['T3 (12/18 13:30)', 'A → B']),
        '나쁜 예: “＋ 버튼을 눌러 시험을 추가해 주세요.” 버튼 이름을 알려 주면 선생님이 혼자 찾는 모습을 볼 수 없다.',
    ], '과업 문장 2개 · 선생님 세 분 약속 · 시트 A · B 테스트 표 · 파일럿으로 고친 점', '과업 문장에 버튼 이름이 없고, 휴대폰에서 A · B 테스트 화면이 열리는가.',
       '오늘 13:30 테스트 전에 맡길 일과 잴 것을 정해 둔다.', '2026-12-17')
    prep.why = '오늘 13:30 테스트에서 A와 B를 같은 일로 시켜 봐야 12/19에 숫자로 한 안을 고를 수 있다.'
    prep.purpose_label = '목적'
    prep.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트 방법 한 단락)'
    prep.note = '12/16 10:10 과업 · 부탁 블록과 12/17 파일럿을 합쳤다. 12/16에 와이어 A 전체를 마무리하느라 못 해서 옮겼다.'
    prep.bid = 'w07d3b0'

    # 12/17 09:10-11:00 A 프로토타입 연결
    src = find('2026-12-16', '08:00')
    a = moved(src, '2026-12-16', '08:00', '09:10-11:00', WHY)
    a.title = 'A안 프로토타입 연결 (시험 목록 → 시험 추가 → 올리기)'
    first, *rest = a.steps
    a.steps = (
        '① 시험 목록에 흐름 시작점 ‘답지 올리기’를 만들고 시험 목록 → 시험 추가 → 올리기로 잇는다(50분).\n'
        '② 재시험 창은 Open overlay, 반 설정은 Navigate to로 잇고, 화면마다 ‹ 뒤로도 잇는다. 빠짐 · 실패 · 완료 화면은 올리기 버튼에서 완료로, 실패는 두 번째 흐름으로 둔다(40분).\n'
        '③ Present로 처음부터 끝까지 눌러 보고 멈추는 곳을 잇는다(20분).',
        '오늘 상황: 와이어 A는 12/16에 다 그렸다(시험 목록 · 추가 빠짐 · 실패 · 완료 · 재시험 카드 · 반 설정 · 이미지 편집 등). 오늘은 그리지 않고 잇기만 한다. 오늘 13:30 테스트는 테스트 화면 HTML로 하니 이 블록이 끝나지 않아도 테스트는 할 수 있다.',
        *rest,
    )
    a.out = 'A 프로토타입(흐름 ‘답지 올리기’ · ‘올리기 실패’)'
    a.chk = '시험 목록부터 올리기 완료까지, 재시험 창 열고 닫기, 반 설정 다녀오기가 Present에서 멈추지 않는가.'
    a.bid = 'w07d3n0'
    d17.blocks = [b for b in d17.blocks if not b.t.startswith('08:00')] + [prep, a]

    # 12/17 13:30 · 12/18 13:30 테스트: 테스트 화면 주소 한 줄
    for date in ('2026-12-17', '2026-12-18'):
        t = find(date, '13:30'); st = tuple(t.steps)
        t.steps = (st[0], LINKS) + st[1:]

    # 12/18 13:50 E · A 빠른 확인 (12/16 13:30에서)
    q = moved(find('2026-12-16', '13:30'), '2026-12-16', '13:30', '13:50-14:05', WHY)
    q.extra = True; q.bid = 'w07d4n0'
    q.steps = (q.steps[0], 'T3 테스트가 끝난 바로 뒤에 한다. E · A 선생님께 테스트 화면 A와 B를 한 번씩 보여 드리고 과업 1을 부탁한다. ' + LINKS) + tuple(q.steps[1:])
    d18.blocks.append(q)

    # 12/18 22:00 B 3장 (12/16 22:00에서) · 따라 만들기 10 → 12/20 22:00
    copy10 = find('2026-12-18', '22:00')
    c10 = copy.deepcopy(copy10); c10.t = '22:00-23:00'; c10.extra = True
    c10.when = getattr(copy10, 'when', '12-18 22:00')
    c10.note = ('원래 12/18 22:00 블록이다. B 3장을 넣느라 옮겼다.' + (' ' + c10.note if c10.note else '')).strip()
    if hasattr(c10, 'bid'): del c10.bid
    d20.blocks.append(c10)
    bb = moved(find('2026-12-16', '22:00'), '2026-12-16', '22:00', '22:00-23:00', WHY)
    bb.steps = (bb.steps[0], '오늘 상황: 테스트(12/17 · 18)는 테스트 화면 HTML로 이미 했다. B 와이어는 12/19 A · B 결정 때 두 안을 같은 모양으로 나란히 보여 주려고 만든다. 테스트에서 나온 말이 있으면 B에 반영한다.') + tuple(bb.steps[1:])
    bb.bid = 'w07d4b2'
    for i, b in enumerate(d18.blocks):
        if b.t.startswith('22:00'): d18.blocks[i] = bb; break


def week7f(weeks):
    # 12/17 00:50 형진 님 ‘출시까지 마지막 점검 · 고칠 것 바로 반영’.
    # (1) 12/16에 7일 당긴 블록에 남은 옛 주제(수업 변경 · 전달 대상 · 학부모 수신)를 CASE01 시험 앱으로.
    # (2) 녹화 지시 → 메모(11/24 형진 님 결정: 녹음 · 녹화 안 함).
    # (3) 사람을 만나는 테스트는 근무 중(13:30)에만 가능(11/29) → U1~U5 · 재확인 · 현장 재테스트를 13:30 extra로, 오전은 준비 · 정리로.
    #     출시 1/8 그대로. 12/29~12/31 정리는 다음 날 오전으로 하루씩 밀리고, U5는 1/1 08:00 앞 20분에 반영.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a, c in pairs: x = x.replace(a, c)
            return x
        b.steps = tuple(f(x) for x in b.steps)
        b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
    REC = [('화면·음성 녹화 동의를 받는다.', '이름 없이 메모만 한다는 동의를 받는다(녹음 · 녹화는 하지 않는다).'),
           ('→ 녹화 동의', '→ 메모 동의(녹음 · 녹화 안 함)'),
           ('· 녹화 — 휴대폰은 화면 녹화, PC는 Win+Alt+R (Xbox Game Bar)', '· 기록은 메모로만 한다. 막힌 화면은 테스트가 끝난 뒤 같은 화면을 내가 다시 열어 캡처한다'),
           ('· 막힌 장면은 녹화를 멈추고 캡처(Win+Shift+S)', '· 막힌 장면은 같은 화면을 다시 열어 캡처(Win+Shift+S)')]

    rep(find('2026-12-21', '10:10'), [('오늘 수업·변경 목록', '반별 오늘 시험 · 답지 올림 여부가 보이는 시험 목록')])
    rep(find('2026-12-22', '08:00'), [('변경 만들기와 전달 대상 확인 화면을 만든다.', '시험 추가 · 올리기 화면과 재시험 카드를 만든다.')])
    b = find('2026-12-22', '22:00')
    rep(b, [('A·B를 실제 동작으로', '고른 안을 실제 동작으로'), ('A·B 핵심 화면', '12/19에 고른 안의 핵심 화면'),
            ('| 변경 사유 | 병원 | 감기로 병원 진료 후 보충 수업 요청, 다음 주 화요일 가능 여부 확인 부탁드립니다 |',
             '| 시험 내용 | 범위 | 능률 VOCA Day 12~14 · 예문 빈칸 20문항 · 오답 3개 이상 재시험 |')])
    rep(find('2026-12-23', '08:00'), [('빈 상태(변경 없음), 오류(전달 실패·필수 누락), 로딩, 권한 없음, 취소된 변경 화면',
                                       '빈 상태(오늘 시험 없음), 오류(올리기 실패 · 필수 빠짐), 로딩, 권한 없음, 지운 시험 화면')])
    rep(find('2026-12-23', '10:10'), [('확인 현황', '올림 현황'),
        ('누가 확인했고 누가 안 했는지 보이는 화면과, 안 한 사람에게 다시 알리는 동작을 만든다.',
         '어느 반이 답지를 올렸고 어느 반이 안 올렸는지 보이는 화면과, 안 올린 선생님께 다시 알리는 동작을 만든다.')])
    rep(find('2026-12-24', '10:10'), [('모바일 수신 화면', '답지 받는 화면'),
        ('강사·학부모가 받는 변경 안내 화면(모바일)과 확인 버튼을 만든다. 확인 버튼은',
         '나와 채점 담당 L이 올라온 답지를 보고 시험지를 만드는 화면(모바일)과 답지 크게 보기 버튼을 만든다. 버튼은')])
    rep(find('2026-12-25', '10:10'), [('“전달 대상 확인 단계가 필요해 보이나요?”', '“반 목록에서 안 올린 반이 바로 보이나요?”')])
    rep(find('2027-01-05', '08:00'), [('변경 목록·변경 만들기 화면', '시험 목록 · 시험 추가 · 올리기 화면')])
    rep(find('2027-01-06', '08:00'), [('전달·확인 반영', '올림 현황 · 알림 반영'), ('전달 대상 확인과 확인 현황, 다시 알리기를 반영한다.', '올림 현황과 안 올린 선생님께 다시 알리기를 반영한다.')])

    def session(src, date, t, who, why):
        c = copy.deepcopy(src); c.t = t; c.extra = True
        c.title = f'근무 중 · {who}'
        c.note = (f'원래 {src.when if getattr(src, "when", "") else ""} 오전 블록이다. {why}').strip()
        if hasattr(c, 'bid'): del c.bid
        _day(weeks, date).blocks.append(c)
        return c
    WHY = '선생님은 근무 중(13:30 이후)에만 만날 수 있어 옮겼다.'

    # 12/29 · 12/30 · 12/31 테스트
    u12 = find('2026-12-29', '08:00'); rep(u12, REC)
    s12 = find('2026-12-29', '10:10'); rep(s12, REC)
    u34 = find('2026-12-30', '08:00'); rep(u34, REC)
    s34 = find('2026-12-30', '10:10'); rep(s34, REC)
    u5 = find('2026-12-31', '08:00'); rep(u5, REC + [('다른 역할(강사·원장)인 사람', '다른 역할(채점 담당 L이나 원장님)인 사람')])
    for b_, k in ((u12, '12-29 08:00'), (s12, '12-29 10:10'), (u34, '12-30 08:00'), (s34, '12-30 10:10'), (u5, '12-31 08:00')):
        if not getattr(b_, 'when', ''): b_.when = k
    session(u12, '2026-12-29', '13:30-13:55', '테스트 U1·U2 (한 사람 10분)', WHY)
    session(u34, '2026-12-30', '13:30-13:55', '테스트 U3·U4 (한 사람 10분)', WHY)
    session(u5, '2026-12-31', '13:30-13:45', '테스트 U5 (10분)', WHY)
    orig_s12 = copy.deepcopy(s12.steps); orig_s34 = copy.deepcopy(s34.steps)
    w12, w34 = s12.when, s34.when
    u12.when = '12-29 08:00*'; s12.when = '12-29 10:10*'; s34.when = '12-30 10:10*'
    u34.when = w12; u5.when = w34   # 정리 블록은 원래 정리 기입표(결과표)를 따라간다
    u12.title = '테스트 준비 (U1·U2 진행표 · 프로토타입 · 기록 양식)'
    u12.steps = ('오늘 13:30 U1 · U2 테스트를 준비한다. 아래 진행 순서를 휴대폰 메모로 옮기고, 프로토타입이 휴대폰에서 끝까지 눌리는지, 기록 양식 칸이 있는지 본다. 테스트는 13:30 근무 중 블록에서 한다.',) + tuple(u12.steps[1:])
    s12.title = '결과표 · 캡처 폴더 준비'
    s12.steps = ('결과표에 U1~U5 줄을 미리 만들고, 캡처를 모을 폴더(참여자-과업 이름)를 만든다. 정리는 내일 아침에 한다.',)
    u34.title = 'U1·U2 정리'
    u34.steps = orig_s12
    s34.title = 'U3·U4 진행표 확인'
    s34.steps = ('어제 U1 · U2에서 과업 문장을 되물은 곳이 있으면 문장을 고친다. 계획서 순서 · 문장은 바꾸지 않는다(고치면 이유를 한 줄 남긴다). 테스트는 13:30 근무 중 블록에서 한다.',)
    u5.title = 'U3·U4 정리'
    u5.steps = orig_s34
    rep(find('2026-12-31', '09:00'), [('모든 막힘을 문제 목록으로 합치고', 'U1~U4 막힘을 문제 목록으로 합치고(U5는 1/1 아침에 더한다)')])
    f1 = find('2027-01-01', '08:00'); st = tuple(f1.steps)
    f1.steps = (st[0], '먼저 20분: 어제 U5 결과를 결과표와 문제 목록에 더하고 심각도를 다시 본다.') + st[1:]

    # 1/3(일) 재확인 → 1/4(월) 13:30, 1/3 오전은 준비
    r = find('2027-01-03', '09:00')
    if not getattr(r, 'when', ''): r.when = '01-03 09:00'
    session(r, '2027-01-04', '13:30-13:55', '재확인 1~2명', '일요일에는 선생님을 만날 수 없어 1/4 근무 중으로 옮겼다.')
    r.title = '재확인 준비'
    r.when = '01-03 09:00*'
    r.steps = ('가장 많이 막혔던 참여자 1~2명을 고르고, 1/4 13:30 근무 중에 10분씩 부탁한다. 같은 과업 · 같은 문장 · 같은 기록 양식을 휴대폰 메모에 준비한다.',)
    rep(find('2027-01-03', '13:00'), [('과업별 수정 전/후 성공·시간·막힘을 표로 만든다.', '과업별 수정 전/후 성공·시간·막힘 표의 틀을 만든다. 수정 후 칸은 1/4 재확인 뒤에 채운다.')])

    # 1/8 현장 재테스트 → 13:30, 오전 09:00은 출시 전 마지막 확인
    ft = find('2027-01-08', '09:00')
    if not getattr(ft, 'when', ''): ft.when = '01-08 09:00'
    c = session(ft, '2027-01-08', '13:30-13:50', '현장 재테스트 (직원 1~2명)', WHY)
    rep(c, [('실제 변경 한 건을 처리하는 것을 본다.', '실제 답지 한 건을 올리는 것을 본다. 멈춘 곳 · 걸린 시간을 메모한다.')])
    ft.title = '출시 전 마지막 확인'
    ft.when = '01-08 09:00*'
    ft.steps = ('검증표 최종(1/7)에서 ‘이번 범위 제외’가 아닌 행을 실제 앱에서 한 번 더 눌러 본다. 기존 시험 · 답지 데이터가 그대로 있는지 확인하고, 직원 안내 1장을 단톡방에 올릴 준비를 한다.',)
    ft.out = '출시 전 확인 메모'


def week7g(weeks):
    # 12/17 00:51 형진 님: “만든 와이어로 테스트해야 제대로 된 테스트” → 테스트 화면 HTML 대신 와이어 A · B 프로토타입으로.
    # 12/17: 08:00 준비(과업 · 세 분께 12/18 약속 · 기록 표), 09:10 A 연결(그대로), 13:30 E · A 빠른 확인(A 프로토타입, 12/18 13:50에서),
    #        22:00 B 3장 + 연결(12/18 22:00에서).
    # 12/18: 08:00 테스트 직전 준비(두 흐름 끝까지 · 말 맞추기 · 폰에서 열기 · 파일럿), 13:30 T1 · T2 · T3(40분), 22:00 AI 해석 점검(12/17 22:00에서).
    # 12/19: 09:00 T1~T3 정리 · 고르기(결정 날짜 그대로). 출시 1/8 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    d17 = _day(weeks, '2026-12-17'); d18 = _day(weeks, '2026-12-18')
    LINK = '테스트 화면: Figma 프로토타입 링크(흐름 ‘답지 올리기’ = A, ‘B 답지 올리기’ = B). Present 화면 오른쪽 위 Share prototype → Copy link로 얻고, 링크가 있는 누구나 볼 수 있게 되어 있어야 선생님 폰에서 로그인 없이 열린다.'

    t12 = find('2026-12-17', '13:30'); ai = find('2026-12-17', '22:00')
    t3 = find('2026-12-18', '13:30'); bw = find('2026-12-18', '22:00'); q = find('2026-12-18', '13:50')
    old17 = find('2026-12-17', '08:00')

    # 12/18 13:30 = T1 · T2 · T3
    nt = copy.deepcopy(t12); nt.t = '13:30-14:10'; nt.bid = 'w07d4b1'; nt.when = getattr(t3, 'when', '12-18 13:30')
    nt.title = '근무 중 · A · B 테스트 T1 · T2 · T3 (한 사람 10분)'
    def fx(x):
        if not isinstance(x, str): return x
        x = x.replace('T1은 A → B, T2는 B → A 순서로', 'T1은 A → B, T2는 B → A, T3은 A → B 순서로')
        return x
    nt.steps = tuple(fx(x) for x in nt.steps if not (isinstance(x, str) and x.startswith('테스트 화면 주소:')))
    nt.steps = (nt.steps[0], LINK, '세 분을 13:30부터 이어서 한다. 한 분 10분, 사이에 2~3분 메모 정리.') + nt.steps[1:]
    nt.out = '시트 A · B 테스트 표 T1 · T2 · T3 줄'
    nt.note = '12/17 13:30 T1 · T2와 12/18 T3을 합쳤다. 직접 만든 와이어 프로토타입으로 테스트하려고 하루 미뤘다(12/17 형진 님 결정).'

    # 12/17 13:30 = E · A 빠른 확인 (A 프로토타입)
    nq = copy.deepcopy(q); nq.t = '13:30-13:45'; nq.bid = 'w07d3b1'; nq.extra = False
    nq.steps = tuple(x for x in nq.steps if not (isinstance(x, str) and (x.startswith('T3 테스트가 끝난') or x.startswith('오늘 상황'))))
    nq.steps = (nq.steps[0], '오늘 상황: 오전에 이은 A 프로토타입을 E · A 선생님께 보여 드리고 과업 1을 부탁한다. 내일 테스트 전에 과업 문장이 헷갈리지 않는지, 와이어에서 크게 막히는 곳이 없는지 보는 것이 목적이다. B는 내일 테스트에서 보여 드린다.') + nq.steps[1:]
    nq.note = '원래 12/15 13:30 블록이다. 12/16 · 12/18을 거쳐 A 프로토타입이 생기는 12/17로 옮겼다.'

    # 12/17 22:00 = B 3장, 12/18 22:00 = AI 해석
    nb = copy.deepcopy(bw); nb.bid = 'w07d3b2'
    nb.steps = tuple(x for x in nb.steps if not (isinstance(x, str) and x.startswith('오늘 상황')))
    nb.steps = (nb.steps[0], '오늘 상황: 내일 13:30 테스트를 와이어 A · B 프로토타입으로 한다. 그래서 B 3장과 연결을 오늘 밤에 끝내야 한다. 시간이 넘치면 연결이 끊기지 않는 것만 먼저 하고, 꾸미기는 하지 않는다.') + nb.steps[1:]
    nai = copy.deepcopy(ai); nai.bid = 'w07d4b2'
    nai.steps = tuple(x.replace('T1 · T2', 'T1 · T2 · T3') if isinstance(x, str) else x for x in nai.steps)
    nai.title = nai.title
    nai.note = ('원래 12/17 22:00 블록이다. 테스트를 12/18로 모아서 옮겼다.' + (' ' + nai.note if nai.note else '')).strip()

    # 12/17 08:00 준비 (파일럿은 12/18 아침으로)
    prep = copy.deepcopy(old17)
    prep.title = '테스트 준비 (과업 2개 · 선생님 세 분 약속 · 기록 표)'
    prep.steps = (
        '① 과업 문장 두 개를 휴대폰 메모에 적고, T1 · T2 · T3 선생님께 내일(12/18) 13:30부터 10분씩 괜찮은지 메시지를 보낸다(20분).\n'
        '② 채팅에 “A · B 테스트 기록 표 만들어 줘”라고 보내면 AI가 시트 인터뷰 기록 탭 맨 아래에 표를 만든다. 칸이 걸린 시간 · 멈춘 곳 · 도움 없이 끝냈나 · 한 말 네 가지인지만 본다(15분).\n'
        '③ 보는 순서를 정해 메모에 적는다: T1 A → B, T2 B → A, T3 A → B. 파일럿은 프로토타입이 다 생기는 내일 아침에 한다(15분).',
        '다 된 모습\n그림:test_prep_wire_done',
        '용어: 과업은 테스트할 때 “이걸 해 주세요” 하고 맡기는 일 하나다. 선생님이 혼자 하시는 걸 보면서 어디서 멈추는지, 몇 분 걸리는지 적는다.',
        '과업 문장 (이대로 써도 된다)\n' + T(['과업', '문장'],
            ['과업 1', '오늘 TPG 단어 시험 답지를 여기서 올려 주세요.'],
            ['과업 2', 'TPC 반 답지도 올렸는지 확인하고, 안 올렸으면 올려 주세요.']),
        '나쁜 예: “＋ 버튼을 눌러 시험을 추가해 주세요.” 버튼 이름을 알려 주면 선생님이 혼자 찾는 모습을 볼 수 없다.',
    )
    prep.out = '과업 문장 2개 · 선생님 세 분 약속(12/18) · 시트 A · B 테스트 표'
    prep.chk = '과업 문장에 버튼 이름이 없고, T1 · T2 · T3 시간과 보는 순서가 정해졌는가.'

    d17.blocks = [b for b in d17.blocks if not (b.t.startswith('08:00') or b.t.startswith('13:30') or b.t.startswith('22:00'))] + [prep, nq, nb]

    # 12/18 08:00 테스트 직전 준비
    pre = _new('08:00-11:00', '검증', '테스트 직전 준비 (A · B 끝까지 눌러 보기 · 파일럿)', [], [
        '① A 흐름 ‘답지 올리기’와 B 흐름 ‘B 답지 올리기’로 과업 1 · 2를 끝까지 눌러 보고, 멈추는 곳은 다시 잇는다. 어젯밤 B를 다 못 끝냈으면 이 시간에 마저 한다(70분).\n'
        '② A와 B에서 같은 것을 가리키는 말을 하나로 맞춘다. 예를 들어 A는 ‘답지 사진’인데 B는 ‘답안 이미지’라면 둘 다 ‘답지 사진’으로 바꾼다. 문구가 다르면 비교가 안 된다(40분).\n'
        '③ 파일럿 15분: 가족이나 지인에게 폰으로 프로토타입 링크를 열어 주고 과업 1을 시켜 본다(없으면 직접). 문장을 되물으면 고친다. 마지막으로 링크가 선생님 폰에서 로그인 없이 열리는지 본다(50분).',
        '다 된 모습\n그림:test_ready_done',
        LINK,
        '용어: 파일럿은 진짜 테스트 전에 한 번 미리 해 보는 것이다. 화면보다 과업 문장과 진행 순서가 헷갈리지 않는지 보는 게 목적이다.',
    ], 'A · B 프로토타입 링크 · 파일럿으로 고친 점', '두 흐름 모두 마지막 화면까지 가고, 링크가 휴대폰에서 로그인 없이 열리는가.',
       '13:30 테스트에서 연결이 끊기거나 문구가 달라 비교가 틀어지지 않게 한다.', '2026-12-18')
    pre.why = '13:30 테스트에서 연결이 끊기거나 A · B 문구가 달라 비교가 틀어지지 않게 한다.'
    pre.purpose_label = '목적'
    pre.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (파일럿으로 고친 점 한 줄)'
    pre.bid = 'w07d4b0'
    d18.blocks = [b for b in d18.blocks if not (b.t.startswith('08:00') or b.t.startswith('13:30') or b.t.startswith('13:50') or b.t.startswith('22:00'))] + [pre, nt, nai]

    # 12/19 09:00 = T1~T3 정리 · 고르기
    c = find('2026-12-19', '09:00')
    c.title = 'T1 · T2 · T3 정리 · A와 B 중 고르기'
    c.steps = tuple(x.replace('T3 기록을 옮긴다', 'T1 · T2 · T3 기록을 옮긴다').replace('T3 옮기기 (30분)', 'T1 · T2 · T3 옮기기 (30분)').replace('어제와 같은 방법으로 사실 한 줄씩', '본 것만 한 줄에 하나씩(내 생각은 넣지 않는다)') if isinstance(x, str) else x for x in c.steps)

    # 12/17 00:55 전체 점검에서 찾은 남은 어긋남
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a_, c_ in pairs: x = x.replace(a_, c_)
            return x
        b.steps = tuple(f(x) for x in b.steps); b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
    rep(find('2026-12-20', '13:00'), [('FigJam 화면 목록 · 상태 표 ↔ Figma 고른 안', '화면 목록 · 상태 표(12/12 AI 초안 + 12/19 밤에 더한 예외, 시트 사례 요약 ‘해결안 후보’ 칸 링크) ↔ Figma 고른 안')])
    rep(find('2026-12-22', '22:00'), [('① Figma에서 A안·B안 화면 Frame [틀]을 각각 캡처해 붙여 넣는다', '① Figma에서 고른 안의 핵심 화면 Frame [틀]을 캡처해 붙여 넣는다'),
        ('“첨부한 A안·B안을 각각 HTML 파일로 만들어 줘(1222_A.html, 1222_B.html).', '“첨부한 화면을 HTML 파일로 만들어 줘(1222_고른안.html).')])
    rep(find('2026-12-23', '08:00'), [('(일정 목록-빈 상태)', '(시험 목록-빈 상태)')])
    rep(find('2026-12-23', '10:10'), [('| 요약 | 20명 중 17명 확인 |', '| 요약 | 오늘 시험 12개 반 중 9개 반 답지 올림 |'),
        ('| 목록 | 확인 안 한 사람 위로 · 확인 시각 |', '| 목록 | 안 올린 반 위로 · 올린 시각 · 담당 선생님 |')])
    rep(find('2026-12-24', '10:10'), [('이름 ‘수신-기본’ · ‘수신-확인됨’. 확인 버튼은', '이름 ‘답지 보기-기본’ · ‘답지 보기-크게’. 크게 보기 버튼은')])
    rep(find('2026-12-28', '08:00'), [('12/23 과업을 고해상도 화면 기준으로 고침', '12/18 테스트 과업을 고해상도 화면 기준으로 고침')])

    # 12/17 01:10 샅샅이 점검: 기입표 예시 · 학습 목표에 남은 옛 주제(일정 변경 · 학부모 수신 · 찜 등)를 시험 앱으로
    def ff(date, t, fix):
        b = find(date, t); b.form_fix = dict(getattr(b, 'form_fix', {}) or {}, **fix); return b
    TEST_ROW = {'기록 양식': {'example': ['1', '○', '48초', '올리기 화면', '“어느 반으로 올라간 거지?”']}}
    ff('2026-12-17', '08:00', {'분석 기록': {'example': ['수업 끝나면 바로 다음 수업이라 올리기를 잊음', 'P2-04', '수업 끝에 올릴 반이 바로 보여야 함']}})
    ff('2026-12-17', '09:10', {'제작 기록': {'example': ['A 프로토타입', 'wireframe › A-시험 목록 → A-올리기-완료', '과업 1 끝까지 감', '재시험 창 닫기 연결 안 됨']}})
    ff('2026-12-17', '22:00', {'제작 기록': {'example': ['B 3장 · 연결', 'wireframe › B-첫 화면 → B-확인', '과업 1 끝까지 감', '없음']}})
    ff('2026-12-18', '08:00', {'파일럿 수정 목록': {'example': ['과업 문장에 “올리기” 버튼 이름이 그대로 나옴', '과업 문장', '“오늘 수업한 반 답지를 앱에 넣어 주세요”로 변경']}})
    for dt_, t_ in [('2026-12-21', '10:10'), ('2026-12-22', '08:00')]:
        ff(dt_, t_, {'고해상도 화면 확인': {'example': ['시험 목록-기본', '없음', '○', '○', '']}})
    ff('2026-12-23', '10:10', {'확인 현황 화면': {'label': '올림 현황 화면', 'fixed': ['모두 올림', '일부 올림', '아무도 안 올림', '다시 알리기 후']}})
    ff('2026-12-24', '08:00', {'PC 화면': {'example': ['시험 목록', '1280', '목록 + 답지 2단', '']}})
    ff('2026-12-24', '10:10', {'모바일 수신 화면': {'label': '답지 보기 화면', 'fixed': ['답지 보기-기본', '답지 보기-크게']}})
    ff('2026-12-28', '08:00', {'테스트 계획': {'example': ['T1', '오늘 수업한 반의 시험 답지를 올려 주세요', '도움 없이 올림 완료까지', '시간, 되돌림 수', '시험 목록']}})
    ff('2026-12-28', '09:00', {'파일럿 수정 목록': {'example': ['과업 문장에 “재시험” 버튼 이름이 그대로 나옴', '과업 문장', '“다음 주에 다시 볼 날을 정해 두세요”로 변경']}})
    ff('2026-12-28', '10:10', {'파일럿 수정 반영': {'example': ['과업 2 문장을 되물음', '“재시험을 넣으세요” → “다음 주에 다시 볼 날을 정해 두세요”']}})
    for dt_, t_ in [('2026-12-29', '08:00'), ('2026-12-29', '13:30'), ('2026-12-30', '13:30'), ('2026-12-31', '13:30')]:
        ff(dt_, t_, TEST_ROW)
    for dt_, t_ in [('2026-12-29', '10:10'), ('2026-12-30', '10:10')]:
        ff(dt_, t_, {'과업별 결과표': {'example': ['T1', '고른 안 · 1회차', '3 / 3', '1분 30초', '올리기 전 반 확인을 지나침', '1/3']}})
    b = ff('2026-12-29', '22:00', {'필요한지 판단': {'example': ['시험 목록', '빈 상태', '수업 없는 날 · 첫 사용자', '만든다']}})
    rep(b, [('(예: 찜-빈)', '(예: 시험 목록-빈)')])
    rep(find('2026-12-31', '09:00'), [('전달 버튼을 못 찾고 포기', '올리기 버튼을 못 찾고 포기')])
    ff('2026-12-31', '10:10', {'어디서: 스프레드시트': {'example': ['올림 현황을 못 찾음(4)', '목록 위에 안 올린 반 숫자', '올린 직후 현황으로 이동', '과업 2 성공']}})
    ff('2027-01-01', '08:00', {'수정 전후': {'example': ['03', '올린 결과 문구 추가', '수정-03 전', '수정-03 후', 'U2 · U3']}})
    ff('2027-01-01', '10:10', {'정리 방법': {'example': ['올리기 버튼이 너무 아래', '반영', '테스트 U3도 같은 곳에서 멈춤', '올리기 화면']}})
    rep(find('2027-01-04', '08:00'), [('| 6 | 전달 실패 시 동작 |', '| 6 | 올리기 실패 시 동작 |')])
    ff('2027-01-04', '10:10', {'어디서: 스프레드시트': {'example': ['1', '반 고르고 답지 올리기', '그 반 카드가 초록(올림)', '시험 목록', '주석 2']}})
    for dt_ in ['2027-01-05', '2027-01-06', '2027-01-07']:
        ff(dt_, '08:00', {'도구 반영 기록': {'example': ['시험 목록 화면', '정렬이 반 순서 대신 올린 순서', '답지 3건 올리기 → 목록에 표시됨', '없음(백업과 비교)']}})
    ff('2027-01-05', '22:00', {'기록 → 문제 문장': {'example': ['올리기 화면에서 저장하려다 버튼이 안 보여 멈춤', '23', '○', '그대로 · 3']}})
    ff('2027-01-08', '10:10', {'출시 후 측정표': {'example': ['E · A 답지 올리기 1건 걸린 시간', '3분 10초', '1분 20초', '-58%', '같은 정의, 1/15', '좋아짐. 단 재시험은 아직 따로 적음']}})
    b = ff('2027-01-08', '13:30', {'어디서: 현장(직원 PC)': {'label': '어디서: 현장(선생님 휴대폰)'}})
    rep(b, [('현장(직원 PC)', '현장(선생님 휴대폰)'), ('직원 1~2명', '선생님 1~2명')])
    b.why = '테스트 환경과 실제 업무는 다르다. 실제 답지 한 건을 올리는 모습을 봐야 현장에서 쓸 수 있는지 안다.'
    find('2027-01-08', '09:00').why = '테스트 환경과 실제 업무는 다르다. 기존 시험 · 답지가 그대로 있고 끝까지 눌러져야 선생님께 내놓을 수 있다.'
    find('2026-12-23', '10:10').why = '답지는 올리라고 말하는 것보다 “어느 반이 아직 안 올렸나”가 바로 보여야 한다. 안 올린 반을 보고 그 선생님께만 다시 알릴 수 있어야 단톡방에서 다시 묻는 일이 준다.'
    find('2026-12-24', '10:10').why = '나와 L은 수업 사이 휴대폰으로 답지를 확인한다. 답지 사진을 크게 보는 버튼을 엄지가 닿는 아래쪽에 크게 두는 이유다.'
    b = find('2026-12-24', '08:00')
    rep(b, [('직원이 PC에서 쓰는 1280px 화면을 만든다: 목록+상세 2단 또는 표.', '나와 L이 PC에서 답지를 모아 보는 1280px 화면을 만든다: 시험 목록 + 답지 2단.')])
    b.why = '선생님은 휴대폰으로 올리지만, 답지를 모아 보고 시험지를 만들 때는 PC를 쓴다. 넓은 화면에서도 깨지지 않아야 실제 웹 앱으로 낼 수 있다.'
    # 12/19 밤은 그날 아침에 고른 안만 본다
    rep(find('2026-12-19', '22:00'), [('A · B의 빠진 경우 찾기', '고른 안의 빠진 경우 찾기'), ('바뀐 흐름 A · B 그림을', '오늘 아침 고른 안의 바뀐 흐름 그림을')])


def week7h(weeks):
    # 12/17 01:05 형진 님: “피그마로는 만드는 거고 그걸로 테스트할 건 아니다. 따로 핸드폰에서 열리는 링크를 파서 해 볼 거야.”
    # → 12/17 09:10 = A 와이어 → 폰 테스트 링크, 12/17 22:00 = B 3장(그리기만), 12/18 08:00 = B 링크 + 둘 다 폰에서 + 파일럿.
    #   고해상도 테스트(12/29~)용 폰 링크는 12/27 오후, 고친 뒤 재확인용은 1/3 오전.
    # 안 한 블록: 12/11 따라 만들기 7 · 12/12 주간 기록 · 12/13 뜯어보기 2 → 12/26(토) 오후. 12/10 AI 해결안 넓히기는 방향이 이미 정해져 다시 넣지 않음(12/19 밤 AI 예외 찾기가 같은 역할).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a_, c_ in pairs: x = x.replace(a_, c_)
            return x
        b.steps = tuple(f(x) for x in b.steps); b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
        if getattr(b, 'note', ''): b.note = f(b.note)
    OLD_LINK = '테스트 화면: Figma 프로토타입 링크(흐름 ‘답지 올리기’ = A, ‘B 답지 올리기’ = B). Present 화면 오른쪽 위 Share prototype → Copy link로 얻고, 링크가 있는 누구나 볼 수 있게 되어 있어야 선생님 폰에서 로그인 없이 열린다.'
    NEW_LINK = '테스트 화면: 폰 테스트 링크 A(a.html) · B(b.html). Figma 와이어를 그대로 옮긴 화면이다. 선생님 폰에서 로그인 없이 열리는지 꼭 확인한다.'
    REQ = ('“첨부한 와이어 화면을 휴대폰에서 눌러 볼 수 있는 HTML 한 파일로 만들어 줘({f}). 화면 · 문구 · 배치는 캡처와 똑같이, 회색 와이어 그대로 둬. '
           '{flow} ‹ 는 앞 화면으로. 사진 넣기를 누르면 휴대폰 사진첩이 열리게 하고, 저장은 하지 않아. 폭은 휴대폰 화면에 맞춰 줘.”')

    # 12/17 09:10 A 폰 링크
    a = find('2026-12-17', '09:10')
    a.title = 'A 와이어로 폰 테스트 링크 만들기 (a.html)'
    a.steps = (
        '① Figma 와이어 A에서 과업 1 · 2에 쓰는 화면을 PNG로 내보낸다: 시험 목록 · 시험 추가 · 올리기(기본 · 빠짐 · 실패 · 완료) · 재시험 창 · 반 설정(20분).\n'
        '② AI 채팅에 PNG를 순서대로 붙이고 아래 요청문을 보낸다. 받은 파일을 열어 와이어와 다른 곳(문구 · 순서 · 빠진 버튼)을 말하면 AI가 고친다(50분).\n'
        '③ 링크를 만드는 곳에 a.html을 올리고 내 폰에서 열어 과업 1 · 2를 끝까지 눌러 본다. 멈추는 곳은 다시 AI에게 고쳐 달라고 한다(40분).',
        '다 된 모습\n그림:phone_link_a_done',
        '오늘 상황: 와이어 A는 12/16에 다 그렸다. Figma는 화면을 만드는 곳이고, 테스트는 이 화면을 옮긴 폰 링크로 한다(12/17 형진 님 결정). 그래서 오늘은 Figma에서 잇지 않고 링크를 만든다. 13:30에 이 링크로 E · A 선생님께 먼저 보여 드린다.',
        '요청문 (그대로 붙여 넣기)\n' + REQ.format(f='a.html', flow='시험 목록의 ＋ → 시험 추가 → 올리기 → 완료, 사진 없이 올리기 → 빠짐, 재시험 버튼 → 가운데 뜨는 재시험 창(바깥 누르면 닫힘), 반 설정 → 반 설정 화면으로 넘어가게 해 줘.'),
        '실제 학생 이름 · 전화번호는 캡처 전에 지운다. 와이어에 넣은 예시 반 이름(TPG 등)은 그대로 둬도 된다.',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', 'PNG 내보내기 (15분)', '어디: Figma › CASE01 디자인 › 와이어 A 섹션 · 오른쪽 Design 탭 맨 아래 ¶ 캔버스에서 시험 목록 Frame 이름 클릭 → Shift+클릭으로 위 화면들을 함께 고른다 ¶ 오른쪽 Design 탭 맨 아래 Export 줄 + → 1x 를 2x로 바꾸고 PNG 그대로 → Export N layers ¶ 내려받기 폴더에 화면 이름.png 파일이 여러 개 생기면 성공'],
            ['②', '빠진 화면 확인 (5분)', '어디: 내려받기 폴더 ¶ 과업 1 · 2를 머릿속으로 따라가며 필요한 화면이 다 있는지 본다 ¶ 빠졌으면 그 Frame만 골라 다시 Export']),
    )
    a.out = 'A 폰 테스트 링크(a.html)'
    a.chk = '폰에서 로그인 없이 열리고, 와이어 A와 같은 화면 · 문구로 과업 1 · 2가 끝까지 눌리는가.'
    a.form_fix = {'제작 기록': {'example': ['A 폰 링크', 'a.html (와이어 A PNG 8장)', '과업 1 끝까지 감', '재시험 창 바깥 눌러도 안 닫힘']}}
    a.note = ''

    # 12/17 13:30 빠른 확인
    rep(find('2026-12-17', '13:30'), [('오전에 이은 A 프로토타입을 E · A 선생님께 보여 드리고', '오전에 만든 A 폰 링크를 E · A 선생님 폰으로 열어 드리고')])

    # 12/17 08:00 준비
    rep(find('2026-12-17', '08:00'), [('파일럿은 프로토타입이 다 생기는 내일 아침에 한다', '파일럿은 A · B 링크가 다 생기는 내일 아침에 한다')])

    # 12/17 22:00 B 3장 (그리기만)
    b = find('2026-12-17', '22:00')
    b.title = 'B안 만들기형 3장 (A 컴포넌트 다시 쓰기)'
    nsteps = []
    for x in b.steps:
        if not isinstance(x, str): nsteps.append(x); continue
        if x.startswith('① 와이어 A 옆에'):
            x = x.split('\n③')[0] + '\n③ 세 장이 A와 같은 말(‘답지 사진’ · ‘올리기’)을 쓰는지 보고, 오전처럼 PNG로 내보내 둔다. B 폰 링크는 내일 아침에 만든다(15분).'
        elif x.startswith('오늘 상황'):
            x = '오늘 상황: 내일 13:30 테스트는 A · B 폰 링크로 한다. 오늘 밤은 B 3장을 그리기만 하고, 링크는 내일 08:00에 만든다. 시간이 넘치면 꾸미기는 하지 않는다.'
        elif x.startswith('Figma 조작'):
            x = x.split('\n| ③ |')[0] + '\n| ③ | PNG 내보내기 (15분) | 어디: 오른쪽 Design 탭 맨 아래 ¶ B-첫 화면 · B-사진 고르기 · B-확인을 Shift+클릭 → Export + → 2x · PNG → Export 3 layers ¶ 내려받기 폴더에 B 화면 3장이 생기면 성공 |'
        nsteps.append(x)
    b.steps = tuple(nsteps)
    b.out = '와이어 B 3장 · PNG 3장'
    b.chk = 'B 3장을 A 컴포넌트로 그렸고, A와 같은 말을 쓰며, PNG로 내보냈는가.'
    b.form_fix = {'제작 기록': {'example': ['B 3장', 'wireframe › B-첫 화면 · B-사진 고르기 · B-확인', 'A와 같은 말 씀', '없음']}}

    # 12/18 08:00 B 링크 + 점검 + 파일럿
    pre = find('2026-12-18', '08:00')
    pre.title = '테스트 직전 준비 (B 폰 링크 · A · B 끝까지 눌러 보기 · 파일럿)'
    pre.steps = (
        '① 어제 내보낸 B PNG 3장으로 b.html을 만든다. 요청문은 아래 그대로, 올리는 곳은 a.html과 같다. 어젯밤 B를 다 못 그렸으면 먼저 그린다(60분).\n'
        '② 두 링크를 폰에서 과업 1 · 2로 끝까지 눌러 보고, A와 B에서 같은 것을 가리키는 말을 하나로 맞춘다. 예를 들어 A는 ‘답지 사진’인데 B는 ‘답안 이미지’라면 Figma와 링크 둘 다 ‘답지 사진’으로 고친다(50분).\n'
        '③ 파일럿 15분: 가족이나 지인 폰으로 링크를 열어 주고 과업 1을 시켜 본다(없으면 직접). 문장을 되물으면 고친다. 마지막으로 다른 폰에서도 로그인 없이 열리는지 본다(50분).',
        '다 된 모습\n그림:test_ready_link_done',
        NEW_LINK,
        '요청문 (그대로 붙여 넣기)\n' + REQ.format(f='b.html', flow='B-첫 화면의 ＋ 만들기 → 사진 고르기 → 확인 → 올리기를 누르면 “TPG 답지를 올렸어요” 완료 화면으로 넘어가게 해 줘. 완료 화면은 a.html의 완료 화면과 같게.'),
        '용어: 파일럿은 진짜 테스트 전에 한 번 미리 해 보는 것이다. 화면보다 과업 문장과 진행 순서가 헷갈리지 않는지 보는 게 목적이다.',
    )
    pre.out = 'A · B 폰 테스트 링크 · 파일럿으로 고친 점'
    pre.chk = '두 링크 모두 과업 1 · 2가 마지막 화면까지 가고, 다른 폰에서도 로그인 없이 열리는가.'

    # 12/18 13:30 테스트
    rep(find('2026-12-18', '13:30'), [(OLD_LINK, NEW_LINK), ('직접 만든 와이어 프로토타입으로 테스트하려고', '직접 만든 와이어를 옮긴 폰 링크로 테스트하려고')])

    # 12/22 밤: 12/18 링크에서 시작
    rep(find('2026-12-22', '22:00'), [('“첨부한 화면을 HTML 파일로 만들어 줘(1222_고른안.html).', '12/18 테스트 링크 파일(a.html 또는 b.html)도 같이 첨부한다.\n“첨부한 화면을 HTML 파일로 만들어 줘(1222_고른안.html).')])

    # 12/27(일) 오후: 고해상도 폰 링크 (12/29~31 테스트용)
    hl = _new('16:00-17:00', '제작', '고해상도 화면으로 폰 테스트 링크 다시 만들기', [], [
        '① 오늘 오전 Figma 전체 프로토타입에서 과업 1 · 2에 쓰는 고해상도 화면을 PNG(2x)로 내보낸다(15분).\n'
        '② 12/18 테스트 링크 파일과 PNG를 AI 채팅에 붙이고 “링크 화면을 이 PNG와 똑같이 바꿔 줘. 넘어가는 순서는 그대로.”라고 보낸다. 받은 파일을 같은 곳에 새 이름(hifi.html)으로 올린다(30분).\n'
        '③ 내 폰에서 과업 1 · 2를 끝까지 눌러 보고, Figma와 색 · 문구가 다른 곳을 고친다(15분).',
        '다 된 모습\n' + T(['확인', '결과'], ['Figma 고해상도와 같은 색 · 문구', '✓'], ['과업 1 · 2 끝까지 눌림', '✓'], ['로그인 없이 열림', '✓ (링크를 12/28 파일럿 · 12/29 테스트 메모에 붙임)']),
    ], '고해상도 폰 테스트 링크(hifi.html)', '고해상도 화면과 같은 색 · 문구로 과업 1 · 2가 폰에서 끝까지 눌리는가.',
       '12/29~31 선생님 테스트도 폰 링크로 한다. 링크가 Figma와 다르면 무엇을 테스트했는지 설명할 수 없다.', '2026-12-27')
    hl.purpose_label = '목적'; hl.bid = 'w08d6x1'; hl.extra = True
    _day(weeks, '2026-12-27').blocks.append(hl)
    rep(find('2026-12-28', '09:00'), [('| 깨진 연결 · 막힌 화면 | 프로토타입 연결 고치기 |', '| 깨진 연결 · 막힌 화면 | 폰 링크(hifi.html) · 프로토타입 연결 고치기 |')])
    rep(find('2026-12-29', '08:00'), [('프로토타입이 휴대폰에서 끝까지 눌리는지', '폰 테스트 링크(hifi.html)가 휴대폰에서 끝까지 눌리는지'), ('(U1·U2 진행표 · 프로토타입 · 기록 양식)', '(U1·U2 진행표 · 폰 링크 · 기록 양식)')])
    r = find('2027-01-03', '09:00')
    r.steps = r.steps + ('폰 링크도 고친 화면으로 바꾼다: 1/1 · 1/2에 고친 Frame만 PNG로 내보내 hifi.html과 함께 AI 채팅에 붙이고 “고친 화면만 이 PNG처럼 바꿔 줘”라고 보낸다. 재확인은 이 링크로 한다(20분).',)

    # 채점은 PC, L 쌤은 폰일 수도 (12/17 형진 님)
    find('2026-12-24', '08:00').why = '채점할 때는 PC로 답지를 본다. 넓은 화면에서 시험 목록과 답지를 같이 볼 수 있어야 실제 업무에 쓸 수 있다.'
    rep(find('2026-12-24', '08:00'), [('나와 L이 PC에서 답지를 모아 보는 1280px 화면을 만든다', '채점할 때 PC에서 답지를 모아 보는 1280px 화면을 만든다')])
    b24 = find('2026-12-24', '10:10')
    rep(b24, [('나와 채점 담당 L이 올라온 답지를 보고 시험지를 만드는 화면(모바일)', 'L 쌤처럼 휴대폰으로 올라온 답지를 보는 화면(모바일)')])
    b24.why = '채점은 PC로 하지만 L 쌤은 휴대폰으로 답지를 볼 수 있다. 휴대폰에서도 답지를 크게 볼 수 있어야 하고, 그 버튼은 엄지가 닿는 아래쪽에 둔다.'

    # 안 한 블록 → 12/26(토) 오후
    d26 = _day(weeks, '2026-12-26')
    for (od, ot, nt_, bid, nm) in [('2026-12-12', '14:10', '15:10-15:40', 'w08d5x1', '6주차'),
                                   ('2026-12-11', '22:00', '15:50-16:50', 'w08d5x2', None),
                                   ('2026-12-13', '15:10', '17:00-17:30', 'w08d5x3', None)]:
        src = find(od, ot)
        nb = copy.deepcopy(src)
        nb.when = getattr(src, 'when', '') or f'{od[5:]} {ot}'
        nb.t = nt_; nb.bid = bid; nb.extra = True
        if nm: nb.title = f'주간 기록 ({nm} · 밀린 것)'
        nb.note = f'원래 {int(od[5:7])}/{int(od[8:])} 블록이다. 와이어 작업이 길어져 못 해서 주말로 옮겼다(12/17 형진 님 확인).' + (' 30분 안에 짧게 적는다.' if nm else '')
        d26.blocks.append(nb)
    # 목적 · 참고 글도 폰 링크 기준으로
    find('2026-12-17', '08:00').why = '내일 13:30 테스트에서 A와 B를 같은 일로 시켜 봐야 12/19에 숫자로 한 안을 고를 수 있다.'
    find('2026-12-17', '09:10').why = '선생님 테스트는 폰에서 눌러 볼 수 있는 화면이 있어야 한다. 그린 와이어 A를 그대로 폰 링크로 옮긴다.'
    q = find('2026-12-17', '13:30')
    q.why = '내일 테스트 전에 실제 선생님이 A에서 어디서 멈추는지 직접 본다. 과업 문장이나 화면에서 크게 막히는 곳을 미리 고칠 수 있다.'
    rep(q, [('A 프로토타입이 생기는 12/17로', 'A 폰 링크가 생기는 12/17로')])
    b = find('2026-12-17', '22:00')
    b.why = '12/18 테스트에서 선생님이 같은 시험을 A로 한 번, B로 한 번 올려 봐야 화면 수와 멈춘 곳을 비교할 수 있다.'
    rep(b, [('그림:b_make_three_done', '그림:b_three_png_done')])
    find('2026-12-18', '08:00').why = '13:30 테스트에서 링크가 멈추거나 A · B 문구가 달라 비교가 틀어지지 않게 한다.'
    t3 = find('2026-12-18', '13:30')
    if getattr(t3, 'place', ''): t3.place = t3.place.replace('(T1 · T2 결과)', '(T1 · T2 · T3 결과)')


def week7i(weeks):
    # 12/17 13:28 형진 님: “왜 미리 과업을 시켜? 테스트 내일이라며” → 12/17 13:30 E · A 빠른 확인은 12/18 08:00 ③ 파일럿과 같은 일이라 뺀다.
    d = _day(weeks, '2026-12-17')
    d.blocks = [b for b in d.blocks if not b.t.startswith('13:30')]
    for b in d.blocks:
        if b.t.startswith('08:00'):
            b.note = '12/16 10:10 과업 · 부탁 블록을 옮겼다(와이어 A 마무리로 못 해서). 과업을 미리 시켜 보는 파일럿은 12/18 08:00 ③에서 한 번만 한다.'
        if b.t.startswith('09:10'):
            b.steps = tuple(x.replace(' 13:30에 이 링크로 E · A 선생님께 먼저 보여 드린다.', ' 이 링크는 내일 아침 파일럿과 13:30 테스트에 쓴다.') if isinstance(x, str) else x for x in b.steps)


def week7j(weeks):
    # 12/17 13:38 형진 님(Figma 스터디 스레드): B에서 A와 다른 건 첫 화면과 시험 추가(반 고르기 칸)뿐. 사진은 A처럼 사진첩.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    b = find('2026-12-17', '22:00')
    b.title = 'B안 만들기형 2장 (A 화면 복제해서 고치기)'
    b.steps = (
        '① A의 시험 목록을 복제해 B-첫 화면으로 고친다: 답지 올린 반만 남기고, 반 카드의 ⊕를 빼고, 오른쪽 아래에 ‘＋ 만들기’ 버튼을 둔다(25분).\n'
        '② A의 시험 추가를 복제해 B-시험 추가로 고친다: 맨 위에 ‘반 고르기 ▾’ 칸만 더하고 제목은 ‘시험 추가’ 그대로 둔다. 사진은 A처럼 휴대폰 사진첩에서 고른다(20분).\n'
        '③ 두 장이 A와 같은 말(‘답지 사진’ · ‘올리기’)을 쓰는지 보고 PNG로 내보낸다. B 폰 링크는 내일 아침에 만든다(15분).',
        '다 된 모습\n그림:b_two_png_done',
        '오늘 상황: 내일 13:30 테스트는 A · B 폰 링크로 한다. B에서 A와 다른 화면은 이 2장뿐이고, 완료 · 반 설정 · 재시험 창 · 이미지 편집은 A 것을 그대로 쓴다(12/17 형진 님 확인).',
        'A와 B의 차이: A는 반 카드의 ⊕에서 시작한다(반을 먼저 고름). B는 ＋ 만들기에서 시작해 시험 추가 화면에서 반을 고른다.',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', 'B-첫 화면 (25분)', '어디: Figma › CASE01 디자인 캔버스 ¶ Section(Shift+S) → 와이어 A 섹션 오른쪽에 끌기 → 이름 와이어 B ¶ A의 시험 목록 Frame 이름 클릭 → Ctrl+D → 와이어 B 안으로 끌기 → 이름 B-첫 화면 ¶ 안 올린 반 카드 Delete, 남은 카드의 ⊕ Delete ¶ Assets(Alt+2)에서 A의 버튼 컴포넌트를 오른쪽 아래에 끌어 놓고 글자를 ＋ 만들기로'],
            ['②', 'B-시험 추가 (20분)', '어디: 와이어 B 섹션 ¶ A의 시험 추가 Frame 이름 클릭 → Ctrl+D → 와이어 B 안으로 → 이름 B-시험 추가 ¶ Assets에서 A의 입력 칸 컴포넌트를 맨 위에 끌어 놓고 글자를 반 고르기 ▾로 ¶ 나머지 칸은 건드리지 않는다'],
            ['③', 'PNG 내보내기 (15분)', '어디: 오른쪽 Design 탭 맨 아래 ¶ B-첫 화면 · B-시험 추가를 Shift+클릭 → Export + → 2x · PNG → Export 2 layers ¶ 내려받기 폴더에 2장이 생기면 성공']),
    )
    b.out = '와이어 B 2장 · PNG 2장'
    b.chk = 'B 2장을 A 화면 복제로 만들었고, A와 같은 말을 쓰며, PNG로 내보냈는가.'
    b.form_fix = {'제작 기록': {'example': ['B 2장', 'wireframe › B-첫 화면 · B-시험 추가', 'A와 같은 말 씀', '없음']}}
    pre = find('2026-12-18', '08:00')
    def f(x):
        if not isinstance(x, str): return x
        return (x.replace('어제 내보낸 B PNG 3장으로 b.html을 만든다', '어제 내보낸 B PNG 2장과 A PNG(완료 · 반 설정 등 같이 쓰는 화면)로 b.html을 만든다')
                 .replace('B-첫 화면의 ＋ 만들기 → 사진 고르기 → 확인 → 올리기를 누르면', 'B-첫 화면의 ＋ 만들기 → B-시험 추가(반 고르기 · 사진은 사진첩) → 올리기를 누르면'))
    pre.steps = tuple(f(x) for x in pre.steps)


def week7k(weeks):
    # 12/17 19:55 형진 님: “선생님은 E, A로 하는 건데” → 12/18 테스트 = E · A 선생님 두 분. 안 이름과 헷갈리지 않게 ‘A안 · B안’, ‘E 선생님 · A 선생님’으로 쓴다.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a_, c_ in pairs: x = x.replace(a_, c_)
            return x
        b.steps = tuple(f(x) for x in b.steps); b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
        if getattr(b, 'note', ''): b.note = f(b.note)
        if getattr(b, 'place', ''): b.place = f(b.place)
        if getattr(b, 'why', ''): b.why = f(b.why)
    t = find('2026-12-18', '13:30')
    t.t = '13:30-14:00'
    rep(t, [('A · B 테스트 T1 · T2 · T3 (한 사람 10분)', 'A안 · B안 테스트 (E · A 선생님, 한 분 10분)'),
            ('T1은 A → B, T2는 B → A, T3은 A → B 순서로 하게 한다', 'E 선생님은 A안 → B안, A 선생님은 B안 → A안 순서로 하게 한다'),
            ('(한 사람 7분)', '(한 분 7분)'),
            ('세 분을 13:30부터 이어서 한다. 한 분 10분, 사이에 2~3분 메모 정리.', 'E · A 선생님 두 분을 13:30부터 이어서 한다. 한 분 10분, 사이에 2~3분 메모 정리.'),
            ('T1 · T2 · T3 줄', 'E · A 선생님 줄'), ('(T1 · T2 · T3 결과)', '(E · A 선생님 결과)')])
    t.note = '12/17 · 18 이틀로 나눴던 테스트를 12/18 한 번으로 모았다. 테스트는 E · A 선생님 두 분(12/17 형진 님 확인).'
    rep(find('2026-12-18', '22:00'), [('T1 · T2 · T3 줄', 'E · A 선생님 줄'),
            ('맞으면 그 결론을 ‘아직 모름’으로 두고 내일 T3 결과와 같이 보며', '맞으면 그 결론을 ‘아직 모름’으로 두고 12/29 고해상도 테스트에서 다시 보며')])
    rep(find('2026-12-18', '08:00'), [('과업 1 · 2로 끝까지', '과업 1 · 2로 끝까지')])
    rep(find('2026-12-19', '09:00'), [('T1 · T2 · T3 정리', 'E · A 선생님 테스트 정리'), ('T1 · T2 · T3 기록을 옮긴다 → 세 사람 숫자로', 'E · A 선생님 기록을 옮긴다 → 두 분 숫자로'),
            ('T1 · T2 · T3 옮기기 (30분)', '두 분 기록 옮기기 (30분)'), ('세 사람 평균으로 다시 적는다 ¶ 세 사람 중 두 사람 이상이 같은 곳에서 멈췄으면 그 안의 문제로 본다', '두 분 평균으로 다시 적는다 ¶ 두 분 다 같은 곳에서 멈췄으면 그 안의 문제로 본다'),
            ('세 사람 숫자가', '두 분 숫자가')])
    rep(find('2026-12-19', '13:00'), [('— T1 · T3 멈춤', '— E · A 선생님 둘 다 멈춤'), ('두 사람 이상 멈춘 곳 → 한 사람', '두 분 다 멈춘 곳 → 한 분')])
    rep(find('2026-12-19', '14:10'), [('(선생님 3명, 과업 2개, A · B 순서 바꿔서)', '(선생님 2명, 과업 2개, A안 · B안 순서 바꿔서)')])


def week7l(weeks):
    # 12/17 19:58 형진 님 “실무 기준으로 판단” → 과업 2개(A안 · B안이 실제로 다른 곳까지 비교): 과업 1 TPG 올리기, 과업 2 TPC 올렸는지 보고 없으면 올리기.
    # E · A 선생님 각자 두 안 × 두 과업. 기록 = 인터뷰 기록 탭 28~39행(8줄 + 마무리 질문 2줄).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a_, c_ in pairs: x = x.replace(a_, c_)
            return x
        b.steps = tuple(f(x) for x in b.steps); b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
    TASKS = '과업 문장 (이대로 읽어 드린다)\n' + T(['과업', '문장'], ['과업 1', '테스트로 TPG 반 답지 한번 올려 주세요.'], ['과업 2', 'TPC 반 답지가 올라가 있는지 보고, 없으면 올려 주세요.'])
    pre = find('2026-12-18', '08:00')
    rep(pre, [('과업 1을 시켜 본다', '과업 1 · 2를 시켜 본다')])
    pre.steps = pre.steps[:3] + (TASKS,) + pre.steps[3:]
    t = find('2026-12-18', '13:30')
    rep(t, [('② 과업 문장을 읽어 드리고, E 선생님은 A안 → B안, A 선생님은 B안 → A안 순서로 하게 한다.',
             '② 과업 1 · 2 문장을 읽어 드리고, E 선생님은 A안 → B안, A 선생님은 B안 → A안 순서로 두 안 모두에서 과업 1 · 2를 하게 한다.'),
            ('끝나고 10분 안에 시트 A · B 테스트 표에 옮긴다', '끝나고 10분 안에 시트 인터뷰 기록 탭 28~39행(선생님 × 안 × 과업 8줄 + 마무리 질문 2줄)에 옮긴다'),
            ('(한 분 7분)', '(한 분 10분)')])
    t.steps = t.steps[:3] + (TASKS,) + t.steps[3:]
    rep(find('2026-12-19', '14:10'), [('(선생님 2명, 과업 2개, A안 · B안 순서 바꿔서)', '(선생님 2명, 과업 2개, A안 · B안 순서 바꿔서)')])
    rep(find('2026-12-20', '09:00'), [('과업 1 · 2를 처음부터 끝까지 눌러 본다', '12/18 테스트 과업 1 · 2를 처음부터 끝까지 눌러 본다')])

    # 12/17 20:00 형진 님(카드 선택): 테스트 반 이름은 지어낸 이름 — TPG → QRS, TPC → XYZ, 이미 올린 반 MNO
    for dt_ in ['2026-12-18', '2026-12-19', '2026-12-20']:
        for b in _day(weeks, dt_).blocks:
            rep(b, [('TPG', 'QRS'), ('TPC', 'XYZ'), ('TPH', 'MNO')])
    t = find('2026-12-18', '13:30')
    t.steps = t.steps[:4] + ('테스트 화면의 반 이름은 지어낸 이름이다: QRS · XYZ는 아직 안 올린 반, MNO는 이미 올린 반.',) + t.steps[4:]


def week7m(weeks):
    # 12/17 밤 점검(week7k · week7l 뒤). 12/18: 하루 제목 ‘2일차 (T3)’가 옛 배치 그대로 → E · A 선생님 테스트. 테스트 기록 표는 시트 인터뷰 기록 탭 ‘A · B 테스트 (12/18)’에 있다(12/17 밤 확인).
    # 12/19: 09:00 · 13:00 · 14:10이 12/12 이전 형식(오늘 할 일 · 왜 · 어디: 순서표, 행 번호) → 목적 · 넣을 곳 · 할 일 3개 · 다 된 모습.
    # 핵심 발견 줄 · 고르기 · 판단은 직접, 숫자 정리 · 고칠 목록 초안 · 요약 초안은 AI(12/12 기준). 안 이름은 ‘A안 · B안’, 사람은 ‘E 선생님 · A 선생님’(week7k).
    # 3시간 과제(extra)도 같은 형식. 시간 · 기록 칸 라벨(out · chk)은 그대로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    _day(weeks, '2026-12-18').title = 'A안 · B안 테스트 (E · A 선생님)'
    _day(weeks, '2026-12-19').title = 'A안 · B안 고르기와 고칠 목록'

    pk = find('2026-12-19', '09:00')
    pk.title = 'E · A 선생님 테스트 정리하고 A안 · B안 중 고르기'
    pk.purpose_label = '목적'
    pk.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (고른 안과 이유)'
    pk.why = 'E · A 선생님이 같은 과업을 A안과 B안으로 해 본 기록이 모였다. 숫자와 멈춘 곳으로 한 안을 골라 두어야 면접에서 “왜 이 안을 골랐나요?”에 근거를 들어 답할 수 있다.'
    pk.steps = (
        '① 어제 메모를 다시 읽고, 본 것만 한 줄에 하나씩 가설 탭 핵심 발견 맨 아래에 적는다. “E 선생님은 B안에서 반 고르기 칸을 지나쳤다 (12/18)”처럼 쓰고 내 생각은 넣지 않는다. 직접 본 사람이 써야 근거가 된다(50분).\n'
        '② 채팅에 “인터뷰 기록 탭 A · B 테스트 표로 두 분 숫자 나란히 정리해 줘”라고 보내면 AI가 표 아래에 안마다 평균 걸린 시간, 화면 수, 멈춘 곳 수, 도움 없이 끝낸 분 수를 적는다. 형진 님은 메모와 숫자가 맞는지만 확인한다(20분).\n'
        '③ 숫자와 어젯밤 AI 점검 메모를 보고 한 안을 고른다. 결정 기록 탭 12/11 줄 바로 아래에 줄을 하나 넣어 날짜, 정할 것, 선택지, 고른 것, 이유를 적고, 이유에는 두 분 숫자와 진 안에서 가져올 점을 같이 쓴다. 결과 칸은 출시 뒤에 채운다(40분).',
        '다 된 모습\n그림:pick_ab_done',
        '고르는 기준: 두 분 다 같은 곳에서 멈췄으면 그 안의 문제로 본다. 두 분뿐이라 숫자 차이가 작으면 12/11에 정한 기준(잊지 않게 보이는가, 화면 5개 이하인가, 1/8까지 만들 수 있는가)으로 정하고, 확실하지 않은 점은 12/29 테스트에서 다시 본다.',
    )

    fx = find('2026-12-19', '13:00')
    fx.title = '고른 안 고칠 목록 (AI 초안 → 내 판단)'
    fx.purpose_label = '목적'
    fx.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트로 고친 점)'
    fx.why = '테스트에서 멈춘 곳을 무엇부터 고칠지 정해 둬야 내일 보완을 빠뜨리지 않는다. 무엇을 왜 고쳤는지가 사례의 개선 과정 근거가 된다.'
    fx.steps = (
        '① 채팅에 “인터뷰 기록 탭 A · B 테스트 표로 고른 안의 고칠 목록 초안 만들어 줘. 줄마다 고칠 곳과 근거(누가 어디서 멈췄나)를 붙여 줘”라고 보낸다(10분).\n'
        '② 줄마다 기록과 맞는지 보고 고칠지 뺄지 정한다. 빼거나 바꾼 줄에는 이유를 한 줄 달고, 진 안에서 가져올 점이 있으면 한 줄 더한다(35분).\n'
        '③ 두 분 다 멈춘 곳, 한 분이 멈춘 곳, 내 생각 순으로 번호를 달고 목록을 Figma 고른 안 섹션 옆에 붙여 둔다. 내일 오전에 이 번호대로 고친다(15분).',
        '다 된 모습\n그림:fix_list_done',
        'Figma 조작 (따라 하기)\n' + ST(
            ['③', '목록 붙이기 (5분)', '어디: Figma › CASE01 디자인 캔버스 › 고른 안 섹션 오른쪽 빈 곳 ¶ 채팅에서 고친 목록을 복사한다 ¶ 툴바 T(Text) → 섹션 오른쪽 빈 곳 클릭 → Ctrl+V → Esc ¶ 섹션 옆에 번호 붙은 목록 글자가 보이면 성공']),
    )

    sm = find('2026-12-19', '14:10')
    sm.title = '테스트 결과 세 문장 (사례 요약 탭)'
    sm.purpose_label = '목적'
    sm.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (요약 단락)'
    sm.why = '사례 페이지에서 “두 안을 선생님 두 분께 테스트해서 골랐다”는 부분이 된다. 문제 문장과 이어져야 읽는 사람이 왜 이 안인지 바로 이해한다.'
    sm.steps = (
        '① 채팅에 “사례 요약 탭 테스트 결과 칸에 세 문장 초안 넣어 줘”라고 보내면 AI가 누구를 어떻게 테스트했는지, 숫자, 고른 안과 고칠 점을 세 문장으로 넣는다(10분).\n'
        '② 기록과 다른 숫자나 부풀린 말이 없는지 보고 고친다. 고친 곳은 무엇을 왜 고쳤는지 한 줄 남긴다(25분).\n'
        '③ 같은 탭의 ‘문제 (12/8 확정)’ 칸과 이어 읽어, 고른 안이 반을 찾고 올렸는지 확인하는 단계를 줄였다고 말할 수 있는지 본다. 말이 안 되면 숨기지 말고 남는 문제로 적는다(15분).',
        '다 된 모습\n그림:test_summary_done',
    )

    th = find('2026-12-19', '15:10')
    task = th.steps[0]
    th.purpose_label = '목적'
    th.place = '면접 준비 › 과제 전형 연습 (포트폴리오에는 넣지 않음)'
    th.steps = (
        '① 메모장에 누가 언제 왜 이 일을 하는지, 확인 안 된 가정 3개, 주 사용자 한 명의 성공 시나리오와 실패 상황 2개를 적는다(50분).\n'
        '② Figma 새 파일에 화면 흐름을 한 줄로 그리고 회색 와이어 3~5장을 만든 뒤, 가장 중요한 화면 2~3장만 완성도 있게 다듬는다. 오류나 빈 상태 화면을 한 장은 꼭 넣는다(110분).\n'
        '③ 문제, 결정 3개와 이유, 화면, 다음에 확인할 것 순서로 정리 한 장을 만든다. 3시간을 넘겼으면 어느 단계에서 넘겼는지 적는다(20분).',
        '다 된 모습\n그림:take_home_done',
        task,
    )


def week7n(weeks):
    # 12/17 22:45 형진 님 승인: 링크 반 이름(ABC · BCD · CDE)과 실수 중심 기록으로 12/18 블록 맞춤
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a_, c_ in pairs: x = x.replace(a_, c_)
            return x
        b.steps = tuple(f(x) for x in b.steps); b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
        if getattr(b, 'note', ''): b.note = f(b.note)
        if getattr(b, 'why', ''): b.why = f(b.why)

    # 12/17 22:45 형진 님: 실제 링크(hkjk8878.github.io/teuim/test/a.html · b.html)의 반 이름 ABC · BCD(안 올림) · CDE(올림)에 맞춤.
    # 보고 바로 하는 과업이라 ‘멈춘 곳’ 대신 실수 · 헷갈린 점, 시간 · 화면 수는 링크 기록(오른쪽 위 구석 3번)으로.
    for dt_ in ['2026-12-18', '2026-12-19', '2026-12-20']:
        for b in _day(weeks, dt_).blocks:
            rep(b, [('QRS', 'ABC'), ('XYZ', 'BCD'), ('MNO', 'CDE')])
    LINK2 = '테스트 화면: https://hkjk8878.github.io/teuim/test/a.html (A안) · https://hkjk8878.github.io/teuim/test/b.html (B안). 선생님 폰에서 로그인 없이 열리는지 꼭 확인한다.'
    for t_ in ['08:00', '13:30']:
        b = find('2026-12-18', t_)
        b.steps = tuple(LINK2 if (isinstance(x, str) and x.startswith('테스트 화면: 폰 테스트 링크')) else x for x in b.steps)
    t = find('2026-12-18', '13:30')
    rep(t, [('묻지 않고 지켜보면서 시작 · 끝 시각, 멈춘 곳은 [멈춤], 한 말은 “따옴표”로 적는다(한 분 10분).',
             '묻지 않고 지켜보면서 실수(다른 반 누름 · 이미 올린 반을 또 올림 등)와 헷갈려한 곳, 한 말은 “따옴표”로 적는다. 과업이 끝날 때마다 링크 오른쪽 위 구석을 빠르게 3번 눌러 뜨는 기록(화면 수 · 초)을 옮긴다(한 분 10분).'),
            ('끝나고 10분 안에 시트 인터뷰 기록 탭 28~39행(선생님 × 안 × 과업 8줄 + 마무리 질문 2줄)에 옮긴다',
             '끝나고 10분 안에 시트 인터뷰 기록 탭 28~39행에 옮긴다. 과업 2 줄에는 BCD가 안 올라간 걸 맞게 알아챘는지(예 · 아니오)도 적는다'),
            ('테스트 화면의 반 이름은 지어낸 이름이다: ABC · BCD는 아직 안 올린 반, CDE는 이미 올린 반.', '테스트 링크의 반: ABC · BCD는 아직 안 올린 반, CDE는 이미 올린 반(B안 첫 화면에는 CDE만 보인다).')])
    t.steps = tuple(x.replace('용어: 멈춘 곳은 5초 넘게 손이 멈추거나, 앞 화면으로 되돌아가거나, “이거 어디 눌러요?”처럼 물은 곳이다.', '용어: 실수는 다른 반을 누르거나, 앞 화면으로 되돌아가거나, “이거 어디 눌러요?”처럼 물은 것이다.') if isinstance(x, str) else x for x in t.steps)
    t.why = 'A안과 B안 중 어느 쪽이 선생님에게 더 빠르고 실수가 적은지, 안 올린 반을 바로 알아채는지 확인한다. 12/19에 한 안을 고를 근거가 된다.'


def week7o(weeks):
    # 12/18 밤 점검. 12/19: week7n이 12/18만 ‘실수 · 헷갈린 점’으로 바꿔서 12/19 09:00 · 13:00 · 14:10에 ‘멈춘 곳’이 남았다.
    # 시트 인터뷰 기록 탭 A · B 테스트 표 열(12/18 밤 확인): 실수 · 헷갈린 점 · 한 말 · 걸린 시간(초, 링크 기록) · 화면 수(링크 기록) · 도움 없이 · BCD 안 올린 걸 맞게 알았나.
    # 12/18 밤 기준 표는 비어 있다 → 12/19 09:00 ①에 ‘비어 있으면 메모로 먼저 채운다’.
    # 12/20: 하루 제목에 없는 ‘빠른 확인’이 남음, 09:00 · 13:00 · 14:10 · 15:10이 12/12 이전 형식 → 목적 · 넣을 곳 · 할 일 3개 · 다 된 모습.
    # 시간 · 기록 칸 라벨(out · chk 표)은 그대로, chk 문장만 새 기준에 맞춤.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))

    pk = find('2026-12-19', '09:00')
    pk.why = 'E · A 선생님이 같은 과업을 A안과 B안으로 해 본 기록이 모였다. 걸린 시간과 실수, 안 올린 반을 알아챘는지로 한 안을 골라 두어야 면접에서 “왜 이 안을 골랐나요?”에 근거를 들어 답할 수 있다.'
    pk.steps = (
        '① 인터뷰 기록 탭 A · B 테스트 표가 비어 있으면 어제 메모로 먼저 채운다. 그다음 본 것만 한 줄에 하나씩 가설 탭 핵심 발견 맨 아래에 적는다. “E 선생님은 B안 시험 추가에서 반 칸을 비운 채 사진부터 넣으려 했다 (12/18)”처럼 쓰고 내 생각은 넣지 않는다. 직접 본 사람이 써야 근거가 된다(50분).\n'
        '② 채팅에 “인터뷰 기록 탭 A · B 테스트 표로 두 분 숫자 나란히 정리해 줘”라고 보내면 AI가 안마다 평균 걸린 시간, 화면 수, 실수 수, 도움 없이 끝낸 분, BCD가 안 올라간 걸 맞게 안 분을 정리한다. 형진 님은 메모와 숫자가 맞는지만 확인한다(20분).\n'
        '③ 숫자와 어젯밤 AI 점검 메모를 보고 한 안을 고른다. 결정 기록 탭 12/11 줄 바로 아래에 줄을 하나 넣어 날짜, 정할 것, 선택지, 고른 것, 이유를 적고, 이유에는 두 분 숫자와 진 안에서 가져올 점을 같이 쓴다. 결과 칸은 출시 뒤에 채운다(40분).',
        '다 된 모습\n그림:pick_ab_done',
        '고르는 기준: 두 분 다 같은 곳에서 실수하거나 헷갈렸으면 그 안의 문제로 본다. 두 분뿐이라 숫자 차이가 작으면 12/11에 정한 기준(잊지 않게 보이는가, 화면 5개 이하인가, 1/8까지 만들 수 있는가)으로 정하고, 확실하지 않은 점은 12/29 테스트에서 다시 본다.',
    )

    fx = find('2026-12-19', '13:00')
    fx.why = '테스트에서 실수하거나 헷갈린 곳을 무엇부터 고칠지 정해 둬야 내일 보완을 빠뜨리지 않는다. 무엇을 왜 고쳤는지가 사례의 개선 과정 근거가 된다.'
    fx.steps = tuple(
        x.replace('근거(누가 어디서 멈췄나)', '근거(누가 어디서 실수하거나 헷갈렸나)')
         .replace('두 분 다 멈춘 곳, 한 분이 멈춘 곳, 내 생각 순으로', '두 분 다 실수하거나 헷갈린 곳, 한 분만 그랬던 곳, 내 생각 순으로')
         .replace('Figma › CASE01 디자인 캔버스 › 고른 안 섹션', 'Figma › Case01_시험앱 › wireframe 페이지 › 고른 안 섹션')
        if isinstance(x, str) else x for x in fx.steps)

    sm = find('2026-12-19', '14:10')
    sm.steps = tuple(
        x.replace('누구를 어떻게 테스트했는지, 숫자, 고른 안과 고칠 점을', '누구를 어떻게 테스트했는지, 걸린 시간과 실수 같은 숫자, 고른 안과 고칠 점을')
        if isinstance(x, str) else x for x in sm.steps)

    # ── 12/20 ──
    _day(weeks, '2026-12-20').title = '고른 안 보완과 주간 정리'

    fw = find('2026-12-20', '09:00')
    fw.title = '고른 안 와이어 보완 (Figma)'
    fw.purpose_label = '목적'
    fw.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트 전 화면과 고친 화면)'
    fw.why = '어제 정한 고칠 목록대로 와이어를 고친다. 테스트 전 화면을 남겨 두면 무엇을 왜 바꿨는지 사례 페이지에 나란히 보여 줄 수 있다. 와이어는 손 실력을 보여 주는 결과물이라 직접 고친다.'
    fw.steps = (
        '① 고칠 화면을 복사해 옆에 두고 이름 끝에 ‘-테스트 전’을 붙인다. 원래 화면을 고치고, 복사본은 그대로 둔다(10분).\n'
        '② 어제 붙여 둔 고칠 목록을 1번부터 고친다. 다 고친 줄은 목록 앞에 ✓를 붙인다(80분).\n'
        '③ Present로 12/18 테스트 과업 두 개를 처음부터 끝까지 눌러 보고, 연결이 끊긴 곳이 있으면 고친다(30분).',
        '다 된 모습\n그림:fix_wire_done',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '테스트 전 복사본 (10분)', '어디: Figma › Case01_시험앱 › wireframe 페이지 › 고른 안 섹션 ¶ 고칠 화면 Frame 이름을 클릭해 선택 → Ctrl+D(Duplicate) → 복사본이 겹쳐 생긴다 ¶ 복사본을 왼쪽 빈 곳으로 끌어 놓는다 ¶ 레이어 패널에서 복사본 이름 더블클릭 → 끝에 -테스트 전 → Enter ¶ 원래 화면 왼쪽에 ‘○○-테스트 전’이 보이면 성공'],
            ['③', '눌러 보기 (30분)', '어디: 오른쪽 위 ▷(Present) ¶ 과업 1 “ABC 반 답지 올리기”, 과업 2 “BCD 반 올렸는지 보고 없으면 올리기”를 차례로 눌러 본다 ¶ 누르는데 안 넘어가는 곳은 Esc → 오른쪽 Prototype 탭을 열고 그 버튼에서 다음 화면으로 연결선을 다시 끌어 잇는다 ¶ 두 과업이 끝 화면까지 가면 성공']),
    )
    fw.chk = '고칠 목록의 줄마다 ✓가 있거나 못 고친 이유가 적혀 있는가, 테스트 전 복사본이 옆에 있는가.'

    rl = find('2026-12-20', '13:00')
    rl.title = '남은 화면 목록 (디자인 전 마지막 점검)'
    rl.purpose_label = '목적'
    rl.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (화면 · 상태 목록)'
    rl.why = '다음 주부터 색과 글자를 입히는 디자인 단계라, 빠진 화면이 있으면 그때 다시 와이어로 돌아와야 한다. 표는 AI가 맞춰 보고 형진 님은 빠진 게 맞는지와 순서만 정한다.'
    rl.steps = (
        '① 고친 와이어를 PNG로 내보내 채팅에 붙이고 “화면 목록 · 상태 표와 대 보고 Figma에 없는 화면 · 상태에 × 표시해 줘”라고 보낸다. 12/19 밤에 더한 예외도 같이 본다(10분).\n'
        '② AI가 표시한 ○ · ×가 맞는지 Figma를 보며 확인하고, 틀린 줄은 고쳐 달라고 한다(30분).\n'
        '③ × 인 화면마다 만들 날짜를 정한다. 첫 화면이나 올리기처럼 핵심 화면을 먼저, 실패나 빈 상태 화면은 뒤에 둔다(20분).',
        '다 된 모습\n그림:remain_list_done',
    )

    wk = find('2026-12-20', '14:10')
    wk.purpose_label = '목적'
    wk.place = '루틴 앱 › 주간 회고 (결정 4줄은 나중에 포트폴리오 › 사례 페이지 › 10 테스트 결과에 씀)'
    wk.why = '테스트를 하고 안을 고른 주라, 실제 걸린 시간과 못 끝낸 것을 정리해 다음 주 디자인 계획을 현실에 맞춘다.'
    wk.steps = (
        '① 이번 주 결과물이 다 있는지 확인한다. 와이어 A · B, 폰 테스트 링크 두 개, E · A 선생님 테스트 기록, A · B 결정, 고칠 목록, 고친 와이어다. 없는 건 ‘못 끝낸 것’에 언제 할지와 같이 적는다.\n'
        '② 실제 걸린 시간과 시간이 넘친 블록을 적는다.\n'
        '③ 앱 ‘주간 회고’에 이번 주 결정 하나를 문제, 선택지, 고른 이유, 결과 순서로 네 줄 쓴다. A안 · B안 고르기가 가장 좋은 재료다.',
        '다 된 모습\n그림:weekly_1220_example',
        'Figma 이름 점검 (5분)\n'
        'Ctrl+F → Frame, Group, Rectangle을 차례로 검색 → 나온 레이어를 더블클릭해서 이름을 바꾼다\n'
        '화면 Frame은 ‘화면-상태’(A-올리기-실패), 나머지 레이어는 영어 소문자와 하이픈(card-class · search-field)',
    )

    tb = find('2026-12-20', '15:10')
    tb.purpose_label = '목적'
    tb.place = '면접 답 준비 (포트폴리오에는 넣지 않음, 앱 뜯어보기 기록으로 쌓음)'
    tb.why = '“좋아하는 앱 기능을 분석해 보세요” 같은 면접 질문에 문제, 해결, 지표 순서로 바로 답할 거리를 매주 하나씩 쌓는다.'
    keep = [s for s in tb.steps if isinstance(s, str) and s.startswith('뜯어보기')]
    assert len(keep) == 1
    tb.steps = (
        '① 배달의민족에서 메뉴를 골라 장바구니에 담는 과정을 처음부터 끝까지 써 보면서 화면이 바뀔 때마다 캡처한다. 주문하기는 누르지 않는다(10분).\n'
        '② 아래 다섯 질문에 한 줄씩 답하고, 답 끝에 근거 캡처 번호를 붙인다. 화면에서 못 본 것은 앞에 ‘추측:’을 쓴다(15분).\n'
        '③ 다섯 줄을 다시 읽고 근거 번호도 ‘추측:’도 없는 줄을 고친다(5분).',
        '다 된 모습\n그림:tear_baemin_example',
        *keep,
    )


def week7p(weeks):
    import aiplan as AP
    # 12/19 19:28 형진 님 지적: 22:00 블록이 없는 그림(‘오늘 아침 고른 안의 바뀐 흐름 그림’)과 12/12 옛 표를 가리켰고,
    # 12/20 블록은 ‘어제 붙여 둔 고칠 목록’을 가리켰다. 실제 자료는 teuim 실제 앱(=A안 전체)과
    # CASE01/Figma용_실제앱_추가수정_1219.png(고칠 것 ①③④⑥ · 새로 그리기 ②⑤ · 상태 화면).
    # 블록 글은 형진 님이 할 일 · AI에게 보낼 요청 · 얻는 것 · 포트폴리오 위치만.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    PIC = '‘Figma용_실제앱_추가수정_1219.png’(UI 루틴 스레드에서 만든 실제 앱 기준 고칠 것 그림)'

    ex = find('2026-12-19', '22:00')
    # 제목은 그대로(기입표가 제목으로 정해짐, 오늘 블록이라 기록 칸을 바꾸면 안 됨)
    ex.purpose_label = '목적'
    ex.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (상태 화면 목록)'
    ex.why = '다음 주 디자인에 들어가기 전에, A안을 쓰다 생길 수 있는데 아직 화면이 없는 경우를 찾아 둔다. 디자인 중에 발견하면 와이어로 다시 돌아와야 한다.'
    ex.steps = (
        '① 채팅에 아래 요청문을 그대로 보낸다. AI가 teuim 실제 앱 코드와 ' + PIC + '을 보고, 그림에 아직 화면이 없는 예외 상황을 표로 준다(5분).\n'
        '② 줄마다 학원에서 실제로 겪어 봤는지로 ‘일어남 · 드묾 · 근거 없음’ 중 하나를 골라 채팅에 답한다(20분).\n'
        '③ AI가 ‘일어남’ 줄을 남은 화면 목록에 넣는다. 형진 님은 아래 기입표 「실제로 생기나」에 판단 결과를, 「AI 활용 기록」에 AI가 틀리거나 지나친 것을 적는다(5분).',
        '다 된 모습\n그림:edge_case_1219',
        AP.S(1, '예외 찾기', 5, 'AI 채팅창',
             '요청문을 그대로 붙여 넣는다',
             AP.P('teuim 실제 앱과 Figma용_실제앱_추가수정_1219.png를 보고, A안을 쓰다 생길 수 있는데 그림에 아직 화면이 없는 예외 상황을 표로 정리해 줘. 칸은 예외, 언제 생기나, 보여 줄 화면.')),
        AP.S(2, '실제로 생기나', 20, '채팅 · 아래 기입표',
             AP.T(['예외', '시트에서 확인', '판단'], ['같은 시험 두 번 올림', '', ''], ['반을 잘못 고름', '', '']),
             '판단은 학원에서 겪어 봤으면 일어남, 가끔이면 드묾, 없으면 근거 없음. 「시트에서 확인」 칸에는 겪은 일이나 인터뷰 근거를 한 줄로'),
        AP.REC('빠진 예외 찾기', '학원 앱에 없는 ‘결제 실패’를 넣음', '시트에 근거가 없어 뺌', '1번 · 0번 · 45분'),
    )
    ex.chk = '‘일어남’ 줄마다 보여 줄 화면이 정해졌는가.'

    fw = find('2026-12-20', '09:00')
    fw.title = 'A 와이어를 실제 앱에 맞춰 고치기 (Figma)'
    fw.why = 'A안은 테스트 뒤 teuim 실제 앱에서 이미 고쳤다. 와이어도 그대로 맞추고, 고치기 전 화면을 남겨 사례 페이지에 테스트 전 · 후를 나란히 보여 준다. 와이어는 손 실력을 보여 주는 결과물이라 직접 고친다.'
    fw.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (테스트 전 화면과 고친 화면)'
    fw.steps = (
        '① ' + PIC + '에서 ‘고칠 것’ 표시가 붙은 ① 첫 화면 · 반 카드, ③ 시험 추가, ④ 시험 수정, ⑥ 사진 크게 보기에 해당하는 와이어 화면을 Ctrl+D로 복사하고, 복사본 이름 끝에 ‘-테스트 전’을 붙인다(10분).\n'
        '② 원래 화면을 그림 속 실제 앱 화면과 같아지게 고친다. ‘새로 그리기’ 표시가 붙은 ② · ⑤는 오늘 하지 않고 13:00에 날짜만 정한다(80분).\n'
        '③ Present로 과업 두 개(ABC 반 답지 올리기, BCD 반이 올라가 있는지 보고 없으면 올리기)를 끝까지 눌러 보고 끊긴 연결을 잇는다(30분).',
        '다 된 모습\n그림:fix_wire_1220',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '테스트 전 복사본 (10분)', '어디: Figma › Case01_시험앱 › wireframe 페이지 › A 섹션 ¶ 고칠 화면 Frame 이름을 클릭해 선택 → Ctrl+D(Duplicate) → 복사본이 겹쳐 생긴다 ¶ 복사본을 왼쪽 빈 곳으로 끌어 놓는다 ¶ 레이어 패널에서 복사본 이름 더블클릭 → 끝에 -테스트 전 → Enter ¶ 원래 화면 왼쪽에 ‘○○-테스트 전’이 보이면 성공'],
            ['③', '눌러 보기 (30분)', '어디: 오른쪽 위 ▷(Present) ¶ 과업 1, 과업 2를 차례로 눌러 본다 ¶ 안 넘어가는 곳은 Esc → 오른쪽 Prototype 탭에서 그 버튼부터 다음 화면으로 연결선을 다시 끌어 잇는다 ¶ 두 과업이 끝 화면까지 가면 성공']),
    )
    fw.chk = '고칠 것 네 묶음(① · ③ · ④ · ⑥)이 실제 앱과 같아졌는가, -테스트 전 복사본이 옆에 있는가.'

    rl = find('2026-12-20', '13:00')
    rl.title = '남은 화면 날짜 정하기 (디자인 전 마지막 점검)'
    rl.why = '다음 주부터 디자인(색 · 글자)에 들어간다. 아직 Figma에 없는 화면을 언제 그릴지 정해 두어야 디자인 중에 와이어로 돌아가지 않는다.'
    rl.steps = (
        '① 채팅에 “남은 화면 목록 만들어 줘”라고 보낸다. AI가 고칠 것 그림의 새로 그릴 화면(반 설정 · 고정 시험 만들기 · 학생 창 · 날짜 달력 창), 상태 화면(수업 없는 날 · 찾는 반 없음 · 공휴일 · 미룸 · 쉬는 중 · 오늘 시험 없음), 어젯밤 ‘일어남’ 예외를 한 표로 묶고 만들 날짜 초안을 붙인다(10분).\n'
        '② Figma에 이미 있는 화면은 빼 달라고 하고, 날짜는 바꿀 곳만 말한다. 핵심 화면이 먼저, 상태 화면이 뒤다(20분).',
        '다 된 모습\n그림:remain_list_1220',
    )
    rl.chk = '남은 화면마다 만들 날짜가 있는가.'

    wk = find('2026-12-20', '14:10')
    wk.steps = tuple(
        x.replace('A · B 결정, 고칠 목록, 고친 와이어다', 'A · B 결정, 고칠 것 그림, 고친 와이어, 남은 화면 목록이다')
        if isinstance(x, str) else x for x in wk.steps)


def week7q(weeks):
    # 12/19 밤 점검: 예외 찾기는 12/19 저녁 CASE01 스레드에서 이미 끝났다(CASE01/예외목록_1219.md,
    # Figma용_실제앱_추가수정_1219_예외추가.png ⑦ 섹션에 그릴 예외 6개). 12/20 09:00 · 13:00이 이 최신 그림을 가리키게 하고,
    # 12/21은 하루 전부 새 형식으로: 12/21 키트 v0는 week6e에서 지워져 ‘v1 = v0 고치기’가 성립하지 않으므로 키트를 처음 만드는 블록으로.
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    OLD = '‘Figma용_실제앱_추가수정_1219.png’(UI 루틴 스레드에서 만든 실제 앱 기준 고칠 것 그림)'
    NEW = '‘Figma용_실제앱_추가수정_1219_예외추가.png’(실제 앱 기준 고칠 것 그림, 12/19 밤 최신판)'

    fw = find('2026-12-20', '09:00')
    fw.steps = tuple(x.replace(OLD, NEW).replace('‘새로 그리기’ 표시가 붙은 ② · ⑤는', '‘새로 그리기’ 표시가 붙은 ② · ⑤ · ⑦은')
                     if isinstance(x, str) else x for x in fw.steps)
    assert NEW in fw.steps[0] and '⑦은' in fw.steps[0]

    rl = find('2026-12-20', '13:00')
    rl.purpose_label = '목적'
    rl.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (화면 목록)'
    rl.why = '내일부터 A안 디자인(색 · 글자 · 부품)에 들어간다. 아직 Figma에 없는 화면을 어느 블록에서 그릴지 정해 두면, 디자인 중에 와이어로 돌아가지 않는다.'
    rl.steps = (
        '① 채팅에 아래 요청문을 그대로 보낸다. AI가 고칠 것 그림의 ‘새로 그리기’ 섹션 ② · ⑤ · ⑦을 화면 하나에 한 줄로 묶고, 다음 주 어느 블록에서 그릴지 초안을 붙인다(10분).\n'
        '② Figma wireframe 페이지에 이미 있는 화면이 표에 있으면 빼 달라고 하고, 날짜는 바꿀 곳만 말한다. 같은 블록에 너무 몰리면 말한다(20분).\n'
        '③ 확정된 표를 AI가 /mnt/project-files/CASE01/남은화면_1220.md로 저장한다. 형진 님은 저장됐는지만 본다(5분).',
        '그대로 붙여 넣을 요청문\n“Figma용_실제앱_추가수정_1219_예외추가.png에서 ‘새로 그리기’ 표시가 붙은 ② 첫 화면 상태 · 위쪽, ⑤ 반 설정 · 고정 시험, ⑦ 예외 상황 화면을 화면 하나에 한 줄로 표로 정리해 줘. 칸은 화면 이름, 그림 번호, 그릴 블록. 그릴 블록은 루틴 12/22 08:00 핵심 화면 2~3과 12/23 08:00 예외 상태 중에서 초안을 잡아 줘. 예외는 CASE01/예외목록_1219.md에서 Figma ‘그림’인 6개만.”',
        '다 된 모습\n그림:remain_list_1220',
    )
    rl.chk = '남은 화면마다 그릴 블록이 정해졌고 남은화면_1220.md가 있는가.'

    # ── 12/21 (월) A안 디자인 시작 ──
    _day(weeks, '2026-12-21').title = 'A안 디자인 시작 (시각 방향 · UI 키트 · 첫 화면)'
    try:
        _day(weeks, '2026-12-22').title = 'A안 핵심 화면 디자인'
    except Exception:
        pass
    PL = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'

    vd = find('2026-12-21', '08:00')
    vd.purpose_label = '목적'
    vd.place = PL + ' (시각 방향 한 장)'
    vd.why = '색과 글자를 기분대로 고르지 않고, 학원 선생님이 수업 사이에 폰으로 잠깐 본다는 사용 상황에서 기준을 세운다. 면접에서 “왜 이 색 · 이 크기냐”는 질문에 이 한 장으로 답한다.'
    vd.steps = (
        '① 채팅에 아래 요청문을 그대로 보낸다. AI가 키워드 세 개짜리 방향 후보 3세트와 세트마다 바탕색 · 글자 크기 · 모서리 값 초안을 준다(10분).\n'
        '② 형진 님이 한 세트를 고르고(바꿀 키워드는 바꾼다), 키워드마다 가져올 실제 앱 화면을 하나씩 직접 찾아 캡처한다. 레퍼런스 고르기는 디자이너 판단이라 직접 한다(30분).\n'
        '③ Figma에 ‘시각 방향’ Frame을 만들어 키워드 세 개, 캡처 세 장, 가져올 점 한 줄씩을 놓고, 아래 기입표에도 같은 세 줄을 적는다(20분).',
        '그대로 붙여 넣을 요청문\n“학원 선생님이 수업 사이 쉬는 시간에 폰으로 반별 시험 답지를 올리는 앱이야(hkjk8878.github.io/teuim). 반 카드 상태 색은 올림 초록, 안 올림 빨강, 재시험 주황으로 테스트에서 확인했으니 바꾸지 마. 이 앱의 시각 방향 후보를 키워드 3개짜리 세트로 3개 주고, 세트마다 바탕색, 본문 글자 크기, 카드 모서리 값을 초안으로 붙여 줘. 신입 디자이너 포트폴리오에서 근거로 설명하기 좋은 순서로.”',
        '다 된 모습\n그림:visual_dir_1221',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '‘시각 방향’ Frame (5분)', '어디: Figma › Case01_시험앱 › 레이어 패널 맨 위 Pages 옆 + → 페이지 이름 디자인 → Enter ¶ F → 빈 곳을 끌어 Frame → 오른쪽 W 칸 800 · H 칸 600 ¶ 레이어 패널 Frame 이름 더블클릭 → 시각 방향 → Enter ¶ 캡처 세 장을 Frame 안으로 끌어 놓고, T로 키워드와 가져올 점을 캡처 아래에 쓴다 ¶ 키워드 세 개와 캡처 세 장이 한 Frame에 보이면 성공']),
    )
    vd.chk = '키워드 세 개마다 레퍼런스 캡처와 가져올 점이 한 줄씩 있는가.'

    kt = find('2026-12-21', '09:00')
    kt.title = 'UI 키트 v1 만들기 (변수 · 글자 · 부품 3개)'
    kt.purpose_label = '목적'
    kt.place = PL + ' (UI 키트 페이지)'
    kt.why = '화면마다 색과 크기를 손으로 넣으면 고칠 때 다 다시 해야 한다. 변수와 텍스트 스타일, 자주 쓰는 부품을 먼저 만들어 두면 이후 모든 화면이 같은 값을 쓴다. 신입 포트폴리오에서 “디자인 시스템을 이해한다”를 보여 주는 결과물이라 직접 만든다.'
    kt.steps = (
        '① 변수 창에 Primitives · Semantic · Size 컬렉션을 만들고, 상태 색 세 개(success · danger · warning)와 카드 바탕, 글자색, 간격, 모서리 변수를 넣는다. 값은 아침에 고른 시각 방향대로(25분).\n'
        '② 텍스트 스타일 5개를 아래 표 이름과 크기로 만든다(10분).\n'
        '③ ‘키트’ 페이지에 첫 화면에 쓰는 부품 button · chip · text-field를 변수와 스타일로만 만든다. 반 카드(card)는 10:10에 첫 화면을 만들며 만든다(25분).',
        '다 된 모습\n그림:kit_1221',
        '이름 짓기 (확정판, naming_guide.md)\n' + T(['종류', '입력할 이름'],
            ['Primitives', 'green/500 · red/500 · orange/500 · gray/100 · gray/500 · gray/900 · white'],
            ['Semantic', 'background/success/default · background/danger/default · background/warning/default · background/surface/default · text/default/default · text/default/subtle'],
            ['Size', 'space/200(8) · space/400(16) · space/600(24) · radius/200(8)'],
            ['텍스트 스타일', 'heading/large 24/32 Bold · heading/medium 20/28 Bold · body/medium 16/24 Regular · body/small 14/20 Regular · label/medium 16/16 Bold'],
            ['그림자 (Effect style)', 'shadow/100(카드)']),
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '컬렉션 · 변수 (25분)', '어디: 변수 창 › 캔버스 빈 곳 클릭(아무것도 선택 안 함) → 오른쪽 패널 Local variables 옆 아이콘(Open variables) ¶ 창 왼쪽 위 컬렉션 이름 → Create collection → Primitives ¶ + Create variable → Color → 이름 green/500 → 값 칸에 색 입력, 표의 나머지 색도 같은 방법 ¶ Create collection → Semantic → + Create variable → Color → 이름 background/success/default → 값 칸 클릭 → 색 대신 Primitives 목록에서 green/500 ¶ 나머지 Semantic도 같은 방법으로 Primitives를 고른다 ¶ Create collection → Size → + Create variable → Number → space/400 · 값 16 ¶ Semantic 값 칸마다 Primitives 이름 상자가 보이면 성공'],
            ['②', '텍스트 스타일 (10분)', '어디: 캔버스 › 키트 페이지 ¶ T → 빈 곳 클릭 → 제목 입력 → Esc ¶ 오른쪽 Typography 칸 크기 24 · Line height 32 · 굵기 Bold ¶ Typography 제목 오른쪽 점 4개 아이콘(Style) → + → 이름 heading/large → Create style ¶ 나머지 4개도 같은 방법 ¶ 캔버스 빈 곳 클릭 → 오른쪽 Text styles에 5개가 보이면 성공'],
            ['③', '부품 3개 (25분)', '어디: 캔버스 › 키트 페이지 ¶ button: T → 시험 추가 → Esc → Shift+A → Padding 칸 space/400 → Fill 칸 점 4개 아이콘 → background/surface/default · Stroke 추가 → Corner radius 칸 점 4개 아이콘 → radius/200 → 레이어 이름 button → Ctrl+Alt+K ¶ 오른쪽 Properties 옆 + → Variant → 속성 이름 variant, 값 secondary · 두 번째 variant 값 primary(검정 바탕) ¶ chip(날짜 한 칸) · text-field(반 검색)도 글자 → Shift+A → 변수 연결 → 이름 → Ctrl+Alt+K ¶ 레이어 패널에 ◆ button · ◆ chip · ◆ text-field가 보이면 성공']),
    )
    kt.chk = '부품 세 개의 색 · 간격 · 모서리가 모두 변수 이름으로 보이는가(hex 숫자 없음).'
    kt.out = 'UI 키트 v1 (변수 · 텍스트 스타일 · 부품 3개)'
    kt.form_fix = dict(getattr(kt, 'form_fix', {}) or {}, **{'UI 키트 v1 변경': {
        'label': 'UI 키트 v1', 'columns': ['만든 것', '이름', '값', '이유(시각 방향 키워드)'],
        'example': ['변수', 'background/surface/default', 'white', '차분함 — 색은 상태에만']}})

    fs = find('2026-12-21', '10:10')
    fs.title = '첫 화면 디자인 (A안 고해상도 1장)'
    fs.purpose_label = '목적'
    fs.place = PL + ' (와이어 → 디자인 나란히)'
    fs.why = '선생님이 가장 자주 보는 첫 화면부터 디자인해서 키트가 실제 화면에서 맞는지 확인한다. 와이어와 디자인을 나란히 두면 사례 페이지에 “어떻게 다듬었나”가 바로 나온다.'
    fs.steps = (
        '① wireframe 페이지의 A-첫 화면(어제 실제 앱에 맞춰 고친 것)을 디자인 페이지로 복제하고 이름을 ‘첫 화면-기본’으로 바꾼다(5분).\n'
        '② 반 카드를 card 부품으로 만들고 status 네 가지(success 다 올림 · danger 안 올린 게 있음 · warning 재시험 · neutral 오늘 시험 없음)를 넣는다. 카드 모양은 고칠 것 그림 ① ‘카드 4가지 상태’ 그대로(25분).\n'
        '③ 회색 상자를 키트 부품과 텍스트 스타일로 바꾸고, 반 이름이 긴 반(TPD+TPD-1)으로도 넘치지 않는지 본다(20분).',
        '다 된 모습\n그림:first_screen_1221',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '복제해 옮기기 (5분)', '어디: Figma › Case01_시험앱 › wireframe 페이지 ¶ A-첫 화면 Frame 이름 클릭 → Ctrl+C ¶ 왼쪽 Pages에서 디자인 클릭 → 빈 곳 클릭 → Ctrl+V ¶ 레이어 패널 이름 더블클릭 → 첫 화면-기본 → Enter ¶ 디자인 페이지에 첫 화면-기본이 보이면 성공'],
            ['②', 'card 부품 · status 4가지 (25분)', '어디: 캔버스 › 키트 페이지 ¶ 반 카드 하나를 첫 화면-기본에서 복사해 키트 페이지에 붙여 넣기 → 레이어 이름 card → Ctrl+Alt+K ¶ 카드 왼쪽 띠 사각형 Fill 칸 점 4개 아이콘 → background/danger/default ¶ 오른쪽 Properties 옆 + → Variant → 속성 이름 status, 값 danger ¶ 오른쪽 + (Add variant) 세 번 → 값을 success · warning · neutral로 바꾸고 띠 색을 각각 background/success/default · background/warning/default · 띠 없음(바탕 gray/100)으로 ¶ 첫 화면-기본의 카드 자리에 Assets 탭(Alt+2) ◆ card를 끌어 넣고 오른쪽 status 값을 반마다 고른다 ¶ 레이어 패널에 ❖ card 세트 아래 4줄이면 성공']),
        '확인 (고해상도 화면 확인 기입표)\n' + T(['확인할 것', '통과 기준'],
            ['색', '카드를 모두 선택했을 때 오른쪽 Selection colors에 변수 이름만 보인다(hex 숫자가 보이면 연결 안 된 것)'],
            ['간격', 'Padding · Gap 칸이 space 변수 상자(8 · 16 · 24)다'],
            ['긴 데이터', '반 이름 TPD+TPD-1 · 시험 제목 두 줄에서 잘리거나 넘치지 않는다']),
    )
    fs.chk = '첫 화면-기본이 키트 변수와 스타일만 쓰고, card 네 가지 상태가 다 보이는가.'
    fs.out = '첫 화면-기본 (card 부품 status 4가지)'
    for b_ in (vd, kt, fs): b_.guide = ''  # ‘예시 그림 없음(일부러)’ · ‘12/21 UI 키트 그림과 같고’ 옛 안내 — 다 된 모습 그림이 있으니 뺀다
    fs.form_fix = dict(getattr(fs, 'form_fix', {}) or {}, **{'고해상도 화면 확인': {'example': ['첫 화면-기본', '없음', '○', '○', '']}})

    cp = find('2026-12-21', '22:00')
    cp.purpose_label = '목적'
    cp.place = '연습용 (포트폴리오에는 넣지 않음)'
    cp.why = '숫자가 큰 화면을 같은 값으로 다시 만들면, 큰 숫자와 작은 보조 글자의 위계, 기간 탭처럼 가로로 늘어놓는 부품을 손으로 익힌다.'
    rest = [x for x in cp.steps if isinstance(x, str) and (x.startswith('순서표') or x.startswith('막히면'))]
    assert len(rest) == 2, rest
    ls = rest[0].split('\n')
    i4 = next(k for k, l in enumerate(ls) if l.startswith('| ④ |'))
    ls.insert(i4 + 1, '| ④-2 | 기간 탭 한 줄 tab-group | 어디: 캔버스 · 왼쪽 Assets 탭(Alt+2) ¶ 왜: 세로 Auto layout에 tab을 바로 넣으면 한 줄에 하나씩 세로로 쌓인다 '
              '¶ Assets에서 ◆ tab을 캡처의 기간 수만큼(예: 1일 · 1주 · 1달 · 1년) 캔버스 빈 곳에 끌어 놓기 → 모두 Shift+클릭 → Shift+A → Auto layout 칸 방향 →(Horizontal) · Gap 칸 → 잰 간격 '
              '¶ 감싼 Frame 이름 더블클릭 → tab-group ¶ tab마다 W 칸 ▾ → Fill container(폭을 똑같이 나눠 가짐) · 글자를 더블클릭해 기간으로 바꾸기 '
              '¶ tab-group 선택 → W 칸 ▾ → Fill container → 화면 Frame 안 차트 자리(R로 그린 사각형, 레이어 이름 chart) 아래 파란 가로선에서 놓기 '
              '¶ 차트 아래에 기간 탭이 가로 한 줄로 보이면 성공 (④ 시간 안에서) |')
    rest[0] = '\n'.join(ls).replace('순서표', 'Figma 조작 (따라 하기)', 1)
    cp.steps = (
        '① 토스 ‘주식 종목 화면’을 캡처해 Figma에 놓고, 여백과 간격, 글자 크기를 잰다. 내 보유 금액이 보이면 다른 숫자로 바꿔 쓴다.\n'
        '② 기간 탭을 부품으로 만들어 가로 한 줄로 놓고, 종목 이름 · 큰 현재가 · 등락률 아래에 차트 자리와 기간 탭을 쌓아 화면을 똑같이 만든다.\n'
        '③ 내 화면을 캡처 위에 50%로 겹쳐 보고, 다른 곳을 고친 뒤 기입표에 원본과 내 값을 적는다.',
        '다 된 모습\n그림:copy_canvas',
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['주식 종목 화면-기본', 'Vertical ↓', '390', '844', 'price-info · chart · tab-group'],
            ['price-info', 'Vertical ↓', 'Fill', 'Hug', '종목 이름 · 현재가(큰 글자) · 등락률'],
            ['chart (사각형)', '–', 'Fill', '잰 차트 높이', '차트 자리'],
            ['tab-group', 'Horizontal →', 'Fill', 'Hug', 'tab 여러 개(각각 W Fill)']),
        *rest,
    )


def week7r(weeks):
    # 12/19 20시 형진 님(CASE01 스레드): “와이어로 다 해 놓고 디자인으로 하라지 않았어?” → 남은 와이어(고칠 것 그림 ② · ⑤ · ⑦)를
    # 12/21 오전에 다 그리고, 디자인 블록은 하루씩 뒤로 옮긴다(빼지 않고 옮김). 겹치거나 필요 없는 블록 자리를 쓴다:
    # 12/22 22:00 ‘고른 안을 HTML로’(teuim 실제 앱이 이미 있음) · 12/23 10:10 ‘올림 현황’(다시 알리기는 A안에서 정한 적 없음)
    # · 12/29 22:00 ‘상태 누락 점검’(12/19 밤 예외 찾기와 같은 일) · 1/6 08:00 ‘올림 현황 · 알림 반영’(같은 이유 → 여유).
    def day(d): return _day(weeks, d)
    def find(date, t):
        for b in day(date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def move(b, src_date, to_date, t):
        if not getattr(b, 'when', ''):
            b.when = f'{src_date[5:]} {b.t[:5]}'   # 기입표는 원래 자리 키 그대로
        day(src_date).blocks.remove(b); b.t = t; day(to_date).blocks.append(b)
    PIC = 'Figma용_실제앱_추가수정_1219_예외추가.png'
    WP = 'Figma › Case01_시험앱 › wireframe 페이지 › A 섹션'

    vd, kt, fs = find('2026-12-21', '08:00'), find('2026-12-21', '09:00'), find('2026-12-21', '10:10')
    k23, c22 = find('2026-12-22', '08:00'), find('2026-12-22', '10:10')
    h22, e23, s23 = find('2026-12-22', '22:00'), find('2026-12-23', '08:00'), find('2026-12-23', '10:10')
    a29, n106 = find('2026-12-29', '22:00'), find('2027-01-06', '08:00')

    # ── 12/21 남은 와이어 3블록 (직접 그림) ──
    def wire(t, title, sec, why, steps, fig, chk, ops):
        b = _new(t, '제작', title, [], (steps, '다 된 모습\n그림:' + fig, 'Figma 조작 (따라 하기)\n' + ST(*ops)),
                 f'{title} 와이어', chk, why, '2026-12-21')
        b.purpose_label = '목적'
        b.place = '포트폴리오 › 사례 페이지 › 9 해결안 (와이어 전체 화면)'
        b.no_out = True; b.guide = ''
        return b
    COPY = lambda base, names: ['①', '복제 · 이름 (5분)', f'어디: {WP} ¶ {base} Frame 이름 클릭 → Ctrl+D를 {len(names)}번 → 복제본을 오른쪽으로 한 줄로 끌어 놓기 ¶ 레이어 패널에서 복제본 이름을 하나씩 더블클릭 → ' + ' · '.join(names) + f' ¶ {len(names)}장이 이름대로 보이면 성공']
    w1 = wire('08:00-09:00', '남은 와이어 ② 첫 화면 상태 · 위쪽 (5장)', '②',
        '디자인에 들어가기 전에 첫 화면이 비거나 바뀌는 경우를 와이어로 다 그려 둔다. 디자인 중에 와이어로 돌아가지 않게 하고, 사례 페이지에는 “상태까지 설계했다”는 근거가 된다.',
        f'① {PIC}의 ② 섹션을 보며 A-첫 화면을 5장 복제해 이름을 붙인다(5분).\n'
        '② 장마다 그림과 다른 곳만 고친다. 수업 없는 날과 찾는 반 없음은 목록 대신 가운데 안내 문구, 공휴일은 날짜 빨간색과 위쪽 안내 띠, 메뉴는 오른쪽 위 동그라미 아래 뜨는 목록, 달력 창은 ‘2026년 12월 ▾’ 아래 뜨는 달(40분).\n'
        '③ 동그라미 → 메뉴, ‘2026년 12월 ▾’ → 달력 창을 Open overlay로 잇는다(15분).',
        'wire_state_1221', '② 섹션 다섯 장이 다 있고, 메뉴와 달력 창이 눌러서 열리는가.',
        [COPY('A-첫 화면', ['A-첫 화면-수업 없음', 'A-첫 화면-찾는 반 없음', 'A-첫 화면-공휴일', 'A-첫 화면-메뉴', 'A-첫 화면-달력 창']),
         ['③', '위에 띄우기 연결 (15분)', '어디: 오른쪽 패널 Prototype 탭 ¶ A-첫 화면의 오른쪽 위 동그라미 선택 → 가장자리 + 를 A-첫 화면-메뉴로 끌기 → 뜨는 창 Navigate to 칸 ▾ → Open overlay → Close when clicking outside 체크 ¶ ‘2026년 12월 ▾’ 글자도 같은 방법으로 A-첫 화면-달력 창 ¶ Present(▷)에서 두 곳을 눌러 열리고, 바깥을 누르면 닫히면 성공']])
    w2 = wire('09:00-10:00', '남은 와이어 ⑤ 반 설정 · 고정 시험 · 학생 창', '⑤',
        '반 설정과 고정 시험은 선생님이 자주 쓰진 않지만, 없으면 앱이 완성되지 않는다. 실제 앱(teuim)에 있는 화면을 와이어로 맞춰 두면 디자인과 명세에서 빠지지 않는다.',
        f'① {PIC}의 ⑤ 섹션(반 설정, 고정 시험 카드, 고정 시험 만들기 · 수정, 학생 창, 재시험 추가 창)을 본다. wireframe 페이지에 A-반 설정 · A-재시험 창이 이미 있으면 그림대로 고치고, 없는 화면만 새로 그린다(5분).\n'
        '② 반 설정 안에 고정 시험 카드를 넣고, A-고정 시험 만들기 · A-학생 창 · A-재시험 추가 창을 그린다. 학생 창은 이름 · 반 옮기기 · 퇴원, 재시험 추가 창은 날짜 칸과 학생 이름 칩이 보이면 된다(45분).\n'
        '③ 반 카드 ⚙ → A-반 설정, 고정 시험 카드 → A-고정 시험 만들기, 학생 이름 → A-학생 창(Open overlay)을 잇는다(10분).',
        'wire_class_1221', '⑤ 섹션 화면이 모두 있고, ⚙부터 고정 시험 만들기까지 눌러서 가는가.',
        [['②', '없는 화면 새로 (45분)', f'어디: {WP} ¶ A-반 설정 Frame 클릭 → Ctrl+D → 이름 A-고정 시험 만들기 → 안의 내용을 지우고 그림대로 칸(교재 · 요일 · 범위)과 [취소 · 저장]을 회색 상자로 ¶ 학생 창 · 재시험 추가 창은 F로 W 320 · H Hug 상자를 만들고 이름 A-학생 창 · A-재시험 추가 창 ¶ 새 화면 이름이 레이어 패널에 보이면 성공'],
         ['③', '연결 (10분)', '어디: 오른쪽 패널 Prototype 탭 ¶ A-첫 화면 반 카드의 ⚙ 선택 → + 를 A-반 설정으로 끌기 → Navigate to ¶ 고정 시험 카드 → A-고정 시험 만들기 ¶ 학생 이름 → A-학생 창, Navigate to 칸 ▾ → Open overlay ¶ Present에서 ⚙ → 고정 시험 만들기까지 가면 성공']])
    w3 = wire('10:10-11:00', '남은 와이어 ⑦ 예외 화면 6장', '⑦',
        '12/19 밤에 그리기로 정한 예외 6개를 와이어에 넣는다. 오류 화면은 신입 포트폴리오에서 자주 빠지는 부분이라, 있으면 실무 전달 품질을 보여 준다.',
        f'① {PIC}의 ⑦ 섹션과 CASE01/예외목록_1219.md의 ‘그림’ 6개를 보고, 바탕 화면을 복제해 이름을 붙인다(5분).\n'
        '② 장마다 바뀌는 것 하나만 그린다. 이미 있는 시험 상자, 반이나 날짜 칸 빨간 테두리와 안내 한 줄, 같은 날 토스트, 사진 실패 안내, 아래 ‘저장 안 됨’ 띠, 위쪽 연결 실패 띠(40분).\n'
        '③ Present로 과업 두 개(ABC 반 답지 올리기, BCD 반 확인하고 올리기)를 한 번 더 끝까지 눌러 보고, 오늘 그린 화면 때문에 끊긴 연결이 없는지 본다(5분).',
        'wire_edge_1221', '예외 여섯 장이 다 있고, 과업 두 개가 끝까지 눌리는가.',
        [['①', '복제 · 이름 (5분)', f'어디: {WP} ¶ 바탕 화면을 Ctrl+D로 복제하고 이름을 붙인다: A-시험 추가 → A-시험 추가-이미 있음 · A-시험 추가-반 안 고름 ¶ A-미루기 창(없으면 A-시험 수정) → A-미루기-같은 날 ¶ A-올리기 → A-올리기-사진 실패 ¶ A-첫 화면 → A-첫 화면-저장 안 됨 · A-첫 화면-연결 실패 ¶ 여섯 장이 이름대로 보이면 성공'],
         ['②', '띠 · 토스트 놓기 (40분 중)', '어디: 캔버스 ¶ 띠: R → 화면 폭으로 끌기 → H 40 → T로 안내 한 줄 → 둘 Shift+A → 화면 맨 아래(또는 위)로 끌어 넣고 오른쪽 Position 칸 Absolute position 아이콘 켜기 ¶ 토스트도 같은 방법으로 화면 아래쪽에 ¶ 화면 위에 띠가 떠 있고 목록은 그대로면 성공']])
    day('2026-12-21').blocks = [b for b in day('2026-12-21').blocks if b not in (vd, kt, fs)] + [w1, w2, w3]
    day('2026-12-21').title = 'A안 남은 와이어 그리기 (② · ⑤ · ⑦)'

    # ── 디자인 블록을 하루씩 뒤로 ──
    for b in (k23, c22): day('2026-12-22').blocks.remove(b); b.when = getattr(b, 'when', '') or f'12-22 {b.t[:5]}'
    for b, t in ((vd, '08:00-09:00'), (kt, '09:00-10:00'), (fs, '10:10-11:00')):
        b.when = getattr(b, 'when', '') or f'12-21 {b.t[:5]}'; b.t = t; day('2026-12-22').blocks.append(b)
    fs.steps = tuple(x.replace('wireframe 페이지의 A-첫 화면(어제 실제 앱에 맞춰 고친 것)', 'wireframe 페이지의 A-첫 화면(12/20에 실제 앱에 맞춰 고친 것)')
                     if isinstance(x, str) else x for x in fs.steps)
    day('2026-12-22').blocks.remove(h22)
    day('2026-12-23').blocks.remove(e23); day('2026-12-23').blocks.remove(s23)
    k23.t = '08:00-10:00'; c22.t = '10:10-11:00'
    day('2026-12-23').blocks += [k23, c22]
    day('2026-12-22').title = 'A안 디자인 시작 (시각 방향 · UI 키트 · 첫 화면)'
    day('2026-12-23').title = 'A안 핵심 화면 디자인 · 중간 점검'

    # 예외 상태 디자인(120분)을 비는 자리 두 곳(12/22 22:00 · 12/29 22:00)으로 나눔
    def state(t, date, title, steps, fig):
        b = _new(t, '제작', title, [], (steps, '다 된 모습\n그림:' + fig), title.split(' (')[0], '그린 상태 화면마다 키트 변수 · 스타일만 쓰고, 안내 문구가 ‘무엇이 안 됐나 + 어떻게 하나’인가.',
                 '와이어로 그려 둔 상태 · 예외 화면을 키트로 디자인한다. 오류 화면까지 디자인돼 있으면 개발 전달과 사례 페이지 품질이 올라간다.', date)
        b.purpose_label = '목적'; b.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (상태 화면)'; b.no_out = True; b.guide = ''
        return b
    st1 = state('22:00-23:00', '2026-12-29', '상태 화면 디자인 1 (② 첫 화면 상태 5장)',
        '① 12/21에 그린 A-첫 화면-수업 없음 · 찾는 반 없음 · 공휴일 · 메뉴 · 달력 창을 디자인 페이지로 복제하고 이름 앞의 A-를 뺀다(5분).\n'
        '② 12/22에 만든 첫 화면-기본의 부품과 텍스트 스타일로 바꾼다. 안내 문구는 body/medium, 공휴일 날짜는 text/danger/default(45분).\n'
        '③ 카드를 모두 선택해 Selection colors에 hex가 남았는지 본다(10분).', 'state_design_1222')
    st2 = state('08:00-10:00', '2027-01-06', '상태 화면 디자인 2 (⑦ 예외 6장)',
        '① 12/21에 그린 예외 여섯 장(시험 추가-이미 있음 · 반 안 고름 · 미루기-같은 날 · 올리기-사진 실패 · 첫 화면-저장 안 됨 · 연결 실패)을 디자인 페이지로 복제한다(5분).\n'
        '② 띠와 토스트를 toast 부품 하나로 만들고(variant=primary · danger), 화면마다 끼운다(90분).\n'
        '③ 문구가 “무엇이 안 됐나 + 어떻게 하면 되나”인지 한 번 읽고, 1/7 실제 앱 반영 때 쓸 문구를 그대로 둔다(25분).', 'state_design_1229')
    day('2026-12-29').blocks.remove(a29); day('2026-12-29').blocks.append(st1)

    # 12/22 22:00 비슷한 서비스 비교(형진 님 12/19 20시 결정, 방법 그림 CASE01/비슷한서비스_비교_방법_예시.png)
    cmp_ = _new('22:00-23:00', '조사', '비슷한 서비스 비교 (클래스팅 · 하이클래스 · 구글 클래스룸)', [], (
        '① 클래스팅, 하이클래스, 구글 클래스룸에서 선생님으로 ‘사진(자료) 하나를 반에 올리기’를 끝까지 해 보고, 화면이 바뀔 때마다 캡처한다. 가입이 막히면 그 앱은 스토어 화면 사진으로 대신한다(30분).\n'
        '② 캡처를 채팅에 붙이고 아래 요청문을 보낸다. AI가 기준 4개로 표 초안을 만들면, 형진 님은 써 본 것과 다른 칸만 고친다. 화면에서 못 본 것은 ‘추측:’으로 둔다(20분).\n'
        '③ 가져올 점과 버릴 점, 사례 페이지에 넣을 한 줄 결론을 채팅으로 정한다. AI가 결과 그림을 만들어 시트 사례 요약 ‘해결안 후보’ 칸 끝에 링크만 붙인다(10분).',
        '그대로 붙여 넣을 요청문\n“붙인 캡처는 클래스팅, 하이클래스, 구글 클래스룸에서 사진 하나를 반에 올린 과정이야. CASE01/비슷한서비스_비교_방법_예시.png 표 형식대로 기준 4개(올릴 곳 찾기 몇 번 눌러야 · 올렸는지 한눈에 보이나 · 사진 올리기 단계 · 안 했을 때 알려 주나)로 채우고, 맨 아래 줄은 트임 A안으로 채워 줘. 캡처에서 안 보이는 건 ‘추측:’을 붙여.”',
        '다 된 모습\n그림:compare_1222'),
        '비슷한 서비스 비교표 · 한 줄 결론', '세 앱 모두 기준 4칸이 캡처 번호나 ‘추측:’과 함께 채워졌고, 한 줄 결론이 있는가.',
        '“다른 앱은 같은 일을 어떻게 하나”를 직접 써 보고, A안에서 무엇을 가져오고 무엇을 버렸는지 근거를 만든다. 면접에서 “비슷한 서비스는 봤나요?”에 바로 답할 수 있다.', '2026-12-22')
    cmp_.purpose_label = '목적'; cmp_.place = '포트폴리오 › 사례 페이지 › 9 해결안 앞 (비슷한 서비스 비교)'; cmp_.no_out = True; cmp_.guide = ''
    day('2026-12-22').blocks.append(cmp_)

    # 1/6 08:00 다시 알리기 반영 → 여유
    # 1/6 08:00 ‘다시 알리기 반영’(A안에서 정한 적 없음) 자리 → 상태 화면 디자인 2
    i = day('2027-01-06').blocks.index(n106); day('2027-01-06').blocks[i] = st2

    # 하루 제목을 블록 내용에 맞춤
    for d_, t_ in [('2026-12-24', 'PC 화면 · 답지 받는 화면 디자인'), ('2026-12-25', '접근성 점검 · 크리틱 요청'),
                   ('2026-12-26', '화면 다듬기 · 너비 확인'), ('2026-12-27', '전체 프로토타입 · 고해상도 폰 링크'),
                   ('2026-12-28', '고해상도 테스트 준비 (파일럿)'), ('2026-12-29', '고해상도 테스트 U1 · U2'),
                   ('2026-12-30', 'U1 · U2 정리 · 테스트 U3 · U4'), ('2026-12-31', '문제 목록 · 테스트 U5'),
                   ('2027-01-01', '심각도 높은 문제 수정 · 크리틱 반영'), ('2027-01-02', '문구 · 심각도 2 수정'),
                   ('2027-01-03', '재확인 준비 · 전후 비교표'), ('2027-01-04', '명세 · 선생님 재확인'),
                   ('2027-01-05', '실제 앱 반영 · 검증 1차'), ('2027-01-06', '예외 화면 디자인 · 검증 2차'),
                   ('2027-01-07', '예외 상태 반영 · 검증 최종'), ('2027-01-08', '출시와 측정 시작'),
                   ('2027-01-09', 'Figma를 실제 앱에 맞춤'), ('2027-01-10', 'CASE01 사례 쓰기 시작')]:
        day(d_).title = t_
    for d_ in ('2026-12-21', '2026-12-22', '2026-12-23', '2026-12-29', '2027-01-06'):
        day(d_).blocks.sort(key=lambda b: b.t)

    # 12/20 13:00: 남은 화면은 12/21 오전 와이어로 그린다(형진 님 결정)
    rl = find('2026-12-20', '13:00')
    rl.title = '남은 와이어 화면 목록 확인 (내일 그릴 것)'
    rl.why = '디자인은 와이어를 다 그린 다음에 한다. 내일 아침 그릴 화면을 이름까지 정해 두면 바로 Figma를 열고 그릴 수 있다.'
    rl.place = '포트폴리오 › 사례 페이지 › 9 해결안 (와이어 전체 화면)'
    rl.steps = (
        '① 채팅에 아래 요청문을 그대로 보낸다. AI가 고칠 것 그림의 ‘새로 그리기’ ② · ⑤ · ⑦을 화면 하나에 한 줄로 묶고, Frame 이름과 그릴 블록(12/21 08:00 · 09:00 · 10:10)을 붙인다(10분).\n'
        '② wireframe 페이지에 이미 있는 화면(A-반 설정 · A-재시험 창 등)이 표에 있으면 ‘고치기’로 바꿔 달라고 하고, 나머지는 확인만 한다(15분).\n'
        '③ 확정된 표를 AI가 /mnt/project-files/CASE01/남은와이어_1220.md로 저장한다(5분).',
        '그대로 붙여 넣을 요청문\n“Figma용_실제앱_추가수정_1219_예외추가.png에서 ‘새로 그리기’ 표시가 붙은 ② 첫 화면 상태 · 위쪽, ⑤ 반 설정 · 고정 시험, ⑦ 예외 상황 화면을 와이어 화면 하나에 한 줄로 표로 정리해 줘. 칸은 Frame 이름(A-화면-상태), 그림 번호, 바탕으로 복제할 화면, 그릴 블록. 그릴 블록은 ②는 12/21 08:00, ⑤는 09:00, ⑦은 10:10. 예외는 CASE01/예외목록_1219.md에서 Figma ‘그림’인 6개만.”',
        '다 된 모습\n그림:remain_list_1220',
    )
    rl.chk = '② · ⑤ · ⑦ 화면마다 Frame 이름과 그릴 블록이 있고 남은와이어_1220.md가 있는가.'


def week7s(weeks):
    # 12/20 밤 점검: 12/20 Figma 스터디에서 정한 실제 이름(CASE01/Figma용_실제앱_추가수정_1220_이름표.png)에 12/21 · 12/22 블록을 맞춘다.
    # ② 상태 Frame 3장(수업 없음 · 검색 없음 · 공휴일) + menu · date-picker는 overlay 부품(Frame 없음),
    # ⑤ A-반 설정 · card-fixed-exam 부품 · A-고정 시험 만들기 / -수정 · 학생 이름 · 재시험 추가는 기존 dialog(Frame 없음),
    # ⑦ -같은 시험 · -빠짐 · -같은 날 · -실패 · -저장 실패 · -연결 실패(짧은 상태 이름). 와이어는 오늘 나눈 ‘피드백 후’ 섹션에 그린다.
    # 12/22: 키트 페이지 만들기 줄이 없었음, 검색칸은 search-field, 반 카드는 이미 있는 card-class(12/20 status Variant)를 복제해 쓴다.
    def day(d): return _day(weeks, d)
    def find(date, t):
        for b in day(date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    PIC = 'Figma용_실제앱_추가수정_1220_이름표.png'
    WP = 'Figma › Case01_시험앱 › wireframe 페이지 › 피드백 후 섹션'
    CP = 'Figma › Case01_시험앱 › component 페이지'

    w1 = find('2026-12-21', '08:00')
    w1.title = '남은 와이어 ② 첫 화면 상태 3장 · 메뉴 · 달력 창'
    w1.steps = (
        f'① {PIC}의 ② 줄을 보며 피드백 후 섹션의 A-첫 화면을 3장 복제해 A-첫 화면-수업 없음 · A-첫 화면-검색 없음 · A-첫 화면-공휴일로 이름을 붙인다(5분).\n'
        '② 장마다 그림과 다른 곳만 고친다. 수업 없음은 목록 대신 가운데 empty-text, 검색 없음은 반 검색칸(search-field)에 글자와 × 버튼을 넣고 empty-text, 공휴일은 위쪽 banner와 빨간 날짜(30분).\n'
        '③ 메뉴(menu)와 달력 창(date-picker)은 Frame이 아니라 component 페이지에 부품으로 만들고, dialog를 띄웠던 것과 같은 방법으로 Open overlay로 잇는다(25분).',
        '다 된 모습\n그림:wire_state_1221',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '복제 · 이름 (5분)', f'어디: {WP} ¶ A-첫 화면 Frame 이름 클릭 → Ctrl+D를 3번 → 복제본을 오른쪽으로 한 줄로 끌어 놓기 ¶ 레이어 패널에서 복제본 이름을 하나씩 더블클릭 → A-첫 화면-수업 없음 · A-첫 화면-검색 없음 · A-첫 화면-공휴일 ¶ 3장이 이름대로 보이면 성공'],
            ['③-1', 'menu · date-picker 부품 (15분)', f'어디: {CP} ¶ 메뉴: F로 상자 → Shift+A → Vertical ↓ → 안에 T로 줄 3개(그림 ② 메뉴 글자 그대로) → 레이어 이름 menu → Ctrl+Alt+K ¶ 달력: F로 상자 → 맨 위 ‘‹ 2026년 12월 ›’ 글자 → 아래 날짜 칸은 회색 상자 7칸 줄을 Ctrl+D로 5줄 → 레이어 이름 date-picker → Ctrl+Alt+K ¶ 레이어 패널에 ◆ menu · ◆ date-picker가 보이면 성공'],
            ['③-2', 'Open overlay 연결 (10분)', '어디: 오른쪽 패널 Prototype 탭 ¶ A-첫 화면의 오른쪽 위 동그라미 선택 → 가장자리 + 를 menu로 끌기 → 뜨는 창 Navigate to 칸 ▾ → Open overlay → Close when clicking outside 체크 ¶ ‘2026년 12월 ▾’ 글자도 같은 방법으로 date-picker ¶ 끌어 놓을 곳이 안 잡히면 dialog를 띄울 때 쓴 방법 그대로 한다 ¶ Present(▷)에서 두 곳을 눌러 열리고, 바깥을 누르면 닫히면 성공']))
    w1.chk = '② 상태 3장과 menu · date-picker 부품이 있고, 눌러서 열리는가.'

    w2 = find('2026-12-21', '09:00')
    w2.title = '남은 와이어 ⑤ 반 설정 · 고정 시험'
    w2.steps = (
        f'① {PIC}의 ⑤ 줄을 본다. 반 설정은 이미 있는 A-반 화면의 이름을 A-반 설정으로 바꾸고, 그 안에 학생 chip과 고정 시험 카드를 넣는다(10분).\n'
        '② 고정 시험 카드는 component 페이지에 card-fixed-exam 부품으로 만들고, A-고정 시험 만들기와 A-고정 시험 수정 2장을 그린다. 수정 화면에만 아래에 빨간 ‘그만하기’ 글자를 둔다(35분).\n'
        '③ 학생 이름과 ‘＋ 재시험’은 새 Frame 없이 기존 dialog(폭 330)를 복제해 글자만 바꾸고 Open overlay로 잇는다. ⚙ → A-반 설정, 고정 시험 카드 → A-고정 시험 수정도 잇는다(15분).',
        '다 된 모습\n그림:wire_class_1221',
        'Figma 조작 (따라 하기)\n' + ST(
            ['②-1', 'card-fixed-exam 부품 (10분)', f'어디: {CP} ¶ F로 상자 → Shift+A → Vertical ↓ → 안에 T로 교재 이름 · 요일 · 범위 세 줄(그림 ⑤ 글자 그대로) → 레이어 이름 card-fixed-exam → Ctrl+Alt+K ¶ Assets 탭(Alt+2)에서 card-fixed-exam을 A-반 설정 안 학생 chip 아래로 끌어 넣기 ¶ A-반 설정에 고정 시험 카드가 보이면 성공'],
            ['②-2', '만들기 · 수정 2장 (25분)', f'어디: {WP} ¶ A-시험 추가 Frame 클릭 → Ctrl+D → 이름 A-고정 시험 만들기 → 칸을 그림대로(교재 · 요일 칩 · 범위)로 바꾼다 ¶ 다 되면 A-고정 시험 만들기 클릭 → Ctrl+D → 이름 A-고정 시험 수정 → 맨 아래에 T로 그만하기(빨간 글자) ¶ 두 장이 이름대로 보이면 성공'],
            ['③', 'dialog 두 개 · 연결 (15분)', f'어디: {CP} › dialog ¶ dialog Instance를 두 번 복제해 글자만 바꾼다: 학생 이름(반 옮기기 · 퇴원) · 재시험 추가(날짜 · 학생 칩) ¶ 오른쪽 Prototype 탭 → A-반 설정의 학생 이름 → 학생 이름 dialog, ‘＋ 재시험’ → 재시험 추가 dialog, Navigate to 칸 ▾ → Open overlay ¶ 반 카드 ⚙ → A-반 설정, 고정 시험 카드 → A-고정 시험 수정은 Navigate to ¶ Present에서 ⚙ → 고정 시험 수정까지 가면 성공']))
    w2.chk = '⑤ 줄의 화면과 부품이 다 있고, ⚙부터 고정 시험 수정까지 눌러서 가는가.'

    w3 = find('2026-12-21', '10:10')
    w3.steps = (
        f'① {PIC}의 ⑦ 줄을 보고 바탕 화면을 복제해 A-시험 추가-같은 시험 · A-시험 추가-빠짐 · A-시험 수정-같은 날 · A-첫 화면-저장 실패 · A-첫 화면-연결 실패로 이름을 붙이고, 이미 있는 A-올리기-실패는 A-시험 추가-실패로 이름만 바꾼다(5분).\n'
        '② 장마다 바뀌는 것 하나만 그린다. 같은 시험은 banner와 toast, 빠짐은 chip에 state=error Variant, 같은 날은 미루기 dialog와 toast, 실패는 photo-item에 state=error Variant, 저장 실패는 맨 아래 save-bar, 연결 실패는 banner에 status=warning Variant(40분).\n'
        '③ Present로 과업 두 개(ABC 반 답지 올리기, BCD 반 확인하고 올리기)를 한 번 더 끝까지 눌러 보고, 오늘 그린 화면 때문에 끊긴 연결이 없는지 본다(5분).',
        '다 된 모습\n그림:wire_edge_1221',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '복제 · 이름 (5분)', f'어디: {WP} ¶ A-시험 추가 → Ctrl+D 두 번 → A-시험 추가-같은 시험 · A-시험 추가-빠짐 ¶ A-시험 수정 → Ctrl+D → A-시험 수정-같은 날 ¶ A-첫 화면 → Ctrl+D 두 번 → A-첫 화면-저장 실패 · A-첫 화면-연결 실패 ¶ A-올리기-실패 이름 더블클릭 → A-시험 추가-실패 ¶ 여섯 장이 이름대로 보이면 성공'],
            ['②-1', 'error · warning Variant (15분)', f'어디: {CP} ¶ chip 부품 클릭 → 오른쪽 Properties 옆 + → Variant → 속성 이름 state, 값 default ¶ + (Add variant) → 값 error → 테두리 빨간색 · 아래 안내 한 줄 ¶ photo-item도 같은 방법으로 state=error, banner는 속성 이름 status · 값 warning(주황 바탕) ¶ 화면의 Instance를 골라 오른쪽에서 값을 바꾸면 모양이 바뀌면 성공'],
            ['②-2', 'save-bar · toast 놓기 (25분 중)', '어디: 캔버스 ¶ save-bar: R → 화면 폭으로 끌기 → H 40 → T로 안내 한 줄 → 둘 Shift+A → 레이어 이름 save-bar → A-첫 화면-저장 실패 맨 아래로 끌어 넣고 오른쪽 Position 칸 Absolute position 아이콘 켜기 ¶ toast는 이미 있는 toast 부품을 화면 아래쪽에 같은 방법으로 ¶ 화면 위에 띠가 떠 있고 목록은 그대로면 성공']))

    # 12/29 · 1/6 상태 화면 디자인 글의 화면 이름도 새 이름으로
    st1 = find('2026-12-29', '22:00')
    st1.steps = tuple(x.replace('A-첫 화면-수업 없음 · 찾는 반 없음 · 공휴일 · 메뉴 · 달력 창을 디자인 페이지로 복제하고 이름 앞의 A-를 뺀다',
                                'A-첫 화면-수업 없음 · 검색 없음 · 공휴일 3장을 디자인 페이지로 복제하고 이름 앞의 A-를 뺀다. menu · date-picker 부품은 키트 페이지로 복제한다')
                      if isinstance(x, str) else x for x in st1.steps)
    st1.title = '상태 화면 디자인 1 (② 첫 화면 상태 3장 · 메뉴 · 달력)'
    st2 = find('2027-01-06', '08:00')
    st2.steps = tuple(x.replace('시험 추가-이미 있음 · 반 안 고름 · 미루기-같은 날 · 올리기-사진 실패 · 첫 화면-저장 안 됨 · 연결 실패',
                                '시험 추가-같은 시험 · 시험 추가-빠짐 · 시험 수정-같은 날 · 시험 추가-실패 · 첫 화면-저장 실패 · 첫 화면-연결 실패')
                         .replace('띠와 토스트를 toast 부품 하나로 만들고(variant=primary · danger), 화면마다 끼운다',
                                  '12/21에 만든 banner · save-bar · toast 부품과 error · warning Variant를 키트 변수로 칠하고, 화면마다 끼운다')
                      if isinstance(x, str) else x for x in st2.steps)

    # ── 12/22 ──
    kt = find('2026-12-22', '09:00')
    def fix(s):
        if not isinstance(s, str): return s
        return (s.replace('‘키트’ 페이지에 첫 화면에 쓰는 부품 button · chip · text-field를',
                          '‘키트’ 페이지를 새로 만들고, 첫 화면에 쓰는 부품 button · chip · search-field를')
                 .replace('| ② | 텍스트 스타일 (10분) | 어디: 캔버스 › 키트 페이지 ¶ ',
                          '| ② | 텍스트 스타일 (10분) | 어디: 캔버스 › 키트 페이지 ¶ 키트 페이지가 없으면: 레이어 패널 맨 위 Pages 옆 + → 키트 → Enter ¶ ')
                 .replace('chip(날짜 한 칸) · text-field(반 검색)', 'chip(날짜 한 칸) · search-field(반 검색)')
                 .replace('◆ chip · ◆ text-field', '◆ chip · ◆ search-field'))
    kt.steps = tuple(fix(x) for x in kt.steps)
    fs = find('2026-12-22', '10:10')
    fs.steps = (
        '① wireframe 페이지 피드백 후 섹션의 A-첫 화면을 디자인 페이지로 복제하고 이름을 ‘첫 화면-기본’으로 바꾼다(5분).\n'
        '② 반 카드는 새로 만들지 않고, component 페이지의 card-class(12/20에 status Variant 넣은 것)를 복제해 키트 페이지로 옮긴 뒤 색과 글자를 키트 변수와 스타일로 바꾼다. status 네 가지(success 다 올림 · danger 안 올린 게 있음 · warning 재시험 · neutral 오늘 시험 없음)마다 띠와 함께 바뀌는 칸도 같이 칠한다(25분).\n'
        '③ 나머지 회색 상자를 키트 부품과 텍스트 스타일로 바꾸고, 반 이름이 긴 반(TPD+TPD-1)으로도 넘치지 않는지 본다(20분).',
        '다 된 모습\n그림:first_screen_1221',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '복제해 옮기기 (5분)', '어디: Figma › Case01_시험앱 › wireframe 페이지 › 피드백 후 섹션 ¶ A-첫 화면 Frame 이름 클릭 → Ctrl+C ¶ 왼쪽 Pages에서 디자인 클릭 → 빈 곳 클릭 → Ctrl+V ¶ 레이어 패널 이름 더블클릭 → 첫 화면-기본 → Enter ¶ 디자인 페이지에 첫 화면-기본이 보이면 성공'],
            ['②', 'card-class 디자인 (25분)', '어디: component 페이지 → 키트 페이지 ¶ card-class 세트(보라 점선 테두리) 이름 클릭 → Ctrl+D → 복제본을 Ctrl+X → 키트 페이지 빈 곳 Ctrl+V ¶ 복제본 띠 사각형 Fill 칸 점 4개 아이콘 → status=danger는 background/danger/default, success · warning도 같은 방법, neutral은 띠 없이 바탕 gray/100 ¶ 글자는 반 이름 heading/medium, 나머지 body/small ¶ 첫 화면-기본의 반 카드를 골라 오른쪽 맨 위 Instance 이름 ▾(Swap instance) → 키트 페이지 쪽 card-class → 반마다 status 값을 고른다 ¶ 키트 페이지 card-class의 네 가지 상태가 띠 색으로 다 보이면 성공']),
        '확인 (고해상도 화면 확인 기입표)\n| 확인할 것 | 통과 기준 |\n| 색 | 카드를 모두 선택했을 때 오른쪽 Selection colors에 변수 이름만 보인다(hex 숫자가 보이면 연결 안 된 것) |\n| 간격 | Padding · Gap 칸이 space 변수 상자(8 · 16 · 24)다 |\n| 긴 데이터 | 반 이름 TPD+TPD-1 · 시험 제목 두 줄에서 잘리거나 넘치지 않는다 |')
    fs.chk = '첫 화면-기본이 키트 변수와 스타일만 쓰고, card-class 네 가지 상태가 다 보이는가.'


def week7t(weeks):
    # 12/21 밤 점검: 12/20 밤(23시)~12/21 Figma 스터디에서 형진 님 실제 Frame 이름 기준 그림이 새로 나옴
    # (CASE01/와이어_바꿀것_형진님이름기준_1220.png → 12/21 CASE01/와이어바꿀것/ 10장). 형진 님 wireframe Frame 이름은
    # ‘시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본 · 재시험-추가 · 반 설정-기본 …’(A- 붙인 이름 아님).
    # 12/22 첫 화면 디자인 · 12/23 하루 전부 · 12/29 · 1/6 상태 디자인 화면 이름을 이 이름에 맞춘다.
    def day(d): return _day(weeks, d)
    def find(date, t):
        for b in day(date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        out = []
        for x in b.steps:
            if isinstance(x, str):
                for a, z in pairs:
                    x = x.replace(a, z)
            out.append(x)
        b.steps = tuple(out)
    PL = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    WP = 'Figma › Case01_시험앱 › wireframe 페이지 › 피드백 후 섹션'

    # ── 12/22 ──
    vd = find('2026-12-22', '08:00')
    vd.form_fix = dict(getattr(vd, 'form_fix', {}) or {}, **{'제작 기록': {
        'example': ['시각 방향 Frame', 'Case01_시험앱 › 디자인 › 시각 방향', '키워드 3개 · 캡처 3장', '']}})
    kt = find('2026-12-22', '09:00')
    rep(kt, [('반 카드(card)는 10:10에 첫 화면을 만들며 만든다', '반 카드는 10:10에 component 페이지의 card-class를 복제해 쓴다')])
    assert any('card-class를 복제해' in x for x in kt.steps if isinstance(x, str))
    fs = find('2026-12-22', '10:10')
    rep(fs, [
        ('① wireframe 페이지 피드백 후 섹션의 A-첫 화면을 디자인 페이지로 복제하고 이름을 ‘첫 화면-기본’으로 바꾼다(5분).',
         '① wireframe 페이지 피드백 후 섹션의 시험 목록-기본(CASE01/와이어바꿀것/1_있는화면바꾸기_1.png대로 고친 것)을 디자인 페이지로 복제한다. Frame 이름은 그대로 둔다(5분).'),
        ('A-첫 화면 Frame 이름 클릭 → Ctrl+C', '시험 목록-기본 Frame 이름 클릭 → Ctrl+C'),
        (' ¶ 레이어 패널 이름 더블클릭 → 첫 화면-기본 → Enter ¶ 디자인 페이지에 첫 화면-기본이 보이면 성공', ' ¶ 디자인 페이지에 시험 목록-기본이 보이면 성공'),
        ('첫 화면-기본의 반 카드', '디자인 페이지 시험 목록-기본의 반 카드'),
    ])
    assert not any('A-첫 화면' in x or '첫 화면-기본' in x for x in fs.steps if isinstance(x, str)), fs.steps
    fs.chk = '디자인 페이지의 시험 목록-기본이 키트 변수와 스타일만 쓰고, card-class 네 가지 상태가 다 보이는가.'
    fs.out = '시험 목록-기본 디자인 (card-class status 4가지)'
    fs.form_fix = dict(getattr(fs, 'form_fix', {}) or {}, **{'고해상도 화면 확인': {'example': ['시험 목록-기본', '없음', '○', '○', '']}})

    # ── 12/23 08:00 핵심 화면 ──
    kc = find('2026-12-23', '08:00')
    kc.title = '핵심 화면 디자인 (시험 추가 · 시험 수정 · 재시험 추가)'
    kc.purpose_label = '목적'
    kc.place = PL + ' (핵심 화면 디자인)'
    kc.why = '선생님이 답지를 올리고 고치는 세 화면을 어제 만든 키트로 디자인한다. 첫 화면만 디자인된 것보다 과업 흐름 전체가 같은 규칙으로 보여야 포트폴리오 완성도가 보이고, 화면 디자인은 신입이 직접 손으로 보여 줘야 하는 결과물이다.'
    kc.steps = (
        '① wireframe 페이지 피드백 후 섹션의 시험 추가-기본 · 시험 수정-기본 · 재시험-추가를 디자인 페이지로 복제한다. Frame 이름은 그대로 둔다(5분).\n'
        '② 키트에 없는 부품부터 만든다. 입력칸은 text-field, 사진 추가 칸은 photo-item으로 키트 페이지에 만들고, 세 화면의 회색 상자를 이 부품과 button · chip, 텍스트 스타일로 바꾼다(90분).\n'
        '③ 가장 긴 교재 이름(워드마스터 중등 베이직 Day 1 · 영단어만 쓰기)과 사진 3장으로 채워 넘치거나 잘리는 곳을 고치고, 아래 기입표에 세 화면을 적는다(25분).',
        '다 된 모습\n그림:core_screens_1223',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '복제해 옮기기 (5분)', f'어디: {WP} ¶ 시험 추가-기본 이름 클릭 → Shift+클릭으로 시험 수정-기본 · 재시험-추가 → Ctrl+C ¶ 왼쪽 Pages에서 디자인 → 시험 목록-기본 오른쪽 빈 곳 클릭 → Ctrl+V ¶ 디자인 페이지에 세 장이 보이면 성공'],
            ['②-1', 'text-field · photo-item 부품 (30분)', '어디: 캔버스 › 키트 페이지 ¶ text-field: T로 label(예: 교재 · 범위) → F로 input 상자 → 안에 T로 placeholder(예: English bus5 / unit5) → input Fill 칸 점 4개 아이콘 → background/surface/default · Stroke 1 · Corner radius radius/200 → label과 input을 Shift+클릭 → Shift+A → 방향 ↓ · Gap space/200 → 레이어 이름 text-field → Ctrl+Alt+K ¶ photo-item: F로 72×72 상자 → 가운데 T로 ＋ → 레이어 이름 photo-item → Ctrl+Alt+K → 오른쪽 Properties 옆 + → Variant → 속성 이름 state, 값 empty → + (Add variant) → 값 filled(사진 자리 회색) ¶ 레이어 패널에 ◆ text-field · ❖ photo-item이 보이면 성공'],
            ['②-2', '화면에 끼우기 (60분)', '어디: 캔버스 › 디자인 페이지 ¶ 회색 입력 상자 선택 → Delete → 왼쪽 Assets 탭(Alt+2)에서 ◆ text-field를 끌어 같은 자리 파란 가로선에서 놓기 → label 글자 더블클릭해 바꾸기 ¶ 사진 칸은 photo-item, 아래 버튼은 button(variant=primary), 날짜와 학생 이름은 chip으로 같은 방법 ¶ 세 화면을 모두 선택했을 때 오른쪽 Selection colors에 hex 숫자가 없으면 성공']),
    )
    kc.chk = '세 화면이 키트 부품 · 변수 · 텍스트 스타일만 쓰고, 긴 교재 이름에서도 넘치지 않는가.'
    kc.out = '핵심 화면 3장 (시험 추가-기본 · 시험 수정-기본 · 재시험-추가)'
    kc.guide = ''
    kc.form_fix = dict(getattr(kc, 'form_fix', {}) or {}, **{'고해상도 화면 확인': {'example': ['시험 추가-기본', '없음', '○', '○', '']}})

    # ── 12/23 10:10 중간 자체 점검 ──
    hc = find('2026-12-23', '10:10')
    hc.purpose_label = '목적'
    hc.place = PL + ' (다듬은 과정 · 고친 점)'
    hc.why = '선생님 테스트 전에 뻔한 문제를 혼자 걸러 낸다. AI가 먼저 점검하고 형진 님이 맞는지 판단해 고친 점을 남기면, 사례 페이지의 “어떻게 다듬었나” 근거가 된다.'
    hc.steps = (
        '① 디자인 페이지의 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본을 PNG로 내보내 채팅에 붙이고, 아래 요청문을 그대로 보낸다(10분).\n'
        '② AI 점검표에서 맞다고 보는 줄만 Figma에서 고친다. 아니라고 보는 줄은 왜 그대로 두는지 한 줄 남긴다(30분).\n'
        '③ 아래 점검표 기입표에 원칙마다 판정과 고친 점을 적는다. 고치기 전후를 나란히 놓은 그림은 AI에게 맡긴다(10분).',
        '휴리스틱이란\n닐슨(Nielsen)이 정리한 사용성 원칙 10가지다. 오늘은 그중 세 가지만 본다. 상태 가시성은 지금 어떤 상태인지 화면에서 바로 보이는가(예: 올렸는지 반 카드 띠 색으로 안다), 오류 방지는 실수를 미리 막는가(예: 날짜를 안 고르면 올리기가 안 눌린다), 일관성은 같은 일을 같은 모양으로 하는가(예: 저장 버튼이 화면마다 같은 button 부품이다).',
        '그대로 붙여 넣을 요청문\n“붙인 세 장은 학원 선생님이 폰으로 시험 답지를 올리는 앱의 시험 목록-기본, 시험 추가-기본, 시험 수정-기본 화면이야. 닐슨 휴리스틱 중 상태 가시성, 오류 방지, 일관성 세 가지로만 점검해서 표로 줘. 칸은 원칙, 화면 이름, 질문, 판정(통과 · 고칠 것), 고칠 방법 한 줄. 화면에서 안 보이는 건 ‘추측:’을 붙이고, 원칙마다 두 줄 이내로.”',
        '다 된 모습\n그림:heuristic_1223',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', 'PNG로 내보내기 (3분)', '어디: Figma › Case01_시험앱 › 디자인 페이지 ¶ 시험 목록-기본 이름 클릭 → Shift+클릭으로 시험 추가-기본 · 시험 수정-기본 ¶ 오른쪽 패널 맨 아래 Export 옆 + → 형식 PNG · 크기 1x → Export 3 layers ¶ 내려받은 PNG 세 장을 채팅 칸에 끌어 놓으면 성공']),
    )
    hc.chk = '세 원칙마다 판정과 고친 점(또는 그대로 둔 이유)이 한 줄씩 있는가.'
    hc.out = '점검표 · 고친 점'
    hc.guide = ''
    hc.form_fix = dict(getattr(hc, 'form_fix', {}) or {}, **{'점검표': {
        'columns': ['원칙', '화면 · 질문', '판정 · 고친 점'],
        'example': ['', '시험 추가-기본 · 날짜 없이 올리기가 눌리나', '고침: 날짜 없으면 올리기 꺼짐']}})

    # ── 12/23 22:00 따라 만들기 12 (고정 extra, 시간 그대로 · 새 형식) ──
    cp = find('2026-12-23', '22:00')
    cp.purpose_label = '목적'
    cp.place = '연습용 (포트폴리오에는 넣지 않음)'
    cp.why = '설정 화면처럼 묶음 제목과 행, 구분선이 되풀이되는 목록을 같은 값으로 다시 만들면, 반복 부품과 묶음 사이 간격을 손으로 익힌다.'
    rest = [x for x in cp.steps if isinstance(x, str) and (x.startswith('순서표') or x.startswith('막히면'))]
    assert len(rest) == 2, rest
    ls = rest[0].split('\n')
    i4 = next(k for k, l in enumerate(ls) if l.startswith('| ④ |'))
    ls.insert(i4 + 1, '| ④-2 | 묶음 section · 구분선 divider | 어디: 캔버스 › 설정(전체 메뉴)-기본 안 ¶ 왜: 묶음 제목과 행을 한 Frame으로 묶어 두면 묶음 사이 간격을 한 번에 바꿀 수 있다 '
              '¶ 묶음 제목 글자와 그 아래 ◇ list-item들을 Shift+클릭 → Shift+A → 방향 ↓ · Gap 0 → 레이어 이름 section, 묶음 제목 글자 이름은 section-title '
              '¶ 묶음 사이에 R로 사각형 → W 칸 ▾ → Fill container · H 칸 → 잰 두께 → 레이어 이름 divider '
              '¶ section · divider · section 순서가 캡처와 같으면 성공 (④ 시간 안에서) |')
    rest[0] = '\n'.join(ls).replace('순서표', 'Figma 조작 (따라 하기)', 1)
    cp.steps = (
        '① 토스 ‘설정(전체 메뉴)’ 화면을 캡처해 Figma에 놓고, 여백과 행 높이, 묶음 사이 간격, 글자 크기를 잰다. 이름이나 계좌가 보이면 다른 글자로 바꿔 쓴다.\n'
        '② 메뉴 한 줄을 list-item 부품으로 만들고, 묶음 제목(section-title)과 행, 구분선(divider)을 위에서부터 쌓아 화면을 똑같이 만든다.\n'
        '③ 내 화면을 캡처 위에 50%로 겹쳐 보고, 다른 곳을 고친 뒤 기입표에 원본과 내 값을 적는다.',
        '다 된 모습\n그림:toss_settings_1223',
        '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['설정(전체 메뉴)-기본', 'Vertical ↓', '390', '844', 'header · section · divider · section …'],
            ['section', 'Vertical ↓', 'Fill', 'Hug', 'section-title · list-item 여러 개'],
            ['list-item (부품)', 'Horizontal →', 'Fill', 'Hug', '메뉴 이름(W Fill) · › 글자'],
            ['divider (사각형)', '–', 'Fill', '잰 두께', '묶음 사이 회색 띠']),
        *rest,
    )
    cp.guide = ''

    # ── 12/29 · 1/6 상태 화면 디자인: 형진 님 Frame 이름으로 ──
    st1 = find('2026-12-29', '22:00')
    rep(st1, [('① 12/21에 그린 A-첫 화면-수업 없음 · 검색 없음 · 공휴일 3장을 디자인 페이지로 복제하고 이름 앞의 A-를 뺀다.',
               '① wireframe 페이지 피드백 후 섹션의 시험 목록-수업 없음 · 시험 목록-빈 화면 · 시험 목록-공휴일 3장을 디자인 페이지로 복제한다. Frame 이름은 그대로 둔다.'),
              ('12/22에 만든 첫 화면-기본의', '12/22에 디자인한 시험 목록-기본의')])
    assert not any('A-첫 화면' in x for x in st1.steps if isinstance(x, str)), st1.steps
    st2 = find('2027-01-06', '08:00')
    rep(st2, [('① 12/21에 그린 예외 여섯 장(시험 추가-같은 시험 · 시험 추가-빠짐 · 시험 수정-같은 날 · 시험 추가-실패 · 첫 화면-저장 실패 · 첫 화면-연결 실패)',
               '① wireframe 페이지 피드백 후 섹션의 예외 화면 여섯 장(시험 추가-같은 시험 · 시험 추가-날짜 빠짐 · 시험 수정-같은 날 · 시험 추가-실패 · 시험 목록-저장 실패 · 시험 목록-연결 실패)'),
              ('12/21에 만든 banner · save-bar · toast 부품', '와이어에서 쓴 안내 상자 · 아래 저장 띠 · toast 부품')])
    assert any('시험 목록-저장 실패' in x for x in st2.steps if isinstance(x, str)), st2.steps


def week7u(weeks):
    # 12/22 00:05 형진 님: 12/20 · 12/21 블록을 못 함(다른 일정, 피드백 화면 고치기가 오래 걸림). 12/23 아침 1시간만,
    # 12/24 저녁 X, 12/25 아침~점심만, 12/26 X, 12/27 저녁~밤 잠깐. “안 밀리면 좋겠다 · 따라 만들기 · 3시간 과제도 다 하고 싶다”.
    # 결정(카드): 12/29 테스트는 실제 앱(hkjk8878.github.io/teuim, A안 들어감)으로 → hifi.html 만들기 대신 실제 앱 눌러 보기.
    # 빼지 않고 옮긴다. 지난 날(12/19 · 12/20 · 12/21) 블록은 그대로 두고 복사본을 새 날짜에 넣는다.
    def day(d): return _day(weeks, d)
    def find(date, t):
        for b in day(date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        def f(x):
            if not isinstance(x, str): return x
            for a_, c_ in pairs: x = x.replace(a_, c_)
            return x
        b.steps = tuple(f(x) for x in b.steps); b.title = f(b.title); b.out = f(b.out); b.chk = f(b.chk)
        if getattr(b, 'note', ''): b.note = f(b.note)
    NOTE = '원래 {d} 블록이다. 12/20 · 12/21을 못 해서 옮겼다(12/22 형진 님 확인).'
    def md(d): return f'{int(d[5:7])}/{int(d[8:])}'
    def move(b, src, dst, t):
        if not getattr(b, 'when', ''): b.when = f'{src[5:]} {b.t[:5]}'
        day(src).blocks.remove(b); b.t = t; day(dst).blocks.append(b)
        b.note = (NOTE.format(d=md(src)) + (' ' + b.note if getattr(b, 'note', '') else '')).strip()
    n = [0]
    def clone(src, ot, dst, t, title=None):
        s = find(src, ot); c = copy.deepcopy(s)
        c.when = getattr(s, 'when', '') or f'{src[5:]} {ot}'
        n[0] += 1; c.t = t; c.extra = True; c.bid = f'w09u{n[0]}'
        if title: c.title = title
        c.note = NOTE.format(d=md(src)) + (' ' + s.note if getattr(s, 'note', '') else '')
        day(dst).blocks.append(c); return c

    # 미래 블록 잡기 (옮기기 전에)
    g = {k: find(*k) for k in [
        ('2026-12-22', '08:00'), ('2026-12-22', '09:00'), ('2026-12-22', '10:10'), ('2026-12-22', '22:00'),
        ('2026-12-23', '08:00'), ('2026-12-23', '10:10'), ('2026-12-23', '22:00'),
        ('2026-12-24', '08:00'), ('2026-12-24', '10:10'), ('2026-12-24', '22:00'),
        ('2026-12-25', '08:00'), ('2026-12-25', '09:30'), ('2026-12-25', '10:10'), ('2026-12-25', '22:00'),
        ('2026-12-26', '09:00'), ('2026-12-26', '13:00'), ('2026-12-26', '14:10'), ('2026-12-26', '15:10'), ('2026-12-26', '15:50'), ('2026-12-26', '17:00'),
        ('2026-12-27', '09:00'), ('2026-12-27', '13:00'), ('2026-12-27', '14:10'), ('2026-12-27', '15:10'), ('2026-12-27', '16:00')]}
    G = lambda d, t: (g[(d, t)], d)

    # ── 테스트 전 (12/22~12/27) ──
    fx = clone('2026-12-20', '09:00', '2026-12-22', '08:00-10:00')
    fx.steps = ('지금 하고 있는 피드백 화면 고치기를 마무리한다. 12/20 ‘남은 와이어 화면 목록’은 12/20 이름표 그림(Figma용_실제앱_추가수정_1220_이름표.png)에 이미 있으니 그 목록을 확인만 하고, 아래 ② · ⑤ · ⑦을 그 이름대로 그린다.',) + tuple(fx.steps)
    w2 = clone('2026-12-21', '08:00', '2026-12-22', '10:10-11:00')
    w5 = clone('2026-12-21', '09:00', '2026-12-22', '22:00-23:00')
    w7 = clone('2026-12-21', '10:10', '2026-12-23', '08:00-09:00')
    for b in (w2, w5, w7): b.no_out = True
    move(*G('2026-12-22', '08:00'), '2026-12-23', '22:00-23:00')   # 시각 방향
    move(*G('2026-12-22', '09:00'), '2026-12-24', '08:00-09:00')   # UI 키트 v1
    move(*G('2026-12-22', '10:10'), '2026-12-24', '09:00-10:00')   # 첫 화면 디자인
    move(*G('2026-12-24', '22:00'), '2026-12-24', '10:10-11:10')   # 기록 정리 검토
    move(*G('2026-12-23', '08:00'), '2026-12-25', '08:00-10:00')   # 핵심 화면 디자인
    move(*G('2026-12-23', '10:10'), '2026-12-25', '10:10-11:00')   # 중간 자체 점검 (핵심 화면 뒤)
    move(*G('2026-12-25', '09:30'), '2026-12-25', '11:10-11:40')   # 크리틱 자료
    move(*G('2026-12-25', '10:10'), '2026-12-25', '11:50-12:40')   # 리뷰어 찾기와 요청
    hl = g[('2026-12-27', '16:00')]
    day('2026-12-27').blocks.remove(hl); hl.t = '21:00-22:00'; day('2026-12-27').blocks.append(hl)
    hl.title = '실제 앱으로 테스트 과업 끝까지 눌러 보기'
    hl.steps = (
        '① 내 폰에서 실제 앱(hkjk8878.github.io/teuim)을 열고 12/29에 시킬 과업을 처음부터 끝까지 눌러 본다. 테스트용 반 · 시험이 실제 기록과 섞이지 않게 무엇으로 할지 정한다(20분).\n'
        '② 멈추거나 문구가 이상한 곳을 캡처해 채팅에 붙이고 고쳐 달라고 한다. 고칠 시간이 없으면 목록만 남겨 12/28 파일럿 때 본다(30분).\n'
        '③ 링크와 과업 문장을 12/28 파일럿 · 12/29 테스트 메모에 붙인다(10분).',
        '다 된 모습\n' + T(['확인', '결과'], ['과업 끝까지 눌림', '✓'], ['테스트용 반 · 시험 정함', '✓ (실제 기록과 안 섞임)'], ['링크 · 과업 문장 메모', '✓ (12/28 · 12/29 메모에 붙임)']))
    hl.out = '실제 앱 테스트 확인 메모'
    hl.chk = '실제 앱에서 과업이 끝까지 되고, 테스트용 반 · 시험이 정해졌는가.'
    hl.why = '12/29~31 선생님 테스트는 이미 A안이 들어간 실제 앱으로 한다(12/22 형진 님 결정). 실무에서도 실제로 돌아가는 앱으로 하는 테스트가 결과가 가장 정확하다.'
    hl.note = '원래 12/27 16:00 ‘고해상도 화면으로 폰 테스트 링크 다시 만들기(hifi.html)’ 자리다. 테스트를 실제 앱으로 하기로 해서 바꿨다(12/22 형진 님 결정).'
    rep(find('2026-12-28', '09:00'), [('폰 링크(hifi.html) · 프로토타입 연결 고치기', '실제 앱에서 고치기 · 못 고치면 과업 바꾸기')])
    rep(find('2026-12-29', '08:00'), [('폰 테스트 링크(hifi.html)가 휴대폰에서 끝까지 눌리는지', '실제 앱(hkjk8878.github.io/teuim)에서 과업이 휴대폰으로 끝까지 되는지'),
                                      ('(U1·U2 진행표 · 폰 링크 · 기록 양식)', '(U1·U2 진행표 · 실제 앱 · 기록 양식)')])
    rep(find('2027-01-03', '09:00'), [('폰 링크도 고친 화면으로 바꾼다: 1/1 · 1/2에 고친 Frame만 PNG로 내보내 hifi.html과 함께 AI 채팅에 붙이고 “고친 화면만 이 PNG처럼 바꿔 줘”라고 보낸다. 재확인은 이 링크로 한다(20분).',
                                       '재확인도 실제 앱으로 한다. 1/1 · 1/2에 고친 것 중 실제 앱에 아직 없는 것을 목록으로 적어 둔다(1/5 반영 때 넣음, 20분).')])

    # ── 테스트 뒤 Figma 나머지 ──
    move(*G('2026-12-24', '08:00'), '2027-01-01', '13:00-15:00')   # PC 화면
    move(*G('2026-12-24', '10:10'), '2027-01-01', '15:10-16:00')   # 답지 받는 화면
    move(*G('2026-12-25', '08:00'), '2027-01-01', '16:10-17:40')   # 접근성 점검
    move(*G('2026-12-26', '09:00'), '2027-01-02', '15:10-17:10')   # 내 화면 vs 레퍼런스
    move(*G('2026-12-26', '13:00'), '2027-01-02', '17:20-18:20')   # 전체 다듬기
    wk = g[('2026-12-26', '15:10')]
    move(wk, '2026-12-26', '2027-01-02', '18:30-19:20'); wk.title = '주간 기록 (5 · 6주차 · 밀린 것)'
    move(*G('2026-12-26', '14:10'), '2027-01-03', '15:50-16:40')   # 320~1280 확인
    move(*G('2026-12-27', '09:00'), '2027-01-03', '16:50-18:50')   # 전체 프로토타입
    wk7 = g[('2026-12-27', '14:10')]
    move(wk7, '2026-12-27', '2027-01-03', '19:00-19:50'); wk7.title = '주간 기록 (7주차 · 밀린 것)'
    move(*G('2026-12-27', '13:00'), '2027-01-09', '15:10-16:10')   # 전 경로 실행
    move(*G('2026-12-22', '22:00'), '2027-01-09', '16:20-17:20')   # 비슷한 서비스 비교
    move(*G('2026-12-25', '22:00'), '2027-01-09', '17:30-18:30')   # 규칙 찾기 1

    # ── 공부 블록 ──
    clone('2026-12-19', '15:10' if any(b.t.startswith('15:10') and '3시간' in b.title for b in day('2026-12-19').blocks) else
          next(b.t[:5] for b in day('2026-12-19').blocks if '3시간' in b.title), '2027-01-10', '15:50-18:50')
    move(*G('2026-12-26', '15:50'), '2027-01-17', '15:50-16:50')   # 따라 7
    clone('2026-12-20', '16:00', '2027-01-17', '17:00-18:00')      # 따라 8
    move(*G('2026-12-26', '17:00'), '2027-01-17', '18:10-18:40')   # 뜯어보기 2
    clone('2026-12-20', '17:10', '2027-01-23', '15:10-16:10')      # 따라 9
    clone('2026-12-20', '22:00', '2027-01-23', '16:20-17:20')      # 따라 10
    clone('2026-12-20', '15:10', '2027-01-23', '17:30-18:00')      # 뜯어보기 3
    clone('2026-12-21', '22:00', '2027-01-24', '15:50-16:50')      # 따라 11
    move(*G('2026-12-23', '22:00'), '2027-01-24', '17:00-18:00')   # 따라 12
    move(*G('2026-12-27', '15:10'), '2027-01-24', '18:10-18:40')   # 뜯어보기 4
    # 12/20 주간 기록은 1/2 ‘5 · 6주차’ 블록에 합쳐 적는다
    wk.steps = ('12/20(5주차) 몫도 이 블록에서 같이 적는다. 주차마다 세 줄이면 된다.',) + tuple(wk.steps)

    for d_, t_ in [('2026-12-22', '피드백 화면 마무리 · 남은 와이어 ② · ⑤'), ('2026-12-23', '남은 와이어 ⑦ · 시각 방향'),
                   ('2026-12-24', 'UI 키트 · 첫 화면 디자인'), ('2026-12-25', '핵심 화면 디자인 · 크리틱 요청'),
                   ('2026-12-26', '쉬는 날 (일정 있음)'), ('2026-12-27', '실제 앱으로 테스트 과업 확인'),
                   ('2027-01-01', '심각도 높은 문제 수정 · PC · 접근성'), ('2027-01-02', '문구 · 심각도 2 수정 · 화면 다듬기'),
                   ('2027-01-03', '재확인 준비 · 프로토타입')]:
        day(d_).title = t_
    for d_ in ('2026-12-22', '2026-12-23', '2026-12-24', '2026-12-25', '2026-12-26', '2026-12-27', '2027-01-01', '2027-01-02',
               '2027-01-03', '2027-01-09', '2027-01-10', '2027-01-17', '2027-01-23', '2027-01-24'):
        day(d_).blocks.sort(key=lambda b: b.t)
    assert not day('2026-12-26').blocks, day('2026-12-26').blocks


def week7v(weeks):
    # 12/22 00:11 형진 님: 12/22(화) 오전은 9시까지만. → 12/22 08~09 · 22시, 12/23 08~09 · 22시에 와이어를 하나씩.
    # 디자인 셋(시각 방향 · 키트 · 첫 화면)은 12/24 오전, 기록 정리 검토는 1/2 저녁.
    def day(d): return _day(weeks, d)
    def find(date, t):
        for b in day(date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def mv(src, t, dst, nt):
        b = find(src, t); day(src).blocks.remove(b); b.t = nt; day(dst).blocks.append(b); return b
    fx = find('2026-12-22', '08:00'); fx.t = '08:00-09:00'
    fx.steps = (fx.steps[0] + ' 오늘은 9시까지라 1시간 안에 끝낸다. 못 끝낸 화면은 이름만 적어 두고 12/27 밤에 실제 앱을 볼 때 같이 본다.',) + tuple(fx.steps[1:])
    w2 = find('2026-12-22', '10:10'); w5 = find('2026-12-22', '22:00'); w7 = find('2026-12-23', '08:00')
    vd = find('2026-12-23', '22:00'); kt = find('2026-12-24', '08:00'); fs = find('2026-12-24', '09:00'); rc = find('2026-12-24', '10:10')
    w2.t = '22:00-23:00'
    day('2026-12-22').blocks.remove(w5); w5.t = '08:00-09:00'; day('2026-12-23').blocks.append(w5)
    day('2026-12-23').blocks.remove(w7); w7.t = '22:00-23:00'
    day('2026-12-23').blocks.remove(vd); vd.t = '08:00-09:00'; day('2026-12-24').blocks.append(vd)
    day('2026-12-23').blocks.append(w7)
    kt.t = '09:00-10:00'; fs.t = '10:10-11:00'
    day('2026-12-24').blocks.remove(rc); rc.t = '19:30-20:30'; day('2027-01-02').blocks.append(rc)
    rc.note = (rc.note + ' 12/24 오전이 디자인으로 차서 1/2 저녁으로 한 번 더 옮겼다(12/22 형진 님).').strip()
    day('2026-12-22').title = '피드백 화면 마무리 · 남은 와이어 ②'
    day('2026-12-23').title = '남은 와이어 ⑤ · ⑦'
    day('2026-12-24').title = '시각 방향 · UI 키트 · 첫 화면 디자인'
    for d_ in ('2026-12-22', '2026-12-23', '2026-12-24', '2027-01-02'):
        day(d_).blocks.sort(key=lambda b: b.t)


def week7w(weeks):
    # 12/22 밤 점검: 12/23 두 블록은 12/21 블록 복사본이라 옛 이름(A-반 설정, A-첫 화면-저장 실패 …)과 옛 그림(1220_이름표)이 남아 있었다.
    # 형진 님 wireframe 실제 이름 · 문구(CASE01/와이어바꿀것/*.png)로 다시 쓴다. 이미 있는 화면(학생 메뉴-기본 · 재시험-추가 · 시험 추가-실패)은 새로 그리지 않는다.
    # 12/24: component 페이지에 이미 있는 button · search-field를 키트에서 처음부터 다시 만들지 않게, 변수 창 여는 곳은 왼쪽 막대 Variables(Figma Learn).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    DIR = '프로젝트 파일 CASE01 › 와이어바꿀것 폴더'
    WP = 'wireframe 페이지 › 피드백 후 섹션'

    # ── 12/23 08:00 ⑤ ──
    b = find('2026-12-23', '08:00')
    b.title = '남은 와이어 ⑤ 반 설정 · 고정 시험'
    b.steps = (
        f'① 반 설정-기본에 두 가지를 더한다. 학생 이름 아래에 ‘새 학생 이름’ 칸과 [추가], 그 아래에 고정 시험 카드와 [＋ 고정 시험 추가]다. {DIR}의 1_있는화면바꾸기_5.png를 보고 그린다(20분).\n'
        '② 고정 시험-만들기를 그리고, 복제해서 고정 시험-수정을 만든다. 수정에만 맨 아래에 빨간 글자 ‘이 고정 시험 그만하기’를 넣는다. 같은 폴더의 2_새로추가_3.png를 보고 그린다(30분).\n'
        '③ 반 카드 톱니 → 반 설정-기본 → 고정 시험-만들기 · 고정 시험-수정으로 눌러서 가게 잇는다. 학생 메뉴-기본과 재시험-추가는 이미 있으니 새로 그리지 않는다(10분).',
        '다 된 모습\n그림:wire_class_1223',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '고정 시험 카드 (15분)', '어디: Figma › Case01_시험앱 › component 페이지 ¶ F로 상자를 그리고 안에 T로 교재 이름, 요일, ‘수정 ›’을 쓴다 ¶ 상자를 선택하고 Shift+A → 레이어 이름 card-fixed-exam → Ctrl+Alt+K ¶ wireframe 페이지로 돌아와 Assets 탭(Alt+2)에서 card-fixed-exam을 반 설정-기본의 학생 칸 아래로 끌어 놓는다 ¶ 학생 칸 아래에 고정 시험 카드가 보이면 성공'],
            ['②', '고정 시험 2장 (30분)', f'어디: {WP} ¶ 시험 추가-기본 이름 클릭 → Ctrl+D → 복제본 이름 고정 시험-만들기 ¶ 안의 칸을 교재, 요일, 종류, 다음 시험 순서로 바꾼다. 고르는 칸은 날짜 칩에 쓴 button을 복제해 글자만 바꾼다 ¶ 고정 시험-만들기 이름 클릭 → Ctrl+D → 복제본 이름 고정 시험-수정 → 맨 아래에 T로 ‘이 고정 시험 그만하기’(빨강) ¶ 두 장이 나란히 있고 수정에만 빨간 글자가 보이면 성공'],
            ['③', '화면 잇기 (10분)', '어디: 오른쪽 패널 Prototype 탭 ¶ 시험 목록-기본의 반 카드 톱니 선택 → 가장자리 ＋를 반 설정-기본으로 끌기 ¶ 반 설정-기본의 ‘＋ 고정 시험 추가’는 고정 시험-만들기로, 카드의 ‘수정 ›’은 고정 시험-수정으로 같은 방법 ¶ ▷(Present)에서 톱니부터 고정 시험-수정까지 가면 성공']))
    b.out = '반 설정-기본 · 고정 시험-만들기 · 고정 시험-수정 와이어'
    b.chk = '세 화면이 있고, 반 카드 톱니부터 고정 시험-수정까지 눌러서 가는가.'

    # ── 12/23 22:00 ⑦ ──
    b = find('2026-12-23', '22:00')
    b.title = '남은 와이어 ⑦ 예외 화면 6장'
    b.why = '12/19 밤에 그리기로 정한 예외 화면 6장을 와이어에 넣는다. 오류 화면은 신입 포트폴리오에서 자주 빠져서, 있으면 실제로 쓰는 상황까지 생각했다는 근거가 된다.'
    b.steps = (
        '① 바탕 화면을 복제해 새 화면 5장을 만들고 이름을 붙인다. 시험 추가-실패는 이미 있으니 그 화면을 고친다(5분).\n'
        '② 아래 표대로 장마다 한 곳만 바꾼다. 문구는 그림에 있는 그대로 쓴다(50분).\n'
        '③ Present로 시험 추가부터 올리기까지 한 번 눌러 보고, 끊긴 곳이 있으면 잇는다(5분).',
        '다 된 모습\n그림:wire_edge_1223',
        '화면마다 바꿀 것\n' + T(['화면', '바꿀 것'],
            ['시험 추가-같은 시험', '맨 위에 점선 상자 ‘TWC · 12/21(월)에 이미 있는 시험’, 아래에 토스트 ‘있는 시험에 넣었어요’'],
            ['시험 추가-날짜 빠짐', '날짜 칸에 빨간 테두리와 ‘날짜를 골라 주세요’, 아래에 토스트'],
            ['시험 추가-실패', '맨 위 빨간 상자를 지우고, 실패한 사진 칸에 빨간 테두리와 !, 그 아래 ‘사진을 못 올렸어요 · 다시 올리기’'],
            ['시험 수정-같은 날', '반 목록 위에 검정 50% 사각형을 덮고 ‘어느 날로 미룰까요?’ 창(dialog)을 올린 뒤, 아래에 토스트 ‘같은 날이에요’'],
            ['시험 목록-연결 실패', '날짜 줄 아래에 주황 상자 ‘연결이 안 돼서 이 화면에서만 유지돼요…’'],
            ['시험 목록-저장 실패', '맨 아래에 주황 띠 ‘저장이 안 됐어요 · 자동으로 다시 저장 중’과 [지금 다시]']),
        f'크게 볼 그림은 {DIR}에 있다. 시험 추가-실패는 1_있는화면바꾸기_3.png, 연결 실패 · 저장 실패는 2_새로추가_1.png, 같은 시험 · 날짜 빠짐은 2_새로추가_2.png, 같은 날은 2_새로추가_3.png다.',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '복제 · 이름 (5분)', f'어디: {WP} ¶ 시험 추가-기본 이름 클릭 → Ctrl+D 두 번 → 복제본 이름 시험 추가-같은 시험, 시험 추가-날짜 빠짐 ¶ 시험 목록-기본 이름 클릭 → Ctrl+D 세 번 → 복제본 이름 시험 목록-연결 실패, 시험 목록-저장 실패, 시험 수정-같은 날 ¶ 새 화면 5장이 이름대로 보이면 성공'],
            ['②', '맨 아래 띠 · 토스트 띄우기', '어디: 캔버스 ¶ 띠나 토스트를 화면 Frame 안에 넣고 선택한다 ¶ 오른쪽 패널에서 Ignore auto layout(예전 이름 Absolute position)을 누른다 ¶ 화면 아래쪽으로 옮긴다 ¶ 반 목록은 밀리지 않고 띠만 위에 떠 있으면 성공']))
    b.out = '예외 화면 6장 와이어'
    b.chk = '예외 화면 6장이 이름대로 있고, 시험 추가부터 올리기까지 끝까지 눌리는가.'

    # ── 12/24 09:00 키트 ──
    k = find('2026-12-24', '09:00')
    k.title = 'UI 키트 v1 만들기 (변수 · 글자 · 부품 2개)'
    k.why = '화면마다 색과 크기를 손으로 넣으면 고칠 때 다 다시 해야 한다. 변수와 텍스트 스타일을 먼저 만들고 와이어에서 쓰던 부품에 연결해 두면 이후 모든 화면이 같은 값을 쓴다. 신입 포트폴리오에서 “디자인 시스템을 이해한다”를 보여 주는 결과물이라 직접 만든다.'
    st = list(k.steps)
    i3 = st[0].index('③ ')
    st[0] = st[0][:i3] + '③ ‘키트’ 페이지에 component 페이지의 button과 search-field를 복제해 놓고, 회색 대신 키트 변수와 스타일을 연결한다. 처음부터 다시 만들지 않는다. 날짜 칩과 학생 이름도 button을 쓴다(25분).'
    names = [x for x in st if isinstance(x, str) and x.startswith('이름 짓기')]
    assert len(names) == 1, st
    ops = next(x for x in st if isinstance(x, str) and x.startswith('Figma 조작'))
    text_row = next(l for l in ops.split('\n') if l.startswith('| ② |'))
    cells = [c.strip() for c in text_row.strip().strip('|').split('|')]
    new_ops = 'Figma 조작 (따라 하기)\n' + ST(
        ['①', '컬렉션 · 변수 (25분)', '어디: 변수 창 › 화면 맨 왼쪽 막대의 Variables 클릭 ¶ ＋ Create variable → Color → 이름 green/500 → 값 칸에 색 입력 ¶ 처음 생긴 컬렉션 이름을 Primitives로 바꾸고, 표의 나머지 색을 같은 방법으로 넣는다 ¶ 컬렉션 목록 옆 More options(점 세 개) → Create collection → 이름 Semantic ¶ Semantic에서 ＋ Create variable → Color → 이름 background/success/default → 값 칸 오른쪽 클릭 → Create alias → green/500 ¶ 나머지 Semantic도 같은 방법으로 Primitives 색을 고른다 ¶ 컬렉션 Size를 하나 더 만들고 ＋ Create variable → Number → 이름 space/400, 값 16 ¶ Semantic 값 칸마다 Primitives 이름이 보이면 성공'],
        cells,
        ['③', '부품 2개 연결 (25분)', '어디: component 페이지 → 키트 페이지 ¶ component 페이지에서 button 세트(보라 점선 테두리) 이름 클릭 → Ctrl+D → 복제본을 Ctrl+X → 키트 페이지에서 Ctrl+V ¶ 복제한 button의 Fill 칸 점 4개 아이콘 → 변수 이름을 고른다. 흰 버튼은 background/surface/default, 검정 버튼은 background/inverse/default ¶ Corner radius 칸은 radius/200, Padding 칸은 space/400, 글자는 label/medium ¶ search-field도 같은 방법. 안의 글자는 body/medium ¶ 키트 페이지의 두 부품을 선택했을 때 Selection colors에 변수 이름만 보이면 성공'])
    nm = names[0].replace('background/surface/default · text', 'background/surface/default · background/inverse/default(검정 버튼, gray/900) · text')
    assert nm != names[0]
    k.steps = tuple(new_ops if x is ops else nm if x is names[0] else x for x in st)
    k.out = 'UI 키트 v1 (변수 · 텍스트 스타일 · 부품 2개)'
    k.chk = '부품 두 개의 색 · 간격 · 모서리가 모두 변수 이름으로 보이는가(hex 숫자 없음).'

    # ── 12/24 10:10 첫 화면: card-class status는 형진 님 파일 값(success · danger · retest · none) ──
    f = find('2026-12-24', '10:10')
    def r(x):
        if not isinstance(x, str): return x
        return (x.replace('status 네 가지(success 다 올림 · danger 안 올린 게 있음 · warning 재시험 · neutral 오늘 시험 없음)마다',
                          'status 네 가지(success 다 올림 · danger 안 올린 게 있음 · retest 재시험 · none 오늘 시험 없음)마다')
                 .replace('status=danger는 background/danger/default, success · warning도 같은 방법, neutral은 띠 없이 바탕 gray/100',
                          'status=danger는 background/danger/default, success는 background/success/default, retest는 background/warning/default, none은 띠 없이 바탕 gray/100')
                 .replace('어디: Figma › Case01_시험앱 › wireframe 페이지 › 피드백 후 섹션', '어디: wireframe 페이지 › 피드백 후 섹션'))
    f.steps = tuple(r(x) for x in f.steps)
    j = ' '.join(x for x in f.steps if isinstance(x, str))
    assert 'neutral' not in j and 'retest는 background/warning/default' in j, f.steps

    # 12/25 핵심 화면: 키트에 chip이 따로 없으므로 button으로
    c = find('2026-12-25', '08:00')
    c.steps = tuple(x.replace('이 부품과 button · chip, 텍스트 스타일로', '이 부품과 button, 텍스트 스타일로')
                     .replace('아래 버튼은 button(variant=primary), 날짜와 학생 이름은 chip으로 같은 방법', '아래 버튼과 날짜, 학생 이름은 키트 페이지의 button으로 같은 방법')
                    if isinstance(x, str) else x for x in c.steps)
    assert not any('chip' in x for x in c.steps if isinstance(x, str)), c.steps

    for d_, t_ in (('2026-12-23', '08:00'), ('2026-12-23', '22:00')):
        assert not any(o in x for x in find(d_, t_).steps if isinstance(x, str) for o in ('A-', '1220_이름표'))


def week7x(weeks):
    # 12/23 00:10 형진 님(두 스레드 합침): 12/22 못 끝낸 매주 시험 화면 5장 · 재시험-수정은 12/23 아침에 이어서. 12/23 밤 · 12/24 밤은 일정 있음.
    # → 와이어는 12/24 10시에 끝(12/23 08 매주 시험 · 12/24 08 반 설정 · 09 예외 6장), 디자인은 12/24 10:10 시각 방향부터.
    #   12/25 오전~점심: 키트 · 첫 화면 · 핵심 화면 · 크리틱 자료. 리뷰어 요청 12/28 22시(규칙 찾기 2 → 1/17 저녁), 중간 점검 1/1 저녁,
    #   반 설정 · 고정 시험 디자인은 새로 1/9 저녁.
    def day(d): return _day(weeks, d)
    def find(date, t):
        for b in day(date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    NOTE = ' 12/23 · 12/24 밤에 일정이 있어 옮겼다(12/23 형진 님).'
    def mv(src, t, dst, nt):
        b = find(src, t)
        if not getattr(b, 'when', ''): b.when = f'{src[5:]} {b.t[:5]}'
        day(src).blocks.remove(b); b.t = nt; day(dst).blocks.append(b)
        b.note = ((getattr(b, 'note', '') or '') + NOTE).strip(); return b
    WP = 'Figma › Case01_시험앱 › wireframe 페이지 › 피드백 후 섹션'
    # 순서 중요: 먼저 빼고 넣는다
    cls_w = mv('2026-12-23', '08:00', '2026-12-24', '07:00-07:01')
    edge_w = mv('2026-12-23', '22:00', '2026-12-24', '07:01-07:02')
    vd = mv('2026-12-24', '08:00', '2026-12-24', '10:10-11:00')
    kt = mv('2026-12-24', '09:00', '2026-12-25', '08:00-09:00')
    fs = mv('2026-12-24', '10:10', '2026-12-25', '09:00-10:00')
    cs = mv('2026-12-25', '08:00', '2026-12-25', '10:10-12:10')
    hc = mv('2026-12-25', '10:10', '2027-01-01', '17:50-18:40')
    cr = mv('2026-12-25', '11:10', '2026-12-25', '12:20-12:50')
    r2 = mv('2026-12-28', '22:00', '2027-01-17', '18:50-19:50')
    rv = mv('2026-12-25', '11:50', '2026-12-28', '22:00-23:00')
    cls_w.t = '08:00-09:00'; edge_w.t = '09:00-10:00'
    hc.note = (hc.note + ' 테스트를 실제 앱으로 해서, 이 점검은 Figma 디자인 다듬기용으로 테스트 뒤에 한다.').strip()

    wk = _new('08:00-09:00', '제작', '남은 와이어: 매주 시험 화면 5장 · 재시험-수정', [], (
        f'① 어제 하던 것을 이어서 한다. {WP}에서 시험 추가-기본 · 시험 수정-기본을 복제해 아래 여섯 장을 만든다. 이미 그린 장은 건너뛴다(5분).\n'
        '② 장마다 바뀌는 곳만 그린다. 시험 추가-매주 시험은 맨 위 ‘어느 시험에 넣을까요’ 칩(매주 · 교재 Day / ＋ 새 시험), 매주 고름은 날짜가 칩 대신 글자로 고정, 시험 수정-매주는 ‘매주 시험’ 상자와 [다음 수업으로 미루기] [한동안 쉬기], 쉬기는 ‘언제부터 다시 보나요?’ 날짜 칸 + [취소] [이 날부터 다시 보기], 미룸은 ‘이 날: 다음 수업으로 미뤘어요’ + [원래대로 이 날 보기]. 재시험-수정은 와이어바꿀것 폴더 1_있는화면바꾸기_4.png대로(45분).\n'
        '③ 시험 수정-매주의 두 버튼을 쉬기 · 미룸으로 Navigate to로 잇는다(10분).',
        '다 된 모습\n그림:wire_weekly_1223'),
        '매주 시험 화면 5장 · 재시험-수정 와이어', '여섯 장이 피드백 후 섹션에 있고, 미루기 · 쉬기 버튼이 눌러서 넘어가는가.',
        '12/25에 시험 추가 · 수정 화면을 디자인하기 전에 매주 시험이 있는 경우를 와이어로 끝내 둔다. 디자인 중에 와이어로 돌아가지 않게 한다.', '2026-12-23')
    wk.purpose_label = '목적'; wk.place = '포트폴리오 › 사례 페이지 › 9 해결안 (와이어 전체 화면)'
    wk.no_out = True; wk.guide = ''; wk.bid = 'w09x1'; wk.extra = True
    wk.note = '12/22 아침에 못 끝낸 화면을 이어서 그린다(12/23 형진 님).'
    day('2026-12-23').blocks.append(wk)

    cd = _new('18:40-19:40', '제작', '반 설정 · 고정 시험 디자인', [], (
        '① 디자인 페이지에 피드백 후 섹션의 반 설정-기본 · 고정 시험-만들기 · 고정 시험-수정을 복제한다. Frame 이름은 그대로 둔다(5분).\n'
        '② 키트 부품으로 바꾼다. 입력칸은 text-field, 교재 · 요일 · 종류는 button(selected), 학생 이름도 button, 고정 시험 카드는 새 부품 card-fixed-exam으로 만든다(45분).\n'
        '③ Selection colors에 hex가 남았는지 보고, 실제 앱(반 설정 톱니)과 다른 곳이 있으면 적어 둔다(10분).',
        '다 된 모습\n그림:wire_class_1223'),
        '반 설정 · 고정 시험 디자인 3장', '세 장이 키트 부품 · 변수만 쓰고 실제 앱 반 설정 화면과 같은가.',
        '반 설정과 고정 시험은 자주 쓰지 않지만, 디자인에서 빠지면 사례 페이지의 전체 화면이 비고 개발 전달 때 다시 물어보게 된다.', '2027-01-09')
    cd.purpose_label = '목적'; cd.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    cd.no_out = True; cd.guide = ''; cd.bid = 'w10x1'; cd.extra = True
    day('2027-01-09').blocks.append(cd)

    for d_, t_ in [('2026-12-23', '남은 와이어: 매주 시험 화면'), ('2026-12-24', '와이어 끝 → 디자인 시작 (시각 방향)'),
                   ('2026-12-25', 'UI 키트 · 첫 화면 · 핵심 화면 디자인')]:
        day(d_).title = t_
    for d_ in ('2026-12-23', '2026-12-24', '2026-12-25', '2026-12-28', '2027-01-01', '2027-01-09', '2027-01-17'):
        day(d_).blocks.sort(key=lambda b: b.t)


def week7y(weeks):
    # 12/23 밤 점검. 근거: 형진 님 Figma 캡처(12/21 23:23 시험 수정-기본, 12/22 23:34 · 12/23 00:17 반 설정-고정 시험 추가)와 Figma 스터디 결론
    # (첫 시험 상자 하나에 날짜 · 시작 Day · 먼저 볼 것을 위아래로, 수정 화면 제목은 다음 시험).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        for a_, c_ in pairs:
            assert any(isinstance(x, str) and a_ in x for x in b.steps), (b.t, a_)
            b.steps = tuple(x.replace(a_, c_) if isinstance(x, str) else x for x in b.steps)
    DIR = '프로젝트 파일 CASE01 › 와이어바꿀것 폴더'
    WP = 'wireframe 페이지 › 피드백 후 섹션'

    # ── 12/24 08:00 반 설정 · 고정 시험: 추가 화면은 이미 그려 두었다 ──
    b = find('2026-12-24', '08:00')
    b.steps = (
        f'① 반 설정-기본에 두 가지를 더한다. 학생 이름 아래에 ‘새 학생 이름’ 칸과 [추가], 그 아래에 고정 시험 카드와 [＋ 고정 시험 추가]다. {DIR}의 1_있는화면바꾸기_5.png를 보고 그린다(20분).\n'
        '② 12/22 밤에 그리던 반 설정-고정 시험 추가를 마무리하고, 복제해서 반 설정-고정 시험 수정을 만든다. 수정 화면은 상자 제목을 ‘다음 시험’으로 바꾸고 빨간 글자 ‘이 고정 시험 그만하기’를 더한다(30분).\n'
        '③ 반 카드 톱니부터 고정 시험 추가와 수정까지 눌러서 가게 잇는다(10분).',
        '다 된 모습\n그림:wire_class_1224',
        'Figma 조작 (따라 하기)\n' + ST(
            ['①', '고정 시험 카드 (20분)', '어디: Figma › Case01_시험앱 › component 페이지 ¶ F로 상자를 그리고 안에 T로 교재 이름, 요일, ‘수정 ›’을 쓴다 ¶ 상자를 선택하고 Shift+A → 레이어 이름 card-fixed-exam → Ctrl+Alt+K ¶ wireframe 페이지로 돌아와 Assets 탭(Alt+2)에서 card-fixed-exam을 반 설정-기본의 학생 칸 아래로 끌어 놓는다 ¶ ‘새 학생 이름’ 칸은 text-field를, [추가]와 [＋ 고정 시험 추가]는 button을 끌어 놓고 글자만 바꾼다 ¶ 학생 칸 아래에 새 학생 이름 칸과 고정 시험 카드가 보이면 성공'],
            ['②-1', '반 설정-고정 시험 추가 마무리 (15분)', f'어디: {WP} ¶ 상자 제목 교재와 종류를 요일, 첫 시험과 같은 굵기로 맞춘다 ¶ 교재 하나, 요일 월 · 수 · 금, 날짜 ‘오늘’을 검정으로 바꿔 고른 상태를 보여 준다 ¶ ‘시작 day’는 ‘시작 Day’로, ‘Day1’은 ‘Day 1’로 고친다 ¶ 네 상자 제목의 굵기가 같고 상자마다 고른 값이 검정이면 성공'],
            ['②-2', '반 설정-고정 시험 수정 (15분)', '어디: 캔버스 ¶ 반 설정-고정 시험 추가 이름 클릭 → Ctrl+D → 복제본 이름 반 설정-고정 시험 수정 ¶ ‘첫 시험’은 ‘다음 시험’으로, ‘시작 Day’는 ‘다음 Day’로 바꾼다 ¶ 날짜 칩 ‘오늘’은 다음 수업 날짜로 바꾼다 ¶ 마지막 상자 아래에 T로 ‘이 고정 시험 그만하기’(빨강)를 쓴다 ¶ 두 장이 나란히 있고 수정에만 빨간 글자가 보이면 성공'],
            ['③', '화면 잇기 (10분)', '어디: 오른쪽 패널 Prototype 탭 ¶ 시험 목록-기본의 반 카드 톱니 선택 → 가장자리 ＋를 반 설정-기본으로 끌기 ¶ 반 설정-기본의 ‘＋ 고정 시험 추가’는 반 설정-고정 시험 추가로, 카드의 ‘수정 ›’은 반 설정-고정 시험 수정으로 같은 방법 ¶ ▷(Present)에서 톱니부터 고정 시험 수정까지 가면 성공']))
    b.out = '반 설정-기본 · 반 설정-고정 시험 추가 · 반 설정-고정 시험 수정 와이어'
    b.chk = '세 화면이 있고, 반 카드 톱니부터 고정 시험 수정까지 눌러서 가는가.'

    # 1/9 디자인 블록도 같은 이름 · 그림
    cd = find('2027-01-09', '18:40')
    rep(cd, [('고정 시험-만들기 · 고정 시험-수정', '반 설정-고정 시험 추가 · 반 설정-고정 시험 수정'), ('그림:wire_class_1223', '그림:wire_class_1224')])

    # ── 12/24 10:10 시각 방향: 50분 블록인데 합이 60분이었다 ──
    vd = find('2026-12-24', '10:10')
    rep(vd, [('직접 한다(30분)', '직접 한다(25분)'), ('같은 세 줄을 적는다(20분)', '같은 세 줄을 적는다(15분)')])

    # ── 12/25 08:00 키트 · 09:00 첫 화면: 시각 방향은 어제(12/24), 09:00은 60분 ──
    rep(find('2026-12-25', '08:00'), [('값은 아침에 고른 시각 방향대로', '값은 12/24에 고른 시각 방향대로')])
    rep(find('2026-12-25', '09:00'), [('넘치지 않는지 본다(20분)', '넘치지 않는지 본다(30분)')])

    # ── 12/25 10:10 핵심 화면: text-field는 component 페이지에 이미 있다. 그림은 실제 시험 추가-기본 · 시험 수정-기본 칸대로 ──
    c = find('2026-12-25', '10:10')
    c.why = c.why.replace('어제 만든 키트로', '아침에 만든 키트로')
    i1, i2 = c.steps[0].index('② '), c.steps[0].index('③ ')
    s0 = (c.steps[0][:i1]
          + '② 입력칸 text-field는 component 페이지에 있는 것을 키트 페이지로 복제해 변수를 연결하고, 사진 칸은 photo-item으로 만든다. 세 화면의 회색 상자를 이 부품과 button, 텍스트 스타일로 바꾼다(90분).\n'
          + c.steps[0][i2:])
    ops = next(x for x in c.steps if isinstance(x, str) and x.startswith('Figma 조작'))
    lines = ops.split('\n')
    k = next(i for i, l in enumerate(lines) if l.startswith('| ②-1 |'))
    lines[k] = ('| ②-1 | text-field · photo-item 부품 (30분) | 어디: component 페이지 → 키트 페이지 ¶ component 페이지에서 text-field 이름 클릭 → Ctrl+D → 복제본을 Ctrl+X → 키트 페이지에서 Ctrl+V'
                ' ¶ 안의 input을 선택하고 Fill 칸 점 4개 아이콘 → background/surface/default, Corner radius 칸 → radius/200'
                ' ¶ label 글자는 label/medium, placeholder 글자는 body/medium 스타일로 바꾼다'
                ' ¶ 사진 칸 부품이 component 페이지에 있으면 같은 방법으로 복제한다. 없으면 시험 추가-기본의 사진 칸을 복사해 키트 페이지에 붙이고 → 레이어 이름 photo-item → Ctrl+Alt+K'
                ' ¶ photo-item을 선택하고 오른쪽 Properties 옆 + → Variant → 속성 이름 state, 값 filled → + (Add variant) → 값 empty(＋ 사진 추가)'
                ' ¶ 키트 페이지에 text-field와 photo-item이 보이면 성공 |')
    c.steps = tuple(s0 if x is c.steps[0] else '다 된 모습\n그림:core_screens_1225' if isinstance(x, str) and 'core_screens_1223' in x else '\n'.join(lines) if x is ops else x for x in c.steps)

    # ── 12/25 12:20 크리틱 자료: 새 형식. 글은 AI 초안, 형진 님은 질문을 고르고 화면을 넣는다. 보낸 기록은 12/28 22:00 블록에 ──
    q = find('2026-12-25', '12:20')
    q.title = '크리틱 요청 자료 한 장'
    q.purpose_label = '목적'
    q.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (리뷰 받고 고친 점)'
    q.why = '혼자 보면 놓치는 문제를 다른 디자이너에게 확인받는다. 무엇을 봐 달라고 할지 정해서 보내야 막연한 칭찬 대신 고칠 점이 돌아오고, 고친 점은 사례 페이지에 쓴다.'
    q.steps = (
        '① 디자인 페이지에 ‘크리틱 요청’ Frame을 만들고, 아래 문구를 그대로 붙여 넣는다(10분).\n'
        '② 질문 3개를 오늘 디자인한 화면과 견줘 보고, 더 확인받고 싶은 것이 있으면 바꾼다. 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본을 복제해 같은 Frame 안에 나란히 놓는다(15분).\n'
        '③ Figma 파일을 보기 권한 링크로 열어 둔다. 보내는 건 12/28 22:00 블록에서 한다(5분).',
        '그대로 붙여 넣을 문구\n'
        '“시험 답지 올리기 앱 · 크리틱 요청. 사용자: 수업 사이에 폰으로 답지를 올리는 학원 선생님. 과업: 오늘 답지를 안 올린 반을 찾아 사진을 올린다. 제약: 지금 쓰는 앱을 고친다. 2027년 1월 8일 출시. '
        '봐 주셨으면 하는 것: 1. 답지를 안 올린 반이 바로 눈에 들어오나요? 2. ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않나요? 3. 시험 추가 화면에서 무엇을 먼저 해야 할지 보이나요?”',
        '다 된 모습\n그림:critique_1225',
        'Figma 조작 (따라 하기)\n' + ST(
            ['③', '보기 권한 링크 (5분)', '어디: Figma 화면 오른쪽 위 Share ¶ 링크를 열 수 있는 사람은 ‘링크가 있는 누구나’(Anyone with the link), 권한은 ‘보기’(can view)로 고른다 ¶ Copy link를 누른다 ¶ 로그아웃한 창(시크릿 창)에 링크를 붙여 넣어 화면이 열리면 성공']))
    q.out = '크리틱 요청 Frame 한 장 · 보기 권한 링크'
    q.chk = '화면 세 장과 질문 3개가 한 Frame에 있고, 링크가 로그아웃한 창에서도 열리는가.'
    q.no_out = True; q.guide = ''


def week7z(weeks):
    # 12/24 밤 점검. 근거: teuim index.html(12/23 최신) 카드 색 #2E9E5B · #E5484D · #F08C2E · 글자 #2B2B2B, 저장하는 곳은 ROOM 'exam-tracker' 하나(직원 모두 같이 씀),
    # Figma Learn ‘Create and manage variables and collections’(값에서 마우스 오른쪽 버튼 → Create alias → Libraries 탭).
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        for a_, c_ in pairs:
            assert any(isinstance(x, str) and a_ in x for x in b.steps), (b.t, a_)
            b.steps = tuple(x.replace(a_, c_) if isinstance(x, str) else x for x in b.steps)

    # ── 12/25 08:00 키트: 검정 버튼 글자 · 테두리 · 회색 칸 · 빨간 글자 변수가 없어 hex가 남을 수밖에 없었다 ──
    k = find('2026-12-25', '08:00')
    rep(k, [
        ('상태 색 세 개(success · danger · warning)와 카드 바탕, 글자색, 간격, 모서리 변수를 넣는다. 값은 12/24에 고른 시각 방향대로(25분).',
         '아래 표의 변수를 넣는다. 상태 색 세 개는 실제 앱 색 그대로 쓰고, 나머지는 12/24에 고른 시각 방향에 맞춰 바꿔도 된다. 아직 못 골랐으면 표의 값 그대로 넣는다(25분).'),
        ('그림:kit_1221', '그림:kit_1225'),
        ('| Primitives | green/500 · red/500 · orange/500 · gray/100 · gray/500 · gray/900 · white |',
         '| Primitives | green/500(2E9E5B) · red/500(E5484D) · orange/500(F08C2E) · gray/100(F3F4F6) · gray/300(D1D5DB) · gray/500(6B7280) · gray/900(2B2B2B) · white(FFFFFF) |'),
        ('background/inverse/default(검정 버튼, gray/900) · text/default/default · text/default/subtle |',
         'background/inverse/default(검정 버튼, gray/900) · background/neutral/default(검색칸 · 취소 버튼 · 시험 없는 반 카드, gray/100) · text/default/default(gray/900) · text/default/subtle(보조 글자, gray/500) · text/on-inverse/default(검정 버튼 글자, white) · text/danger/default(빨간 글자, red/500) · border/default/default(테두리, gray/300) |'),
        ('값 칸 오른쪽 클릭 → Create alias → green/500', '값 칸에서 마우스 오른쪽 버튼 → Create alias → Libraries 탭에서 green/500'),
        ('이름 space/400, 값 16 ¶', '이름 space/400, 값 16 → 표의 나머지 크기도 같은 방법 ¶'),
        ('검정 버튼은 background/inverse/default ¶', '검정 버튼은 background/inverse/default ¶ 글자 Fill은 흰 버튼 text/default/default, 검정 버튼 text/on-inverse/default. 테두리가 있으면 Stroke 칸은 border/default/default ¶'),
        ('search-field도 같은 방법. 안의 글자는 body/medium', 'search-field도 같은 방법. 바탕은 background/neutral/default, 안의 글자는 body/medium과 text/default/subtle'),
    ])

    # ── 12/25 09:00 첫 화면: none 바탕도 Semantic으로, shadow/100은 여기서 만든다 ──
    rep(find('2026-12-25', '09:00'), [
        ('none은 띠 없이 바탕 gray/100 ¶', 'none은 띠 없이 바탕 background/neutral/default ¶ 카드 바탕은 background/surface/default로 바꾸고, Effects 칸 + → Drop shadow → 점 4개 아이콘 → + → 이름 shadow/100 → Create style ¶'),
    ])
    rep(find('2026-12-25', '10:10'), [
        ('background/surface/default, Corner radius 칸 → radius/200 ¶ label', 'background/surface/default, Stroke 칸은 border/default/default, Corner radius 칸 → radius/200 ¶ label'),
    ])
    # 첫 화면 디자인은 12/22가 아니라 12/25
    rep(find('2026-12-29', '22:00'), [('12/22에 디자인한 시험 목록-기본', '12/25에 디자인한 시험 목록-기본')])

    # ── 12/27 21:00 실제 앱 확인: 과업은 12/28에 정하는데 12/27에 눌러 보라고 했고, 실제 앱에 올리면 직원 모두가 보는 기록에 들어간다 ──
    h = find('2026-12-27', '21:00')
    h.purpose_label = '목적'
    h.place = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (디자인한 뒤 테스트)'
    h.why = '12/29~31 선생님 테스트 전에 내가 먼저 끝까지 눌러 보고 막히는 곳을 고친다. 실제 앱에 그대로 올리면 직원 모두가 보는 시험 기록에 테스트 답지가 섞이기 때문에, 실제 앱과 똑같고 저장하는 곳만 다른 테스트 링크로 한다.'
    h.steps = (
        '① 채팅에 아래 요청문을 그대로 보내 테스트 링크를 받는다(10분).\n'
        '② 내 폰에서 그 링크를 열고 과업 3개를 처음부터 끝까지 눌러 본다. 막힌 곳과 이상한 문구는 바로 캡처한다(25분).\n'
        '③ 캡처를 채팅에 붙여 고쳐 달라고 한다. 오늘 못 고친 것은 아래 기입표에 남겨 12/28 09:00 파일럿 때 다시 본다(25분).',
        '그대로 붙여 넣을 요청문\n'
        '“실제 시험 앱(teuim 저장소 index.html)을 그대로 복사해서 선생님 테스트용 링크를 하나 만들어 줘. 저장하는 곳(ROOM)만 exam-tracker-test로 바꾸고, 반과 시간표는 실제 앱 것을 한 번 복사해 넣어 줘. '
        '학생 이름과 전화번호는 넣지 말고 예시 이름으로 바꾸고, 문자 보내기는 막아 줘. 실제 앱 파일과 실제 기록은 건드리지 마.”',
        '눌러 볼 과업 3개 (AI 초안, 12/28 08:00에 확정)\n' + T(['과업', '선생님께 읽어 드릴 말'],
            ['1 시험 추가', '“오늘 수업하는 반 중에 답지가 안 올라간 반을 찾아서 답지를 올려 주세요.”'],
            ['2 시험 수정', '“방금 올린 시험에 사진을 한 장 더 넣어 주세요.”'],
            ['3 재시험 추가', '“이 반 학생 한 명이 시험을 다시 봐야 해요. 다음 수업 날에 다시 보게 해 주세요.”']),
        '다 된 모습\n그림:app_check_1227')
    h.out = '테스트 링크 · 과업 3개 확인 메모'
    h.chk = '테스트 링크에서 과업 3개가 끝까지 되고, 실제 앱에는 테스트 답지가 안 보이는가.'
    h.guide = ''
    h.form_fix = dict(getattr(h, 'form_fix', {}) or {}, **{'제작 기록': {
        'label': '과업 확인', 'columns': ['과업', '끝까지 됐나', '막힌 곳 · 이상한 문구', '고쳤나'],
        'example': ['1 시험 추가', '○', '사진을 고른 뒤 올리기 버튼이 안 보임', '12/28 파일럿 때 다시 봄']}})


def week8a(weeks):
    # 12/25 밤 점검. 12/26은 쉬는 날. 12/27 21:00에 받는 테스트 링크(ROOM = exam-tracker-test)와 과업 3개를 12/28 · 12/29가 그대로 이어 쓴다.
    import forms2
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    PLACE = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (디자인한 뒤 테스트)'
    def put(date, t, title, why, steps, out, chk, forms, place=PLACE, note=None):
        b = find(date, t)
        b.title, b.why, b.steps, b.out, b.chk, b.place = title, why, steps, out, chk, place
        b.purpose_label = '목적'; b.guide = ''; b.no_out = True; b.form_fix = {}
        b.when = f'{date[5:]} {t}#8a'                      # 기입표는 이 블록 전용
        forms2.FORMS[(date[5:], f'{t}#8a')] = forms
        if note is not None: b.note = note
        return b
    T3 = '“방금 올린 반의 학생 한 명이 시험을 다시 봐야 해요. 다음 수업 날에 다시 보게 해 주세요.”'

    # ── 12/27 21:00: 시간 · 화면 수를 링크가 세고 처음 상태로 되돌릴 수 있어야 12/29 다음 분이 같은 조건에서 시작한다 ──
    h = find('2026-12-27', '21:00')
    for a_, c_ in [('문자 보내기는 막아 줘. ', '문자 보내기는 막아 줘. 오른쪽 위 구석을 빠르게 3번 누르면 걸린 시간과 거친 화면 수가 보이고, 거기서 처음 상태로 되돌릴 수 있게 해 줘. '),
                   ('“이 반 학생 한 명이 시험을 다시 봐야 해요. 다음 수업 날에 다시 보게 해 주세요.”', T3)]:
        assert any(a_ in x for x in h.steps), a_
        h.steps = tuple(x.replace(a_, c_) for x in h.steps)

    _day(weeks, '2026-12-28').title = '선생님 테스트 준비 · 리뷰어 요청'
    put('2026-12-28', '08:00', '테스트 계획 확정 (과업 3개 · 부를 분 5명)',
        '다섯 분에게 같은 말로 시키고 같은 기준으로 봐야 결과를 합쳐서 말할 수 있다. 오늘 정한 문장과 기준은 12/31까지 바꾸지 않는다.',
        ('① 아래 과업 3개를 소리 내어 읽어 보고 어색한 말만 고친다. 어젯밤 눌러 보다가 막힌 과업이 있으면 그 문장도 같이 본다(20분).\n'
         '② ‘끝난 것으로 보는 때’가 맞는지 테스트 링크에서 확인한다(15분).\n'
         '③ 부를 분 다섯 명을 정해 기입표에 적고, 오늘 출근해서 아래 메시지로 부탁한다. 고친 앱을 처음 써 보는 분을 먼저 고르고, 모자라면 12/18에 해 본 E · A 선생님께 부탁한다(25분).',
         '과업 3개와 끝난 것으로 보는 때 (AI 초안)\n' + T(['과업', '읽어 드릴 말', '끝난 것으로 보는 때'],
            ['1 시험 추가', '“오늘 수업하는 반 중에 답지가 안 올라간 반을 찾아서 답지를 올려 주세요.”', '그 반에 올린 답지가 보인다'],
            ['2 시험 수정', '“방금 올린 시험에 사진을 한 장 더 넣어 주세요.”', '그 시험에 사진이 두 장 보인다'],
            ['3 재시험 추가', T3, '다음 수업 날 목록에 재시험이 보인다']),
         '그대로 보낼 부탁 메시지 (U3~U5는 ‘내일’만 바꾸기)\n“선생님, 내일 1시 30분쯤 10분만 시간 괜찮으실까요? 시험 앱 화면을 고쳤는데, 폰으로 세 가지만 눌러 봐 주시면 돼요. 잘하시는지 보는 게 아니라 앱이 불편한 곳을 찾는 거예요.”',
         '다 된 모습\n그림:plan_1228'),
        '확정한 과업 3개 · 부를 분 5명', '과업 문장에 버튼 이름이 없고, 다섯 분의 날짜가 모두 적혀 있는가.',
        [forms2.F('부를 분', ['순서', '누구(E처럼 알파벳)', '날짜 · 시각', '폰 기종', '답'], fixed=['U1 (12/29)', 'U2 (12/29)', 'U3 (12/30)', 'U4 (12/30)', 'U5 (12/31)'], key='st1'),
         forms2.F('과업에서 고친 말', ['과업', '고친 말', '왜 고쳤나'], fixed=['1 시험 추가', '2 시험 수정', '3 재시험 추가'], tip='고칠 말이 없으면 ‘그대로’만 적는다', key='st2')])

    put('2026-12-28', '09:00', '파일럿 (가족이나 친구 한 명과 먼저 해 보기)',
        '파일럿은 진짜 테스트 전에 다른 사람과 한 번 해 보는 연습이다. 선생님 시간은 다시 얻기 어려우니 헷갈리는 문장과 너무 긴 과업을 여기서 먼저 찾는다.',
        ('① 종이에 단어 몇 개를 적어 사진 두 장을 찍는다. 이 연습용 답지 사진과 테스트 링크를 가족이나 친구 한 명에게 카톡으로 보낸다. 부탁할 사람이 없으면 내가 선생님 역할로 문장만 읽으면서 해 본다(15분).\n'
         '② “학원 선생님이 시험 답지를 올리는 앱이야”까지만 알려 주고, 옆에서 또는 통화하면서 과업 3개를 그대로 읽어 준다. 막혀도 답은 알려 주지 않는다(25분).\n'
         '③ 되물은 말과 멈춘 곳을 기입표에 적고, 아래 표를 보고 고칠지 정한다(20분).',
         '이럴 때는 이렇게\n' + T(['있었던 일', '할 일'],
            ['과업 문장을 되물었다', '문장을 쉬운 말로 고친다'],
            ['세 과업이 8분을 넘었다', '과업 2를 뺀다'],
            ['링크가 안 눌리거나 오류가 났다', '10:10에 테스트 링크를 고친다'],
            ['화면에서 헷갈려 멈췄다', '고치지 않고 선생님도 같은 곳에서 멈추는지 본다']),
         '다 된 모습\n그림:pilot_1228'),
        '파일럿 기록', '과업 3개의 걸린 시간과 고칠 것이 한 줄씩 있는가.',
        [forms2.F('파일럿 기록', ['과업', '걸린 시간', '되물은 말 · 멈춘 곳', '고칠 것'], fixed=['1 시험 추가', '2 시험 수정', '3 재시험 추가'], key='st1')])

    put('2026-12-28', '10:10', '파일럿에서 나온 것 고치기 · 휴대폰 메모 만들기',
        '파일럿에서 걸린 곳을 그대로 두면 내일 선생님도 같은 곳에서 걸려서, 앱이 불편한 건지 테스트 준비가 덜 된 건지 알 수 없다.',
        ('① 파일럿 기록을 붙여서 아래 요청문을 채팅에 보낸다(10분).\n'
         '② 고친 링크로 과업 3개를 폰에서 다시 눌러 본다. 오른쪽 위를 3번 눌러 시간과 화면 수가 보이는지, 처음 상태로 되돌아가는지도 본다(25분).\n'
         '③ 받은 메모를 읽어 보고 내 말투로 고쳐 휴대폰 메모에 넣는다(15분).',
         '그대로 붙여 넣을 요청문\n“파일럿 기록이야: [기입표 내용 붙여 넣기]. 여기서 ‘테스트 링크’라고 적은 것만 테스트 링크에서 고쳐 줘. 실제 앱 파일은 건드리지 마. '
         '그리고 내일 선생님 앞에서 보고 읽을 메모 한 장을 만들어 줘. 시작할 때 할 말, 과업 3개, 막혔을 때 할 말, 끝나고 물을 말 2개 순서로, 과업 문장은 오늘 확정한 그대로 넣어 줘.”',
         '다 된 모습\n그림:memo_1228'),
        '고친 테스트 링크 · 휴대폰 메모 한 장', '고친 링크에서 과업 3개가 끝까지 되고, 처음 상태로 되돌릴 수 있는가.',
        [forms2.F('고친 것', ['파일럿에서 나온 것', '고친 것', '다시 눌러 봄'], ['과업 1을 되물음', '“답지가 안 올라간 반”으로 말을 바꿈', '○'], n=4, key='st1')])

    put('2026-12-28', '22:00', '리뷰어에게 크리틱 요청 보내기',
        '크리틱은 다른 디자이너에게 화면의 부족한 점을 듣는 일이다. 받은 지적과 그중 무엇을 왜 고쳤는지가 사례 페이지에 들어간다.',
        ('① 보낼 분을 고른다. 디자이너 지인이 있으면 먼저 부탁하고, 없으면 ADPList(무료 멘토링 사이트)의 한국 멘토 목록 adplist.org/mentors/location/south-korea에서 한 명을 예약한다(25분).\n'
         '② 12/25에 만든 ‘크리틱 요청’ Frame 링크를 넣어 아래 메시지를 보낸다. 그 Frame을 아직 못 만들었으면 12/25 12:20 블록 문구부터 붙여 넣는다(25분).\n'
         '③ 누구에게 보냈는지 기입표에 적는다(10분).',
         '그대로 보낼 메시지 (○○와 링크만 채우기)\n“안녕하세요, UI/UX 디자이너로 이직을 준비하는 ○○입니다. 학원 선생님이 수업 사이에 폰으로 시험 답지를 올리는 앱을 고치고 있어요. 15분 정도 봐 주실 수 있을까요? '
         '특히 세 가지에서 부족한 점을 짚어 주시면 큰 도움이 됩니다. 1. 답지를 안 올린 반이 바로 눈에 들어오나요? 2. ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않나요? 3. 시험 추가 화면에서 무엇을 먼저 해야 할지 보이나요? '
         '12/31까지 알려 주시면 1월 8일 출시 전에 고칠 수 있어요. 링크: [크리틱 요청 링크]”',
         '다 된 모습\n그림:review_1228'),
        '보낸 메시지 · 리뷰 요청 기록', '한 명 이상에게 보냈고, 링크가 로그아웃한 창에서도 열리는가.',
        [forms2.F('리뷰 요청 기록', ['받는 사람', '보낸 날', '어디로 보냈나', '답 상태'], ['디자이너 지인', '12/28', '카톡', '기다림'], n=4, key='out')],
        place='포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (크리틱과 고친 점)',
        note='받은 지적은 1/1 10:10 블록에서 반영한다. 늦게 오면 받은 날 반영하고, 끝내 못 받으면 혼자 점검했다고 그대로 쓴다.')

    _day(weeks, '2026-12-29').title = '선생님 테스트 1일차 (U1 · U2)'
    put('2026-12-29', '08:00', '테스트 직전 점검 · 남은 디자인 마무리',
        '오후 1시 30분 테스트가 끊기지 않게 링크와 사진, 읽을 말을 마지막으로 확인한다. 준비는 어제 거의 끝났으니 남는 시간에는 12/25에 못 끝낸 디자인을 마친다.',
        ('① 테스트 링크를 처음 상태로 되돌리고, 내 폰에서 과업 3개가 되는지 한 번 눌러 본다. 다 해 본 뒤 다시 처음 상태로 되돌린다(15분).\n'
         '② 휴대폰 메모를 소리 내어 한 번 읽는다. 선생님께 보낼 링크와 연습용 답지 사진 두 장도 카톡에 준비해 둔다(15분).\n'
         '③ 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본 · 재시험-추가 디자인 중 못 끝낸 화면을 마무리한다. 다 끝났으면 밤 22:00의 상태 화면 디자인을 먼저 시작한다(90분).',
         '다 된 모습\n그림:ready_1229'),
        '테스트 준비 끝 · 디자인 화면 4장', '테스트 링크가 처음 상태이고, 휴대폰에 링크 · 사진 두 장 · 메모가 있는가.',
        [forms2.F('디자인 마무리', ['화면', '다 됐나', '남은 것'], fixed=['시험 목록-기본', '시험 추가-기본', '시험 수정-기본', '재시험-추가'], key='st1')])

    put('2026-12-29', '10:10', '결과표 틀 · 캡처 폴더 준비',
        '다섯 분 기록을 같은 표에 모아야 몇 분이 어디서 막혔는지 숫자로 말할 수 있다. 표는 AI가 만들고 나는 빠진 칸이 없는지 본다.',
        ('① 아래 요청문을 채팅에 보내 빈 결과표를 받는다(10분).\n'
         '② 사례 페이지에 쓸 숫자가 빠지지 않았는지 보고 고친다. 출시 전 숫자는 E · A 선생님 것이라, 두 분이 다시 해 주실 때만 바로 견줄 수 있다(25분).\n'
         '③ PC에 테스트_1229 폴더를 만들고 캡처 이름은 U1-과업2처럼 쓴다(15분).',
         '그대로 붙여 넣을 요청문\n“선생님 테스트 결과표를 빈 표로 만들어 줘. 줄은 U1~U5, 칸은 과업 1 · 2 · 3마다 도움 없이 끝냈나, 걸린 시간, 화면 수를 넣고 맨 끝에 헷갈린 점을 넣어 줘. '
         '맨 위 두 줄에는 CASE01 시트 전후 비교 탭의 출시 전 숫자(E 선생님 4분 · 18화면, A 선생님 2분 · 13화면)를 참고로 넣어 줘. 시트는 고치지 마.”',
         '다 된 모습\n그림:result_1229'),
        '빈 결과표 · 캡처 폴더', '다섯 분과 과업 3개 칸이 모두 있고, 캡처 폴더가 있는가.',
        [forms2.F('결과표에서 고친 점', ['AI가 만든 것', '고친 것', '이유'], ['헷갈린 점 칸이 하나', '과업마다 나눔', '어느 과업에서 막혔는지 알아야 해서'], n=3, key='out')], note='')

    put('2026-12-29', '13:30', '근무 중 · 선생님 테스트 U1 · U2 (한 분 10분)',
        '화면을 고친 뒤 선생님이 도움 없이 답지를 올릴 수 있는지 직접 본다. 실제로 쓸 때는 옆에서 도와줄 사람이 없으니 막혀도 답을 알려 드리지 않는다.',
        ('① 링크와 연습용 답지 사진 두 장을 선생님 폰으로 보내고, 휴대폰 메모의 시작하는 말을 읽는다. 녹음과 녹화는 하지 않는다(한 분 2분).\n'
         '② 과업 3개를 하나씩 읽어 드리고 지켜본다. 멈추시면 “지금 무엇을 찾고 계세요?”만 묻는다(한 분 6분).\n'
         '③ 끝나고 두 가지를 묻고, 오른쪽 위를 3번 눌러 시간과 화면 수를 적는다. U2를 시작하기 전에 처음 상태로 되돌린다(한 분 2분).',
         '끝나고 물을 말\n“가장 헷갈렸던 곳은 어디였어요?”\n“수업 사이에 쓴다면 무엇이 걱정되세요?”',
         '다 된 모습\n그림:test_1229'),
        'U1 · U2 기록', '두 분의 과업 3개가 모두 한 줄씩 적혀 있는가.',
        [forms2.F('U1 · U2 기록', ['누구 · 과업', '도움 없이 끝냈나', '시간 · 화면 수', '헷갈린 점', '한 말(그대로)'],
                  fixed=['U1 · 1 시험 추가', 'U1 · 2 시험 수정', 'U1 · 3 재시험 추가', 'U2 · 1 시험 추가', 'U2 · 2 시험 수정', 'U2 · 3 재시험 추가'], key='st1'),
         forms2.F('끝나고 하신 말', ['누구', '가장 헷갈린 곳', '걱정되는 것'], fixed=['U1', 'U2'], key='st2')],
        note='12/30 08:00에 이 기록을 결과표에 옮긴다.')


def week8b(weeks):
    # 12/26 밤 점검. 12/27 · 12/28은 week8a 그대로 두고, 옛 형식이던 12/30 · 12/31을 12/29 13:30 블록(테스트 링크 · 과업 3개 · 휴대폰 메모)에 이어 붙인다.
    import forms2
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    PLACE = '포트폴리오 › 사례 페이지 › 10 테스트 결과 (디자인한 뒤 테스트)'
    FIX = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달 (테스트 뒤 고친 점)'
    def put(date, t, title, why, steps, out, chk, forms, place=PLACE, note='', early=''):
        b = find(date, t)
        b.title, b.why, b.steps, b.out, b.chk, b.place = title, why, steps, out, chk, place
        b.purpose_label = '목적'; b.guide = ''; b.no_out = True; b.form_fix = {}; b.fig = None
        b.note, b.early = note, early
        b.when = f'{date[5:]} {t}#8b'
        forms2.FORMS[(date[5:], f'{t}#8b')] = forms
        return b
    AIREC = lambda tip: forms2.F('AI 활용 기록', ['적을 것', '내용'], fixed=['AI에 맡긴 일', 'AI가 틀리거나 지나친 것', '내가 내린 판단 · 근거'], tip=tip, key='airec')
    BOARD = ('Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
        ['①', '테스트 결과 섹션 (5분)', '어디: Figma › Case01_시험앱 › 디자인 페이지 빈 곳 ¶ Shift+S → 넓게 드래그 → 섹션 이름을 테스트 결과로 바꾼다'],
        ['②', '막힌 장면 (한 장면 15분)', '어디: 캔버스 ¶ 캡처 파일을 섹션 안으로 끌어 놓는다 ¶ Shift+L → 막힌 자리를 가리키는 화살표를 그린다 ¶ T → 캡처 아래에 누가 어디서 막혔는지 한 줄, 하신 말 한 줄을 적는다 ¶ 캡처와 글자를 같이 선택 → Ctrl+Alt+G → Frame 이름 U1-과업3 ¶ 그림처럼 한 장면이 한 묶음으로 보이면 성공']))

    # ── 12/30 ──
    _day(weeks, '2026-12-30').title = '선생님 테스트 2일차 (U3 · U4)'
    put('2026-12-30', '08:00', 'U1 · U2 결과 정리 · 막힌 장면 모으기',
        '어제 본 것을 잊기 전에 숫자는 결과표에, 막힌 장면은 그림으로 남긴다. 사례 페이지에서는 막힌 화면과 선생님이 하신 말이 고친 이유가 된다.',
        ('① 아래 요청문에 어제 13:30 기입표 내용을 붙여 보내고, 채워진 결과표를 받는다(10분).\n'
         '② 결과표를 내 기록과 한 줄씩 견줘 본다. ‘어려워하셨다’처럼 짐작한 말은 ‘날짜 칸을 두 번 눌렀다’처럼 본 것으로 고친다(40분).\n'
         '③ 막힌 장면을 테스트 링크에서 다시 열어 캡처하고 테스트_1229 폴더에 넣은 뒤, Figma 테스트 결과 섹션에 모은다. 막힌 곳이 많으면 도움이 필요했던 장면부터 넷까지만 한다(70분).',
         '그대로 붙여 넣을 요청문\n“어제 선생님 테스트 기록이야: [12/29 13:30 기입표 내용 붙여 넣기]. 12/29에 만든 빈 결과표의 U1, U2 줄을 채워 줘. 기록에 없는 칸은 ‘기록 없음’으로 두고 짐작해서 채우지 마. '
         '도움 없이 못 끝낸 과업은 따로 모아서 어느 화면에서 막혔는지 한 줄씩 적어 줘.”',
         '다 된 모습\n그림:sum_1230', BOARD),
        'U1 · U2가 채워진 결과표 · 막힌 장면 그림', '도움 없이 못 끝낸 과업마다 막힌 장면 그림이 한 장씩 있는가.',
        [forms2.F('결과표에서 고친 것', ['AI가 적은 것', '내가 본 것'], ['U1이 날짜를 어려워함', '날짜 칸을 두 번 누르고 “다음 수업이 언제더라?”라고 함'], n=4, key='st1')],
        early='어젯밤 22:00 상태 화면 디자인 1에서 못 끝낸 화면을 이어서 한다.')

    put('2026-12-30', '10:10', 'U3 · U4 테스트 준비 · 남은 상태 화면',
        '다섯 분이 같은 조건에서 해야 결과를 합칠 수 있다. 어제 막힌 곳이 보여도 테스트 링크의 화면은 1/1까지 고치지 않는다.',
        ('① 어제 선생님이 되물은 낱말이 있으면 휴대폰 메모에서 그 낱말만 쉬운 말로 바꾸고, 시키는 일은 그대로 둔다. 되물은 말이 없었으면 넘어간다(10분).\n'
         '② 테스트 링크를 처음 상태로 되돌리고 과업 1만 눌러 본 뒤 다시 되돌린다. U3 · U4 선생님께 아래 메시지로 시간을 확인한다(15분).\n'
         '③ 어젯밤 22:00에 못 끝낸 상태 화면(시험 목록-수업 없음 · 시험 목록-빈 화면 · 시험 목록-공휴일)을 마무리한다(25분).',
         '그대로 보낼 확인 메시지\n“선생님, 오늘 1시 30분쯤 시험 앱 10분만 부탁드려요. 폰만 들고 오시면 돼요!”',
         '링크가 고장 났을 때\n버튼이 안 눌리거나 오류가 뜨는 것만 채팅에 캡처를 보내 고친다. 고쳤으면 결과표에 ‘U3부터 고친 링크’라고 남긴다.',
         '다 된 모습\n그림:ready_1230'),
        'U3 · U4 준비 끝 · 상태 화면 3장', '테스트 링크가 처음 상태이고, 두 분의 시간을 확인했는가.',
        [forms2.F('바꾼 낱말', ['과업', '전', '후', '왜'], ['3 재시험 추가', '다시 보게 해 주세요', '재시험을 넣어 주세요', 'U1이 무슨 뜻인지 되물음'], n=2, tip='없으면 비워 둔다', key='st1')])

    TEST = ('① 링크와 연습용 답지 사진 두 장을 선생님 폰으로 보내고, 휴대폰 메모의 시작하는 말을 읽는다. 녹음과 녹화는 하지 않는다(한 분 2분).\n'
            '② 과업 3개를 하나씩 읽어 드리고 지켜본다. 멈추시면 “지금 무엇을 찾고 계세요?”만 묻는다(한 분 6분).\n')
    ASK = '끝나고 물을 말\n“가장 헷갈렸던 곳은 어디였어요?”\n“수업 사이에 쓴다면 무엇이 걱정되세요?”'
    RC = ['누구 · 과업', '도움 없이 끝냈나', '시간 · 화면 수', '헷갈린 점', '한 말(그대로)']
    put('2026-12-30', '13:30', '근무 중 · 선생님 테스트 U3 · U4 (한 분 10분)',
        '어제 두 분이 막힌 곳에서 오늘도 막히는지 본다. 같은 곳에서 여러 분이 막히면 개인 차이가 아니라 화면 문제라고 말할 수 있다.',
        (TEST + '③ 끝나고 두 가지를 묻고, 오른쪽 위를 3번 눌러 시간과 화면 수를 적는다. U4를 시작하기 전에 처음 상태로 되돌린다(한 분 2분).',
         ASK, '하지 않을 것\n“어제 다른 선생님도 여기서 막히셨어요” 같은 말은 하지 않는다. 듣고 나면 그곳을 더 신경 쓰게 된다.',
         '다 된 모습\n그림:test_1230'),
        'U3 · U4 기록', '두 분의 과업 3개가 모두 한 줄씩 적혀 있는가.',
        [forms2.F('U3 · U4 기록', RC, fixed=['U3 · 1 시험 추가', 'U3 · 2 시험 수정', 'U3 · 3 재시험 추가', 'U4 · 1 시험 추가', 'U4 · 2 시험 수정', 'U4 · 3 재시험 추가'], key='st1'),
         forms2.F('끝나고 하신 말', ['누구', '가장 헷갈린 곳', '걱정되는 것'], fixed=['U3', 'U4'], key='st2')],
        note='12/31 08:00에 이 기록을 결과표에 더한다.')

    # 규칙 찾기 1 · 2(토스)는 1/9 · 1/17로 옮겨져 이 블록이 처음 하는 규칙 찾기다 → 재는 방법을 여기서 쓴다. 이어지는 화면은 1/1 22:00.
    put('2026-12-30', '22:00', '규칙 찾기 3 · 당근 규칙 정리',
        '잘 만든 앱은 화면이 달라도 여백과 글자 크기가 같다. 그 규칙을 직접 재서 찾아 두면, 1/1 22:00에 당근에 없는 ‘동네 행사 상세’ 화면을 당근처럼 만들 수 있다.',
        ('① 당근 앱에서 홈, 동네생활 목록, 글 상세, 채팅 목록 네 화면을 폰으로 캡처해 PC로 옮긴다. 이름과 얼굴이 보이면 가린다(10분).\n'
         '② 네 장에서 여백, 글자 크기, 색, 버튼을 잰다. 세 장 넘게 같은 값이면 규칙으로 본다(30분).\n'
         '③ 찾은 규칙을 Figma ‘규칙’ Frame 한 장에 적는다(20분).',
         '다 된 모습\n그림:daangn_rule_1230',
         'Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
            ['①', '캡처 4장 놓기 (10분)', '어디: Figma › UI 따라 만들기 파일 ¶ 왼쪽 Pages 옆 + → 페이지 이름 03 당근-규칙 ¶ 캡처 4장을 캔버스로 끌어 놓는다 ¶ 한 장씩 선택 → K(Scale 도구) → 오른쪽 패널 W 칸 390 → V ¶ 네 장 폭이 모두 390이면 성공. 폭을 맞춰야 잰 값이 서로 비교된다'],
            ['②', '여백 · 글자 재기 (30분)', '어디: 캡처 위 ¶ R → 화면 왼쪽 끝부터 글자 시작까지 네모를 그린다 → 오른쪽 패널 W가 좌우 여백이다 ¶ 줄과 줄 사이도 네모를 그려 H를 본다 ¶ T → 캡처 글자 위에 같은 글자를 쓰고, 크기가 겹칠 때까지 Font size를 바꾼다 ¶ 색은 네모 선택 → Fill 색 칸 클릭 → 스포이트로 캡처의 버튼을 찍는다 ¶ 1~2 차이는 재다가 생긴 오차라 가까운 짝수로 적는다'],
            ['③', '규칙 한 장 (20분)', '어디: 캔버스 ¶ F → 캡처 옆에 Frame을 그리고 이름을 규칙으로 바꾼다 ¶ T로 여백 · 글자 · 색 · 버튼을 한 줄씩 적고, 몇 장에서 같았는지 옆에 쓴다 ¶ 이 한 장만 보고 새 화면을 만들 수 있으면 성공'])),
        '당근 규칙 1장', '규칙마다 네 장 중 몇 장에서 같았는지 적혀 있는가.',
        [forms2.F('찾은 규칙', ['종류', '규칙', '근거(몇 장 중 몇 장)'], fixed=['여백 · 간격', '글자 크기 · 굵기', '색(강조 · 바탕 · 회색)', '버튼 · 모서리'], key='st1')],
        place='연습용 (면접에서 “잘 만든 앱을 어떻게 보나요?”에 답할 때)')

    # ── 12/31 ──
    _day(weeks, '2026-12-31').title = '선생님 테스트 3일차 (U5) · 고칠 것 정하기'
    put('2026-12-31', '08:00', 'U3 · U4 결과 정리',
        '네 분의 결과를 한 표에 모으면 여러 분이 같이 막힌 곳이 보인다. 09:00에 이 표로 문제 목록을 만든다.',
        ('① 아래 요청문에 어제 13:30 기입표 내용을 붙여 보낸다(10분).\n'
         '② 결과표를 내 기록과 견줘 보고, 짐작한 말은 본 것으로 고친다(20분).\n'
         '③ 새로 막힌 장면만 캡처해서 Figma 디자인 페이지의 테스트 결과 섹션에 더한다. U1 · U2와 같은 곳에서 막혔으면 새로 만들지 말고 있는 그림에 ‘U3도 같은 곳’이라고 적는다(30분).',
         '그대로 붙여 넣을 요청문\n“어제 선생님 테스트 기록이야: [12/30 13:30 기입표 내용 붙여 넣기]. 결과표의 U3, U4 줄을 채워 줘. 기록에 없는 칸은 ‘기록 없음’으로 둬. '
         '그리고 과업마다 네 분 중 몇 분이 도움 없이 끝냈는지 세어 줘. 네 분뿐이라 퍼센트는 쓰지 말고 ‘4명 중 3명’처럼 써 줘.”',
         '다 된 모습\n그림:sum_1231'),
        'U1~U4가 채워진 결과표', '과업마다 ‘4명 중 몇 명’이 적혀 있고, 직접 세어 본 수와 같은가.',
        [forms2.F('과업별 결과', ['과업', '도움 없이 끝낸 분', '가장 많이 막힌 곳'], fixed=['1 시험 추가', '2 시험 수정', '3 재시험 추가'], key='st1')])

    put('2026-12-31', '09:00', '문제 목록 · 심각도 정하기',
        '출시까지 여드레라 다 고칠 수 없다. 얼마나 심한 문제인지 점수를 매기면 무엇부터 고칠지, 왜 그것부터 고쳤는지 말할 수 있다.',
        ('① 아래 요청문을 보내 막힌 곳을 문제별로 묶은 표를 받는다(10분).\n'
         '② 문제마다 심각도를 내가 정한다. 지켜본 사람이 나뿐이라 점수는 AI에게 맡기지 않는다(35분).\n'
         '③ 점수가 높은 순서로 기입표에 적는다(15분).',
         '그대로 붙여 넣을 요청문\n“방금 채운 결과표에서 막힌 곳을 같은 문제끼리 묶어 줘. 칸은 문제 한 줄, 어느 화면, 막힌 분(U1처럼), 하신 말. '
         '문제는 ‘날짜 고르는 곳을 못 찾는다’처럼 본 대로 쓰고, 고칠 방법과 심각도는 쓰지 마.”',
         '심각도 (닐슨 노먼 그룹 0~4점)\n' + T(['점수', '이럴 때'],
            ['4 꼭 고친다', '도와드려도 끝내지 못했다'],
            ['3 먼저 고친다', '도와드려야 끝냈거나, 여러 분이 같은 곳에서 오래 멈췄다'],
            ['2 나중에 고친다', '잠깐 헤맸지만 혼자 끝냈다'],
            ['1 시간 남으면', '쓰는 데는 문제없고 보기에만 어색하다'],
            ['0 문제 아님', '한 분의 취향이었다']),
         '다 된 모습\n그림:problem_1231'),
        '문제 목록', '문제마다 누가 막혔는지와 심각도가 있고, 3점 이상이 맨 위에 있는가.',
        [forms2.F('문제 목록', ['문제', '어느 화면', '막힌 분', '심각도(0~4)', '그 점수를 준 이유'], ['날짜 고르는 곳을 못 찾는다', '재시험-추가', 'U1 · U3', '3', '두 분 다 물어보고 나서 끝냄'], n=8, key='out')],
        note='U5 결과는 1/1 08:00에 더하고 점수를 다시 본다.')

    put('2026-12-31', '10:10', '고칠 방법 정하기',
        '문제 하나에 방법을 두 가지 놓고 고르면, 왜 이렇게 고쳤는지 면접에서 말할 수 있다. 1/1 08:00에는 여기서 고른 대로 Figma 화면을 고친다.',
        ('① 심각도 3점 이상 문제를 아래 요청문에 넣어 보낸다. 3점 이상이 없으면 2점에서 막힌 분이 많은 것 두 개를 넣는다(10분).\n'
         '② 문제마다 하나를 고르고 이유를 적는다. 둘 다 아니면 내 방법을 적는다(25분).\n'
         '③ 1/1 08:00에 고칠 순서를 정한다. 두 시간 안에 끝낼 만큼만 1/1에 하고, 나머지는 1/2 13:00으로 넘긴다(15분).',
         '그대로 붙여 넣을 요청문\n“학원 선생님이 수업 사이에 폰으로 시험 답지를 올리는 앱이야. 아래 문제마다 고칠 방법을 두 가지씩 표로 줘: [3점 이상 문제와 화면 이름 붙여 넣기]. '
         '칸은 방법, 바뀌는 화면, 좋아지는 점, 나빠지는 점. 화면을 새로 만들기보다 있는 버튼과 칸을 고치는 방법부터 써 줘.”',
         '다 된 모습\n그림:fixplan_1231'),
        '고칠 방법과 순서', '3점 이상 문제마다 고른 방법과 이유가 한 줄씩 있는가.',
        [forms2.F('고칠 방법', ['순서 · 문제', '고른 방법', '버린 방법', '고른 이유', '언제'], ['1 날짜 고르는 곳을 못 찾는다', '날짜 칩을 맨 위로 올림', '안내 문구를 붙임', '문구는 바쁠 때 안 읽음', '1/1 08:00'], n=6, key='st1')],
        place=FIX)

    put('2026-12-31', '13:30', '근무 중 · 선생님 테스트 U5 (10분)',
        '다섯 번째 분이다. 12/28에 L 선생님을 정해 두었다면 답지를 올리는 분이 아니라 채점하는 분이라 다른 곳에서 막힐 수 있고, 그 차이도 결과로 남긴다.',
        (TEST + '③ 끝나고 두 가지를 묻고, 오른쪽 위를 3번 눌러 시간과 화면 수를 적는다(2분).',
         ASK, '다 된 모습\n그림:test_1231'),
        'U5 기록', '과업 3개가 모두 한 줄씩 적혀 있는가.',
        [forms2.F('U5 기록', RC, fixed=['U5 · 1 시험 추가', 'U5 · 2 시험 수정', 'U5 · 3 재시험 추가'], key='st1'),
         forms2.F('끝나고 하신 말', ['누구(맡은 일)', '가장 헷갈린 곳', '걱정되는 것'], fixed=['U5'], key='st2')],
        note='이 기록은 1/1 08:00 앞 20분에 결과표와 문제 목록에 더한다. 바빠서 못 하셨으면 네 분 결과로 마치고, 사례 페이지에도 네 분이라고 쓴다.')

    put('2026-12-31', '22:00', '실제 앱에 넣을 것 정하기 (1/8 출시)',
        '1/8까지 실제 앱(teuim)에 무엇을 넣을지 정한다. 욕심내서 다 넣으면 매일 쓰는 앱이 고장 날 수 있어서, AI로 바뀌는 곳을 먼저 확인하고 범위는 내가 정한다.',
        ('① 오늘 10:10에 고른 방법을 아래 요청문에 넣어 보낸다. 오후 U5에서 새로 나온 큰 문제도 같이 넣는다(15분).\n'
         '② 받은 표를 보고 ‘1/8에 넣기 · 출시 뒤에 넣기 · 안 넣기’로 나눈다(30분).\n'
         '③ AI가 틀린 곳과 내가 정한 이유를 AI 활용 기록에 적는다(15분).',
         '그대로 붙여 넣을 요청문\n“teuim 저장소의 index.html이 지금 직원들이 쓰는 시험 앱이야. 고칠 것은 이거야: [10:10에 고른 방법 붙여 넣기]. '
         '하나마다 지금 앱에서 이미 되는지, 바뀌는 화면, 저장된 기록이 바뀌는지, 작업 크기(작음 · 중간 · 큼)와 그렇게 본 이유를 표로 줘. 코드는 아직 고치지 말고, 넣을지 말지도 정하지 마.”',
         '나누는 기준\n' + T(['이러면', '이렇게'],
            ['문제가 3점 이상이고, 저장된 기록이 안 바뀐다', '1/8에 넣기'],
            ['저장된 기록이 바뀌거나 작업이 크다', '출시 뒤에 넣기'],
            ['2점 이하이고 한 분만 막혔다', '안 넣기'],
            ['이미 앱에 있다', '목록에서 빼기']),
         '다 된 모습\n그림:scope_1231'),
        '1/8에 넣을 것 목록', '하나마다 넣는 때와 이유가 있고, 저장된 기록이 바뀌는 것은 따로 표시했는가.',
        [forms2.F('실제 앱에 넣을 것', ['고칠 것', '언제(1/8 · 출시 뒤 · 안 넣기)', '저장된 기록이 바뀌나', '이유'], ['재시험 날짜 칩을 맨 위로', '1/8', '아니오', '3점 문제이고 자리만 바꾸면 됨'], n=6, key='st1'),
         AIREC('예: AI가 큰 작업이라고 했지만, 자리만 바꾸는 일이라 내가 작음으로 고쳤다')],
        place='포트폴리오 › 사례 페이지 › 12 출시 (무엇을 넣고 무엇을 뺐나)')


def week8c(weeks):
    # 12/27 밤 점검. 형진 님이 12/27 14시에 ‘와이어는 얼추 됐고 색과 전체 UI를 정해야 한다’고 했다 = 12/25 키트 · 화면 디자인은 아직 없다.
    # 날짜 · 시간은 그대로 두고, 없는 결과물(크리틱 요청 Frame · 디자인된 시험 목록-기본)을 가리키던 곳만 순서에 맞게 고친다.
    import forms2
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        for a_, c_ in pairs:
            assert any(a_ in x for x in b.steps), a_
            b.steps = tuple(x.replace(a_, c_) for x in b.steps)

    # 12/28 08:00: 어젯밤 링크를 못 받았으면 09:00 파일럿이 막힌다
    p = find('2026-12-28', '08:00')
    rep(p, [('① 아래 과업 3개를', '① 어젯밤 테스트 링크를 못 받았으면 12/27 21:00 블록의 요청문부터 채팅에 보낸다. 그다음 아래 과업 3개를')])

    # 12/28 22:00
    r = find('2026-12-28', '22:00')
    r.title = '리뷰어에게 부탁 보내기 · 디자인 색 정하기'
    r.why = '크리틱은 다른 디자이너에게 화면의 부족한 점을 듣는 일이다. 보여 줄 디자인은 아직 없지만 답을 받는 데 며칠 걸리니 부탁부터 하고, 내일 아침 바로 디자인할 수 있게 색을 정해 둔다.'
    r.steps = (
        '① 보낼 분을 고른다. 디자이너 지인이 있으면 먼저 부탁하고, 없으면 ADPList(무료 멘토링 사이트)의 한국 멘토 목록 adplist.org/mentors/location/south-korea에서 한 명을 예약한다(25분).\n'
        '② 아래 메시지를 보내고 기입표에 적는다. 화면 링크는 12/30 10:10에 보낸다(10분).\n'
        '③ 12/27에 받은 그림 두 장(디자인_색방향_후보_1227.png, 트임시험_디자인_v1_1227.png)을 보고 아래 세 가지를 정해 기입표에 적는다. 이미 정했으면 정한 것만 옮겨 적는다(25분).',
        '그대로 보낼 메시지 (○○만 채우기)\n“안녕하세요, UI/UX 디자이너로 이직을 준비하는 ○○입니다. 학원 선생님이 수업 사이에 폰으로 시험 답지를 올리는 앱을 고치고 있어요. '
        '12/30에 첫 화면 디자인을 보내 드리면 15분 정도 봐 주실 수 있을까요? 답지를 안 올린 반이 바로 눈에 들어오는지, ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않는지가 가장 궁금해요. '
        '12/31까지 알려 주시면 1월 8일 출시 전에 고칠 수 있어요.”',
        '정할 것 세 가지\n' + T(['정할 것', 'AI 추천과 이유'],
            ['색 A · B · C 중 하나', 'B. 로고 초록을 누르는 곳에만 쓰면 빨강 · 초록 · 주황 띠가 가장 잘 보인다'],
            ['카드에 ‘안 올림 · 올림’ 글 배지를 넣을까', '넣기. 빨강과 초록을 구분하기 어려운 분도 글로 알 수 있다'],
            ['맨 위 요약 배지와 안 올린 반을 위로 올리는 정렬을 넣을까', '이번에는 빼기. 12/18 테스트에서 확인한 화면에 없던 것이라 출시 뒤에 따로 본다']),
        '다 된 모습\n그림:review_1228')
    r.out, r.chk = '보낸 부탁 메시지 · 정한 색과 이유', '한 명 이상에게 부탁했고, 세 가지를 정한 이유가 한 줄씩 있는가.'
    r.when = '12-28 22:00#8c'
    forms2.FORMS[('12-28', '22:00#8c')] = [
        forms2.F('리뷰 요청 기록', ['받는 사람', '부탁한 날', '화면 보낸 날', '답 상태'], ['디자이너 지인', '12/28 카톡', '12/30', '기다림'], n=4, key='out'),
        forms2.F('디자인에서 정한 것', ['정할 것', '고른 것', '이유'], fixed=['색 A · B · C', '카드 글 배지', '요약 배지 · 정렬'], key='st1')]

    # 12/29 08:00
    d = find('2026-12-29', '08:00')
    d.title = '테스트 직전 점검 · 첫 화면 디자인'
    d.why = '오후 1시 30분 테스트가 끊기지 않게 링크와 사진, 읽을 말을 마지막으로 확인한다. 남는 시간에는 어젯밤 정한 색으로 첫 화면을 디자인한다. 12/30에 리뷰어에게 보낼 화면이다.'
    a, b_, _ = d.steps[0].split('\n')
    COL = ('넣을 색 (B로 정했을 때의 값, 이름은 확정판)\n' + T(['쓰는 곳', '변수 이름과 값'],
        ['고른 날짜, 올리기 버튼', 'background/brand/default → green/700(3F735C)'],
        ['카드 안 ＋ 시험 추가 버튼', 'background/brand/subtle → green/100(E8F1EC)'],
        ['＋ 시험 추가 글자', 'text/brand/default → green/700(3F735C)'],
        ['초록 바탕 위 글자', 'text/on-brand/default → white(FFFFFF)'],
        ['올린 반 띠', 'background/success/default → green/500(2EA65D)'],
        ['안 올린 반 띠', 'background/danger/default → red/500(E5484D)'],
        ['재시험 띠', 'background/warning/default → orange/500(F08C1F)'],
        ['화면 바탕', 'background/default/default → gray/100(F2F4F6)'],
        ['시험 칸, 시험 없음 버튼', 'background/neutral/default → gray/100(F2F4F6)'],
        ['반 카드, 검색칸', 'background/surface/default → white(FFFFFF)'],
        ['테두리, 시험 없는 반 띠', 'border/default/default → gray/300(D1D6DB)'],
        ['반 이름', 'text/default/default → gray/900(191F28)'],
        ['시간, 요일, 선생님', 'text/default/subtle → gray/700(4E5968)']))
    FIG = ('Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
        ['③-1', '색 변수 · 글자 스타일 (35분)', '어디: 변수 창 › 화면 맨 왼쪽 막대의 Variables 클릭 ¶ 12/25에 만든 변수가 있으면 값만 표대로 바꾸고, 없는 것만 새로 만든다 ¶ ＋ Create variable → Color → 이름 green/700 → 값 칸에 3F735C ¶ 처음 생긴 컬렉션 이름을 Primitives로 바꾸고 나머지 색도 넣는다 ¶ 컬렉션 목록 옆 More options(점 세 개) → Create collection → 이름 Semantic ¶ Semantic에서 변수를 만들고 값 칸에서 마우스 오른쪽 버튼 → Create alias → Primitives 색을 고른다 ¶ 캔버스에서 T로 글자를 쓰고 Typography 제목 오른쪽 점 4개 아이콘 → + 로 스타일 세 개를 만든다. heading/medium 20/28 Bold, body/small 14/20 Regular, label/medium 16/16 Bold ¶ Semantic 값 칸마다 Primitives 이름이 보이면 성공'],
        ['③-2', '반 카드 색 입히기 (30분)', '어디: component 페이지 ¶ card-class 세트(보라 점선 테두리) 이름 클릭 → Ctrl+D → 복제본을 Ctrl+X ¶ 왼쪽 Pages에서 키트 페이지(없으면 + 로 만든다) → Ctrl+V ¶ 복제본의 띠 사각형 선택 → Fill 칸 점 4개 아이콘 → status마다 띠 색을 고른다 ¶ 카드 바탕은 background/surface/default, Corner radius 칸은 16 ¶ 반 이름은 heading/medium, 나머지 글자는 body/small ¶ 글 배지를 넣기로 했으면 반 이름 옆에 T로 ‘안 올림’을 쓰고 Shift+A로 감싼다. 바탕은 띠와 같은 변수에 투명도 10%, 글자는 text/default/default ¶ 네 가지 status의 띠 색이 다르게 보이면 성공'],
        ['③-3', '시험 목록-기본 (25분)', '어디: wireframe 페이지 › 피드백 후 섹션 ¶ 시험 목록-기본 이름 클릭 → Ctrl+C → 디자인 페이지(없으면 + 로 만든다) → Ctrl+V ¶ 화면 Frame 바탕을 background/default/default로 바꾼다 ¶ 반 카드 선택 → 오른쪽 맨 위 Instance 이름 ▾ → 키트 페이지 card-class → 반마다 status를 고른다 ¶ 고른 날짜, 검색칸, 버튼의 Fill을 표대로 바꾼다 ¶ 화면 전체를 선택했을 때 Selection colors에 변수 이름만 보이면 성공']))
    d.steps = (a + '\n' + b_ + '\n③ 키트에 색을 넣고, 반 카드와 시험 목록-기본 한 장을 디자인한다. 시험 추가-기본 · 시험 수정-기본 · 재시험-추가는 오늘 하지 않는다(90분).',
               '다 된 모습\n그림:ready_1229\n그림:design_list_1229', COL, FIG)
    d.out = '테스트 준비 끝 · 시험 목록-기본 디자인'
    d.chk = '휴대폰에 처음 상태인 테스트 링크와 사진 두 장, 메모가 있고, 시험 목록-기본이 변수 색만 쓰는가.'
    d.when = '12-29 08:00#8c'
    forms2.FORMS[('12-29', '08:00#8c')] = [forms2.F('첫 화면 디자인', ['만든 것', '다 됐나', '남은 것'], fixed=['색 변수 · 글자 스타일', 'card-class 네 가지 상태', '시험 목록-기본'], key='st1')]

    # 12/29 22:00: 바탕이 되는 시험 목록-기본이 아침에 생긴다
    s = find('2026-12-29', '22:00')
    rep(s, [('① wireframe 페이지', '① 아침에 시험 목록-기본을 못 끝냈으면 그것부터 끝낸다. 상태 화면은 이 화면의 부품을 그대로 쓴다. 끝났으면 wireframe 페이지'),
            ('12/25에 디자인한 시험 목록-기본', '오늘 아침에 디자인한 시험 목록-기본'),
            ('안내 문구는 body/medium, 공휴일 날짜는 text/danger/default', '안내 문구는 body/small과 text/default/subtle, 공휴일 날짜 글자는 background/danger/default와 같은 red/500을 가리키는 text/danger/default를 새로 만들어 쓴다')])

    # 12/30 10:10: 12/28에 부탁한 분께 화면을 보낸다
    q = find('2026-12-30', '10:10')
    q.title = 'U3 · U4 테스트 준비 · 리뷰어에게 화면 보내기'
    old = [x for x in q.steps[0].split('\n') if x.startswith('③')][0]
    rep(q, [(old, '③ 디자인 페이지에 ‘크리틱 요청’ Frame을 만들어 시험 목록-기본과 아래 문구를 넣고, 보기 권한 링크를 12/28에 부탁한 분께 보낸다(25분).')])
    q.steps = q.steps[:-1] + (
        '크리틱 요청 Frame에 붙여 넣을 문구\n“시험 답지 올리기 앱 · 크리틱 요청. 사용자: 수업 사이에 폰으로 답지를 올리는 학원 선생님. 과업: 오늘 답지를 안 올린 반을 찾아 사진을 올린다. 제약: 지금 쓰는 앱을 고친다. 2027년 1월 8일 출시. '
        '봐 주셨으면 하는 것: 1. 답지를 안 올린 반이 바로 눈에 들어오나요? 2. ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않나요? 3. 카드마다 무엇을 먼저 눌러야 할지 보이나요?”',
        q.steps[-1],
        'Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
            ['③', '보기 권한 링크 (5분)', '어디: Figma 화면 오른쪽 위 Share ¶ 링크를 열 수 있는 사람은 ‘링크가 있는 누구나’(Anyone with the link), 권한은 ‘보기’(can view)로 고른다 ¶ Copy link를 누른다 ¶ 로그아웃한 창(시크릿 창)에 붙여 넣어 화면이 열리면 성공']))
    q.out = 'U3 · U4 준비 끝 · 보낸 크리틱 링크'
    q.chk = '테스트 링크가 처음 상태이고 두 분의 시간을 확인했으며, 크리틱 링크가 시크릿 창에서도 열리는가.'


def week8d(weeks):
    # 12/28 밤 점검. 채팅과 teuim 저장소에 테스트 링크가 없고, 형진 님은 12/28에 와이어를 이어서 그렸다. 날짜 · 시간은 그대로.
    import forms2
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        for a_, c_ in pairs:
            assert any(a_ in x for x in b.steps), a_
            b.steps = tuple(x.replace(a_, c_) for x in b.steps)

    # 12/29 08:00: 링크가 없으면 요청부터 보내고, 만드는 동안 디자인한다
    d = find('2026-12-29', '08:00')
    rep(d, [('① 테스트 링크를 처음 상태로', '① 테스트 링크를 아직 안 받았으면 아래 요청문부터 보내고, 기다리는 동안 ③을 먼저 한다. 받았으면 링크를 처음 상태로'),
            ('③ 키트에 색을 넣고,', '③ 어젯밤 정한 색을 키트에 넣고(아직 못 정했으면 B로 시작한다. 변수 값만 바꾸면 화면 색이 한꺼번에 바뀐다),')])
    d.steps = d.steps[:2] + (
        '테스트 링크가 없을 때 보낼 요청문\n“지금 올라가 있는 실제 시험 앱(teuim 저장소 index.html)을 그대로 복사해서 선생님 테스트용 링크를 만들어 줘. 오늘 오후 1시 30분에 써야 해. 저장하는 곳(ROOM)만 exam-tracker-test로 바꾸고, 반과 시간표는 실제 앱 것을 한 번 복사해 넣어 줘. '
        '학생 이름과 전화번호는 넣지 말고 예시 이름으로 바꾸고, 문자 보내기는 막아 줘. 오른쪽 위 구석을 빠르게 3번 누르면 걸린 시간과 거친 화면 수가 보이고, 거기서 처음 상태로 되돌릴 수 있게 해 줘. 실제 앱 파일과 실제 기록은 건드리지 마. '
        '그리고 12/28 08:00 블록의 과업 3개로 선생님 앞에서 읽을 휴대폰 메모도 한 장 만들어 줘.”',) + d.steps[2:]

    t = find('2026-12-29', '13:30')
    t.note = '테스트 링크가 아직 안 됐으면 실제 앱으로 대신하지 않는다. 직원들이 보는 기록에 연습용 답지가 섞인다. 채팅에 알려 주면 날짜를 다시 잡는다. ' + t.note

    # 12/29 22:00: 형진 님 12/28 캡처 기준. 수업 없음 · 찾는 반 없음은 그려져 있고, 공휴일은 남은 와이어 8장에 있다
    s = find('2026-12-29', '22:00')
    s.title = '상태 화면 디자인 1 (수업 없음 · 찾는 반 없음 · 공휴일)'
    s.why = '목록이 비거나 쉬는 날일 때 선생님이 앱이 고장 난 줄 알지 않게 이유를 알려 준다. 기본 화면만 있는 포트폴리오보다 실제로 쓰이는 앱처럼 보인다.'
    s.steps = (
        '① 아침에 시험 목록-기본을 못 끝냈으면 오늘은 그것부터 끝낸다. 내일 10:10에 리뷰어에게 보낼 화면이다. 끝났으면 바로 ②로 간다.\n'
        '② 시험 목록-수업 없음과 시험 목록-찾는 반 없음을 디자인한다(30분).\n'
        '③ 시험 목록-공휴일을 디자인한다. 와이어를 아직 안 그렸으면 디자인한 시험 목록-기본을 복제해서 바로 만든다(30분).',
        '다 된 모습\n그림:state_list_1229',
        'Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
            ['②', '수업 없음 · 찾는 반 없음 (30분)', '어디: 디자인 페이지 ¶ 시험 목록-기본 이름 클릭 → Ctrl+D를 두 번 → 이름을 시험 목록-수업 없음, 시험 목록-찾는 반 없음으로 바꾼다 ¶ 두 화면에서 반 카드를 모두 선택해 Delete로 지운다 ¶ 카드가 있던 자리에 T로 ‘이 날은 수업이 없어요.’와 ‘찾는 반이 없어요.’를 쓴다 ¶ 글자 스타일은 body/small, 색은 text/default/subtle, 정렬은 가운데로 한다 ¶ 찾는 반 없음은 검색칸에 zz를 넣고 오른쪽에 지우기 아이콘을 둔다 ¶ 와이어와 문구가 같으면 성공'],
            ['③', '공휴일 (30분)', '어디: 디자인 페이지 ¶ 시험 목록-기본을 Ctrl+D로 복제 → 이름을 시험 목록-공휴일로 바꾼다 ¶ 변수 창 Semantic에 text/danger/default가 없으면 만들고 red/500을 연결한다 ¶ 요일과 날짜 글자 하나를 text/danger/default로 바꾼다 ¶ 검색칸 아래에 T로 ‘성탄절 · 학원 쉬는 날이라 매주 시험은 안 나와요.’를 쓰고 Shift+A로 감싼다 ¶ 감싼 상자 바탕은 background/danger/default에 투명도 10%, 글자는 text/default/default로 한다 ¶ 화면 전체를 선택했을 때 Selection colors에 변수 이름만 보이면 성공']))
    s.out = '시험 목록 상태 화면 3장'
    s.chk = '화면마다 왜 비어 있는지 한 문장으로 알려 주고, 색이 모두 변수로 연결돼 있는가.'
    s.no_out = True; s.when = '12-29 22:00#8d'
    forms2.FORMS[('12-29', '22:00#8d')] = [forms2.F('상태 화면', ['화면', '다 됐나', '남은 것'], fixed=['시험 목록-수업 없음', '시험 목록-찾는 반 없음', '시험 목록-공휴일'], key='st1')]

    # 12/30
    m = find('2026-12-30', '08:00')
    m.note = '어제 테스트를 못 했으면 이 블록은 테스트한 다음 날 하고, 오늘은 테스트 링크 확인과 시험 목록-기본 디자인을 먼저 끝낸다.'
    q = find('2026-12-30', '10:10')
    rep(q, [('보기 권한 링크를 12/28에 부탁한 분께 보낸다(25분).', '보기 권한 링크를 12/28에 부탁한 분께 보낸다. 화면이 덜 됐으면 언제 보낼지만 먼저 알린다(25분).')])

    # 12/30 22:00: 잰 값을 당근이 공개한 문서와 견준다(12/28 형진 님: 공신력 있는 근거)
    g = find('2026-12-30', '22:00')
    rep(g, [('세 장 넘게 같은 값이면 규칙으로 본다(30분).', '세 장 이상에서 같은 값이면 규칙으로 본다(30분).'),
            ('③ 찾은 규칙을 Figma ‘규칙’ Frame 한 장에 적는다(20분).', '③ 찾은 규칙을 Figma ‘규칙’ Frame 한 장에 적고, 좌우 여백은 당근이 공개한 디자인 시스템 SEED의 목록 문서(seed-design.io/components/list)와 견준다. 문서에는 16px로 나온다(20분).')])

    # 12/31: 재시험-추가는 날짜 칸이 이미 맨 위에 있다 → 예시를 실제 화면에 맞는 고칠 방법으로
    for t_, old, new in [('10:10', '날짜 칩을 맨 위로 올림', '날짜 칸 대신 다음 수업 날짜 버튼을 둠'), ('22:00', '재시험 날짜 칩을 맨 위로', '재시험 날짜를 다음 수업 버튼으로')]:
        b = find('2026-12-31', t_); hit = 0
        for f in forms2.FORMS[(b.when[:5], b.when[6:])]:
            ex = f.get('example') or []
            for n, v in enumerate(ex):
                if old in v: ex[n] = v.replace(old, new); hit += 1
        assert hit, t_


def week8e(weeks):
    # 12/29 밤 점검. teuim 저장소와 채팅에 테스트 링크가 없고, 형진 님은 12/29 19:40에 와이어를 마치고 디자인 색을 정하는 중이다. 날짜 · 시간은 그대로.
    import forms2
    def find(date, t):
        for b in _day(weeks, date).blocks:
            if b.t.startswith(t): return b
        raise KeyError((date, t))
    def rep(b, pairs):
        for a_, c_ in pairs:
            assert any(a_ in x for x in b.steps), a_
            b.steps = tuple(x.replace(a_, c_) for x in b.steps)

    # ── 12/30 08:00 ──
    _day(weeks, '2026-12-30').title = '첫 화면 디자인 · 선생님 테스트'
    m = find('2026-12-30', '08:00')
    m.title = '테스트 링크 준비 · 첫 화면 디자인'
    m.why = '오후 1시 30분에 쓸 테스트 링크를 먼저 챙기고, 남는 시간에 첫 화면을 디자인한다. 10:10에 리뷰어에게 보낼 화면이고, 사례 페이지에서 가장 먼저 보이는 화면이다.'
    m.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    m.steps = (
        '① 어제 선생님 테스트를 했으면 요청문 1을, 테스트 링크가 없어서 못 했으면 요청문 2를 채팅에 보낸다. 답을 기다리는 동안 ②를 시작한다(10분).\n'
        '② 디자인v1_Variables_이름표_1229.png를 보고 색 변수를 마저 만든 뒤, 반 카드에 색을 입힌다(60분).\n'
        '③ 시험 목록-기본 한 장을 디자인하고 배지 글자가 잘 읽히는지 확인한다(50분).',
        '요청문 1 · 어제 테스트를 했을 때\n“어제 선생님 테스트 기록이야: [12/29 13:30 기입표 내용 붙여 넣기]. U1~U5 결과표에서 U1, U2 줄을 채워 줘. 결과표가 없으면 과업 1 · 2 · 3마다 도움 없이 끝냈나, 걸린 시간, 화면 수, 헷갈린 점 칸으로 새로 만들어 줘. '
        '기록에 없는 칸은 ‘기록 없음’으로 두고 짐작해서 채우지 마.”',
        '요청문 2 · 테스트 링크가 없을 때\n“지금 올라가 있는 실제 시험 앱(teuim 저장소 index.html)을 그대로 복사해서 선생님 테스트용 링크를 만들어 줘. 오늘 오후 1시 30분에 써야 해. 저장하는 곳(ROOM)만 exam-tracker-test로 바꾸고, 반과 시간표는 실제 앱 것을 한 번 복사해 넣어 줘. '
        '학생 이름과 전화번호는 넣지 말고 예시 이름으로 바꾸고, 문자 보내기는 막아 줘. 오른쪽 위 구석을 빠르게 3번 누르면 걸린 시간과 거친 화면 수가 보이고, 거기서 처음 상태로 되돌릴 수 있게 해 줘. 실제 앱 파일과 실제 기록은 건드리지 마. '
        '선생님 앞에서 읽을 휴대폰 메모도 한 장 만들어 줘. 과업은 세 개야. 1 답지가 안 올라간 반을 찾아서 답지 올리기, 2 방금 올린 시험에 사진 한 장 더 넣기, 3 그 반 학생 한 명의 재시험을 다음 수업 날로 넣기.”',
        '다 된 모습\n그림:design_card_1230\n그림:design_list_1230',
        'Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'],
            ['②-1', '남은 색 변수 (25분)', '어디: 변수 창 › 화면 맨 왼쪽 막대의 Variables ¶ 어젯밤 만든 것은 그대로 두고 이름표에서 빠진 것만 만든다 ¶ Primitives에 색 값을 넣는다. 예: green/700 → 3F735C ¶ Semantic은 값 칸에서 마우스 오른쪽 버튼 → Create alias → Primitives 색을 고른다. 예: bg/brand/default → green/700 ¶ Semantic 값 칸마다 Primitives 이름이 보이면 성공'],
            ['②-2', '반 카드 색 (35분)', '어디: component 페이지 ¶ card-class 세트(보라 점선 테두리) 이름 클릭 → Ctrl+D → 복제본을 Ctrl+X → design 페이지에 Ctrl+V. 원본을 바꾸면 와이어 색도 같이 바뀐다 ¶ 복제본에서 회색 카드 바탕은 bg/surface/default로, 흰 시험 칸은 bg/surface/subtle로 바꾼다 ¶ 왼쪽 띠는 status마다 border/status/success · danger · retest · none을 고른다 ¶ 카드 Corner radius 칸은 16, 시험 칸과 버튼은 12 ¶ 반 이름 옆에 T로 ‘안 올림’을 쓰고 Shift+A로 감싼다. 바탕은 bg/status/danger-weak, 글자는 text/status/danger ¶ 올림과 재시험 배지도 같은 방법으로 만든다 ¶ 네 가지 status가 띠와 글자로 구분되면 성공'],
            ['③-1', '시험 목록-기본 (40분)', '어디: wireframe 페이지 ¶ 시험 목록-기본 이름 클릭 → Ctrl+C → design 페이지에 Ctrl+V. 이름은 그대로 둔다 ¶ 화면 바탕을 bg/page/default로 바꾼다 ¶ 반 카드 선택 → 오른쪽 맨 위 Instance 이름 ▾ → design 페이지로 옮긴 card-class를 고른다 ¶ 카드 하나는 status를 danger로 바꾼다. 와이어에는 안 올린 반이 없는데, 이 앱에서 가장 먼저 보여야 할 카드다 ¶ 재시험 카드의 날짜 12/32(금)를 실제 있는 날짜로 고친다 ¶ 오늘 버튼과 고른 날짜는 bg/brand/default, 검색칸은 bg/surface/default ¶ 화면 전체를 선택했을 때 Selection colors에 변수 이름만 보이면 성공'],
            ['③-2', '배지 글자 확인 (10분)', '어디: design 페이지 ¶ 배지 글자 선택 → Fill 색 칸 클릭 → 색 창의 Check color contrast 버튼 ¶ 4.5:1이 안 되면 그 글자만 더 진한 색으로 바꾼다. 이름표 색은 올림 2.7, 안 올림 3.4, 재시험 2.3이라 세 개 다 모자란다 ¶ Primitives에 green/800(1E7A44) · red/700(C62F34) · orange/700(A85408)을 만들고 text/status/success · danger · retest가 이것을 가리키게 한다. 띠 색은 그대로 둔다 ¶ 세 배지 모두 4.5:1이 넘으면 성공']))
    m.out = '테스트 링크(또는 U1 · U2 결과표) · 시험 목록-기본 디자인'
    m.chk = '오후에 쓸 테스트 링크가 있거나 요청을 보냈고, 시험 목록-기본에서 안 올린 반이 띠와 글자로 바로 보이는가.'
    m.note = '어제 막힌 장면은 오늘 캡처하지 않는다. 12/31 08:00에 한꺼번에 모은다.'
    m.early = ''
    m.when = '12-30 08:00#8e'
    forms2.FORMS[('12-30', '08:00#8e')] = [
        forms2.F('첫 화면 디자인', ['만든 것', '다 됐나', '남은 것'], fixed=['색 변수', 'card-class 네 가지 상태', '시험 목록-기본', '배지 글자 대비'], key='st1'),
        forms2.F('디자인하며 바꾼 것', ['와이어', '디자인', '왜'], ['회색 카드', '흰 카드에 연회색 바탕', '빨강 · 초록 띠가 더 잘 보여서'], n=3, key='st2')]

    # ── 12/30 10:10 ──
    q = find('2026-12-30', '10:10')
    q.title = '선생님 테스트 준비 · 리뷰어에게 화면 보내기'
    q.why = '선생님 폰에서 끊기지 않게 링크를 미리 눌러 보고, 다른 디자이너가 볼 화면을 보낸다. 답을 받는 데 며칠 걸리니 오늘 보내야 출시 전에 고칠 수 있다.'
    q.steps = (
        '① 내 폰에서 테스트 링크로 과업 3개를 눌러 본 뒤 처음 상태로 되돌린다. 휴대폰 메모를 소리 내어 읽고, 어제 선생님이 되물은 낱말이 있으면 그 낱말만 바꾼다(15분).\n'
        '② 연습용 답지 사진 두 장을 카톡에 준비하고, 선생님 두 분께 확인 메시지를 보낸다(10분).\n'
        '③ design 페이지에 ‘크리틱 요청’ Frame을 만들어 시험 목록-기본과 아래 문구를 넣고, 보기 권한 링크를 리뷰어에게 보낸다. 화면이 덜 됐으면 부탁만 먼저 하고 링크는 다 되는 대로 보낸다(25분).',
        '선생님께 보낼 확인 메시지\n“선생님, 오늘 1시 30분쯤 시험 앱 10분만 부탁드려요. 폰만 들고 오시면 돼요!”',
        '리뷰어에게 보낼 메시지 (○○만 채우기, 12/28에 이미 부탁했으면 링크만)\n“안녕하세요, UI/UX 디자이너로 이직을 준비하는 ○○입니다. 학원 선생님이 수업 사이에 폰으로 시험 답지를 올리는 앱을 고치고 있어요. 첫 화면 디자인을 15분 정도 봐 주실 수 있을까요? '
        '봐 주셨으면 하는 점은 링크 안에 세 줄로 적어 두었어요. 1월 1일까지 알려 주시면 1월 8일 출시 전에 고칠 수 있어요.”',
        [x for x in q.steps if x.startswith('크리틱 요청 Frame')][0],
        '다 된 모습\n그림:ready_1230b',
        q.steps[-1])
    q.out = '점검한 테스트 링크 · 보낸 크리틱 링크'
    q.chk = '테스트 링크가 처음 상태이고 두 분의 시간을 확인했으며, 크리틱 링크가 시크릿 창에서도 열리는가.'
    q.note = '어제 테스트를 했으면 링크 화면은 고치지 않는다. 다섯 분이 같은 화면을 써야 결과를 합칠 수 있다. 버튼이 안 눌리는 고장만 고친다.'

    # ── 12/30 13:30 ──
    t = find('2026-12-30', '13:30')
    t.title = '근무 중 · 선생님 테스트 두 분 (한 분 10분)'
    t.why = '선생님이 혼자서 답지를 올릴 수 있는지, 막힌다면 어느 화면인지 본다. 여러 분이 같은 곳에서 막히면 개인 차이가 아니라 화면 문제라고 말할 수 있다.'
    rep(t, [('U4를 시작하기 전에', '두 번째 분이 시작하기 전에'),
            ('“어제 다른 선생님도 여기서 막히셨어요” 같은 말은', '“다른 선생님도 여기서 막히셨어요” 같은 말은')])
    t.note = '어제 테스트를 못 했으면 오늘 두 분이 첫 번째, 두 번째다. 기입표의 U3 · U4 줄에 그대로 적어도 된다. 테스트 링크가 아직 없으면 실제 앱으로 대신하지 않는다. 직원들이 보는 기록에 연습용 답지가 섞인다. 채팅에 알려 주면 날짜를 다시 잡는다.'

    # ── 12/31: 두 분이 했든 네 분이 했든 맞게 ──
    s = find('2026-12-31', '08:00')
    s.title = '테스트 결과 정리 · 막힌 장면 모으기'
    s.why = '지금까지 하신 분들의 결과를 한 표에 모으면 여러 분이 같이 막힌 곳이 보인다. 09:00에 이 표로 문제 목록을 만들고, 막힌 장면은 사례 페이지에서 고친 이유가 된다.'
    s.steps = (
        '① 아래 요청문에 어제 13:30 기입표 내용을 붙여 보낸다(5분).\n'
        '② 결과표를 내 기록과 견줘 보고, ‘어려워하셨다’처럼 짐작한 말은 ‘날짜 칸을 두 번 눌렀다’처럼 본 것으로 고친다(15분).\n'
        '③ 막힌 장면을 테스트 링크에서 다시 열어 캡처하고, Figma design 페이지의 테스트 결과 섹션에 모은다. 도움이 필요했던 장면부터 넷까지만 하고, 같은 곳에서 막혔으면 한 장에 ‘U3도 같은 곳’이라고 적는다(40분).',
        '그대로 붙여 넣을 요청문\n“어제 선생님 테스트 기록이야: [12/30 13:30 기입표 내용 붙여 넣기]. U1~U5 결과표에 이어서 채워 줘. 결과표가 없으면 과업 1 · 2 · 3마다 도움 없이 끝냈나, 걸린 시간, 화면 수, 헷갈린 점 칸으로 새로 만들어 줘. '
        '기록에 없는 칸은 ‘기록 없음’으로 둬. 그리고 과업마다 지금까지 하신 분 중 몇 분이 도움 없이 끝냈는지 세어 줘. 사람이 적으니 퍼센트는 쓰지 말고 ‘4명 중 3명’처럼 써 줘.”',
        '다 된 모습\n그림:sum_1231\n그림:scene_1231',
        'Figma 조작 (따라 하기)\n' + T(['순서', '만드는 것', '하는 일 (시간)'], *_WEEK8E_BOARD))
    s.out = '지금까지 하신 분이 모두 채워진 결과표 · 막힌 장면 그림'
    s.chk = '과업마다 ‘몇 명 중 몇 명’이 적혀 있고, 도움이 필요했던 장면이 그림으로 남았는가.'
    s.note = '어제도 테스트를 못 했으면 이 블록과 09:00 · 10:10은 테스트한 다음 날로 미루고, 오늘 오전에는 design 페이지의 시험 목록-기본을 마무리한 뒤 시험 추가-기본을 디자인한다. 그날 채팅에 알려 주면 날짜를 다시 잡는다.'
    s.when = '12-31 08:00#8e'
    forms2.FORMS[('12-31', '08:00#8e')] = [
        forms2.F('과업별 결과', ['과업', '도움 없이 끝낸 분', '가장 많이 막힌 곳'], fixed=['1 시험 추가', '2 시험 수정', '3 재시험 추가'], key='st1'),
        forms2.F('결과표에서 고친 것', ['AI가 적은 것', '내가 본 것'], ['U1이 날짜를 어려워함', '날짜 칸을 두 번 누르고 “다음 수업이 언제더라?”라고 함'], n=3, key='st2')]

    u = find('2026-12-31', '13:30')
    u.title = '근무 중 · 선생님 테스트 마지막 분 (10분)'
    u.why = '오늘로 테스트를 마친다. 12/28에 L 선생님을 정해 두었다면 답지를 올리는 분이 아니라 채점하는 분이라 다른 곳에서 막힐 수 있고, 그 차이도 결과로 남긴다.'
    u.note = '이 기록은 1/1 08:00 앞 20분에 결과표와 문제 목록에 더한다. 12/29를 건너뛰었으면 모두 세 분이다. 사례 페이지에도 실제로 하신 분 수를 그대로 쓴다.'


_WEEK8E_BOARD = (
    ['①', '테스트 결과 섹션 (5분)', '어디: Figma › Case01_시험앱 › design 페이지 빈 곳 ¶ Shift+S → 넓게 드래그 → 섹션 이름을 테스트 결과로 바꾼다'],
    ['②', '막힌 장면 (한 장면 8분)', '어디: 캔버스 ¶ 캡처 파일을 섹션 안으로 끌어 놓는다 ¶ Shift+L → 막힌 자리를 가리키는 화살표를 그린다 ¶ T → 캡처 아래에 누가 어디서 막혔는지 한 줄, 하신 말 한 줄을 적는다 ¶ 캡처와 글자를 같이 선택 → Ctrl+Alt+G → Frame 이름 U1-과업3 ¶ 그림처럼 한 장면이 한 묶음으로 보이면 성공'])


def week8f(weeks):
    # 12/30 00:12 형진 님 승인(CASE01/출시까지_일정_한눈에_1230.png). A·B 테스트(12/18) · 사용 확인 테스트 · 파일럿은 이미 했다.
    # 디자인은 12/29 밤 변수부터 시작. 이름은 11/23 확정판 + 디자인v1_Variables_이름표_확정판기준_1229.png만 쓴다.
    # 그림에 빠졌던 기존 블록(답지 받는 화면 · 중간 점검 · 전체 다듬기 · 320~1280 · 기록 정리 검토 · 검증표 작성 · 수정안 빠른 실행 · 레퍼런스 비교 · 규칙 찾기 5)은 빼지 않고 자리를 다시 잡았다.
    D = lambda d: _day(weeks, d)
    pool = {}
    for d in ('2026-12-30', '2026-12-31', '2027-01-01', '2027-01-02', '2027-01-03', '2027-01-04',
              '2027-01-05', '2027-01-06', '2027-01-07', '2027-01-08', '2027-01-09'):
        for b in D(d).blocks:
            if not getattr(b, 'when', ''): b.when = f'{d[5:]} {b.t[:5]}'
            pool[(d, b.t[:5])] = b
    def take(d, t, nt, title=None):
        b = pool.pop((d, t)); b.t = nt
        if title: b.title = title
        return b
    def new(t, title, steps, out, chk, why, date, place, bid):
        b = _new(t, '제작', title, [], steps, out, chk, why, date)
        b.purpose_label = '목적'; b.place = place; b.no_out = True; b.guide = ''; b.bid = bid
        return b
    NM = '이름은 11/23 확정판과 디자인v1_Variables_이름표_확정판기준_1229.png에 있는 것만 쓴다. 표에 없는 이름이 필요하면 만들기 전에 채팅에 묻는다.'
    PD = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    VT = '디자인v1_Variables_이름표_확정판기준_1229.png'

    # ── 12/30 ──
    v1 = new('08:00-10:00', '변수: 색 (Primitives · Semantic)', (
        f'① 변수 창(맨 왼쪽 막대의 Variables)에서 컬렉션이 Primitives · Semantic · Size 셋인지 본다. 어제 만든 이름 중 {VT} 5번 표의 ‘어제’ 칸 이름(bg/ · gray/0 · weak · radius/sm 등)이 있으면 지우지 말고 이름만 바꾼다(20분).\n'
        '② Primitives에 색 18개를 넣는다. 예: green/700 → 3F735C, white → FFFFFF(40분).\n'
        '③ Semantic 26개를 만들고 값 칸에서 마우스 오른쪽 → Create alias로 Primitives를 고른다. 예: background/brand/default → green/700(60분).',
        '다 된 모습\n그림:vars_color_8f'),
        '확정판 이름의 Primitives 18개 · Semantic 26개', 'Semantic 값 칸마다 Primitives 이름이 보이고, 표에 없는 이름이 하나도 없는가.',
        '색을 변수로 먼저 만들어 두면 화면 수십 장의 색을 한 곳에서 바꿀 수 있다. 개발 전달 때도 이 이름이 그대로 코드 이름이 된다.', '2026-12-30', PD, 'w09f1')
    v1.note = NM
    v2 = new('10:10-11:00', '변수: Size · 글자 스타일', (
        '① Size 컬렉션에 space · radius · border-width · icon-size 12개를 넣는다. 숫자 이름은 값 ÷ 4 × 100(space/400 = 16)(25분).\n'
        '② 글자 크기는 변수로 만들지 않는다. 글자 스타일 8개를 만든다. 오른쪽 Typography 옆 점 4개 → + → 이름 heading/medium처럼(25분).',
        '다 된 모습\n그림:vars_size_8f'),
        'Size 12개 · 글자 스타일 8개', 'Size 이름이 모두 100 단위이고, 글자 스타일이 역할/크기 이름인가.',
        '간격과 글자도 규칙으로 정해 두면 화면마다 숫자를 따로 고르지 않아도 되고, 화면끼리 들쭉날쭉하지 않다.', '2026-12-30', PD, 'w09f2')
    v2.note = NM
    k1 = new('22:00-23:00', '키트 1: button · chip · search-field에 변수 입히기', (
        '① component 페이지를 Ctrl+Alt+S로 ‘변수 전’ 버전 저장한다(2분).\n'
        '② button · chip · search-field 원본(◆)의 바탕 · 글자 · 모서리를 표의 변수로 바꾼다. 새 부품은 만들지 않는다(45분).\n'
        '③ wireframe 페이지의 Instance도 같이 바뀌었는지 한 장만 열어 본다(10분).',
        '다 된 모습\n그림:kit1_8f'),
        '변수가 연결된 button · chip · search-field', '세 부품을 선택했을 때 Selection colors에 hex 값이 하나도 없는가.',
        '부품 원본에 변수를 입혀 두면 내일부터 화면 디자인은 부품을 바꾸지 않고 복제만 하면 된다.', '2026-12-30', PD, 'w09f3')
    k1.note = NM
    D('2026-12-30').blocks = [v1, v2, k1]
    D('2026-12-30').title = '디자인 시작: 변수 · 키트'

    # ── 12/31 ──
    k2 = new('08:00-10:00', '키트 2: card-class 4상태 · text-field · dialog · toast', (
        '① card-class 세트에서 status 네 가지(success · danger · retest · none)의 띠를 border/success · danger · warning · neutral/default로, 굵기를 border-width/strong으로 바꾼다(50분).\n'
        '② 카드 안 배지 · 시험 칸 · 버튼을 그림 표대로 바꾼다. 배지 글자는 text/success · danger · warning/default(대비 4.5 넘는 진한 색)(40분).\n'
        '③ text-field · dialog · toast에도 표의 변수를 입힌다(30분).',
        '다 된 모습\n그림:kit2_8f'),
        '변수가 연결된 card-class · text-field · dialog · toast', '네 가지 status가 띠와 배지 글자로 구분되고, Selection colors에 hex가 없는가.',
        '반 카드는 첫 화면의 거의 전부라, 카드가 끝나면 화면 디자인 속도가 붙는다.', '2026-12-31', PD, 'w09f4')
    k2.note = NM
    fs = new('10:10-11:00', '첫 화면 디자인 (시험 목록-기본)', (
        '① wireframe 페이지의 시험 목록-기본을 design 페이지로 복제한다. Frame 이름은 그대로 둔다(5분).\n'
        '② 화면 바탕을 background/default/default로, 카드는 키트의 card-class로 바꾼다. 하나는 status=danger로 둔다(35분).\n'
        '③ 화면 전체를 선택해 Selection colors에 변수 이름만 보이는지 본다(10분).',
        '다 된 모습\n그림:first_8f'),
        'design 페이지의 시험 목록-기본', '안 올린 반이 띠와 배지로 한눈에 보이고, hex가 남지 않았는가.',
        '사례 페이지에서 가장 먼저 보이는 화면이다. 1/1에 리뷰어에게 보낼 화면이기도 하다.', '2026-12-31', PD, 'w09f5')
    r3 = take('2026-12-30', '22:00', '22:00-23:00')
    D('2026-12-31').blocks = [k2, fs, r3]
    D('2026-12-31').title = '키트 · 첫 화면'

    # ── 1/1 ──
    c1 = new('08:00-10:00', '시험 추가-기본 · 시험 수정-기본 디자인', (
        '① 두 Frame을 design 페이지로 복제한다. 이름은 그대로(5분).\n'
        '② 입력칸은 text-field, 날짜 · 교재 고르기는 chip, 아래 버튼은 button으로 바꾼다(90분).\n'
        '③ 사진 추가 칸 · 번호 배지도 변수로 바꾸고 hex가 남았는지 본다(25분).',
        '다 된 모습\n그림:core_8f'),
        '시험 추가-기본 · 시험 수정-기본 디자인', '두 장이 키트 부품 · 변수만 쓰는가.',
        '선생님이 가장 많이 쓰는 화면이다. 1/4 테스트 과업 1 · 2가 이 두 장에서 일어난다.', '2027-01-01', PD, 'w09f6')
    c2 = new('10:10-11:00', '재시험-추가 · 재시험-수정 디자인', (
        '① 두 Frame을 design 페이지로 복제한다(5분).\n'
        '② 학생 이름 칩 · 날짜 칸 · 버튼을 키트 부품으로 바꾼다. 재시험 표시는 warning 색만 쓴다(45분).',
        '다 된 모습\n그림:core_8f'),
        '재시험-추가 · 재시험-수정 디자인', '두 장이 키트 부품 · 변수만 쓰는가.',
        '1/4 테스트 과업 3(재시험 넣기)에 쓰는 화면이다.', '2027-01-01', PD, 'w09f7')
    wk = new('13:00-15:00', '매주 시험 화면 5장 디자인', (
        '① 시험 추가-매주 시험 · 매주 고름 · 시험 수정-매주 · 쉬기 · 미룸을 design 페이지로 복제한다(10분).\n'
        '② 앞에서 디자인한 시험 추가 · 수정 화면과 같은 부품으로 바꾸고, 바뀌는 곳(칩 · 미루기 · 쉬기 버튼)만 손본다(100분).\n'
        '③ 미루기 · 쉬기 버튼을 Navigate to로 잇는다(10분).',
        '다 된 모습\n그림:weekly_8f'),
        '매주 시험 화면 5장 디자인', '다섯 장이 시험 추가 · 수정 화면과 같은 부품이고, 버튼이 눌러서 넘어가는가.',
        '고정 시험이 있는 반은 매주 이 화면을 본다. 와이어만 있고 디자인이 없으면 사례 페이지의 흐름이 끊긴다.', '2027-01-01', PD, 'w09f8')
    cls = take('2027-01-09', '18:40', '15:10-16:40')
    D('2027-01-09').blocks.remove(cls)
    cls.note = ((getattr(cls, 'note', '') or '') + ' 1/9에서 1/1로 당겼다(12/30 형진 님 승인). 고정 시험은 반마다 하나(섹션 하나 · 제목 옆 수정)로 그린다.').strip()
    rv = new('16:50-17:40', '리뷰어에게 화면 보내기', (
        '① design 페이지에 ‘크리틱 요청’ Frame을 만들고 시험 목록-기본 · 시험 추가-기본을 넣는다(15분).\n'
        '② 봐 줬으면 하는 점 세 줄을 쓴다: 안 올린 반이 바로 보이나 · 시험 추가와 톱니가 헷갈리지 않나 · 무엇을 먼저 누를지 보이나(15분).\n'
        '③ 보기 권한 링크를 리뷰어에게 보낸다. 12/28에 부탁했으면 링크만 보낸다(10분).',
        '다 된 모습\n그림:ready_1230b'),
        '보낸 크리틱 링크', '링크가 시크릿 창에서도 열리는가.',
        '다른 디자이너 눈으로 보면 내가 놓친 점이 나온다. 1/2 저녁에 받은 의견을 반영한다.', '2027-01-01', PD, 'w09f9')
    ans = take('2027-01-01', '15:10', '17:50-18:40')
    r4 = take('2027-01-01', '22:00', '22:00-23:00')
    D('2027-01-01').blocks = [c1, c2, wk, cls, rv, ans, r4]
    D('2027-01-01').title = '핵심 화면 · 매주 시험 · 반 설정 디자인'

    # ── 1/2 ──
    st = take('2027-01-06', '08:00', '09:00-11:00', '상태 · 예외 화면 디자인')
    st.note = ((getattr(st, 'note', '') or '') + ' 1/6에서 1/2로 당겼다. 디자인을 1/3까지 끝내고 1/4에 테스트한다(12/30 형진 님 승인).').strip()
    er = take('2027-01-02', '09:00', '13:00-14:00', '오류 · 빈 상태 화면과 문구')
    er.note = ((getattr(er, 'note', '') or '') + ' 저장 실패 · 연결 실패 · 시험 추가-실패는 12/28에 정한 문구(“~하지 못했어요. / 인터넷 연결을 확인하고 ~해 주세요.”)와 빨간 상자 하나로 그린다.').strip()
    pc = take('2027-01-01', '13:00', '14:10-16:10')
    a11 = take('2027-01-01', '16:10', '16:20-17:50')
    cr = take('2027-01-01', '10:10', '18:00-18:50')
    hc = take('2027-01-01', '17:50', '19:00-19:50')
    wr = take('2027-01-02', '18:30', '20:00-20:50')
    D('2027-01-02').blocks = [st, er, pc, a11, cr, hc, wr]
    D('2027-01-02').title = '상태 · 오류 · PC 화면 → 디자인 끝'

    # ── 1/3 ──
    pol = take('2027-01-02', '17:20', '09:00-10:00')
    rsp = take('2027-01-03', '15:50', '10:10-11:00')
    pro = take('2027-01-03', '16:50', '13:00-15:00')
    ln = new('15:10-16:00', '테스트 링크에 디자인 넣기', (
        '① 아래 요청문을 채팅에 보낸다(5분).\n'
        '② 받은 링크를 내 폰에서 열어 과업 3개를 끝까지 눌러 보고, Figma와 다른 곳을 적어 다시 요청한다(45분).',
        '그대로 붙여 넣을 요청문\n“teuim 실제 앱(index.html)을 복사해서 디자인 테스트용 링크를 만들어 줘. Figma design 페이지 화면 캡처를 붙일게. 색 · 글자 · 간격만 캡처대로 바꾸고 기능은 그대로 둬. '
        '저장하는 곳(ROOM)은 exam-tracker-test로 바꾸고, 학생 이름은 예시 이름으로, 문자 보내기는 막아 줘. 실제 앱 파일과 실제 기록은 건드리지 마.”',
        '다 된 모습\n그림:test_ready_link_done'),
        '디자인이 들어간 테스트 링크', '내 폰에서 과업 3개가 끝까지 되고, 화면이 Figma 디자인과 같은가.',
        '선생님은 Figma가 아니라 폰 링크로 테스트한다. 실제 앱에 바로 넣으면 직원들 기록에 연습 답지가 섞인다.', '2027-01-03', PD, 'w09f10')
    prep = take('2027-01-03', '09:00', '16:10-17:00', '디자인 테스트 준비')
    prep.steps = (
        '① E · A 선생님께 1/4 13:30에 10분씩 부탁한다(5분).\n'
        '② 과업 3개를 휴대폰 메모에 적는다. 1 답지가 안 올라간 반 찾아서 올리기 · 2 방금 올린 시험에 사진 한 장 더 넣기 · 3 학생 한 명 재시험을 다음 수업 날로 넣기(15분).\n'
        '③ 시트 인터뷰 기록 탭 42행 아래 빈 줄에 기록 칸(과업 · 도움 없이 · 걸린 시간 · 헷갈린 곳 · 한 말)을 만든다. 새 탭은 만들지 않는다(20분).',
        '다 된 모습\n그림:test_8f')
    prep.out = '부탁한 시간 · 과업 메모 · 기록 칸'; prep.chk = '두 분 시간이 정해졌고, 기록 칸이 인터뷰 기록 탭에 있는가.'
    prep.why = '와이어 단계 테스트는 이미 했다(12/18 A·B, 이후 사용 확인). 이번에는 디자인이 들어간 화면에서 같은 일이 막히지 않는지만 본다.'
    tear = take('2027-01-03', '15:10', '17:10-17:40')
    bv = take('2027-01-03', '13:00', '17:50-18:50')
    w7 = take('2027-01-03', '19:00', '19:00-19:50', '주간 기록 (7 · 8주차)')
    w7.note = ((getattr(w7, 'note', '') or '') + ' 1/3 14:10 주간 기록(8주차) 몫도 여기서 같이 적는다. 주차마다 세 줄이면 된다.').strip()
    rec = take('2027-01-02', '19:30', '20:00-21:00')
    D('2027-01-03').blocks = [pol, rsp, pro, ln, prep, tear, bv, w7, rec]
    D('2027-01-03').title = '프로토타입 · 테스트 링크 · 준비'

    # ── 1/4 ──
    spec = take('2027-01-04', '08:00', '08:00-10:00')
    vt = take('2027-01-04', '10:10', '10:10-11:00')
    dt_ = take('2027-01-04', '13:30', '13:30-13:55', '근무 중 · 디자인 테스트 (E · A 선생님, 한 분 10분)')
    dt_.steps = (
        '① 화면 설명 없이 메모의 과업 1 · 2 · 3을 그대로 읽는다.\n'
        '② 보는 동안 돕지 않고, 멈춘 곳과 한 말만 적는다. 막혀서 2분이 지나면 도와드리고 ‘도움 받음’으로 적는다.\n'
        '③ 끝나면 “어디가 제일 헷갈리셨어요?” 한 가지만 묻는다.',
        '다 된 모습\n그림:test_8f')
    dt_.out = '디자인 테스트 기록'; dt_.chk = '과업마다 도움 없이 끝냈는지, 멈춘 곳과 한 말이 적혀 있는가.'
    dt_.why = '디자인을 입힌 뒤에도 와이어 때처럼 혼자 끝낼 수 있는지 본다. 이 결과로 1/5 · 1/6에 고칠 것을 정한다.'
    dt_.note = '이번 테스트는 이것 한 번이다. 와이어 테스트(12/18 A·B, 이후 사용 확인)와 파일럿은 이미 했다.'
    res = new('22:00-23:00', '테스트 결과 정리 · 문제 목록 · 심각도', (
        '① 오늘 기록을 아래 요청문과 함께 보낸다(5분).\n'
        '② 받은 표에서 짐작한 말을 본 것으로 고친다(15분).\n'
        '③ 문제마다 심각도 4(혼자 못 끝냄) · 3(오래 멈춤) · 2(헷갈렸지만 끝냄) · 1(보기만 아쉬움)을 매긴다(40분).',
        '그대로 붙여 넣을 요청문\n“오늘 디자인 테스트 기록이야: [기입표 붙여 넣기]. 과업별로 도움 없이 끝낸 분, 멈춘 곳, 한 말을 표로 만들고, 문제 목록을 뽑아 줘. 기록에 없는 건 ‘기록 없음’으로 두고 짐작해서 채우지 마. 두 분뿐이니 퍼센트는 쓰지 마.”',
        '다 된 모습\n그림:problem_1231'),
        '결과표 · 심각도를 매긴 문제 목록', '문제마다 본 근거와 심각도가 있는가.',
        '무엇부터 고칠지 정해야 출시 전 사흘을 아낄 수 있다.', '2027-01-04', PD, 'w10f1')
    D('2027-01-04').blocks = [spec, vt, dt_, res]
    D('2027-01-04').title = '명세 · 디자인 테스트'

    # ── 1/5 ──
    fx = take('2027-01-01', '08:00', '08:00-10:00', '고칠 방법 정하고 심각도 4 · 3 고치기')
    fx.note = ((getattr(fx, 'note', '') or '') + ' 1/4 디자인 테스트 결과로 고친다. 고칠 방법은 문제마다 한 줄(무엇을 어떻게)로 먼저 적는다.').strip()
    sc = take('2026-12-31', '22:00', '10:10-11:00', '실제 앱에 넣을 것 정하기 · 반영 요청 (핵심 · 예외 화면)')
    sc.note = ((getattr(sc, 'note', '') or '') + ' 핵심 화면 반영과 예외 상태 반영을 한 번에 요청한다. 반영 전 데이터 내보내기(백업) → 복사본에서 확인 → 실제 앱 순서. 구현은 AI, 동작 · 조건은 직접 정한다.').strip()
    qk = take('2027-01-07', '22:00', '22:00-23:00')
    D('2027-01-05').blocks = [fx, sc, qk]
    D('2027-01-05').title = '고치기 · 실제 앱 반영 요청'

    # ── 1/6 ──
    chk1 = take('2027-01-05', '10:10', '08:00-10:00', '반영본 확인 (검증표 1차 · 모든 경로 실행)')
    chk1.note = ((getattr(chk1, 'note', '') or '') + ' 1/2 수정본 자체 점검(모든 경로 처음부터 끝까지)도 여기서 같이 한다.').strip()
    s2 = take('2027-01-02', '13:00', '10:10-11:00')
    pb = take('2027-01-05', '22:00', '22:00-23:00')
    D('2027-01-06').blocks = [chk1, s2, pb]
    D('2027-01-06').title = '반영본 확인 · 심각도 2'

    # ── 1/7 ──
    fin = take('2027-01-07', '10:10', '08:00-09:00')
    fin.note = ((getattr(fin, 'note', '') or '') + ' 검증표 2차 줄도 여기서 같이 확인한다.').strip()
    guide = take('2027-01-08', '08:00', '09:00-10:00')
    last = take('2027-01-08', '09:00', '10:10-11:00')
    r6 = take('2027-01-06', '22:00', '22:00-23:00')
    D('2027-01-07').blocks = [fin, guide, last, r6]
    D('2027-01-07').title = '검증표 최종 · 직원 안내 · 마지막 확인'

    # ── 1/8 ──
    rel = take('2027-01-08', '10:10', '08:00-09:00', '출시 · 측정 시작')
    hot = new('09:00-10:00', '출시 직후 남은 수정', (
        '① 출근 전 직원 단톡이나 채팅에 들어온 말을 모은다(10분).\n'
        '② 기록이 안 남거나 올리기가 안 되는 문제만 오늘 고치고, 나머지는 문제 목록 맨 아래에 적는다(50분).',
        '다 된 모습\n그림:fixplan_1231'),
        '오늘 고친 것 · 미룬 것 목록', '기록 · 올리기를 막는 문제가 남지 않았는가.',
        '첫날 막히면 선생님들이 다시 중심업무에만 적게 된다. 막는 문제만 바로 고친다.', '2027-01-08', '포트폴리오 › 사례 페이지 › 12 출시 · 결과', 'w10f2')
    obs = take('2027-01-08', '13:30', '13:30-13:50', '근무 중 · 출시 첫날 쓰는 모습 보기')
    obs.note = ((getattr(obs, 'note', '') or '') + ' 테스트가 아니라 실제로 쓰는 모습을 보는 시간이다. 과업을 시키지 않고 올리는 모습만 본다.').strip()
    r7 = take('2027-01-08', '22:00', '22:00-23:00')
    D('2027-01-08').blocks = [rel, hot, obs, r7]
    D('2027-01-08').title = '출시'

    # ── 그림에 빠졌던 블록 ──
    ref = take('2027-01-02', '15:10', '18:40-20:40')
    ref.note = ((getattr(ref, 'note', '') or '') + ' 출시 전 사흘을 테스트 · 반영에 쓰려고 1/9로 옮겼다. 고친 것은 1/9 Figma 맞춤에 같이 반영한다.').strip()
    D('2027-01-09').blocks.append(ref)
    r5 = take('2027-01-04', '22:00', '19:00-20:00')
    D('2027-01-10').blocks.append(r5)

    # 일부러 뺀 것(이미 했거나 하나로 합침)
    gone = {('2026-12-30', '08:00'), ('2026-12-30', '10:10'), ('2026-12-30', '13:30'), ('2026-12-31', '08:00'), ('2026-12-31', '09:00'),
            ('2026-12-31', '10:10'), ('2026-12-31', '13:30'), ('2027-01-02', '14:10'), ('2027-01-03', '14:10'),
            ('2027-01-05', '08:00'), ('2027-01-06', '10:10'), ('2027-01-07', '08:00')}
    left = {k for k in pool if k[0] != '2027-01-09'}
    assert left == gone, sorted(left ^ gone)
    for d_ in ('2027-01-09', '2027-01-10'):
        D(d_).blocks.sort(key=lambda b: b.t)


def week8g(weeks):
    import forms2
    # 12/30 밤 점검: 형진 님이 12/30 18:29에 올린 Figma 파일(Case01_시험앱-design)을 읽어 12/31 · 1/1 블록을 실제 페이지 · Frame · 부품 이름으로 다시 씀.
    # 페이지는 design · component 둘뿐이고(wireframe 없음), 화면은 design 페이지 ‘와이어프레임-피드백 후’ 섹션에 있다. 와이어 원래 모습은 따로 복사해 둔 파일에 남는다 → 화면을 복제하지 않고 그 자리에서 디자인한다.
    D = lambda d: _day(weeks, d)
    PD = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    VT = '디자인v1_Variables_이름표_확정판기준_1230.png'
    SEC = 'design 페이지의 ‘와이어프레임-피드백 후’ 섹션'
    NM = f'이름은 {VT}에 있는 것만 쓴다. 표에 없는 이름이 필요하면 만들기 전에 채팅에 묻는다.'
    KEEP = '화면은 복제하지 않고 그 자리에서 바꾼다. 와이어 원래 모습은 따로 복사해 둔 Figma 파일에 남아 있다.'
    def put(d, t, title, why, steps, out, chk, note='', place=PD):
        b = next(x for x in D(d).blocks if x.t.startswith(t))
        b.title = title; b.why = why; b.steps = steps; b.out = out; b.chk = chk; b.note = note
        b.place = place; b.purpose_label = '목적'; b.guide = ''
        return b

    put('2026-12-31', '08:00', '키트 2: card-class · text-field · dialog · toast · error-banner',
        '반 카드가 첫 화면의 거의 전부다. 부품 원본에 색을 입혀 두면 그 부품을 쓰는 화면이 한꺼번에 바뀐다.',
        ('① 어제 못 끝낸 것부터 한다. 글자 스타일 8개, font-size 변수 4개 지우기, button · search-field 색 순서로 본다. 다 했으면 바로 ②로 간다(25분).\n'
         '② component 페이지의 card-class에 아래 표대로 변수를 연결하고, 제목 줄 끝에 상태 배지를 넣는다(65분).\n'
         '③ text-field, dialog, toast, error-banner에도 연결한다(30분).',
         'card-class에서 바꿀 곳\n' + T(['레이어', '연결할 변수'],
            ['status 바탕', 'background/surface/default · 모서리 radius/400'],
            ['왼쪽 띠 (Stroke)', 'danger는 border/danger/default, success는 border/success/default, retest는 border/warning/default, neutral은 border/neutral/default · 굵기 border-width/strong'],
            ['exam-section', 'background/neutral/subtle · radius/300'],
            ['chip (+재시험)', 'background/brand/subtle · 글자 text/brand/default'],
            ['no-exam-state', 'background/inverse/default · 글자 text/on-inverse/default · 되돌리기 text/on-inverse/strong'],
            ['status-badge (새로)', '안 올림은 danger, ✓ 올림은 success, 재시험은 warning의 background/…/subtle과 text/…/default · radius/full']),
         '나머지 부품\n' + T(['부품', '연결할 변수'],
            ['text-field의 input', 'background/neutral/subtle · radius/300 · 안내 글자 text/neutral/default'],
            ['dialog 제목', 'text/default/default · heading/medium'],
            ['dialog의 student-error-text', 'text/danger/default · body/small'],
            ['toast', 'background/inverse/default · 글자 text/on-inverse/default · 되돌리기 text/on-inverse/strong'],
            ['error-banner', 'background/danger/subtle · border/danger/default · 글자 text/danger/default']),
         '다 된 모습\n그림:kit2_1231'),
        '변수가 연결된 card-class · text-field · dialog · toast · error-banner', '네 가지 status가 띠와 배지 글자로 구분되고, Selection colors에 hex가 없는가.',
        '와이어를 아직 따로 복사해 두지 않았으면 시작 전에 파일 이름 옆 ▾ → Duplicate로 한 번 복사한다. 원본 부품을 고치면 화면이 모두 바뀌기 때문이다. ' + NM + ' 상태 배지는 지금 카드에 없는 부분이다. 색만으로 나누면 빨강과 초록을 구분하기 어려운 분이 알 수 없어서 글자를 같이 넣는다. status5는 어느 화면에서도 쓰지 않으니 필요 없으면 지워도 된다.')

    put('2026-12-31', '10:10', '첫 화면 디자인 (시험 목록-기본)',
        '사례 페이지에서 가장 먼저 보이는 화면이고, 1/1에 리뷰어에게 보낼 화면이다.',
        (f'① {SEC}에서 ‘시험 목록-’으로 시작하는 화면을 Shift로 모두 고르고, Fill을 background/default/default로 한 번에 바꾼다(10분).\n'
         '② 달 이름과 날짜는 component 페이지의 nav-selector · calendar-day 원본에서, 시험 · 시간표 · 달력 탭 글자는 화면에서 text 변수와 글자 스타일을 연결한다. 고른 날짜는 화면에서 그 하나만 바탕 background/brand/default, 글자 text/on-brand/default로 바꾼다(30분).\n'
         '③ 화면 전체를 골라 Selection colors에 hex가 남았는지 본다(10분).',
         '다 된 모습\n그림:list_1231'),
        '디자인이 들어간 시험 목록-기본', '안 올린 반이 띠와 배지로 한눈에 보이고, hex가 남지 않았는가.', KEEP)

    put('2027-01-01', '08:00', '시험 추가-기본 · 시험 수정-기본 디자인',
        '선생님이 가장 많이 쓰는 화면이다. 1/4 테스트 과업 1 · 2가 이 두 장에서 일어난다.',
        ('① 화면 바탕을 background/default/default로, date-section · camera-section · task-section을 background/surface/default와 radius/400으로 바꾼다(30분).\n'
         '② 날짜 버튼은 고른 것만 초록인지, 답안지 사진의 번호 · ✕ · ✎ · 사진추가가 채팅에서 정한 크기와 색인지 맞춘다(60분).\n'
         '③ 시험 수정-기본의 ‘시험 삭제’는 text/danger/default로 바꾸고, 두 장을 나란히 놓아 다른 곳이 없는지 본다(30분).',
         '다 된 모습\n그림:add_0101'),
        '시험 추가-기본 · 시험 수정-기본 디자인', '두 장의 같은 칸이 똑같이 생겼고, Selection colors에 hex가 없는가.', KEEP)

    put('2027-01-01', '10:10', '재시험 창 · 사진 편집 화면 디자인',
        '재시험 창은 1/4 테스트 과업 3에 쓴다. 사진 편집은 선생님들이 불편하다고 한 곳이라 사례 페이지에도 들어간다.',
        ('① 재시험-추가, 재시험-추가 빠짐, 재시험-수정의 바탕을 background/surface/default로 바꾸고 ‘재시험 삭제’는 text/danger/default로 바꾼다. 안쪽은 dialog 부품이라 이미 바뀌어 있다(20분).\n'
         '② 이미지 편집-기본 · 자르기 · 그림과 나가기 확인 창에 변수를 연결한다. 도구 버튼은 12/30에 정한 icon-button large 크기를 쓴다(25분).\n'
         '③ 바꾼 화면을 모두 골라 hex가 남았는지 본다(5분).',
         '다 된 모습\n그림:retest_0101'),
        '재시험 창 3장 · 사진 편집 4장 디자인', '재시험 창 세 장이 같은 부품으로 보이고, Selection colors에 hex가 없는가.',
        KEEP + ' 사진 편집 4장은 그동안 디자인할 시간이 잡혀 있지 않아 여기 넣었다. 재시험 창은 부품에서 대부분 끝나서 시간이 남는다.')

    put('2027-01-01', '13:00', '고정 시험 화면 5장 디자인',
        '고정 시험이 있는 반은 매주 이 화면을 본다. 디자인이 빠지면 사례 페이지의 흐름이 끊긴다.',
        ('① 고정시험-기본, 고정시험-쉬는 중, 고정시험-미룸의 바탕을 background/surface/default로 바꾼다. 미룸의 ‘12/28(월)로 미뤘어요’ 줄은 toast와 같은 색을 쓴다(40분).\n'
         '② 고정 시험-설정과 고정 시험-수정은 회색 칸 네 개를 흰 카드로 바꾸고, 고른 교재 · 요일 · 종류만 초록으로 둔다(60분).\n'
         '③ 고정 시험-수정에 ‘첫 시험’이 그대로 있으면 ‘다음 시험’으로 바꾸고, 다섯 장에 hex가 남았는지 본다(20분).',
         '다 된 모습\n그림:fixed_0101'),
        '고정 시험 화면 5장 디자인', '다섯 장이 시험 추가 화면과 같은 칸 · 버튼을 쓰고, Selection colors에 hex가 없는가.',
        KEEP + ' 버튼을 눌러 넘어가는 연결은 1/3 13:00 프로토타입에서 한꺼번에 한다.')

    put('2027-01-01', '15:10', '반 설정 화면 디자인',
        '자주 쓰지는 않지만 디자인에서 빠지면 전체 화면이 비고, 앱에 반영할 때 다시 정해야 한다.',
        ('① 반 설정-기본과 반 설정-고정 시험 있음을 먼저 한다. task-section · student-section · fixed-section을 흰 카드로 바꾸고 이름 버튼과 추가 버튼을 맞춘다(50분).\n'
         '② 반 설정-고정 시험 삭제 · 반 이동 · 삭제 완료에도 같은 색을 넣는다. 세 장은 toast 문구만 다르다(20분).\n'
         '③ 학생 메뉴-기본의 바탕과 ‘퇴원’ 글자를 바꾸고, 여섯 장에 hex가 남았는지 본다(20분).',
         '다 된 모습\n그림:class_0101'),
        '반 설정 5장 · 학생 메뉴 디자인', '여섯 장이 같은 카드와 버튼을 쓰고, Selection colors에 hex가 없는가.',
        KEEP + ' 1/9에서 1/1로 당긴 블록이다(12/30 형진 님 승인). 고정 시험은 반마다 하나로 그린다.')

    put('2027-01-01', '16:50', '리뷰어에게 화면 보내기',
        '다른 디자이너가 보면 내가 놓친 점이 나온다. 받은 의견은 1/2 저녁에 반영한다.',
        ('① design 페이지 빈 곳에 ‘크리틱 요청’ Frame을 만들고 시험 목록-기본과 시험 추가-기본을 복사해 넣는다(20분).\n'
         '② 그림처럼 누가 쓰는 앱인지 한 줄과 묻고 싶은 것 세 줄을 쓴다(15분).\n'
         '③ 오른쪽 위 Share에서 링크를 가진 사람은 보기만 할 수 있게 바꾸고, 시크릿 창에서 열리는지 확인한 뒤 아래 메시지로 보낸다(15분).',
         '그대로 보낼 메시지\n“안녕하세요. 학원 선생님이 수업 사이에 폰으로 시험 답지를 올리는 앱을 디자인하고 있어요. 화면 두 장인데 15분 정도 봐 주실 수 있을까요? '
         '답지를 안 올린 반이 바로 보이는지, ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않는지가 가장 궁금해요. 내일 저녁까지 알려 주시면 1월 8일 출시 전에 고칠 수 있어요. [링크]”',
         '다 된 모습\n그림:critique_0101'),
        '보낸 크리틱 링크', '링크가 시크릿 창에서도 열리는가.',
        '아직 부탁한 분이 없으면 이 메시지로 처음 부탁한다. 연휴라 답이 늦을 수 있으니 1/2 저녁까지 온 의견만 먼저 반영한다.')

    a = put('2027-01-01', '17:50', '휴대폰으로 답지 보기 화면',
        'L 선생님은 휴대폰으로 답지를 보며 채점할 수도 있다. 답지 글씨가 크게 보이고, 여러 장 중 어디까지 봤는지 알 수 있어야 한다.',
        ('① 이미지 크게 보기-기본에 변수를 연결하고, 사진 위에 ‘2 / 3’처럼 몇 번째 장인지 넣는다. 아래 작은 사진은 고른 것에만 테두리를 준다(25분).\n'
         '② 이 화면을 복제해 이미지 크게 보기-확대를 만들고, 답지를 키운 모습으로 바꾼다. 사진 저장과 닫기 버튼은 엄지가 닿는 아래쪽에 그대로 둔다(20분).\n'
         '③ 두 장을 휴대폰의 Figma 앱으로 열어 답지 글씨가 읽히는지 본다(5분).',
         '다 된 모습\n그림:viewer_0101'),
        '이미지 크게 보기-기본 · 이미지 크게 보기-확대', '휴대폰에서 답지 글씨가 읽히고, 몇 번째 장인지 보이는가.',
        '이미 그려 둔 이미지 크게 보기-기본을 이어 쓴다. PC로 채점하는 화면은 1/2 14:10에 만든다.')
    ff = copy.deepcopy(getattr(a, 'form_fix', None) or {})   # 앞에서 바꾼 이름표는 그대로 두고 화면 이름만 바꾼다
    for v in ff.values():
        if v.get('label') == '답지 보기 화면': v['fixed'] = ['이미지 크게 보기-기본', '이미지 크게 보기-확대']
    a.form_fix = ff

    r4 = put('2027-01-01', '22:00', '규칙 찾기 4 · 당근 새 화면 ‘동네 행사 상세’',
        '찾은 규칙으로 당근에 없는 화면을 만들어 본다. 규칙만으로 같은 앱처럼 보이게 만들 수 있으면, 디자인 시스템이 있는 회사에서 새 화면을 맡았을 때와 같은 연습이 된다.',
        ('① 행사 이름, 날짜, 장소, 소개, 참여 인원, 참여 버튼처럼 넣을 내용을 중요한 순서로 적는다(10분).\n'
         '② 12/31에 적은 ‘규칙’ Frame만 보고 390×844 화면 한 장을 만든다. 규칙에 없는 것은 새로 정해 ‘규칙’ Frame에 더한다(35분).\n'
         '③ 당근 캡처 네 장 옆에 놓고, 같은 앱처럼 안 보이는 곳 하나를 고친다(15분).',
         '다 된 모습\n그림:rule4_0101'),
        '동네 행사 상세 화면, 보완한 규칙 1장', '당근에 없는 화면인데도 같은 앱처럼 보이고, 그 이유를 규칙으로 말할 수 있는가.',
        'Figma UI 따라 만들기 파일의 03 당근-규칙 페이지에서 이어서 한다. 12/31 규칙 찾기 3을 못 했으면 그것부터 한다.', '연습용 (면접에서 “디자인 시스템에 맞춰 화면을 만들어 봤나요?”에 답할 때)')
    r4.no_out = True; r4.when = '01-01 22:00#8g'
    forms2.FORMS[('01-01', '22:00#8g')] = [forms2.F('확인', ['볼 것', '결과'], fixed=['규칙에 없는 값을 쓴 곳', '같은 앱처럼 안 보이는 곳', '규칙 1장에 추가한 것'], key='st1')]
    D('2027-01-01').title = '핵심 화면 · 고정 시험 · 반 설정 디자인'


def week8h(weeks):
    import forms2
    # 12/31 밤 점검: 12/30 밤 형진 님이 받은 최종 그림 7장(CASE01/최종_1231/)이 키트 작업 순서다. 1/1 아침은 남은 번호부터 이어서 하게 하고, 1/2는 파일에 실제로 있는 화면으로 다시 씀.
    PD = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    def put(d, t, title, why, steps, out, chk, note='', place=PD, form=None):
        b = next(x for x in _day(weeks, d).blocks if x.t.startswith(t))
        b.title = title; b.why = why; b.steps = steps; b.out = out; b.chk = chk; b.note = note
        b.place = place; b.purpose_label = '목적'; b.guide = ''
        if form is not None:
            b.form_fix = {}; b.no_out = False
            b.when = f'{d[5:]} {t}#8h'; forms2.FORMS[(d[5:], t + '#8h')] = form
        return b
    def swap(d, t, *pairs):
        b = next(x for x in _day(weeks, d).blocks if x.t.startswith(t))
        st = list(b.steps) if isinstance(b.steps, (list, tuple)) else [b.steps]
        for old, new in pairs:
            assert any(old in x for x in st), (d, t, old)
            st = [x.replace(old, new) for x in st]
        b.steps = tuple(st)
        return b

    # ── 1/1 ──
    b = put('2027-01-01', '08:00', '남은 키트 마무리 → 시험 추가-기본 · 시험 수정-기본 디자인',
        '선생님이 가장 많이 쓰는 화면이다. component 페이지 원본이 끝나 있어야 오늘 화면들이 한 번에 바뀐다.',
        ('① 프로젝트 파일 CASE01/최종_1231 폴더의 그림 1~7에서 아직 안 한 번호부터 이어서 한다. 오전을 다 써도 순서는 바꾸지 않는다. 다 했으면 바로 ②로 간다.\n'
         '② 두 화면의 바탕을 background/default/default로, date-section · camera-section · task-section을 background/surface/default와 radius/400으로 바꾼다. 사진 칸은 image-card, 아래 버튼 줄은 footer 부품으로 바꾼다(60분).\n'
         '③ ‘다른 날짜’ 버튼은 selected=false로 바꿔 고른 날짜만 초록이 되게 한다. 시험 수정-기본의 ‘시험 삭제’는 text/danger/default로 바꾸고, 두 장을 나란히 놓아 견준다(30분).',
         '다 된 모습\n그림:add_0101'),
        '시험 추가-기본 · 시험 수정-기본 디자인', '두 장의 같은 칸이 똑같이 생겼고, Selection colors에 hex가 없는가.',
        '키트가 덜 끝나 ② · ③을 못 하면 오늘 나머지 블록을 한 칸씩 미루지 말고 채팅에 어디까지 했는지 알려 준다. 일정은 형진 님이 정한 뒤에 옮긴다. '
        '12/31 08:00 글과 최종_1231 그림이 다르면 그림을 따른다(‘오늘 시험 없음’ 줄은 background/neutral/subtle). 화면은 복제하지 않고 그 자리에서 바꾼다.')
    swap('2027-01-01', '15:10', ('이름 버튼과 추가 버튼을 맞춘다(50분)', '새 학생 이름 줄은 add-field 부품으로 바꾼다. ‘추가’ 버튼은 연한 초록이다(50분)'))

    # ── 1/2 ──
    put('2027-01-02', '09:00', '실패 · 빈 화면 · 끝난 뒤 화면 디자인',
        '선생님은 인터넷이 끊긴 교실에서도 앱을 쓴다. 잘될 때 화면만 있으면 개발할 때 다시 정해야 하고, 사례 페이지에서도 흐름이 중간에 끊긴다.',
        ('① 실패 네 장을 한다. 시험 추가-실패 · 시험 목록-저장 실패 · 시험 목록-연결 실패는 error-banner를 제목 바로 아래 같은 자리에 두고, 시험 추가-빠짐은 빈 사진 칸을 image-card state=error로 바꾸고 안내 글자를 text/danger/default로 한다(50분).\n'
         '② 빈 화면 두 장을 한다. 시험 목록-수업 없음 · 찾는 반 없음의 회색 글자는 text/neutral/default로 한다. 더 연한 회색은 화면 바탕 위에서 잘 안 읽힌다(20분).\n'
         '③ 끝난 뒤 다섯 장을 한다. 올리기 완료 · 시험 삭제 완료 · 재시험 추가(다른 날) · 재시험 추가(같은 날) · 재시험 삭제의 toast를 모두 같은 높이에 두고, 카드 상태를 아래 표처럼 맞춘다(50분).',
         '카드 상태를 바꿀 곳\n' + T(['화면', '바꿀 것'],
            ['시험 목록-시험 삭제 완료', '시험을 지운 ABC 카드는 status=success → danger (이제 안 올린 반이다)'],
            ['시험 목록-재시험 추가(같은 날)', '맨 위 ABC 재시험 카드는 status=success → retest']),
         '다 된 모습\n그림:state_0102'),
        '상태 화면 11장 디자인', '실패는 모두 제목 아래, 끝난 뒤 안내는 모두 아래쪽에 있고, 카드 띠와 배지가 화면 내용과 맞는가.',
        '문구는 13:00에 다듬으니 여기서는 색과 자리만 맞춘다. 카드 상태는 12/30 밤 Figma 파일에서 확인한 것이라, 이미 고쳤으면 넘어간다.')

    put('2027-01-02', '13:00', '오류 · 빈 화면 문구 다듬기',
        '“로딩 실패”만 보면 선생님은 답지가 올라갔는지 다시 해야 하는지 알 수 없다. 무엇이 안 됐는지와 어떻게 하면 되는지를 같이 알려 준다.',
        ('① 휴대폰을 비행기 모드로 바꾸고 평소 쓰는 앱 세 개를 열어, 연결이 안 될 때 나오는 화면을 캡처한다. 직접 본 화면만 쓴다(15분).\n'
         '② 캡처를 채팅에 붙이고 아래 요청문을 보낸다(10분).\n'
         '③ 받은 후보에서 고르거나 직접 고쳐 Figma 다섯 화면에 넣고, 기입표에 고치기 전후를 적는다(35분).',
         '그대로 붙여 넣을 요청문\n“붙인 캡처는 다른 앱이 연결이 안 될 때 보여 주는 화면이야. 내 앱 문구 다섯 개를 이 캡처와 견줘서 고칠 후보를 두 개씩 줘. 무엇이 안 됐는지와 어떻게 하면 되는지가 한 번에 읽혀야 하고, 말투는 해요체로 맞춰 줘. '
         '1 사진 업로드 실패 / 인터넷 연결을 확인하고 다시 올려 주세요. 2 저장 실패 / 인터넷 연결을 확인하고 다시 저장해 주세요. 3 로딩 실패 / 인터넷 연결을 확인하고 다시 불러와 주세요. 4 사진이나 내용 중 하나는 꼭 넣어주세요 5 찾는 반이 없어요. 캡처에 없는 앱은 예로 들지 마.”',
         '다 된 모습\n그림:copy_0102'),
        '다듬은 문구 다섯 개', '문구마다 무엇이 안 됐는지, 어떻게 하면 되는지 둘 다 읽히는가.',
        'W3C 안내도 오류 문구는 알아듣기 쉽게 쓰고, 고치는 방법을 같이 알려 주라고 한다. ‘이 날은 수업이 없어요.’는 할 일이 없는 안내라 그대로 둔다.',
        form=[forms2.F('문구 고치기 전후', ['화면', '지금 문구', '고친 문구', '고친 이유'],
                       fixed=['시험 추가-실패', '시험 목록-저장 실패', '시험 목록-연결 실패', '시험 추가-빠짐', '시험 목록-찾는 반 없음'], key='st1')])

    put('2027-01-02', '14:10', 'PC에서 답지 보는 화면',
        '채점할 때는 PC로 답지를 본다. 폰 화면을 그대로 늘리면 반을 바꿀 때마다 뒤로 가야 하니, 목록과 답지를 한 화면에 나란히 둔다.',
        ('① design 페이지 빈 곳에 1280×800 Frame ‘시험 목록-PC’를 만들고, 아래 구조대로 왼쪽 목록과 오른쪽 답지 자리를 나눈다(40분).\n'
         '② 왼쪽에는 card-class를 반마다 하나씩 넣는다. 지금 보고 있는 반은 바탕을 background/brand/subtle로 바꿔 구분한다(40분).\n'
         '③ 오른쪽에는 반 이름과 시험범위, 몇 번째 장인지, 큰 답지, 작은 사진 줄을 넣는다. 답지 사진은 이미지 크게 보기-기본에서 복사한다(40분).',
         '만들 구조\n' + T(['Frame', 'Auto layout 방향', 'W', 'H', '안에 들어가는 것'],
            ['시험 목록-PC', 'Horizontal → · Gap 24 · Padding 24', '1280', '800', 'class-list · answer-view'],
            ['class-list', 'Vertical ↓ · Gap 12', '360', 'Fill', 'title · card-class 3개'],
            ['answer-view', 'Vertical ↓ · Gap 16 · Padding 24', 'Fill', 'Fill', 'answer-header · image · image-list'],
            ['answer-header', 'Horizontal → · 양끝 정렬', 'Fill', 'Hug', 'title · count']),
         '다 된 모습\n그림:pc_0102'),
        '시험 목록-PC', '반을 바꿔도 화면을 옮기지 않고, 답지 글씨가 폰보다 크게 보이는가.',
        '1/3 10:10에 1024 폭으로 줄여 보니 answer-view의 W를 꼭 Fill로 둔다. 실제 앱에 넣을지는 1/4 테스트 뒤에 정한다.',
        form=[forms2.F('PC 화면', ['볼 것', '결과'], fixed=['폰 화면과 달라진 것', '왜 나란히 두었나 (한 줄)', '1280에서 깨진 곳'], key='fx1')])

    put('2027-01-02', '16:20', '접근성 점검',
        '글자가 흐리거나 버튼이 작으면 수업 사이 바쁜 선생님이 먼저 불편하다. 출시 전에 기준 숫자로 확인했다는 기록은 사례 페이지에도 쓴다.',
        ('① 색 대비는 아래에 미리 계산해 뒀다. ‘고칠 것’ 하나만 본다. 화면 바탕 위에 바로 놓인 text/default/subtle 글자를 찾아 text/neutral/default로 바꾼다(20분).\n'
         '② button size=large 원본의 높이를 본다. 글자 스타일을 넣으면 43에서 40으로 줄어드니 Min height를 44로 넣는다. small은 날짜 버튼이라 24보다 작아지지 않았는지 본다(30분).\n'
         '③ 나머지 세 가지를 화면에서 보고 기입표에 적는다. 띠 색 옆에 글자 배지가 있는지, 입력칸 위에 이름이 있는지, 오류 문구가 틀린 칸 가까이에 있는지 본다(40분).',
         '확인할 숫자\n' + T(['무엇', '기준 (WCAG 2.2)'],
            ['글자 대비', '보통 글자 4.5:1, 큰 글자 3:1 이상. 안내 글자(placeholder)도 똑같이 본다'],
            ['누르는 크기', '최소 24×24(AA). 자주 누르는 버튼은 44×44를 권한다']),
         '계산 결과\n그림:a11y_0102'),
        '접근성 점검표', '고칠 것으로 나온 색이 남지 않았고, 큰 버튼 높이가 44 이상인가.',
        '띠 색만 보면 주황 2.5:1, 회색 1.5:1이라 흐리지만, 같은 뜻을 글자 배지로도 알려 주니 그대로 둔다. 사진 위 ✕ · ✎는 보이는 크기가 16이라, 누르는 자리를 44로 넓히는 일은 1/5 앱 반영 요청에 적는다.',
        form=[forms2.F('점검표', ['항목', '결과', '고친 곳'], fixed=['글자 대비', '누르는 크기', '색 말고도 구분되나', '입력칸 이름', '오류 문구 위치'], key='st1')])

    put('2027-01-02', '18:00', '크리틱 반영',
        '받은 의견을 다 따르지 않고 골라서 이유를 남기면, 피드백을 어떻게 다루는지 보여 주는 근거가 된다.',
        ('① 받은 답을 그대로 채팅에 붙이고 “지적 하나를 한 줄로 나눠 표로 정리해 줘. 내용은 바꾸지 마”라고 보낸다(5분).\n'
         '② 줄마다 반영, 보류, 안 함 중 하나를 고르고 이유를 적는다. 12/18 선생님 테스트에서 들은 말과 맞는 지적부터 반영한다(15분).\n'
         '③ 반영할 것을 Figma에서 고친다. 고치기 전 화면은 PNG로 먼저 내보내 둔다(30분).',
         '다 된 모습\n그림:critique_fix_0102'),
        '크리틱 정리표 · 고친 화면', '안 한 지적에도 이유가 한 줄 있는가.',
        '아직 온 답이 없으면 19:00 자체 점검을 먼저 하고, 답은 오는 날 이 표에 이어 적는다.',
        form=[forms2.F('크리틱 정리', ['지적', '반영 · 보류 · 안 함', '이유', '고친 곳'], n=5, key='st1')])

    put('2027-01-02', '19:00', '중간 자체 점검',
        '선생님 테스트 전에 뻔한 문제를 혼자 걸러 낸다. AI가 먼저 점검하고 형진 님이 맞는지 판단한 기록은 사례 페이지의 “어떻게 다듬었나”에 쓴다.',
        ('① design 페이지의 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본을 PNG로 내보내 채팅에 붙이고, 아래 요청문을 보낸다(10분).\n'
         '② 맞다고 보는 줄만 Figma에서 고친다. 아니라고 보는 줄은 왜 그대로 두는지 한 줄 남긴다(30분).\n'
         '③ 기입표에 원칙마다 판정과 고친 점을 적는다. 고치기 전후를 나란히 놓은 그림은 AI에게 맡긴다(10분).',
         '휴리스틱이란\n닐슨(Nielsen)이 정리한 사용성 원칙 10가지다. 오늘은 세 가지만 본다. 상태 가시성은 지금 어떤 상태인지 바로 보이는가(예: 올렸는지 띠와 배지로 안다), 오류 방지는 실수를 미리 막는가(예: 넣은 것이 없으면 올리기가 안 눌린다), 일관성은 같은 일을 같은 모양으로 하는가다(예: 저장 버튼이 화면마다 같은 부품이다).',
         '그대로 붙여 넣을 요청문\n“붙인 세 장은 학원 선생님이 폰으로 시험 답지를 올리는 앱의 시험 목록-기본, 시험 추가-기본, 시험 수정-기본 화면이야. 닐슨 휴리스틱 중 상태 가시성, 오류 방지, 일관성 세 가지로만 점검해서 표로 줘. 칸은 원칙, 화면 이름, 질문, 판정(통과 · 고칠 것), 고칠 방법 한 줄. 화면에서 안 보이는 건 ‘추측:’을 붙이고, 원칙마다 두 줄 이내로.”',
         '다 된 모습\n그림:heuristic_0102',
         'Figma 조작 (따라 하기)\n' + ST(
            ['①', 'PNG로 내보내기 (3분)', '어디: Figma › Case01_시험앱-design › design 페이지 ¶ 시험 목록-기본 이름 클릭 → Shift+클릭으로 시험 추가-기본 · 시험 수정-기본 ¶ 오른쪽 패널 맨 아래 Export 옆 + → 형식 PNG · 크기 1x → Export 3 layers ¶ 내려받은 PNG 세 장을 채팅 칸에 끌어 놓으면 성공'])),
        '점검표 · 고친 점', '세 원칙마다 판정과 고친 점(또는 그대로 둔 이유)이 한 줄씩 있는가.',
        '여기까지가 디자인이다. 못 끝낸 화면은 이름을 적어 두고 1/3 09:00 전체 다듬기에서 먼저 한다.',
        form=[forms2.F('점검표', ['원칙', '화면 · 질문', '판정 · 고친 점'], fixed=['상태 가시성', '오류 방지', '일관성'], key='out')])

    put('2027-01-02', '20:00', '주간 기록 (5 · 6주차 · 밀린 것)',
        '밀린 두 주를 한 번에 닫는다. 끝낸 일은 미리 정리해 뒀으니 형진 님만 아는 것만 적는다.',
        ('① 아래 정리에서 틀린 것만 고친다(10분).\n'
         '② 기입표에 시간이 넘친 블록과 못 끝낸 것을 적는다. 기억나는 것만 주차마다 한두 줄이면 된다(20분).\n'
         '③ ‘사례에 쓸 결정’ 네 줄을 앱 ‘주간 회고’에 옮겨 적고, 내 말로 고친다(20분).',
         '다 된 모습\n그림:weekly_0102'),
        '5 · 6주차 주간 기록', '사례에 쓸 결정이 문제, 선택지, 고른 이유, 결과 순서로 있는가.',
        '7 · 8주차는 1/3 19:00에 적는다.', '루틴 앱 › 주간 회고 (결정 네 줄은 포트폴리오 › 사례 페이지 › 9 해결안)',
        form=[forms2.F('주간 기록', ['항목', '내용'], fixed=['5주차 넘친 블록 · 못 끝낸 것', '6주차 넘친 블록 · 못 끝낸 것', '못 끝낸 것을 언제 할지'], key='out')])


def week8i(weeks):
    # 1/1 18:09 .fig 확인: 최종_1231 그림 1 끝, 2 · 3 절반, 4~7 · 피드백 후 33장 전. 형진 님 작업 가능: 1/1 밤 · 1/2 밤 · 1/3 하루(1/2 낮 불가).
    # 1/1 18:14 형진 님 "가장 최선의 방법으로" → 디자인 1/3 · 테스트 1/6 13:30 · 출시 1/11(월). 지난 블록(1/1 낮)은 건드리지 않는다.
    D = lambda d: _day(weeks, d)
    def get(d, t):
        for b in D(d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def mv(d, t, nd, nt, title=None, note=''):
        b = get(d, t)
        if not getattr(b, 'when', ''): b.when = f'{d[5:]} {b.t[:5]}'
        D(d).blocks.remove(b); b.t = nt
        if title: b.title = title
        if note: b.note = ((getattr(b, 'note', '') or '') + ' ' + note).strip()
        D(nd).blocks.append(b); return b
    def spare(d, t, src, st, note):   # 4/12 주 '여유(밀린 블록 하기)' 칸 자리에 넣기
        y = get(d, t); assert '여유' in y.title, (d, t, y.title)
        D(d).blocks.remove(y)
        return mv(src, st, d, y.t, note=note)
    def new(t, title, steps, out, chk, why, date, bid, place='포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'):
        b = _new(t, '제작', title, [], steps, out, chk, why, date)
        b.purpose_label = '목적'; b.place = place; b.no_out = True; b.guide = ''; b.bid = bid
        D(date).blocks.append(b); return b
    F = '프로젝트 파일 CASE01 › 최종_1231 폴더'
    NM = '이름은 11/23 확정판과 최종_1231 그림에 있는 것만 쓴다.'
    SP = '1/11 출시안(1/1 형진 님 승인)으로 4/12 주 여유 칸에 옮겼다.'

    # ── 연습 블록은 4/12 주 여유 칸으로 (먼저 빼 둔다) ──
    spare('2027-04-12', '08:00', '2027-01-09', '18:40', SP)          # 내 화면 vs 레퍼런스
    spare('2027-04-12', '10:10', '2027-01-09', '17:30', SP)          # 규칙 찾기 1
    spare('2027-04-13', '08:00', '2027-01-01', '22:00', SP)          # 규칙 찾기 4
    spare('2027-04-13', '10:10', '2027-01-10', '19:00', SP)          # 규칙 찾기 5
    spare('2027-04-14', '08:00', '2027-01-07', '22:00', SP)          # 규칙 찾기 6
    spare('2027-04-14', '10:10', '2027-01-08', '22:00', SP)          # 규칙 찾기 7
    spare('2027-04-15', '08:00', '2027-01-03', '17:10', SP)          # 앱 뜯어보기 5
    spare('2027-04-15', '10:10', '2027-01-06', '22:00', SP)          # 기록 → 문제 문장
    spare('2027-04-16', '08:00', '2027-01-15', '08:00', SP)          # 메시지 위계 편집

    # ── 1/1 밤 ──
    new('19:30-21:00', '2 글자 스타일 넣기 마저', (
        f'① {F}의 2_글자스타일_어디에_넣나.png 표를 연다. component 페이지 글자 139개 중 63개가 아직 스타일이 없다. 원본(◆)부터 넣는다(50분).\n'
        '② design 페이지 ‘와이어프레임-피드백 후’ 섹션의 글자 121개에 넣는다. Shift로 같은 역할 글자를 여러 개 골라 한 번에 넣는다(35분).\n'
        '③ 화면 한 장을 골라 글꼴이 모두 Pretendard로 바뀌었는지 본다(5분).',
        '다 된 모습\n그림:f1231_2'),
        '스타일이 들어간 글자', '글자를 아무거나 골랐을 때 Typography 칸에 스타일 이름이 보이고, Inter가 남지 않았는가.',
        '글자 스타일이 들어가야 나중에 크기 하나를 바꿀 때 화면 전체가 같이 바뀐다.', '2027-01-01', 'w10i1').note = NM
    new('21:10-22:40', '3 Size 컬렉션 · card-class 연결', (
        '① 변수 창에서 Size 컬렉션을 새로 만들고, Semantic 안에 있는 space · radius · border-width · icon-size 변수를 옮긴다. font-size 변수 4개는 지운다(40분).\n'
        '② card-class의 status 네 가지에 status-badge를 넣고, 왼쪽 띠를 border-width/strong · border/역할/default로 잇는다. status5는 지운다(45분).',
        '다 된 모습\n그림:f1231_3'),
        'Size 컬렉션 · card-class 네 가지 상태', '컬렉션이 Primitives · Semantic · Size 셋이고, card-class에 status5가 없는가.',
        '확정판은 컬렉션이 셋이다. 반 카드는 첫 화면의 거의 전부라 먼저 끝낸다.', '2027-01-01', 'w10i2').note = NM

    # ── 1/2 밤 (낮은 작업 없음) ──
    old2 = list(D('2027-01-02').blocks)
    D('2027-01-02').blocks = []
    D('2027-01-02').title = '밤에만: 컴포넌트 · 이름 정리'
    new('19:30-21:00', '4 컴포넌트 만들기', (
        f'① {F}의 4_컴포넌트로_만들것.png대로 header · tab-bar · footer · image-card를 컴포넌트로 만든다(60분).\n'
        '② 화면마다 옛 Frame을 지우고 새 컴포넌트 Instance로 바꾼다. 빈 Frame(task-section 등)은 지운다(30분).',
        '다 된 모습\n그림:f1231_4'),
        '새 컴포넌트 4개', 'component 페이지에 ◆ header · tab-bar · footer · image-card가 있는가.',
        '화면 33장에 같은 머리 · 탭 · 아래 버튼이 반복된다. 컴포넌트로 만들어야 한 번에 고친다.', '2027-01-02', 'w10i3').note = NM
    new('21:10-22:40', '5 이름 정리', (
        f'① {F}의 5_이름_정리.png 표대로 button 속성 padding= → size=, state=Default → default로 바꾼다(40분).\n'
        '② 오타와 Frame 1~10 같은 기본 이름, 화면 문구 그대로인 글자 레이어 이름을 label · message · title로 바꾼다(50분).',
        '다 된 모습\n그림:f1231_5'),
        '정리된 이름', 'Ctrl+F로 Frame · padding= · Default를 찾았을 때 하나도 안 나오는가.',
        '개발 전달 때 이름이 그대로 코드 이름이 된다. 확정판 규칙(영어 소문자)대로 맞춘다.', '2027-01-02', 'w10i4').note = NM

    # ── 1/3 하루 ──
    old3 = list(D('2027-01-03').blocks)
    D('2027-01-03').blocks = []
    D('2027-01-03').title = '디자인 끝: 색 연결 · 화면 · PC'
    new('09:00-10:30', '6 색 변수 연결', (
        f'① {F}의 6_색_변수_연결.png 표대로 component 페이지 원본의 Fill · Stroke에 Semantic 변수를 잇는다(70분).\n'
        '② 부품 전체를 골라 Selection colors에 hex가 남았는지 본다(20분).',
        '다 된 모습\n그림:f1231_6'),
        '색이 변수로 이어진 부품', '부품을 골랐을 때 Selection colors에 변수 이름만 보이는가.',
        '색을 변수로 이어야 화면이 한 벌로 보이고, 나중에 색을 바꿀 때 한 곳만 고치면 된다.', '2027-01-03', 'w10i5').note = NM
    new('10:40-11:20', '7 마지막 정리', (
        f'① {F}의 7_마지막_정리.png를 위에서부터 하나씩 고친다. 8px 글자 15개, 사진 칸 크기, 남은 Inter 글꼴(40분).',
        '다 된 모습\n그림:f1231_7'),
        '7번 표가 다 지워진 상태', '7번 그림의 항목이 모두 끝났는가.',
        '작은 글자 · 옛 크기가 남으면 테스트 때 선생님이 읽기 어렵다.', '2027-01-03', 'w10i6').note = NM
    new('13:00-15:00', '화면 바꾸기 1: 시험 목록 · 시험 추가 · 수정 · 재시험 · 고정 시험 · 반 설정', (
        '① ‘와이어프레임-피드백 후’ 섹션 화면을 새 컴포넌트로 바꾼다(Instance 선택 → 오른쪽 위 이름 ▾ → 새 컴포넌트). Frame 이름은 그대로(100분).\n'
        '② 순서: 시험 목록-기본 → 시험 추가-기본 · 시험 수정-기본 → 재시험-추가 · 재시험-수정 → 고정 시험 → 반 설정. 할 일 표는 1/1 08:00 · 10:10 · 13:00 · 15:10 블록과 같다(화면마다 Selection colors 확인 20분).',
        '다 된 모습\n그림:first_8f'),
        '디자인이 들어간 기본 화면', '바꾼 화면마다 Selection colors에 hex가 없는가.',
        '1/6 테스트 과업 세 개가 이 화면에서 일어난다. 먼저 끝낸다.', '2027-01-03', 'w10i7')
    st = next(b for b in old2 if b.t.startswith('09:00')); st.t = '15:10-17:10'; st.title = '화면 바꾸기 2: 실패 · 빈 화면 · 끝난 뒤 화면'
    st.note = ((getattr(st, 'note', '') or '') + ' 1/2 낮에 작업을 못 해서 1/3으로 옮겼다(1/1 형진 님).').strip(); D('2027-01-03').blocks.append(st)
    tx = next(b for b in old2 if b.t.startswith('13:00')); tx.t = '17:20-18:10'; tx.note = ((getattr(tx, 'note', '') or '') + ' 1/2에서 옮겼다.').strip(); D('2027-01-03').blocks.append(tx)
    pc = next(b for b in old2 if b.t.startswith('14:10')); pc.t = '18:20-20:20'
    pc.note = ((getattr(pc, 'note', '') or '') + ' 1/2에서 옮겼다. 1/1 17:50 ‘휴대폰으로 답지 보기’를 못 했으면 PC 화면을 복제해 폭만 390으로 줄여 같이 만든다.').strip(); D('2027-01-03').blocks.append(pc)
    rv = copy.deepcopy(get('2027-01-01', '16:50')); rv.t = '20:30-21:20'; rv.bid = 'w10i8'; rv.when = '01-03 20:30*'
    rv.steps = tuple(x.replace('1월 8일', '1월 11일').replace('내일 저녁까지', '1월 5일까지') if isinstance(x, str) else x for x in rv.steps)
    rv.note = '1/1에 못 보냈으면 오늘 보낸다. 이미 보냈으면 건너뛴다.'; D('2027-01-03').blocks.append(rv)
    new('21:30-21:50', '남은 디자인 양 확인', (
        '① 최종_1231 그림 1~7과 피드백 후 화면 33장 중 남은 것을 메모에 적는다(10분).\n'
        '② 남은 것이 1/4 밤 한 칸(22~23시)에 끝날 양이면 그대로 간다. 아니면 채팅에 남은 목록을 보내고, 출시를 1/15로 미루고 뒤 일정을 1주씩 옮길지 정한다(10분).',
        '다 된 모습\n그림:left_check_0103'),
        '남은 양 메모 · 정한 것', '1/11 그대로인지, 1/15로 미룰지 정했는가.',
        '테스트(1/6)는 디자인이 끝나야 할 수 있다. 오늘 밤에 정해야 1/4 아침 블록을 바로 고칠 수 있다.', '2027-01-03', 'w10i9', '포트폴리오 › 사례 페이지 › 10 일정 판단')

    # ── 1/4 · 1/5 준비 ──
    pro = next(b for b in old3 if b.t.startswith('13:00')); ln = next(b for b in old3 if b.t.startswith('15:10'))
    prep = next(b for b in old3 if b.t.startswith('16:10')); w78 = next(b for b in old3 if b.t.startswith('19:00'))
    rec = next(b for b in old3 if b.t.startswith('20:00')); bv = next(b for b in old3 if b.t.startswith('17:50'))
    pol = next(b for b in old3 if b.t.startswith('09:00')); rsp = next(b for b in old3 if b.t.startswith('10:10'))
    spec = get('2027-01-04', '08:00'); vt = get('2027-01-04', '10:10'); tst = get('2027-01-04', '13:30'); res = get('2027-01-04', '22:00')
    D('2027-01-04').blocks = []
    pro.t = '08:00-10:00'; ln.t = '10:10-11:00'
    w56 = next(b for b in old2 if b.t.startswith('20:00')); w56.t = '22:00-23:00'; w56.title = '주간 기록 (5~8주차 · 밀린 것)'
    w56.note = ((getattr(w56, 'note', '') or '') + ' 1/3 주간 기록(7 · 8주차) 몫도 여기서 같이 적는다. 주차마다 세 줄이면 된다.').strip()
    D('2027-01-04').blocks = [pro, ln, w56]; D('2027-01-04').title = '프로토타입 · 테스트 링크'
    f5 = get('2027-01-05', '08:00'); r5 = get('2027-01-05', '10:10'); q5 = get('2027-01-05', '22:00')
    spec.t = '08:00-10:00'; prep.t = '10:10-11:00'; vt.t = '22:00-23:00'
    prep.steps = tuple(x.replace('1/4 13:30', '1/6 13:30') if isinstance(x, str) else x for x in prep.steps)
    D('2027-01-05').blocks = [spec, prep, vt]; D('2027-01-05').title = '명세 · 테스트 준비'

    # ── 1/6 테스트 ──
    c6 = get('2027-01-06', '08:00'); s6 = get('2027-01-06', '10:10')   # 1/6 칸을 새로 채우기 전에 원래 블록(반영본 확인 · 심각도 2 수정)을 잡아 둔다. 뒤에서 잡으면 크리틱 반영이 1/8에 또 들어간다(1/1 밤 점검에서 고침)
    cr = next(b for b in old2 if b.t.startswith('18:00')); hc = next(b for b in old2 if b.t.startswith('19:00'))
    cr.t = '08:00-09:00'; hc.t = '09:00-10:00'; rsp.t = '10:10-11:00'; tst.t = '13:30-13:55'; res.t = '22:00-23:00'
    tst.title = '근무 중 · 디자인 테스트 (E · A 선생님, 한 분 10분)'
    for b in (cr, hc):
        if not getattr(b, 'when', ''): b.when = '01-02 ' + ('18:00' if b is cr else '19:00')
    D('2027-01-06').blocks = [cr, hc, rsp, tst, res]; D('2027-01-06').title = '디자인 테스트'

    # ── 1/7 · 1/8 고치기 · 반영 ──
    fin = get('2027-01-07', '08:00'); gd = get('2027-01-07', '09:00'); last = get('2027-01-07', '10:10')
    f5.t = '08:00-10:00'; r5.t = '10:10-11:00'; q5.t = '22:00-23:00'
    D('2027-01-07').blocks = [f5, r5, q5]; D('2027-01-07').title = '고치기 · 실제 앱 반영 요청'
    rel = get('2027-01-08', '08:00'); hot = get('2027-01-08', '09:00'); obs = get('2027-01-08', '13:30')
    c6.t = '08:00-10:00'; s6.t = '10:10-11:00'; fin.t = '22:00-23:00'
    D('2027-01-08').blocks = [c6, s6, fin]; D('2027-01-08').title = '반영본 확인 · 검증표 최종'

    # ── 1/9 · 1/10 주말 (여유 칸으로 뺀 자리에) ──
    a11 = next(b for b in old2 if b.t.startswith('16:20')); a11.t = '17:30-19:00'; D('2027-01-09').blocks.append(a11)
    last.t = '19:10-20:10'; D('2027-01-09').blocks.append(last)
    pol.t = '19:00-20:00'; D('2027-01-10').blocks.append(pol)
    gd.t = '20:10-21:00'; D('2027-01-10').blocks.append(gd)
    # 320~1280 확인은 1/6 10:10 (위), 기록 정리 검토는 1/24 저녁
    rec.t = '18:50-19:50'; D('2027-01-24').blocks.append(rec)

    # ── 1/11 출시 ──
    kl = mv('2027-01-12', '08:00', '2027-01-15', '08:00-10:00', note='출시가 1/11로 밀려 측정 뒤로 옮겼다.')
    mv('2027-01-11', '08:00', '2027-01-12', '08:00-10:00', note='출시(1/11) 다음 날부터 근무 중에 잰다.')
    rel.t = '08:00-09:00'; hot.t = '09:00-10:00'; obs.t = '13:30-13:50'
    for b in (rel, hot, obs):
        b.steps = tuple(x.replace('1/8', '1/11') if isinstance(x, str) else x for x in b.steps)
    D('2027-01-11').blocks += [rel, hot, obs]
    cmp_ = get('2027-01-11', '10:10')
    cmp_.note = ((getattr(cmp_, 'note', '') or '') + ' 1/3 ‘전후 비교표’ 블록도 여기서 같이 한다(출시 전 숫자는 1/8까지 기록).').strip()
    D('2027-01-11').title = '출시 · 측정 시작'
    _ = bv  # 전후 비교표는 1/11 전후 비교와 합침

    # ── CASE02: 주제 정하기 · 모집을 1/13~1/16로 (첫 인터뷰 1/21 그대로) ──
    C2 = 'CASE02 모집을 앞당기려고 옮겼다(1/1 형진 님 승인). 첫 인터뷰는 1/21 그대로.'
    r9 = get('2027-01-13', '22:00'); r10 = get('2027-01-15', '22:00')
    mv('2027-01-13', '22:00', '2027-01-18', '08:00-09:00', note='CASE02 주제 정하기 자리를 비우려고 옮겼다.')
    mv('2027-01-15', '22:00', '2027-01-18', '09:00-10:00', note='CASE02 주제 정하기 자리를 비우려고 옮겼다.')
    mv('2027-01-18', '08:00-09:00' if False else '08:00', '2027-01-13', '22:00-23:00', note=C2) if False else None
    c1 = next(b for b in D('2027-01-18').blocks if b.t.startswith('08:00') and b is not r9)
    c2 = next(b for b in D('2027-01-18').blocks if b.t.startswith('09:00') and b is not r10)
    for b, nd, nt in ((c1, '2027-01-13', '22:00-23:00'), (c2, '2027-01-15', '22:00-23:00')):
        if not getattr(b, 'when', ''): b.when = f'01-18 {b.t[:5]}'
        D('2027-01-18').blocks.remove(b); b.t = nt; b.note = ((getattr(b, 'note', '') or '') + ' ' + C2).strip(); D(nd).blocks.append(b)
    mv('2027-01-20', '08:00', '2027-01-16', '18:20-19:20', note=C2)
    mv('2027-01-20', '09:00', '2027-01-16', '19:30-20:30', note=C2)
    mv('2027-01-18', '09:00', '2027-01-20', '08:00-09:00') if False else None
    # 1/18 09:00 · 1/20 08:00–10:00 빈 자리: 1/20은 모집 답을 기다리며 질문지를 먼저 다듬는 여유로 둔다

    # ── CASE03: 테스트 참여자 확정을 3/6로 (테스트 3/15 그대로) ──
    mv('2027-03-14', '13:00', '2027-03-06', '15:10-16:10', note='테스트(3/15) 하루 전은 늦어서 3/6으로 당겼다(1/1 형진 님 승인).')

    for d_ in ('2027-01-01', '2027-01-09', '2027-01-10', '2027-01-11', '2027-01-12', '2027-01-13', '2027-01-15', '2027-01-16', '2027-01-18',
               '2027-01-20', '2027-01-24', '2027-03-06', '2027-03-14', '2027-04-12', '2027-04-13', '2027-04-14', '2027-04-15', '2027-04-16',
               '2027-01-02', '2027-01-03', '2027-01-04', '2027-01-05', '2027-01-06', '2027-01-07', '2027-01-08'):
        D(d_).blocks.sort(key=lambda b: b.t)


def week8j(weeks):
    # 1/1 18:17 형진 님: "애초에 상용앱에서 하는걸로 분명 짰었는데" → CASE02 = 상용 앱 하나 리디자인. 경쟁 앱 비교는 고른 앱을 비슷한 앱과 견주는 조사.
    # 앱 이름은 형진 님이 정하기 전까지 적지 않는다(예시에만 '예:'로).
    def get(d, t):
        for b in _day(weeks, d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def keep_tail(b):
        return tuple(x for x in b.steps if isinstance(x, str) and x.startswith('→')) or ()
    def sub(b, pairs):
        out = []
        for x in b.steps:
            if isinstance(x, str):
                for a_, c_ in pairs: x = x.replace(a_, c_)
            out.append(x)
        b.steps = tuple(out)
    A = '[고른 앱]'
    b = get('2027-01-13', '22:00'); b.title = '리디자인할 상용 앱 후보 3개'
    b.why = 'CASE02는 실제로 서비스 중인 콘텐츠 앱 하나를 골라 탐색 · 찜 · 이어보기를 리디자인한다. 앱이 정해져야 그 앱 사용자를 모집할 수 있다.'
    b.steps = ('① 내가 실제로 쓰는 콘텐츠 앱(OTT · 웹툰 · 애니 등) 중 후보 3개를 적는다.\n② 후보마다 볼 작품 고르기 · 찜 · 이어보기를 직접 해 보고, 막힌 장면을 1개씩 캡처한다.\n③ 후보마다 고칠 기능 한 줄(예: 찜 목록에서 오늘 볼 것 고르기)을 적는다.',) + keep_tail(b)
    b = get('2027-01-15', '22:00'); b.title = '리디자인할 앱 1개와 고칠 기능 정하기'
    b.steps = ('후보 3개를 문제 근거(주변 5명에게 짧게 물어본 결과) / 그 앱 사용자를 모을 수 있나 / 4주 안 범위 / CASE01과의 차이로 비교해 앱 1개와 고칠 기능 1개를 정한다. 고르지 않은 후보와 이유도 남긴다.',) + keep_tail(b)
    b = get('2027-01-16', '18:20')
    sub(b, [('조건(최근 2주 안에 해당 과업 경험, 주 2회 이상 사용)', f'조건({A}를 주 2회 이상 쓰고, 최근 2주 안에 찜 · 이어보기를 써 본 사람)'),
            ('웹툰·OTT 찜 기능 인터뷰 참여자를 찾습니다(40분)', f'{A} 찜 · 이어보기 인터뷰 참여자를 찾습니다(40분)'),
            ('최근 2주 안에 찜 · 이어보기 사용, 주 2회 이상', f'{A} 주 2회 이상 · 최근 2주 안에 찜 · 이어보기 사용')])
    b = get('2027-01-16', '19:30')
    sub(b, [('사전 질문 3개(사용 앱, 빈도, 최근 경험)', f'사전 질문 3개({A} 쓰는 빈도, 주로 보는 장르, 최근 찜 · 이어보기 경험)')])
    b = get('2027-01-18', '10:10')
    sub(b, [('방법(인터뷰 + 실제 앱 사용 관찰)', f'방법({A} 사용자 인터뷰 + {A}를 쓰는 모습 관찰)'),
            ('인터뷰 4~6명 + 앱 사용 장면 녹화', f'{A} 사용자 인터뷰 5~6명 + {A} 사용 장면 녹화'),
            ('최근 2주 안에 찜 · 이어보기 사용, 주 2회 이상', f'{A} 주 2회 이상 · 최근 2주 안에 찜 · 이어보기 사용'), ('1/28~2/3', '1/21~1/27')])
    b = get('2027-01-19', '08:00'); b.title = '비슷한 앱 비교 준비'
    b.steps = (f'{A}를 비슷한 앱 2~3개와 견줘 {A}가 어디서 더 불편한지 찾는 조사다. 주제를 새로 고르는 게 아니다. 리뷰(앱 평점 글)와 직접 해 보는 비교의 차이를 메모한다.',) + keep_tail(b)
    b = get('2027-01-19', '08:30')
    sub(b, [('서비스 3~4개(예: 라프텔·왓챠·넷플릭스·웹툰 앱)에서', f'{A}와 비슷한 앱 2~3개(예: 같은 종류의 OTT · 웹툰 앱)에서'),])
    b = get('2027-01-19', '10:10')
    sub(b, [('| 과업 단계 | 서비스 A | 서비스 B | 서비스 C |', f'| 과업 단계 | {A} | 비슷한 앱 1 | 비슷한 앱 2 |')])
    b = get('2027-01-20', '10:10')
    sub(b, [('“최근에 찜해 둔 작품을 골라 본 날을 앱을 열어 보여 주세요”', f'“최근에 {A}에서 찜해 둔 작품을 골라 본 날을 앱을 열어 보여 주세요”')])
    b = get('2027-01-24', '09:00'); b.title = '비슷한 앱 비교 1장'
    sub(b, [('포트폴리오용 1장으로 정리: 비교한 과업, 서비스별 단계 수, 공통 문제, 아무도 잘 풀지 못한 지점.',
             f'포트폴리오용 1장으로 정리: 비교한 과업, 앱별 단계 수, {A}가 더 불편한 지점, 비슷한 앱도 잘 풀지 못한 지점.')])
    b = get('2027-01-23', '09:00')
    sub(b, [('콘텐츠 앱 두 개를 직접 골라 홈 화면을 캡처한다.', f'{A}와 비슷한 앱 하나의 홈 화면을 캡처한다.')])
    b = get('2027-01-30', '09:00')
    sub(b, [('콘텐츠 앱 두 개를 직접 골라 작품 상세 화면을 캡처한다.', f'{A}와 비슷한 앱 하나의 작품 상세 화면을 캡처한다.'),
            ('| 순서 | 앱 A 상세 | 앱 B 상세 | 내 상세에 쓸 순서 |', f'| 순서 | {A} 상세 | 비슷한 앱 상세 | 리디자인에 쓸 순서 |')])


def week8k(weeks):
    import forms2
    # 1/1 밤 점검: 형진 님 1/1 18:09 .fig(와이어프레임-피드백 후 33장, Prototype 연결 0개)와 최종_1231 그림 4 · 5 · 7을 블록과 한 줄씩 대조.
    def get(d, t):
        return next(b for b in _day(weeks, d).blocks if b.t.startswith(t))
    def put(d, t, form=None, **kw):
        b = get(d, t)
        for k, v in kw.items(): setattr(b, k, v)
        b.purpose_label = '목적'; b.guide = ''
        if form is not None:
            b.form_fix = {}; b.no_out = False
            b.when = f'{d[5:]} {t}#8k'; forms2.FORMS[(d[5:], t + '#8k')] = form
        return b
    def fix(d, t, *pairs):
        b = get(d, t)
        for old, new in pairs:
            hit = False
            for k in ('why', 'note'):
                v = getattr(b, k, '') or ''
                if old in v: setattr(b, k, v.replace(old, new)); hit = True
            if any(isinstance(x, str) and old in x for x in b.steps):
                b.steps = tuple(x.replace(old, new) if isinstance(x, str) else x for x in b.steps); hit = True
            assert hit, (d, t, old)
    PD = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'
    F = '프로젝트 파일 CASE01 › 최종_1231 폴더'

    # ── 1/2 밤 ──
    put('2027-01-02', '19:30', steps=(
        f'① {F}의 4_컴포넌트로_만들것.png대로 header · tab-bar · calendar-week · footer · image-card · add-field 여섯 개를 컴포넌트로 만든다(60분).\n'
        '② 시험 목록 화면 10장의 header · tab-bar · calendar-day-group을 새 컴포넌트로 바꾼다. 10장이 똑같아서 한 번에 바꿀 수 있다(20분).\n'
        '③ component 페이지에 남은 빈 task-section과 옛 card-class 인스턴스를 지운다(10분).',
        'Figma 조작 (따라 하기)\n' + ST(
            ['②', '10장 한 번에 바꾸기', '어디: Figma › design 페이지 ¶ component 페이지의 tab-bar 원본 클릭 → Ctrl+C ¶ 시험 목록-기본 안의 옛 tab-bar 클릭 → Shift를 누른 채 나머지 9장의 tab-bar도 클릭 ¶ 마우스 오른쪽 버튼 → Paste to replace (Ctrl+Shift+R) ¶ header와 calendar-day-group도 같은 방법으로 바꾼다 ¶ 레이어 패널에서 10장의 tab-bar 이름이 보라색이면 성공']),
        '다 된 모습\n그림:f1231_4'),
        out='새 컴포넌트 6개 · 시험 목록 10장 교체', chk='component 페이지에 여섯 개가 있고, 시험 목록 10장의 머리 · 탭 · 날짜 줄이 모두 새 컴포넌트의 인스턴스인가.',
        note='나머지 화면은 제목과 버튼 글자가 서로 달라서 1/3 13:00에 화면별로 바꾼다. 어젯밤 2 · 3번이 덜 끝났으면 그것부터 하고, 못 한 번호는 1/3 21:30에 적는다.')
    put('2027-01-02', '21:10', steps=(
        f'① {F}의 5_이름_정리.png를 열고 button 속성부터 바꾼다. type은 variant, padding은 size(6 · 10 · 12 → small · medium · large), Default는 default다. search-field의 Default도 바꾼다(30분).\n'
        '② Show로 시작하는 켜고 끄는 속성 21개를 소문자 show로 바꾸고, toast · dialog · error-banner의 글자 속성 이름을 표대로 고친다(25분).\n'
        '③ 철자가 틀린 요일 버튼, Frame 1~10 같은 기본 이름, 화면 문구가 그대로 이름이 된 글자 레이어를 고친다(35분).',
        '다 된 모습\n그림:f1231_5'),
        chk='그림 5번의 ‘할 일’ 줄이 모두 끝났고, Ctrl+F로 Frame을 찾았을 때 번호가 붙은 기본 이름이 안 나오는가.',
        note='로고는 이미 logo/teuim으로 바뀌어 있고, status5는 1/1 밤에 지웠으면 넘어간다. 속성 이름을 바꿔도 화면에 쓴 부품은 그대로 따라온다. 화면 Frame 이름(시험 목록-기본 등)은 바꾸지 않는다.')

    # ── 1/3 ──
    put('2027-01-03', '10:40', steps=(
        f'① {F}의 7_마지막_정리.png에서 부품 세 줄을 고친다. 사진추가 칸의 + 아이콘은 icon-size/xxsmall에 연결하고, icon-button small 설명에 “누르는 영역 44 이상”을 적고, card-class의 12/32(금)은 12/04(금)으로 바꾼다(25분).\n'
        '② 사진추가 글자, 사진 번호, ‘매주’가 아직 8px이면 2_글자스타일_어디에_넣나.png 표의 스타일을 넣는다. Inter로 남은 글자도 여기서 없앤다(15분).',
        '다 된 모습\n그림:f1231_7'),
        chk='부품 세 줄이 끝났고, 8px 글자와 Inter가 남지 않았는가.',
        note='그림 7번의 사진 칸과 나머지 화면 줄은 13:00 블록에서 한다. ‘나중’ 표시가 붙은 줄은 오늘 하지 않는다.')
    put('2027-01-03', '13:00', steps=(
        '① 테스트에 쓰는 여섯 장부터 한다. 시험 목록-기본, 시험 추가-기본, 시험 수정-기본, 재시험-추가, 재시험-추가 빠짐, 재시험-수정이다(50분).\n'
        '② 고정 시험 다섯 장, 반 설정 다섯 장, 학생 메뉴-기본을 한다(45분).\n'
        '③ 이미지 편집 네 장과 이미지 크게 보기-기본을 하고, 바꾼 화면을 모두 골라 hex가 남았는지 본다(15분).',
        '화면마다 바꿀 것\n' + T(['화면', '바꿀 것'],
            ['모든 화면', '바탕은 background/default/default. 옛 header · footer는 새 컴포넌트로 바꾸고 제목과 버튼 글자를 다시 적는다'],
            ['시험 목록-기본', '안 올린 반이 한 장도 없으면 카드 하나를 status=danger로 바꾼다'],
            ['시험 추가 · 수정-기본', '회색 칸 세 개는 background/surface/default와 radius/400. 사진 칸은 image-card. ‘다른 날짜’ 버튼은 selected=false. ‘시험 삭제’는 text/danger/default'],
            ['재시험 세 장', '바탕은 background/surface/default. ‘재시험 삭제’는 text/danger/default'],
            ['고정시험-기본 · 쉬는 중 · 미룸', '바탕은 background/surface/default. ‘미뤘어요’ 줄은 toast와 같은 색'],
            ['고정 시험-설정 · 수정', '회색 칸을 흰 카드로 바꾸고, 고른 것만 초록으로 둔다'],
            ['반 설정 다섯 장 · 학생 메뉴', '회색 칸을 흰 카드로, 새 학생 이름 줄은 add-field로 바꾼다. ‘퇴원’은 text/danger/default'],
            ['이미지 편집 · 크게 보기', '도구 버튼은 icon-button large로 맞추고 색을 변수에 연결한다']),
         '다 된 모습 1\n그림:first_8f', '다 된 모습 2\n그림:add_0101', '다 된 모습 3\n그림:class_0101'),
        out='디자인이 들어간 화면 22장', note='여기 22장과 15:10의 상태 화면 11장을 합치면 33장이다. 1/1 낮에 이미 바꾼 화면은 넘어간다. 시간이 모자라면 ①만 끝내고, 못 한 화면 이름은 21:30에 적는다.')
    fix('2027-01-03', '15:10', ('문구는 13:00에', '문구는 17:20에'))
    fix('2027-01-03', '18:20', ('1/3 10:10에 1024', '1/6 10:10에 1024'), ('1/4 테스트 뒤', '1/6 테스트 뒤'))
    fix('2027-01-03', '20:30', ('1/2 저녁에', '1/6 아침에'))

    # ── 1/4 ──
    put('2027-01-04', '08:00', place=PD, title='전체 프로토타입',
        why='화면을 눌러서 넘겨 볼 수 있어야 면접관이 설명 없이도 흐름을 이해한다. 1/6 테스트는 폰 링크로 하고, 이 프로토타입은 사례 페이지에 넣는다.',
        steps=('① 아래 표의 과업 세 길을 잇는다(60분).\n'
         '② 올리기 실패와 사진 안 넣음을 잇고, 취소와 ‹ 버튼은 Back으로 연결한다(30분).\n'
         '③ 폰의 Figma 앱으로 다섯 길을 끝까지 눌러 보고, 끊긴 곳을 고친 뒤 기입표에 적는다(30분).',
         '이을 길\n' + T(['Flow 이름', '누르는 것 → 가는 화면'],
            ['답지 올리기', '시험 목록-기본 ‘＋ 시험 추가’ → 시험 추가-기본 ‘올리기’ → 시험 목록-올리기 완료'],
            ['사진 더 넣기', '시험 목록-올리기 완료의 올린 시험 → 시험 수정-기본 ‘저장’ → 시험 목록-기본'],
            ['재시험 넣기', '시험 목록-올리기 완료 ‘＋재시험’ → 재시험-추가 ‘재시험 추가’ → 시험 목록-재시험 추가(다른 날)'],
            ['올리기 실패', '시험 추가-실패 ‘올리기’ → 시험 목록-올리기 완료'],
            ['사진 안 넣음', '시험 추가-빠짐 ‘사진추가’ → 시험 추가-기본']),
         '다 된 모습\n그림:proto_0104',
         'Figma 조작 (따라 하기)\n' + ST(
            ['①', '화면 잇기', '어디: Figma › design 페이지 › 오른쪽 패널 Prototype 탭 ¶ 시험 목록-기본의 ‘＋ 시험 추가’ 버튼 클릭 → 오른쪽 가장자리 동그라미(+)를 시험 추가-기본 화면까지 끌기 ¶ Trigger 칸 On click · Action 칸 Navigate to · Destination 칸 시험 추가-기본인지 확인 ¶ 재시험-추가로 갈 때만 Action 칸 Navigate to ▾ → Open overlay ¶ 첫 화면 Frame 클릭 → Flow starting point 옆 + → 이름 칸에 답지 올리기 ¶ 화면 사이에 파란 화살표가 보이면 성공'])),
        out='전체 프로토타입 (Flow 5개)', chk='다섯 길이 폰에서 끝까지 눌리는가.',
        note='실패 화면은 버튼 하나에 연결을 하나만 걸 수 있어서 따로 시작하는 Flow로 둔다. 1/3 밤에 화면이 덜 끝났으면 과업 세 길만 먼저 잇는다.',
        form=[forms2.F('전체 경로 확인', ['경로(Flow)', '끝까지 눌리나', '끊긴 곳 · 고친 것'], fixed=['답지 올리기', '사진 더 넣기', '재시험 넣기', '올리기 실패', '사진 안 넣음'], key='fx1')])
    lk = get('2027-01-04', '10:10')
    lk.steps = tuple(x.replace('그림:test_ready_link_done', '그림:link_0104') if isinstance(x, str) else x for x in lk.steps)
    fix('2027-01-04', '10:10', ('① 아래 요청문을 채팅에 보낸다(5분).', '① design 페이지의 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본 · 재시험-추가 · 시험 목록-올리기 완료를 PNG로 내보내 아래 요청문과 함께 채팅에 보낸다(5분).'),
        ('② 받은 링크를 내 폰에서 열어 과업 3개를', '② 받은 링크를 내 폰에서 열어 안 올린 반에 답지 올리기, 올린 시험에 사진 더 넣기, 재시험 넣기를'))
    put('2027-01-04', '22:00', steps=(
        '① 아래 정리에서 틀린 것만 고친다(10분).\n'
        '② 기입표에 주차마다 시간이 넘친 블록과 못 끝낸 것을 적는다. 기억나는 것만 한두 줄이면 된다(25분).\n'
        '③ ‘사례에 쓸 결정’ 두 줄을 앱 ‘주간 회고’에 옮겨 적고, 내 말로 고친다(20분).',
        '다 된 모습\n그림:weekly_0104'),
        why='밀린 네 주를 한 번에 닫는다. 끝낸 일은 미리 정리해 뒀으니 형진 님만 아는 것만 적는다.', out='5~8주차 주간 기록',
        place='루틴 앱 › 주간 회고 (결정 두 줄은 포트폴리오 › 사례 페이지 › 9 해결안)', note='1/3 밤에 화면이 덜 끝났으면 이 칸은 남은 화면에 먼저 쓰고, 기록은 1/9 14:10 주간 기록 때 같이 적는다.',
        form=[forms2.F('주간 기록', ['항목', '내용'], fixed=['5주차 넘친 블록 · 못 끝낸 것', '6주차 넘친 블록 · 못 끝낸 것', '7주차 넘친 블록 · 못 끝낸 것', '8주차 넘친 블록 · 못 끝낸 것', '못 끝낸 것을 언제 할지'], key='out')])

    # ── 옮긴 블록에 남은 옛 날짜 (1/6 이후) ──
    b = get('2027-01-06', '08:00'); b.t = '08:00-10:00'   # 배포된 시간 그대로 둔다(밤 점검은 시간을 안 바꿈). 09:00 블록과 겹치는 것은 보고에 제안
    b.note = ((getattr(b, 'note', '') or '') + ' 이 블록은 50분이면 끝난다. 09:00부터는 중간 자체 점검을 한다.').strip()
    fix('2027-01-06', '08:00', ('19:00 자체 점검', '09:00 자체 점검'))
    fix('2027-01-06', '09:00', ('1/3 09:00 전체 다듬기', '1/10 19:00 전체 다듬기'))
    fix('2027-01-06', '13:30', ('1/5 · 1/6에 고칠', '1/7 · 1/8에 고칠'))
    fix('2027-01-07', '08:00', ('1/4 디자인 테스트', '1/6 디자인 테스트'))
    fix('2027-01-09', '17:30', ('1/5 앱 반영 요청', '1/7 앱 반영 요청'))
    fix('2027-01-09', '19:10', ('검증표 최종(1/7)', '검증표 최종(1/8)'))
    fix('2027-01-12', '08:00', ('1/8 이후', '1/11 이후'))


# ───────────── 1/1 밤 형진 님: 4/26 지원 · 늦어도 5/10 (week8l) ─────────────
def week8l(weeks):
    # 일정 승인(1/1 23:16 "일정 자체는 괜찮아 보인다"). CASE02 앱은 1/13~1/17 확인 뒤 확정, CASE03 앱 미정 → [고른 앱].
    # 2/1 이후를 3주 늘린다: CASE02 +2주(2/8 · 3/1 주 새로), CASE03 +1주(3/29 주 새로), 지원 4/26, 마지막 선 5/10.
    import datetime as dt, re
    from model import Day, Week
    D = lambda d: _day(weeks, d)
    def get(d, t):
        for b in D(d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def keep(b, d):
        if not getattr(b, 'when', ''): b.when = f'{d[5:]} {b.t[:5]}'
        return b
    def take(d, t):
        b = keep(get(d, t), d); D(d).blocks.remove(b); return b
    def new(t, title, steps, out, chk, why, date, bid, place):
        b = _new(t, '제작', title, [], steps, out, chk, why, date)
        b.purpose_label = '목적'; b.place = place; b.no_out = True; b.guide = ''; b.bid = bid
        return b
    def spare(t, date):
        b = _new(t, '점검', '여유 (밀린 블록 하기)', [], [
            '오늘 할 일: 앞에서 밀린 블록이 있으면 한다 → 없으면 지금 만드는 사례에서 가장 약한 화면 하나를 골라 다듬는다.\n'
            '왜: 1/1에 지원을 4/26으로 미루면서 완성도를 높이려고 만든 칸이다. 일정이 밀리면 여기서 받는다.'],
            '밀린 블록 결과물', '밀린 블록이 없어졌는가.', '일정이 밀릴 때를 위한 여유.', date)
        b.no_out = True; b.bid = f'w8l{date[5:7]}{date[8:]}{t[:2]}'; return b
    P1 = '포트폴리오 › CASE01 사례 페이지'
    P2 = '포트폴리오 › CASE02 사례 페이지'
    P3 = '포트폴리오 › CASE03 사례 페이지'
    SP = '1/1 지원 4/26안으로 옮겼다.'

    # ── 1. CASE01 가까운 날 ──
    w56 = take('2027-01-04', '22:00'); w56.t = '21:10-22:10'; w56.note = ((w56.note or '') + ' 1/4 밤에 개발자 확인을 넣어서 1/10 밤으로 옮겼다.').strip()
    D('2027-01-10').blocks.append(w56)
    D('2027-01-04').blocks.append(new('22:00-22:30', '개발자 가족에게 디자인 먼저 보여 주기', (
        '① 1/4 아침에 만든 프로토타입을 폰이나 PC로 보여 주고, 화면마다 “지금 앱 코드로 만들 수 있나, 어려운 곳은?”만 묻는다(20분).\n'
        '② 어렵다고 한 것만 메모에 적는다. 고칠 방법은 1/5 명세 블록에서 정한다(10분).\n'
        '가족분이 오늘 안 되면 1/5 밤 같은 시간에 한다.',
        '다 된 모습\n그림:dev_0104'),
        '개발자 확인 메모', '어렵다고 한 곳이 메모에 있는가.',
        '1/9에 처음 보여 주면 출시까지 이틀뿐이라 고칠 시간이 없다. 먼저 보여 주고 1/9에는 고친 것만 다시 본다.', '2027-01-04', 'w8l01', P1))
    prep = get('2027-01-05', '10:10')
    prep.steps = tuple(x.replace('걸린 시간 · 헷갈린 곳', '걸린 시간 · 화면 수 · 헷갈린 곳') if isinstance(x, str) else x for x in prep.steps)
    spec = get('2027-01-05', '08:00')
    spec.steps = tuple(x.replace('가족 중 개발자에게 명세를 30분 리뷰받을 시간을 잡는다(이번 주 안, 블록 밖 시간이어도 된다).',
                                 '1/4 밤 개발자 확인 메모에서 어렵다고 한 곳을 명세에 먼저 반영한다.') if isinstance(x, str) else x for x in spec.steps)
    cr = get('2027-01-06', '08:00'); cr.t = '08:00-09:00'
    tst = get('2027-01-06', '13:30')
    tst.steps = tuple((x.replace('③ 끝나면', '③ 과업마다 걸린 시간(초)과 거친 화면 수를 기록 칸에 적는다.\n④ 끝나면') if isinstance(x, str) and '③ 끝나면' in x else x) for x in tst.steps)
    D('2027-01-09').blocks.append(new('20:20-20:50', '개발자 가족과 고친 것 다시 확인', (
        '① 1/4 메모에서 어렵다고 한 곳을 어떻게 고쳤는지 실제 앱(반영본)으로 보여 준다(20분).\n'
        '② 표의 ‘다시 본 결과’ 칸을 채운다. 안 된 것은 1/11 ‘출시 직후 남은 수정’으로 넘긴다(10분).',
        '다 된 모습\n그림:dev_0109'),
        '다시 확인 표', '1/4에 들은 것마다 결과가 있는가.', '출시 전에 개발자와 맞춘 기록이 사례의 협업 장면이 된다.', '2027-01-09', 'w8l02', P1))

    # ── 2. CASE01 결과 · 사례 페이지는 측정(1/11~1/22)이 끝난 뒤로 ──
    res = take('2027-01-12', '10:10'); lim = take('2027-01-15', '08:00')
    D('2027-01-12').blocks.append(new('10:10-11:00', '개발자 확인 기록 1장', (
        '① 1/4 · 1/9 메모를 채팅에 붙이고 “개발자가 말한 것 · 내가 바꾼 것 · 결과 세 칸 표로 정리해 줘. 내용은 바꾸지 마”라고 보낸다(10분).\n'
        '② 표를 보고 빠진 결과를 채우고, 고치기 전후 화면 두 장을 옆에 둔다(40분).',
        '다 된 모습\n그림:devlog_0112'),
        '개발자 확인 표 1장', '바꾼 것마다 이유와 결과가 있는가.', '신입 공고에서 자주 보는 “개발자와 협업한 경험”을 보여 주는 장면이다.', '2027-01-12', 'w8l03', P1))
    D('2027-01-15').blocks.append(new('08:00-09:00', '선생님 의견으로 바꾼 과정 1장', (
        '① 시트 인터뷰 기록(12/18 · 1/6 줄)에서 선생님이 한 말 중 화면을 바꾸게 한 말을 3개 고른다(15분).\n'
        '② 말 · 바꾼 것 · 바꾼 뒤를 한 줄씩 표로 적고, 바꾸기 전후 화면을 옆에 둔다(45분).',
        '다 된 모습\n그림:teacher_0115'),
        '선생님 의견 표 1장', '말마다 날짜와 바꾼 화면이 있는가.', '“사용자 말을 듣고 무엇을 바꿨나”를 한 장으로 보여 준다.', '2027-01-15', 'w8l04', P1))
    D('2027-01-15').blocks.append(spare('09:00-10:00', '2027-01-15'))
    r14 = take('2027-01-25', '22:00'); res.t = '22:00-23:00'; res.note = ((res.note or '') + ' 측정(1/11~1/22)이 끝난 뒤에 쓰려고 1/12에서 옮겼다(1/1 형진 님 승인).').strip()
    D('2027-01-25').blocks.append(res)
    r15 = take('2027-01-27', '22:00')
    D('2027-01-27').blocks.append(new('22:00-23:00', 'CASE01 사례에 두 장 넣기', (
        '① 1/12 개발자 표와 1/15 선생님 표를 사례의 ③ 무엇을 했나와 ④ 결과 사이에 넣는다(40분).\n'
        '② 한 장마다 설명을 두 줄로 줄인다(20분).',
        '다 된 모습\n그림:c01_two_0127'),
        '두 장이 들어간 사례 페이지', '두 장 모두 설명이 두 줄 안인가.', '과정이 보여야 결과 숫자를 믿는다.', '2027-01-27', 'w8l05', P1))
    lim.t = '15:10-17:10'; lim.note = ((lim.note or '') + ' 측정이 끝난 뒤에 쓰려고 1/15에서 옮겼다(1/1 형진 님 승인).').strip()
    D('2027-01-30').blocks.append(lim)
    D('2027-01-31').blocks.append(new('16:00-17:00', 'CASE01 사례 마지막 점검', (
        '① 첫 화면 맨 위 결과 숫자가 1/22까지 잰 값인지 전후 비교 탭과 맞춘다(20분).\n'
        '② 처음 보는 사람에게 30초 보여 주고 “무슨 프로젝트였나요?”를 묻는다. 답이 첫 줄과 다르면 첫 문장을 고친다(20분).\n'
        '③ 학생 · 선생님 실명이 없는지 본다(20분).',
        '다 된 모습\n그림:c01_last_0131'),
        '마무리된 CASE01 사례 페이지', '결과 숫자 · 30초 답 · 실명 세 가지를 확인했는가.', 'CASE01을 여기서 닫아야 CASE02에 온전히 들어간다.', '2027-01-31', 'w8l06', P1))

    # ── 3. CASE02 1/13 · 1/15 = 지금 화면 확인 → 앱 정하기 ──
    c13 = get('2027-01-13', '22:00'); c13.title = '후보 앱 지금 화면 저장 · 막히는 곳 찾기'
    c13.steps = ('① 후보 앱(1/1 기준 투썸하트가 유력)에서 고칠 기능을 직접 해 보고, 화면마다 캡처한다. 기프티콘이면 받은 것 등록 → 쓰러 가서 찾기까지(30분).\n'
                 '② 막힌 곳마다 캡처 옆에 한 줄 적는다. 다른 후보가 있으면 같은 방법으로 하나 더 한다(30분).', '다 된 모습\n그림:c02_check_0113')
    c15 = get('2027-01-15', '22:00'); c15.title = '2~3명에게 확인하고 [고른 앱] 정하기'
    c15.steps = ('① 주변 2~3명에게 같은 과업을 시키고 막힌 곳과 걸린 시간을 적는다(1/14 · 1/15 근무 전후 틈에 해 두고, 여기서 정리한다).\n'
                 '② 리뷰를 셌을 때 이 불만이 몇 번째로 많은지, 더 큰 불만을 안 고른 이유를 한 줄씩 적는다.\n'
                 '③ 이용자 수는 숫자 · 기준 월 · 집계한 곳 · 기사 링크를 같이 적는다. 그다음 [고른 앱]과 고칠 기능 1개를 정하고, 안 고른 후보와 이유도 남긴다.', '다 된 모습\n그림:c02_pick_0115')
    for b in (c13, c15): b.note = '1/1 형진 님: CASE02 · 03 구성을 다시 정함. 앱은 이 확인 뒤에 정한다.'

    # ── 4. 2/1 이후 3주 늘리기 ──
    for n in (25, 26, 27):
        st = dt.date(2027, 4, 19) + dt.timedelta(days=7 * (n - 25))
        weeks.append(Week(n, '', '', '', [], [Day((st + dt.timedelta(i)).isoformat(), '', []) for i in range(7)], phase='E'))
    W = {w.n: w for w in weeks}
    snap = {n: dict(title=W[n].title, goal=W[n].goal, hire=W[n].hire, outputs=W[n].outputs, fig=W[n].fig, phase=W[n].phase,
                    days=[(d.date, d.title, [keep(b, d.date) for b in d.blocks]) for d in W[n].days]) for n in range(15, 25)}
    slots = {15: 'A', 16: 15, 17: 16, 18: 'B', 19: 17, 20: 18, 21: 19, 22: 'C', 23: 20, 24: 21, 25: 22, 26: 23, 27: 24}
    def shift(s):   # 옛 날짜 → 새 날짜
        d = dt.date.fromisoformat(s)
        if s < '2027-02-08': return d
        return d + dt.timedelta(days=7 if s <= '2027-02-21' else 14 if s <= '2027-03-14' else 21)
    def fix_dates(b):
        def rep(m):
            mo, da = int(m.group(1)), int(m.group(2))
            try: od = dt.date(2027, mo, da)
            except ValueError: return m.group(0)
            nd = shift(od.isoformat())
            return f'{nd.month}/{nd.day}' if nd != od else m.group(0)
        rx = re.compile(r'(?<![\d/.])([234])/(\d{1,2})(?![\d/])')
        for a in ('title', 'out', 'chk', 'note', 'why'):
            v = getattr(b, a, '')
            if isinstance(v, str) and v: setattr(b, a, rx.sub(rep, v))
        b.steps = tuple(rx.sub(rep, x) if isinstance(x, str) else x for x in b.steps)
    for n, src in slots.items():
        w = W[n]
        if src in ('A', 'B', 'C'):
            for d in w.days: d.blocks = []
            continue
        s = snap[src]
        w.title, w.goal, w.hire, w.outputs, w.fig, w.phase = s['title'], s['goal'], s['hire'], s['outputs'], s['fig'], s['phase']
        for d, (od, tt, bl) in zip(w.days, s['days']):
            d.title = tt; d.blocks = bl
            if od != d.date:
                for b in bl: fix_dates(b)
    W[27].goal = '여유 주 — 지원을 시작한 뒤 밀린 블록과 연습을 한다. 5/10까지는 꼭 지원한다.'

    # 4/12 주(→ 5/3 주)로 보냈던 연습 9개를 늘어난 주로 데려오고 그 자리는 다시 여유 칸
    def pull(date, t):
        b = get(date, t); D(date).blocks.remove(b); D(date).blocks.append(spare(b.t, date)); return b
    pr = [pull('2027-05-03', '08:00'), pull('2027-05-03', '10:10'), pull('2027-05-04', '08:00'), pull('2027-05-04', '10:10'),
          pull('2027-05-05', '08:00'), pull('2027-05-05', '10:10'), pull('2027-05-06', '08:00'), pull('2027-05-06', '10:10'), pull('2027-05-07', '08:00')]
    ref, q1, q4, q5, q6, q7, t5, rec2, msg = pr
    for b in pr + [r14, r15]: b.note = ((b.note or '') + ' ' + SP).strip()

    def put(date, *items):
        d = D(date)
        for it in items: d.blocks.append(it)
    def mvp(b, t, date): b.t = t; return b
    def weekly(date, bid):
        b = _new('14:10-15:00', '점검', '주간 기록', [], ['실제 걸린 시간 · 넘친 블록 · 못 끝낸 것 · 다음 주에 준비할 것 세 줄을 적는다.', '다 된 모습\n그림:weekly_8l'],
                 '주간 기록', '세 줄을 적었는가.', '늘어난 주에도 기록이 있어야 사례 회고가 이어진다.', date)
        b.bid = bid; return b
    def reviewer(date, bid, what, place):
        return new('10:10-11:00', '계속 봐 줄 분에게 보여 주기 (주 1회)', (
            f'① 지금까지 만든 {what}을 같은 분에게 보여 주고 “어디서 멈칫했나요?” 하나만 묻는다(20분).\n'
            '② 들은 말과 바꿀 것을 한 줄씩 적는다. 바로 고칠 수 있는 것은 여기서 고친다(30분).\n'
            '이분은 마지막 Maze 시험에는 넣지 않는다.', '다 된 모습\n그림:c_reviewer'),
            '주 1회 확인 메모', '들은 말마다 바꿀 것이 있는가.', '만드는 동안 같은 사람이 자주 봐야 큰 실수를 일찍 잡는다.', date, bid, place)

    # A주 2/8~2/14: CASE02 안 두 개 정리 · 연습
    put('2027-02-08', mvp(ref, '08:00-10:00', ''), reviewer('2027-02-08', 'w8l10', '선택안 와이어', P2), mvp(r14, '22:00-23:00', ''))
    put('2027-02-09', new('08:00-09:00', '안 두 개와 버린 이유 1장', (
        '① 2/6 A · B 비교와 선택 기록을 채팅에 붙이고 “무엇을 바꿨나 · 테스트에서 본 것 · 결정 세 줄 표로 정리해 줘”라고 보낸다(10분).\n'
        '② 버린 안도 화면 한 장씩 옆에 두고, 버린 이유를 테스트에서 본 것으로 한 줄 적는다(50분).',
        '다 된 모습\n그림:c02_drop'),
        '안 두 개 비교 1장', '버린 이유가 테스트 결과로 적혀 있는가.', '신입 포트폴리오에서 “왜 이 안인가”를 가장 많이 묻는다.', '2027-02-09', 'w8l11', P2),
        spare('09:00-10:00', '2027-02-09'), mvp(q1, '10:10-11:00', ''), spare('22:00-23:00', '2027-02-09'))
    put('2027-02-10', mvp(q4, '08:00-10:00', ''), mvp(q5, '10:10-11:00', ''), mvp(r15, '22:00-23:00', ''))
    put('2027-02-11', mvp(q6, '08:00-10:00', ''), mvp(q7, '10:10-11:00', ''), spare('22:00-23:00', '2027-02-11'))
    put('2027-02-12', spare('08:00-10:00', '2027-02-12'), spare('10:10-11:00', '2027-02-12'))
    put('2027-02-13', spare('09:00-11:00', '2027-02-13'), spare('13:00-14:00', '2027-02-13'), weekly('2027-02-13', 'w8l12'))
    put('2027-02-14', spare('09:00-11:00', '2027-02-14'), spare('13:00-15:00', '2027-02-14'))

    # B주 3/1~3/7: CASE02 Clueify · Maze 전후 비교 (Maze는 3월 테스트 1개)
    put('2027-03-01', new('08:00-09:00', 'Clueify 7일 체험 시작 · AI 예측 받기', (
        '① Clueify 7일 체험을 시작하고, 고친 화면 3장(핵심 과업 화면)을 올린다(20분).\n'
        '② AI가 예측한 것마다 맞다 · 아니다 · 보류를 고르고 이유를 한 줄 적는다. 체험은 3/7에 끝나니 결제 전 해지를 달력에 적는다(40분).',
        '다 된 모습\n그림:c02_clueify'),
        'Clueify 예측 메모', '예측마다 내 판단이 있는가.', 'AI 예측은 참고용이다. 사람 테스트(Maze) 전에 빠르게 거르는 데만 쓴다.', '2027-03-01', 'w8l20', P2),
        new('09:00-10:00', 'Maze 전후 비교 테스트 만들기', (
        '① Maze에 바꾼 뒤 Figma 프로토타입을 연결하고, 1/13에 해 본 것과 같은 과업 2개와 성공 화면을 넣는다(40분).\n'
        '② 끝 질문은 “어디가 제일 헷갈렸나요?” 하나만 넣고 내 폰으로 한 번 끝까지 해 본다(20분).',
        '다 된 모습\n그림:c_maze_make'),
        'Maze 테스트 링크', '과업 2개가 끝까지 되는가.', '바꾸기 전(1/13 · 1/15 확인)과 같은 과업이어야 전후를 견줄 수 있다.', '2027-03-01', 'w8l21', P2),
        reviewer('2027-03-01', 'w8l22', '고해상도 화면 전체', P2), mvp(t5, '22:00-23:00', ''))
    put('2027-03-02', new('08:00-08:30', 'Maze 링크 보내기 (3~5명)', (
        '① [고른 앱]을 써 본 적 있는 3~5명에게 링크를 보낸다. 주 1회 봐 주는 분은 빼고 보낸다(20분).\n② 3/4 밤까지 해 달라고 적고, 보낸 사람 수를 메모한다(10분).',
        '다 된 모습\n그림:c_maze_make'),
        '보낸 사람 메모', '3명 이상에게 보냈는가.', '마지막 전후 비교 숫자를 얻는다.', '2027-03-02', 'w8l23', P2),
        spare('08:30-10:00', '2027-03-02'), mvp(rec2, '10:10-11:00', ''), spare('22:00-23:00', '2027-03-02'))
    put('2027-03-03', mvp(msg, '08:00-10:00', ''), spare('10:10-11:00', '2027-03-03'), spare('22:00-23:00', '2027-03-03'))
    put('2027-03-04', spare('08:00-10:00', '2027-03-04'), spare('10:10-11:00', '2027-03-04'), spare('22:00-23:00', '2027-03-04'))
    put('2027-03-05', new('08:00-10:00', 'Maze 결과로 전후 비교표', (
        '① Maze 결과에서 과업 성공 · 걸린 시간 · 헤맨 화면 수를 바꾸기 전 기록(1/13 · 1/15)과 나란히 적는다(40분).\n'
        '② 숫자마다 사람 수와 잰 방법을 붙이고, 헷갈렸다는 답을 세 줄로 묶는다(40분).\n③ 고칠 것 세 개를 고른다(40분).',
        '다 된 모습\n그림:c_maze_result'),
        '전후 비교표 · 고칠 것 3개', '숫자마다 사람 수가 있는가.', '대표 사례의 결과 숫자다.', '2027-03-05', 'w8l24', P2),
        spare('10:10-11:00', '2027-03-05'))
    put('2027-03-06', new('09:00-11:00', 'Maze 결과로 고치기', (
        '① 3/5에 고른 세 개를 Figma에서 고친다. 고치기 전 화면은 PNG로 먼저 내보낸다(100분).\n② 고친 화면을 프로토타입에 다시 연결한다(20분).',
        '다 된 모습\n그림:c_maze_result'),
        '고친 화면', '세 개 모두 고쳤는가.', '결과를 보고 바꾼 것까지 있어야 사례가 닫힌다.', '2027-03-06', 'w8l25', P2),
        spare('13:00-14:00', '2027-03-06'), weekly('2027-03-06', 'w8l26'))
    put('2027-03-07', spare('09:00-11:00', '2027-03-07'), spare('13:00-15:00', '2027-03-07'))

    # C주 3/29~4/4: CASE03 개발자 가족 리뷰 · Maze 준비 (Maze는 4월 테스트 1개, 4/5 주 테스트 때 보낸다)
    put('2027-03-29', new('08:00-09:00', '개발자 가족에게 CASE03 화면 보여 주기', (
        '① [CASE03 앱] 오류 상태 화면(실패 · 반영 늦음 등)을 보여 주고 “실제로 앱이 이 이유를 알 수 있나?”만 묻는다(30분).\n② 들은 말과 바꿀 것을 한 줄씩 적는다(30분).',
        '다 된 모습\n그림:c03_family'),
        '가족 리뷰 메모', '상태마다 들은 말이 있는가.', '오류 안내는 개발이 실제로 알 수 있는 정보만큼만 보여 줄 수 있다.', '2027-03-29', 'w8l30', P3),
        spare('09:00-10:00', '2027-03-29'), reviewer('2027-03-29', 'w8l31', 'CASE03 상태 화면', P3), spare('22:00-23:00', '2027-03-29'))
    put('2027-03-30', new('08:00-10:00', '가족 리뷰 반영', (
        '① 3/29 메모에서 바꿀 것을 Figma · 눌리는 화면에 반영한다. 고치기 전 화면은 PNG로 남긴다(100분).\n② 바꾼 것을 메모 표 세 번째 칸에 적는다(20분).',
        '다 된 모습\n그림:c03_family'),
        '반영한 화면 · 메모', '바꿀 것마다 반영 여부가 있는가.', '사례에 “개발 제약을 보고 바꾼 것”으로 들어간다.', '2027-03-30', 'w8l32', P3),
        spare('10:10-11:00', '2027-03-30'), spare('22:00-23:00', '2027-03-30'))
    put('2027-03-31', spare('08:00-10:00', '2027-03-31'), spare('10:10-11:00', '2027-03-31'))
    put('2027-04-01', new('08:00-09:00', 'CASE03 Maze 마지막 시험 만들기', (
        '① 4월 테스트 1개로 Maze에 눌리는 화면을 연결하고, 오류 상황 과업 2개와 성공 화면을 넣는다(40분).\n'
        '② 내 폰으로 끝까지 해 보고, 4/5 테스트 날 대면 테스트와 같이 3~5명에게 보낼 준비를 한다(20분).',
        '다 된 모습\n그림:c_maze_make'),
        'Maze 테스트 링크', '과업 2개가 끝까지 되는가.', 'CASE02는 3월, CASE03은 4월에 Maze를 써야 무료로 둘 다 할 수 있다.', '2027-04-01', 'w8l33', P3),
        spare('09:00-10:00', '2027-04-01'), spare('10:10-11:00', '2027-04-01'), spare('22:00-23:00', '2027-04-01'))
    put('2027-04-02', spare('08:00-10:00', '2027-04-02'), spare('10:10-11:00', '2027-04-02'))
    put('2027-04-03', spare('09:00-11:00', '2027-04-03'), spare('13:00-14:00', '2027-04-03'), weekly('2027-04-03', 'w8l34'))
    put('2027-04-04', spare('09:00-11:00', '2027-04-04'), spare('13:00-15:00', '2027-04-04'))

    WT = {15: ('CASE02 · 안 두 개 정리 · 연습', '안 두 개와 버린 이유를 한 장으로 남기고, 밀린 연습과 여유로 완성도를 채운다.', [('안 두 개 비교 1장', '버린 이유가 테스트 결과로 적혀 있는가')]),
          18: ('CASE02 · AI 예측과 Maze 전후 비교', 'Clueify로 빠르게 거르고, Maze 3~5명으로 바꾸기 전후를 숫자로 견준 뒤 고친다.', [('전후 비교표', '숫자마다 사람 수와 잰 방법')]),
          22: ('CASE03 · 개발자 리뷰와 Maze 준비', '개발자 가족에게 오류 상태를 보여 주고 고친 기록을 남기고, 4월 Maze 시험을 만든다.', [('가족 리뷰 메모', '상태마다 들은 말과 반영 여부')])}
    for n, (tt, gl, ou) in WT.items():
        W[n].title, W[n].goal, W[n].hire, W[n].outputs, W[n].phase = tt, gl, gl, ou, ('C' if n < 20 else 'D')
        for d in W[n].days: d.title = tt.split('·', 1)[-1].strip()
    for w in weeks:   # 구간 표시: CASE02 12~19주 · CASE03 20~23주 · 마무리 24주~
        if w.n >= 12: w.phase = 'C' if w.n <= 19 else 'D' if w.n <= 23 else 'E'
    for w in weeks:
        if w.n >= 11:
            for d in w.days: d.blocks.sort(key=lambda b: b.t)
    for d_ in ('2027-01-04', '2027-01-06', '2027-01-09', '2027-01-10', '2027-01-12', '2027-01-15', '2027-01-25', '2027-01-27', '2027-01-30', '2027-01-31'):
        D(d_).blocks.sort(key=lambda b: b.t)


# ───────────── 1/1 밤 형진 님: CASE01 운영 방식 바뀜 → 테스트 과업 · 결과 확인 방법 (week8m) ─────────────
def week8m(weeks):
    # 각 선생님이 시험을 직접 내고 채점 → 형진 님이 답지 올림을 직접 세기 어려움. 첫 화면은 전체 반 현황(내 반만 보기 안 씀).
    # 날짜와 블록 수는 그대로, 어긋나는 글만 고친다.
    D = lambda d: _day(weeks, d)
    def get(d, t):
        for b in D(d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def sub(b, old, new):
        hit = [i for i, x in enumerate(b.steps) if isinstance(x, str) and old in x]
        assert hit, (b.title, old)
        b.steps = tuple(x.replace(old, new) if isinstance(x, str) else x for x in b.steps)
    NOTE = '1/1 형진 님: 선생님마다 시험을 직접 관리하게 되어 테스트 과업과 결과 확인 방법을 바꿨다.'
    T1 = '1 답지를 안 올린 반을 찾아서 올려 보세요'
    T2 = '2 ○○반 학부모에게 보낼 오늘 시험 내용을 찾아보세요'

    ln = get('2027-01-04', '10:10')
    ln.steps = ('① design 페이지의 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본 · 재시험-추가 · 시험 목록-올리기 완료를 PNG로 내보내 아래 요청문과 함께 채팅에 보낸다(5분).\n'
                '② 받은 링크 두 개(새 화면 · 예전 화면)를 내 폰에서 열어 1/6 과업 두 개(안 올린 반 찾아 올리기, ○○반 오늘 시험 내용 찾기)를 끝까지 해 보고, Figma와 다른 곳을 적어 다시 요청한다(45분).',
                ln.steps[1].replace('학생 이름은 예시 이름으로, 문자 보내기는 막아 줘.', '학생 이름은 예시 이름으로, 문자 보내기는 막아 줘. 예전 화면과 비교할 수 있게 지금 실제 앱 그대로인 링크도 같은 ROOM으로 하나 더 만들어 줘.'),
                ln.steps[2])
    assert '하나 더' in ln.steps[1]
    dev = get('2027-01-04', '22:00')
    sub(dev, '② 어렵다고 한 것만', '② “앱 기록에서 시험별로 답지를 올렸는지와 올린 시각을 개수로 뽑을 수 있나? 학생 정보는 빼고”도 묻고 답을 적는다.\n③ 어렵다고 한 것만')
    dev.chk = '어렵다고 한 곳과 앱 기록을 뽑을 수 있는지가 메모에 있는가.'
    pr = get('2027-01-05', '10:10')
    pr.steps = (f'① E · A 선생님께 1/6 13:30에 10분씩 부탁한다(5분).\n② 과업 2개를 휴대폰 메모에 적는다. {T1} · {T2}. ○○반은 그날 시험을 본 반으로 정한다(15분).\n'
                '③ 시트 인터뷰 기록 탭 42행 아래 빈 줄에 기록 칸(과업 · 화면(예전 · 새) · 걸린 시간 · 헤맨 횟수 · 화면 수 · 한 말)을 만든다. 새 탭은 만들지 않는다(20분).', pr.steps[-1])
    tst = get('2027-01-06', '13:30')
    tst.steps = ('① 화면 설명 없이 메모의 과업 1 · 2를 그대로 읽는다. 시간이 되면 예전 화면과 새 화면을 둘 다 시키고, 두 분의 순서는 서로 반대로 한다(E 예전 → 새, A 새 → 예전).\n'
                 '② 보는 동안 돕지 않는다. 과업마다 걸린 시간(초), 헤맨 횟수(5초 넘게 멈추거나 되돌아간 수), 거친 화면 수를 적는다. 막혀서 2분이 지나면 도와드리고 ‘도움 받음’으로 적는다.\n'
                 '③ 자기 반을 못 찾고 헤맸으면 따로 표시한다. 내 반을 맨 위로 올리거나 표시할지는 1/7에 검토한다.\n'
                 '④ 끝나면 “어디가 제일 헷갈리셨어요?” 한 가지만 묻는다.', tst.steps[-1])
    rs = get('2027-01-06', '22:00')
    sub(rs, '과업별로 도움 없이 끝낸 분, 멈춘 곳, 한 말을 표로 만들고,', '과업별로 예전 화면과 새 화면의 걸린 시간 · 헤맨 횟수 · 화면 수를 나란히 놓고, 자기 반을 못 찾고 헤맨 일과 한 말을 표로 만들고,')

    ten = get('2027-01-10', '09:00')
    sub(ten, '| ④ 결과 | 전후 비교 표 · 최종 화면 |', '| ④ 결과 | 1/6 테스트 예전 vs 새 화면 · 출시 후 2주 기록 · 최종 화면 |')
    rel = get('2027-01-11', '08:00')
    rel.steps = ('바뀐 기능을 원장님께 한 번 보여 드리고 실제 사용을 시작한다.',
                 '출시 뒤 확인 방법을 정한다. 선생님마다 시험을 직접 내서 답지 올림을 내가 세기 어려워졌으니, 1/4 개발자 가족 답대로 앱 기록(시험별 답지 등록 여부 · 시각, 학생 정보 없이 개수만)을 먼저 쓴다. 앱 기록을 못 뽑으면 어떻게 할지는 아직 정하지 않았다.',
                 '어디서: 메모장\n| 확인 방법 | 언제 | 누가 |\n| 1/6 선생님 테스트(예전 vs 새 화면) | 이미 함 · 주된 전후 비교 | 나 |\n| 앱 기록 개수 | 1/11~1/22 | 개발자 가족에게 부탁 (못 뽑으면 미정) |\n| 선생님께 쉬워졌는지 · 불편한 점 묻기 | 1/25 근무 중 | 나 |')
    cmp_ = get('2027-01-11', '10:10')
    cmp_.steps = ('1/6 선생님 테스트의 예전 화면 vs 새 화면 결과를 주된 전후 비교로 정리한다. 두 분뿐이니 퍼센트 대신 “2명 기준”으로 적는다.',
                  '예전 기록(시험 31개 중 11개 안 올라옴)은 예전 운영 방식 때 숫자다. 출시 후 숫자와 바로 비교하지 않고 “운영 방식이 바뀌었다”를 함께 적는다. 재지 않은 숫자는 만들지 않는다.',
                  cmp_.steps[-1])
    ms = get('2027-01-12', '08:00')
    ms.steps = ('출시 첫 근무 주의 확인: 개발자 가족에게 1/11부터의 앱 기록(시험별 답지 등록 여부 · 올린 시각, 학생 정보 없이 개수만)을 부탁한다. 못 뽑는다고 하면 그렇게 적고, 어떻게 할지는 채팅에서 정한다(아직 안 정함).',
                '근무 중 선생님이 새 화면을 쓰다 멈춘 곳이 보이면 시각과 장면만 메모한다. 따로 잰 숫자로 만들지 않는다.')
    ms.title = '측정 · 앱 기록 부탁'

    TBL_O = '| ④ 결과 — 출시 전 → 후 숫자 + 잰 방법 · 날 수 | 전후 비교 탭 B · C열 · 10행 기록한 날 |'
    TBL_N = '| ④ 결과 — 1/6 테스트(예전 vs 새 화면) + 출시 후 2주 기록 + 선생님 답. 예전 숫자(31개 중 11개)와 바로 비교하지 않음 | 인터뷰 기록 42행 아래 · 앱 기록 · 1/25 메모 |'
    for d_, t_ in (('2027-01-13', '08:00'), ('2027-01-13', '10:10'), ('2027-01-14', '08:00'), ('2027-01-14', '10:10'), ('2027-01-25', '22:00')):
        sub(get(d_, t_), TBL_O, TBL_N)
    r25 = get('2027-01-25', '22:00')
    r25.steps = ('① 오늘 근무 중 E · A 선생님께 “바뀐 뒤 쉬워졌나요? 불편한 점이 남았나요?”를 묻고 답을 그대로 적는다(출시 2주 뒤).\n'
                 '② 사례의 ④ 결과를 쓴다. 1/6 테스트 예전 vs 새 화면, 앱 기록(뽑았으면), 선생님 답 순서로, 숫자마다 잰 방법과 사람 수를 붙인다.', '다 된 모습\n그림:c01_result_0125') + tuple(r25.steps[1:])
    lim = get('2027-01-30', '15:10')
    lim.steps = ('좋아진 것 / 안 바뀐 것 / 새로 생긴 문제 / 아직 모르는 것을 근거와 함께 적는다.',
                 '측정의 한계를 한 단락으로 쓴다. 초안: “운영 방식이 중간에 바뀌어 전후 수치를 직접 비교하기는 어려웠다. 대신 선생님 2명의 테스트와 출시 후 2주 기록으로 확인했다.” 실제 결과에 맞게 고친다.',
                 '비교한 안과 버린 이유(내 반만 보기 → 전체 반 현황)는 형진 님 초안 문장을 ③ 무엇을 했나에 넣는다.') + tuple(lim.steps[1:])
    last = get('2027-01-31', '16:00')
    sub(last, '① 첫 화면 맨 위 결과 숫자가 1/22까지 잰 값인지 전후 비교 탭과 맞춘다(20분).',
        '① 결과가 실제로 잰 것(1/6 테스트 · 앱 기록 · 선생님 답)만인지, 예전 숫자(31개 중 11개)와 바로 비교한 문장이 없는지 본다(20분).')
    for b in (ln, dev, pr, tst, rs, rel, cmp_, ms, r25, lim, last):
        b.note = ((getattr(b, 'note', '') or '') + ' ' + NOTE).strip()


# ───────────── 1/1 밤 형진 님 "최신 일정으로 · CASE01 세부 일정대로" → 1/2~1/31 CASE01 대조 (week8n) ─────────────
def week8n(weeks):
    D = lambda d: _day(weeks, d)
    def get(d, t):
        for b in D(d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def sub(b, old, new):
        assert any(isinstance(x, str) and old in x for x in b.steps), (b.title, old)
        b.steps = tuple(x.replace(old, new) if isinstance(x, str) else x for x in b.steps)
    NOTE = '1/1 밤 CASE01 세부 일정 대조로 고쳤다.'
    done = []
    # 1/3 리뷰어 질문: 형진 님 '화면에서 확인할 것'
    rv = get('2027-01-03', '20:30')
    sub(rv, '답지를 안 올린 반이 바로 보이는지, ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않는지가 가장 궁금해요.',
        '반마다 오늘 시험 이름과 답지를 올렸는지가 눌러 보지 않아도 보이는지, ‘시험 추가’와 톱니(반 설정)가 헷갈리지 않는지가 가장 궁금해요.'); done.append(rv)
    lc = get('2027-01-03', '21:30')
    sub(lc, '1/4 밤 한 칸(22~23시)에 끝날 양이면', '1/4 밤 개발자 확인 뒤 남는 30분(22:30~23:00)에 끝날 양이면'); done.append(lc)
    # 1/4 프로토타입: 1/6 과업 2가 어느 길인지
    pro = get('2027-01-04', '08:00')
    sub(pro, '③ 폰의 Figma 앱으로 다섯 길을 끝까지 눌러 보고,', '③ 1/6 과업 2(○○반 오늘 시험 내용 찾기)는 ‘사진 더 넣기’ 길의 앞부분(올린 시험 열기)과 같다. 폰의 Figma 앱으로 다섯 길을 끝까지 눌러 보고,'); done.append(pro)
    # 1/5 명세: 개발자에게 물을 때 = 1/9
    sp = get('2027-01-05', '08:00')
    sub(sp, '명세에 먼저 반영한다. 물을 것:', '명세에 먼저 반영한다. 1/9 밤 다시 확인 때 물을 것:'); done.append(sp)
    # 1/7: 없는 U5 테스트 · 옛 시각
    f7 = get('2027-01-07', '08:00')
    f7.steps = ('① 1/6 문제 목록에서 심각도 4 · 3부터 고칠 방법을 정하고 Figma에서 고친다. 새 기능은 늘리지 않는다.',
                '② 자기 반을 못 찾고 헤맨 분이 있었으면, 내 반을 맨 위로 올리기와 내 반 표시 중 무엇이 나은지 여기서 정한다(1/1 형진 님).',
                '고칠 때마다 수정 전 캡처 → 수정 후 캡처 → 근거 테스트 번호를 한 프레임에 둔다 → 사례 페이지의 수정 전후 그림이 된다.',
                '수정 전후 프레임 이름: ‘수정-번호 전’ · ‘수정-번호 후’ (예: 수정-03 전). 근거 테스트 번호는 Frame [틀] 아래 body/small 스타일 글자로')
    done.append(f7)
    r7 = get('2027-01-07', '10:10')
    sub(r7, '① 오늘 10:10에 고른 방법을 아래 요청문에 넣어 보낸다. 오후 U5에서 새로 나온 큰 문제도 같이 넣는다(15분).', '① 오늘 08:00에 고른 방법을 아래 요청문에 넣어 보낸다(15분).')
    sub(r7, '[10:10에 고른 방법 붙여 넣기]', '[08:00에 고른 방법 붙여 넣기]'); done.append(r7)
    # 1/9 주간 기록: 출시 전이다
    w9 = get('2027-01-09', '14:10')
    sub(w9, '실제 시간, 출시 후 문의·문제.', '실제 시간, 반영본 확인(1/8)에서 나온 문제.'); done.append(w9)
    # 기존 데이터 안전 확인은 출시(1/11) 전으로: 1/14 → 1/9 21:00
    sf = get('2027-01-14', '22:00'); D('2027-01-14').blocks.remove(sf)
    if not getattr(sf, 'when', ''): sf.when = '01-14 22:00'
    sf.t = '21:00-22:00'; D('2027-01-09').blocks.append(sf); done.append(sf)
    y = _new('22:00-23:00', '점검', '여유 (밀린 블록 하기)', [], [
        '오늘 할 일: 앞에서 밀린 블록이 있으면 한다 → 없으면 CASE01 사례에서 가장 약한 화면 하나를 골라 다듬는다.\n'
        '왜: 기존 데이터 안전 확인을 출시 전(1/9)으로 옮겨 생긴 칸이다.'], '밀린 블록 결과물', '밀린 블록이 없어졌는가.', '일정이 밀릴 때를 위한 여유.', '2027-01-14')
    y.no_out = True; y.bid = 'w8n01'; D('2027-01-14').blocks.append(y)
    # 1/11 첫날 관찰: 숫자로 만들지 않는다
    ob = get('2027-01-11', '13:30')
    sub(ob, '멈춘 곳 · 걸린 시간을 메모한다.', '멈춘 곳과 한 말만 메모한다. 따로 잰 숫자로 만들지 않는다.'); done.append(ob)
    # 1/13 사례 앞부분 · 탐색과 선택: 바뀐 운영 방식 · 버린 안
    a13 = get('2027-01-13', '08:00')
    sub(a13, '끝에 내 역할 한 줄(직접 한 것 / AI 도움 구분).', '문제 단락 끝에 “1월부터 선생님마다 시험을 직접 내고 채점하게 됐다” 한 줄을 넣는다. 끝에 내 역할 한 줄(직접 한 것 / AI 도움 구분).'); done.append(a13)
    s13 = get('2027-01-13', '10:10')
    sub(s13, '고른 안을 그림 1장과 설명 3줄로(결정 기록 18행).', '고른 안을 그림 1장과 설명 3줄로(결정 기록 18행). 비교한 안과 버린 이유(내 반만 보기 → 전체 반 현황)는 형진 님 1/1 초안 문장을 그대로 넣는다.'); done.append(s13)
    # 1/17 반영: 보완 목록 날짜
    fb = get('2027-01-17', '13:00')
    sub(fb, '2/28 이후 보완 목록에 넣는다', '보완 목록에 넣는다(3/15 주부터 평일 첫 시간 ‘대표 사례 보완’에서 한다)'); done.append(fb)
    for b in done: b.note = ((getattr(b, 'note', '') or '') + ' ' + NOTE).strip()
    for d_ in ('2027-01-09', '2027-01-14'): D(d_).blocks.sort(key=lambda b: b.t)


# ───────────── 1/1 밤 CASE01 Figma 점검: 1/6 전에 꼭 고칠 것 3개 (week8o) ─────────────
def week8o(weeks):
    D = lambda d: _day(weeks, d)
    def get(d, t):
        for b in D(d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def sub(b, old, new):
        assert any(isinstance(x, str) and old in x for x in b.steps), (b.title, old)
        b.steps = tuple(x.replace(old, new) if isinstance(x, str) else x for x in b.steps)
    b = _new('12:00-12:50', '제작', '1/6 전에 꼭 고칠 것 3개', [], (
        '① status-badge 원본에서 올림 · 안 올림 글자가 서로 바뀐 것을 고치고, 시험 목록 카드에 배지를 넣는다. 올린 카드에 남은 재시험 글자와 시험 없음 버튼을 지운다(25분).\n'
        '② 시험 목록-기본의 카드 세 개 반 이름과 학생 수를 서로 다르게 바꾼다(10분).\n'
        '③ calendar-day에 selected Variant(선택된 모습)를 만들고 오늘 날짜 칸에 넣는다(15분).',
        '다 된 모습\n그림:fix3_0103'),
        out='고친 화면', chk='세 가지 모두 전후 그림처럼 됐는가.', why='1/6 테스트 과업 두 개가 시험 목록 화면에서 일어난다. 반 이름이 같거나 배지가 바뀌어 있으면 테스트 결과를 믿을 수 없다.', when_date='2027-01-03')
    b.purpose_label = '목적'; b.place = '포트폴리오 › 사례 페이지 › 11 디자인 · 개발 전달'; b.no_out = True; b.guide = ''; b.bid = 'w8o01'
    D('2027-01-03').blocks.append(b)
    lc = get('2027-01-03', '21:30'); lc.t = '21:30-22:00'
    lc.steps = (lc.steps[0] + '\n③ 지금 .fig를 채팅에 올린다. 이 파일로 새 화면 폰 링크를 만든다(10분).',) + tuple(lc.steps[1:])
    ln = get('2027-01-04', '10:10')
    sub(ln, '② 받은 링크 두 개(새 화면 · 예전 화면)를', '② 1/3 밤 올린 .fig로 만든 새 화면 링크와 예전 화면 링크를 받아')
    pr = get('2027-01-05', '10:10')
    sub(pr, '새 탭은 만들지 않는다(20분).', '새 탭은 만들지 않는다(20분).\n④ 리허설: 새 화면 링크와 예전 화면 링크로 과업 두 개를 내가 한 번씩 해 본다. 안 되는 곳은 채팅에 바로 알린다(10분).')
    for x in (lc, ln, pr): x.note = ((getattr(x, 'note', '') or '') + ' 1/1 밤 Figma 점검(1/6 전 고칠 것 3개 · 새 화면 링크)으로 고쳤다.').strip()
    D('2027-01-03').blocks.sort(key=lambda b: b.t)


# ───────────── 1/2 밤 점검: 1/3 · 1/4 (week8p) ─────────────
def week8p(weeks):
    D = lambda d: _day(weeks, d)
    def get(d, t):
        for b in D(d).blocks:
            if b.t.startswith(t): return b
        raise KeyError((d, t))
    def sub(b, old, new):
        assert any(isinstance(x, str) and old in x for x in b.steps), (b.title, old)
        b.steps = tuple(x.replace(old, new) if isinstance(x, str) else x for x in b.steps)
    # 1/3 12:00 꼭 고칠 것 3개: 전후 그림 · 정확한 부품 이름
    f = get('2027-01-03', '12:00')
    f.steps = (
        '① status-badge 원본에서 서로 바뀐 글자를 고친다(danger는 안 올림, success는 ✓ 올림). card-class의 danger · success · retest 원본에서 student-count 바로 뒤에 배지를 넣고, success 원본에 남은 ‘재시험’ 글자(Frame 1)를 지우고 ‘시험 없음’ 버튼을 숨긴다(25분).\n'
        '② 시험 목록-기본의 카드 세 개를 ABC 5명, BCD 4명, CDE 6명으로 바꾼다(10분).\n'
        '③ calendar-day에 state=default · selected Variant를 만든다. selected는 바탕 background/brand/default, 글자 text/on-brand/default로 하고, 지금 보고 있는 날짜 칸에 넣는다(15분).',
        '다 된 모습\n그림:fix3b_0103')
    f.note = '1/2에 물어본 요일 · 날짜 줄은 파일에 이미 있는 calendar-day(한 칸)와 어젯밤 만든 calendar-week(한 줄)다. 답에 나온 date-cell · date-strip은 같은 것을 부른 다른 이름이니 새로 만들지 않는다. 다른 화면의 카드는 15:10 표에서 바꾼다.'
    # 1/3 13:00 화면 바꾸기 1: 1/2 전체 디자인 그림
    a = get('2027-01-03', '13:00')
    sub(a, '안 올린 반이 한 장도 없으면 카드 하나를 status=danger로 바꾼다', '카드 세 장은 12:00에 고친 그대로 두고, 바탕과 검색칸 색만 맞춘다')
    a.steps = tuple(x for x in a.steps if not x.startswith('다 된 모습')) + ('다 된 모습\n그림:all_0102',)
    a.why = '1/6 테스트 과업 두 개가 시험 목록 · 시험 추가 · 시험 수정 화면에서 일어난다. 그래서 이 화면부터 끝낸다.'
    a.note = a.note + ' 로고를 바꾸려면 component 페이지 logo/teuim 안의 icon/teuim을 골라 Fill 이미지를 1/2에 받은 트임로고_선명_2048.png로 바꾼다.'
    # 1/3 15:10 카드 상태 표: 배지를 넣으면 잘못 나오는 카드 전부
    s = get('2027-01-03', '15:10')
    t0 = [x for x in s.steps if x.startswith('카드 상태를 바꿀 곳')][0]
    sub(s, t0, '카드 상태를 바꿀 곳 (시험이 없는 반인데 ✓ 올림으로 나오는 카드)\n| 화면 | 바꿀 것 |\n'
        '| 시험 목록-올리기 완료 | BCD 카드는 status=success → danger |\n'
        '| 시험 목록-재시험 추가(다른 날) · 재시험 삭제 | BCD 카드는 status=success → danger |\n'
        '| 시험 목록-재시험 추가(같은 날) | BCD 카드는 status=success → danger, 맨 위 ABC 재시험 카드는 status=success → retest |\n'
        '| 시험 목록-시험 삭제 완료 | ABC · BCD 카드는 status=success → danger |')
    sub(s, '카드 상태를 아래 표처럼 맞춘다(50분)', '카드 상태를 아래 표처럼 바꾼다(50분)')
    s.note = '문구는 17:20에 다듬으니 여기서는 색과 자리만 맞춘다. 카드 상태는 1/1 18:09 Figma 파일에서 확인한 것이라, 이미 고쳤으면 넘어간다.'
    # 1/3 17:20: 50분 블록인데 할 일이 60분
    c = get('2027-01-03', '17:20')
    sub(c, '직접 본 화면만 쓴다(15분)', '직접 본 화면만 쓴다(10분)'); sub(c, '고치기 전후를 적는다(35분)', '고치기 전후를 적는다(30분)')
    # 1/3 21:30: 링크 요청을 .fig와 같이 보낸다
    l = get('2027-01-03', '21:30')
    sub(l, '③ 지금 .fig를 채팅에 올린다. 이 파일로 새 화면 폰 링크를 만든다(10분).',
        '③ 지금 .fig를 ‘CASE01 Figma 디자인 이어서 하기’ 채팅에 올리고 아래 요청문을 같이 보낸다. 내일 10:10에 링크를 받는다(10분).')
    l.steps = (l.steps[0],
        '그대로 붙여 넣을 요청문\n“올린 .fig대로 1/6 선생님 테스트용 폰 링크를 두 개 만들어 줘. 하나는 teuim 실제 앱(index.html)을 복사해서 색 · 글자 · 간격 · 배지를 .fig대로 바꾼 새 화면이고, 하나는 지금 실제 앱 그대로인 예전 화면이야. 기능은 둘 다 그대로 둬. '
        '저장하는 곳(ROOM)은 실제 앱과 다르게 하고, 두 링크끼리도 서로 나눠 줘. 한쪽에서 올린 답지가 다른 쪽에 보이면 안 돼. 반은 ABC · BCD · CDE 예시로 넣고, BCD는 오늘 시험과 답지가 올라가 있고 CDE는 안 올린 상태로 시작하게 해 줘. '
        '다음 분이 하기 전에 처음 상태로 되돌리는 방법도 알려 줘. 학생 이름은 예시 이름으로, 문자 보내기는 막아 줘. 실제 앱 파일과 실제 기록은 건드리지 마.”') + tuple(l.steps[1:])
    l.out = '남은 양 메모 · 정한 것 · 링크 요청'
    l.chk = '1/11 그대로인지 1/15로 미룰지 정했고, .fig와 요청문을 보냈는가.'
    l.note = '화면이 덜 끝났어도 .fig는 오늘 올린다. 시험 목록-기본 · 시험 추가-기본 · 시험 수정-기본 · 시험 목록-올리기 완료만 끝나 있으면 1/6 과업 두 개를 해 볼 수 있다.'
    # 1/4 08:00
    p = get('2027-01-04', '08:00')
    sub(p, '① 아래 표의 과업 세 길을 잇는다(60분).', '① 아래 표에서 답지 올리기, 사진 더 넣기, 재시험 넣기 세 길을 잇는다(60분).')
    sub(p, '② 올리기 실패와 사진 안 넣음을 잇고,', '② 올리기 실패와 사진 안 넣음 두 길을 잇고,')
    sub(p, '③ 1/6 과업 2(○○반 오늘 시험 내용 찾기)는 ‘사진 더 넣기’ 길의 앞부분(올린 시험 열기)과 같다. 폰의 Figma 앱으로', '③ 폰의 Figma 앱으로')
    p.note = '실패 화면은 버튼 하나에 연결을 하나만 걸 수 있어서 따로 시작하는 Flow로 둔다. 1/3 밤에 화면이 덜 끝났으면 ①의 세 길만 먼저 잇는다.'
    # 1/4 10:10: 요청은 1/3 밤에 보냈으니 받아서 확인
    k = get('2027-01-04', '10:10')
    k.title = '테스트 링크 받아서 확인하기'
    k.steps = (
        '① 어젯밤 .fig를 올린 채팅에서 새 화면 링크와 예전 화면 링크를 받아 내 폰에서 연다. 아직 없으면 1/3 21:30 블록의 요청문을 다시 보낸다(5분).\n'
        '② 링크마다 과업 두 개를 끝까지 해 본다. 과업 1은 답지를 안 올린 반을 찾아서 올리기, 과업 2는 BCD반의 오늘 시험 내용 찾기다(25분).\n'
        '③ 새 화면에서 Figma와 다른 곳을 캡처해 같은 채팅에 보내고, 고친 링크를 다시 연다(20분).',
        '다 된 모습\n그림:link2_0104')
    k.out = '1/6에 쓸 링크 두 개'
    k.chk = '내 폰에서 과업 두 개가 두 링크 모두 끝까지 되고, 실제 앱에는 연습 답지가 안 보이는가.'
    k.note = '고친 링크가 늦게 오면 1/5 10:10 리허설에서 다시 확인한다.'
    # 1/4 22:00
    v = get('2027-01-04', '22:00')
    sub(v, '① 1/4 아침에 만든 프로토타입을', '① 오늘 08:00에 이은 프로토타입을'); sub(v, '만 묻는다(20분).', '만 묻는다(15분).')
    sub(v, '도 묻고 답을 적는다.', '도 묻고 답을 적는다(5분).')

import random
import streamlit as st

st.set_page_config(
    page_title="도형 탐정단: 사라진 암호 조각 찾기",
    page_icon="🕵️",
    layout="wide",
)

# ===== 디자인 & 가독성 고정 CSS =====
st.markdown(
    """
<style>
header[data-testid="stHeader"] {
    background: transparent !important;
    height: 0px !important;
    visibility: hidden !important;
}
.stApp {
    background-color: #F4ECD8 !important;
    background-image:
        radial-gradient(rgba(139, 94, 60, 0.08) 1.2px, transparent 1.2px),
        linear-gradient(to right, rgba(139, 94, 60, 0.05) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(139, 94, 60, 0.05) 1px, transparent 1px) !important;
    background-size: 24px 24px, 48px 48px, 48px 48px !important;
    color: #1E293B !important;
}
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 1.2rem !important;
    max-width: 1060px !important;
}
h1, h2, h3, h4, p, span, label, div {
    color: #1E293B;
}
.home-card {
    background: #FFFDF7;
    border: 2.5px solid #1E3A5F;
    border-top: 10px solid #1E3A5F;
    border-radius: 18px;
    padding: 24px 30px;
    box-shadow: 0 10px 24px rgba(30, 58, 95, 0.12);
}
.home-badge {
    display: inline-block;
    background: #D97706;
    color: #FFFFFF !important;
    font-weight: 800;
    font-size: 13px;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 10px;
}
.home-title {
    font-size: 28px;
    font-weight: 900;
    color: #1E3A5F !important;
    margin: 0 0 12px 0;
}
.briefing-box {
    background: #FEF9E7;
    border-left: 5px solid #D97706;
    padding: 12px 16px;
    border-radius: 8px;
    font-size: 15px;
    line-height: 1.65;
    color: #334155 !important;
}
.top-bar {
    background: linear-gradient(90deg, #1E3A5F 0%, #2C5282 100%);
    color: #FFFFFF !important;
    padding: 10px 18px;
    border-radius: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 4px 10px rgba(30, 58, 95, 0.16);
    border: 1.5px solid #D97706;
}
.top-bar span {
    color: #FFFFFF !important;
    font-weight: 700;
    font-size: 15px;
}
.map-progress {
    background: #FFFDF7;
    border: 1.5px solid #D6C3A5;
    border-radius: 10px;
    padding: 7px 14px;
    margin: 8px 0 10px 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 14px;
    font-weight: 700;
    color: #78350F !important;
}
.mission-box {
    background: #FFFBEB;
    border: 2px solid #D97706;
    border-left: 8px solid #D97706;
    border-radius: 12px;
    padding: 12px 18px;
    margin-bottom: 10px;
}
.mission-label {
    font-size: 13px;
    font-weight: 800;
    color: #B45309 !important;
    margin-bottom: 3px;
}
.mission-text {
    font-size: 19px;
    font-weight: 800;
    color: #1E293B !important;
}
.shape-card {
    background: #FFFDF9;
    border: 2px solid #C8B69E;
    border-radius: 14px;
    padding: 8px;
    text-align: center;
    margin-bottom: 6px;
    box-shadow: 0 4px 10px rgba(92, 64, 51, 0.08);
}
.result-card {
    background: #FFFDF7;
    border-radius: 18px;
    padding: 32px 36px;
    text-align: center;
    box-shadow: 0 12px 28px rgba(30, 58, 95, 0.14);
    margin-top: 12px;
}
.stRadio > label {
    font-weight: 800 !important;
    font-size: 16px !important;
    color: #1E3A5F !important;
}
.stRadio div[role="radiogroup"] label p {
    font-size: 15px !important;
    font-weight: 700 !important;
    color: #1E293B !important;
}
div.stButton > button {
    background-color: #1E3A5F !important;
    color: #FFFFFF !important;
    border: 1.5px solid #1E3A5F !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 0.48rem 0.9rem !important;
}
div.stButton > button:hover {
    background-color: #D97706 !important;
    border-color: #B45309 !important;
    color: #FFFFFF !important;
}
div.stButton > button p {
    color: #FFFFFF !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# ===== 일러스트 SVG (들여쓰기 없이 한 줄로 구성해 깨짐 방지) =====
DETECTIVE_BANNER_SVG = (
    '<svg viewBox="0 0 560 140" style="width:100%; max-height:140px; display:block; margin:0 auto 14px auto; border-radius:12px; background:linear-gradient(135deg, #1E3A5F 0%, #2C5282 100%);">'
    '<path d="M 40 112 Q 130 28, 230 88 T 420 62 T 520 104" fill="none" stroke="#F59E0B" stroke-width="3" stroke-dasharray="7,7" opacity="0.75"/>'
    '<g transform="translate(492, 92)" stroke="#FBBF24" stroke-width="4.5" stroke-linecap="round"><line x1="-10" y1="-10" x2="10" y2="10"/><line x1="10" y1="-10" x2="-10" y2="10"/></g>'
    '<g transform="translate(55, 24)"><polygon points="0,10 82,0 92,80 10,90" fill="#FEF3C7" stroke="#D97706" stroke-width="3"/><polygon points="22,28 46,28 46,64 34,64 34,40 22,40" fill="#3B82F6" stroke="#1E3A5F" stroke-width="2"/><circle cx="70" cy="22" r="6" fill="#EF4444"/></g>'
    '<g transform="translate(235, 14)"><ellipse cx="45" cy="34" rx="44" ry="10" fill="#B45309"/><path d="M 15 32 Q 45 -2, 75 32 Z" fill="#D97706"/><rect x="17" y="25" width="56" height="7" rx="3" fill="#1E293B"/><circle cx="45" cy="60" r="23" fill="#FDE68A"/><circle cx="37" cy="57" r="3" fill="#1E293B"/><circle cx="53" cy="57" r="3" fill="#1E293B"/><path d="M 38 67 Q 45 73, 52 67" fill="none" stroke="#1E293B" stroke-width="2.5" stroke-linecap="round"/><path d="M 18 86 Q 45 76, 72 86 L 82 114 L 8 114 Z" fill="#92400E"/><g transform="translate(76, 58)"><line x1="14" y1="14" x2="30" y2="30" stroke="#78350F" stroke-width="7" stroke-linecap="round"/><circle cx="0" cy="0" r="19" fill="#E0F2FE" fill-opacity="0.78" stroke="#F59E0B" stroke-width="5"/></g></g>'
    '<g transform="translate(405, 28)"><rect x="0" y="14" width="56" height="52" rx="8" fill="#475569" stroke="#F59E0B" stroke-width="3"/><circle cx="28" cy="40" r="11" fill="#FBBF24" stroke="#1E293B" stroke-width="2.5"/><circle cx="28" cy="40" r="4" fill="#1E293B"/></g>'
    '</svg>'
)

# ===== 4학년 수준 비대칭 다각형 5종 =====
SHAPES = {
    "ㄱ자 모양": [(-1, 2), (1, 2), (1, -1), (0, -1), (0, 1), (-1, 1)],
    "직각삼각형": [(-1, -1), (1, -1), (-1, 2)],
    "깃발 모양": [(-1, -2), (0, -2), (0, 0), (2, 1), (-1, 2)],
    "계단 모양": [(-1, -2), (2, -2), (2, -1), (1, -1), (1, 0), (0, 0), (0, 2), (-1, 2)],
    "화살표 집 모양": [(-1, -1), (2, -1), (2, 0), (1, 0), (1, 1), (0, 2), (-1, 1)],
}

TARGET_SCORE = 6
MAX_LIVES = 3


def transform_shape(pts, op):
    if op == "오른쪽으로 2칸 밀기":
        return [(x + 2, y) for x, y in pts]
    if op == "왼쪽으로 2칸 밀기":
        return [(x - 2, y) for x, y in pts]
    if op == "위쪽으로 2칸 밀기":
        return [(x, y + 2) for x, y in pts]
    if op == "아래쪽으로 2칸 밀기":
        return [(x, y - 2) for x, y in pts]
    if op in ("오른쪽으로 뒤집기", "왼쪽으로 뒤집기"):
        return [(-x, y) for x, y in pts]
    if op in ("위쪽으로 뒤집기", "아래쪽으로 뒤집기"):
        return [(x, -y) for x, y in pts]
    if op in ("시계 방향으로 90° 돌리기", "시계 반대 방향으로 270° 돌리기"):
        return [(y, -x) for x, y in pts]
    if op in ("시계 방향으로 180° 돌리기", "시계 반대 방향으로 180° 돌리기"):
        return [(-x, -y) for x, y in pts]
    if op in ("시계 방향으로 270° 돌리기", "시계 반대 방향으로 90° 돌리기"):
        return [(-y, x) for x, y in pts]
    if op in ("시계 방향으로 360° 돌리기", "시계 반대 방향으로 360° 돌리기"):
        return list(pts)
    return list(pts)


def shape_signature(pts):
    return tuple(sorted(pts))


def render_svg(pts, size=164, fill="#3B82F6", stroke="#1E3A5F"):
    pad = 10
    grid_px = size - pad * 2
    step = grid_px / 8.0

    def to_px(x, y):
        return pad + (x + 4) * step, pad + (4 - y) * step

    lines = []
    for i in range(9):
        pos = pad + i * step
        sw = "1.4" if i == 4 else "0.8"
        col = "#94A3B8" if i == 4 else "#CBD5E1"
        lines.append(
            f'<line x1="{pos:.1f}" y1="{pad}" x2="{pos:.1f}" y2="{size - pad}" stroke="{col}" stroke-width="{sw}" />'
        )
        lines.append(
            f'<line x1="{pad}" y1="{pos:.1f}" x2="{size - pad}" y2="{pos:.1f}" stroke="{col}" stroke-width="{sw}" />'
        )

    poly_points = " ".join(f"{to_px(x, y)[0]:.1f},{to_px(x, y)[1]:.1f}" for x, y in pts)
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
        f'style="display:block; margin:0 auto; background:#FFFFFF; border-radius:8px;">'
        + "".join(lines)
        + f'<polygon points="{poly_points}" fill="{fill}" fill-opacity="0.84" stroke="{stroke}" stroke-width="2.4" stroke-linejoin="round" />'
        + "</svg>"
    )


STAGE1_OPS = [
    "오른쪽으로 2칸 밀기",
    "왼쪽으로 2칸 밀기",
    "위쪽으로 2칸 밀기",
    "아래쪽으로 2칸 밀기",
    "오른쪽으로 뒤집기",
    "왼쪽으로 뒤집기",
    "위쪽으로 뒤집기",
    "아래쪽으로 뒤집기",
]

ROTATE_OPS = [
    "시계 방향으로 90° 돌리기",
    "시계 방향으로 180° 돌리기",
    "시계 방향으로 270° 돌리기",
    "시계 방향으로 360° 돌리기",
    "시계 반대 방향으로 90° 돌리기",
    "시계 반대 방향으로 180° 돌리기",
    "시계 반대 방향으로 270° 돌리기",
    "시계 반대 방향으로 360° 돌리기",
]


def new_question(stage):
    shape_name = random.choice(list(SHAPES.keys()))
    base_pts = SHAPES[shape_name]

    if stage == "1단계":
        target_op = random.choice(STAGE1_OPS)
        distractor_pool = STAGE1_OPS + ["시계 방향으로 90° 돌리기", "시계 방향으로 180° 돌리기"]
    else:
        target_op = random.choice(ROTATE_OPS) if random.random() < 0.65 else random.choice(STAGE1_OPS)
        distractor_pool = ROTATE_OPS + STAGE1_OPS

    answer_pts = transform_shape(base_pts, target_op)
    used_sigs = {shape_signature(answer_pts)}
    choices = [{"pts": answer_pts, "op": target_op, "is_correct": True}]

    shuffled_pool = distractor_pool[:]
    random.shuffle(shuffled_pool)
    for op in shuffled_pool:
        if len(choices) == 4:
            break
        cand_pts = transform_shape(base_pts, op)
        sig = shape_signature(cand_pts)
        if sig not in used_sigs:
            used_sigs.add(sig)
            choices.append({"pts": cand_pts, "op": op, "is_correct": False})

    random.shuffle(choices)
    st.session_state.question = {
        "shape_name": shape_name,
        "base_pts": base_pts,
        "target_op": target_op,
        "choices": choices,
    }
    st.session_state.solved = False
    st.session_state.feedback = None


def start_game(stage):
    st.session_state.stage = stage
    st.session_state.score = 0
    st.session_state.lives = MAX_LIVES
    st.session_state.celebrated = False
    st.session_state.last_error = ""
    st.session_state.page = "quiz"
    new_question(stage)


def get_rank(score):
    if score >= 6:
        return "🏆 전설의 명탐정"
    if score >= 3:
        return "🔎 정식 탐정"
    return "🐣 견습 탐정"


# ===== 세션 상태 초기화 =====
for key, default in [
    ("page", "home"),
    ("stage", "1단계"),
    ("score", 0),
    ("lives", MAX_LIVES),
    ("question", None),
    ("solved", False),
    ("feedback", None),
    ("celebrated", False),
    ("last_error", ""),
]:
    if key not in st.session_state:
        st.session_state[key] = default


# ===== 화면 1: 홈 (표지 & 단계 선택) =====
if st.session_state.page == "home":
    _, mid, _ = st.columns([0.8, 2.8, 0.8])
    with mid:
        home_html = (
            '<div class="home-card">'
            + DETECTIVE_BANNER_SVG
            + '<div class="home-badge">🗺️ 초등 4학년 1학기 · 평면도형의 이동</div>'
            + '<div class="home-title">🕵️ 도형 탐정단: 사라진 암호 조각 찾기</div>'
            + '<div class="briefing-box">'
            + '<b>[긴급 사건 브리핑]</b><br>'
            + '악당이 비밀 금고의 암호 조각을 <b>밀고, 뒤집고, 돌려</b> 숨겨 놓았습니다!<br>'
            + f'주어진 <b>기회 {MAX_LIVES}번(❤️❤️❤️)</b> 안에 <b>진짜 암호 조각 {TARGET_SCORE}개</b>를 모두 찾아 금고를 열어 주세요.'
            + '</div></div>'
        )
        st.markdown(home_html, unsafe_allow_html=True)
        st.write("")
        stage_choice = st.radio(
            "🎯 탐정 훈련 단계를 선택하세요",
            [
                "1단계: 밀기·뒤집기 기초 훈련",
                "2단계: 돌리기(90°·180°·270°·360°) 포함 실전 암호 해독",
            ],
            index=0 if st.session_state.stage == "1단계" else 1,
        )
        st.write("")
        if st.button("🕵️ 수사 시작하기", use_container_width=True, key="start_btn"):
            chosen = "1단계" if stage_choice.startswith("1단계") else "2단계"
            start_game(chosen)
            st.rerun()


# ===== 화면 2: 사건 해결 (성공 페이지) =====
elif st.session_state.page == "success":
    if not st.session_state.celebrated:
        st.balloons()
        st.session_state.celebrated = True

    _, mid, _ = st.columns([0.9, 2.6, 0.9])
    with mid:
        hearts = "❤️" * st.session_state.lives + "🤍" * (MAX_LIVES - st.session_state.lives)
        stage_label = "1단계 (밀기·뒤집기)" if st.session_state.stage == "1단계" else "2단계 (돌리기 포함)"
        success_html = (
            '<div class="result-card" style="border:3px solid #16A34A; border-top:12px solid #16A34A;">'
            '<div style="font-size:56px; margin-bottom:6px;">🔓🏆✨</div>'
            '<div style="font-size:28px; font-weight:900; color:#14532D !important; margin-bottom:8px;">사건 해결! 비밀 금고가 열렸습니다!</div>'
            '<div style="font-size:16px; color:#334155 !important; margin-bottom:18px;">'
            f'<b>{stage_label}</b>의 사라진 암호 조각 <b>{TARGET_SCORE}개</b>를 모두 완벽하게 해독했어요!'
            '</div>'
            '<div style="background:#DCFCE7; border-radius:12px; padding:14px; font-weight:700; color:#14532D !important; margin-bottom:10px;">'
            f'🏅 최종 계급: 전설의 명탐정 &nbsp;|&nbsp; 🧩 해독한 암호: {TARGET_SCORE}/{TARGET_SCORE} &nbsp;|&nbsp; 남은 기회: {hearts}'
            '</div></div>'
        )
        st.markdown(success_html, unsafe_allow_html=True)
        st.write("")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🔄 같은 단계 다시 도전하기", use_container_width=True, key="retry_success"):
                start_game(st.session_state.stage)
                st.rerun()
        with c2:
            if st.button("🏠 홈으로 (단계 바꾸기)", use_container_width=True, key="home_success"):
                st.session_state.page = "home"
                st.rerun()


# ===== 화면 3: 수사 실패 (기회 3번 모두 소진) =====
elif st.session_state.page == "fail":
    _, mid, _ = st.columns([0.9, 2.6, 0.9])
    with mid:
        fail_html = (
            '<div class="result-card" style="border:3px solid #DC2626; border-top:12px solid #DC2626;">'
            '<div style="font-size:54px; margin-bottom:6px;">🚨🔒</div>'
            '<div style="font-size:28px; font-weight:900; color:#991B1B !important; margin-bottom:8px;">수사 실패! 기회를 모두 사용했어요</div>'
            '<div style="font-size:16px; color:#334155 !important; margin-bottom:14px;">'
            f'지금까지 모은 암호 조각: <b>{st.session_state.score} / {TARGET_SCORE}개</b><br>'
            '도형의 방향을 차근차근 다시 떠올리며 처음부터 도전해 볼까요?'
            '</div>'
            f'<div style="background:#FEE2E2; border-radius:12px; padding:12px; font-size:14px; font-weight:700; color:#7F1D1D !important;">'
            f'{st.session_state.last_error}'
            '</div></div>'
        )
        st.markdown(fail_html, unsafe_allow_html=True)
        st.write("")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🔄 처음부터 다시 도전하기", use_container_width=True, key="retry_fail"):
                start_game(st.session_state.stage)
                st.rerun()
        with c2:
            if st.button("🏠 홈으로 돌아가기", use_container_width=True, key="home_fail"):
                st.session_state.page = "home"
                st.rerun()


# ===== 화면 4: 문제 풀이 =====
else:
    if st.session_state.question is None:
        new_question(st.session_state.stage)

    q = st.session_state.question
    stage_label = "1단계 (밀기·뒤집기)" if st.session_state.stage == "1단계" else "2단계 (돌리기 포함)"
    hearts = "❤️" * st.session_state.lives + "🤍" * (MAX_LIVES - st.session_state.lives)

    # 상단 바
    c_home, c_bar, c_reset = st.columns([1, 4.6, 1])
    with c_home:
        if st.button("🏠 홈으로", use_container_width=True, key="go_home"):
            st.session_state.page = "home"
            st.rerun()
    with c_bar:
        top_html = (
            '<div class="top-bar">'
            f'<span>🕵️ {stage_label}</span>'
            f'<span>기회: {hearts}</span>'
            f'<span>{get_rank(st.session_state.score)}</span>'
            f'<span>🔑 {st.session_state.score}/{TARGET_SCORE}</span>'
            '</div>'
        )
        st.markdown(top_html, unsafe_allow_html=True)
    with c_reset:
        if st.button("🔄 다시시작", use_container_width=True, key="reset_score"):
            start_game(st.session_state.stage)
            st.rerun()

    # 암호 지도 조각 수집 현황 바
    collected = min(st.session_state.score, TARGET_SCORE)
    pieces_icons = "🧩 " * collected + "⬜ " * (TARGET_SCORE - collected)
    progress_html = (
        '<div class="map-progress">'
        f'<span>🗺️ 모은 암호 조각: {pieces_icons}</span>'
        f'<span>🔒 금고 열기까지 {TARGET_SCORE - collected}조각 남음</span>'
        '</div>'
    )
    st.markdown(progress_html, unsafe_allow_html=True)

    # 문제 영역
    col_orig, col_info = st.columns([1, 2.3])
    with col_orig:
        orig_html = (
            '<div class="shape-card">'
            '<div style="font-weight:800; font-size:14px; color:#1E3A5F; margin-bottom:4px;">📌 원래 암호 도형</div>'
            + render_svg(q["base_pts"], size=164, fill="#64748B", stroke="#1E293B")
            + '</div>'
        )
        st.markdown(orig_html, unsafe_allow_html=True)
    with col_info:
        mission_html = (
            '<div class="mission-box">'
            f'<div class="mission-label">📜 탐정 지령 ({q["shape_name"]})</div>'
            f'<div class="mission-text">원래 도형을 <span style="color:#B45309;">[{q["target_op"]}]</span> 한 조각을 찾으세요!</div>'
            '</div>'
        )
        st.markdown(mission_html, unsafe_allow_html=True)

        if st.session_state.feedback:
            fb_type, fb_msg = st.session_state.feedback
            if fb_type == "success":
                st.markdown(
                    f'<div style="background:#DCFCE7; border:2px solid #16A34A; color:#14532D !important; padding:11px 16px; border-radius:10px; font-weight:700; margin-bottom:10px;">{fb_msg}</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div style="background:#FEE2E2; border:2px solid #DC2626; color:#7F1D1D !important; padding:11px 16px; border-radius:10px; font-weight:700; margin-bottom:10px;">{fb_msg}</div>',
                    unsafe_allow_html=True,
                )
        else:
            st.markdown(
                '<div style="background:#EFF6FF; border:1.5px solid #3B82F6; color:#1E3A8A !important; padding:11px 16px; border-radius:10px; font-weight:700; margin-bottom:10px;">🔎 아래 4개의 지도 조각 중 지령에 맞는 진짜 암호 조각을 선택하세요!</div>',
                unsafe_allow_html=True,
            )

        btn_label = "다음 지령 받기 ➡️" if st.session_state.solved else "다른 문제로 바꾸기 🎲"
        if st.button(btn_label, key="next_q"):
            new_question(st.session_state.stage)
            st.rerun()

    # 4지선다 보기 영역
    cols = st.columns(4)
    for idx, ch in enumerate(q["choices"]):
        with cols[idx]:
            border_col = "#16A34A" if (st.session_state.solved and ch["is_correct"]) else "#C8B69E"
            fill_col = "#10B981" if (st.session_state.solved and ch["is_correct"]) else "#3B82F6"
            card_html = (
                f'<div class="shape-card" style="border:2px solid {border_col};">'
                f'<div style="font-weight:800; font-size:14px; color:#334155; margin-bottom:4px;">🧩 {idx + 1}번 조각</div>'
                + render_svg(ch["pts"], size=142, fill=fill_col, stroke="#1E3A5F")
                + '</div>'
            )
            st.markdown(card_html, unsafe_allow_html=True)

            if st.button(f"{idx + 1}번 조각 선택", use_container_width=True, key=f"choice_{idx}"):
                if st.session_state.solved:
                    continue
                if ch["is_correct"]:
                    st.session_state.score += 1
                    st.session_state.solved = True
                    if st.session_state.score >= TARGET_SCORE:
                        st.session_state.page = "success"
                    else:
                        st.session_state.feedback = (
                            "success",
                            f"🎉 암호 해독 성공! {idx + 1}번 조각이 [{q['target_op']}] 한 진짜 암호 조각입니다!",
                        )
                else:
                    st.session_state.lives -= 1
                    err_msg = f"🚨 함정 조각! {idx + 1}번 조각은 원래 도형을 [{ch['op']}] 한 모양이에요."
                    if st.session_state.lives <= 0:
                        st.session_state.last_error = f"마지막 오답 힌트: {err_msg}"
                        st.session_state.page = "fail"
                    else:
                        st.session_state.feedback = (
                            "error",
                            f"{err_msg} (남은 기회: {st.session_state.lives}번)",
                        )
                st.rerun()
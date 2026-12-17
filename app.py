import random
import streamlit as st

st.set_page_config(page_title="벤치부터 발롱까지 (현실판)", page_icon="⚽", layout="centered")

TROPHY_IMAGES = {
    "리그 우승": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a2/Trophy_icon.svg/320px-Trophy_icon.svg.png",
    "챔피언스리그": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f3/UEFA_Champions_League_trophy_2019.jpg/320px-UEFA_Champions_League_trophy_2019.jpg",
    "월드컵 우승": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/FIFA_World_Cup_Trophy_%28cropped%29.jpg/320px-FIFA_World_Cup_Trophy_%28cropped%29.jpg",
    "발롱도르": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Ballon_d%27Or_trophy.jpg/320px-Ballon_d%27Or_trophy.jpg",
}

def format_krw(man_won):
    if man_won >= 10000:
        uk = man_won / 10000
        return f"{uk:,.1f}억 원" if uk < 100 else f"{int(uk):,}억 원"
    return f"{int(man_won):,}만 원"

POSITIONS = {
    "ST (스트라이커)": {"shooting": 62, "passing": 50, "dribbling": 56, "physical": 58, "goal_w": 1.35, "ast_w": 0.65},
    "LW/RW (윙어)": {"shooting": 56, "passing": 55, "dribbling": 63, "physical": 54, "goal_w": 1.0, "ast_w": 1.15},
    "CM (미드필더)": {"shooting": 52, "passing": 63, "dribbling": 57, "physical": 55, "goal_w": 0.65, "ast_w": 1.35},
    "CB (수비수)": {"shooting": 42, "passing": 54, "dribbling": 48, "physical": 65, "goal_w": 0.25, "ast_w": 0.35},
}

START_LEAGUES = {
    "대한민국 (K리그2)": ["[K리그2] 서울 이랜드", "[K리그2] 수원 삼성", "[K리그2] 부산 아이파크"],
    "잉글랜드 (EFL 챔피언십)": ["[챔피언십] 리즈 유나이티드", "[챔피언십] 선덜랜드", "[챔피언십] 미들즈브러"],
    "스페인 (세군다 디비시온)": ["[세군다] 바르셀로나 아틀레틱", "[세군다] 레알 카스티야", "[세군다] 사라고사"],
    "독일 (분데스리가 2)": ["[2.분데스리가] 함부르크 SV", "[2.분데스리가] 샬케 04", "[2.분데스리가] 뉘른베르크"],
    "일본 (J2리그)": ["[J2리그] 요코하마 FC", "[J2리그] 시미즈 S-펄스", "[J2리그] 몬테디오 야마가타"],
}

NATIONALITIES = {
    "🇰🇷 대한민국": 0.65,
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿 잉글랜드": 0.82,
    "🇫🇷 프랑스": 0.88,
    "🇧🇷 브라질": 0.88,
    "🇦🇷 아르헨티나": 0.86,
    "🇯🇵 일본": 0.68,
}

WC_OPPONENTS = [
    "스페인", "독일", "프랑스", "브라질", "아르헨티나",
    "포르투갈", "잉글랜드", "네덜란드", "크로아티아", "모로코", "벨기에", "우루과이"
]

UCL_OPPONENTS = [
    "레알 마드리드", "맨체스터 시티", "FC 바르셀로나", "바이에른 뮌헨", "PSG",
    "리버풀", "아스널", "인터 밀란", "AC 밀란", "아틀레티코 마드리드", "도르트문트", "유벤투스"
]

WC_ROUNDS = ["조별리그 최종전", "16강", "8강", "4강", "결승전"]
UCL_ROUNDS = ["16강", "8강", "4강", "결승전"]

CLUBS = [
    ("[K리그1] 울산 HD", 20, 0.30, (5, 15), False),
    ("[K리그1] 전북 현대", 20, 0.25, (5, 15), False),
    ("[J1리그] 비셀 고베", 25, 0.25, (6, 18), False),
    ("[에레디비시] 아약스", 40, 0.28, (15, 35), True),
    ("[프리메이라] SL 벤피카", 45, 0.30, (18, 45), True),
    ("[분데스리가] 바이엘 레버쿠젠", 55, 0.22, (40, 90), True),
    ("[세리에A] AC 밀란", 60, 0.22, (50, 110), True),
    ("[EPL] 토트넘 홋스퍼", 65, 0.16, (70, 160), True),
    ("[라리가] 아틀레티코 마드리드", 70, 0.20, (80, 180), True),
    ("[분데스리가] 바이에른 뮌헨", 78, 0.42, (130, 260), True),
    ("[세리에A] 인터 밀란", 78, 0.35, (100, 210), True),
    ("[EPL] 아스널", 80, 0.30, (140, 280), True),
    ("[EPL] 맨체스터 시티", 86, 0.45, (200, 380), True),
    ("[라리가] 레알 마드리드", 86, 0.45, (220, 420), True),
    ("[라리가] FC 바르셀로나", 86, 0.42, (180, 350), True),
]

WORLD_CUP_AGES = {18, 22, 26, 30, 34}

LIFE_CHOICES = {
    17: {
        "title": "고등학교 졸업 전, 첫 갈림길",
        "desc": "프로 구단 1군 콜업 제의와 대학 진학 제의가 동시에 왔습니다.",
        "options": [
            ("🔥 1군 직행 (하이리스크)", "reputation+8, stamina-15, shooting+2, passing+2", "벤치에서 시작하지만 1군 경험을 쌓으며 빠르게 주목받았습니다."),
            ("🎓 대학 진학 후 드래프트", "shooting+5, passing+5, physical+4, reputation-2", "기초를 탄탄히 다져 기술이 크게 성장했습니다."),
            ("✈️ 해외 유스 트라이아웃", "dribbling+6, money-5000, reputation+5", "낯선 환경에서 드리블 감각을 키우며 스카우터의 눈에 띄었습니다."),
        ],
    },
    19: {
        "title": "U-20 월드컵 차출 vs 소속팀 주전 경쟁",
        "desc": "대표팀 차출 명단에 들었지만, 소속팀 감독은 남아달라고 설득합니다.",
        "options": [
            ("🌍 대표팀 차출 강행", "fans+15000, reputation+10, stamina-20", "세계 무대에서 활약하며 전국구 유망주로 떠올랐습니다!"),
            ("🏟️ 소속팀 잔류 선택", "shooting+4, physical+3, money+30000", "감독의 신임을 얻어 주전 자리를 굳혔습니다."),
        ],
    },
    21: {
        "title": "국제대회 메달과 커리어의 기로",
        "desc": "유럽 진출을 앞두고 메이저 연령별 대회에서 금메달에 도전할 수 있는 기회입니다.",
        "options": [
            ("🏅 국제대회 올인", "stamina-25, physical+2, reputation+12", "혹독한 일정을 버텨내며 커리어의 큰 걸림돌을 해결했습니다!"),
            ("💼 에이전시 계약 집중", "money+80000, passing+4, dribbling+3", "당장의 커리어와 계약 조건을 극대화하는 데 집중했습니다."),
        ],
    },
    24: {
        "title": "최전성기를 앞둔 빅클럽 오퍼",
        "desc": "유럽 명문 구단과 막대한 연봉을 제시한 사우디 구단 중 선택해야 합니다.",
        "options": [
            ("🏆 [EPL] 아스널 입단 도전 (연봉 180억 / 4년)", "reputation+15, club:[EPL] 아스널, salary:1800000, shooting+3", "꿈의 무대 EPL 아스널과 연봉 180억 원에 계약했습니다!"),
            ("💰 [사우디 SPL] 알 힐랄 초대형 계약 (연봉 600억 / 3년)", "money+6000000, club:[SPL] 알 힐랄, salary:6000000, fans+5000, reputation-3", "연봉 600억 원의 초대형 계약을 맺었지만 언론의 시선은 다소 차갑습니다."),
        ],
    },
    27: {
        "title": "커리어 하이 & 주장 완장 제안",
        "desc": "팀의 핵심 에이스로 자리 잡았습니다. 감독이 주장직을 제안합니다.",
        "options": [
            ("©️ 주장 완장 수락", "reputation+15, passing+4, stamina-15", "팀을 이끌며 진정한 월드클래스 리더로 평가받습니다."),
            ("⚡ 개인 기록 집중", "shooting+6, dribbling+4, fans+25000", "팀 성적보다 개인 공격포인트에 집중해 최고의 시즌을 노립니다."),
        ],
    },
    30: {
        "title": "에이징 커브의 시작",
        "desc": "예전만큼 스프린트가 빠르지 않습니다. 플레이 스타일을 바꿀 때입니다.",
        "options": [
            ("🧠 플레이메이커 전향", "passing+8, physical-4, reputation+6", "시야와 패스 능력으로 팀의 두뇌 역할을 맡기 시작했습니다."),
            ("💪 혹독한 피지컬 유지", "physical+4, stamina-25, shooting+2", "체력 소모가 크지만 여전히 위협적인 돌파력을 유지합니다."),
        ],
    },
    33: {
        "title": "은퇴 전 마지막 불꽃",
        "desc": "신체 나이가 한계에 가까워졌습니다. 마지막 계약을 어디서 맺을까요?",
        "options": [
            ("🏟️ 친정팀 복귀(연봉 10억 / 2년)", "fans+40000, reputation+10, club:HOME, salary:100000", "홈 팬들의 뜨거운 박수 속에 아름다운 마무리를 준비합니다."),
            ("🔥 [MLS] 인터 마이애미 이적 (연봉 120억 / 2년)", "money+1200000, club:[MLS] 인터 마이애미, salary:1200000, shooting+2", "미국 무대에서 새로운 도전을 이어갑니다."),
        ],
    },
}

INJURY_CHOICE = {
    "title": "🚨 치명적인 무릎 부상 발생!",
    "desc": "체력이 바닥난 상태에서 무리하다가 큰 부상을 당했습니다. 어떻게 대처할까요?",
    "options": [
        ("🏥 수술 후 1시즌 완벽 재활 (치료비 2억)", "stamina+60, money-20000", "1시즌을 쉬며 치료에 전념해 건강한 몸으로 복귀할 준비를 마쳤습니다."),
        ("💉 진통제 투혼 강행군", "physical-5, dribbling-4, stamina-10, reputation+8", "투혼을 발휘해 찬사를 받았지만 몸 상태가 영구적으로 나빠졌습니다."),
    ],
}

def calc_market_value():
    ovr = overall()
    age = st.session_state.age
    age_mult = 1.3 if age <= 24 else (1.1 if age <= 28 else (0.7 if age <= 31 else 0.35))
    base_uk = max(2.0, ((ovr - 50) ** 2.15) * 0.45 + st.session_state.reputation * 2.5)
    return int(base_uk * age_mult * 10000)

def award_trophy(trophy_type, age):
    label = f"{trophy_type}({age}세)"
    st.session_state.trophies.append({
        "type": trophy_type,
        "label": label,
        "age": age,
        "img": TROPHY_IMAGES[trophy_type],
    })
    st.session_state.recent_trophies.append({
        "type": trophy_type,
        "label": label,
        "img": TROPHY_IMAGES[trophy_type],
    })

def is_ucl_club(club_name):
    return any(c[0] == club_name and c[4] for c in CLUBS)

def start_career(name, number, nationality, position, foot, start_country):
    p = POSITIONS[position]
    start_club = random.choice(START_LEAGUES[start_country])
    st.session_state.created = True
    st.session_state.name = name.strip() if name.strip() else "루키"
    st.session_state.number = number
    st.session_state.nationality = nationality
    st.session_state.position = position
    st.session_state.foot = foot
    st.session_state.start_country = start_country
    st.session_state.home_club = start_club

    st.session_state.age = 17
    st.session_state.season = 1
    st.session_state.club = start_club
    st.session_state.salary = random.randint(8000, 15000)

    foot_bonus = 2 if foot == "양발" else 0
    st.session_state.shooting = p["shooting"] + foot_bonus
    st.session_state.passing = p["passing"] + foot_bonus
    st.session_state.dribbling = p["dribbling"]
    st.session_state.physical = p["physical"]

    st.session_state.stamina = 100
    st.session_state.reputation = 10
    st.session_state.fans = 1000
    st.session_state.money = st.session_state.salary
    st.session_state.total_goals = 0
    st.session_state.total_assists = 0
    st.session_state.trophies = []
    st.session_state.recent_trophies = []
    st.session_state.last_ballon_rank = None
    st.session_state.best_ballon_rank = 999
    st.session_state.season_bonus_pts = 0
    st.session_state.pending_choice = LIFE_CHOICES.get(17)
    st.session_state.transfer_window = False
    st.session_state.transfer_offers = []
    st.session_state.wc_active = False
    st.session_state.wc_round_idx = 0
    st.session_state.wc_opponent = ""
    st.session_state.ucl_active = False
    st.session_state.ucl_round_idx = 0
    st.session_state.ucl_opponent = ""
    st.session_state.log = [
        f"📝 {st.session_state.nationality} {st.session_state.name}(No.{number}, {position}, {foot}) 선수가 **{start_club}**과 연봉 **{format_krw(st.session_state.salary)}**에 프로 계약을 맺었습니다!"
    ]
    st.session_state.game_over = False

def overall():
    return int(
        (st.session_state.shooting
         + st.session_state.passing
         + st.session_state.dribbling
         + st.session_state.physical) / 4
    )

def age_stage(age):
    if age <= 22:
        return "🌱 유망주 (성장기)"
    elif age <= 28:
        return "🔥 전성기 (피크)"
    else:
        return "🧠 베테랑 (관리기)"

def apply_effect(effect_str):
    for part in effect_str.split(","):
        part = part.strip()
        if part.startswith("club:"):
            target = part.split(":", 1)[1]
            st.session_state.club = st.session_state.home_club if target == "HOME" else target
            continue
        if part.startswith("salary:"):
            st.session_state.salary = int(part.split(":", 1)[1])
            continue
        for op in ("+", "-"):
            if op in part:
                stat, val = part.split(op)
                val = int(val) if op == "+" else -int(val)
                if stat == "stamina":
                    st.session_state.stamina = max(10, min(100, st.session_state.stamina + val))
                elif stat in ("shooting", "passing", "dribbling", "physical"):
                    st.session_state[stat] = max(30, min(99, st.session_state[stat] + val))
                else:
                    st.session_state[stat] = max(0, st.session_state[stat] + val)
                break

def play_season_match(action_type):
    st.session_state.recent_trophies = []
    age = st.session_state.age
    ovr = overall()
    p = POSITIONS[st.session_state.position]

    age_factor = 0.65 if age <= 19 else (1.0 if age <= 28 else 0.8)
    action_factor = 0.7 if action_type == "rest" else 1.05

    goals = max(0, int(random.gauss(ovr / 5.5, 3.2) * age_factor * p["goal_w"] * action_factor))
    assists = max(0, int(random.gauss(ovr / 7.5, 2.2) * age_factor * p["ast_w"] * action_factor))

    st.session_state.total_goals += goals
    st.session_state.total_assists += assists
    st.session_state.reputation += max(1, (goals + assists) // 3)
    st.session_state.fans += (goals + assists) * random.randint(800, 3000)
    st.session_state.season_bonus_pts += (goals + assists) * 0.8
    st.session_state.money += st.session_state.salary

    st.session_state.log.insert(
        0,
        f"⚽ **{age}세 시즌 기록 [{st.session_state.club}]**: {goals}골 {assists}도움 (연봉 {format_krw(st.session_state.salary)} 수령)"
    )

    win_prob = next((c[2] for c in CLUBS if c[0] == st.session_state.club), 0.12)
    if random.random() < win_prob:
        award_trophy("리그 우승", age)
        st.session_state.season_bonus_pts += 12
        st.session_state.log.insert(0, f"🥇 **{st.session_state.club}** 소속으로 리그 우승 트로피를 들어 올렸습니다!")

def start_ucl():
    st.session_state.ucl_active = True
    st.session_state.ucl_round_idx = 0
    st.session_state.ucl_opponent = random.choice([o for o in UCL_OPPONENTS if o not in st.session_state.club])
    st.session_state.log.insert(0, f"⭐ [{st.session_state.age}세 챔스 토너먼트] **{st.session_state.club}**이(가) 16강에 진출했습니다!")

def play_ucl_match(choice_type):
    age = st.session_state.age
    round_name = UCL_ROUNDS[st.session_state.ucl_round_idx]
    opp = st.session_state.ucl_opponent
    club_power = next((c[1] for c in CLUBS if c[0] == st.session_state.club), 60) / 100.0

    if choice_type == "attack":
        stat = (st.session_state.shooting + st.session_state.dribbling) / 2
        win_prob = min(0.86, club_power * 0.45 + (stat / 100) * 0.45 + 0.05)
        st.session_state.stamina = max(5, st.session_state.stamina - 7)
        action_desc = "과감한 돌파와 슈팅"
    elif choice_type == "pass":
        stat = st.session_state.passing
        win_prob = min(0.88, club_power * 0.5 + (stat / 100) * 0.4 + 0.07)
        st.session_state.stamina = max(5, st.session_state.stamina - 5)
        action_desc = "침착한 패스 플레이"
    else:
        stat = st.session_state.physical
        win_prob = min(0.82, club_power * 0.45 + (stat / 100) * 0.35 + 0.06)
        st.session_state.stamina = max(5, st.session_state.stamina - 3)
        action_desc = "수비 가담 및 역습"

    win_prob -= st.session_state.ucl_round_idx * 0.06

    if random.random() < win_prob:
        my_g = random.randint(1, 2) if choice_type == "attack" else random.randint(0, 1)
        my_a = random.randint(1, 2) if choice_type == "pass" else random.randint(0, 1)
        st.session_state.total_goals += my_g
        st.session_state.total_assists += my_a
        st.session_state.reputation += 4
        st.session_state.fans += 12000
        st.session_state.season_bonus_pts += 5

        st.session_state.log.insert(
            0,
            f"✅ [{age}세 챔스 {round_name}] vs {opp} 승리! ({action_desc}, {my_g}골 {my_a}도움)"
        )

        if st.session_state.ucl_round_idx == len(UCL_ROUNDS) - 1:
            award_trophy("챔피언스리그", age)
            st.session_state.reputation += 18
            st.session_state.fans += 80000
            st.session_state.season_bonus_pts += 25
            st.session_state.log.insert(0, f"🏆 [{age}세 챔스] **{st.session_state.club}**이(가) {opp}을 꺾고 **빅이어(챔피언스리그 우승)**를 들어 올렸습니다!!")
            finish_ucl_and_next()
        else:
            st.session_state.ucl_round_idx += 1
            st.session_state.ucl_opponent = random.choice([o for o in UCL_OPPONENTS if o not in st.session_state.club])
    else:
        st.session_state.log.insert(
            0,
            f"❌ [{age}세 챔스 {round_name}] vs {opp} 패배… ({action_desc} 시도했으나 아쉽게 탈락)"
        )
        finish_ucl_and_next()

def finish_ucl_and_next():
    st.session_state.ucl_active = False
    if st.session_state.age in WORLD_CUP_AGES:
        start_world_cup()
    else:
        calc_ballon_dor_rank()
        if st.session_state.age >= 34:
            end_season_and_next_age()
        else:
            open_transfer_window()

def start_world_cup():
    st.session_state.wc_active = True
    st.session_state.wc_round_idx = 0
    st.session_state.wc_opponent = random.choice(WC_OPPONENTS)
    st.session_state.log.insert(0, f"🌍 [{st.session_state.age}세 월드컵 개막] {st.session_state.nationality} 대표팀에 승선했습니다!")

def play_wc_match(choice_type):
    age = st.session_state.age
    round_name = WC_ROUNDS[st.session_state.wc_round_idx]
    opp = st.session_state.wc_opponent
    nat_power = NATIONALITIES.get(st.session_state.nationality, 0.7)

    if choice_type == "attack":
        stat = (st.session_state.shooting + st.session_state.dribbling) / 2
        win_prob = min(0.85, nat_power * 0.45 + (stat / 100) * 0.45 + 0.05)
        st.session_state.stamina = max(5, st.session_state.stamina - 8)
        action_desc = "과감한 돌파와 슈팅"
    elif choice_type == "pass":
        stat = st.session_state.passing
        win_prob = min(0.88, nat_power * 0.5 + (stat / 100) * 0.4 + 0.08)
        st.session_state.stamina = max(5, st.session_state.stamina - 5)
        action_desc = "침착한 패스 플레이"
    else:
        stat = st.session_state.physical
        win_prob = min(0.82, nat_power * 0.45 + (stat / 100) * 0.35 + 0.06)
        st.session_state.stamina = max(5, st.session_state.stamina - 3)
        action_desc = "수비 가담 및 역습"

    win_prob -= st.session_state.wc_round_idx * 0.06

    if random.random() < win_prob:
        my_g = random.randint(1, 2) if choice_type == "attack" else random.randint(0, 1)
        my_a = random.randint(1, 2) if choice_type == "pass" else random.randint(0, 1)
        st.session_state.total_goals += my_g
        st.session_state.total_assists += my_a
        st.session_state.reputation += 4
        st.session_state.fans += 15000
        st.session_state.season_bonus_pts += 6

        st.session_state.log.insert(
            0,
            f"✅ [{age}세 월드컵 {round_name}] vs {opp} 승리! ({action_desc}, {my_g}골 {my_a}도움)"
        )

        if st.session_state.wc_round_idx == len(WC_ROUNDS) - 1:
            award_trophy("월드컵 우승", age)
            st.session_state.reputation += 25
            st.session_state.fans += 120000
            st.session_state.season_bonus_pts += 35
            st.session_state.log.insert(0, f"🏆 [{age}세 월드컵] {st.session_state.nationality}가 {opp}을 꺾고 **월드컵 우승**을 차지했습니다!!")
            finish_wc_and_proceed()
        else:
            st.session_state.wc_round_idx += 1
            st.session_state.wc_opponent = random.choice(WC_OPPONENTS)
    else:
        st.session_state.log.insert(
            0,
            f"❌ [{age}세 월드컵 {round_name}] vs {opp} 패배… ({action_desc} 시도했으나 아쉽게 탈락)"
        )
        finish_wc_and_proceed()

def finish_wc_and_proceed():
    st.session_state.wc_active = False
    calc_ballon_dor_rank()
    if st.session_state.age >= 34:
        end_season_and_next_age()
    else:
        open_transfer_window()

def calc_ballon_dor_rank():
    power = (
        overall() * 0.8
        + st.session_state.reputation * 0.6
        + st.session_state.season_bonus_pts
        + random.randint(-8, 12)
    )
    st.session_state.season_bonus_pts = 0

    if power >= 150:
        rank = 1
    elif power >= 135:
        rank = random.randint(2, 3)
    elif power >= 120:
        rank = random.randint(4, 10)
    elif power >= 100:
        rank = random.randint(11, 25)
    elif power >= 80:
        rank = random.randint(26, 40)
    else:
        rank = None

    st.session_state.last_ballon_rank = rank
    if rank is not None:
        st.session_state.best_ballon_rank = min(st.session_state.best_ballon_rank, rank)
        if rank == 1:
            award_trophy("발롱도르", st.session_state.age)
            st.session_state.log.insert(0, f"🏆 [발롱도르 1위!!] {st.session_state.name} 선수가 세계 최고의 선수로 선정되었습니다!")
        else:
            st.session_state.log.insert(0, f"📊 [발롱도르 파워랭킹] {st.session_state.age}세 시즌 최종 {rank}위!")

def get_career_grade():
    t = st.session_state.trophies
    ballon_cnt = sum(1 for x in t if x["type"] == "발롱도르")
    wc_cnt = sum(1 for x in t if x["type"] == "월드컵 우승")
    score = len(t) * 15 + ballon_cnt * 40 + wc_cnt * 35 + st.session_state.total_goals * 0.25 + st.session_state.reputation * 0.5

    if ballon_cnt >= 2 or (ballon_cnt >= 1 and wc_cnt >= 1):
        return "S+ 등급", "👑 불멸의 GOAT", "축구 역사에 영원히 이름이 새겨질 전설이 되었습니다."
    elif ballon_cnt >= 1 or score >= 140:
        return "S 등급", "🌟 시대의 아이콘", "전 세계 팬들이 사랑한 당대 최고의 슈퍼스타입니다."
    elif score >= 95:
        return "A 등급", "🏅 클럽 레전드", "뛰어난 커리어를 남기며 구단과 팬들의 기억에 남았습니다."
    elif score >= 60:
        return "B 등급", "⚡ 비운의 천재", "재능은 빛났지만 조금 더 높은 곳을 노릴 수 있었던 아쉬움이 남습니다."
    else:
        return "C 등급", "🧳 성실한 저니맨", "묵묵히 그라운드를 누비며 자신만의 이야기를 완성했습니다."

def open_transfer_window():
    available = [c for c in CLUBS if c[1] <= st.session_state.reputation + 15 and c[0] != st.session_state.club]
    offers = []
    if available:
        picked = random.sample(available, k=min(3, len(available)))
        mv = calc_market_value()
        for club_name, _, _, sal_range, _ in picked:
            years = random.randint(2, 5)
            transfer_fee = int(mv * random.uniform(0.85, 1.35))
            annual_salary = random.randint(sal_range[0], sal_range[1]) * 10000
            offers.append((club_name, years, transfer_fee, annual_salary))
    st.session_state.transfer_offers = offers
    st.session_state.transfer_window = True

def end_season_and_next_age():
    st.session_state.transfer_window = False
    st.session_state.transfer_offers = []

    st.session_state.age += 1
    st.session_state.season += 1
    age = st.session_state.age

    if age <= 22:
        st.session_state.stamina = min(100, st.session_state.stamina + 20)
    elif age <= 28:
        st.session_state.stamina = min(100, st.session_state.stamina + 14)
    else:
        st.session_state.stamina = min(100, st.session_state.stamina + 8)
        drop = random.randint(1, 3) if age >= 31 else random.randint(0, 2)
        st.session_state.physical = max(40, st.session_state.physical - drop)
        if drop > 0:
            st.session_state.log.insert(0, f"📉 {age}세: 노화의 영향으로 피지컬이 {drop} 하락했습니다.")

    roll = random.random()
    if roll < 0.16:
        fans_gain = random.randint(5000, 35000)
        st.session_state.fans += fans_gain
        st.session_state.reputation += 4
        st.session_state.log.insert(0, f"✨ [돌발] 하이라이트 영상이 터지며 팬이 {fans_gain:,}명 늘었습니다!")
    elif roll < 0.28:
        bonus = max(3000, st.session_state.reputation * random.randint(800, 2000))
        st.session_state.money += bonus
        st.session_state.log.insert(0, f"💰 [돌발] 글로벌 브랜드 스폰서 계약으로 **{format_krw(bonus)}**을 벌었습니다!")

    if age >= 35:
        st.session_state.game_over = True
        st.session_state.pending_choice = None
        st.session_state.log.insert(0, "📣 35세의 나이로 현역에서 명예롭게 은퇴했습니다.")
    elif not st.session_state.pending_choice and age in LIFE_CHOICES:
        st.session_state.pending_choice = LIFE_CHOICES[age]

def finish_playing_season(action_type):
    play_season_match(action_type)

    if is_ucl_club(st.session_state.club) and overall() >= 75:
        start_ucl()
    elif st.session_state.age in WORLD_CUP_AGES:
        start_world_cup()
    else:
        calc_ballon_dor_rank()
        if st.session_state.age >= 34:
            end_season_and_next_age()
        else:
            open_transfer_window()

# --- 화면 렌더링 ---
st.title("⚽ 벤치부터 발롱까지 (현실판)")

if "created" not in st.session_state:
    st.subheader("🆕 선수 프로필 생성")
    st.write("커리어를 시작할 나만의 선수를 만들어보세요.")

    with st.form("player_setup"):
        col_a, col_b = st.columns(2)
        name = col_a.text_input("선수 이름", value="김민수")
        number = col_b.number_input("등번호", min_value=1, max_value=99, value=10, step=1)

        col_c, col_d = st.columns(2)
        nationality = col_c.selectbox("국적", list(NATIONALITIES.keys()))
        position = col_d.selectbox("포지션", list(POSITIONS.keys()))

        col_e, col_f = st.columns(2)
        foot = col_e.selectbox("주발", ["오른발", "왼발", "양발"])
        start_country = col_f.selectbox("시작 국가(리그)", list(START_LEAGUES.keys()))

        submitted = st.form_submit_button("🚀 커리어 시작하기", use_container_width=True)
        if submitted:
            start_career(name, int(number), nationality, position, foot, start_country)
            st.rerun()
else:
    st.markdown(
        f"**{st.session_state.name}** `#{st.session_state.number}` | "
        f"{st.session_state.nationality} | {st.session_state.position} | 주발: {st.session_state.foot}"
    )
    wc_badge = " | 🌍 **올해 월드컵 시즌!**" if st.session_state.age in WORLD_CUP_AGES and not st.session_state.game_over else ""
    ucl_badge = " | ⭐ **챔스 참가 중**" if is_ucl_club(st.session_state.club) and overall() >= 75 and not st.session_state.game_over else ""
    st.caption(
        f"시즌 {st.session_state.season} | **{st.session_state.age}세** ({age_stage(st.session_state.age)}) | 소속: **{st.session_state.club}**{ucl_badge}{wc_badge}"
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("오버롤", overall())
    c2.metric("체력", f"{st.session_state.stamina}%")
    c3.metric("시장 가치(이적료)", format_krw(calc_market_value()))
    c4.metric(
        "발롱도르 순위",
        f"{st.session_state.last_ballon_rank}위" if st.session_state.last_ballon_rank else "후보 외",
    )

    st.progress(
        min(1.0, overall() / 99),
        text=f"슈팅 {st.session_state.shooting} | 패스 {st.session_state.passing} | 드리블 {st.session_state.dribbling} | 피지컬 {st.session_state.physical}",
    )

    st.caption(
        f"통산 {st.session_state.total_goals}G {st.session_state.total_assists}A | "
        f"연봉: **{format_krw(st.session_state.salary)}** | "
        f"총 자산: **{format_krw(st.session_state.money)}** | "
        f"팬: {st.session_state.fans:,}명"
    )

    if st.session_state.recent_trophies:
        st.success("🎉 **이번 시즌 트로피를 획득했습니다! 진열장에 보관되었습니다.**")
        t_cols = st.columns(min(3, len(st.session_state.recent_trophies)))
        for idx, tr in enumerate(st.session_state.recent_trophies):
            with t_cols[idx % len(t_cols)]:
                st.image(tr["img"], caption=tr["label"], width=150)

    st.divider()

    if st.session_state.game_over:
        grade, title, comment = get_career_grade()
        st.balloons()
        st.success(f"### 🏅 은퇴 커리어 최종 평가: [{grade}] {title}\n{comment}")
        s1, s2, s3 = st.columns(3)
        s1.metric("통산 공격포인트", f"{st.session_state.total_goals}G {st.session_state.total_assists}A")
        s2.metric("최종 누적 자산", format_krw(st.session_state.money))
        s3.metric("총 트로피", f"{len(st.session_state.trophies)}개")

        if st.button("🔄 새 선수로 다시 시작하기", use_container_width=True):
            st.session_state.clear()
            st.rerun()

    elif st.session_state.pending_choice:
        ch = st.session_state.pending_choice
        st.info(f"⚡ **[{st.session_state.age}세] {ch['title']}**\n\n{ch['desc']}")
        for idx, (label, eff, msg) in enumerate(ch["options"]):
            if st.button(label, key=f"choice_{st.session_state.age}_{idx}", use_container_width=True):
                apply_effect(eff)
                st.session_state.log.insert(0, f"🧭 [{st.session_state.age}세 선택] {label} → {msg}")
                st.session_state.pending_choice = None
                st.rerun()

    elif st.session_state.ucl_active:
        round_name = UCL_ROUNDS[st.session_state.ucl_round_idx]
        opp = st.session_state.ucl_opponent
        st.info(f"⭐ **[{st.session_state.age}세 UEFA 챔피언스리그] {round_name}: {st.session_state.club} vs {opp}**")
        st.write("별들의 전쟁, 결정적 순간입니다. 어떤 플레이를 선택할까요?")

        u1, u2, u3 = st.columns(3)
        if u1.button("⚡ 과감한 돌파/슈팅", key="ucl_att", use_container_width=True):
            play_ucl_match("attack")
            st.rerun()
        if u2.button("🧠 침착한 패스/팀플레이", key="ucl_pass", use_container_width=True):
            play_ucl_match("pass")
            st.rerun()
        if u3.button("🛡️ 수비 가담/역습", key="ucl_def", use_container_width=True):
            play_ucl_match("defend")
            st.rerun()

    elif st.session_state.wc_active:
        round_name = WC_ROUNDS[st.session_state.wc_round_idx]
        opp = st.session_state.wc_opponent
        st.error(f"🌍 **[{st.session_state.age}세 월드컵] {round_name}: {st.session_state.nationality} vs {opp}**")
        st.write("경기 결정적 순간입니다. 어떤 플레이를 선택할까요?")

        w1, w2, w3 = st.columns(3)
        if w1.button("⚡ 과감한 돌파/슈팅", key="wc_att", use_container_width=True):
            play_wc_match("attack")
            st.rerun()
        if w2.button("🧠 침착한 패스/팀플레이", key="wc_pass", use_container_width=True):
            play_wc_match("pass")
            st.rerun()
        if w3.button("🛡️ 수비 가담/역습", key="wc_def", use_container_width=True):
            play_wc_match("defend")
            st.rerun()

    elif st.session_state.transfer_window:
        st.warning(f"✈️ **[{st.session_state.age}세 시즌 종료] 여름 이적 시장이 열렸습니다!**")
        if st.session_state.transfer_offers:
            st.write("다음 구단들로부터 공식 이적 오퍼가 도착했습니다:")
            for idx, (club_name, years, transfer_fee, annual_salary) in enumerate(st.session_state.transfer_offers):
                if st.button(
                    f"📝 {club_name} ({years}년 | 이적료 {format_krw(transfer_fee)} | 연봉 {format_krw(annual_salary)})",
                    key=f"offer_{st.session_state.age}_{idx}",
                    use_container_width=True,
                ):
                    st.session_state.club = club_name
                    st.session_state.salary = annual_salary
                    st.session_state.reputation += 5
                    st.session_state.log.insert(
                        0,
                        f"📝 {st.session_state.age}세 이적 시장: **{club_name}** 이적! (이적료 **{format_krw(transfer_fee)}**, 연봉 **{format_krw(annual_salary)}**, {years}년)"
                    )
                    end_season_and_next_age()
                    st.rerun()
        else:
            st.write("이번 시즌 종료 후에는 다른 구단의 공식 오퍼가 도착하지 않았습니다.")

        if st.button(f"🏟️ 현재 소속팀 **{st.session_state.club}** 잔류 (연봉 {format_krw(st.session_state.salary)})", use_container_width=True):
            st.session_state.log.insert(0, f"🏟️ {st.session_state.age}세 이적 시장: **{st.session_state.club}**에 잔류했습니다.")
            end_season_and_next_age()
            st.rerun()

    else:
        st.subheader(f"{st.session_state.age}세 시즌 방향을 선택하세요 (자동 경기 출전)")
        b1, b2 = st.columns(2)

        if b1.button("🏋️ 집중 훈련", use_container_width=True):
            if st.session_state.stamina < 30 and random.random() < 0.4:
                st.session_state.pending_choice = INJURY_CHOICE
                st.session_state.log.insert(0, f"🚨 {st.session_state.age}세: 무리한 훈련과 출전 끝에 큰 부상을 당했습니다!")
                st.rerun()
            else:
                age = st.session_state.age
                gain_max = 5 if age <= 22 else (3 if age <= 28 else 2)
                st.session_state.shooting = min(99, st.session_state.shooting + random.randint(1, gain_max))
                st.session_state.passing = min(99, st.session_state.passing + random.randint(1, gain_max))
                st.session_state.dribbling = min(99, st.session_state.dribbling + random.randint(1, gain_max))
                if age <= 26:
                    st.session_state.physical = min(99, st.session_state.physical + random.randint(1, 3))
                st.session_state.stamina = max(5, st.session_state.stamina - 22)
                st.session_state.log.insert(0, f"🏋️ {age}세: 강도 높은 훈련과 함께 시즌을 소화했습니다.")
                finish_playing_season("train")
                st.rerun()

        if b2.button("🛌 체력 관리 / 휴식", use_container_width=True):
            rec = random.randint(25, 40)
            st.session_state.stamina = min(100, st.session_state.stamina + rec)
            st.session_state.log.insert(0, f"🛌 {st.session_state.age}세: 로테이션으로 체력을 {rec}% 회복하며 시즌을 보냈습니다.")
            finish_playing_season("rest")
            st.rerun()

    st.divider()
    st.subheader(f"🏆 트로피 진열장 ({len(st.session_state.trophies)}개)")
    if st.session_state.trophies:
        cols_per_row = 4
        for i in range(0, len(st.session_state.trophies), cols_per_row):
            row_items = st.session_state.trophies[i : i + cols_per_row]
            t_cols = st.columns(cols_per_row)
            for j, tr in enumerate(row_items):
                with t_cols[j]:
                    st.image(tr["img"], caption=tr["label"], use_container_width=True)
    else:
        st.caption("아직 진열된 트로피가 없습니다. 우승하여 실물 트로피를 수집해 보세요!")

    st.divider()
    st.subheader("📜 커리어 연대기")
    for entry in st.session_state.log[:12]:
        st.write(f"- {entry}")

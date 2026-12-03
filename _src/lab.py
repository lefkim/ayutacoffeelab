import html, re
from common import *
from gloss import autolink, GL_CSS
from i18n_en import NOTES_EN

LAB_CSS = BASE_CSS + GL_CSS + """
  .meta{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;color:var(--mud);margin-top:12px}
  .facts{display:flex;margin-top:14px;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#fff}
  .fa{flex:1;padding:15px 8px;text-align:center} .fa+.fa{border-left:1px solid var(--line-soft)}
  .fa .l{font-size:11px;color:var(--mud);font-weight:600}
  .fa .v{font-family:var(--mono);font-size:15px;font-weight:700;color:var(--ink);margin-top:4px;line-height:1.3}
  .ch{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 18px 16px;margin-top:12px}
  .ch .n{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.14em;color:var(--sc)}
  .ch h2{font-size:17px;font-weight:800;letter-spacing:-.015em;margin:5px 0 0;line-height:1.4}
  .ch p{font-size:14.5px;color:var(--ink-soft);line-height:1.85;margin:9px 0 0}
  .ch p b{color:var(--ink)}
  .q{margin-top:14px;border:1.5px dashed var(--sc);border-radius:14px;padding:17px 18px;background:#fffdf8}
  .q .qq{font-size:15px;font-weight:800;line-height:1.45}
  .q details{margin-top:10px}
  .q summary{cursor:pointer;font-size:13px;font-weight:700;color:var(--sc);list-style:none}
  .q summary::-webkit-details-marker{display:none}
  .q summary::before{content:"▸ "} .q details[open] summary::before{content:"▾ "}
  .q .qa{font-size:14px;color:var(--ink-soft);line-height:1.8;margin:8px 0 0}
  .warn{font-size:12.5px;color:var(--cherry);background:#fbefe9;border:1px solid #efcdbf;border-radius:12px;padding:11px 14px;margin-top:12px;line-height:1.65}
  .src{margin:12px 4px 0;padding:0;list-style:none}
  .src li{font-size:12.5px;line-height:1.6;margin:0 0 6px;padding-left:14px;position:relative;color:var(--ink-soft)}
  .src li::before{content:"–";position:absolute;left:0;color:var(--mud)}
  .src a{color:var(--green-deep);word-break:break-all}
  .pn{display:flex;gap:10px;margin-top:22px}
  .pn a{flex:1;background:var(--card);border:1px solid var(--line);border-radius:13px;padding:12px 14px;text-decoration:none;color:inherit;min-width:0}
  .pn a:hover{border-color:var(--roast)}
  .pn .d{font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;color:var(--mud)}
  .pn .t{font-size:13px;font-weight:700;margin-top:3px;line-height:1.4}
  .pn .nx{text-align:right}
  .hd{display:flex;gap:18px;align-items:flex-start}
  .hd .tx{flex:1;min-width:0}
  .cover{flex:none;width:132px;aspect-ratio:9/16;border-radius:12px;overflow:hidden;border:1px solid var(--line);box-shadow:0 10px 24px -14px rgba(36,28,23,.45);margin-top:6px;background:#efe7d6}
  .cover img{width:100%;height:100%;object-fit:cover;display:block}
  @media(max-width:480px){.cover{width:104px}}
  .shot{margin:14px auto 2px;max-width:380px;border-radius:12px;overflow:hidden;border:1px solid var(--line-soft)}
  .shot img{display:block;width:100%;height:auto}
"""

SERIES = {
    "VANILLA": "var(--vanilla)",
    "INDONESIA": "var(--green-deep)",
    "COFFEE": "var(--roast)",
}

NOTES = [
  dict(
    slug="lab-vanilla-001", series="VANILLA", no="001", date="2026.11",
    title="바닐라빈이 금값인 이유",
    sub="꽃은 단 하루, 수분은 사람 손으로 한 송이씩.<br>세계에서 두 번째로 비싼 향신료가 된 사연이에요.",
    desc="꽃은 단 하루만 피고, 열매는 사람이 손으로 수분해야 열립니다. 세계에서 두 번째로 비싼 향신료, 바닐라빈 이야기.",
    facts=[("꽃이 피는 시간","단 하루"),("수분","사람 손으로"),("숙성","수개월")],
    chapters=[
      ("사프란 다음으로 비싼 향신료",
       "바닐라빈은 <b>난초과 덩굴식물의 열매</b>예요. 원래 고향은 멕시코인데, 지금은 세계 여러 열대 지역에서 기릅니다. 향신료 가운데 바닐라보다 비싼 건 <b>사프란</b> 정도예요. 왜 이렇게 비쌀까요? 답은 꽃에 있어요."),
      ("꽃은 단 하루만 핍니다",
       "바닐라 꽃은 <b>피어 있는 시간이 하루 남짓</b>이에요. 그날 안에 꽃가루가 옮겨지지 않으면 열매가 맺히지 않아요. 고향 멕시코에는 이 일을 해 주는 곤충이 있지만, 다른 나라로 옮겨 심은 바닐라는 <b>꽃이 피어도 열매가 거의 열리지 않았어요.</b>"),
      ("1841년, 열두 살 소년의 손",
       "해답을 찾은 건 인도양의 레위니옹섬에 살던 <b>열두 살 소년 에드몽 알비우스</b>였어요. 가는 막대와 엄지손가락으로 꽃 한 송이씩 꽃가루를 옮기는 방법이었죠. 놀랍게도 <b>지금도 바닐라 농장에서는 거의 그대로 이 방법</b>을 씁니다. 꽃 한 송이 한 송이를 사람이 직접요."),
      ("갓 딴 열매에선 향이 안 나요",
       "수분에 성공해도 끝이 아니에요. 갓 딴 초록색 꼬투리에서는 <b>우리가 아는 바닐라 향이 거의 나지 않아요.</b> 데치고, 땀을 내듯 묵히고, 햇볕과 그늘에서 말리고, 다시 숙성하는 과정을 <b>수개월</b> 거쳐야 검고 촉촉한 바닐라빈이 됩니다."),
      ("1위 마다가스카르, 2위 인도네시아",
       "세계 바닐라 생산 1위는 마다가스카르, 2위는 <b>인도네시아</b>예요. 어디서 키우든 과정은 똑같아요. 하루뿐인 꽃, 사람 손으로 하는 수분, 몇 달의 숙성. 바닐라빈이 금값인 이유는 결국 <b>사람의 시간</b>이에요."),
    ],
    q=("집에 있는 '바닐라 향' 제품, 진짜 바닐라일까요?",
       "대부분은 아니에요. 시중의 '바닐라 향'은 바닐라빈에서 얻은 게 아니라 <b>따로 만든 바닐린</b>인 경우가 많아요. 성분표에 '바닐라빈', '바닐라 추출물'이 있는지 보면 구분할 수 있어요. 진짜 바닐라빈은 바닐린 말고도 수백 가지 향 성분이 함께 있어서 향이 훨씬 깊어요."),
    cta=dict(eye="아유타가 들여오는 바닐라빈", h="아유타 자바 바닐라빈",
             p="인도네시아 자바산 바닐라빈이에요. 집에서는 바닐라빈 슈가로, 카페에서는 시럽으로 써 보세요.",
             btns=[("recipe_vanilla_sugar.html","바닐라빈 슈가 만들기","btn"),(STORE,"바닐라빈 보러가기","btn2")]),
    sources=[("Vanilla (Wikipedia)","https://en.wikipedia.org/wiki/Vanilla"),
             ("Edmond Albius (Wikipedia)","https://en.wikipedia.org/wiki/Edmond_Albius")],
  ),
  dict(
    slug="lab-indonesia-001", series="INDONESIA", no="001", date="2026.11",
    title="인도네시아 이름에 '인도'가 들어간 이유",
    sub="인도와 붙어 있지도, 인도에 속한 적도 없는 나라.<br>그런데 왜 이름이 인도네시아일까요?",
    desc="인도와 땅이 붙어 있지도 않은 나라 이름에 왜 '인도'가 들어갔을까요? 1850년 학자들이 만든 이름이 나라 이름이 되기까지.",
    facts=[("이름이 생긴 해","1850년"),("뜻","인도 + 섬들"),("나라 이름이 된 해","1945년")],
    chapters=[
      ("유럽 사람들의 '인디즈'",
       "옛 유럽 사람들은 인도부터 중국 사이의 넓은 바다와 섬들을 통틀어 <b>'인디즈(the Indies)'</b>라고 불렀어요. 그래서 지금의 인도네시아는 오랫동안 <b>'네덜란드령 동인도'</b>로 불렸습니다. 이름부터 남이 붙인 이름이었던 거죠."),
      ("1850년, 학자가 만든 단어",
       "1850년, 싱가포르에서 활동하던 영국 학자 <b>제임스 로건</b>이 그리스어 <b>'인도스(인도)'</b>와 <b>'네소스(섬)'</b>를 합쳐 <b>'인도네시아'</b>라는 말을 썼어요. 뜻을 풀면 <b>'인도 쪽의 섬들'</b>이에요. 처음에는 지역을 가리키는 학술 용어였어요."),
      ("학자의 말에서 우리의 이름으로",
       "이 말을 자기 이름으로 받아들인 건 독립을 꿈꾸던 청년들이었어요. <b>1928년 '청년 맹세(숨파 프무다)'</b>에서 '하나의 조국, 하나의 민족, 하나의 언어, 인도네시아'를 외쳤고, <b>1945년 독립</b>과 함께 인도네시아는 정식 나라 이름이 됩니다. 식민지의 이름 대신, 스스로 고른 이름이었죠."),
      ("이름이 하나 더 있어요, 누산타라",
       "인도네시아 사람들에게는 더 오래된 이름도 있어요. 옛 자바어 <b>'누산타라'</b>, 풀면 '바깥의 섬들'이라는 뜻이에요. 지금도 '우리 섬나라'를 부를 때 자주 쓰고, 새로 짓고 있는 수도의 이름도 <b>누산타라</b>예요."),
    ],
    q=("이름에 다른 나라나 지역 이름이 숨어 있는 나라, 또 어디가 있을까요?",
       "인도네시아 바로 옆에 있어요. <b>파푸아뉴기니</b>의 '기니'는 아프리카 서쪽의 기니에서 왔어요. 16세기 유럽 탐험가가 이 섬 사람들이 아프리카 기니 사람들과 닮았다며 '새 기니'라고 불렀거든요. <b>뉴질랜드</b>도 네덜란드의 '제일란트' 지방에서 따온 이름이에요. 나라 이름에는 그 땅을 바라본 사람들의 시선이 담겨 있어요."),
    cta=dict(eye="섬마다 맛이 다른 나라", h="인도네시아 커피 산지 지도",
             p="수마트라, 자바, 발리, 술라웨시… 섬마다 다른 커피 산지를 실제 지형 지도에서 눌러 보세요.",
             btns=[("indonesia_origin_map.html","산지 지도 열기","btn")]),
    sources=[("Names of Indonesia (Wikipedia)","https://en.wikipedia.org/wiki/Names_of_Indonesia"),
             ("Nusantara (Wikipedia)","https://en.wikipedia.org/wiki/Nusantara"),
             ("Kompas, The Great Strides of Indonesia","https://www.kompas.id/baca/english/2020/10/28/the-great-strides-of-indonesia")],
  ),
  dict(
    slug="lab-coffee-001", series="COFFEE", no="001", date="2026.11",
    title="뜨거운 숯을 넣는 커피, 코피 조스",
    sub="족자카르타 기차역 앞 노점에서는<br>벌겋게 달군 숯을 커피잔에 그대로 넣어요.",
    desc="족자카르타 기차역 앞 노점의 명물, 뜨거운 숯을 넣는 커피 코피 조스. 이름의 유래부터 건강 이야기의 진실까지.",
    facts=[("도시","족자카르타"),("한 잔","5,000루피아"),("이름의 뜻","'조스!' 소리")],
    chapters=[
      ("기차역 앞, 수레 노점",
       "인도네시아 자바섬의 <b>족자카르타</b>. 기차역 앞 거리에는 밤마다 <b>앙크링안</b>이라 부르는 수레 노점이 늘어서요. 싼값에 간단한 음식과 커피를 파는 곳인데, 이 가운데 유명한 메뉴가 <b>한 잔에 5,000루피아</b>쯤 하는 코피 조스예요."),
      ("'조스!' 하는 소리",
       "만드는 법은 간단해요. 진하게 탄 커피에 화로에서 <b>벌겋게 달군 숯 한 덩이</b>를 그대로 넣어요. 숯이 커피에 닿는 순간 <b>'조스' 하는 소리</b>가 나는데, 이 소리가 그대로 이름이 됐어요. 코피는 인도네시아어로 커피예요."),
      ("속이 더부룩하던 상인의 우연",
       "전해지는 이야기로는 <b>속이 더부룩하던 노점 상인 릭 만</b>이 화로 속 숯을 커피에 빠뜨린 게 시작이었대요. 지금은 족자카르타에 가면 한 번은 마셔 본다는 <b>도시의 명물</b>이 됐어요."),
      ("속이 편해진다는 말, 사실일까요?",
       "현지에서는 숯이 속을 편하게 해 준다고들 하지만, <b>의학적으로 확인된 적은 없어요.</b> 2023년 말레이시아 보건 당국은 숯은 음식이 아니라며, <b>커피에 숯을 넣어 팔면 처벌받을 수 있다</b>고 경고하기도 했어요. 신기한 길거리 문화로 알아 두는 게 좋겠죠."),
    ],
    warn="※ 현지 문화를 소개하는 글이에요. 집에서 따라 하는 것은 권하지 않아요.",
    q=("숯이 들어간 커피, 기회가 된다면 마셔 보실 건가요?",
       "숯 맛보다 인도네시아 커피 자체가 궁금하다면, 아유타 생두 도감에서 섬과 산지마다 향미가 어떻게 다른지 먼저 살펴보세요. 같은 나라 커피인데도 꽤 달라요."),
    cta=dict(eye="인도네시아 커피, 숯 없이 맛보기", h="아유타 생두 도감",
             p="아유타가 직접 들여오는 인도네시아 생두를 산지·가공·향미별로 정리해 두었어요.",
             btns=[("bean_catalog.html","생두 도감 보기","btn"),(STORE,"원두 보러가기","btn2")]),
    sources=[("Kopi joss (Wikipedia)","https://en.wikipedia.org/wiki/Kopi_joss")],
  ),
  dict(
    slug="lab-vanilla-002", series="VANILLA", no="002", date="2026.11",
    title="바닐라 아이스크림에 들어가는 바닐라는 뭘까?",
    sub="하얀 아이스크림, 그런데 진짜 바닐라는 까만색이에요.<br>아이스크림 속 '바닐라'의 정체를 알아봐요.",
    desc="하얀 바닐라 아이스크림 속 바닐라는 진짜일까? 세상의 바닐라 향 가운데 진짜 열매에서 온 건 1%도 안 되는 이유와 원재료명으로 확인하는 법.",
    facts=[("진짜 열매에서 온 바닐라 향","1% 미만"),("바닐린 원료","약 85%가 석유화학"),("진짜 바닐라의 향 성분","수백 가지")],
    chapters=[
      ("하얀 아이스크림, 까만 바닐라",
       "바닐라 아이스크림은 하얗지만, 진짜 바닐라는 <b>까만색</b>이에요. '바닐라'는 향의 이름이 아니라 <b>난초 열매의 이름</b>이거든요. 아이스크림이 하얀 건 우유와 크림 색이에요."),
      ("까만 점의 정체",
       "길쭉한 초록 꼬투리를 따서 몇 달 동안 말리고 숙성하면, 까맣게 변하면서 우리가 아는 향이 생겨요. 그 꼬투리 안에는 <b>수천 개의 작은 씨앗</b>이 들어 있어요. 아이스크림 속 <b>까만 점</b>이 바로 이 씨앗이에요."),
      ("진짜 열매에서 온 향은 1%도 안 돼요",
       "그런데 대부분의 바닐라 아이스크림에는 이 열매가 들어가지 않아요. <b>세상의 바닐라 향 가운데 진짜 열매에서 온 건 1%도 안 되거든요.</b> 나머지는 향의 핵심 분자인 <b>바닐린</b>만 따로 만들어 내고, 그중 <b>약 85%는 석유화학 원료</b>로 만들어요."),
      ("가짜 바닐라는 나쁜 걸까요?",
       "꼭 그렇진 않아요. 분자만 보면 <b>똑같은 바닐린</b>이에요. 차이는 <b>깊이</b>에 있어요. 진짜 바닐라빈에는 바닐린 말고도 <b>수백 가지 향 성분</b>이 함께 들어 있어서, 향이 훨씬 둥글고 풍성해요."),
      ("원재료명으로 확인하는 법",
       "포장 뒷면의 <b>원재료명</b>을 보세요. <b>바닐라빈</b>이나 <b>바닐라추출물</b>이 적혀 있으면 진짜 바닐라가 들어간 거예요. <b>합성향료(바닐린)</b>만 적혀 있다면 따로 만든 바닐린이고요."),
    ],
    q=("까만 점이 하나도 없는 하얀 바닐라 아이스크림이라면?",
       "점이 없다고 무조건 가짜는 아니에요. <b>바닐라추출물</b>은 액체라서 점이 남지 않거든요. 가장 확실한 건 역시 <b>원재료명</b>이에요. 우리 집 냉동실 아이스크림, 한번 확인해 보세요."),
    cta=dict(eye="까만 점이 보이는 진짜 바닐라", h="아유타 자바 바닐라빈",
             p="인도네시아 자바산 바닐라빈이에요. 꼬투리를 갈라 씨앗을 긁어 넣으면, 집에서도 까만 점이 보이는 바닐라 아이스크림을 만들 수 있어요.",
             btns=[("recipe_vanilla_sugar.html","바닐라빈 슈가 만들기","btn"),(STORE,"바닐라빈 보러가기","btn2")]),
    sources=[("ScienceDaily (C&EN), Meeting demand for 'natural' vanilla","https://www.sciencedaily.com/releases/2016/09/160915133106.htm"),
             ("Vanillin (Wikipedia)","https://en.wikipedia.org/wiki/Vanillin")],
  ),
  dict(
    slug="lab-indonesia-002", series="INDONESIA", no="002", date="2026.11",
    title="섬나라 인도네시아의 섬 개수는?",
    sub="세계에서 가장 큰 섬나라.<br>그런데 섬 개수는 해마다 바뀌어요.",
    desc="인도네시아의 섬은 몇 개일까? 17,508개에서 13,466개로, 다시 17,380개로. 섬 개수가 해마다 바뀌는 이유와 섬으로 세는 기준.",
    facts=[("흔히 알려진 숫자","17,508개 (1987)"),("다시 세어 보니","13,466개 (2010)"),("최근 공식 발표","17,380개 (2024)")],
    chapters=[
      ("섬 개수가 해마다 바뀌는 나라",
       "인도네시아는 <b>세계에서 가장 큰 섬나라</b>예요. 그런데 섬이 몇 개냐고 물으면 답이 하나가 아니에요. <b>섬 개수가 해마다 바뀌거든요.</b>"),
      ("1987년의 17,508개",
       "흔히 알려진 숫자는 <b>17,508개</b>예요. 1987년에 인도네시아 <b>군 지도 기관</b>이 센 숫자인데, 오랫동안 교과서와 백과사전에 이 숫자가 실렸어요."),
      ("2010년, 다시 세니 13,466개",
       "그런데 정부가 3년에 걸쳐 섬을 하나하나 다시 확인해 보니, 2010년 결과는 <b>13,466개</b>였어요. 장부에서 <b>4천 개가 넘는 섬</b>이 사라진 셈이에요."),
      ("숫자가 다시 늘어나요",
       "이번엔 숫자가 다시 늘어나요. 2020년 <b>16,771개</b>, 2022년 <b>17,024개</b>, 그리고 인도네시아 정부 지리정보청(BIG)의 2024년 공식 발표는 <b>17,380개</b>예요."),
      ("섬이 새로 생긴 걸까요?",
       "아니에요. <b>세는 기준이 달라진 거예요.</b> 밀물 때 물에 잠기는 <b>모래톱이나 암초</b>는 섬으로 치지 않고, <b>이름과 정확한 위치</b>가 확인된 섬만 공식 숫자에 들어가요. 확인 작업은 지금도 이어지고 있어서, 숫자는 앞으로도 바뀔 수 있어요."),
    ],
    q=("인도네시아 섬 개수, 몇 개라고 알고 계셨나요?",
       "아마 <b>17,508개</b>나 '1만 7천여 개'로 배운 분이 많을 거예요. 지금 공식 숫자는 <b>17,380개(2024)</b>예요. 그만큼 섬이 많다 보니, 같은 나라 안에서도 섬마다 문화와 커피 맛이 꽤 달라요."),
    cta=dict(eye="1만 7천여 개 섬 가운데 커피 섬들", h="섬으로 찾기",
             p="수마트라, 자바, 발리, 술라웨시, 누사틍가라, 파푸아. 커피가 나는 섬들을 지도에서 눌러 보세요.",
             btns=[("index.html#islands","섬으로 찾기","btn"),("indonesia_origin_map.html","산지 지도 열기","btn2")]),
    sources=[("BIG, Rilis Jumlah Pulau (2024)","https://www.big.go.id/uploads/downloads/Dokumen/Rilis_Jumlah_Pulau.pdf"),
             ("Mongabay, Indonesia adds more than 1,100 to the official tally of its islands","https://news.mongabay.com/2017/01/indonesia-adds-more-than-1100-to-the-official-tally-of-its-islands")],
  ),
  dict(
    slug="lab-coffee-002", series="COFFEE", no="002", date="2026.11",
    title="루왁 커피는 왜 비쌀까?",
    sub="'고양이 똥 커피'로 알려진 루왁 커피.<br>그런데 루왁은 고양이가 아니에요.",
    desc="'고양이 똥 커피'로 알려진 루왁 커피. 루왁은 사실 사향고양이이고, 19세기 인도네시아 농부들에게서 시작된 커피가 세계에서 가장 비싼 커피가 된 이유와 그 뒷면.",
    facts=[("루왁의 정체","사향고양이"),("시작","19세기 인도네시아"),("야생 루왁 커피","1kg 100만 원 넘기도")],
    chapters=[
      ("루왁은 고양이가 아니에요",
       "흔히 <b>'고양이 똥 커피'</b>로 알려진 루왁 커피. 그런데 루왁은 고양이가 아니라 <b>사향고양이</b>라는 다른 동물이에요. 인도네시아어로 '루왁(luwak)'이라고 불러서 코피 루왁이라는 이름이 붙었어요."),
      ("과육만 소화되고 씨앗은 그대로",
       "루왁이 좋아하는 건 <b>잘 익은 빨간 커피 열매</b>예요. 커피콩은 원래 이 열매 속에 든 <b>씨앗</b>이에요. 루왁이 열매를 먹으면 <b>과육만 소화되고 씨앗은 그대로</b> 나와요."),
      ("시작은 19세기 인도네시아",
       "시작은 19세기, 인도네시아가 네덜란드 식민지였던 때예요. <b>네덜란드 식민 정부가 농부들이 기른 커피를 못 가져가게 하자</b>, 농부들은 루왁의 배설물에서 씨앗을 주워 씻고 볶아 커피를 끓였어요."),
      ("세계에서 가장 비싼 커피 중 하나",
       "그런데 이 커피가 어느새 <b>세계에서 가장 비싼 커피</b> 중 하나가 됐어요. 지금도 야생 루왁 커피는 <b>1kg에 100만 원</b>이 넘기도 해요. 루왁이 가장 잘 익은 열매만 골라 먹고, 배 속 효소가 단백질을 분해해 맛이 부드러워진다고들 해요. 게다가 숲에서 하나하나 주워야 해서 <b>양이 아주 적어요.</b>"),
      ("마트 속 루왁 커피, 전부 진짜일까요?",
       "값이 비싸다 보니 <b>가짜를 루왁 커피로 속여 파는 일</b>이 적지 않아요. 진짜라도 상당수는 <b>좁은 우리에 갇힌 루왁</b>에게서 나와요. 억지로 열매만 먹이며 키우는 방식이라 동물 학대라는 비판을 받고 있어요."),
    ],
    q=("그래서 루왁 커피는 무슨 맛일까요?",
       "산미가 적고 부드럽다는 평이 많아요. 하지만 커피 전문가들 사이에서는 <b>\"평범하다\"</b>, <b>\"값의 대부분은 이야기 값\"</b>이라는 평가도 있어요. 인도네시아 커피의 진짜 매력은 루왁보다 <b>섬마다 다른 산지의 맛</b>에 있어요."),
    cta=dict(eye="루왁 없이도 맛있는 인도네시아 커피", h="아유타 생두 도감",
             p="아유타가 직접 들여오는 인도네시아 생두를 산지·가공·향미별로 정리해 두었어요.",
             btns=[("bean_catalog.html","생두 도감 보기","btn"),(STORE,"원두 보러가기","btn2")]),
    sources=[("Britannica, Kopi luwak","https://www.britannica.com/topic/Kopi-Luwak"),
             ("National Geographic, The Disturbing Secret Behind the World's Most Expensive Coffee","https://www.nationalgeographic.com/news/2016/04/160429-kopi-luwak-captive-civet-coffee-Indonesia/")],
  ),
  dict(
    slug="lab-vanilla-003", series="VANILLA", no="003", date="2026.12",
    title="바닐라빈에 문신을 새기는 이유",
    sub="잉크 없이 바늘로 찍은 작은 흉터.<br>바닐라빈의 '문신'은 농부의 이름 첫 글자예요.",
    desc="바닐라빈에 새긴 작은 무늬는 농부의 이름 첫 글자. 은보다 비싸진 바닐라를 도둑에게서 지키기 위해 마다가스카르 농부들이 써 온 방법.",
    facts=[("2018년 바닐라 값","1kg 약 600달러"),("도난 추산","한 해 수확의 약 10%"),("문신의 뜻","농부 이름 첫 글자")],
    chapters=[
      ("잉크 없는 문신",
       "어떤 바닐라빈에는 <b>문신</b>이 있어요. 잉크가 아니라 <b>바늘로 찍은 작은 흉터</b>예요. 새긴 건 <b>농부의 이름 첫 글자</b>나 농가만의 무늬예요. 왜 이런 걸 할까요? 바닐라가 너무 비싸서예요."),
      ("은보다 비싼 바닐라",
       "2018년, 바닐라 값은 <b>1kg에 600달러</b> 가까이 올랐어요. 무게로 따지면 <b>은보다 비싼</b> 값이었어요. 세계 바닐라의 대부분을 만드는 마다가스카르에서는 이 값이 곧 문제가 됐어요."),
      ("밤마다 밭에 드는 도둑",
       "밤마다 밭에 <b>도둑</b>이 들었어요. <b>한 해 수확의 10%가 사라졌다</b>는 추산도 있어요. 같은 해, 마다가스카르의 한 바닐라 농부가 <b>창과 손으로 만든 총</b>을 들고 밤새 밭을 순찰하는 모습이 보도되기도 했어요."),
      ("바닐라 때문에 생긴 비극",
       "도둑이 붙잡히면 경찰 대신 <b>마을 사람들이 직접 벌을 주는</b> 일까지 벌어졌어요. 바닐라를 둘러싼 다툼으로 <b>목숨을 잃는 사람</b>까지 생겼어요."),
      ("까맣게 말라도 남는 표시",
       "그래서 농부들이 오래전부터 써 온 방법이 바로 이 문신이에요. <b>초록색 열매일 때 새긴 표시는 까맣게 말라도 그대로 남거든요.</b> 표시와 파는 사람이 다르면 훔친 바닐라라는 게 바로 드러나요. 그래서 이 무늬는 <b>누군가 밤새 지켜 낸 바닐라</b>라는 뜻이기도 해요."),
    ],
    q=("집에 있는 바닐라빈에도 무늬가 있을까요?",
       "있을 수도 있어요. 주로 <b>마다가스카르</b>에서 쓰는 방법이라, 산지에 따라서는 무늬가 없는 경우도 많아요. 무늬가 없다고 품질이 떨어지는 건 아니니 걱정하지 않으셔도 돼요. 꼬투리를 불빛에 비춰 한번 자세히 들여다보세요."),
    cta=dict(eye="인도네시아에서 온 바닐라빈", h="아유타 자바 바닐라빈",
             p="세계 2위 바닐라 생산국 인도네시아, 자바산 바닐라빈이에요. 집에서는 바닐라빈 슈가로, 카페에서는 시럽으로 써 보세요.",
             btns=[("recipe_vanilla_sugar.html","바닐라빈 슈가 만들기","btn"),(STORE,"바닐라빈 보러가기","btn2")]),
    sources=[("DHL, In Madagascar, producing the world's favorite flavor is no plain vanilla","https://lot.dhl.com/in-madagascar-producing-the-worlds-favorite-flavor-is-no-plain-vanilla/"),
             ("Euronews (2018), Vanilla villainy eats away at Madagascar's sweet reputation","https://www.euronews.com/2018/07/26/vanilla-villainy-eats-away-at-madagascars-sweet-reputation"),
             ("Gulf News, Madagascar's vanilla wars","https://gulfnews.com/world/africa/madagascars-vanilla-wars-prized-spice-drives-death-and-deforestation-1.2197215"),
             ("gebana, Vanilla from 1,780 family farmers","https://www.gebana.com/eu-en/blog/vanilla-from-1-780-family-farmers")],
  ),
  dict(
    slug="lab-indonesia-003", series="INDONESIA", no="003", date="2026.12",
    title="인도네시아 국기 vs 모나코 국기",
    sub="위는 빨강, 아래는 하양. 거의 똑같은 두 국기.<br>어떻게 구분하고, 누가 먼저였을까요?",
    desc="거의 똑같은 인도네시아 국기와 모나코 국기. 모양과 빨간색으로 구분하는 법, 1952년 모나코의 변경 요청과 인도네시아의 거절, 그리고 폴란드 국기까지.",
    facts=[("인도네시아 국기","가로 3 : 세로 2"),("모나코 국기","가로 5 : 세로 4"),("모나코의 변경 요청","1952년")],
    chapters=[
      ("거의 똑같은 두 국기",
       "위는 빨강, 아래는 하양. <b>인도네시아 국기</b>와 <b>모나코 국기</b>는 거의 똑같아요. 나란히 놓고 보지 않으면 구분하기 어려울 정도예요."),
      ("구분하는 방법은 모양과 빨강",
       "구분하는 방법은 <b>모양</b>이에요. 인도네시아 국기는 <b>가로 3 : 세로 2</b>로 길쭉하고, 모나코 국기는 <b>가로 5 : 세로 4</b>로 정사각형에 더 가까워요. 빨간색도 살짝 달라서, <b>모나코 쪽이 조금 더 짙어요.</b>"),
      ("누가 먼저였을까요?",
       "모나코는 <b>1881년</b>에 지금의 국기를 정했어요. 인도네시아는 <b>1945년 8월 17일</b>, 독립을 선언한 날 이 국기를 처음 올렸고요. 그 국기는 훗날 초대 대통령이 된 <b>수카르노의 아내 파트마와티</b>가 천 두 조각을 손으로 꿰매 만든 것이었어요."),
      ("1952년, 바꿔 달라는 요청",
       "<b>1952년</b>, 모나코는 인도네시아에 국기를 바꿔 달라고 요청했어요. 인도네시아의 대답은 <b>거절</b>이었어요. 이 빨강과 하양은 <b>13세기 마자파힛 왕국</b> 때부터 써 온 색이라는 이유였어요."),
      ("모나코도 할 말은 있어요",
       "모나코의 빨강과 하양도 역사가 길어요. 왕가인 <b>그리말디 가문</b>이 적어도 <b>1339년</b>부터 써 온 색이거든요. 결국 두 나라는 <b>지금도 거의 같은 국기</b>를 쓰고 있어요. 두 국기가 닮은 건 순전히 우연이라고 해요."),
    ],
    q=("이 국기를 위아래로 뒤집으면?",
       "이번엔 <b>폴란드 국기</b>와 헷갈리기 시작해요. 폴란드 국기는 <b>위가 하양, 아래가 빨강</b>이에요. 비율도 가로 8 : 세로 5로 조금 달라요."),
    cta=dict(eye="빨강과 하양의 나라, 커피 섬들", h="섬으로 찾기",
             p="수마트라, 자바, 발리, 술라웨시… 섬마다 다른 커피 산지를 지도에서 눌러 보세요.",
             btns=[("index.html#islands","섬으로 찾기","btn"),("indonesia_origin_map.html","산지 지도 열기","btn2")]),
    sources=[("Britannica, flag of Indonesia","https://www.britannica.com/topic/flag-of-Indonesia"),
             ("Britannica, flag of Monaco","https://www.britannica.com/topic/flag-of-Monaco"),
             ("Wikipedia, Flag of Monaco","https://en.wikipedia.org/wiki/Flag_of_Monaco"),
             ("Wikipedia, Indonesia–Monaco relations","https://en.wikipedia.org/wiki/Indonesia%E2%80%93Monaco_relations"),
             ("FOTW, Indonesia","https://crwflags.com/fotw/flags/id.html")],
  ),
]


UI = {
 "ko": dict(back="← LAB 노트", glance="한눈에", story="이야기", q="궁금증 하나", ans="아유타의 답 보기", ref="참고",
            all_prev="← LAB 노트", all_next="LAB 노트 →", all_t="전체 목록", site="아유타 커피랩", shot="쇼츠 장면",
            foot=FOOT, cover="쇼츠 표지"),
 "en": dict(back="← LAB Notes", glance="At a glance", story="The story", q="One question", ans="Show Ayuta's answer", ref="Sources",
            all_prev="← LAB Notes", all_next="LAB Notes →", all_t="All notes", site="AYUTA COFFEE LAB", shot="Scene from the Short",
            foot='<div class="foot"><b>AYUTA COFFEE LAB</b><br>Indonesian Coffee &amp; Vanilla Archive</div>', cover="Short cover"),
}
IMG = {n["slug"]: n["slug"][4:] for n in NOTES}
# 장면 사진은 핵심 2장만: 장 번호(1부터)
SHOTS = {"lab-vanilla-001": (2, 3), "lab-indonesia-001": (2, 4), "lab-coffee-001": (1, 2),
         "lab-vanilla-002": (2, 5), "lab-indonesia-002": (4, 5), "lab-coffee-002": (2, 3),
         "lab-vanilla-003": (3, 5), "lab-indonesia-003": (2, 4)}


def L(n, lang):
    """note dict in the given language (falls back to Korean fields)."""
    if lang == "ko":
        return n
    d = dict(n); d.update(NOTES_EN[n["slug"]]); d.setdefault("warn", None)
    if "warn" not in NOTES_EN[n["slug"]]: d["warn"] = None
    return d


def note_page(i, lang="ko"):
    u = UI[lang]; P = "../" if lang == "en" else ""
    n = L(NOTES[i], lang)
    sc = SERIES[n["series"]]
    code = f"{n['series']} LAB {n['no']}"
    im = IMG[n["slug"]]
    facts = "".join(f'<div class="fa"><div class="l">{l}</div><div class="v">{v}</div></div>' for l, v in n["facts"])
    used = set()
    lk = (lambda h: autolink(h, used)) if lang == "ko" else (lambda h: h)
    chs = "".join(
        f'<section class="ch"><div class="n">{k+1:02d}</div><h2>{h}</h2><p>{lk(p)}</p>'
        + (f'<figure class="shot"><img src="{P}img/lab/{im}-{k+1}.jpg" width="720" height="867" loading="lazy" alt="{u["shot"]}: {re.sub("<[^>]+>", "", h)}"></figure>' if k + 1 in SHOTS[n["slug"]] else "")
        + '</section>'
        for k, (h, p) in enumerate(n["chapters"]))
    warn = f'<div class="warn">{n["warn"]}</div>' if n.get("warn") else ""
    q, a = n["q"]
    c = n["cta"]
    ext = lambda x: ' target="_blank" rel="noopener"' if x.startswith("http") else ""
    btns = "".join(f'<a class="{cls}" href="{x}"{ext(x)}>{t}</a>' for x, t, cls in c["btns"])
    src = "".join(f'<li><a href="{x}" target="_blank" rel="noopener">{t}</a></li>' for t, x in n["sources"])
    prev = L(NOTES[i-1], lang) if i > 0 else None
    nxt = L(NOTES[i+1], lang) if i < len(NOTES)-1 else None
    pn = '<nav class="pn">'
    pn += (f'<a href="{prev["slug"]}.html"><div class="d">← {prev["series"]} LAB {prev["no"]}</div><div class="t">{prev["title"]}</div></a>' if prev else f'<a href="lab.html"><div class="d">{u["all_prev"]}</div><div class="t">{u["all_t"]}</div></a>')
    pn += (f'<a class="nx" href="{nxt["slug"]}.html"><div class="d">{nxt["series"]} LAB {nxt["no"]} →</div><div class="t">{nxt["title"]}</div></a>' if nxt else f'<a class="nx" href="lab.html"><div class="d">{u["all_next"]}</div><div class="t">{u["all_t"]}</div></a>')
    pn += "</nav>"
    title = f"{re.sub('<[^>]+>', '', n['title'])} · {code} · {u['site']}"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
{meta(title, n['desc'], n['slug'], lang=lang)}
<style>{LAB_CSS}
  :root{{--sc:{sc}}}
  .eyebrow{{color:var(--sc)}}
</style>
</head>
<body>
<div class="wrap">
  <div class="topbar"><a class="back" href="lab.html">{u["back"]}</a>{lang_switch(n["slug"] + ".html", lang)}</div>
  <header class="hd" style="text-align:left">
    <div class="tx">
      <div class="eyebrow" style="justify-content:flex-start">{code}</div>
      <h1>{n['title']}</h1>
      <p class="sub">{n['sub']}</p>
      <div class="meta">{u['site']} · {n['date']}</div>
    </div>
    <div class="cover"><img src="{P}img/lab/{im}-cover.jpg" width="540" height="960" alt="{u['cover']}: {re.sub('<[^>]+>', '', n['title'])}"></div>
  </header>

  <div class="label">{u["glance"]}</div>
  <div class="facts">{facts}</div>

  <div class="label">{u["story"]}</div>
  {chs}
  {warn}

  <div class="label">{u["q"]}</div>
  <div class="q"><div class="qq">{q}</div><details><summary>{u["ans"]}</summary><p class="qa">{a}</p></details></div>

  <div class="cta">
    <div class="eye">{c['eye']}</div>
    <h2>{c['h']}</h2>
    <p>{c['p']}</p>
    <div class="btns">{btns}</div>
  </div>

  <div class="label">{u["ref"]}</div>
  <ul class="src">{src}</ul>

  {pn}
  {u["foot"]}
</div>
</body>
</html>
"""


HUB_CSS = BASE_CSS + """
  .lede{color:var(--ink-soft);font-size:13.5px;line-height:1.8;text-align:center;margin:14px auto 0;max-width:470px}
  .filters{display:flex;flex-wrap:wrap;justify-content:center;gap:7px;margin-top:22px}
  .filters button{font-family:var(--mono);font-size:10.5px;font-weight:700;letter-spacing:.1em;padding:7px 12px;border-radius:20px;border:1px solid var(--line);background:var(--card);color:var(--ink-soft);cursor:pointer}
  .filters button[aria-pressed="true"]{background:var(--ink);color:#f3ead9;border-color:var(--ink)}
  .list{display:flex;flex-direction:column;gap:11px;margin-top:18px}
  .item{display:flex;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--sc);border-radius:14px;padding:12px 16px 12px 12px;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s}
  .item:hover{transform:translateY(-2px);box-shadow:0 10px 24px -14px rgba(36,28,23,.4)}
  .item img{flex:none;width:62px;height:110px;object-fit:cover;border-radius:8px;border:1px solid var(--line-soft)}
  .item .b{flex:1;min-width:0}
  .item .c{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.14em;color:var(--sc)}
  .item .t{font-size:16.5px;font-weight:800;letter-spacing:-.015em;margin-top:5px;line-height:1.4}
  .item .d{font-size:13px;color:var(--ink-soft);margin-top:6px;line-height:1.65}
  .soonrow{border:1px dashed var(--line);border-radius:14px;padding:14px 18px;text-align:center;font-size:12.5px;color:var(--mud)}
  @media(prefers-reduced-motion:reduce){.item{transition:none}.item:hover{transform:none}}
"""

HUB_UI = {
 "ko": dict(title="LAB 노트 · 아유타 커피랩", desc="쇼츠로 본 커피와 바닐라, 인도네시아 이야기를 글로 자세히 정리했어요. 산지에서 보고 배운 이야기를 아유타 커피랩이 기록합니다.",
            back="← 아유타 커피랩", h="LAB 노트", sub="쇼츠에서 본 이야기, 여기서 자세히",
            lede="인도네시아 커피 전문가가 산지에서 보고 배운 커피와 바닐라, 인도네시아 이야기를 기록해요. 새 노트는 계속 추가될 거예요.",
            all="전체", soon="다음 LAB 노트를 준비하고 있어요", grp="시리즈"),
 "en": dict(title="LAB Notes · AYUTA COFFEE LAB", desc="Stories of coffee, vanilla and Indonesia from our Shorts, written up in depth by AYUTA COFFEE LAB.",
            back="← AYUTA COFFEE LAB", h="LAB Notes", sub="Stories from our Shorts, in depth",
            lede="An Indonesian coffee specialist's notes on coffee, vanilla and Indonesia, from what was seen and learned at the origin. More notes are on the way.",
            all="All", soon="The next LAB note is in the works", grp="Series"),
}


def hub(lang="ko"):
    h = HUB_UI[lang]; P = "../" if lang == "en" else ""
    items = "".join(
        f'<a class="item" data-s="{n["series"]}" style="--sc:{SERIES[n["series"]]}" href="{n["slug"]}.html">'
        f'<img src="{P}img/lab/{IMG[n["slug"]]}-cover.jpg" width="540" height="960" alt="" loading="lazy">'
        f'<div class="b"><div class="c">{n["series"]} LAB {n["no"]}</div><div class="t">{n["title"]}</div><div class="d">{n["desc"]}</div></div></a>'
        for n in (L(x, lang) for x in reversed(NOTES)))
    foot = UI[lang]["foot"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
{meta(h["title"], h["desc"], "lab", lang=lang)}
<style>{HUB_CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="topbar"><a class="back" href="index.html">{h["back"]}</a>{lang_switch("lab.html", lang)}</div>
  <header>
    <div class="eyebrow">LAB NOTES</div>
    <h1>{h["h"]}</h1>
    <p class="sub">{h["sub"]}</p>
    <p class="lede">{h["lede"]}</p>
  </header>
  <div class="filters" role="group" aria-label="{h["grp"]}">
    <button aria-pressed="true" data-f="">{h["all"]}</button>
    <button aria-pressed="false" data-f="COFFEE">COFFEE</button>
    <button aria-pressed="false" data-f="VANILLA">VANILLA</button>
    <button aria-pressed="false" data-f="INDONESIA">INDONESIA</button>
  </div>
  <div class="list">
    {items}
    <div class="soonrow">{h["soon"]}</div>
  </div>
  {foot}
</div>
<script>
  document.querySelectorAll('.filters button').forEach(b=>b.addEventListener('click',()=>{{
    const f=b.dataset.f;
    document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));
    document.querySelectorAll('.item').forEach(it=>{{it.style.display=(!f||it.dataset.s===f)?'':'none'}});
  }}));
</script>
</body>
</html>
"""


if __name__ == "__main__":
    import sys, os
    out = sys.argv[1]
    os.makedirs(f"{out}/en", exist_ok=True)
    for lang, d in (("ko", out), ("en", out + "/en")):
        for i, n in enumerate(NOTES):
            open(f"{d}/{n['slug']}.html", "w").write(note_page(i, lang))
        open(f"{d}/lab.html", "w").write(hub(lang))
    open(f"{out}/favicon.svg", "w").write(FAVICON)
    print("ok")

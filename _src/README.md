# 아유타 커피랩 생성 코드

사이트의 일부 페이지는 이 폴더의 파이썬 코드로 만들어요. 고칠 때는 HTML을 직접 고치지 말고 여기를 고친 뒤 다시 만들어요.

| 파일 | 만드는 페이지 |
| --- | --- |
| `archive.py` | `index.html`(아카이브 메인), `island-*.html`(섬 6곳), `origin-*.html`(산지 16곳), `sitemap.xml`, `robots.txt` |
| `lab.py` | `lab.html`(LAB 노트 목록), `lab-*-001.html`(LAB 노트), `favicon.svg` |
| `recipe_hub.py` | `recipe.html`(홈 레시피 목록) |
| `origins.json` | 산지 16곳 자료 (`indonesia_origin_map.html`에서 꺼낸 것) |
| `mapgeo.json` | 메인 섬 지도용 지형 조각과 산지 핀 위치 |
| `common.py` | 공통 색·글꼴·공유 미리보기 태그 |

직접 만든 페이지(코드로 만들지 않음): `indonesia_origin_map.html`, `bean_catalog.html`, `cafe_pricing.html`, `recipe_vanilla_sugar.html`

## 다시 만들기

```bash
cd _src
python3 lab.py ..
python3 recipe_hub.py ..
LAB_CONTACT_EMAIL=협업메일주소 python3 archive.py ..
```

`LAB_CONTACT_EMAIL`을 주면 메인 맨 아래에 협업 메일 링크가 생겨요. 없으면 그 링크만 빠져요.

## 새 LAB 노트 더하기

`lab.py`의 `NOTES` 목록에 하나를 더하고 `lab.py`와 `archive.py`를 다시 돌려요. 섬과 이어지는 이야기면 `archive.py`의 `NOTE_ISLAND`에도 적어요.

이 폴더는 `.vercelignore`로 사이트에 올라가지 않아요.

## 영문판 (/en/)
- 영문 텍스트는 `i18n_en.py`에 있어요 (섬·산지·LAB 노트). 한국어 데이터를 고치면 같은 항목의 영문도 같이 고쳐 주세요.
- `python3 archive.py <저장소>` 와 `python3 lab.py <저장소>` 를 돌리면 한국어(루트)와 영문(`en/`)이 함께 만들어져요.
- 지도·생두 도감·계산기·레시피는 한국어만 있어요. 영문 페이지에서는 "(Korean)"으로 표시해 연결해요.
- LAB 노트 이미지: `img/lab/<노트>-cover.jpg` (표지) + 장면 2장. 어떤 장면을 넣을지는 `lab.py`의 `SHOTS`.

## 용어 사전 (glossary.html)
- 용어는 `glossary_data.py`에 적어요: (용어, 검색 별칭, 풀이, 관련 링크).
- 생두 도감(`bean_catalog.html`)의 '용어 풀이'도 자동으로 사전과 메인 검색에 들어가요. 별칭은 `archive.py`의 `GLOSS_ALIAS`.
- 메인 검색창에서 용어를 치면 풀이가 바로 보이고, 누르면 사전의 그 용어로 가요.

## 새 소식 한 줄 (메인 맨 위)
- `updates.py`의 `UPDATES` 맨 앞 항목이 메인 맨 위에 떠요. 새 소식은 맨 앞에 추가하세요. 휴대폰에서 잘리지 않게 한국어는 20자 안팎으로.

## 산지 보강 (origin_deep.py)
- 산지 페이지 '숫자로 보기·더 자세히·출처' 칸은 `origin_deep.py`의 `DEEP`에 slug별로 적어요 (ko/en). 지금은 가요.

## 용어 자동 링크
- 한국어 페이지(산지·섬·LAB 노트) 본문에 `glossary_data.py`의 `LINK_KEYS`에 있는 말이 나오면 용어 사전으로 자동 연결돼요. 페이지마다 같은 용어는 처음 한 번만.
- 새 용어를 연결하려면 `GLOSS`에 용어를 넣고, `LINK_KEYS`에 "본문 속 표현": "사전 용어 이름"을 추가하세요. 공용 코드는 `gloss.py`.

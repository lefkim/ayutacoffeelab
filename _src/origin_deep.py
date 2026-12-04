# 산지 페이지 '자세히' 보강 자료 (origin-*.html 에 들어가요)
# 산지마다 ko / en 두 벌. 숫자와 날짜는 sources 에 근거가 있어야 해요.
# chapters: (제목, 본문 HTML)  facts: (항목, 값)  sources: (이름, URL)

DEEP = {
 "origin-gayo": {
  "updated": "2026.12",
  "ko": dict(
    facts=[("커피 재배 면적", "약 10만 ha (서울의 1.7배)"), ("고도", "900–1,700m"), ("수확", "9월 – 이듬해 5·6월"), ("지리적 표시", "인도네시아 2010 · EU 2017")],
    chapters=[
      ("가요 고원은 어디일까요",
       "인도네시아 수마트라 북쪽 끝, 아체주의 한가운데에 있는 산악 지대예요. 바다에서 멀리 떨어진 높은 땅이죠. 행정 구역으로는 <b>중부 아체(Aceh Tengah)·베네르 메리아(Bener Meriah)·가요 루에스(Gayo Lues)</b> 세 군이고, 중심 도시는 해발 1,200m쯤에 자리한 <b>타케곤(Takengon)</b>이에요. 이 땅의 주인은 아체 해안 사람들과 말도 문화도 다른 <b>가요족</b>이고, 커피 이름도 이들에게서 왔어요."),
      ("라웃 타와르 호수, 가요 커피의 심장",
       "타케곤 바로 동쪽에는 <b>라웃 타와르 호수(Danau Laut Tawar)</b>가 펼쳐져 있어요. 길이 17km, 넓이 5,472ha로 <b>여의도의 약 19배</b>예요. 가요 사람들은 '룻 타와르(Lut Tawar)'라고 불러요. 이름은 '민물(tawar) 바다(laut)'라는 뜻인데, 파도 소리가 바다처럼 들려서 붙었다고 해요. 수마트라를 길게 가르는 단층과 화산 활동이 함께 만든 호수예요."
       "<br><br>이 호수를 둘러싼 비탈이 가요 커피의 중심지예요. 좋은 아라비카가 자라는 조건이 여기 다 모여 있어요."
       "<ul><li><b>고도</b> · 호수는 해발 1,200m 안팎에 있고, 둘레의 커피밭은 비탈을 따라 1,700m까지 올라가요.</li>"
       "<li><b>기후</b> · 평균 기온 16–24°C, 연 강수량 약 1,800mm, 습도 80% 이상. 아라비카가 천천히 익기 좋은 서늘하고 촉촉한 날씨예요.</li>"
       "<li><b>흙</b> · 화산재가 쌓여 생긴 <b>화산회토(안도솔)</b>예요. 물이 잘 빠지고 양분이 많아요.</li>"
       "<li><b>호수</b> · 넓은 물이 둘레의 기온과 습도를 누그러뜨려요. 타케곤의 아침은 오전 9시쯤까지 안개와 이슬이 머물 때가 많아요.</li></ul>"
       "호숫가 마을 사람들은 커피밭을 돌보고, 호수에서 고기를 잡고, 둘레에서 채소와 아보카도를 길러요. 가요 커피 이야기가 이 호수에서 시작되는 이유예요."),
      ("네덜란드가 '미래의 작물'이라 부른 커피",
       "가요 고원은 오랫동안 바깥 세력이 들어오기 어려운 곳이었어요. 네덜란드는 아체 전쟁 끝에 <b>1904년</b>에야 이곳을 장악했고, 타케곤을 행정 중심지로 삼았어요. 서늘한 고원이 커피에 알맞다는 걸 안 네덜란드와 유럽 투자자들은 커피 농장을 열었고, 이 커피를 <b>'미래의 작물(The Crop of the Future)'</b>이라 불렀어요. <b>1933년</b>에는 타케곤 일대에 커피밭이 <b>13,000ha</b>(여의도의 약 45배)를 넘었어요. 새 작물을 빨리 받아들인 가요 사람들도 집 가까운 작은 땅에 커피를 심기 시작했어요."),
      ("수만 가구의 작은 커피밭",
       "지금 가요 고원의 아라비카 재배 면적은 <b>약 10만 ha</b>, 서울 면적의 1.7배쯤이에요(2020년, 중부 아체 49,030ha · 베네르 메리아 49,496ha · 가요 루에스 4,770ha). 큰 농장보다는 <b>한 집에 1ha 안팎</b>의 작은 밭이 대부분이고, 부모·조부모 대부터 커피를 키워 온 집이 많아요. 중부 아체와 베네르 메리아 주민의 <b>약 90%가 아라비카 커피로 생계를 잇는다</b>는 말이 나올 정도예요. 농가들은 협동조합으로 모여 <b>공정무역·유기농 인증</b>을 받는 경우가 많은데, 2014년에는 인도네시아 첫 <b>여성 공정무역 커피 협동조합(KKWG)</b>도 이곳에서 생겼어요."),
      ("팀팀, 아텡, 보르보르",
       "가요 커피는 한 품종이 아니라 <b>여러 품종이 섞여</b> 자라요. 지리적 표시 명세서에 오른 품종은 <b>팀팀(Timtim)·아텡 잘룩(Ateng Jaluk)·보르보르(Borbor)·P-88·S795</b>예요. 팀팀은 티모르 하이브리드 계열, 아텡은 카티모르 계열을 부르는 현지 이름이에요. 전통적으로 쓰여 온 품종은 스무 가지쯤 된다고 해요. 인도네시아 농업부는 이 고원에 맞는 품종으로 <b>가요 1·가요 2·가요 3</b>을 따로 골라 보급하고 있어요. 그늘나무로는 <b>람토로(lamtoro)·귤·아보카도</b>를 함께 심어요."),
      ("가요의 맛을 만드는 길링 바사",
       "가요 커피의 대표 가공은 수마트라식 <b>길링 바사(웻헐)</b>예요. 지리적 표시 기준을 보면 순서가 꽤 엄격해요. 따는 열매의 <b>85% 이상이 빨갛게 익은 것</b>이어야 하고, 딴 날 바로 과육을 벗겨 하룻밤 발효해요. 파치먼트를 잠깐 말려 수분이 <b>40% 안팎일 때</b> 속껍질까지 벗기고, 생두 상태로 <b>12%까지</b> 다시 말려요. 비가 잦은 고원에서 빨리 말리고 빨리 팔 수 있는 방법이라 자리 잡았어요. 기준서가 꼽는 맛은 <b>밝은 산미, 적은 쓴맛, 견과·초콜릿·캐러멜·과일 향, 묵직한 바디와 긴 여운</b>이에요. 요즘은 워시드·허니·내추럴로 가공한 가요도 늘고 있어요."),
      ("'가요'라는 이름을 되찾기까지",
       "가요 커피는 이름 때문에 곤란을 겪은 적이 있어요. 1999년 네덜란드의 한 회사가 <b>'Gayo Mountain Coffee'를 상표로 등록</b>했고, 2008년에는 아체 수출업자들에게 유럽에서 포장에 '가요'라는 말을 쓰지 말라는 편지를 보냈어요. 가요 농민 단체는 이름을 지키려고 지리적 표시를 신청했고, <b>2010년 4월 28일</b> 인도네시아 지리적 표시로 등록됐어요. 이어 <b>2017년 5월</b>에는 EU에서도 보호받는 지리적 표시(PGI)가 됐어요. <b>EU PGI를 받은 첫 인도네시아 제품</b>이에요."),
      ("아체 사람들의 커피 한 잔",
       "아체는 '백만 개의 커피집이 있는 땅'이라는 말을 들을 만큼 <b>와룽 코피(동네 커피집)</b>가 많아요. 반다아체의 커피집은 가요 고원 농가에서 원두를 사서 볶아 써요. 가장 사랑받는 메뉴는 블랙커피 다음으로 <b>산게르(Sanger)</b>예요. 커피에 연유와 설탕을 조금 넣되 커피 맛이 앞서게 만든 잔이에요. 이름은 '서로 이해한다'는 뜻의 말에서 왔다고 해요. 전통 커피집에서는 <b>천 주머니에 커피를 걸러</b> 높이 따르며 거품을 내요."),
      ("가요 고원에 가면",
       "타케곤에서는 <b>라웃 타와르 호숫가의 커피집</b>에서 호수를 내려다보며 근처 밭에서 난 가요 커피를 마실 수 있어요. 언덕 위 전망대 <b>판탄 테롱(Pantan Terong)</b>은 구름 위에서 호수와 타케곤을 내려다보는 곳으로 이름나 있어요. 호수에는 비를 피하다 돌이 된 <b>푸트리 푸케스(Putri Pukes) 공주</b>의 눈물과 빗물이 고여 생겼다는 전설도 전해져요. 호수에서 잡히는 작은 물고기 <b>이칸 데픽(ikan depik)</b>은 이 호수에만 사는 물고기로, 이 지역의 별미예요. 가요 사람들은 시를 노래로 주고받는 <b>디동(Didong)</b> 같은 고유 전통을 지켜 오고 있어요. 수확은 <b>9월부터 이듬해 5·6월</b>까지 이어지고, 3–4월과 10–11월에 가장 바빠요."),
    ],
    note="산지는 기후 변화를 걱정하고 있어요. 숲이 줄면서 고원의 기온이 오르고 있고, 수확량이 줄었다는 보고도 있어요.",
    sources=[
      ("EU, Kopi Arabika Gayo PGI 신청서 (2016)", "https://assets.publishing.service.gov.uk/media/665851b97b792ffff71a853c/Kopi_Arabika_Gayo.pdf"),
      ("EUR-Lex, Commission Implementing Regulation (EU) 2017/870", "https://eur-lex.europa.eu/eli/reg_impl/2017/870"),
      ("MPIG Kopi Gayo, GI 경험 공유 자료 (ARISE+, 2022)", "https://internationalipcooperation.eu/sites/default/files/arise-docs/2022/ARISEplusIPR_Oct2022_Hadiyan-Wijaya-MPIG-Kopi-Gayo_Sharing-Experience-GI-producers-GI-protection-enforcement.pdf"),
      ("Paramita, Gayo Highland Takengon from 1904 to 1942: Coffee Plantations at the Era of Dutch Colonialism (2020)", "https://doaj.org/article/89b2009f9c2845509e558667db87d4fd"),
      ("DJKN Kemenkeu, Pusaka Tanah Gayo: Danau Laut Tawar (2022)", "https://www.djkn.kemenkeu.go.id/kpknl-lhokseumawe/baca-artikel/14642/Pusaka-Tanah-Gayo-Danau-Laut-Tawar.html"),
      ("Koran Jakarta, Danau Laut Air Tawar, Lanskap Epik di Kota Takengon (2023)", "https://koran-jakarta.com/2023-10-14/danau-laut-air-tawar-lanskap-epik-di-kota-takengon"),
      ("Mongabay Indonesia, Lut Tawar, Danau Sejuk di Dataran Tinggi Aceh Tengah (2017)", "https://mongabay.co.id/2017/04/01/mongabay-travel-lut-tawar-danau-sejuk-di-dataran-tinggi-aceh-tengah/"),
      ("kumparan, Menyapa Kabut Pagi di Tanah Gayo", "https://kumparan.com/kumparantravel/menyapa-kabut-pagi-di-tanah-gayo-aceh-1s7zh4zgyO1"),
      ("GNFI, Mengunjungi Pantan Terong di Takengon (2023)", "https://www.goodnewsfromindonesia.id/2023/01/27/mengunjungi-pantan-terong-di-takengon-negeri-atas-awan-dataran-tanah-gayo"),
      ("GNFI, Mitos dan Daya Tarik Wisata Danau Lut Tawar", "https://www.goodnewsfromindonesia.id/indonesiana/wisata/mitos-dan-daya-tarik-wisata-danau-lut-tawar-wajah-baru-destinasi-andalan-aceh"),
      ("National Geographic, Uncover the secrets of Sumatran coffee", "https://www.nationalgeographic.com/travel/article/paid-content-indonesia-uncover-the-secrets-of-sumatran-coffee"),
      ("The Jakarta Post, Dutch company claims int'l trade rights over Gayo coffee (2008)", "https://www.thejakartapost.com/news/2008/02/11/dutch-company-claims-int039l-trade-rights-over-gayo-coffee"),
      ("Indonesia Investments, Gayo Arabica Coffee awarded protected status by EU", "https://www.indonesia-investments.com/news/todays-headlines/indonesia-s-gayo-arabica-coffee-awarded-protected-status-by-eu/item7844"),
      ("Fairtrade, Koperasi Kopi Wanita Gayo", "https://www.fairtrade.net/napp-en/Kokowagayo.html"),
      ("Mongabay Indonesia, 가요 커피와 기후 변화 (2018)", "https://mongabay.co.id/2018/03/12/perubahan-cuaca-yang-berpengaruh-pada-produktivitas-kopi-gayo/"),
      ("Kompas, Coffee Shops, Banda Aceh's Economic Motor (2023)", "https://www.kompas.id/baca/english/2023/03/03/coffee-shops-banda-acehs-economic-motor"),
      ("The Jakarta Post, Land of a million coffee shops (2013)", "https://www.thejakartapost.com/news/2013/03/10/land-a-million-coffee-shops.html"),
    ],
  ),
  "en": dict(
    facts=[("Coffee area", "About 100,000 ha"), ("Altitude", "900–1,700 m"), ("Harvest", "Sept – May/June"), ("Geographical indication", "Indonesia 2010 · EU 2017")],
    chapters=[
      ("Where is the Gayo Highland?",
       "It lies in the middle of Aceh, at the northern tip of Sumatra, a mountain region far from the sea. It covers three regencies, <b>Central Aceh (Aceh Tengah), Bener Meriah and Gayo Lues</b>, and its main town is <b>Takengon</b>, at about 1,200 m. The land belongs to the <b>Gayo people</b>, whose language and culture differ from coastal Aceh, and the coffee takes its name from them."),
      ("Lake Laut Tawar, the heart of Gayo coffee",
       "Just east of Takengon lies <b>Lake Laut Tawar</b>, 17 km long and 5,472 ha in area. The Gayo call it 'Lut Tawar'. The name means 'freshwater (tawar) sea (laut)', said to come from waves that sound like the sea. It was formed by the great fault running along Sumatra together with volcanic activity."
       "<br><br>The slopes around the lake are the heart of Gayo coffee, where everything good Arabica needs comes together."
       "<ul><li><b>Altitude</b> · The lake sits at around 1,200 m, and farms climb the slopes up to 1,700 m.</li>"
       "<li><b>Climate</b> · Average 16–24°C, about 1,800 mm of rain a year, humidity above 80%: cool, moist weather in which Arabica ripens slowly.</li>"
       "<li><b>Soil</b> · <b>Volcanic andosol</b> built from ash, well drained and rich in nutrients.</li>"
       "<li><b>The lake</b> · The broad water softens temperature and humidity around it, and in Takengon mist and dew often linger until about 9 a.m.</li></ul>"
       "Lakeside villagers tend coffee, fish the lake and grow vegetables and avocados on its shores. That is why the story of Gayo coffee begins here."),
      ("'The crop of the future'",
       "For a long time the highland was hard for outsiders to reach. The Dutch only took control in <b>1904</b>, after the Aceh War, and made Takengon an administrative seat. Seeing that the cool plateau suited coffee, Dutch and European investors opened plantations and called coffee <b>'The Crop of the Future'</b>. By <b>1933</b> more than <b>13,000 ha</b> (130 km²) around Takengon were planted with coffee. The Gayo, quick to adopt new crops, began planting coffee on small plots near their homes."),
      ("Tens of thousands of small farms",
       "Today the highland grows Arabica on <b>about 100,000 ha</b>, roughly 1,000 km² (2020: Central Aceh 49,030 ha, Bener Meriah 49,496 ha, Gayo Lues 4,770 ha). Most of it is not estates but <b>family plots of about one hectare</b>, often farmed by the same family for generations. It is said that <b>around 90% of people in Central Aceh and Bener Meriah live from Arabica coffee</b>. Many farmers join cooperatives with <b>Fairtrade and organic certification</b>, and in 2014 Indonesia's first <b>all-women Fairtrade coffee cooperative (KKWG)</b> was founded here."),
      ("Timtim, Ateng, Borbor",
       "Gayo coffee is not a single variety but <b>a mix</b>. The varieties named in the geographical indication are <b>Timtim, Ateng Jaluk, Borbor, P-88 and S795</b>. Timtim is the local name for Timor Hybrid types, Ateng for Catimor types. Around twenty varieties are traditionally grown. Indonesia's Ministry of Agriculture has also selected <b>Gayo 1, Gayo 2 and Gayo 3</b> for the highland. <b>Lamtoro, mandarin and avocado</b> trees are planted for shade."),
      ("Giling basah, the source of the Gayo taste",
       "The classic Gayo process is Sumatra's <b>giling basah (wet-hulling)</b>, and the geographical indication sets strict steps. At least <b>85% of picked cherries must be fully ripe and red</b>; they are pulped the same day and fermented overnight. The parchment is dried briefly and hulled at <b>around 40% moisture</b>, then the green beans are dried again to <b>12%</b>. It took hold because it lets farmers dry and sell quickly in a rainy highland. The specification describes the cup as <b>bright acidity, low bitterness, nutty, chocolate, caramel and fruit notes, full body and a long finish</b>. Washed, honey and natural Gayo lots are increasingly common too."),
      ("Winning back the name 'Gayo'",
       "Gayo coffee once had trouble over its own name. In 1999 a Dutch company <b>registered 'Gayo Mountain Coffee' as a trademark</b>, and in 2008 it wrote to Aceh exporters telling them not to use the word 'Gayo' on packaging in Europe. To protect the name, Gayo farmers' groups applied for a geographical indication, registered in Indonesia on <b>28 April 2010</b>. In <b>May 2017</b> it also became a Protected Geographical Indication (PGI) in the EU, <b>the first Indonesian product to receive EU PGI status</b>."),
      ("A cup of coffee in Aceh",
       "Aceh is called 'the land of a million coffee shops' for its many <b>warung kopi</b>. Coffee shops in Banda Aceh buy beans from Gayo farmers and roast them locally. After black coffee, the favorite is <b>sanger</b>: coffee with a little condensed milk and sugar, with the coffee still in front. The name is said to come from a phrase meaning 'we understand each other'. Traditional shops <b>strain the coffee through a cloth sock</b> and pour it from a height to raise a foam."),
      ("If you visit the Gayo Highland",
       "In Takengon you can drink Gayo coffee from nearby farms at <b>cafés on the shore of Lake Laut Tawar</b>. The hilltop viewpoint <b>Pantan Terong</b> is known for looking down on the lake and town from above the clouds. A legend says the lake formed when <b>Princess Pukes</b> was turned to stone while sheltering from the rain, and the rain pooled into a lake. <b>Ikan depik</b>, a small fish found only in this lake, is a local delicacy. The Gayo keep their own traditions, such as <b>didong</b>, sung poetry exchanged between groups. The harvest runs from <b>September to May or June</b>, busiest in March–April and October–November."),
    ],
    note="The region is worried about climate change. As forests shrink the highland is warming, and lower yields have been reported.",
    sources=None,
  ),
 },
"origin-sidikalang": {
  "updated": "2026.12",
  "ko": dict(
    facts=[("시디칼랑 시내 고도", "약 1,066m"), ("로부스타 재배 면적", "8,709ha (여의도의 약 30배)"), ("로부스타 생산", "연 2,605t"), ("지리적 표시", "로부스타 · 2018")],
    chapters=[
      ("시디칼랑은 어디일까요",
       "북수마트라 서북쪽 <b>다이리(Dairi) 군</b>의 군청 소재지예요. 부킷 바리산 산맥 위, 해발 1,066m쯤에 자리한 서늘한 고원 도시고, 군의 동쪽 끝은 <b>토바 호수</b>의 서쪽 기슭에 닿아요. 이 땅의 원래 주인은 <b>팍팍(Pakpak) 사람들</b>이에요. 시디칼랑 일대에는 팍팍 가운데서도 '케파스(Keppas)' 사람들이 살아왔어요. 지금은 토바 바탁 사람들을 비롯해 여러 곳에서 온 이주민이 더 많이 살아요."),
      ("수마트라 커피의 늦둥이",
       "만델링 커피가 19세기 네덜란드 시대에 시작된 것과 달리, 시디칼랑 커피의 출발은 기록이 뚜렷하지 않아요. 네덜란드가 커피를 강제로 심게 하던 시절, 다이리는 네덜란드에게 <b>거의 알려지지 않은 땅</b>이었기 때문이에요. 그래서 다이리 사람들이 커피와 가까워진 건 <b>인도네시아 독립 이후</b>라고 보는 연구가 있어요. 늦게 시작했지만, 시디칼랑은 금세 북수마트라를 대표하는 커피 이름이 됐어요."),
      ("시디칼랑은 곧 로부스타",
       "인도네시아에서 '시디칼랑'이라고 하면 먼저 <b>로부스타</b>를 떠올려요. 시디칼랑 로부스타는 쓴맛과 카페인이 강하면서도 <b>향이 날카롭지 않고</b>, 산미가 낮아 부드럽게 넘어간다는 평을 들어요. 시디칼랑 시내의 커피 가게들은 이 원두를 볶고 갈아 <b>'코피 시디칼랑'</b>이라는 이름으로 팔았고, 그 이름이 북수마트라를 넘어 널리 퍼졌어요. 1987년 문을 연 <b>UD 탄팍(Tanpak)</b>처럼 대를 이어 커피 가루를 파는 가게도 있어요."),
      ("로부스타에서 아라비카로",
       "그런데 로부스타 밭은 한동안 줄어들었어요. 2011년 다이리 돌록 톨롱 마을에서는 생계를 위해 <b>387가구가 로부스타를 아라비카로 바꿔 심었어요</b>. 이듬해에는 '시디칼랑 로부스타가 시장에서 사라지고 있다'는 기사가 나올 정도였어요. 농가들은 로부스타가 더는 맞지 않는다고 보고 값이 더 좋은 아라비카를 심었어요. 지금 시디칼랑에서는 로부스타와 아라비카가 <b>함께</b> 나요. 아라비카는 주로 해발 1,200–1,500m에서 자라요."),
      ("로부스타가 받은 지리적 표시",
       "북수마트라의 지리적 표시 커피는 시말룽운(2014), 만델링(2015), 린통(2017), 카로(2018) 같은 <b>아라비카</b>가 대부분이에요. 그 사이에서 시디칼랑은 <b>로부스타</b>로 이름을 올렸어요. <b>2018년 12월 4일 '코피 로부스타 시디칼랑'</b>이 인도네시아 지리적 표시로 등록됐어요. 보호 지역은 시디칼랑, 시틴조, 베람푸, 페가간 힐리르 등 다이리의 <b>8개 군(kecamatan)</b>이고, 재배 면적 <b>8,709ha</b>에서 해마다 <b>약 2,605t</b>이 나요. 해발 400–1,700m의 비가 많은 땅(연 2,096–3,013mm)에서 자라고, 기준서는 맛을 <b>캐러멜·스파이시·초콜릿</b> 향으로 설명해요. 로부스타로는 드물게 <b>허니 가공</b>도 기준서에 올라 있어요."),
      ("'시디칼랑의 영광을 되찾자'",
       "다이리 군은 <b>2019년 말부터</b> 시디칼랑 커피의 옛 명성을 되찾는 일에 나섰어요. 5년 동안 <b>새 커피밭을 최소 5,000ha</b> 늘리겠다는 목표를 세웠고, 인도네시아 은행 북수마트라 사무소는 농가에 재배 교육을 지원해요. 시디칼랑에서는 <b>시디칼랑 커피 페스티벌</b>이 열리고, 군청 공무원들이 수요일마다 함께 시디칼랑 커피를 마시는 <b>'라부 응오피(Rabu Ngopi, 수요일엔 커피)'</b> 운동도 생겼어요."),
      ("시디칼랑에 가면",
       "시내 커피 가게에서 <b>갓 볶아 간 시디칼랑 커피 가루</b>를 사는 게 먼저예요. 다이리의 동쪽 끝 실라히사붕안(Silahisabungan)으로 내려가면 토바 호수 서쪽 물가 <b>타오 실랄라히(Tao Silalahi)</b>와 <b>파로포(Paropo)</b> 마을이 있어요. 파로포 위 시앗타라타스(Siadtaratas) 언덕에서는 토바 호수를 높은 곳에서 내려다볼 수 있어요. 팍팍 사람들의 축제 <b>은주아-은주아(Njuah-njuah)</b>에서는 전통 옷과 춤, 팍팍 음식 <b>나시 펠렝(Nasi Pelleng)</b>을 만날 수 있어요."),
    ],
    note="시디칼랑 커피 가루는 지역 이름이 상표처럼 쓰여 왔어요. 시디칼랑이라는 이름이 붙어 있어도 원두 산지는 다를 수 있으니, 지리적 표시 로고나 생산지를 확인해 보세요.",
    sources=[
      ("Kementerian Pertanian, Profil Indikasi Geografis Produk Pertanian 2020 (Kopi Robusta Sidikalang)", "https://repository.pertanian.go.id/server/api/core/bitstreams/0e436df0-123a-4c94-be62-6decd9d93734/content"),
      ("FFTC-AP, 북수마트라 커피 지리적 표시 목록", "https://ap.fftc.org.tw/node/3935"),
      ("Universitas Negeri Medan, Sejarah UD. Tanpak Kopi Robusta Sidikalang (1987–2014)", "https://digilib.unimed.ac.id/id/eprint/22056/8/8.NIM.%203103121012.BAB%20I.pdf"),
      ("Universitas Negeri Medan, Dampak Pelindungan IG Kopi Robusta Sidikalang (2024)", "https://digilib.unimed.ac.id/68089/3/3213111004_Abstrak.pdf"),
      ("The Jakarta Post, Restoring Sidikalang coffee through sustainable farming (2011)", "https://www.thejakartapost.com/news/2011/12/06/restoring-sidikalang-coffee-through-sustainable-farming"),
      ("Republika, Kopi Robusta Dairi Menghilang di Pasaran (2012)", "https://news.republika.co.id/berita/m6gnbw/kopi-robusta-dairi-menghilang-di-pasaran"),
      ("Merdeka, Mengenal Kopi Sidikalang", "https://www.merdeka.com/sumut/mengenal-kopi-sidikalang-rajanya-kopi-sumatera-yang-jadi-primadona.html"),
      ("Antara, Mengangkat kembali kejayaan kopi Sidikalang", "https://news.sumutkota.com/antara/berita/467493/mengangkat-kembali-kejayaan-kopi-sidikalang.html"),
      ("detikSumut, Jurus Pemkab Dairi Kembalikan Kejayaan Kopi Sidikalang (2022)", "https://www.detik.com/sumut/sumut-bercahaya/d-6490205/jurus-pemkab-dairi-kembalikan-kejayaan-kopi-sidikalang/amp"),
      ("Namoura Coffee, Sidikalang Arabica (고도 자료)", "https://www.slideshare.net/RowlandPasaribu/namoura-coffee-sidikalang-arabica"),
      ("JPNN, Mengenal Tao Silalahi", "https://m.jpnn.com/news/mengenal-tao-silalahi-salah-satu-wisata-andalan-sumut"),
      ("OneToba, Bukit Siadtaratas, Paropo", "https://onetoba.com/places/bukit-siadtaratas-spot-cantik-untuk-melihat-danau-toba-dari-ketinggian/"),
      ("Universitas Negeri Medan, Pesta Budaya Njuah-njuah dan Etnis Pakpak", "https://digilib.unimed.ac.id/62245/7/3203122052_BAB_I.pdf"),
    ],
  ),
  "en": dict(
    facts=[("Sidikalang town altitude", "About 1,066 m"), ("Robusta area", "8,709 ha"), ("Robusta output", "2,605 t a year"), ("Geographical indication", "Robusta · 2018")],
    chapters=[
      ("Where is Sidikalang?",
       "It is the seat of <b>Dairi Regency</b> in north-western North Sumatra, a cool highland town at about 1,066 m on the Bukit Barisan range. The regency's eastern edge touches the west shore of <b>Lake Toba</b>. The land's original people are the <b>Pakpak</b>; around Sidikalang lived the Pakpak 'Keppas'. Today settlers, above all Toba Batak, outnumber them."),
      ("A late arrival in Sumatran coffee",
       "Unlike Mandheling, which began under the Dutch in the 19th century, Sidikalang's coffee origins are poorly recorded. During the Dutch forced-cultivation era Dairi was <b>almost unknown to the Dutch</b>, and some researchers think its people only took up coffee <b>after Indonesian independence</b>. A late start, but Sidikalang soon became one of North Sumatra's best-known coffee names."),
      ("Sidikalang means robusta",
       "In Indonesia, 'Sidikalang' first brings <b>robusta</b> to mind: strong in bitterness and caffeine, yet with <b>an aroma that is not harsh</b> and low acidity. Coffee shops in town roasted and ground it and sold it as <b>'kopi Sidikalang'</b>, a name that spread far beyond North Sumatra. Some, like <b>UD Tanpak</b>, opened in 1987, have sold ground coffee for decades."),
      ("From robusta to arabica",
       "For years, though, robusta fields shrank. In 2011, in Dolok Tolong village, <b>387 families replaced robusta with arabica</b> to make a living, and the next year a news report warned that Dairi robusta was disappearing from the market. Today Sidikalang grows <b>both</b>; arabica mostly at 1,200–1,500 m."),
      ("A geographical indication for robusta",
       "North Sumatra's GI coffees are mostly <b>arabica</b>: Simalungun (2014), Mandailing (2015), Lintong (2017), Karo (2018). Sidikalang stands out with <b>robusta</b>: <b>'Kopi Robusta Sidikalang' was registered on 4 December 2018</b>. It covers <b>eight districts</b> of Dairi, including Sidikalang, Sitinjo, Berampu and Pegagan Hilir, with <b>8,709 ha</b> producing <b>about 2,605 t</b> a year at 400–1,700 m and heavy rainfall (2,096–3,013 mm). The specification describes <b>caramel, spicy and chocolate</b> notes, and, unusually for robusta, includes a <b>honey process</b>."),
      ("'Bring back the glory of Sidikalang coffee'",
       "Since <b>late 2019</b> Dairi Regency has worked to restore Sidikalang coffee's reputation, aiming for <b>at least 5,000 ha of new coffee</b> in five years, with farmer training supported by Bank Indonesia's North Sumatra office. The town hosts a <b>Sidikalang Coffee Festival</b>, and civil servants drink Sidikalang coffee together every Wednesday under the <b>'Rabu Ngopi' (Coffee Wednesday)</b> campaign."),
      ("If you visit Sidikalang",
       "Start by buying <b>freshly roasted, ground Sidikalang coffee</b> in town. Down at Silahisabungan, on Dairi's eastern edge, are <b>Tao Silalahi</b> and <b>Paropo</b> village on Lake Toba's west shore; from Siadtaratas hill above Paropo you can look down on the lake. At the Pakpak festival <b>Njuah-njuah</b> you can see traditional dress and dance and try the Pakpak dish <b>nasi pelleng</b>."),
    ],
    note="'Sidikalang' has long been used almost like a brand for ground coffee. A pack with the name may hold beans from elsewhere, so look for the GI logo or the stated origin.",
    sources=None,
  ),
 },
}

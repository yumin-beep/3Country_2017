# 이 파일에 게임 스크립트를 입력합니다.

# image 문을 사용해 이미지를 정의합니다.
# image eileen happy = "eileen_happy.png"
image 1 = "room1.jpg"
image 2 = "CD12.jpg"
image 3 = "3qns.png"
image 4 = "tjtj1.png"
image 5 = "qorud1.jpg"
image 6 = "gkswnd1.jpg"
image 7 = "qorud7.jpg"
image 8 = "whwh4.png"
image 9 = "rPfmr.jpg"
image 10 = "apdlem2.png"
image 11 = "didtn1.png"
image 12 = "qorud17.jpg"
image 13 = "didtn3.png"
image 14 = "whwhdbql.jpg"
image 15 = "qorud22.jpg"
image 16 = "qorud16.jpg"
image dbql = "dbql2.png"
image 17 = "qorud8.jpg"
image wprkffid = "wprkffid4.png"
image apdlem3 = "apdlem3.png"
image rudckf = "rudckf.jpg"
image dbql4 = "dbql4.png"
image 18 = "qorud23.jpg"
image wprkf = "wprkf.png"
image tkakdml = "tkakdml2.png"
image wprkffidgmrqor = "wprkffidgmrqor.png"
image akehdwprkf = "akehdwprkf.png"
image wnrdjTdj = "wnrdjTdj.jpg"
image 19 = "qorud6.jpg"
image djTotls = "djTotls.png"
image tkrhdaudwntodwndekfgkswk = "tkrhdaudwntodwndekfgkswk.jpg"
image dnldus = "dnldus2.png"
image dusgmlwprkffid = "dusgmlwprkffid2.png"
image 24 = "qorud24.jpg"
image 25 = "qorud24gkswk.jpg"
image 26 = "chdwlqgkq1.png"
image 27 = "Rjwurhdiddl.png"
image vpdlxm = "vpdlxm.png"
image chlrhejr = "chlrhejr.png"
image chlrhejr1 = "chlrhejr1.png"
# 게임에서 사용할 캐릭터를 정의합니다.
define e = Character('조조', color="#0054FF")     
define f = Character('유비', color="#1DDB16")
define a = Character('양수', color="#F29661")
define d = Character('위연', color="#c8ffc8")
define w = Character('키모켄지', color="#c8ffc8")
define z = Character('서서', color="#99FFCC")
define k = Character('Game_System', color="#c8ffc8")
define c = Character('시녀', color="#FFCCFF")
define j = Character('제갈량', color="#5AFFFF")
define u = Character('사마의', color="#7A7A7A")
# 여기에서부터 게임이 시작합니다.
label start:
    scene 1
    play music "A little Story.mp3"
    w "만나서 반갑다 키모켄지라구?"
    
    with dissolve
    w "하 메구미라는 그 여자는 정말 무서운 김치녀였다... \n 앞으론 그런 여자는 눈에 두지도 않겠다..."
menu:
    "아 피곤하다 무슨 게임이야 걍 자자":
        jump wka
    "이건 게임각이다...":
        jump star
        
label wka:
    w " 하 너무 졸리다능.."
    
    w " 내 전용베개 중 하나 골라서 자야겠다능"
    
    "우리의 오덕 겐지는 무슨 베개를 껴안고 잘까?"
label jaja:
    show 26
menu:
    "메구미를 껴안고 자자":
        show 27
        "어허! 그 선택지는 불가능합니다!"
        hide 27
        jump jaja
    "페이트를 껴안고 자자":
        play music "dhejr.mp3"
        hide 26
        show vpdlxm
        with fade
        
        w " 핡핡 역시 이런때는 페이트 쨩이라능!"
        
        w " 페이트쨩 스바라시한(근사한) 밤이라능.."
        
        w " 뭐라고? 내일 아침밥 챙겨주겠다고?"
        show chlrhejr at left
        show chlrhejr1 at right
        with dissolve
        w " 최고다!! 페이트쨩!!!!"
        
        "김강" "야 김건 게임해ㄹ...."
        
        "김강" "10덕후색기;;;"
        
        "재민" "건이 놀자"
        
        "재민" "와 ㄹㅇ 구제 불가.."
        
        "ㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋ"
        
        w " my precious..."
        
        w " 핥짝..."
        
        w " 페이트찡...내일 같이 온천가자.."
        
        hide vpdlxm
        hide chlrhejr
        hide chlrhejr1
        with fade
        stop music fadeout 1
        jump start
        
        
    "요시노를 껴안고 자자":
        show rudckf
        "진짜 잡혀가고 싶나..;;"
        w "... 핡.. 로리 다이스키(정말 좋아).."
        hide rudckf
        jump jaja

label star:
    w "새벽 2시 딱 김강 몰래 몰컴하기 좋은 시간이다.."
    with dissolve
    show 2
    
    w "...!! 전통의 삼국지 게임 본가 코OO의... 게임 CD... 이거다.."
    
    with dissolve
    "위이이잉.."
    w " 아아.. 십빠이시다...(아아.. 실패했다...)"
    
    w " 모오 이카이..(한번만 더..)"
    with dissolve
    "위이이잉.. 찰칵"

    w " 됬다!"
    with fade
    
    scene 5
    with dissolve
    show 4 at left
    
    z "만나서 반갑습니다 귀공"
    with dissolve
    z "현재의 난세는 3명의 영웅들이 천하삼분지계를 이루었습니다"
    with dissolve
    z "귀공같이 뛰어나신 분은 그 3명의 영웅들 중 누구를 도우시겠습니까?"
label cjttjsxor:
    with fade
    scene 3

menu:
    "유비:나와 함께 한을 이어 영웅이 되지 않겠습니까?":
        jump dbql
    "조조:낭중지추가 따로없군 나를 돕게":
        jump whwh
    "손권:나와 함께 정신을 이어 우리나라의 인재로 힘써주시오":
        jump thsrnjs
        
label dbql:
    w " ㅇㅋㅇㅋ 물론 유비 쪽이지"
    
    scene 16
    show dbql at left
    with fade
    
    f " 고맙습니다 귀공 저는 부족한 점이 많아 귀공께서 저를 많이 도와주셨으면 합니다"
    
    w "물론!"
    hide dbql
    with fade
menu:
    "Chapter.2-1 사공명주생중달":
        jump tkrhdaudwntodwndekf
    "Chapter.2-2 반골":
        jump qksrhf
label tkrhdaudwntodwndekf:
    with fade
    w " 추버...."
    
    show apdlem3 at left
    with fade
    c " 그럼 들어가시면 되는거 아닌가요?"
    
    w " 그렇지.."
    with dissolve
    w " ???"
    
    w " ???고양이 귀???"
    with dissolve
    c " 냥..?"
menu:
    "고양이 귀 학학.. 만진다...":
        jump vhehfdl
    "..; 그냥 들어가자..":
        jump dlqwkd
label vhehfdl:
    w " 핡핡 만지게해줘 고양이 귀 핡핡 "
    
    c "...변태... 여기에요!! 관병!!"
    
    show rudckf
    "관병" "너 이 변태색기!!"
    with fade
    with vpunch
    with hpunch
    "관병" "이런 변태 강간마 색기 또 할거야 안할거야!!"
    play sound "dassi.mp3"
    w "안하겠소!! 탓시는 안하겠쏘!!"
    hide rudckf
    with fade
    jump dlqwkd
    
label dlqwkd:
    w "... 들어갑시다..."
    
    c " 넹~!"
    
    scene 17
    show apdlem3 at left
    with fade
    
    c " 그럼 저는 이만 물러날게요~! 수고하세냥~!"
    hide apdlem3
    with fade
    w "....."
    
    show wprkffid at left
    with dissolve
    
    j " 만나서 반갑습니다. 키모켄지 공.."
    
    "신에 가까운 계책을 펼치는 당대 제일의 천재 군사 제갈량 자는 공명"
    
    j " 시간이 많지 않습니다. 빨리 제 2대 주군이신 유선님께 이 출사표를 전달하고 \n 어서 출정 준비를 하십시오"
    
    w "....???;;;"
    hide wprkffid
    hide 16
    hide 17
    scene 18
    with fade
    
    " 과거.."
    show dbql4 at left
    show wprkf at right
    with dissolve
    
    f "미안하오 공명... 좀 더 침착했어야 하는 것을"
    
    j " .... 예 주군..."
    with dissolve
    f " 형제들을 잃고 신중함을 잃고 그대에게 조언을 구하지 않다니.. 미안하오"
    
    j " 아닙니다... 주군.. "
    with dissolve
    f " 나는 이미 죽었지만 유선을 잘 보조하여 북방을 수복했으면 하오..."
    
    j " 알겠습니다"
    
    "현재"
    hide dbql4
    hide wprkf
    with fade
    show wprkffid at left
    
    j " 10만대군을 끌고 오장원에 도착했군요"
    
    w " 적장은..?"
    
    show tkakdml
    with dissolve
    
    j "사마의군요... 확실히 위에서 가장 훌륭한 군사입니다.. 방심하면 안되겠군요"
    
    hide tkakdml
    with dissolve
    
    j "(조비가 죽고 어린 황제가 위를 이을때를 노렸건만 치는 도중 마속을 베고 여러 급난과 여러 인재를 잃어가는구나...)"
    
    j " 뛰어난 인재가 없군요... 키모켄지공.."
    
    w " ㅇㅈ..."
    
    j " (남아있는 적을 격파할 정도의 장수는..양의와 위연인가.... 허... 위연...) "
    
    j "커흡.."
    with vpunch
    w " ? 난데(에?)?"
    
    j " 과로와 몸의 건강을 안살펴 큰 뜻을 그르치게 생겼습니다.. 키모켄지공..."
    
    j " 부탁합니다 사마의라면 아마 제 이 몸상태를 대강 알터.. 제가 죽는 순간 \n 위의 공격이 휘몰아 칠 것입니다."
    with vpunch
    j " 흡.. 부탁합니다 이렇게 해주십시오..."
    
    
    w " 아 아 ㅇㅋ ㅇㅋ "
    
    w " 간바레!(화이팅!)"
    
    hide wprkffid
    show wprkffidgmrqor at left
    " 234년 제갈량은 죽었다. 나에게 한가지를 부탁하고는.."
    
    w " 이런 가슴 아픈 상황을 말로 설명하느니"
    
    w " 아주 간단하게 만든 짤로 대신한다"
    
    show wnrdjTdj
    
    w " 옆에 있는 오덕들에게 물어보도록"
    
    hide wnrdjTdj
    hide wprkffidgmrqor
    show tkakdml at left
    stop music fadeout 1
    play music "Entrance.mp3"
    queue music "October.mp3"
    "제갈량의 영원한 맞수라 일컫어지는 침착한 지략의 천재 사마의"
    
    "6출기산의 마지막 전투 오장원 전투 234년"
    with dissolve
    u " 이 싸움도 슬슬 끝이 보이는 구나..."
    
    "부관" "대장군 근데 저희는 왜 이렇게 빼기만 하는겁니까?"
    
    u " 제갈량의 명석한 지혜는 정말 감탄을 금치 못할 만 하지만 그는 너무 여태까지 많은 일을 책임졌소 "
    with dissolve
    u " 몸에 한계가 올터..지금은 차라리 그 의 지략의 함정에 빠지지 않고 버티는 것이 좋을 것이네"
    
    "부관" "그만큼 대단한 인물입니까 제갈량이?"
    
    u " 당연하지 지금의 촉이 어떻게 있었을거라 생각하시오?"
    
    u " 지금은 그게 중요한 것이 아니오"
    hide tkakdml
    show akehdwprkf
    with fade
    "부관" "상상중.."
    
    "부관" "뭐 이런 미친... 엄청난 괴물이.. 촉에 있단 말인가"
    hide akehdwprkf
    with fade
    show tkakdml at left
    
    u " 정말인가 ? 드디어 제갈량이 죽었군"
    
    u " 어쩐지 촉이 내빼고 있었구만" 
    
    u " 전원 !! 출정!!"
    
    "병사들" "예!!!"
    
    hide tkakdml
    scene 19
    with fade
    show tkakdml at left
    u " 아니 뭐라고..?"
    
    u " 빼던 촉군이 갑자기 다시 반격한다고??"
    
    "병사1" "예 그렇습니다.."
    
    u " 빨리 그 이유를 알아오시오"
    
    "병사1" "예!!"
    hide tkakdml
    show tkakdml at right
    show djTotls at left
    with fade
    j " 만나서 반갑네 사마의"
    
    u "아니.. 자네는 공명..??"
    
    u " 자네는 과로사로 죽었지 않는가!"
    
    j " 난 죽음을 경험한 적이 없네 사마의.. 앞으로도 그럴꺼야.."
    
    u "(죽었다는 소문과 함께 철수 함으로써 나를 유인하기 위한 위장전술이 었나.."
    
    u " 전원!! 퇴각하라!!"
    
    hide tkakdml
    hide djTotls
    scene 18
    with fade
    
    " 공명은 사실 죽은 것이 었고 제갈량을 본따 만든 인형을 수례에 앉힘을 알게 된 사마의"
    
    w " 근데 이게 먹히네 호구 아니야?"
    
    "사람들" "죽은 제갈공명이 살아 있는 사마 중달을 달아나게 하는구만 ㅋㅋㅋㅋㅋ"
    scene tkrhdaudwntodwndekfgkswk
    with fade
    show tkakdml at left
    u " 허허 살아 있는 사람의 일이야 알 수 있지만 죽은 사람이 하는 일을 어찌 알겠느냐 "
    stop music fadeout 1
    jump start

label qksrhf:
    play music "akdtkd.mp3"
    "삼국지의 촉서 위연전"
    
    w " 들어가야지"
    
    scene 17
    show dbql at left
    f " 내 그대를 한중의 태수에 임명하여 그대가 앞으로 직무를 어떻게 수행 할 것인지가 궁금하오"
    show dnldus at right
    d " 하하 주군이시여 만일 조조가 천하를 들어온다면 왕을 위해 그를 막을 것이고,\n 그의 부장이 10만명의 군사를 이끌고 쳐들어오면 왕을 위해 그들을 섬멸할 것입니다"
    
    f " 그대의 충심이 너무 대단해 감탄을 금치 못하겠소 안그런가 다들"
    
    "주변 사람들" "그렇습니다 위연의 충심이 아주 대단하군요 허허"
    
    f " 공명도 그렇게 느끼시지 않습니까?"
    hide dbql
    show wprkffid at left
    
    j "..."
    
    " 모두가 간 후"
    hide dnldus
    hide wprkffid
    show dusgmlwprkffid at left
    
    j " 으아아앙 켄지군 주군이 자꾸 저 위연하테서 안떨어져요 ..흑.."
    
    w " ?!?!?!?!?"
    
    j " 으아아앙 흑흑.."
    
    w " 제갈량은 맞지만 그 캐릭터는 다른데서 활약하는 애 잖아 진정해.. 워워.."
    
    w " (근데 제갈량이 이렇게 귀여웠던가.. )"
    
    w " 지금부터 로리콘이 되겠ㄷ.."
    
    hide dusgmlwprkffid
    show wprkffid at left
    with dissolve
    
    j " ? 무슨 짓이오 켄지공 왜 갑자기 혀를 내미는 겁니까"
    
    w "....."
    
    j " 것보다 심각하오 유비 옆에 붙어있는 위연이라는 장수는 확실히 뛰어난 면이\n 없진 있으나 자아도취와 뼈가 거꾸로 되어 있어 반모의 상을 하고 있습니다."
    
    j " 한시라도 빨리 위연에 대한 대비책을 준비하는게 좋겠습니다."
    
    " 시간이 흐른 후"
    scene 24
    hide wprkffid
    show dnldus
    with dissolve
    d " 아 맞다 오늘 꿈이 참 신기하던데 해몽을 하러 가야 겠군 "
    
    d " 이보시오"
    
    "조직" "예 왜 부르셨습니까 장군"
    
    d " 내 오늘 내 머리에 뿔이 2개가 거꾸로 솟아 있는 이상한 꿈을 꾸었소"
    
    "조직" "길몽"
    
    d " 야스"
    
    d " 길몽이라 병권을 장악해야 겠군"
    scene 25
    with fade
    " 하지만 제갈량이 미리 알아차려 대비책을 세워두었고"
    
    "위연은 결국 마대의 칼에 죽었고 삼족도 멸하였다"
    
    "그러나 삼국지의 저자 진수는 위연이 결코 촉나라를 모반하려는 의도는 없었다고 결론을 내려\n 오늘날에는 긍정적인 뜻으로 권세나 권위에 타협하지 않고 저항하는 기골을 이르기도 한다."
    
    jump start
    
label whwh:
    play music "pazi.mp3"
    w " 하 .. 당연히 조조지"
    
    e " 자네가 나를 보좌하게 되어 나 또한 고맙게 생각하네"
    with dissolve
    show 6
    
    k "《후한서》 <양수전> "
    with dissolve
    k "Chapter.1 한중쟁탈전"
    with fade
    
    scene 7
    
    with dissolve
    
    show 8 at left
    with fade
    e " 큰일이군...익주를 먼저 점령한 유비가 먼저 한중을 세력권에 두고 있으니.."
    
    e " 여태까진 일방적으로 추격하다가 처음으로 유비군과 힘대 힘으로 붙었건만..."
    
    w " (장비, 관우, 마초, 황충, 조운, 제갈량 등 당대의 최고의 장수들이 모여 계획과 전투를 하는데 다가 빈틈없는 수비다..)"
    with dissolve
    e " 정말 전진하기도 수비하기도 벅차군 "
    
    e " 흐음 식사나 하도록 하지 켄지군.."
    
    e " 이보게 식사를 가져오게"
    
    w "(근데 대체 이 게임은 뭐가 목적인 게임이야 내가 싸우나?) 스테이터스 창!"
    
    k " '키모켄지'의 스테이터스 : 무력 20 지력 15 통솔 25\n                 매력 28 정치 95 성실 2 패시브:사이트 회장"
    
    e " 오 왔는가?"
    
    show 10 at right
    with fade
    c " ㄴ..네! 조조님 그리고 키모켄지ㄴ.. 님!.. "
    
    w " ???잠만 삼국지의 시녀 맞아?? \n 아니 무슨 저런 옷차림이 삼국지 시녀야????"
    
    c " ㄴ..네??"
    
    w " 아니 눈 크기 하며 옷차림 하며 전혀 다른 캐릭터인데요 "
    
    e " 어허 켄지군 아직도 대세를 못따라 가는구만\n 요즘 이게 삼국지 시대의 시녀 옷차림인걸 모르다니"
    
    e " 이 친구도 참.. 허허 아무리 자네의 팬티가 초록 형광색이라 해도 시녀가 너무 곤란해하지 않는가"
    
    w " 아니 이번엔 분홍형광색 팬티다..."
    
    e " 그래서 음식이 뭐지..?"
    
    c " 아..앗! 네! 닭국이에요..!"
    
    e " 고맙네 여기 놓고 가시오"
    
    hide 10
    with fade
    
    e " 호오 닭국이로군 같이 먹도록 하지 켄지군"
    
    w " 이타다키마스!!"
    
    show 9
    with dissolve
    e "....."
    
    w "?? 닭갈비 아닙니까? 안먹어?"
    
    e "아닐세.. ( 한중이란 지역은 토지가 비옥하고  물산이 풍부하고\n 산으로 막혀있어 전략적 요충지이긴 하다... 다만..)"
    
    e " (서로에게 위협이 될 수 있는 지역이긴 하나 무리를 해서 가져갈 만큼의 대단한 땅도 아니지..)"
    
    e " (먹자하니 먹을 것이 없고 버리기는 아까운..)"
    
    w " 아 근데 우리 야간암호는요??"
    
    w " 맹덕??"
    
    e " 계륵이로군..."
    
    w " 와카리마시타 ( 알겠습니다)"
    scene 14
    with fade
    "한중 쟁탈전 초기.."
    e "현덕, 내 뒤엔 40만 대군이 버티고 있다. 항복하지 않으면 오늘이 네 제삿날이다"
    f "조맹덕. 오늘의 싸움을 18년동안 오매불망 기다려왔소. 내년 이 날 그대 무덤에 가서 성묘하리다"
    e "정말 감히 나와 싸울 셈인가?"
    f "허세부리는 것 같나?"
    " 현재.."
    e "(다만... 체면이.. 유비의 비웃음을 살터...)"
    
    hide 9
    hide 14
    hide 8
    with dissolve
    scene 7
    with fade
    k " Quest : 야간암호의 중의를 깨닫는 것"
    
    w " 오???? 드디어 퀘스트 바로 깨주지"
    
    " 1시간 후.."

    w " 젠젠 와카라나이(전혀 모르겠다...)"
    
    a "키모켄지군이 아닙니까?"
    
    show 11 at left
    with fade
    
    " 조조군의 천재 재사 양수"
    
    w " 이 야간암호의 뜻을 모르겠습니다"
    
    a " 허허 그렇게 됬군요 짐을 싸시는게 좋겠습니다 귀공"
    
    w " ? 무슨 의미입니까?"
    
    a " 닭의 갈비뼈는 먹을 만한데가 없지요 그렇다고 버리기도 아깝죠 \n 아마 주군께서는 돌아가시기로 결정한 것 같군요"
    
    w " 아. 소까..(아. 그런가..) 닭의 갈비뼈(계륵)은 한중을 비유한 것이군요 "
    
    a " 그렇습니다"
    with fade
    
    scene 12
    
    show 11 at left
    
    a " 뭐 정리하자면 이렇지요"
    
    a " 그렇담 하후돈과 장수,병사들에게 알려줘야 겠군요"
    
    k " Quest Success "
    
    w " 개이득..!"
    
    "시간이 흐른 후.."

    hide 12
    hide 11
    scene 7
    " 양수의 예측대로 이튿날 ( 219년 5월 중..) 조조는 철수했다.\n 다만..."

    show 8 at left
    with fade
    e " 양수!! 감히 그런 유언비어를 퍼뜨리고 다니다니!"
    
    show 11 at right
    
    a " 그게 무슨 말이십니까 주군?"
    
    e " 부하들에게 철군명령을 내리다니 감히 병사들의 사기를 떨어뜨리는 짓을 네놈 첩자로군\n (조식을 지원했던 답교사건과 후한의 충신 양표가문인 언젠가 널 처리했어야 했지)"
    
    e "(이렇게 속마음을 여러번 들키니 불쾌하기 짝이 없구나 비범한 양수여)"
    
    e " 여봐라! 당장 양수의 목을 쳐라"
    with hpunch
    a "...."
    hide 11
    show 13 at right
    with fade
    
    "제갈량: 양수는 분명 남보다 빼어났다. 하지만 남보다 잘 아는 것을 입 안에 삼키고 있기란 더욱 어렵다.\n 양수가 조금만 더 지혜로웠다면 입을 열지도 않았을 것이고, 죽지도 않았을 것이다"
    
    "첫째로 그를 지자로 아까워하나 엄격히 말해서 그는 지자가 못 된다.  지자는 안다고 다 말하지 않는다 \n 조조는 자신도 뛰어난 전략가 였다. 인재를 좋아하지만 남을 의심하고 자신보다 뛰어난 자를 달가워 하지 않는다."
    
    k " Chapter 1. Clear"
    
    jump start
    
    

    
    
label thsrnjs:
    w " 마 당연히 손권이지"
    
    play sound "Fake.mp3"
    show 15
    with fade
    
    jump cjttjsxor

    
    return

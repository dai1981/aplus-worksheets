<?php
/* Topic hubs: /worksheets/{country}/{subject}/topics/{topic}/
   One page per topic that collects every skill on that topic, from the lowest grade to the highest.
   Units join a topic when their slug matches 'in' and does not match 'out'.
   Nothing here is stored in the database: the list is built from ws_unit on each request. */

/* Korea (ko): 2022 개정 교육과정. Slugs are English, like Taiwan */
function topic_defs_kr() {
    return array(
        'whole-numbers' => array('name' => '큰 수와 자릿값', 'in' => '/numbers-to|large-numbers|place-value|^(three|four)-digit-numbers$|^counting-to-10$|^comparing-quantities$|^ordinal-numbers$/', 'out' => '/^$/',
            'blurb' => '100까지의 수부터 만, 억, 조까지 자릿값을 알고 수를 읽고 쓰며 크기를 비교합니다.'),
        'addition-and-subtraction' => array('name' => '덧셈과 뺄셈', 'in' => '/add|subtract|putting-together/', 'out' => '/fraction|decimal|integer|polynom/',
            'blurb' => '덧셈과 뺄셈의 뜻부터 받아올림, 받아내림이 있는 세 자리 수의 덧셈과 뺄셈까지 익힙니다.'),
        'multiplication-and-division' => array('name' => '곱셈과 나눗셈', 'in' => '/multipl|divi|order-of|sharing-and-grouping/', 'out' => '/fraction|decimal|integer|polynom/',
            'blurb' => '곱셈구구, 곱셈과 나눗셈의 관계, 세로셈 곱셈, 몫과 나머지가 있는 나눗셈, 혼합 계산을 연습합니다.'),
        'factors-and-multiples' => array('name' => '약수와 배수', 'in' => '/factors|gcf|simplifying/', 'out' => '/^$/',
            'blurb' => '약수와 배수, 최대공약수와 최소공배수를 구하고 이를 이용해 분수를 약분하고 통분합니다.'),
        'fractions-and-decimals' => array('name' => '분수와 소수', 'in' => '/fraction|decimal/', 'out' => '/^$/',
            'blurb' => '분수와 소수의 뜻부터 크기 비교, 덧셈과 뺄셈, 곱셈과 나눗셈까지 차례로 익힙니다.'),
        'estimation' => array('name' => '어림하기', 'in' => '/estimat|round|range-of/', 'out' => '/^$/',
            'blurb' => '몇십, 몇백으로 어림하고, 이상・이하・초과・미만과 올림・버림・반올림으로 수의 범위와 어림값을 나타냅니다.'),
        'shapes' => array('name' => '도형', 'in' => '/lines|angles|rectangles|squares|circles|triangles|quadrilaterals|polygons|shapes|position|congruent|symmetry|cuboids|prisms|cylinders|stacking|polyhedra|circumcenter|similar|pythag|trigonometr|chords/', 'out' => '/^$/',
            'blurb' => '선분과 각, 삼각형과 사각형, 합동과 대칭, 입체도형부터 중학교의 작도, 닮음, 피타고라스 정리, 삼각비, 원의 성질까지 알아봅니다.'),
        'measurement' => array('name' => '측정', 'in' => '/length|time|capacity|weight|mass|perimeter|area|volume|circumference|calendar/', 'out' => '/^$/',
            'blurb' => '길이, 시간, 들이, 무게의 단위부터 둘레와 넓이, 원주와 원의 넓이, 겉넓이와 부피까지 구합니다.'),
        'data' => array('name' => '자료와 가능성', 'in' => '/graph|data|tables|likelihood|chance|averages|sorting|representative|frequenc|counting|probability|variance|box-plots|scatter/', 'out' => '/multiplication-tables|function|coordinates|^counting-to-10$/',
            'blurb' => '자료를 표와 그래프로 나타내고 해석하며, 평균과 가능성부터 중학교의 대푯값, 상대도수, 확률, 분산, 상자그림, 산점도까지 다룹니다.'),
        'ratios-and-proportions' => array('name' => '규칙과 비율', 'in' => '/correspondence|(^|-)ratios?(-|$)|percent|proportion/', 'out' => '/trigonometr/',
            'blurb' => '두 양의 대응 관계를 식으로 나타내고, 비와 비율, 백분율, 비례식과 비례배분을 익힙니다.'),
        'number-systems' => array('name' => '정수, 유리수, 실수', 'in' => '/integer|rational-numbers|prime-factor|repeating-decimal|square-root|irrational|radical/', 'out' => '/^$/',
            'blurb' => '소인수분해, 정수와 유리수의 사칙계산, 순환소수, 제곱근과 무리수, 근호를 포함한 식의 계산까지 중학교의 수 체계를 익힙니다.'),
        'algebra' => array('name' => '문자와 식', 'in' => '/algebraic|exponent|polynomial|factoring/', 'out' => '/^$/',
            'blurb' => '문자를 사용한 식, 일차식의 계산, 지수법칙과 다항식의 계산, 곱셈 공식과 인수분해를 연습합니다.'),
        'equations' => array('name' => '방정식과 부등식', 'in' => '/equation|inequalit/', 'out' => '/function/',
            'blurb' => '일차방정식, 일차부등식, 연립일차방정식, 이차방정식을 풀고 실생활 문제에 활용합니다.'),
        'functions' => array('name' => '함수와 그래프', 'in' => '/coordinates-and-graphs|direct-and-inverse|function/', 'out' => '/^$/',
            'blurb' => '좌표평면과 그래프, 정비례와 반비례, 일차함수와 이차함수의 그래프와 성질을 알아봅니다.'),
        'patterns' => array('name' => '규칙 찾기', 'in' => '/^patterns$|number-patterns/', 'out' => '/^$/',
            'blurb' => '모양과 색, 수의 배열, 덧셈표와 곱셈표, 달력에서 되풀이되거나 일정하게 변하는 규칙을 찾고 나타냅니다.'),
        'coordinate-geometry' => array('name' => '도형의 방정식', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '좌표평면에서 두 점 사이의 거리와 내분점, 직선과 원의 방정식, 원과 직선의 위치 관계, 평행이동과 대칭이동을 다룹니다.'),
        'sets-and-logic' => array('name' => '집합과 명제', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '집합의 표현과 연산, 명제와 조건, 역과 대우, 충분조건과 필요조건, 절대부등식을 익힙니다.'),
        'exponents-and-logarithms' => array('name' => '지수와 로그', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '거듭제곱근과 유리수 지수, 로그와 상용로그, 지수함수와 로그함수의 그래프, 지수·로그방정식과 부등식을 풉니다.'),
        'trigonometry' => array('name' => '삼각함수', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '일반각과 호도법, 삼각함수의 값과 그래프, 삼각방정식과 부등식, 사인법칙과 코사인법칙을 익힙니다.'),
        'sequences' => array('name' => '수열', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '등차수열과 등비수열의 일반항과 합, ∑의 뜻과 성질, 수열의 귀납적 정의와 수학적 귀납법을 다룹니다.'),
        'calculus' => array('name' => '미분과 적분', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '함수의 극한과 연속, 미분계수와 도함수, 접선과 극값, 그래프와 최대·최소, 부정적분과 정적분, 넓이와 거리를 구합니다.'),
        'counting' => array('name' => '경우의 수', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '합의 법칙과 곱의 법칙, 순열과 조합, 중복순열과 중복조합, 이항정리로 경우의 수를 셉니다.'),
        'probability-and-statistics' => array('name' => '확률과 통계', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '확률의 덧셈정리와 곱셈정리, 조건부확률, 이산확률변수와 이항분포, 정규분포, 표본평균과 통계적 추정을 다룹니다.'),
        'conic-sections' => array('name' => '이차곡선', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '포물선, 타원, 쌍곡선의 뜻과 방정식, 초점과 준선, 점근선, 이차곡선의 접선의 방정식을 구합니다.'),
        'vectors-and-space' => array('name' => '벡터와 공간도형', 'in' => '/^$/', 'out' => '/^$/',
            'blurb' => '공간에서 직선과 평면의 위치 관계, 삼수선의 정리와 정사영, 공간좌표와 구의 방정식, 벡터의 연산과 내적, 직선과 원의 벡터방정식을 다룹니다.'),
    );
}

/* Korea, 고등학교: the high-school slugs are listed one by one (most would match the elementary/middle-school patterns wrongly) */
function topic_hs_kr() {
    return array(
        'identities-and-remainder-theorem' => 'algebra', 'complex-numbers' => 'number-systems',
        'discriminant' => 'equations', 'roots-and-coefficients' => 'equations', 'cubic-and-quartic-equations' => 'equations', 'simultaneous-quadratic-equations' => 'equations',
        'linear-inequalities-and-absolute-values' => 'equations', 'quadratic-inequalities' => 'equations',
        'quadratic-equations-and-functions' => 'functions', 'maximum-and-minimum-of-quadratic-functions' => 'functions',
        'functions' => 'functions', 'composite-and-inverse-functions' => 'functions', 'rational-functions' => 'functions', 'irrational-functions' => 'functions',
        'matrices' => '',
        'distance-and-internal-division' => 'coordinate-geometry', 'equations-of-lines' => 'coordinate-geometry', 'distance-from-a-point-to-a-line' => 'coordinate-geometry',
        'equations-of-circles' => 'coordinate-geometry', 'circles-and-lines' => 'coordinate-geometry', 'translations-and-reflections' => 'coordinate-geometry',
        'sets' => 'sets-and-logic', 'set-operations' => 'sets-and-logic', 'propositions-and-conditions' => 'sets-and-logic', 'necessary-and-sufficient-conditions' => 'sets-and-logic', 'absolute-inequalities' => 'sets-and-logic',
        'radicals-and-roots' => 'exponents-and-logarithms', 'exponents' => 'exponents-and-logarithms', 'logarithms' => 'exponents-and-logarithms', 'common-logarithms' => 'exponents-and-logarithms',
        'exponential-and-logarithmic-functions' => 'exponents-and-logarithms', 'exponential-and-logarithmic-equations' => 'exponents-and-logarithms',
        'radians-and-general-angles' => 'trigonometry', 'trigonometric-functions' => 'trigonometry', 'graphs-of-trigonometric-functions' => 'trigonometry', 'law-of-sines-and-cosines' => 'trigonometry',
        'arithmetic-sequences' => 'sequences', 'geometric-sequences' => 'sequences', 'sigma-notation' => 'sequences', 'recursive-sequences-and-induction' => 'sequences',
        'limits-of-functions' => 'calculus', 'continuity' => 'calculus', 'derivatives' => 'calculus', 'rules-of-differentiation' => 'calculus', 'tangent-lines-and-mean-value-theorem' => 'calculus',
        'increasing-decreasing-and-extrema' => 'calculus', 'graphs-and-maximum-minimum' => 'calculus', 'equations-inequalities-and-velocity' => 'calculus', 'indefinite-integrals' => 'calculus',
        'definite-integrals' => 'calculus', 'area-between-curves' => 'calculus', 'velocity-and-distance' => 'calculus',
        'counting-principles' => 'counting', 'permutations' => 'counting', 'combinations' => 'counting', 'permutations-with-repetition' => 'counting', 'combinations-with-repetition' => 'counting', 'binomial-theorem' => 'counting',
        'probability-and-addition-rule' => 'probability-and-statistics', 'conditional-probability' => 'probability-and-statistics', 'independence-and-multiplication-rule' => 'probability-and-statistics',
        'discrete-random-variables' => 'probability-and-statistics', 'binomial-distribution' => 'probability-and-statistics', 'normal-distribution' => 'probability-and-statistics', 'sampling-and-estimation' => 'probability-and-statistics',
        // 미적분Ⅱ
        'limits-of-sequences' => 'sequences', 'series' => 'sequences',
        'derivatives-of-exponential-and-logarithmic-functions' => 'calculus', 'derivatives-of-trigonometric-functions' => 'calculus', 'differentiation-techniques' => 'calculus',
        'applications-of-derivatives' => 'calculus', 'integration-techniques' => 'calculus', 'applications-of-integrals' => 'calculus',
        // 기하
        'parabolas' => 'conic-sections', 'ellipses' => 'conic-sections', 'hyperbolas' => 'conic-sections', 'tangents-to-conic-sections' => 'conic-sections',
        'lines-and-planes-in-space' => 'vectors-and-space', 'coordinates-in-space' => 'vectors-and-space',
        'vector-operations' => 'vectors-and-space', 'dot-product' => 'vectors-and-space', 'vector-equations-of-lines-and-circles' => 'vectors-and-space',
    );
}

/* topic_defs_kr() + the high-school list: each high-school slug goes only to its listed topic */
function topic_defs_kr_all() {
    $t = topic_defs_kr();
    $hs = topic_hs_kr();
    foreach ($t as $k => $d) {
        $mine = array();
        $other = array();
        foreach ($hs as $slug => $tk) {
            if ($tk === $k) $mine[] = preg_quote($slug, '/');
            else $other[] = preg_quote($slug, '/');
        }
        $in = substr($d['in'], 1, -1);
        $out = substr($d['out'], 1, -1);
        if ($mine) $in = '(?:' . $in . ')|^(?:' . implode('|', $mine) . ')$';
        if ($other) $out = '(?:' . $out . ')|^(?:' . implode('|', $other) . ')$';
        $t[$k]['in'] = '/' . $in . '/';
        $t[$k]['out'] = '/' . $out . '/';
    }
    return $t;
}

/* Taiwan (zh-TW): its own topic set, because its slugs and grade span (國小一年級 to 國中九年級) differ */
function topic_defs_tw() {
    return array(
        'whole-numbers' => array('name' => '大數與位值', 'in' => '/numbers-to|place-value|^number-line$|comparing-and-number/', 'out' => '/^$/',
            'blurb' => '從 100 以內的數到億，認識位值、數的順序和大小比較，並在數線上找出數的位置。'),
        'addition-and-subtraction' => array('name' => '加法與減法', 'in' => '/add|subtract|column-/', 'out' => '/fraction|decimal|integer|polynom/',
            'blurb' => '從加法和減法的意義、基本加減，到直式進位、退位和一萬以內的加減。'),
        'multiplication' => array('name' => '乘法', 'in' => '/multipl/', 'out' => '/fraction|decimal|integer|polynom|formulas|factors/',
            'blurb' => '從幾個幾、九九乘法表，到一位數乘法和多位數的直式乘法。'),
        'division' => array('name' => '除法', 'in' => '/divi|sharing/', 'out' => '/fraction|decimal|integer|polynom/',
            'blurb' => '從分裝與平分，到除法的意義、有餘數的除法和多位數的直式除法。'),
        'word-problems' => array('name' => '應用問題', 'in' => '/word-problems|two-step|three-step|multi-step|classic|quantity-relationships/', 'out' => '/^$/',
            'blurb' => '加減乘除的應用問題、兩步驟與多步驟問題，以及植樹、年齡、雞兔同籠等經典題型。'),
        'fractions' => array('name' => '分數', 'in' => '/fraction/', 'out' => '/^$/',
            'blurb' => '從單位分數、等值分數、約分與擴分，到分數的加減乘除和應用問題。'),
        'decimals' => array('name' => '小數', 'in' => '/decimal/', 'out' => '/^$/',
            'blurb' => '一位小數、二位小數、小數的大小比較，以及小數的加減乘除和取概數。'),
        'ratios-and-percentages' => array('name' => '比、百分率與速率', 'in' => '/(^|-)ratios?(-|$)|proportion(-|$)|percent|base-and-compared|speed/', 'out' => '/^$/',
            'blurb' => '比與比值、百分率、基準量與比較量、速率，以及正比、反比和連比。'),
        'estimation' => array('name' => '概數與估算', 'in' => '/round|estimat|approximat/', 'out' => '/^$/',
            'blurb' => '四捨五入、無條件進入與無條件捨去，用估算檢查答案，以及平方根的近似值。'),
        'order-of-operations' => array('name' => '四則運算與計算規律', 'in' => '/order-of-operations|calculation-rules|mixed-operations|laws-of-operations|distributive/', 'out' => '/^$/',
            'blurb' => '先乘除後加減、括號，以及交換律、結合律、分配律，讓計算更簡便。'),
        'factors-and-multiples' => array('name' => '因數與倍數', 'in' => '/factors-and|prime|gcf|standard-factorization/', 'out' => '/^$/',
            'blurb' => '因數、倍數、質數，最大公因數與最小公倍數，以及質因數分解。'),
        'integers' => array('name' => '正數與負數', 'in' => '/integer|positive-and-negative|absolute/', 'out' => '/^$/',
            'blurb' => '負數的意義、數線與絕對值，以及正負數的加減乘除。'),
        'exponents-and-roots' => array('name' => '指數與平方根', 'in' => '/exponent|square-root|scientific|radical/', 'out' => '/^$/',
            'blurb' => '指數與指數律、科學記號、平方根，以及根式的化簡與運算。'),
        'algebra' => array('name' => '代數式與多項式', 'in' => '/algebraic|polynomial|multiplication-formulas|factoring|cross-method|formulas/', 'out' => '/^$/',
            'blurb' => '用符號代表數、代數式的化簡、乘法公式、多項式的運算和因式分解。'),
        'equations' => array('name' => '方程式與不等式', 'in' => '/equation|inequalit|solving|systems|number-sentences|quadratic-formula/', 'out' => '/^$/',
            'blurb' => '算式填空、一元一次方程式、二元一次聯立方程式、一元二次方程式和一元一次不等式。'),
        'functions-and-graphs' => array('name' => '坐標與函數', 'in' => '/coordinate|function|graphs-of|maximum-and-minimum|distance-formula/', 'out' => '/^$/',
            'blurb' => '坐標平面、兩點距離、一次函數和二次函數的圖形，以及最大值與最小值。'),
        'patterns-and-sequences' => array('name' => '規律與數列', 'in' => '/pattern|sequence|series/', 'out' => '/^$/',
            'blurb' => '找出圖形和數的規律、等差數列、等差級數和等比數列。'),
        'time' => array('name' => '時間', 'in' => '/(^|-)time(-|$)|dates|years-months/', 'out' => '/^$/',
            'blurb' => '認識時鐘、幾時幾分、年月日、時間的換算和計算。'),
        'measurement' => array('name' => '長度、重量與容量', 'in' => '/comparing-length|meters$|millimeters|kilometers|kilograms|liters|metric-tons|capacity/', 'out' => '/area-square|arc-length/',
            'blurb' => '比長短、公分與公尺、毫米與公里、公斤與公克、公升與毫升，以及單位換算。'),
        'area-and-perimeter' => array('name' => '面積與周長', 'in' => '/area|perimeter|circumference/', 'out' => '/surface|sector|volume|capacity/',
            'blurb' => '周長、面積單位，長方形、三角形、平行四邊形和梯形的面積，以及圓周長和圓面積。'),
        'volume' => array('name' => '體積與表面積', 'in' => '/volume|surface-area/', 'out' => '/^$/',
            'blurb' => '體積單位、長方體與正方體的體積、柱體的體積，以及表面積。'),
        'angles' => array('name' => '角度', 'in' => '/(^|-)angles?(-|$)/', 'out' => '/triangle/',
            'blurb' => '認識角、用量角器量角、旋轉角、多邊形的內角和，以及圓周角。'),
        'shapes' => array('name' => '平面圖形', 'in' => '/shapes$|^triangles$|quadrilateral|parallelogram|squares-and-rectangles|^circles$|congruent-figures|perpendicular|line-symmetry/', 'out' => '/area|faces/',
            'blurb' => '三角形、四邊形和圓的性質，垂直與平行、全等圖形和線對稱。'),
        'solids' => array('name' => '立體圖形', 'in' => '/solids|nets|three-views|faces|lines-and-planes/', 'out' => '/^$/',
            'blurb' => '正方體、長方體、角柱與圓柱，展開圖、三視圖，以及空間中的線與面。'),
        'circles' => array('name' => '圓', 'in' => '/circle|circum|sector|arc-length|inscribed|incenter|centroid/', 'out' => '/^$/',
            'blurb' => '圓的構成、圓周長與圓面積、扇形與弧長，以及圓周角和三角形的三心。'),
        'geometry' => array('name' => '三角形與幾何證明', 'in' => '/triangle|pythagorean|parallel-lines|proportional-segments|similar|proofs|polygon-angle/', 'out' => '/area|quadrilateral-properties|^triangles$/',
            'blurb' => '三角形的性質、全等與相似、畢氏定理、平行線與截角，以及幾何證明。'),
        'transformations' => array('name' => '旋轉、對稱與縮放', 'in' => '/rotation|enlargement|map-scales|similar-figures|line-symmetry/', 'out' => '/^$/',
            'blurb' => '旋轉、線對稱、放大與縮小、比例尺和相似形。'),
        'statistics' => array('name' => '統計圖表', 'in' => '/graph|chart|^tables$|sorting|statistical|mean-median|box-plots|cumulative|averages/', 'out' => '/graphs-of/',
            'blurb' => '分類整理、統計表、長條圖、折線圖、圓形圖、平均數、中位數、眾數和盒狀圖。'),
        'probability' => array('name' => '機率與可能性', 'in' => '/probab|likelihood|^counting$/', 'out' => '/^$/',
            'blurb' => '可能性的大小、樹狀圖與數數，以及機率的計算。'),
        'trigonometry' => array('name' => '三角函數', 'in' => '/trigonometric|law-of-sines/', 'out' => '/^$/',
            'blurb' => '廣義角與弧度、三角函數的定義與正負、和角與倍角公式、正弦函數的圖形，以及正弦定理和餘弦定理。'),
        'vectors-and-complex-numbers' => array('name' => '向量與複數', 'in' => '/vectors|complex-numbers/', 'out' => '/^$/',
            'blurb' => '平面向量與空間向量的坐標運算、內積與夾角，以及複數的四則運算和複數平面。'),
        'analytic-geometry' => array('name' => '坐標幾何與圓錐曲線', 'in' => '/lines-and-slope|equations-of-circles|ellipses|hyperbolas|parabolas/', 'out' => '/^$/',
            'blurb' => '直線的斜率與方程式、圓的方程式，以及橢圓、雙曲線、拋物線的標準式。'),
        'calculus' => array('name' => '導數與微分', 'in' => '/derivatives/', 'out' => '/^$/',
            'blurb' => '極限與導數、微分公式、切線，以及用導數求函數的遞增、遞減、極值和最大最小值。'),
        'counting-and-probability' => array('name' => '排列組合與機率分佈', 'in' => '/permutations|binomial-theorem|random-variables|conditional-probability|correlation/', 'out' => '/^$/',
            'blurb' => '加法原理與乘法原理、排列組合、二項式定理、隨機變數與期望值、條件機率、常態分佈，以及相關與迴歸。'),
    );
}

/* China (cn): simplified Chinese topic names and cn unit slugs */
function topic_defs_cn() {
    return array(
        'numbers' => array('name' => '数的认识', 'in' => '/^numbers|large-numbers|composing-numbers|negative-numbers|factors-and-multiples|^counting-to|counting-in-groups|comparing-quantities|ordinal-numbers|splitting-and-combining/', 'out' => '/^$/',
            'blurb' => '从 10 以内的数、100 以内的数到亿以上的数，认识数位和计数单位、数的组成、比大小，因数与倍数，以及负数。'),
        'addition-and-subtraction' => array('name' => '加法和减法', 'in' => '/add|subtract|carrying|borrowing|number-sentences/', 'out' => '/fraction|decimal|rational/',
            'blurb' => '从 10 以内的加减法、20 以内的进位加法和退位减法，到 100 以内和万以内的笔算加减。'),
        'multiplication' => array('name' => '乘法', 'in' => '/multipl|meaning-of-times|three-digit-by-two/', 'out' => '/fraction|decimal|factors|rational|polynomial|formulas/',
            'blurb' => '乘法的意义、乘法口诀、倍的认识，以及多位数乘一位数、两位数乘两位数和三位数乘两位数。'),
        'division' => array('name' => '除法', 'in' => '/divi/', 'out' => '/fraction|decimal|rational/',
            'blurb' => '平均分和除法的意义、用乘法口诀求商、有余数的除法，以及除数是一位数和两位数的除法。'),
        'order-of-operations' => array('name' => '四则运算和运算律', 'in' => '/order-of-operations|laws-of-operations|mixed-operations/', 'out' => '/^$/',
            'blurb' => '混合运算的顺序、小括号，以及加法和乘法的交换律、结合律和乘法分配律。'),
        'word-problems' => array('name' => '解决问题', 'in' => '/two-step|chickens-and-rabbits|pigeonhole/', 'out' => '/^$/',
            'blurb' => '两步计算的实际问题，以及鸡兔同笼、鸽巢问题等数学广角的问题。'),
        'estimation' => array('name' => '估算和近似数', 'in' => '/estimat|rounding/', 'out' => '/^$/',
            'blurb' => '加减法和乘除法的估算，用“四舍五入”法求近似数，用“万”“亿”作单位。'),
        'fractions' => array('name' => '分数', 'in' => '/fraction/', 'out' => '/algebraic/',
            'blurb' => '分数的初步认识、分数的意义和性质、约分和通分，以及分数的加减乘除。'),
        'decimals' => array('name' => '小数', 'in' => '/decimal/', 'out' => '/^$/',
            'blurb' => '小数的初步认识、小数的意义和性质，以及小数的加减法、乘法和除法。'),
        'ratios-and-percentages' => array('name' => '比、比例和百分数', 'in' => '/(^|-)ratios?(-|$)|^proportion$|percent|discounts/', 'out' => '/^$/',
            'blurb' => '比的意义和化简、按比分配，百分数，折扣、成数、税率和利率，以及正比例、反比例和比例尺。'),
        'rational-and-real-numbers' => array('name' => '有理数与实数', 'in' => '/rational-numbers|real-numbers|powers-and-scientific|quadratic-radicals/', 'out' => '/^$/',
            'blurb' => '正数和负数、数轴、相反数和绝对值，有理数的加减乘除和乘方，科学记数法，平方根、立方根、实数和二次根式。'),
        'algebra' => array('name' => '整式与分式', 'in' => '/algebraic|polynomials|multiplication-formulas|factorization/', 'out' => '/^$/',
            'blurb' => '用字母表示数，整式的加减，幂的运算和整式的乘法，乘法公式，因式分解，以及分式的运算。'),
        'equations-and-inequalities' => array('name' => '方程与不等式', 'in' => '/equation|inequalit/', 'out' => '/of-circles/',
            'blurb' => '简易方程、一元一次方程、二元一次方程组、不等式与不等式组、分式方程和一元二次方程。'),
        'functions' => array('name' => '函数', 'in' => '/coordinate-plane|functions$|exponents-and-logarithms/', 'out' => '/trigonometric/',
            'blurb' => '平面直角坐标系，一次函数、二次函数和反比例函数，函数的概念与性质，指数、对数和指数函数、对数函数。'),
        'measurement' => array('name' => '常见的量', 'in' => '/centimeters|comparing-length|(^|-)grams|measurement-units|hectares|^rmb$|telling-time|hours|years-months/', 'out' => '/^$/',
            'blurb' => '认识人民币，厘米和米、克和千克、吨和千米，时、分、秒和年、月、日，以及公顷和平方千米。'),
        'area-and-perimeter' => array('name' => '周长和面积', 'in' => '/^area|rectangles-and-squares|^circles$/', 'out' => '/^$/',
            'blurb' => '长方形和正方形的周长，面积单位，长方形、平行四边形、三角形、梯形的面积，以及圆的周长和面积。'),
        'shapes' => array('name' => '平面图形', 'in' => '/2d-shapes|recognizing-shapes|^angles$|measuring-angles|parallel-perpendicular|^triangles$|rectangles-and-squares|^circles$/', 'out' => '/^$/',
            'blurb' => '认识图形、角的初步认识和角的度量，平行与垂直，三角形、四边形和圆的特征。'),
        'geometry' => array('name' => '三角形、四边形与圆', 'in' => '/geometric-figures|intersecting|triangles-and-polygons|congruent|parallelograms$|pythagorean|similarity|^trigonometric-functions$|circle-geometry/', 'out' => '/^$/',
            'blurb' => '直线、射线、线段和角，相交线与平行线，三角形和多边形，全等和相似，勾股定理，平行四边形，锐角三角函数，以及圆。'),
        'solids' => array('name' => '立体图形', 'in' => '/3d-shapes|observing|cuboids|cylinders|projections|solid-geometry/', 'out' => '/^$/',
            'blurb' => '认识长方体、正方体、圆柱和球，观察物体，长方体、正方体、圆柱和圆锥的表面积和体积，投影与视图，以及高中的立体几何初步。'),
        'position-and-movement' => array('name' => '图形的位置与运动', 'in' => '/position|directions|symmetry|rotation/', 'out' => '/^$/',
            'blurb' => '上下前后左右、东南西北，用数对和方向与距离确定位置，以及轴对称、平移和旋转。'),
        'statistics' => array('name' => '统计与概率', 'in' => '/sorting|data-collection|data-analysis|^tables$|graphs|charts|likelihood|^probability$|^statistics$|paired-data/', 'out' => '/trigonometric/',
            'blurb' => '分类与整理、统计表和统计图、平均数、可能性，频数分布直方图、中位数、众数、方差、概率，以及高中的抽样、百分位数和成对数据的统计分析。'),
        'sets-and-logic' => array('name' => '集合、逻辑与不等式', 'in' => '/^sets$|^logic$|quadratic-inequalities/', 'out' => '/^$/',
            'blurb' => '高中数学的预备知识：集合的运算、充要条件、全称量词与存在量词、基本不等式和一元二次不等式。'),
        'trigonometry' => array('name' => '三角函数', 'in' => '/angles-and-trigonometric|trigonometric-identities|graphs-of-trigonometric|solving-triangles/', 'out' => '/^$/',
            'blurb' => '任意角和弧度制、三角函数的定义和诱导公式、三角恒等变换、y ＝ A sin(ωx ＋ φ) 的图象与性质，以及正弦定理和余弦定理。'),
        'vectors-and-complex-numbers' => array('name' => '向量与复数', 'in' => '/vectors|complex-numbers/', 'out' => '/^$/',
            'blurb' => '平面向量和空间向量的坐标运算、数量积、夹角和法向量，以及复数的四则运算和复平面。'),
        'analytic-geometry' => array('name' => '解析几何', 'in' => '/^lines$|equations-of-circles|ellipses|hyperbolas|parabolas/', 'out' => '/^$/',
            'blurb' => '直线的方程、圆的方程，以及椭圆、双曲线、抛物线的标准方程和几何性质。'),
        'sequences-and-derivatives' => array('name' => '数列与导数', 'in' => '/^sequences$|derivatives/', 'out' => '/^$/',
            'blurb' => '等差数列和等比数列，导数的概念和运算，用导数研究函数的单调性、极值和最值。'),
        'counting-and-probability' => array('name' => '计数原理与概率分布', 'in' => '/counting-principles|binomial-theorem|random-variables|conditional-probability/', 'out' => '/^$/',
            'blurb' => '分类加法和分步乘法计数原理、排列组合、二项式定理、随机变量的分布列、二项分布、超几何分布、条件概率和正态分布。'),
    );
}

/* Germany (de): German topic names and German unit slugs */
function topic_defs_de() {
    return topic_defs_de_gym(array(
        'zahlen-und-stellenwerte' => array('name' => 'Zahlen und Stellenwerte',
            'in' => '/^zahlen-(bis|vergleichen)|stellenwert|runden|zahlenraum|zahlen-ordnen|negative|potenz|rational|wurzel|logarithm/', 'out' => '/potenzfunktion/',
            'blurb' => 'Zahlen lesen und schreiben, Hunderter, Zehner und Einer, Zahlen vergleichen und ordnen, der Zahlenstrahl und das Runden. Dazu negative und rationale Zahlen, Potenzen und Potenzgesetze, Zehnerpotenzen, Quadratwurzeln, Wurzelgesetze, reelle Zahlen und Logarithmen.'),
        'plus-und-minus' => array('name' => 'Addition und Subtraktion',
            'in' => '/plus|minus|addition|subtraktion|addieren|subtrahieren|ergaenzen|verdoppeln/', 'out' => '/^$/',
            'blurb' => 'Kopfrechnen, halbschriftliches Rechnen und die schriftlichen Verfahren mit Übertrag und Entbündeln.'),
        'mal-und-geteilt' => array('name' => 'Multiplikation und Division',
            'in' => '/einmaleins|multipli|dividier|division|mal-und|geteilt|teiler|primzahl/', 'out' => '/ausmultipl/',
            'blurb' => 'Das kleine Einmaleins, Geteiltaufgaben, Rechnen mit Zehnerzahlen, halbschriftliches und schriftliches Multiplizieren und Dividieren, das Teilen mit Rest sowie Teiler, Vielfache und Primzahlen.'),
        'brueche-und-dezimalzahlen' => array('name' => 'Brüche, Dezimalzahlen und Prozente',
            'in' => '/brueche|dezimal|prozent|gemischte-zahlen|zins/', 'out' => '/^$/',
            'blurb' => 'Brüche als Anteile, erweitern und kürzen, vergleichen und mit Brüchen rechnen, Dezimalzahlen und periodische Dezimalzahlen, das Rechnen mit dem Komma, Prozentrechnung, prozentuale Veränderung und Zinsrechnung.'),
        'groessen' => array('name' => 'Größen und Messen',
            'in' => '/geld|laengen|gewicht|uhrzeit|zeitspannen|zeit-und|kalender|hohlmasse|liter|rauminhalt|massstab|volumen/', 'out' => '/^$/',
            'blurb' => 'Mit Euro und Cent, Millimetern bis Kilometern, Gramm bis Tonnen, Litern und Millilitern sowie Uhrzeiten, Zeitspannen und dem Kalender rechnen, umwandeln und schätzen. Dazu Kommaschreibweise und Maßstab.'),
        'sachaufgaben' => array('name' => 'Sachaufgaben',
            'in' => '/sachaufgaben|sachrechnen/', 'out' => '/^$/',
            'blurb' => 'Sachaufgaben mit einem und mehreren Rechenschritten: Frage, Rechnung, Antwort.'),
        'geometrie' => array('name' => 'Geometrie',
            'in' => '/koerper|figuren|symmetrie|flaeche|umfang|geometrie|wuerfel|parallel|senkrecht|vierecke|lage-und|strecken|koordinaten|winkel|kreis|dreieck|prism|kongruenz|thales|zylinder|pythagoras|aehnlich|strahlen|trigonometr|pyramide|kegel|kugel|bogenmass|einheitskreis|sinussatz/', 'out' => '/^$/',
            'blurb' => 'Formen und Körper, Lage und Richtung, Würfelnetze, Ansichten und Baupläne, Strecken und Geraden, parallel und senkrecht, Vierecke, Winkel, das Koordinatensystem, Achsen- und Punktsymmetrie, Dreiecke konstruieren, Kongruenzsätze, Satz des Thales, Umfang, Flächeninhalt, Kreis, Prismen, Zylinder und Volumen. Dazu der Satz des Pythagoras, Ähnlichkeit und Strahlensätze, Trigonometrie im rechtwinkligen Dreieck und am Einheitskreis, Sinus- und Kosinussatz, Bogenmaß und Kreisausschnitt sowie Pyramide, Kegel und Kugel.'),
        'muster-und-strukturen' => array('name' => 'Muster und Strukturen',
            'in' => '/muster|zahlenfolgen|zahlenmauer|rechengesetze|zuordnung|gleichung|terme|ausmultipl|binomisch/', 'out' => '/^$/',
            'blurb' => 'Zahlenfolgen und Regeln, Zahlenmauern und wachsende Muster erkennen, beschreiben und fortsetzen, Rechengesetze und Klammern nutzen, Terme umformen, Ausmultiplizieren, binomische Formeln, Bruchterme, lineare Gleichungen, proportionale und antiproportionale Zuordnungen und Dreisatz.'),
        'lineare-funktionen-und-gleichungssysteme' => array('name' => 'Lineare Funktionen und Gleichungssysteme',
            'in' => '/funktion|geradengleichung|gleichungssystem/', 'out' => '/quadratisch|exponential|potenzfunktion|polynom|sinus/',
            'blurb' => 'Lineare Funktionen mit Steigung und y-Achsenabschnitt, Geradengleichungen aufstellen und lineare Gleichungssysteme grafisch, rechnerisch und in Sachaufgaben lösen.'),
        'quadratische-funktionen-und-gleichungen' => array('name' => 'Quadratische Funktionen und Gleichungen',
            'in' => '/quadratisch|scheitelpunkt/', 'out' => '/^$/',
            'blurb' => 'Parabeln, Scheitelpunktform und Normalform, quadratische Ergänzung, quadratische Gleichungen mit p-q- und abc-Formel und Sachaufgaben mit Parabeln.'),
        'exponential-potenz-und-winkelfunktionen' => array('name' => 'Exponential-, Potenz- und Winkelfunktionen',
            'in' => '/exponential|exponentiell|potenzfunktion|polynomfunktion|sinus-und-kosinusfunktion/', 'out' => '/^$/',
            'blurb' => 'Exponentialfunktionen, exponentielles Wachstum und Zerfall mit Zinseszins und Halbwertszeit, Potenzfunktionen und Hyperbeln, Polynomfunktionen mit Nullstellen und Symmetrie sowie die Sinus- und Kosinusfunktion mit Amplitude und Periode.'),
        'daten-und-zufall' => array('name' => 'Daten und Zufall',
            'in' => '/diagramm|tabellen|daten|wahrscheinlich|zufall|kombinatorik|boxplot|vierfelder|erwartungswert/', 'out' => '/^$/',
            'blurb' => 'Strichlisten, Tabellen, Säulen- und Liniendiagramme lesen und auswerten, Kennwerte und Boxplots, Kombinationen zählen, Wahrscheinlichkeiten, mehrstufige Baumdiagramme, Pfad- und Summenregel, Vierfeldertafeln, bedingte Wahrscheinlichkeit und der Erwartungswert.'),
    ));
}

/* gymnasiale Oberstufe (de Klasse 11–13, ch Gymnasium): Analysis, Vektorgeometrie, Folgen, Stochastik */
function topic_defs_de_gym($d) {
    $gym = array('exponential-potenz-und-winkelfunktionen' => 'gebrochenrational', 'muster-und-strukturen' => 'folgen|reihen-und',
                 'daten-und-zufall' => 'binomial|statistische');
    foreach ($gym as $k => $re) {
        $d[$k]['in'] = preg_replace('#/$#', '|' . $re . '/', $d[$k]['in']);
    }
    $gout = 'gebrochenrational|stammfunktion|integral|ableitung|kurvendiskussion|extremwert|vektor|skalarprodukt|geraden-und-ebenen';
    foreach (array('zahlen-und-stellenwerte', 'lineare-funktionen-und-gleichungssysteme', 'geometrie') as $k) {
        $d[$k]['out'] = $d[$k]['out'] === '/^$/' ? '/' . $gout . '/' : preg_replace('#/$#', '|' . $gout . '/', $d[$k]['out']);
    }
    $d['differenzial-und-integralrechnung'] = array('name' => 'Differenzial- und Integralrechnung',
        'in' => '/ableitung|kurvendiskussion|extremwert|stammfunktion|integral/', 'out' => '/^$/',
        'blurb' => 'Ableitungen und Tangenten, Ableitungsregeln, Kurvendiskussion, Extremwertaufgaben, Stammfunktionen, bestimmte Integrale und Flächen.');
    $d['vektorgeometrie'] = array('name' => 'Vektorgeometrie',
        'in' => '/vektor|skalarprodukt|geraden-und-ebenen/', 'out' => '/^$/',
        'blurb' => 'Vektoren in der Ebene und im Raum, Betrag, Skalar- und Vektorprodukt, Winkel, Geraden und Ebenen, Schnittpunkte und Abstände.');
    return $d;
}

/* Switzerland (ch, Deutschschweiz): the German topics and slugs, written the Swiss way (ss, Franken und Rappen) */
function topic_defs_ch() {
    $d = topic_defs_de();
    $m = array('ß' => 'ss', 'Euro und Cent' => 'Franken und Rappen', 'Kommaschreibweise' => 'Dezimalschreibweise');
    foreach ($d as $k => $v) {
        $d[$k]['name'] = strtr($v['name'], $m);
        $d[$k]['blurb'] = strtr($v['blurb'], $m);
    }
    // Kindergarten slugs
    $kg = array('zahlen-und-stellenwerte' => '^zaehlen-bis|mengen-vergleichen', 'plus-und-minus' => 'dazuzaehlen|wegnehmen|zahlen-zerlegen',
                'groessen' => 'tagesablauf', 'daten-und-zufall' => 'sortieren-und');
    foreach ($kg as $k => $re) {
        $d[$k]['in'] = preg_replace('#/$#', '|' . $re . '/', $d[$k]['in']);
    }
    return $d;
}

/* France: French unit slugs, French names */
function topic_defs_fr() {
    return array(
        'nombres' => array('name' => 'Nombres et numération',
            'in' => '/nombres|numeration|ranger|comparer-les|compter|valeur-absolue/', 'out' => '/fraction|decima/',
            'blurb' => 'Lire, écrire et décomposer les nombres, les unités de numération, comparer et ranger, placer des nombres sur une droite graduée.'),
        'addition-et-soustraction' => array('name' => 'Addition et soustraction',
            'in' => '/addition|soustraction|calcul-mental|complements|doubles-et-moities/', 'out' => '/fraction/',
            'blurb' => 'Calcul mental, compléments, addition et soustraction posées avec retenues, et problèmes additifs.'),
        'multiplication-et-division' => array('name' => 'Multiplication et division',
            'in' => '/multiplication|division|tables|partage|multiples|arithmetique/', 'out' => '/fraction|tables-d-addition|relatif|suite/',
            'blurb' => 'Tables de multiplication, multiples et diviseurs, multiplication posée, partages et groupements, division euclidienne et décimale.'),
        'fractions' => array('name' => 'Fractions',
            'in' => '/fraction/', 'out' => '/^$/',
            'blurb' => 'Lire et écrire des fractions, les placer, les comparer, trouver des fractions égales, additionner et soustraire des fractions, fraction d’une quantité.'),
        'nombres-decimaux' => array('name' => 'Nombres décimaux',
            'in' => '/decima|arrondir/', 'out' => '/division/',
            'blurb' => 'Dixièmes, centièmes et millièmes, fractions décimales et écriture à virgule, comparer, ranger et arrondir des nombres décimaux.'),
        'algebre-et-proportionnalite' => array('name' => 'Algèbre et proportionnalité',
            'in' => '/egalites|programme|proportionnalit|pourcentage|echelle|agrandissement|(^|-)ratios?(-|$)/', 'out' => '/^$/',
            'blurb' => 'Égalités à trous, programmes de calcul, suites de nombres et de motifs, tableaux de proportionnalité et recettes.'),
        'nombres-relatifs' => array('name' => 'Nombres relatifs',
            'in' => '/relatif/', 'out' => '/^$/',
            'blurb' => 'Nombres positifs et négatifs, droite graduée et repère, comparer, additionner, soustraire, multiplier et diviser des nombres relatifs.'),
        'puissances-et-racines' => array('name' => 'Puissances et racines carrées',
            'in' => '/puissance|racine|carres-et-cubes|notation-scientifique/', 'out' => '/^$/',
            'blurb' => 'Carrés et cubes, puissances de 10, notation scientifique, racines carrées et équation x² = a.'),
        'calcul-litteral-et-equations' => array('name' => 'Calcul littéral et équations',
            'in' => '/priorites|schemas-en-barres|expression|litteral|equation|developper|factoris|identites|programmes-de-calcul|enchainement|systeme|signes/', 'out' => '/^$/',
            'blurb' => 'Priorités opératoires, schémas en barres, expressions littérales, développer et factoriser, identités remarquables, équations et inéquations.'),
        'fonctions' => array('name' => 'Fonctions',
            'in' => '/fonction|variations-et-extremums|deriv|exponentiel|logarithme|continuite/', 'out' => '/^$/',
            'blurb' => 'Tableaux de valeurs et graphiques, image et antécédent, fonctions linéaires et affines, fonction carré.'),
        'suites' => array('name' => 'Suites numériques',
            'in' => '/(^|-)suites-|-de-suites$|recurrence/', 'out' => '/^$/',
            'blurb' => 'Suites définies de façon explicite ou par récurrence, suites arithmétiques et géométriques, sens de variation, sommes de termes, limites et seuils.'),
        'second-degre' => array('name' => 'Second degré',
            'in' => '/second-degre|forme-canonique/', 'out' => '/^$/',
            'blurb' => 'Forme canonique et sommet de la parabole, discriminant, équations du second degré, signe d’un trinôme, factorisation et inéquations.'),
        'derivation' => array('name' => 'Dérivation',
            'in' => '/deriv/', 'out' => '/^$/',
            'blurb' => 'Taux de variation, nombre dérivé et tangente, formules de dérivation, signe de la dérivée, variations, extremums et optimisation.'),
        'calcul-integral' => array('name' => 'Primitives et calcul intégral',
            'in' => '/primitive|integral/', 'out' => '/^$/',
            'blurb' => 'Primitives des fonctions usuelles, équations différentielles y′ = ay + b, intégrales, aires sous une courbe, valeur moyenne, linéarité et relation de Chasles.'),
        'problemes' => array('name' => 'Résolution de problèmes',
            'in' => '/probleme/', 'out' => '/^$/',
            'blurb' => 'Problèmes additifs et multiplicatifs en une ou plusieurs étapes, comparaisons « de plus » et « fois plus ».'),
        'grandeurs-et-mesures' => array('name' => 'Grandeurs et mesures',
            'in' => '/longueur|masse|contenance|perimetre|monnaie|heure|duree|mesure|(^|-)aires|volume/', 'out' => '/^$/',
            'blurb' => 'Longueurs et périmètres, masses, contenances, aires, lire l’heure et calculer des durées, la monnaie et les conversions.'),
        'geometrie' => array('name' => 'Espace et géométrie',
            'in' => '/solide|figure|symetrie|repere|angle|geometrie|deplacer|droite|triangle|quadrilatere|mediatrice|cercle|parallelogramme|translation|pythagore|thales|trigonometr|vecteur|sphere|pyramide|reperage|milieu|cone|colinearite|scalaire|kashi|espace|orthogonalite/', 'out' => '/^$/',
            'blurb' => 'Solides, figures planes, angles droits, symétrie axiale, se repérer et se déplacer sur un plan ou un quadrillage.'),
        'donnees' => array('name' => 'Organisation et gestion des données',
            'in' => '/tableau|diagramme|donnees|graphique|probabilit|statistique|echantillon|aleatoire|variance|binomiale|denombrement|concentration/', 'out' => '/coordonnees|signes/',
            'blurb' => 'Lire et compléter des tableaux, diagrammes en barres, courbes et diagrammes circulaires, et premières probabilités.'),
    );
}

/* Italy: Italian unit slugs, Italian names */
function topic_defs_it() {
    return array(
        'numeri' => array('name' => 'Numeri',
            'in' => '/numeri|ordinare|potenz|pari-e-dispari|espression|multipli|mcd|insiemi|radice|radical/', 'out' => '/decimal|frazion/',
            'blurb' => 'Leggere, scrivere e scomporre i numeri, il valore posizionale delle cifre, confrontare e ordinare i numeri sulla retta.'),
        'addizione-e-sottrazione' => array('name' => 'Addizione e sottrazione',
            'in' => '/addizion|sottrazion|calcolo-mentale|amici-del/', 'out' => '/^$/',
            'blurb' => 'Calcolo mentale, addizioni e sottrazioni in colonna con il cambio, prova e proprietà delle operazioni.'),
        'moltiplicazione-e-divisione' => array('name' => 'Moltiplicazione e divisione',
            'in' => '/moltiplic|division|tabellin|doppio/', 'out' => '/polinom/',
            'blurb' => 'Tabelline, moltiplicazioni in colonna, divisioni con il resto, moltiplicare e dividere per 10, 100 e 1000.'),
        'frazioni-e-decimali' => array('name' => 'Frazioni e numeri decimali',
            'in' => '/frazion|decimal|percentual/', 'out' => '/algebric/',
            'blurb' => 'Unità frazionarie, frazione di una quantità, frazioni decimali, numeri decimali con l’euro e le misure, percentuali.'),
        'problemi' => array('name' => 'Problemi',
            'in' => '/problemi|compravendita/', 'out' => '/^$/',
            'blurb' => 'Problemi con una o due operazioni, dati utili e inutili, domande nascoste, problemi con l’euro e le misure.'),
        'misure' => array('name' => 'Misure',
            'in' => '/misure|lunghezz|peso|capacit|euro|orologio|tempo/', 'out' => '/circonferenz/',
            'blurb' => 'Misure di lunghezza, peso e capacità, equivalenze, l’euro, l’orologio e la durata del tempo.'),
        'geometria' => array('name' => 'Geometria',
            'in' => '/linee|angoli|figure|poligon|perimetro|solidi|simmetria|percorsi|cerchio|circonferenz|trasformazion|cartesian|triangol|quadrilater|isometri|segmenti|rette|pitagora|similitudine|poliedri|rotazione|parallelogramm|trapez|spazio|(^|-)area(-|$)/', 'out' => '/^$/',
            'blurb' => 'Linee e angoli, poligoni e perimetro, figure solide, simmetria, percorsi e reticoli.'),
        'proporzioni-e-funzioni' => array('name' => 'Proporzioni e funzioni',
            'in' => '/rapporti|proporzional|(^|-)retta(-|$)|funzion|successioni/', 'out' => '/esponenzial|logaritm|goniometr|studio-di-funzione|dominio-e-segno/',
            'blurb' => 'Rapporti e proporzioni, grandezze direttamente e inversamente proporzionali, funzioni e rette nel piano cartesiano.'),
        'geometria-analitica' => array('name' => 'Geometria analitica e coniche',
            'in' => '/cartesian|fasci-di-rette|parabola|ellisse|iperbole|geometria-analitica/', 'out' => '/trasformazioni-e-piano/',
            'blurb' => 'Il piano cartesiano: distanza e punto medio, la retta e i fasci di rette, parabola, circonferenza, ellisse e iperbole con le loro equazioni.'),
        'esponenziali-e-logaritmi' => array('name' => 'Esponenziali e logaritmi',
            'in' => '/esponenzial|logaritm/', 'out' => '/^$/',
            'blurb' => 'Potenze con esponente reale, funzione esponenziale, logaritmi e loro proprietà, equazioni e disequazioni esponenziali e logaritmiche.'),
        'goniometria-e-trigonometria' => array('name' => 'Goniometria e trigonometria',
            'in' => '/goniometr|trigonometr/', 'out' => '/^$/',
            'blurb' => 'Radianti, seno, coseno e tangente, formule goniometriche, equazioni goniometriche, teoremi dei seni e del coseno.'),
        'calcolo-letterale-ed-equazioni' => array('name' => 'Calcolo letterale ed equazioni',
            'in' => '/letterale|monomi|polinomi|equazion|prodotti-notevoli|scomposizion|algebric|sistemi/', 'out' => '/esponenzial|logaritm|goniometr|differenzial/',
            'blurb' => 'Monomi e polinomi, prodotti notevoli, equazioni di primo grado e problemi risolti con le equazioni.'),
        'analisi' => array('name' => 'Limiti, derivate e integrali',
            'in' => '/limiti|continuita|asintot|derivat|calcolo-differenziale|massimi|studio-di-funzione|integral|differenzial|dominio-e-segno/', 'out' => '/^$/',
            'blurb' => 'Analisi per la quinta liceo: dominio e segno, limiti e forme indeterminate, continuità e asintoti, derivate e loro teoremi, massimi e minimi, studio di funzione, integrali ed equazioni differenziali.'),
        'dati-e-probabilita' => array('name' => 'Dati e probabilità',
            'in' => '/dati|probabilit|grafic|indagin|statistic|combinator/', 'out' => '/cartesian/',
            'blurb' => 'Indagini, tabelle, ideogrammi e istogrammi, la moda, eventi certi, possibili e impossibili.'),
    );
}

/* Spain: Spanish unit slugs, Spanish names (LOMLOE) */
function topic_defs_es() {
    return array(
        'numeros' => array('name' => 'Números',
            'in' => '/numeros|numeracion|comparar|contar-hasta|redondeo|romanos|potencias|jerarquia|radicales|logaritmos|notacion-cientifica|propiedades-de-las-operaciones/', 'out' => '/decimal|fraccion|medir/',
            'blurb' => 'Leer, escribir y descomponer números, valor posicional, comparar, ordenar y redondear, números romanos.'),
        'suma-y-resta' => array('name' => 'Suma y resta',
            'in' => '/suma|resta|calculo-mental|agregar-y-quitar/', 'out' => '/fraccion|decimal|riemann/',
            'blurb' => 'Cálculo mental, sumas y restas en vertical con llevadas, estimaciones y problemas de sumar y restar.',
            'blurb_mx' => 'Cálculo mental, sumas y restas en vertical con reagrupación, estimaciones y problemas de sumar y restar.'),
        'multiplicacion-y-division' => array('name' => 'Multiplicación y división',
            'in' => '/multiplica|division|divisiones|tablas-de-multiplicar|multiplos|divisores|repartos|separar-y-repartir|dobles|divisibilidad|mcd-y-mcm/', 'out' => '/fraccion|decimal/',
            'blurb' => 'Tablas de multiplicar, multiplicaciones y divisiones por una y dos cifras, la prueba de la división, múltiplos y divisores.'),
        'fracciones-y-decimales' => array('name' => 'Fracciones y decimales',
            'in' => '/fraccion|decimal|porcentaje|mitad-tercio|mercantil|matematica-financiera/', 'out' => '/proporcionalidad|algebraicas/',
            'blurb' => 'Fracciones de la unidad y de una cantidad, fracciones equivalentes, décimas y centésimas, sumar y restar decimales.'),
        'problemas' => array('name' => 'Problemas',
            'in' => '/problemas/', 'out' => '/^$/',
            'blurb' => 'Problemas de una y dos operaciones con datos de la vida diaria: compras, viajes, recetas y repartos.'),
        'magnitudes-y-medida' => array('name' => 'Magnitudes y medida',
            'in' => '/longitud|masa|capacidad|medida|tiempo|reloj|dinero|monedas|medir|calendario|dias-semanas|perimetro|area|superficie|^volumen$|conversion-de-unidades|volumen-de-/', 'out' => '/poligonos-y-areas|integrales|tendencia-central|con-expresiones|expresiones-algebraicas|dispersion/',
            'blurb' => 'Longitud, masa y capacidad, cambio de unidades, perímetro y área, el reloj y el tiempo, el dinero en euros.',
            'blurb_mx' => 'Longitud, masa y capacidad, cambio de unidades, perímetro y área, el reloj y el tiempo, el dinero en pesos.'),
        'geometria' => array('name' => 'Geometría',
            'in' => '/parabola|elipse|ecuacion-general-de-segundo|leyes-de-senos|euclidiana|fractales|angulos|rectas|poligonos|prismas|piramides|cartesiano|triangulos|cuadrilateros|cuerpos|simetria|coordenadas|figuras|circunferencia|posiciones|orientacion|pitagoras|semejanza|trigonometria|movimientos|analitica|espacio|vectores|conicas|triangulos|planos|distancias|construcciones|esfera|trigonometric/', 'out' => '/^area-|volumenes-de-cuerpos|graficas|perimetro-y-area|volumen-de-/',
            'blurb' => 'Rectas y ángulos, polígonos, triángulos y cuadriláteros, circunferencia y círculo, cuerpos geométricos, simetría y coordenadas.'),
        'algebra-y-proporcionalidad' => array('name' => 'Álgebra y proporcionalidad',
            'in' => '/patrones|ecuaciones|expresiones|proporcionalidad|algebraico|polinomios|inecuaciones|sucesiones|matrices|determinantes|gauss|programacion-lineal|desigualdades|productos-notables|factorizacion|reparto-proporcional|lenguaje-natural|modelacion-algebraica/', 'out' => '/ecuaciones-diferenciales/',
            'blurb' => 'Series y patrones, expresiones con letras, ecuaciones, sistemas e inecuaciones, polinomios, sucesiones y proporcionalidad.'),
        'analisis' => array('name' => 'Límites, derivadas e integrales',
            'in' => '/limites|derivadas|integrales|continuidad|la-derivada|derivacion|optimizacion|origen-del-calculo|razon-de-cambio|recta-tangente|teorema-fundamental|ecuaciones-diferenciales|sumas-de-riemann|integral-indefinida|metodos-numericos|sistemas-dinamicos/', 'out' => '/^$/',
            'blurb' => 'Límites y continuidad, asíntotas, derivadas y sus aplicaciones (máximos, mínimos y optimización), integrales y cálculo de áreas.'),
        'funciones' => array('name' => 'Funciones',
            'in' => '/funciones|coordenadas-y-graficas|variacion-/', 'out' => '/^$/',
            'blurb' => 'Coordenadas y gráficas, dominio, crecimiento, máximos y mínimos, funciones lineales, cuadráticas, exponenciales y logarítmicas.'),
        'estadistica-y-probabilidad' => array('name' => 'Estadística y probabilidad',
            'in' => '/graficos|pictogramas|clasificar-y-registrar|graficas-circulares|tablas-y-graficas|tablas-de|estadistica|probabilidad|media|seguro-posible|combinatoria|distribucion|muestreo|intervalos-de-confianza|tendencia-central|histogramas|interpretacion-de-graficas|eventos|dispersion|correlacion|estudios-observacionales|hipotesis|tecnicas-de-conteo|tipos-de-variables|valores-atipicos|variabilidad-y-toma/', 'out' => '/tablas-de-multiplicar/',
            'blurb' => 'Tablas de frecuencias, gráficos de barras y de líneas, la media y la moda, sucesos seguros, posibles e imposibles.'),
    );
}

/* Brazil: Portuguese unit slugs, Portuguese names (BNCC) */
function topic_defs_br() {
    return array(
        'numeros' => array('name' => 'Números',
            'in' => '/numeros|comparar-e-ordenar|reta-numerica|sequencias|quantidades|dezenas|ordinais|classificar|potencias|radicais|radiciacao|notacao|arredondamento/', 'out' => '/decima|fraco|primos|^sequencias$|sequencias-recursivas/',
            'blurb' => 'Ler, escrever e decompor números até centenas de milhar, valor posicional, comparar, ordenar e arredondar, sequências numéricas.'),
        'fracoes-e-decimais' => array('name' => 'Frações, decimais e porcentagem',
            'in' => '/fraco|decima|decimos|dizimas|porcentage|metade-terca|juros/', 'out' => '/^$/',
            'blurb' => 'Metade, terça e quarta parte, frações e números mistos, frações equivalentes, números decimais até os milésimos, comparar frações e decimais, porcentagem.'),
        'adicao-e-subtracao' => array('name' => 'Adição e subtração',
            'in' => '/adicao|subtracao|calculo-mental|igualdade|relacoes-entre/', 'out' => '/partilha/',
            'blurb' => 'Cálculo mental, adição e subtração com reagrupamento e com decimais, conta armada, prova real, igualdade e termo desconhecido, problemas.'),
        'multiplicacao-e-divisao' => array('name' => 'Multiplicação e divisão',
            'in' => '/multiplica|divisao|tabuada|metade|terca|dobro|proporcionalidade|relacoes-entre|propriedades|multiplos|mmc|operacoes-com-numeros/', 'out' => '/principio/',
            'blurb' => 'Tabuada, multiplicação e divisão com números naturais e decimais, método da chave e resto, proporcionalidade e partilha em partes desiguais.'),
        'geometria' => array('name' => 'Geometria',
            'in' => '/figuras|solidos|localizacao|trajetos|simetria|angulos|poligonos|cartesiano|ampliacao|prismas|piramides|semelhanca|pitagoras|relacoes-metricas|distancia|vistas|retas|circunferencia|transformacoes-geometricas|mediatriz|isometricas|cilindros|trigonometria-no|leis-dos-senos/', 'out' => '/^$/',
            'blurb' => 'Localização, trajetos e plano cartesiano, figuras espaciais e planificações, prismas e pirâmides, polígonos e ângulos, ampliação e redução.'),
        'grandezas-e-medidas' => array('name' => 'Grandezas e medidas',
            'in' => '/comprimento|massa|capacidade|area|perimetro|volume|horas|tempo|temperatura|sistema-monetario|dinheiro|medida|calendario|periodos|grandezas-compostas|cilindros|superficies|escalas/', 'out' => '/tendencia/',
            'blurb' => 'Comprimento, massa e capacidade, transformação de unidades, perímetro, área e volume, horas e intervalos de tempo, o sistema monetário brasileiro.'),
        'algebra-e-funcoes' => array('name' => 'Álgebra e funções',
            'in' => '/funcoes|equacoes|produtos-notaveis|fatoracao|grandezas-proporcionais|razoes-entre|partilha|algebrica|proporcionalidade-direta|^sequencias$|sequencias-recursivas|funcao|progressao|sistemas-lineares|logaritmos|maximo-e-minimo/', 'out' => '/^$/',
            'blurb' => 'Funções e gráficos, razões entre grandezas, grandezas diretamente e inversamente proporcionais, produtos notáveis, fatoração e equações do 2º grau.'),
        'probabilidade-e-estatistica' => array('name' => 'Probabilidade e estatística',
            'in' => '/graficos|tabelas|probabilidade|pesquisa|contagem|principio-multiplicativo|principio-fundamental|permutacoes|(^|-)media(-|$)|tendencia|correlacao|histograma|box-plot/', 'out' => '/^$/',
            'blurb' => 'Tabelas de dupla entrada, gráficos de colunas e de linhas, pesquisas, problemas de contagem, espaço amostral e probabilidade como fração.'),
        'trigonometria' => array('name' => 'Trigonometria',
            'in' => '/trigonometri|senos|seno-e-cosseno/', 'out' => '/^$/',
            'blurb' => 'Seno, cosseno e tangente no triângulo retângulo, ângulos notáveis, leis dos senos e dos cossenos, ciclo trigonométrico, radianos e funções periódicas.'),
        'matematica-financeira' => array('name' => 'Matemática financeira',
            'in' => '/juros|orcamento|financiamento|taxas-e-indices/', 'out' => '/^$/',
            'blurb' => 'Acréscimos e descontos, juros simples e compostos, compras à vista e a prazo, orçamento doméstico, inflação e índices socioeconômicos.'),
    );
}

/* Türkiye (tr): Türkiye Yüzyılı Maarif Modeli. Slugs are Turkish */
function topic_defs_tr() {
    return array(
        'sayilar' => array('name' => 'Sayılar ve Basamak Değeri',
            'in' => '/sayilar|siralama|yuvarlama|ritmik|tek-ve-cift|basamak|buyuk-sayilar|nesne-sayisini|sayi-araliklari|sayi-kumeleri|nesne-sayma|bir-bakista/', 'out' => '/islem|asal|ondalik|kesir|toplama|cikarma|rasyonel|tam-sayilar|ispat|logaritm/',
            'blurb' => 'Sayıları okuma ve yazma, basamak ve bölük, basamak değeri, sayıları karşılaştırma, sıralama ve yuvarlama, ritmik sayma, büyük sayılar ve doğal sayılarla problemler.'),
        'toplama-ve-cikarma' => array('name' => 'Toplama ve Çıkarma',
            'in' => '/toplama|cikarma|artma-ve-azalma|butun-ve-parca/', 'out' => '/veri|kesir|rasyonel/',
            'blurb' => 'Eldeli toplama, onluk bozarak çıkarma, zihinden işlem, tahmin ve sonucu kontrol etme.'),
        'carpma-ve-bolme' => array('name' => 'Çarpma ve Bölme',
            'in' => '/carpma|bolme|dort-islem|islem-onceligi|paylastirma/', 'out' => '/kesir|ondalik|bolunebilme|bolenler|rasyonel|fonksiyon|polinom/',
            'blurb' => 'Çarpım tablosu, çok basamaklı çarpma ve bölme, kalanlı bölme, zihinden işlem ve kısa yollar, işlem önceliği ve dört işlem problemleri.'),
        'carpanlar-ve-bolunebilme' => array('name' => 'Çarpanlar, Katlar ve Bölünebilme',
            'in' => '/asal|bolunebilme|carpanlar-ve-katlar|ortak-bolenler|ebob/', 'out' => '/^$/',
            'blurb' => 'Çarpanlar ve katlar, 2, 3, 4, 5, 6, 9 ve 10 ile bölünebilme, asal sayılar ve asal çarpanlar, ortak bölenler ve ortak katlar.'),
        'rasyonel-sayilar' => array('name' => 'Tam Sayılar ve Rasyonel Sayılar',
            'in' => '/rasyonel|tam-sayilar/', 'out' => '/fonksiyon|polinom/',
            'blurb' => 'Tam sayılar ve mutlak değer, rasyonel sayılar ve sayı doğrusu, sonlu ve devirli ondalık gösterim, karşılaştırma ve sıralama, rasyonel sayılarla dört işlem ve problemler.'),
        'kesirler' => array('name' => 'Kesirler, Ondalık Gösterim ve Yüzde',
            'in' => '/kesir|kesri|ondalik|yuzde|gosterimleri|yarim-ve-ceyrek/', 'out' => '/rasyonel/',
            'blurb' => 'Birim, basit, bileşik ve tam sayılı kesirler, denk kesirler, kesirlerle işlemler, ondalık gösterim, yüzdeler ve farklı gösterimleri karşılaştırma.'),
        'oruntuler-ve-esitlik' => array('name' => 'Örüntüler, Eşitlik ve Cebir',
            'in' => '/oruntu|esitlik|cebir|algoritma|algoritmik|islem-ozellikleri/', 'out' => '/dogrusal/',
            'blurb' => 'Sayı ve şekil örüntülerinin kuralı, eşitlik ve işlem özellikleri, algoritmalar, cebirsel ifadeler ve örüntülerin cebirle gösterimi.'),
        'oran-ve-oranti' => array('name' => 'Oran ve Orantı',
            'in' => '/(^|-)oran(-|$)|oranti/', 'out' => '/^$/',
            'blurb' => 'Birimli ve birimsiz oran, denk oranlar ve birim oran, orantılı çokluklar ve orantı sabiti, doğru orantı problemleri ve verilen oranda paylaştırma.'),
        'denklemler-ve-esitsizlikler' => array('name' => 'Denklemler ve Eşitsizlikler',
            'in' => '/denklem|esitsizlik/', 'out' => '/ucgen-esitsizligi|ustel|logaritm|trigonometri|polinom/',
            'blurb' => 'Birinci dereceden bir bilinmeyenli denklemler ve eşitsizlikler, çözüm kümesini sayı doğrusunda gösterme, yaş, ardışık sayı ve fiyat problemleri.'),
        'uslu-ve-karekoklu-ifadeler' => array('name' => 'Üslü ve Kareköklü İfadeler',
            'in' => '/uslu|bilimsel-gosterim|karekok|koklu/', 'out' => '/fonksiyon/',
            'blurb' => 'Üslü ifadeler ve üslü ifadelerle işlemler, 10’un kuvvetleri ve bilimsel gösterim, tam kare sayılar, kareköklü ifadeler ve sadeleştirme.'),
        'dogrusal-fonksiyonlar' => array('name' => 'Doğrusal Fonksiyonlar',
            'in' => '/dik-koordinat|dogrusal|egim|mutlak-deger-fonksiyonu/', 'out' => '/denklem/',
            'blurb' => 'Dik koordinat sistemi, doğrusal ilişkiler ve fonksiyonlar, tablo, denklem ve grafik, eğim, iki doğrunun kesişmesi ve doğrusal fonksiyon problemleri.'),
        'olcme' => array('name' => 'Ölçme',
            'in' => '/olcme|olcu|saat|paralar|uzunlug|cevre|kutle|alan|cember-uzunlugu|hacim|hacmi/', 'out' => '/(^|-)aci|veri|kalan/',
            'blurb' => 'Uzunluk, kütle, sıvı ve zaman ölçme, birim dönüşümleri, paralarımız, çevre uzunluğu, alan ve alan ölçü birimleri, çember uzunluğu.'),
        'geometri' => array('name' => 'Geometri',
            'in' => '/geometrik|simetri|sekil|cisim|aci|ucgen|dortgen|cokgen|paralel|dogrularin|kup|yansima|eslik|benzerlik|pisagor|oteleme|konum|cemberin|cemberde|cember-ve-daire|prizma-ve-silindir|piramit-koni/', 'out' => '/alani|olasilik|cevre|hacim|hacmi|trigonometri|diziler|turev/',
            'blurb' => 'Geometrik cisimler ve açınımları, üçgen ve dörtgenler, çokgenler, açılar ve açı ölçme, paralel doğrular, çember, simetri.'),
        'veri' => array('name' => 'Veri',
            'in' => '/veri|grafik|tablo/', 'out' => '/dogrusal|trigonometri/',
            'blurb' => 'Veri toplama, çetele ve sıklık tablosu, sütun, nokta ve daire grafiği, aritmetik ortalama, medyan, tepe değer ve dal-yaprak gösterimi.'),
        'olasilik' => array('name' => 'Olasılık',
            'in' => '/olasilik|imkansiz|olaylar|sayma-stratejileri|bayes/', 'out' => '/^$/',
            'blurb' => 'İmkânsız, olabilir ve kesin olaylar, deneysel ve teorik olasılık, sayma stratejileri, permütasyon ve kombinasyon, koşullu olasılık ve Bayes teoremi.'),
        'fonksiyonlar' => array('name' => 'Fonksiyonlar',
            'in' => '/fonksiyon/', 'out' => '/dogrusal|mutlak-deger|trigonometri|ustel|logaritm|diziler/',
            'blurb' => 'Fonksiyon olma şartları, tanım ve görüntü kümesi, karesel, karekök ve rasyonel fonksiyonlar, ters fonksiyon ve fonksiyonlarla modelleme.'),
        'diziler-ve-polinomlar' => array('name' => 'Diziler ve Polinomlar',
            'in' => '/diziler|polinom/', 'out' => '/^$/',
            'blurb' => 'Aritmetik ve geometrik diziler, genel terim ve indirgeme, dizilerin toplamı, polinomlar, polinom bölmesi ve kalan teoremi, polinom ve rasyonel denklemler.'),
        'limit-ve-turev' => array('name' => 'Limit ve Türev',
            'in' => '/limit|sureklilik|turev/', 'out' => '/^$/',
            'blurb' => 'Limit, soldan ve sağdan limit, 0/0 belirsizliği, süreklilik, türevin tanımı, türev kuralları, teğet doğrusu, artanlık, ekstremum ve optimizasyon.'),
        'ustel-ve-logaritmik-fonksiyonlar' => array('name' => 'Üstel ve Logaritmik Fonksiyonlar',
            'in' => '/ustel|logaritm/', 'out' => '/^$/',
            'blurb' => 'Üstel fonksiyonlar, büyüme ve azalma, logaritma ve özellikleri, logaritmik fonksiyonlar, üstel ve logaritmik denklemler ve eşitsizlikler.'),
        'trigonometri' => array('name' => 'Trigonometri',
            'in' => '/trigonometri|sinus-ve-kosinus/', 'out' => '/^$/',
            'blurb' => 'Dik üçgende sinüs, kosinüs, tanjant ve kotanjant, özel açılar, özdeşlikler, sinüs ve kosinüs teoremleri, birim çember, trigonometrik fonksiyonlar, grafikler ve denklemler.'),
    );
}

/* Indonesia (id): Kurikulum Merdeka, CP 2025. Slugs are Indonesian */
function topic_defs_id() {
    return array(
        'bilangan-cacah' => array('name' => 'Bilangan Cacah dan Nilai Tempat',
            'in' => '/^bilangan|membilang|urutan-bilangan|membandingkan-banyak|membandingkan-dan-mengurutkan-bilangan|menyusun-dan-menguraikan-bilangan|nilai-tempat|pembulatan|puluhan-dan-satuan/', 'out' => '/^bilangan-(bulat|rasional|berpangkat|kompleks)/',
            'blurb' => 'Membaca dan menulis bilangan, nilai tempat ribuan, ratusan, puluhan, dan satuan, membandingkan dan mengurutkan bilangan, serta menyusun dan menguraikan bilangan.'),
        'penjumlahan-dan-pengurangan' => array('name' => 'Penjumlahan dan Pengurangan',
            'in' => '/penjumlahan|pengurangan|menambah|mengurangi/', 'out' => '/pecahan|desimal/',
            'blurb' => 'Penjumlahan dan pengurangan bersusun dengan menyimpan dan meminjam, berhitung cepat, dan memeriksa jawaban.'),
        'perkalian-dan-pembagian' => array('name' => 'Perkalian dan Pembagian',
            'in' => '/perkalian|pembagian|membagi|faktor|kelipatan|kpk|fpb|operasi-hitung-campuran/', 'out' => '/pecahan|desimal|faktorisasi/',
            'blurb' => 'Perkalian dan pembagian sampai 100, hubungan perkalian dan pembagian, serta faktor dan kelipatan suatu bilangan.'),
        'pecahan-desimal-dan-persen' => array('name' => 'Pecahan, Desimal, dan Persen',
            'in' => '/pecahan|desimal|persen|setengah|aritmetika-sosial|bunga-majemuk/', 'out' => '/^$/',
            'blurb' => 'Pecahan berpembilang satu, pecahan berpenyebut sama, pecahan senilai, desimal persepuluhan dan perseratusan, serta hubungannya dengan persen.'),
        'soal-cerita' => array('name' => 'Soal Cerita',
            'in' => '/soal-cerita|(^|-)uang(-|$)/', 'out' => '/^$/',
            'blurb' => 'Masalah sehari-hari dengan uang, belanja, dan benda di sekitar kita yang diselesaikan dengan empat operasi hitung.'),
        'aljabar-dan-pola' => array('name' => 'Aljabar dan Pola',
            'in' => '/pola|kalimat-matematika|perbandingan|rasio|persamaan|kesamaan|lompat-hitung|bentuk-aljabar|barisan|polinomial|matriks/', 'out' => '/linear|kuadrat|garis-lurus|rasional|trigonometri|lingkaran/',
            'blurb' => 'Mencari nilai yang belum diketahui dalam kalimat matematika, serta mengenali dan melanjutkan pola gambar dan pola bilangan.'),
        'pengukuran' => array('name' => 'Pengukuran',
            'in' => '/pengukuran|membandingkan-ukuran|panjang|berat|luas|volume|waktu|keliling|mengukur|prisma|tabung/', 'out' => '/^bangun-datar$|^menyusun|^bangun-ruang|sudut|segi-empat|aturan-sinus|integral/',
            'blurb' => 'Mengukur panjang dan berat dengan satuan baku, hubungan cm dan m serta g dan kg, luas dengan persegi satuan, dan volume dengan kubus satuan.'),
        'geometri' => array('name' => 'Geometri',
            'in' => '/bangun|mengenal-bentuk|sudut|garis|simetri|kubus|balok|peta|arah-mata-angin|posisi|segitiga|sebangun|kongruen|lingkaran|transformasi|dilatasi|pythagoras|vektor|dimensi-tiga/', 'out' => '/(?<!sudut-)keliling|^luas-|garis-lurus|komposisi-fungsi|aturan-sinus/',
            'blurb' => 'Ciri-ciri segitiga, segiempat, dan segi banyak, sisi dan sudut, serta menyusun dan menguraikan bangun datar.'),
        'data-dan-peluang' => array('name' => 'Data dan Peluang',
            'in' => '/piktogram|diagram|(^|-)data(-|$)|peluang|kemungkinan|statistika|korelasi|simpangan|pencacahan|permutasi/', 'out' => '/datar/',
            'blurb' => 'Membaca, menyajikan, dan membandingkan data dalam tabel, piktogram, dan diagram batang.'),
        'bilangan-bulat-dan-rasional' => array('name' => 'Bilangan Bulat dan Rasional',
            'in' => '/^(operasi-)?bilangan-(bulat|rasional)$/', 'out' => '/^$/',
            'blurb' => 'Bilangan negatif pada garis bilangan, membandingkan dan mengurutkan, serta operasi hitung bilangan bulat, pecahan, dan desimal bertanda.'),
        'pangkat-dan-akar' => array('name' => 'Bilangan Berpangkat dan Bentuk Akar',
            'in' => '/berpangkat|notasi-ilmiah|bentuk-akar|^eksponen$|^logaritma$/', 'out' => '/^$/',
            'blurb' => 'Sifat-sifat perpangkatan, pangkat nol, negatif, dan pecahan, notasi ilmiah, bentuk akar, serta logaritma dan sifat-sifatnya.'),
        'persamaan-dan-fungsi' => array('name' => 'Persamaan, Pertidaksamaan, dan Fungsi',
            'in' => '/linear|persamaan-kuadrat|fungsi|garis-lurus/', 'out' => '/regresi|trigonometri|^limit|^turunan/',
            'blurb' => 'Persamaan dan pertidaksamaan linear, SPLDV, relasi dan fungsi, gradien dan persamaan garis lurus, serta persamaan dan fungsi kuadrat.'),
        'diziler-ve-polinomlar' => array('name' => 'Diziler ve Polinomlar',
            'in' => '/diziler|polinom/', 'out' => '/^$/',
            'blurb' => 'Aritmetik ve geometrik diziler, genel terim ve indirgeme, dizilerin toplamı, polinomlar, polinom bölmesi ve kalan teoremi, polinom ve rasyonel denklemler.'),
        'limit-ve-turev' => array('name' => 'Limit ve Türev',
            'in' => '/limit|sureklilik|turev/', 'out' => '/^$/',
            'blurb' => 'Limit, soldan ve sağdan limit, 0/0 belirsizliği, süreklilik, türevin tanımı, türev kuralları, teğet doğrusu, artanlık, ekstremum ve optimizasyon.'),
        'ustel-ve-logaritmik-fonksiyonlar' => array('name' => 'Üstel ve Logaritmik Fonksiyonlar',
            'in' => '/ustel|logaritm/', 'out' => '/^$/',
            'blurb' => 'Üstel fonksiyonlar, büyüme ve azalma, logaritma ve özellikleri, logaritmik fonksiyonlar, üstel ve logaritmik denklemler ve eşitsizlikler.'),
        'trigonometri' => array('name' => 'Trigonometri',
            'in' => '/trigonometri|aturan-sinus/', 'out' => '/^$/',
            'blurb' => 'Perbandingan sinus, kosinus, dan tangen, sudut istimewa dan sudut berelasi, aturan sinus dan kosinus, serta grafik dan persamaan fungsi trigonometri.'),
        'kalkulus' => array('name' => 'Limit, Turunan, dan Integral',
            'in' => '/^limit|turunan|integral/', 'out' => '/^$/',
            'blurb' => 'Limit fungsi aljabar, turunan dan penggunaannya untuk garis singgung, titik stasioner, dan optimasi, serta integral tak tentu, integral tentu, dan luas daerah.'),
    );
}

function topic_defs_se() {
    return array(
        'tal' => array('name' => 'Tal och positionssystemet',
            'in' => '/tal-till|rakna-till|jamfora|ordna|overslag|avrund|positions|negativa-tal|stora-tal|talkamrat|talraden|tiotal-och|udda/', 'out' => '/talfoljd|brak|decimal/',
            'blurb' => 'Hundratal, tiotal och ental, att läsa, skriva, jämföra och ordna tal, tallinjen, avrundning, överslagsräkning och rimlighet.'),
        'addition-och-subtraktion' => array('name' => 'Addition och subtraktion',
            'in' => '/addition|subtraktion|huvudrakning|lagga-till|ta-bort/', 'out' => '/brak|decimal/',
            'blurb' => 'Tiokamrater och hundrakamrater, huvudräkning, uppställning med minnessiffra och växling, kontroll med det motsatta räknesättet och textuppgifter.'),
        'multiplikation-och-division' => array('name' => 'Multiplikation och division',
            'in' => '/multiplikation|division|dubbelt|prioritering|delning/', 'out' => '/brak|decimal|normalfordelning/',
            'blurb' => 'Lika stora grupper, multiplikationstabellerna, division som delning och innehåll, division med rest, dubbelt och hälften och textuppgifter.'),
        'brak-decimaltal-och-procent' => array('name' => 'Bråk, decimaltal och procent',
            'in' => '/brak|decimal|procent|ranta|exponentiell|halvor|fjardedel|forandringsfaktor/', 'out' => '/^$/',
            'blurb' => 'Bråk och decimaltal, procent och förändringsfaktor, moms, ränta och lån och exponentiell förändring.'),
        'algebra' => array('name' => 'Algebra och mönster',
            'in' => '/(^|-)likhet|monster|talfoljd|ekvation|uttryck|programmering|instruktioner|parenteser|formler|olikheter|kvadrering|faktorisering|(^|-)polynom|komplexa/', 'out' => '/rata-linjen|differential|trigonometri|rekursiva/',
            'blurb' => 'Likhetstecknets betydelse, saknade tal, mönster och talföljder, uttryck med variabler, parenteser, formler, ekvationer, olikheter och ekvationssystem.'),
        'matning' => array('name' => 'Mätning, tid och pengar',
            'in' => '/langd|massa|volym|klockan|(^|-)tid(-|$)|pengar|omkrets|area|enheter|prisma|pyramid/', 'out' => '/kroppar|integral/',
            'blurb' => 'Längd, massa och volym med vanliga enheter, klockan och pengar, omkrets och area, volym och begränsningsarea av prisma, cylinder, pyramid, kon och klot.'),
        'geometri' => array('name' => 'Geometri',
            'in' => '/geometrisk|symmetri|lagesord|vinkl|kroppar|figurer|cirkel|pythagoras|likformighet|(^|-)former(-|$)/', 'out' => '/enhetscirkeln/',
            'blurb' => 'Trianglar, fyrhörningar och cirklar, vinklar och polygoner, kroppar, symmetri, likformighet, Pythagoras sats och cirkelsektorer.'),
        'statistik-och-sannolikhet' => array('name' => 'Statistik och sannolikhet',
            'in' => '/tabell|diagram|slump|sannolikhet|statistik|lagesmatt|spridningsmatt|medelvarde|kombinatorik|sortera|standardavvikelse|normalfordelning|regression/', 'out' => '/tabellerna/',
            'blurb' => 'Streckräkning, tabeller och stapel-, linje- och cirkeldiagram, medelvärde, typvärde och median, slump och sannolikhet och kombinatorik.'),
        'samband-och-forandring' => array('name' => 'Proportionalitet, funktioner och grafer',
            'in' => '/proportionalitet|skala|koordinat|funktion|grafer|rata-linjen/', 'out' => '/primitiva|asymptot|natverk|trigonometri/',
            'blurb' => 'Proportionella samband, jämförpris och fart, skala, koordinatsystem, funktioner, linjära funktioner och räta linjens ekvation och att tolka grafer.'),
        'potenser-och-reella-tal' => array('name' => 'Potenser, primtal och reella tal',
            'in' => '/potens|reella|kvadratrot|delbarhet|primtal|logaritm|(^|-)rotter/', 'out' => '/potensekvation/',
            'blurb' => 'Delbarhet och primtal, potenser och kvadratrötter, potenslagar, grundpotensform och prefix samt rationella och irrationella tal.'),
        'trigonometri' => array('name' => 'Trigonometri och vektorer',
            'in' => '/trigonometri|triangelsatser|enhetscirkeln|vektorer/', 'out' => '/^$/',
            'blurb' => 'Sinus, cosinus och tangens, sinus-, cosinus- och areasatsen, enhetscirkeln och radianer, trigonometriska formler, ekvationer och grafer samt vektorer.'),
        'derivata-och-integraler' => array('name' => 'Derivata och integraler',
            'in' => '/gransvarden|derivat|deriver|tangenter|extrempunkt|optimering|primitiva|integral|kedjeregeln|kvotregeln|talet-e|differentialekv|asymptoter/', 'out' => '/^$/',
            'blurb' => 'Gränsvärden, derivatans definition och deriveringsregler, tangenter, extrempunkter och optimering, primitiva funktioner, integraler, rotationsvolymer och differentialekvationer.'),
        'diskret-matematik' => array('name' => 'Diskret matematik, logik och bevis',
            'in' => '/mangdlara|talteori|talbaser|bevis|logik|natverk|rekursiva/', 'out' => '/^$/',
            'blurb' => 'Logik och bevismetoder, induktion, mängdlära, talteori och kongruensräkning, talbaser, rekursiva talföljder och grafteori.'),
        'problemlosning' => array('name' => 'Problemlösning',
            'in' => '/problemlosning/', 'out' => '/^$/',
            'blurb' => 'Textuppgifter och problem i flera steg, att räkna baklänges, pröva systematiskt, hitta mönster och bedöma om svaret är rimligt.'),
    );
}

/* 中国 / 科学：单元 slug をそのまま列挙（他の国の理科のトピックとは別） */
function topic_defs_science_cn() {
    return array(
        'matter' => array('name' => '物质的性质与变化', 'in' => '/^(water|air|objects-around-us|materials|comparing-and-measuring|changes-of-matter|changes-of-state|mass-and-density|molecular-kinetic-theory-and-gases|into-the-world-of-chemistry|air-and-oxygen|atoms-molecules-and-elements|water-and-chemical-formulas|chemical-equations|carbon-and-its-oxides|combustion-and-fuels|metals-and-metal-materials|solutions|acids-and-bases|salts-and-fertilizers|chemistry-and-life|classification-and-ionic-reactions|redox-reactions|sodium-and-chlorine|amount-of-substance|iron-and-metal-materials|periodic-law-and-chemical-bonds|sulfur-nitrogen-and-silicon|reaction-energy-and-rate|organic-compounds|thermochemistry|reaction-rate-and-chemical-equilibrium|ionic-equilibria-in-solution|electrochemistry|atomic-structure-and-properties|molecular-structure-and-properties|crystal-structure-and-properties|organic-compounds-and-hydrocarbons|hydrocarbon-derivatives|biomolecules-and-polymers)$/', 'out' => '/^$/',
            'blurb' => '水的三态、空气的性质、常见的材料、溶解和物质的变化，以及初中和高中化学：物质的组成、化学反应、溶液、酸碱盐、元素周期律和有机化学。'),
        'forces-and-motion' => array('name' => '运动和力', 'in' => '/^(motion-of-objects|motion-and-force|magnets|mechanical-motion|force|motion-and-force-8|pressure|buoyancy|simple-machines|describing-motion|uniformly-accelerated-motion|forces-and-equilibrium|force-and-motion-relationships|projectile-and-circular-motion|universal-gravitation-and-spaceflight|momentum-and-its-conservation|electrostatic-field|magnetic-forces-on-currents-and-charges)$/', 'out' => '/^$/',
            'blurb' => '物体的运动和快慢、力和压强、浮力和简单机械，以及高中的运动学、牛顿运动定律、圆周运动、万有引力、动量和电磁力。'),
        'energy' => array('name' => '声、光、热、电和能量', 'in' => '/^(sound|light|heat|electric-circuits|energy|sound-phenomena|light-phenomena|lenses-and-their-applications|work-and-mechanical-energy|internal-energy|heat-engines|current-and-circuits|voltage-and-resistance|ohms-law|electric-power|household-electricity|electricity-and-magnetism|information-and-energy|work-energy-and-mechanical-energy|circuits-and-electrical-energy|mechanical-vibrations-and-waves|electromagnetic-induction-and-alternating-current|laws-of-thermodynamics|quantum-and-atomic-structure|atomic-nucleus)$/', 'out' => '/^$/',
            'blurb' => '声、光、热和电，功和机械能，电路和电功率，电磁感应、振动和波、热力学定律、原子和原子核。'),
        'living-things-and-ecosystems' => array('name' => '生命世界', 'in' => '/^(plants|animals|ourselves|life-cycle-of-animals|breathing-and-digestion|growth-of-plants|healthy-living|living-things-and-environment|the-tiny-world|biodiversity|living-things-and-the-biosphere|the-cell|levels-of-organization|green-plants|photosynthesis-and-respiration|human-reproduction-and-development|nutrition-and-digestion|breathing-and-circulation|excretion-and-regulation|major-groups-of-animals|animal-movement-and-behavior|bacteria-fungi-and-viruses|classification-and-biodiversity|reproduction-and-development|heredity-and-variation|evolution-of-life|infectious-disease-and-health|molecules-of-the-cell|cell-structure|transport-across-membranes|enzymes-and-atp|cellular-respiration-and-photosynthesis|cell-cycle-and-differentiation|mendelian-inheritance|meiosis-and-sex-linked-inheritance|dna-structure-and-replication|gene-expression|mutation-and-breeding|evolution-and-speciation|homeostasis-and-nervous-regulation|hormonal-regulation|immune-regulation|plant-life-regulation|populations|communities|ecosystems|humans-and-the-environment|fermentation-engineering|cell-engineering|genetic-engineering)$/', 'out' => '/^$/',
            'blurb' => '植物和动物、人体与健康、细胞、遗传与进化、稳态与调节、种群和生态系统，以及生物技术与工程。'),
        'earth-and-space' => array('name' => '地球与宇宙', 'in' => '/^(sun-earth-and-moon|motion-of-the-earth|the-universe|the-earth-and-maps|earth-in-the-universe|earth-motions)$/', 'out' => '/^$/',
            'blurb' => '太阳、地球和月球，地球仪和地图，地球的自转和公转，昼夜、四季、时差和太阳系。'),
        'earths-systems' => array('name' => '地球系统与环境', 'in' => '/^(our-earth-home|weather|rocks-and-soil|changes-of-earths-surface|environment-and-us|land-and-ocean|weather-and-climate|population-and-settlements|asia-and-world-regions|territory-population-and-ethnic-groups|terrain-and-climate|rivers-and-lakes|natural-resources|transport-agriculture-and-industry|four-geographic-regions|atmosphere-on-earth|water-on-earth|landforms|vegetation-and-soil|natural-disasters|population-distribution-and-migration|urbanization-and-urban-structure|industrial-and-agricultural-location|transport-and-regional-development|human-environment-and-sustainability|plate-tectonics-and-landforms|weather-systems|atmospheric-circulation-and-climate|ocean-currents|integrity-and-differentiation|regions-and-regional-development|interregional-connections|resources-and-national-security|environment-and-national-security)$/', 'out' => '/^$/',
            'blurb' => '天气和气候、岩石和地貌、水和海洋、自然灾害，以及人口、城市、产业、区域发展和资源环境安全。'),
        'engineering-design' => array('name' => '技术与工程', 'in' => '/^(measuring-time|ship-research|tools-and-technology|little-engineers)$/', 'out' => '/^$/',
            'blurb' => '计时工具、船的设计、简单机械，以及明确问题、设计、制作、测试和改进的工程过程。'),
    );
}

/* 台灣の自然科學：単元の slug は中国の理科と同じなので、cn の正規表現に台灣の名前と説明を付ける */
function topic_defs_science_tw() {
    $d = topic_defs_science_cn();
    $t = array(
        'matter' => array('物質的性質與變化', '水的三態、空氣、常見的材料、溶解和物質的變化，以及國中和高中化學：物質的組成、化學反應、溶液、酸鹼鹽、週期表和有機化學。'),
        'forces-and-motion' => array('運動和力', '物體的運動和快慢、力和壓力、浮力和簡單機械，以及高中的運動學、牛頓運動定律、圓周運動、萬有引力、動量和電磁力。'),
        'energy' => array('聲、光、熱、電和能量', '聲、光、熱和電，功和力學能，電路和電功率，電磁感應、振動和波、熱力學、原子和原子核。'),
        'living-things-and-ecosystems' => array('生命世界', '植物和動物、人體與健康、細胞、遺傳與演化、恆定性與調節、族群和生態系，以及生物技術。'),
        'earth-and-space' => array('地球與太空', '太陽、地球和月球，地球的自轉和公轉，晝夜、四季、時差、太陽系和宇宙。'),
        'earths-systems' => array('地球系統與環境', '天氣和氣候、颱風和鋒面、岩石和地形、板塊、水和海洋、天然災害，以及保護環境。'),
        'engineering-design' => array('科技與工程', '計時工具、船的設計、簡單機械，以及發現問題、設計、製作、測試和改良的工程設計。'),
    );
    foreach ($t as $k => $v) { $d[$k]['name'] = $v[0]; $d[$k]['blurb'] = $v[1]; }
    return $d;
}

/* Science (US NGSS first). Slugs are English; the same topics can serve other English-speaking countries later */
function topic_defs_science($country = null) {
    return array(
        'matter' => array('name' => 'Matter and Its Properties', 'in' => '/^sorting-objects$|^sorting-objects-and-parts-of-a-whole$|^density$|^elements-compounds-and-the-properties-of-water$|^electron-configurations-and-lewis-structures$|^naming-compounds-and-writing-formulas$|^percent-composition-and-empirical-formulas$|^gas-laws$|^chemists-and-their-impact$|^household-and-personal-care-products$|^the-physics-of-fluids$|^chemical-bonds-and-properties$|^chemical-nomenclature$|^percentage-composition-and-formulas$|^quantum-theory-and-electronic-structure$|^properties-of-compounds-and-chemical-formulas$|^ideal-gases-and-thermal-properties$|^the-chemical-industry-fertilisers$|^ionic-and-covalent-compounds$|^elements-and-compounds$|^gases-and-atmospheric-chemistry$|^solids-and-liquids$|^fluids-density-and-buoyancy$|^fluid-pressure-and-technology$|^chemical-synthesis-and-analysis$|^oxidation-and-reduction$|^electrochemical-cells$|^the-standard-model$|^ionising-radiation-and-nuclear-reactions$|matter|reversible|changes-of-state|solids-liquids|particle|material|mixture|solution|chemical-change|physical-change|conservation-of-mass|states-of|atom|molecule|reaction|small-pieces|heating-and-cooling|equation|bonding|equilibrium|nuclear|periodic|stoichiometry|the-mole|isotope|intermolecular|materials|acids-and|metals-and|extraction|quantitative|chemical-analysis|organic|kinetics|acids-bases|transition-metals|carbon-and-its|separation|acidic-basic|physical-and-chemical|world-of-things|making-things|things-are-made|basic-concepts-of-chemistry|classification-of-elements|^redox-reactions$|^hydrocarbons$|chemical-thermodynamics|^kinetic-theory$|properties-of-solids|properties-of-fluids|haloalkanes|^alcohols-phenols|aldehydes-ketones|^amines$|coordination-compounds|d-and-f-block|electrochemistry|^nuclei$|semiconductor|^radioactivity$|experimental-chemistry|chemical-calculations|acid-base-chemistry|qualitative-analysis|redox-chemistry|chemical-energetics/', 'out' => '/^periodic-motion$|^optical-phenomena-and-properties-of-materials$|^static-equilibrium-and-torque$|^climate-change-impacts-and-solutions$|cycl|food|light-and|radiation|duality|nuclear-fusion|earth-materials|biological-molecules|mechanics-and-materials|anatomy|system-of-particles|^biomolecules$/',
            'blurb' => 'What matter is made of, how to identify materials by their properties, mixtures and solutions, physical and chemical changes, and why mass is conserved.'),
        'forces-and-motion' => array('name' => 'Forces and Motion', 'in' => '/^speed-velocity-and-distance-time-graphs$|^vectors-and-scalars$|^physics-in-daily-life$|^simple-and-compound-machines$|^the-physics-of-fluids$|^measurement-and-kinematics$|^moving-objects$|^distance-displacement-and-velocity$|^electrostatics$|^electrostatics-coulombs-law-and-electric-fields$|^vectors-in-two-dimensions$|^simple-machines-and-power$|^static-equilibrium-and-torque$|^simple-machines$|^forces-of-flight$|^flight-in-nature-and-technology$|^systems-and-mechanical-advantage$|^fluid-pressure-and-technology$|^special-relativity$|force|motion|gravity|magnet|push|pull|newton|speed-and-direction|momentum|impulse|resistance|friction|lever|^pressure$|moments|mechanics|gravitational|^gravitation$|^how-things-work$|rotational-motion|objects-move|properties-of-solids|properties-of-fluids|^oscillations$|electric-charges|^kinematics$|^dynamics$|turning-effect/', 'out' => '/^seasons-and-earths-motions$|^electric-circuits-and-internal-resistance$|^electric-cells-resistance-and-circuits$|intermolecular|radiation|electromagnetic-spectrum|locomotion|electromagnetic-waves/',
            'blurb' => 'Pushes and pulls, balanced and unbalanced forces, gravity, magnets and how forces change the way objects move.'),
        'energy' => array('name' => 'Energy', 'in' => '/^work-and-power$|^electrodynamics$|^systems-and-mechanical-advantage$|^ionising-radiation-and-nuclear-reactions$|energy|light|sound|heat|electric|wave|circuit|collision|information|signal|shade|voltage|conductors-and-insulators|pitch|thermal|capacitor|^temperature-and|^thermodynamics$|chemical-thermodynamics|^kinetic-theory$|alternating-current|electrostatic-potential|^nuclei$|semiconductor|^radioactivity$|electromagnetic-induction|chemical-energetics/', 'out' => '/^gathering-scientific-information$|^earthquakes-and-seismic-waves$|^light-and-reflection$|^the-wave-nature-of-light$|flight|light-reflection|waves-sound-and-light|heating-and-cooling|daylight|momentum|impulse|coulomb|genetic-information/',
            'blurb' => 'Forms of energy and how it moves: light, sound, heat and electricity, energy in food, and energy from the sun.'),
        'waves-and-light' => array('name' => 'Waves, Light and Information', 'in' => '/^polarization-and-quantum-applications$|^simple-harmonic-motion$|^periodic-motion$|^geometrical-optics$|^doppler-effect$|^optical-phenomena-and-properties-of-materials$|^refraction-and-lenses$|^revolutions-in-modern-physics$|^quantum-theory$|wave|light|information|signal|sound-and-vibration|radiation|how-we-see|reflection|pitch|sounds-are-made|^shadows$|^sound$|human-eye|^oscillations$|ray-optics|electromagnetic-spectrum/', 'out' => '/^gathering-scientific-information$|^earthquakes-and-seismic-waves$|flight|^ionising-radiation-and-nuclear-reactions$|sunlight|daylight|genetic-information/',
            'blurb' => 'Amplitude and wavelength, how light reflects into our eyes so we can see, and how patterns and codes send information.'),
        'living-things-and-ecosystems' => array('name' => 'Living Things and Ecosystems', 'in' => '/^patterns-in-life-diversity-and-classification$|^reproduction-how-life-continues$|^producers-and-consumers$|^migration-hibernation-and-dormancy$|^prokaryotes-eukaryotes-and-viruses$|^ecological-relationships-and-the-nitrogen-cycle$|^unifying-themes-of-life-science$|^transport-mechanisms$|^vertebrates-and-invertebrates$|^levels-of-biological-organization$|^organ-systems-working-together$|^the-chemistry-of-life$|^transport-systems-in-mammals$|^gaseous-exchange$|^meiosis$|^interactions-in-the-environment$|^health-disease-and-immunity$|^biomes$|^sensing-and-responding$|^tissues-organs-and-systems$|^biochemistry$|^metabolic-processes$|^infectious-disease-and-immunity$|plant|animal|food-web|food-chain|ecosystem|decomposer|life-cycle|habitat|trait|inherit|cell|organism|body|senses|structure|past-environment|variation|survival|environmental-change|animal-group|photosynth|respiration|population|biodiversity|energy-flow|reproduction|gene|mutation|selection|embryo|fossil-record|pollinat|offspring|living-things|dna|evolution|behavior|homeostasis|levels-of-organization|punnett|heredity|carbon-cycle|macromolecule|classif|circulatory|diet-|nutrient|^fossils$|micro-organism|growing-up|changing-environments|teeth|digestive|nutrition|skeleton|fossils-are|living-dead|seeds-and-bulbs|staying-healthy|carnivore|evergreen|digestion|gas-exchange|health-and-drugs|infection|enzyme|^ecology$|biological-molecules|exchange-and-transport|life-processes|control-and-coordination|our-environment|unit-of-life|^tissues$|food-resources|living-world|living-creatures|adolescence|^health-the|nature-works|food-we-eat|living-in-harmony|nature-trail|food-for-health|healthy-living|mystery-of-food|our-shared-home|breathing-and-exchange|chemical-coordination|excretory-products|locomotion|^biomolecules$|biotechnology|human-health|microbes-in-human|reproductive-health|adaptation|mans-impact|reproductive-system|movement-of-substances|transport-in-humans|excretion-in-humans|infectious-diseases|nervous-and-endocrine/', 'out' => '/^electron-configurations-and-lewis-structures$|^classifying-matter-by-properties$|^wave-behavior-mirrors-and-lenses$|^natural-climate-change-and-the-carbon-cycle$|^history-and-structure-of-the-earth$|^quantum-theory-and-electronic-structure$|^generation-and-distribution-of-electricity$|^structure-of-the-earth-and-geologic-time$|^classification-of-matter$|^electric-cells-resistance-and-circuits$|^structure-and-properties-of-matter$|^revolutions-in-modern-physics$|^everyday-structures$|^strong-and-stable-structures$|^forces-acting-on-structures$|^electrochemical-cells$|shade|bonding-and-structure|atomic-structure|structure-of-the-atom|molecular-structure|climate-and-energy|structure-of-atom|classification-of-elements|general-wave/',
            'blurb' => 'How plants and animals get what they need to grow, food chains and food webs, decomposers, and how matter and energy move through an ecosystem.'),
        'earth-and-space' => array('name' => 'Earth and Space', 'in' => '/^tides$|^space-exploration-and-extreme-environments$|^space-exploration$|sun|star|moon|shadow|day-and-night|sky|planet|solar-system|constellation|season|big-bang|kepler|orbit|universe|day-length|^space$|gravity-and-space|beyond-earth|time-with-the-skies|rhythms-of-nature/', 'out' => '/food|energy|sunlight|reflection|our-home-earth|light-and-shadows/',
            'blurb' => 'The sun, moon and stars, shadows, day and night, seasonal patterns in the sky, and how distance changes how bright a star looks.'),
        'earths-systems' => array('name' => 'Earth’s Systems and Resources', 'in' => '/^earth-as-a-system$|^how-soil-forms$|^relative-and-radiometric-dating$|^uniqueness-of-the-philippines$|^the-non-living-environment$|^volcanoes$|^continents-and-crustal-features$|^typhoons$|^the-hydrosphere$|^the-lithosphere-and-mining$|^surface-processes$|^gases-and-atmospheric-chemistry$|^soils-and-the-environment$|^biogeochemical-cycles$|^managing-environmental-impacts$|earth|water|weather|climate|rock|erosion|landform|hazard|resource|ocean|plate|tecton|human-impact|geologic|fossils-are|^soils?$|four-seasons|atmosphere|natures-treasures|cyclone|charge-of-waste|different-lands|journey-of-a-river|mans-impact|air-quality|^the-carbon-cycle$|seasonal-changes/', 'out' => '/^elements-compounds-and-the-properties-of-water$|^testing-forces-with-ramps-and-rockets$|earth-and-the-sky|earth-and-space|earth-sun|beyond-earth|food-resources|population|earth-moon|sunlight-warms|nutrients-and-water|resistance|water-moves|our-shared-home/',
            'blurb' => 'The geosphere, hydrosphere, atmosphere and biosphere, where Earth’s water is, weather and climate, and how people protect Earth’s resources.'),
        'engineering-design' => array('name' => 'Engineering Design', 'in' => '/^everyday-structures$|^strong-and-stable-structures$|^form-and-function$|^forces-acting-on-structures$|engineer|design/', 'out' => '/genetic-engineering/',
            'blurb' => 'Define a problem with criteria and constraints, compare possible solutions, and plan fair tests to improve a design.'),
        'working-scientifically' => array('name' => 'Working Scientifically', 'in' => '/^entering-secondary-science$|^scientific-measurement$|^science-in-daily-life$|^scientific-investigation$|^planning-and-recording-investigations$|^gathering-scientific-information$|working-scientifically|world-of-science|scientific-endeavour|physical-quantities/', 'out' => '/^$/',
            'blurb' => 'Fair tests and variables, careful measurement, repeat readings, tables and graphs, predictions and conclusions based on evidence.'),
    );
}

/* Korea science (2022 개정 과학과 교육과정): topics list the unit slugs of kr/science (tools/kr_s*.py の tp) */
function topic_defs_science_kr() {
    return array(
        'matter' => array('name' => '물질', 'in' => '/^(objects-and-materials|changes-of-state-of-water|various-gases|dissolving-and-solutions|separating-mixtures|acids-and-bases|combustion|changes-of-state-of-matter|properties-of-gases|composition-of-matter|characteristic-properties-of-matter|laws-of-chemical-reactions-and-energy|periodic-table-and-elements|chemical-bonding-and-properties|electrical-properties-of-materials|oxidation-and-reduction|acids-bases-and-neutralization|mole-and-chemical-equations|atomic-structure-and-periodicity|chemical-bonds-and-molecular-shape|chemical-equilibrium|acids-bases-and-ph|neutralization-and-redox)$/', 'out' => '/^$/',
            'blurb' => '물체와 물질, 물의 상태 변화, 기체, 용해와 혼합물, 산과 염기, 연소, 그리고 중학교·고등학교의 원소와 원자, 화학 결합, 화학 반응, 몰, 화학 평형과 산화 환원.'),
        'forces-and-motion' => array('name' => '힘과 운동', 'in' => '/^(forces-in-our-lives|using-magnets|motion-of-objects|action-of-forces|motion-and-energy|mechanical-systems|motion-and-newtons-laws|momentum-and-equilibrium)$/', 'out' => '/^$/',
            'blurb' => '힘과 우리 생활, 자석, 물체의 운동과 속력, 중력·마찰력·탄성력, 운동과 에너지, 그리고 고등학교의 역학 시스템, 뉴턴 운동 법칙, 운동량과 힘의 평형.'),
        'energy' => array('name' => '에너지와 전기', 'in' => '/^(heat-and-our-lives|using-electricity|heat|electricity-and-magnetism|energy-conversion-and-power-generation|renewable-energy|energy-and-heat|electric-fields-and-circuits|magnetic-fields-and-induction)$/', 'out' => '/^$/',
            'blurb' => '열의 이동, 전기 회로와 전자석, 비열과 열팽창, 옴의 법칙, 에너지 전환과 발전, 신재생 에너지, 그리고 역학적 에너지와 열역학, 전기장과 자기장.'),
        'waves-and-light' => array('name' => '빛과 파동', 'in' => '/^(properties-of-sound|properties-of-light|light-and-waves|light-and-matter)$/', 'out' => '/^$/',
            'blurb' => '소리의 성질, 빛의 직진·반사·굴절과 렌즈, 빛의 합성과 파동의 성질, 그리고 빛과 물질의 이중성과 에너지 준위.'),
        'living-things-and-ecosystems' => array('name' => '생명', 'in' => '/^(animal-life|plant-life|life-cycles|diverse-living-things|living-things-and-the-environment|human-body-structure-and-function|plant-structure-and-function|organization-and-diversity-of-life|plants-and-energy|animals-and-energy|stimulus-and-response|reproduction-and-heredity|life-systems-and-information-flow|geologic-time-and-biodiversity|ecosystems-and-environment|characteristics-of-life|human-metabolism|neurons-and-the-nervous-system|homeostasis|immunity-and-disease|chromosomes-and-cell-division|human-genetics)$/', 'out' => '/^$/',
            'blurb' => '동물과 식물의 생활, 생물의 한살이, 우리 몸, 생물과 환경, 세포와 생물다양성, 광합성과 소화·순환·호흡·배설, 자극과 반응, 생식과 유전, 그리고 항상성, 면역, 유전과 진화.'),
        'earth-and-space' => array('name' => '지구와 우주', 'in' => '/^(observing-the-night-sky|earths-motions|seasonal-changes|the-solar-system|stars-and-the-universe|origin-of-elements|planets-and-the-solar-system)$/', 'out' => '/^$/',
            'blurb' => '밤하늘과 달, 지구의 자전과 공전, 계절의 변화, 태양계와 별, 우주의 시작과 원소의 생성, 케플러 법칙, 별의 진화와 우주 팽창.'),
        'earths-systems' => array('name' => '지구시스템과 환경', 'in' => '/^(earth-and-the-sea|changes-of-the-land|rock-layers-and-fossils|weather-and-our-lives|changes-of-the-geosphere|hydrosphere-and-ocean-circulation|atmosphere-and-weather|earth-system|global-environmental-change|plate-tectonics|rocks-and-geologic-history|weather-systems|ocean-and-atmosphere-interaction)$/', 'out' => '/^$/',
            'blurb' => '지구와 바다, 땅의 변화, 지층과 화석, 날씨, 지권의 변화, 수권과 해수의 순환, 기권과 날씨, 판 구조론, 기단과 태풍, 엘니뇨와 기후 변화.'),
        'science-and-society' => array('name' => '과학과 사회', 'in' => '/^(infectious-diseases-and-healthy-living|climate-change-and-our-lives|resources-and-energy|science-and-my-career|science-and-sustainable-life|science-technology-and-civilization|disasters-and-safety|basic-quantities-and-measurement|science-and-future-society)$/', 'out' => '/^$/',
            'blurb' => '감염병과 건강한 생활, 기후변화, 자원과 에너지, 과학과 진로, 과학적 탐구, 과학기술과 인류 문명, 재해·재난과 안전, 과학과 미래 사회.'),
    );
}

/* Indonesia science (Kurikulum Merdeka IPAS, IPA, Fisika, Kimia, Biologi): topics list the unit slugs of id/science (tools/id_s*.py の tp) */
function topic_defs_science_id() {
    return array(
        'matter' => array('name' => 'Zat dan Perubahannya', 'in' => '/^(asam-basa-dan-garam|asam-basa-dan-ph|hidrokarbon-dan-minyak-bumi|hukum-dasar-kimia|ikatan-kimia-dan-bentuk-molekul|laju-reaksi|laju-reaksi-dan-kesetimbangan|larutan-penyangga-dan-hidrolisis|massa-jenis|pemisahan-campuran|perubahan-fisika-dan-kimia|perubahan-wujud-zat|polimer-dan-biomolekul|reaksi-kimia|redoks-dan-elektrokimia|senyawa-karbon-dan-gugus-fungsi|sifat-koligatif-larutan|sistem-periodik-unsur|stoikiometri|struktur-atom|termokimia|wujud-zat-dan-model-partikel)$/', 'out' => '/^$/',
            'blurb' => 'Wujud zat, campuran dan pemisahan, perubahan fisika dan kimia, atom dan sistem periodik, ikatan kimia, stoikiometri, asam basa, laju reaksi, redoks, senyawa karbon, dan polimer.'),
        'forces-and-motion' => array('name' => 'Gaya dan Gerak', 'in' => '/^(dinamika-gerak-hukum-newton|fluida-dinamis|fluida-statis|gaya-dan-gaya-gesek|gaya-dan-hukum-newton|gaya-magnet|gerak-lurus|gerak-melingkar|momentum-dan-impuls|pesawat-sederhana|tekanan-gas-dan-penerapannya|tekanan-zat-padat-dan-cair|vektor-dan-gerak-parabola)$/', 'out' => '/^$/',
            'blurb' => 'Gaya gesek dan gaya magnet, gerak lurus, hukum Newton, pesawat sederhana, tekanan, fluida, gerak melingkar, serta momentum dan impuls.'),
        'energy' => array('name' => 'Energi dan Listrik', 'in' => '/^(energi-di-sekitar-kita|energi-tak-terbarukan|energi-terbarukan|fisika-inti-dan-radioaktivitas|kalor-dan-perpindahannya|kemagnetan-dan-induksi|listrik-dinamis|listrik-statis|listrik-statis-dan-kapasitor|medan-magnet-dan-induksi-elektromagnetik|pemuaian|perubahan-bentuk-energi|rangkaian-arus-searah|suhu-dan-termometer|termodinamika|usaha-dan-energi)$/', 'out' => '/^$/',
            'blurb' => 'Bentuk dan perubahan energi, kalor, listrik statis dan dinamis, kemagnetan dan induksi, termodinamika, energi terbarukan, dan fisika inti.'),
        'waves-and-light' => array('name' => 'Gelombang, Bunyi, dan Cahaya', 'in' => '/^(bayangan-dan-warna|bunyi-dan-perambatannya|cahaya-dan-alat-optik|cahaya-dan-sifatnya|fisika-kuantum|gelombang-elektromagnetik|gelombang-mekanik-dan-bunyi|getaran-dan-gelombang|pemantulan-dan-peredaman-bunyi)$/', 'out' => '/^$/',
            'blurb' => 'Getaran dan gelombang, bunyi, sifat cahaya, bayangan dan warna, alat optik, gelombang elektromagnetik, dan fisika kuantum.'),
        'living-things-and-ecosystems' => array('name' => 'Makhluk Hidup dan Ekosistem', 'in' => '/^(bakteri-dan-fungi|bioteknologi|dna-dan-sintesis-protein|ekologi-dan-interaksi|ekosistem|enzim-dan-metabolisme|evolusi|fotosintesis|homeostasis|hubungan-antarmakhluk-hidup|jaringan-hewan|jaringan-tumbuhan|keanekaragaman-hayati|keanekaragaman-hayati-dan-klasifikasi|kesehatan-sistem-gerak|klasifikasi-makhluk-hidup|komponen-biotik-dan-abiotik|kromosom-dna-dan-gen|makanan-dan-nutrisi|masa-pubertas|mengenal-hewan-di-sekitar-kita|metamorfosis|mutasi|pembelahan-sel|pertumbuhan-dan-perkembangan|pewarisan-sifat|pola-pewarisan-sifat|rantai-dan-jaring-makanan|respirasi-seluler-dan-fotosintesis|sel-dan-organel|siklus-hidup-makhluk-hidup|sistem-ekskresi|sistem-gerak-manusia|sistem-imun|sistem-koordinasi|sistem-pencernaan|sistem-peredaran-darah|sistem-pernapasan|sistem-reproduksi-manusia|sistem-saraf|transpor-membran|virus-dan-peranannya)$/', 'out' => '/^$/',
            'blurb' => 'Hewan dan tumbuhan, siklus hidup, ekosistem dan rantai makanan, sistem organ manusia, sel, klasifikasi, pewarisan sifat, bioteknologi, metabolisme, dan evolusi.'),
        'earth-and-space' => array('name' => 'Bumi dan Antariksa', 'in' => '/^(bumi-matahari-dan-bulan|pengaruh-gerak-bumi-dan-bulan|rotasi-dan-revolusi-bumi|sistem-tata-surya)$/', 'out' => '/^$/',
            'blurb' => 'Bumi, Matahari, dan Bulan, rotasi dan revolusi, sistem tata surya, serta pengaruh gerak Bumi dan Bulan.'),
        'earths-systems' => array('name' => 'Sistem Bumi dan Lingkungan', 'in' => '/^(bentang-alam-indonesia|bumi-kita-terancam-bahaya|efek-rumah-kaca-dan-gas-karbon|isu-isu-lingkungan|kimia-hijau|menjadi-pahlawan-lingkungan|musim-dan-iklim-indonesia|perubahan-iklim|siklus-air|tanah-dan-kehidupan)$/', 'out' => '/^$/',
            'blurb' => 'Bentang alam Indonesia, musim dan iklim, efek rumah kaca, tanah, perubahan iklim, kimia hijau, dan isu-isu lingkungan.'),
        'working-scientifically' => array('name' => 'Kerja Ilmiah', 'in' => '/^(angka-penting-dan-ketidakpastian|besaran-satuan-dan-dimensi|hakikat-sains-dan-metode-ilmiah|laboratorium-dan-pengukuran)$/', 'out' => '/^$/',
            'blurb' => 'Metode ilmiah, laboratorium dan pengukuran, besaran dan satuan, angka penting, dan ketidakpastian pengukuran.'),
    );
}

/* Việt Nam science (Chương trình GDPT 2018: Tự nhiên và Xã hội, Khoa học, Khoa học tự nhiên, Vật lí, Hóa học, Sinh học): topics list the unit slugs of vn/science (tools/vn_s*.py の tp) */
function topic_defs_science_vn() {
    return array(
        'matter' => array('name' => 'Chất và sự biến đổi của chất', 'in' => '/^(acid-base-va-thang-ph|bang-tuan-hoan-cac-nguyen-to|bang-tuan-hoan-va-dinh-luat-tuan-hoan|cac-the-cua-chat|can-bang-hoa-hoc-va-ph|carbohydrate|cau-tao-nguyen-tu|dai-cuong-hoa-hoc-huu-co|dan-xuat-halogen-alcohol-phenol|dinh-luat-bao-toan-khoi-luong-va-phuong-trinh-hoa-hoc|dung-dich-va-nong-do|ester-lipid-va-xa-phong|ethylic-alcohol-va-acetic-acid|hoa-tri-va-cong-thuc-hoa-hoc|hon-hop-va-dung-dich|hon-hop-va-tach-chat|hop-chat-carbonyl-va-carboxylic-acid|hop-chat-chua-nitrogen|hydrocarbon|hydrocarbon-va-nhien-lieu|khi-li-tuong|khong-khi|kim-loai-va-day-hoat-dong-hoa-hoc|kim-loai-va-nguyen-to-chuyen-tiep|lien-ket-hoa-hoc|lipid-carbohydrate-protein-va-polymer|mol-va-ti-khoi-chat-khi|nguyen-to-nhom-halogen|nguyen-tu-va-nguyen-to-hoa-hoc|nitrogen-va-sulfur|oxide-muoi-va-phan-bon|oxygen-va-khong-khi|phan-tu-va-lien-ket-hoa-hoc|phan-ung-hoa-hoc-va-nang-luong|phan-ung-oxi-hoa-khu|phi-kim-va-khai-thac-tai-nguyen|pin-dien-va-dien-phan|polymer-va-vat-lieu|su-bien-doi-cua-chat|su-chuyen-the-va-vong-tuan-hoan-cua-nuoc|tinh-chat-va-vai-tro-cua-nuoc|toc-do-phan-ung-hoa-hoc|toc-do-phan-ung-va-chat-xuc-tac|vat-lieu-nhien-lieu-nguyen-lieu-luong-thuc)$/', 'out' => '/^$/',
            'blurb' => 'Vật liệu, nước và không khí, các thể của chất, hỗn hợp và dung dịch, nguyên tử và bảng tuần hoàn, liên kết hóa học, phản ứng hóa học, mol, acid – base, kim loại, hợp chất hữu cơ và polymer.'),
        'forces-and-motion' => array('name' => 'Lực và chuyển động', 'in' => '/^(chuyen-dong-tron-va-bien-dang|dao-dong|dong-hoc|dong-luc-hoc-va-ba-dinh-luat-newton|dong-luong-va-va-cham|khoi-luong-rieng-va-ap-suat|luc-va-bieu-dien-luc|moment-luc-va-don-bay|toc-do-chuyen-dong|tu-truong)$/', 'out' => '/^$/',
            'blurb' => 'Lực và ma sát, tốc độ, khối lượng riêng và áp suất, moment lực và đòn bẩy, từ trường, định luật Newton, động lượng, chuyển động tròn và dao động.'),
        'energy' => array('name' => 'Năng lượng, nhiệt và điện', 'in' => '/^(cam-ung-dien-tu-va-dong-dien-xoay-chieu|dien|dinh-luat-ohm-va-doan-mach|dong-dien-va-mach-dien|nang-luong-co-hoc|nang-luong-cong-va-cong-suat|nang-luong-dien-va-cong-suat-dien|nang-luong-hoa-hoc|nang-luong-mat-troi-gio-va-nuoc-chay|nang-luong-va-mach-dien|nang-luong-va-su-chuyen-hoa|nhiet-nang-va-truyen-nhiet|nhiet-va-vat-dan-nhiet|truong-dien-va-tu-dien|tu-truong-va-cam-ung-dien-tu|vat-li-hat-nhan-va-phong-xa|vat-li-nhiet)$/', 'out' => '/^$/',
            'blurb' => 'Nhiệt và truyền nhiệt, năng lượng và sự chuyển hóa, mạch điện, định luật Ohm, công suất điện, cảm ứng điện từ, điện trường, vật lí nhiệt và vật lí hạt nhân.'),
        'waves-and-light' => array('name' => 'Âm thanh, ánh sáng và sóng', 'in' => '/^(am-thanh|anh-sang|anh-sang-va-guong-phang|khuc-xa-anh-sang-va-thau-kinh|song)$/', 'out' => '/^$/',
            'blurb' => 'Ánh sáng và bóng tối, âm thanh, gương phẳng, khúc xạ ánh sáng và thấu kính, sóng cơ và sóng điện từ.'),
        'living-things-and-ecosystems' => array('name' => 'Vật sống và hệ sinh thái', 'in' => '/^(cac-bo-phan-cua-dong-vat|cac-bo-phan-cua-thuc-vat|cam-ung-o-sinh-vat|cam-ung-o-sinh-vat-11|cau-truc-te-bao|cay-xung-quanh-em|chu-ki-te-bao-nguyen-phan-va-giam-phan|chuoi-thuc-an-trong-tu-nhien|chuyen-hoa-nang-luong-va-enzyme|co-che-tien-hoa-va-phat-sinh-su-song|co-quan-tieu-hoa-tuan-hoan-va-than-kinh|co-quan-van-dong-ho-hap-va-bai-tiet|co-the-la-he-thong-mo|co-the-va-cac-giac-quan|con-vat-xung-quanh-em|cong-nghe-te-bao-va-vi-sinh-vat|da-dang-thuc-vat-va-dong-vat|di-truyen-phan-tu|di-truyen-quan-the-va-ung-dung|di-truyen-va-nhiem-sac-the|dinh-duong-va-an-toan-thuc-pham|dot-bien-va-ung-dung-di-truyen|he-sinh-thai-va-moi-truong|he-tuan-hoan-ho-hap-va-bai-tiet|he-van-dong-va-he-tieu-hoa|ho-hap-te-bao-va-trao-doi-khi|nam|phan-loai-the-gioi-song|quan-xa-he-sinh-thai-va-sinh-quyen|quang-hop-o-thuc-vat|quy-luat-di-truyen|sinh-san-o-sinh-vat|sinh-thai-hoc-quan-the|sinh-truong-phat-trien-va-sinh-san|sinh-truong-va-phat-trien|su-sinh-san-cua-thuc-vat-va-dong-vat|su-sinh-san-va-tuoi-day-thi|te-bao|than-kinh-noi-tiet-va-sinh-san|thanh-phan-hoa-hoc-cua-te-bao|thuc-vat-va-dong-vat-can-gi-de-song|thuc-vat-va-dong-vat-song-o-dau|tien-hoa|trao-doi-chat-o-dong-vat|trao-doi-chat-o-thuc-vat|trao-doi-chat-qua-mang|trao-doi-nuoc-va-chat-dinh-duong|tu-te-bao-den-co-the|vi-khuan|virus-vi-khuan-nguyen-sinh-vat-va-nam)$/', 'out' => '/^$/',
            'blurb' => 'Thực vật và động vật, cơ thể người, tế bào, vi khuẩn và nấm, quang hợp và hô hấp, sinh trưởng và sinh sản, di truyền, tiến hóa và hệ sinh thái.'),
        'earth-and-space' => array('name' => 'Trái Đất và bầu trời', 'in' => '/^(bau-troi-va-thoi-tiet|mat-troi-trai-dat-va-mat-trang|trai-dat-va-bau-troi)$/', 'out' => '/^$/',
            'blurb' => 'Bầu trời và thời tiết, Mặt Trời, Trái Đất và Mặt Trăng, ngày và đêm, các pha Mặt Trăng và hệ Mặt Trời.'),
        'earths-systems' => array('name' => 'Trái Đất và môi trường', 'in' => '/^(be-mat-trai-dat|cac-mua-va-thien-tai|dat-va-bao-ve-moi-truong-dat|sinh-vat-va-moi-truong)$/', 'out' => '/^$/',
            'blurb' => 'Các mùa và thiên tai, bề mặt Trái Đất, đất và bảo vệ môi trường đất, sinh vật và môi trường.'),
        'working-scientifically' => array('name' => 'Phương pháp tìm hiểu khoa học', 'in' => '/^(cac-phep-do|dung-cu-va-hoa-chat-phong-thi-nghiem|mo-dau-va-sai-so-phep-do|mo-dau-ve-khoa-hoc-tu-nhien|phuong-phap-va-ky-nang-hoc-tap-mon-khtn)$/', 'out' => '/^$/',
            'blurb' => 'Các lĩnh vực khoa học tự nhiên, an toàn phòng thực hành, các phép đo, phương pháp tìm hiểu tự nhiên, dụng cụ thí nghiệm và sai số phép đo.'),
    );
}

/* Thailand science (หลักสูตรแกนกลางฯ 2560 วิทยาศาสตร์): topics list the unit slugs of th/science (tools/th_s*.py の tp) */
function topic_defs_science_th() {
    return array(
        'matter' => array('name' => 'สารและสมบัติของสาร', 'in' => '/^(acids-bases-and-electrochemistry|atoms-and-periodic-table|changes-of-matter|chemical-bonding|chemical-reactions|gases-and-reaction-rates|materials-and-states-of-matter|materials-around-us|moles-and-stoichiometry|organic-chemistry-and-polymers|properties-of-materials|pure-substances-and-solutions|separating-mixtures|separation-techniques)$/', 'out' => '/^$/',
            'blurb' => 'วัสดุรอบตัว สถานะของสาร สารบริสุทธิ์และสารละลาย การแยกสาร การเปลี่ยนแปลงของสาร อะตอมและตารางธาตุ พันธะเคมี โมล แก๊ส กรด-เบส และเคมีอินทรีย์'),
        'forces-and-motion' => array('name' => 'แรงและการเคลื่อนที่', 'in' => '/^(forces-and-magnets|forces-friction-and-sound|forces-work-and-energy|motion-and-newtons-laws|work-energy-momentum-and-waves)$/', 'out' => '/^$/',
            'blurb' => 'แรงและแม่เหล็ก แรงเสียดทาน งานและพลังงาน กฎการเคลื่อนที่ของนิวตัน โมเมนตัม และคลื่น'),
        'energy' => array('name' => 'พลังงาน ความร้อน และไฟฟ้า', 'in' => '/^(electrical-energy|electricity|electricity-and-circuits|electricity-magnetism-and-modern-physics|heat-energy)$/', 'out' => '/^$/',
            'blurb' => 'พลังงานไฟฟ้า วงจรไฟฟ้า ความร้อน ไฟฟ้าและแม่เหล็ก และฟิสิกส์อะตอม'),
        'waves-and-light' => array('name' => 'แสง เสียง และคลื่น', 'in' => '/^(light-and-materials|light-and-seeing|waves-and-light)$/', 'out' => '/^$/',
            'blurb' => 'แสงและการมองเห็น แสงกับวัตถุ คลื่นกล เสียง และคลื่นแม่เหล็กไฟฟ้า'),
        'living-things-and-ecosystems' => array('name' => 'สิ่งมีชีวิตและระบบนิเวศ', 'in' => '/^(adaptations-and-food-chains|animal-life-cycles|cells|chemistry-of-life-and-cells|ecosystems|flowering-plants-and-classifying-living-things|genetics|genetics-and-evolution|human-body-systems|human-systems-and-immunity|needs-of-animals-and-humans|nutrients-and-digestion|parts-of-our-bodies|plant-biology|plant-life-processes|plant-needs-and-life-cycle|plants-and-animals-around-us|vertebrates)$/', 'out' => '/^$/',
            'blurb' => 'พืชและสัตว์ ร่างกายมนุษย์ เซลล์ ระบบในร่างกาย พันธุกรรม วิวัฒนาการ และระบบนิเวศ'),
        'earth-and-space' => array('name' => 'โลกและอวกาศ', 'in' => '/^(earth-sun-moon-and-space|eclipses-rocks-and-weather|moon-and-solar-system|stars-galaxies-and-the-universe|sun-day-night-and-air|the-sky-and-rocks)$/', 'out' => '/^$/',
            'blurb' => 'ท้องฟ้า ดวงอาทิตย์ ดวงจันทร์ ระบบสุริยะ ปรากฏการณ์ทางดาราศาสตร์ ดาวฤกษ์ และเอกภพ'),
        'earths-systems' => array('name' => 'โลกและการเปลี่ยนแปลง', 'in' => '/^(atmosphere-and-oceans|atmosphere-and-weather|earth-resources|earth-structure-and-plate-tectonics|soil|stars-and-the-water-cycle)$/', 'out' => '/^$/',
            'blurb' => 'ดิน หิน ทรัพยากรธรณี วัฏจักรน้ำ ลมฟ้าอากาศ โครงสร้างโลก แผ่นธรณี บรรยากาศ และมหาสมุทร'),
    );
}

/* Türkiye science (Maarif Modeli: Fen Bilimleri, Fizik, Kimya, Biyoloji): topics list the unit slugs of tr/science (tools/tr_f*.py, tr_l*.py の tp) */
function topic_defs_science_tr() {
    return array(
        'matter' => array('name' => 'Madde ve Kimya', 'in' => '/^(asit-baz-dengesi-ve-ph|atomdan-periyodik-tabloya|atomun-yapisi-ve-saf-maddeler|cozeltiler|cozunurluk-dengesi|elektrokimyasal-hucreler|fonksiyonel-gruplar|gazlar|hibritlesme-ve-molekul-geometrisi|hidrokarbonlar|karisimlar-ve-ayrilmasi|kimyasal-baglar|kimyasal-denge|kimyasal-tepkimeler|kimyasal-tepkimeler-asitler-ve-bazlar|maddenin-ayirt-edici-ozellikleri|maddenin-degisimi|maddenin-dogasi|maddeyi-taniyalim-karistirip-ayiralim|mol-ve-stokiyometri|molekuller-arasi-etkilesimler-ve-sivilar|nanoparcaciklar-ve-surdurulebilirlik|periyodik-tablo|redoks-ve-metalik-aktiflik|tepkime-hizi)$/', 'out' => '/^$/',
            'blurb' => 'Maddenin hâlleri ve tanecikli yapısı, karışımlar, atom ve periyodik tablo, kimyasal bağlar ve tepkimeler, mol ve gazlar, çözeltiler, asitler ve bazlar, denge, elektrokimya ve organik kimya.'),
        'forces-and-motion' => array('name' => 'Kuvvet ve Hareket', 'in' => '/^(basinc-ve-kaldirma-kuvveti|basit-makineler|duzgun-cembersel-hareket|hareket-ve-hareket-turleri|hareketi-kesfediyorum|itme-ve-momentum|kuvveti-taniyalim|kuvvetin-etkisinde-hareket|miknatisi-kesfediyorum|newtonun-hareket-yasalari-ve-surtunme|nicelikler-ve-vektorler|sabit-hizli-ve-sabit-ivmeli-hareket|serbest-dusme-ve-iki-boyutta-hareket|tork-ve-denge)$/', 'out' => '/^$/',
            'blurb' => 'İtme ve çekme, mıknatıslar, sürtünme, bileşke kuvvet, sürat ve ivme, basit makineler, basınç, Newton yasaları, atışlar, çembersel hareket, tork ve momentum.'),
        'energy' => array('name' => 'Enerji ve Elektrik', 'in' => '/^(atom-ve-nukleer-fizik|elektrigin-iletimi-ve-direnc|elektrigin-yolculugu|elektrik-devreleri-ve-ohm-yasasi|elektriklenme|elektriksel-kuvvet-ve-alan|enerji-dedektifleri|is-enerji-ve-guc|isi-ve-sicaklik|kuvvet-ve-enerjiyi-kesfedelim|manyetizma-ve-induksiyon|modern-fizik|tepkimelerde-enerji|yasamimizdaki-elektrik|yasamimizi-kolaylastiran-elektrik|yay-ve-enerjinin-korunumu)$/', 'out' => '/^$/',
            'blurb' => 'Elektrik devreleri ve güvenlik, ısı ve sıcaklık, iş ve enerji, elektriklenme, elektrik enerjisi, Ohm yasası, elektriksel alan, manyetizma, modern fizik ve nükleer enerji.'),
        'waves-and-light' => array('name' => 'Işık, Ses ve Dalgalar', 'in' => '/^(aydinlanma-ve-aynalar|dalgalar|isigin-dunyasi|isigin-kirilmasi-ve-mercekler|isigin-pesinde|isigin-yansimasi-ve-renkler|kirilma-ve-mercekler|kirinim-girisim-ve-elektromanyetik-dalgalar|sesin-dunyasi)$/', 'out' => '/^$/',
            'blurb' => 'Işığın yayılması ve gölge, yansıma ve renkler, kırılma ve mercekler, ses, dalgalar, aynalar, kırınım, girişim ve elektromanyetik dalgalar.'),
        'living-things-and-ecosystems' => array('name' => 'Canlılar ve Ekosistemler', 'in' => '/^(bitkilerde-tepki|biyoteknoloji|canlilar-dunyasina-yolculuk|canlilarda-ureme-buyume-ve-gelisme|canlilarin-temel-bilesenleri|canlilarin-yapisina-yolculuk|canlilarin-yasam-alanlarina-yolculuk|denetleyici-ve-duzenleyici-sistemler|destek-hareket-ve-bagisiklik|dna-ve-genetik-kod|dolasim-solunum-ve-bosaltim-sistemleri|ekosistem-ekolojisi|fotosentez-ve-kemosentez|homeostazi|hucre-bolunmeleri|hucre-ve-madde-gecisleri|hucresel-solunum-ve-fermantasyon|kalitim|kalitim-mutasyon-ve-adaptasyon|nukleik-asitler-ve-gen-ifadesi|saglikli-besleniyorum|sindirim-sistemi|sindirim-ve-emilim|siniflandirma-ve-biyocesitlilik|sinir-sistemi-ve-duyu-organlari|surdurulebilir-yasam-ve-enerji|surdurulebilir-yasam-ve-etkilesim|ureme-ve-gelisme)$/', 'out' => '/^$/',
            'blurb' => 'Canlılar ve yaşam alanları, besinler, hücre, vücut sistemleri, üreme ve gelişme, kalıtım ve DNA, biyoçeşitlilik, ekosistemler, fotosentez ve solunum, homeostazi ve biyoteknoloji.'),
        'earth-and-space' => array('name' => 'Dünya ve Evren', 'in' => '/^(dunyamizi-kesfedelim|gokyuzundeki-komsularimiz-ve-biz|gunes-sistemi-ve-tutulmalar|mevsimler-ve-iklim|uzay-cagi)$/', 'out' => '/^$/',
            'blurb' => 'Dünya’nın yapısı ve hareketleri, Güneş, Ay ve tutulmalar, Güneş sistemi, uzay araştırmaları, yıldızlar ve galaksiler, mevsimler ve iklim.'),
        'earths-systems' => array('name' => 'Çevre ve Sürdürülebilirlik', 'in' => '/^(madde-donguleri-ve-surdurulebilirlik|nanobilim-ve-surdurulebilir-kimya|nanoteknoloji-ve-yesil-hidrojen|surdurulebilir-sehirler-ve-topluluklar|surdurulebilir-yasam-ve-geri-donusum|surdurulebilir-yasam-ve-madde-donguleri|topragi-taniyorum-tarimi-kesfediyorum|yer-bilimciler-is-basinda|yesil-kimya-ve-cevre)$/', 'out' => '/^$/',
            'blurb' => 'Kayaçlar ve fosiller, toprak ve tarım, geri dönüşüm, sürdürülebilir şehirler, madde döngüleri, yeşil kimya ve küresel çevre sorunları.'),
        'working-scientifically' => array('name' => 'Bilimsel Süreç', 'in' => '/^(bilime-yolculuk|bilimsel-kesif-yolculugu|biyoloji-ve-bilimsel-arastirma|fizik-bilimi-ve-kariyer-kesfi|kimya-hayattir)$/', 'out' => '/^$/',
            'blurb' => 'Gözlem, tahmin, deney ve veri; bilimin özellikleri, güvenilir kaynak, fizik ve kimya biliminin alt dalları, laboratuvar güvenliği ve bilimsel araştırma.'),
    );
}

/* Schweiz: dieselben Einheiten wie Deutschland (ss statt ß) */
function topic_defs_science_ch() {
    $d = topic_defs_science_de();
    foreach ($d as $k => $v) { foreach (array('name', 'blurb') as $f) if (isset($v[$f])) $d[$k][$f] = str_replace(array('ß', 'Klasse 1–4', 'Klasse 5'), array('ss', '1.–6. Klasse', '7. Klasse'), $v[$f]); }
    // Kindergarten (NMG)
    $kg = array('living-things-and-ecosystems' => 'tierkinder|wo-tiere-wohnen|mein-koerper', 'earth-and-space' => 'tag-und-nacht', 'earths-systems' => 'das-wetter', 'forces-and-motion' => 'schwimmen-oder-sinken');
    foreach ($kg as $k => $re) if (isset($d[$k])) $d[$k]['in'] = substr($d[$k]['in'], 0, -1) . '|^(' . $re . ')$/';
    return $d;
}
function topic_defs_science_de() {
    return array(
        'matter' => array('name' => 'Stoffe und ihre Eigenschaften', 'in' => '/^(alkohole-und-carbonsaeuren|aromaten-und-farbstoffe|atombau-und-periodensystem|batterien-akkus-und-elektrolyse|chemische-reaktionen|chemisches-gleichgewicht|dichte-und-masse|feuer-und-brandschutz|funktionelle-gruppen-und-isomerie|gemische-und-trennverfahren|kohlenwasserstoffe|kunststoffe|kunststoffe-und-polymerisation|metalle-und-redoxreaktionen|molekuele-und-elektronenpaarbindung|molekuelstruktur-und-zwischenmolekulare-kraefte|naturstoffe-kohlenhydrate-fette-und-proteine|neutralisation-und-stoffmenge|organische-reaktionsmechanismen|reaktionsgeschwindigkeit|redoxreaktionen-und-elektrochemie|saeure-base-gleichgewichte-und-ph-wert|saeuren-und-laugen|salze-und-ionenbindung|stoffe-und-ihre-eigenschaften|teilchenmodell-und-aggregatzustaende|titration-und-puffer|verbrennung-und-sauerstoff|wasser-eis-und-dampf)$/', 'out' => '/^$/',
            'blurb' => 'Stoffe und ihre Eigenschaften, Wasser und Eis, Feuer, Teilchenmodell, Gemische und Trennverfahren, chemische Reaktionen, Atombau, Salze, Säuren und Laugen, Kohlenwasserstoffe und Kunststoffe, Säure-Base-Gleichgewichte, Titration, Elektrochemie, organische Reaktionsmechanismen, Aromaten, Polymere und Naturstoffe.'),
        'forces-and-motion' => array('name' => 'Kräfte und Bewegung', 'in' => '/^(beschleunigte-bewegung|druck-und-auftrieb|einfache-maschinen-und-hebelgesetz|geschwindigkeit-und-bewegung|hebel-und-einfache-maschinen|impuls-und-stoesse|kinematik-und-wurfbewegungen|kraefte|kreisbewegung-und-gravitation|magnete|magnetismus|newtonsche-gesetze|schwimmen-und-sinken)$/', 'out' => '/^$/',
            'blurb' => 'Magnete, Schwimmen und Sinken, Hebel und einfache Maschinen, Geschwindigkeit, Kräfte, Druck und Auftrieb, Beschleunigung und die newtonschen Gesetze, Wurfbewegungen, Impuls, Kreisbewegung und Gravitation.'),
        'energy' => array('name' => 'Energie und Elektrizität', 'in' => '/^(arbeit-energie-und-leistung|atomhuelle-und-spektren|atomkern-und-radioaktivitaet|elektrische-energie-und-leistung|elektrischer-stromkreis|elektrischer-widerstand-und-ohmsches-gesetz|elektrisches-feld-und-kondensator|elektromagnetische-induktion|elektromagnetismus|induktion-und-generator|kernenergie-und-energieversorgung|magnetfeld-und-lorentzkraft|quantenobjekte-und-photoeffekt|radioaktivitaet|strom-und-stromkreis|temperatur-und-thermometer|waerme-und-ihre-ausbreitung)$/', 'out' => '/^$/',
            'blurb' => 'Stromkreise, Temperatur und Wärme, Arbeit und Energie, Widerstand und ohmsches Gesetz, elektrische Leistung, Elektromagnetismus, Induktion, Radioaktivität und Energieversorgung, elektrisches und magnetisches Feld, Quantenobjekte, Atomspektren und Kernphysik.'),
        'waves-and-light' => array('name' => 'Licht und Schall', 'in' => '/^(elektromagnetische-schwingungen-und-wellen|licht-und-schatten|licht-und-sehen|linsen-und-optische-geraete|mechanische-schwingungen|reflexion-und-brechung|schall|schall-und-hoeren|wellen-und-interferenz)$/', 'out' => '/^$/',
            'blurb' => 'Licht und Schatten, Schall und Hören, Licht und Sehen, Reflexion und Brechung, Linsen und optische Geräte, mechanische Schwingungen, Wellen und Interferenz sowie elektromagnetische Wellen.'),
        'living-things-and-ecosystems' => array('name' => 'Lebewesen und Ökosysteme', 'in' => '/^(atmung-und-blutkreislauf|baeume-und-fruehblueher|bluetenpflanzen|der-menschliche-koerper|energiefluss-und-stoffkreislaeufe|enzyme-und-enzymkinetik|ernaehrung-und-verdauung|evolution|evolutionstheorie-und-artbildung|fotosynthese-lichtreaktion-und-calvin-zyklus|fotosynthese-und-zellatmung|genetik-dna-und-zellteilung|gentechnik-und-biotechnologie|gesunde-ernaehrung-und-zaehne|haustiere-und-ihre-pflege|hormone-und-regelung|humangenetik-und-stammbaumanalyse|infektionen-und-immunsystem|kennzeichen-des-lebendigen|lebensraum-wiese-und-teich|molekulargenetische-methoden|nervensystem-und-gehirn|neurobiologie-und-synapsen|oekologie-populationen-und-umweltfaktoren|oekologie-und-stoffkreislaeufe|oekosystem-see|oekosystem-wald|pflanzen-und-ihre-teile|proteinbiosynthese-und-genregulation|pubertaet-und-entwicklung|saeugetiere-und-gebisse|sinnesorgane|skelett-und-muskeln|stoffwechsel-und-enzyme|tiere-im-wald|tiere-im-winter|tiere-um-uns-herum|unser-koerper-und-die-sinne|vererbung-und-mendel|vom-einzeller-zum-vielzeller|vom-samen-zur-pflanze|wirbellose-tiere|wirbeltierklassen|zellatmung-und-energiestoffwechsel|zellbiologie-und-biomembranen|zellen-und-mikroskop)$/', 'out' => '/^$/',
            'blurb' => 'Körper und Sinne, Tiere und Pflanzen, Ernährung, Wald, Wiese und See, Zellen, Organsysteme, Fotosynthese, Immunsystem, Hormone, Genetik, Vererbung und Evolution, Biomembranen, Enzyme, Proteinbiosynthese, Neurobiologie, Gentechnik und Energiefluss.'),
        'earth-and-space' => array('name' => 'Erde und Weltall', 'in' => '/^(sonne-erde-und-mond)$/', 'out' => '/^$/',
            'blurb' => 'Sonne, Erde und Mond: Tag und Nacht, Jahreszeiten und Mondphasen.'),
        'earths-systems' => array('name' => 'Wetter, Wasser und Umwelt', 'in' => '/^(jahreszeiten-und-wetter|luft-und-wind|oekosysteme-und-nachhaltigkeit|wasserkreislauf-und-wasser-sparen|wetter-beobachten-und-messen)$/', 'out' => '/^$/',
            'blurb' => 'Jahreszeiten und Wetter, Luft und Wind, Wetter beobachten und messen, Wasserkreislauf und Wasser sparen, Ökosysteme und Nachhaltigkeit.'),
    );
}


function topic_defs_science_fr() {
    return array(
        'matter' => array('name' => 'La matière et ses transformations', 'in' => '/^(acides-bases-et-ph|acides-bases-ph-et-pka|atome-et-tableau-periodique|atomes-ions-et-noyau|atomes-molecules-et-transformations-chimiques|chimie-organique-et-combustions|cinetique-chimique|composition-d-un-systeme-chimique|corps-purs-melanges-et-solutions|evolution-spontanee-et-piles|l-air-et-l-eau|l-eau-solide-et-liquide|la-quantite-de-matiere|les-changements-d-etat-et-les-paliers|les-etats-de-la-matiere|les-melanges-et-l-air|les-melanges-et-leur-separation|masse-et-volume|masse-volumique|melanges-et-solutions|mesurer-les-masses-et-les-volumes|oxydoreduction-et-titrage|particules-et-etats-de-la-matiere|radioactivite-et-decroissance|structure-des-molecules-et-cohesion|suivi-d-une-transformation-et-avancement|synthese-organique-et-rendement|transformations-chimiques|transformations-nucleaires)$/', 'out' => '/^$/',
            'blurb' => 'L’eau, L’air et l’eau, Masses et volumes, Les mélanges, États de la matière, Changements d’état, Masse et volume, Mélanges et air, Solutions, Transformations chimiques, Masse volumique, Atomes et ions, Le pH, Solutions aqueuses.'),
        'forces-and-motion' => array('name' => 'Mouvements et forces', 'in' => '/^(forces-et-interactions|interactions-fondamentales-et-champs|la-vitesse-et-le-mouvement|lois-de-newton-et-mouvements|mouvement-et-forces|mouvement-et-forces-premiere|mouvements-et-vitesse|poids-et-gravitation)$/', 'out' => '/^$/',
            'blurb' => 'Vitesse, Mouvement et vitesse, Forces, Poids et gravitation, Mouvement et forces, Champs et interactions, Forces et mouvement, Lois de Newton.'),
        'energy' => array('name' => 'Énergie et électricité', 'in' => '/^(circuits-en-serie-et-en-derivation|condensateur-et-circuit-rc|energie-cinetique-et-conservation|energie-electrique-et-rendement|energie-mecanique-et-travail|l-energie-et-les-circuits|le-circuit-electrique|les-circuits-electriques|puissance-et-energie-electrique|signaux-electriques-et-capteurs|tension-intensite-et-loi-d-ohm|thermodynamique-et-transferts-thermiques)$/', 'out' => '/^$/',
            'blurb' => 'Le circuit électrique, Circuits électriques, Énergie et circuits, Loi d’Ohm, Énergie cinétique, Puissance électrique, Signaux et capteurs, Énergie mécanique, Énergie électrique, Thermodynamique, Circuit RC.'),
        'waves-and-light' => array('name' => 'Lumière, son et ondes', 'in' => '/^(diffraction-interferences-et-doppler|la-lumiere-et-sa-propagation|le-son-et-les-signaux|lumiere-lentilles-et-photon|ondes-mecaniques-progressives|ondes-sonores-et-lumiere)$/', 'out' => '/^$/',
            'blurb' => 'La lumière, Le son, Sons et lumière, Ondes mécaniques, Lumière et photon, Ondes : diffraction.'),
        'living-things-and-ecosystems' => array('name' => 'Le vivant, le corps humain et les écosystèmes', 'in' => '/^(biodiversite-et-evolution|brassages-genetiques-et-meiose|cellules-especes-et-parente|cerveau-comportements-et-stress|classer-le-vivant|corps-humain-sexualite-et-microbiote|digestion-circulation-et-reproduction|digestion-et-nutriments|ecosystemes-et-services-ecosystemiques|enzymes-et-metabolisme|evolution-et-histoire-des-especes|evolution-et-selection-naturelle|expression-du-patrimoine-genetique|genetique-adn-et-chromosomes|immunite-et-vaccination|immunite-innee-et-adaptative|l-organisme-pluricellulaire|la-croissance-des-animaux|la-plante-et-la-domestication|la-reproduction-des-animaux|le-cerveau-et-la-puberte|le-coeur-et-la-circulation|le-corps-et-la-sante|le-cycle-de-vie-des-plantes|le-vivant-et-le-non-vivant|les-aliments|les-besoins-des-plantes|les-chaines-alimentaires|les-cinq-sens|les-dents-et-les-repas|les-muscles-et-l-effort|les-regimes-alimentaires-des-animaux|pollinisation-et-decomposition|puberte-et-reproduction-humaine|replication-mitose-et-mutations|reproduction-sexuee-et-asexuee|respiration-et-milieux-de-vie|sante-conservation-et-fermentation|systeme-nerveux-et-reflexes)$/', 'out' => '/^$/',
            'blurb' => 'Le vivant, Les aliments, Le corps et la santé, Les plantes, Les régimes alimentaires, Les cinq sens, Dents et repas, Le cycle des plantes, Croissance des animaux, Chaînes alimentaires, Muscles et effort, Classer le vivant, Reproduction animale, Cerveau et puberté.'),
        'earth-and-space' => array('name' => 'La Terre, la Lune et l’Univers', 'in' => '/^(jour-nuit-et-saisons|les-mouvements-et-le-systeme-solaire|les-ombres-et-les-phases-de-la-lune|orbites-et-lois-de-kepler)$/', 'out' => '/^$/',
            'blurb' => 'Ombres et Lune, Mouvements et système solaire, Jour, nuit et saisons, Kepler et orbites.'),
        'earths-systems' => array('name' => 'Météo, climat et géologie', 'in' => '/^(climats-passes-et-futurs|datation-et-histoire-de-la-terre|geosciences-sols-et-agrosystemes|la-meteo-et-les-mesures|les-fossiles-et-les-temps-geologiques|les-risques-naturels-et-le-climat|meteo-climat-et-changement-climatique|paysages-erosion-et-roches|seismes-volcans-et-tectonique|structure-et-dynamique-du-globe)$/', 'out' => '/^$/',
            'blurb' => 'La météo, Fossiles et temps, Risques et climat, Paysages et érosion, Tectonique des plaques, Climat, Sols et agrosystèmes, Dynamique du globe, Datation, Climats.'),
        'engineering-design' => array('name' => 'Objets techniques et numérique', 'in' => '/^(concevoir-et-fabriquer-un-objet|l-information-et-les-robots|les-objets-et-la-programmation|les-objets-techniques)$/', 'out' => '/^$/',
            'blurb' => 'Les objets techniques, Robots et programmes, Objets et programmation, Concevoir un objet.'),
    );
}

function topic_defs_science_es() {
    return array(
        'matter' => array('name' => 'La materia y sus cambios', 'in' => '/^(acidos-y-bases|cambios-fisicos-y-quimicos|cinetica-quimica|el-agua-y-sus-estados|el-atomo-y-la-tabla-periodica|el-mol-y-las-reacciones-quimicas|enlace-quimico-y-formulacion|enlace-quimico-y-geometria-molecular|equilibrio-quimico|estados-de-agregacion-y-teoria-cinetica|estequiometria-y-termoquimica|estructura-atomica-y-enlace-quimico|gases-y-disoluciones|la-materia-y-sus-propiedades|las-mezclas|los-cambios-quimicos|los-materiales|masa-volumen-y-densidad|modelo-cuantico-y-propiedades-periodicas|quimica-del-carbono|quimica-organica|reacciones-quimicas-y-estequiometria|reacciones-redox-y-electroquimica|sustancias-puras-y-mezclas)$/', 'out' => '/^$/',
            'blurb' => 'Los materiales, El agua, La materia, Las mezclas, Densidad, Cambios de la materia, Propiedades de la materia, Estados de agregación, Mezclas y disoluciones, Reacciones químicas, El átomo, Enlace y formulación, El mol, Estequiometría.'),
        'forces-and-motion' => array('name' => 'Fuerzas y movimiento', 'in' => '/^(campo-electrico|campo-gravitatorio|cinematica|cinematica-del-punto-material|dinamica|el-movimiento|empujar-y-tirar|fuerzas-y-movimiento|las-fuerzas|las-leyes-de-newton|presion-y-fluidos)$/', 'out' => '/^$/',
            'blurb' => 'Empujar y tirar, Las fuerzas, Fuerzas y movimiento, El movimiento, Cinemática, Leyes de Newton, Presión y fluidos, Dinámica, Campo gravitatorio, Campo eléctrico.'),
        'energy' => array('name' => 'Energía, calor y electricidad', 'in' => '/^(calor-y-temperatura|campo-magnetico-e-induccion|el-calor-y-la-temperatura|energia-mecanica-y-trabajo|fisica-moderna|la-electricidad|la-electricidad-y-el-magnetismo|la-energia|la-energia-y-el-desarrollo-sostenible|la-energia-y-sus-fuentes|trabajo-energia-y-potencia)$/', 'out' => '/^$/',
            'blurb' => 'La energía, Calor y temperatura, Electricidad, Energía sostenible, La electricidad, Trabajo y energía, Magnetismo e inducción, Física moderna.'),
        'waves-and-light' => array('name' => 'Luz, sonido y ondas', 'in' => '/^(el-sonido|la-luz|la-luz-y-el-sonido|ondas-y-optica)$/', 'out' => '/^$/',
            'blurb' => 'Luz y sonido, La luz, El sonido, Ondas y óptica.'),
        'living-things-and-ecosystems' => array('name' => 'Los seres vivos, el cuerpo humano y los ecosistemas', 'in' => '/^(adn-y-biotecnologia|alimentacion-y-nutricion|aparatos-circulatorio-y-excretor|aparatos-digestivo-y-respiratorio|ecologia-y-medio-ambiente|ecologia-y-sostenibilidad|el-aparato-locomotor|el-cuerpo-y-los-sentidos|el-metabolismo-celular|fisiologia-e-histologia-animal|fisiologia-e-histologia-vegetal|genetica-mendeliana|genetica-molecular|inmunologia|la-alimentacion-sana|la-celula-eucariota|la-celula-y-el-ciclo-celular|la-celula-y-la-organizacion-de-los-seres-vivos|la-celula-y-los-tejidos|la-circulacion-y-la-excrecion|la-clasificacion-de-los-seres-vivos|la-digestion-y-la-respiracion|la-evolucion|la-nutricion-de-las-plantas|la-organizacion-del-cuerpo-humano|la-reproduccion-humana|la-salud-y-los-habitos-saludables|la-vida-de-las-plantas|las-biomoleculas|las-plantas|los-animales|los-animales-invertebrados|los-animales-vertebrados|los-ecosistemas|los-ecosistemas-y-las-cadenas-alimentarias|los-habitats|los-microorganismos|los-microorganismos-y-formas-acelulares|los-reinos-de-los-seres-vivos|los-sentidos-y-el-sistema-nervioso|los-seres-vivos|microbiologia-y-biotecnologia|salud-y-enfermedad|sistema-nervioso-y-endocrino|vertebrados-e-invertebrados)$/', 'out' => '/^$/',
            'blurb' => 'Seres vivos, Los animales, Las plantas, Los sentidos, Vertebrados, Vida de las plantas, Los hábitats, Alimentación sana, Invertebrados, Fotosíntesis, Aparato locomotor, Los cinco reinos, Función de relación, Digestión y respiración.'),
        'earth-and-space' => array('name' => 'La Tierra y el universo', 'in' => '/^(el-universo-y-el-sistema-solar|la-tierra-y-la-luna)$/', 'out' => '/^$/',
            'blurb' => 'Sistema solar, Tierra y Luna.'),
        'earths-systems' => array('name' => 'Geología, atmósfera e hidrosfera', 'in' => '/^(dinamica-y-composicion-terrestre|el-relieve-y-los-agentes-geologicos|historia-de-la-tierra-y-de-la-vida|la-atmosfera|la-hidrosfera|la-historia-de-la-tierra|la-tectonica-de-placas|minerales-y-rocas|recursos-naturales-y-sostenibilidad|riesgos-geologicos)$/', 'out' => '/^$/',
            'blurb' => 'Minerales y rocas, La atmósfera, La hidrosfera, Agentes geológicos, Tectónica de placas, Historia de la Tierra, Dinámica terrestre, Riesgos geológicos, Recursos naturales.'),
        'working-scientifically' => array('name' => 'El trabajo científico', 'in' => '/^(el-metodo-cientifico|magnitudes-y-unidades|metodo-cientifico-y-laboratorio)$/', 'out' => '/^$/',
            'blurb' => 'Método científico, Magnitudes y unidades.'),
        'engineering-design' => array('name' => 'Tecnología, máquinas y programación', 'in' => '/^(la-programacion-y-los-robots|las-maquinas)$/', 'out' => '/^$/',
            'blurb' => 'Las máquinas, Programación.'),
    );
}

function topic_defs_science_it() {
    return array(
        'matter' => array('name' => 'La materia e le sue trasformazioni', 'in' => '/^(acidi-basi-e-ph|acidi-e-basi|chimica-organica|equilibrio-chimico|i-materiali|l-acqua-e-i-suoi-stati|la-materia|la-mole|legami-chimici|leggi-ponderali-e-teoria-atomica|materia-miscugli-e-sostanze|ossidoriduzioni-ed-elettrochimica|solidi-liquidi-e-gas|stati-della-materia|stechiometria-e-soluzioni|struttura-dell-atomo|tavola-periodica|trasformazioni-chimiche)$/', 'out' => '/^$/',
            'blurb' => 'I materiali, L’acqua e i suoi stati, Solidi, liquidi e gas, La materia, Stati della materia, Trasformazioni chimiche, Acidi e basi, Miscugli e sostanze, Leggi ponderali, La mole, Struttura dell’atomo, Tavola periodica, Legami chimici, Stechiometria e soluzioni.'),
        'forces-and-motion' => array('name' => 'Forze e movimento', 'in' => '/^(cinematica|dinamica|equilibrio-dei-fluidi|equilibrio-dei-solidi|il-moto|le-forze|leve-ed-equilibrio|pressione-e-galleggiamento|quantita-di-moto-e-urti|relativita-ristretta|vettori-e-forze)$/', 'out' => '/^$/',
            'blurb' => 'Il moto, Le forze, Leve ed equilibrio, Pressione e galleggiamento, Vettori e forze, Equilibrio dei solidi, Equilibrio dei fluidi, Cinematica, Dinamica, Quantità di moto, Relatività ristretta.'),
        'energy' => array('name' => 'Energia, calore ed elettricità', 'in' => '/^(calore-e-temperatura|campo-elettrico|campo-magnetico|corrente-elettrica|elettricita|energia-e-fonti|fisica-quantistica-e-nucleare|gas-perfetti-e-teoria-cinetica|il-calore|induzione-elettromagnetica|l-energia|lavoro-ed-energia|magnetismo|temperatura-e-calore|termodinamica)$/', 'out' => '/^$/',
            'blurb' => 'Il calore, L’energia, Calore e temperatura, Elettricità, Magnetismo, Energia e fonti, Temperatura e calore, Lavoro ed energia, Gas e teoria cinetica, Termodinamica, Campo elettrico, Corrente elettrica, Campo magnetico, Induzione.'),
        'waves-and-light' => array('name' => 'Luce, suono e onde', 'in' => '/^(luce-e-suono|onde-e-suono|onde-elettromagnetiche|onde-luce-e-suono|ottica-geometrica|ottica-ondulatoria)$/', 'out' => '/^$/',
            'blurb' => 'Luce e suono, Onde, suono e luce, Ottica geometrica, Onde e suono, Ottica ondulatoria, Onde elettromagnetiche.'),
        'living-things-and-ecosystems' => array('name' => 'I viventi, il corpo umano e gli ecosistemi', 'in' => '/^(alimentazione-e-digestione|anatomia-e-fisiologia-umana|animali-e-ambienti|apparato-digerente-e-respiratorio|apparato-locomotore|biochimica-e-metabolismo|biodiversita-ed-evoluzione|biotecnologie|caratteristiche-dei-viventi|catene-alimentari|circolazione-ed-escrezione|classificazione-dei-viventi|dna-e-sintesi-proteica|ecosistemi|esseri-viventi-e-non-viventi|evoluzione|genetica-mendeliana|gli-animali|i-cinque-sensi|il-ciclo-vitale-delle-piante|invertebrati|la-cellula|la-cellula-e-il-corpo-umano|la-cellula-e-le-membrane|le-piante|le-piante-e-la-fotosintesi|mitosi-e-meiosi|respirazione-e-circolazione|riproduzione-e-genetica|sistema-nervoso-e-ormoni|sistema-nervoso-e-sensi|vertebrati)$/', 'out' => '/^$/',
            'blurb' => 'Viventi e non viventi, I cinque sensi, Gli animali, Le piante, Dal seme alla pianta, Animali e ambienti, Ecosistemi, Classificare i viventi, La fotosintesi, Invertebrati, Vertebrati, Catene alimentari, La cellula e il corpo, Digestione e respirazione.'),
        'earth-and-space' => array('name' => 'La Terra e l’Universo', 'in' => '/^(gravitazione-universale|il-sistema-solare|la-terra-nel-sistema-solare|universo-e-sistema-solare)$/', 'out' => '/^$/',
            'blurb' => 'Il Sistema solare, Universo e Sistema solare, La Terra e i suoi moti, Gravitazione.'),
        'earths-systems' => array('name' => 'Acqua, aria, suolo e geologia', 'in' => '/^(atmosfera-e-cambiamenti-climatici|idrosfera-atmosfera-e-suolo|idrosfera-e-atmosfera|il-suolo|l-acqua|l-aria|le-stagioni-e-il-tempo|minerali-e-rocce|rocce-e-minerali|tettonica-delle-placche|vulcani-e-terremoti)$/', 'out' => '/^$/',
            'blurb' => 'Stagioni e tempo, L’acqua, L’aria, Il suolo, Acqua, aria e suolo, Vulcani e terremoti, Rocce e minerali, Idrosfera e atmosfera, Minerali e rocce, Tettonica delle placche, Atmosfera e clima.'),
        'working-scientifically' => array('name' => 'Il metodo scientifico e le misure', 'in' => '/^(grandezze-e-misure|il-metodo-scientifico|metodo-scientifico-e-misure)$/', 'out' => '/^$/',
            'blurb' => 'Il metodo scientifico, Metodo e misure, Grandezze e misure.'),
    );
}

function topic_defs_science_br() {
    return array(
        'matter' => array('name' => 'Matéria e transformações', 'in' => '/^(cinetica-quimica|eletroquimica|equilibrio-quimico|estados-fisicos-e-modelo-de-particulas|estequiometria|estrutura-atomica|funcoes-inorganicas|ligacoes-quimicas|materiais-dos-objetos|materiais-e-prevencao-de-acidentes|misturas|misturas-homogeneas-e-heterogeneas|modelos-atomicos-e-tabela-periodica|propriedades-dos-materiais|quimica-organica|radioatividade|reacoes-organicas-e-polimeros|reacoes-quimicas-e-conservacao-da-massa|separacao-de-misturas|solucoes|transformacoes-quimicas|transformacoes-reversiveis-e-irreversiveis)$/', 'out' => '/^$/',
            'blurb' => 'Materiais dos objetos, Materiais e acidentes, Misturas, Transformações, Propriedades dos materiais, Transformações químicas, Separação de misturas, Estados físicos, Reações químicas, Estrutura atômica, Tabela periódica, Ligações químicas, Funções inorgânicas, Estequiometria.'),
        'forces-and-motion' => array('name' => 'Forças e movimento', 'in' => '/^(cinematica|hidrostatica|leis-de-newton|maquinas-simples)$/', 'out' => '/^$/',
            'blurb' => 'Máquinas simples, Cinemática, Leis de Newton, Hidrostática.'),
        'energy' => array('name' => 'Energia, calor e eletricidade', 'in' => '/^(calor-e-temperatura|circuitos-eletricos|combustiveis-e-maquinas-termicas|consumo-de-energia-eletrica|eletrodinamica|eletrostatica|energia-mecanica-e-trabalho|fontes-e-tipos-de-energia|magnetismo-e-inducao|termologia|termoquimica|usinas-de-energia)$/', 'out' => '/^$/',
            'blurb' => 'Calor e temperatura, Combustíveis, Fontes de energia, Circuitos elétricos, Consumo de energia, Usinas de energia, Energia mecânica, Termologia, Termoquímica, Eletrostática, Eletrodinâmica, Eletromagnetismo.'),
        'waves-and-light' => array('name' => 'Som, luz e ondas', 'in' => '/^(fisica-moderna|luz-e-visao|ondas-luz-e-cores|ondulatoria|optica-geometrica|radiacoes-e-tecnologia|som)$/', 'out' => '/^$/',
            'blurb' => 'O som, Luz e visão, Ondas, luz e cores, Radiações, Óptica geométrica, Ondulatória, Física moderna.'),
        'living-things-and-ecosystems' => array('name' => 'Seres vivos, corpo humano e ecossistemas', 'in' => '/^(a-celula|alimentacao-saudavel|as-plantas|biodiversidade-e-unidades-de-conservacao|bioquimica-celular|biotecnologia|botanica|cadeias-alimentares|ciclo-de-vida-dos-animais|circulacao-e-excrecao|citologia|digestao-e-respiracao|ecologia|ecossistemas-brasileiros|evolucao|evolucao-biologica|fisiologia-humana|genetica|grupos-de-animais|hereditariedade|higiene-e-saude|impactos-ambientais|microrganismos|niveis-de-organizacao|o-corpo-humano|os-animais|puberdade-e-sistema-genital|reproducao-dos-seres-vivos|saude-e-vacinas|sistema-locomotor|sistema-nervoso-e-visao|zoologia)$/', 'out' => '/^$/',
            'blurb' => 'O corpo humano, Higiene e saúde, Os animais, As plantas, Ciclo de vida, Grupos de animais, Cadeias alimentares, Microrganismos, Digestão e respiração, Circulação e excreção, Alimentação saudável, A célula, Níveis de organização, Sistema nervoso e visão.'),
        'earth-and-space' => array('name' => 'Terra, Lua, Sol e Universo', 'in' => '/^(constelacoes-e-movimentos-da-terra|dia-e-noite|estacoes-do-ano|fases-da-lua-e-eclipses|fases-da-lua-e-instrumentos-opticos|forma-e-movimentos-da-terra|gravitacao|o-sol-a-sombra-e-o-calor|pontos-cardeais-e-calendarios|sistema-solar-e-universo)$/', 'out' => '/^$/',
            'blurb' => 'Dia e noite, Sol, sombra e calor, Pontos cardeais, Constelações, Lua e instrumentos, Forma e movimentos, Fases e eclipses, Estações do ano, Sistema Solar e Universo, Gravitação.'),
        'earths-systems' => array('name' => 'Água, ar, solo e planeta Terra', 'in' => '/^(a-terra-e-o-solo|camada-de-ozonio|ciclo-da-agua|clima-e-tempo|composicao-do-ar-e-efeito-estufa|consumo-consciente-e-reciclagem|estrutura-da-terra|placas-tectonicas-terremotos-e-vulcoes|rochas-e-fosseis)$/', 'out' => '/^$/',
            'blurb' => 'A Terra e o solo, Ciclo da água, Consumo e reciclagem, Estrutura da Terra, Rochas e fósseis, Ar e efeito estufa, Camada de ozônio, Placas tectônicas, Clima e tempo.'),
    );
}

function topic_defs_science_se() {
    return array(
        'matter' => array('name' => 'Materia, ämnen och kemiska reaktioner', 'in' => '/^(amnen-och-separationsmetoder|atombyggnad-och-kemisk-bindning|atomer-och-periodiska-systemet|blandningar-och-losningar|densitet-och-tryck|instrumentell-analys|kemisk-jamvikt|kemiska-reaktioner-och-formler|kolforeningar-och-organisk-kemi|losningar-och-koncentration|losningar-syror-och-baser|luft-och-forbranning|material-och-egenskaper|metaller-och-korrosion|organisk-kemi-och-energi|partikelmodellen-och-vatten|plaster-och-material|reaktionshastighet-och-mekanismer|redox-och-elektrokemi|substansmangd-och-stokiometri|syra-basjamvikt-och-buffert|syror-baser-och-ph|syror-baser-och-titrering|tryck-och-gaser|vardagskemikalier|vatten-is-och-anga)$/', 'out' => '/^$/',
            'blurb' => 'Material, Vatten och is, Blandningar, Partikelmodellen, Luft och eld, Syror och baser, Vardagskemikalier, Densitet och tryck, Separation, Atomer, Reaktioner, Metaller, Organisk kemi, Plaster.'),
        'forces-and-motion' => array('name' => 'Krafter och rörelse', 'in' => '/^(kastrorelse-och-partiklar-i-falt|krafter-och-impuls|krafter-och-newtons-lagar|krafter-och-rorelse|rorelse-och-acceleration|rorelse-och-hastighet|svangningar-och-cirkular-rorelse|tyngdkraft-friktion-och-balans)$/', 'out' => '/^$/',
            'blurb' => 'Kraft och balans, Krafter, Rörelse, Newtons lagar, Kinematik, Krafter och impuls, Svängningar, Kaströrelse.'),
        'energy' => array('name' => 'Energi, elektricitet och strålning', 'in' => '/^(branslen-och-energi|elektricitet-och-elektriska-falt|elektricitet-och-ohms-lag|elektriska-kretsar|elektromagnetisk-induktion|energi-och-arbete|energi-och-energikallor|energi-och-energiomvandlingar|karnfysik-och-stralning|magnetism-och-elektromagnetism|relativitet-och-kvantfysik|stralning-och-karnenergi|termokemi-entalpi-och-gibbs)$/', 'out' => '/^$/',
            'blurb' => 'Elkretsar, Energi, Ohms lag, Magnetism, Strålning, Bränslen, Elektricitet, Kärnfysik, Induktion, Modern fysik, Termokemi.'),
        'waves-and-light' => array('name' => 'Ljus, ljud och vågor', 'in' => '/^(ljus-och-ljud|ljusets-brytning-och-ljud|vagor-interferens-och-diffraktion)$/', 'out' => '/^$/',
            'blurb' => 'Ljus och ljud, Vågor.'),
        'living-things-and-ecosystems' => array('name' => 'Människokroppen, organismer och ekosystem', 'in' => '/^(arstiderna|arter-och-djurgrupper|biologisk-mangfald-och-ekosystemtjanster|bioteknik-och-gentekniska-metoder|cellen-och-mikroskopet|celler-och-virus|djurs-beteende|ekosystem-i-narmiljon|ekosystem-och-kretslopp|ekosystemens-struktur-och-barkraft|evolution-och-livets-uppkomst|evolution-och-naturligt-urval|fotosyntes-cellandning-och-membrantransport|fotosyntes-och-cellandning|genetik-dna-och-genteknik|genetik-och-proteinsyntes|halsa-och-levnadsvanor|immunsystemet-och-infektioner|kost-och-halsa|kroppen-och-sinnena|kroppens-organsystem|livets-kemi|livets-utveckling|mangfald-och-hallbarhet|matsmaltning-blod-och-andning|naringskedjor|nerv-och-hormonsystemet|nervsystem-hormoner-och-stress|organsystem-och-halsa|pubertet-och-fortplantning|sexualitet-och-reproduktion|systematik-och-organismgrupper|vaxter-och-svampar|virus-bakterier-och-antibiotika)$/', 'out' => '/^$/',
            'blurb' => 'Årstiderna, Kroppen och sinnena, Växter och svampar, Näringskedjor, Hälsa, Ekosystem, Djurgrupper, Fotosyntes, Organsystem, Kost och hälsa, Pubertet, Evolution, Cellen, Smittor.'),
        'earth-and-space' => array('name' => 'Jorden, solsystemet och universum', 'in' => '/^(dag-natt-och-solsystemet|solsystemet-och-arstiderna|universum|universum-och-spektra)$/', 'out' => '/^$/',
            'blurb' => 'Solsystemet, Universum, Astrofysik.'),
        'earths-systems' => array('name' => 'Väder, klimat och jordens resurser', 'in' => '/^(manniskans-paverkan-pa-ekosystem|ravaror-och-atervinning|sortera-och-atervinna|vader-och-vind|vatten-och-luft|vaxthuseffekten-och-klimatet)$/', 'out' => '/^$/',
            'blurb' => 'Återvinning, Väder, Råvaror, Vatten och luft, Klimatet, Människans påverkan.'),
        'working-scientifically' => array('name' => 'Naturvetenskapliga undersökningar', 'in' => '/^(undersokningar-och-experiment)$/', 'out' => '/^$/',
            'blurb' => 'Undersökningar.'),
    );
}
function topic_defs_th() {
    $nb = 'fraction|decimal|percent|integer|polynom|rational|real-number|algebra';
    return array(
        'whole-numbers' => array('name' => 'จำนวนนับและค่าประจำหลัก',
            'in' => '/^(numbers|counting|comparing|place-value|odd-and-even|rounding|estimat)/', 'out' => '/' . $nb . '|principle/',
            'blurb' => 'การอ่าน เขียน เปรียบเทียบ และเรียงลำดับจำนวน หลักและค่าประจำหลัก จำนวนคู่ จำนวนคี่ และการปัดเศษ ตั้งแต่จำนวนไม่เกิน 100 จนถึงจำนวนที่มากกว่า 100,000'),
        'addition-and-subtraction' => array('name' => 'การบวกและการลบ',
            'in' => '/addition|subtraction/', 'out' => '/' . $nb . '/',
            'blurb' => 'การบวกและการลบจำนวนนับ การตั้งหลักบวกและลบ การทดและการกระจาย โจทย์ปัญหาการบวกและการลบ และการหาตัวไม่ทราบค่า'),
        'multiplication-and-division' => array('name' => 'การคูณและการหาร',
            'in' => '/multiplication|division|mixed-operations|factors|multiples|order-of-operations|times-tables|gcf|lcm/', 'out' => '/' . $nb . '/',
            'blurb' => 'สูตรคูณ การคูณและการหารจำนวนนับ การหารยาว การหารที่มีเศษ การบวก ลบ คูณ หารระคน ตัวประกอบ ห.ร.ม. และ ค.ร.น.'),
        'fractions-and-decimals' => array('name' => 'เศษส่วน ทศนิยม และร้อยละ',
            'in' => '/fraction|decimal|percent|interest|(^|-)ratios?(-|$)/', 'out' => '/algebraic-fraction|trigonometr/',
            'blurb' => 'เศษส่วน เศษส่วนที่เท่ากัน การบวก ลบ คูณ หารเศษส่วน ทศนิยม การดำเนินการของทศนิยม อัตราส่วนและร้อยละ'),
        'geometry' => array('name' => 'เรขาคณิต',
            'in' => '/lines|rays|angles|shapes|rectangles|triangles|quadrilateral|circles|solids|prisms|pyramid|symmetry|transformation|congruen|similar|pythagor|parallel|construct|vector|polygon/', 'out' => '/area|perimeter|volume/',
            'blurb' => 'รูปเรขาคณิตสองมิติและสามมิติ เส้นตรง รังสี ส่วนของเส้นตรง มุม รูปสี่เหลี่ยมมุมฉาก รูปสามเหลี่ยม วงกลม เส้นขนาน และการแปลงทางเรขาคณิต'),
        'measurement' => array('name' => 'การวัด เวลา และเงิน',
            'in' => '/time|length|mass|weigh|capacity|money|perimeter|area|volume|calendar|measur/', 'out' => '/interest|statistic/',
            'blurb' => 'ความยาว น้ำหนัก ปริมาตรและความจุ เวลา เงิน ความยาวรอบรูป พื้นที่ และปริมาตร'),
        'data' => array('name' => 'สถิติและความน่าจะเป็น',
            'in' => '/chart|graph|table|statistic|probabil|data|box-plot|counting-principle|permutation|normal-distribution/', 'out' => '/linear|quadratic|function/',
            'blurb' => 'การอ่านและเขียนแผนภูมิรูปภาพ แผนภูมิแท่ง ตาราง แผนภูมิรูปวงกลม กราฟเส้น การนำเสนอข้อมูล และความน่าจะเป็น'),
        'algebra' => array('name' => 'พีชคณิต สมการ และอสมการ',
            'in' => '/algebra|equation|inequalit|polynom|expression|factor(ing|is)|pattern|linear-relation|^sets$|^logic$|matri|complex|sequence/', 'out' => '/^$/',
            'blurb' => 'แบบรูป นิพจน์ สมการเชิงเส้นตัวแปรเดียว อสมการ พหุนาม การแยกตัวประกอบ และสมการกำลังสอง'),
        'integers' => array('name' => 'จำนวนเต็ม เลขยกกำลัง และจำนวนจริง',
            'in' => '/integer|exponent|power|real-number|square-root|rational-number|radical/', 'out' => '/exponential/',
            'blurb' => 'จำนวนเต็มบวก จำนวนเต็มลบ และศูนย์ เลขยกกำลัง สัญกรณ์วิทยาศาสตร์ จำนวนตรรกยะ จำนวนอตรรกยะ และรากที่สอง'),
        'functions' => array('name' => 'ฟังก์ชันและกราฟ',
            'in' => '/function|logarithm/', 'out' => '/trigonometr/',
            'blurb' => 'ความสัมพันธ์และฟังก์ชัน โดเมนและเรนจ์ ฟังก์ชันเชิงเส้น ฟังก์ชันกำลังสอง ฟังก์ชันเอกซ์โพเนนเชียล และลอการิทึม'),
        'trigonometry' => array('name' => 'ตรีโกณมิติ',
            'in' => '/trigonometr|law-of-sines/', 'out' => '/^$/',
            'blurb' => 'อัตราส่วนตรีโกณมิติ มุม 30° 45° 60° ฟังก์ชันตรีโกณมิติ เรเดียน เอกลักษณ์ตรีโกณมิติ กฎของไซน์และโคไซน์'),
        'calculus' => array('name' => 'แคลคูลัสเบื้องต้น',
            'in' => '/limit|derivative|integral/', 'out' => '/^$/',
            'blurb' => 'ลิมิตและความต่อเนื่อง อนุพันธ์ของฟังก์ชันพหุนาม เส้นสัมผัส ค่าสูงสุดต่ำสุด ปริพันธ์ และพื้นที่ใต้โค้ง'),
    );
}

function topic_defs_vn() {
    return array(
        'so-va-cau-tao-so' => array('name' => 'Số và cấu tạo số',
            'in' => '/^(cac-so-tu-0-den-10|nhieu-hon-it-hon-bang-nhau|so-sanh-so|may-va-may|cac-so-co-hai-chu-so|so-sanh-so-co-hai-chu-so|cac-so-trong-pham-vi-1000|cac-so-den-10-000|cac-so-den-100-000|so-co-nhieu-chu-so-hang-va-lop|so-sanh-va-lam-tron-so-co-nhieu-chu-so|tap-hop-cac-so-tu-nhien|phep-tinh-voi-so-tu-nhien-luy-thua|tap-hop-va-cac-phep-toan-tren-tap-hop|menh-de)$/', 'out' => '/^$/',
            'blurb' => 'Đọc, viết, đếm, so sánh và xếp thứ tự các số, hàng và lớp, làm tròn số, từ các số đến 10 ở lớp 1 đến các số có nhiều chữ số ở lớp 4.'),
        'cong-va-tru' => array('name' => 'Phép cộng và phép trừ',
            'in' => '/^(phep-cong-trong-pham-vi-10|phep-tru-trong-pham-vi-10|luyen-tap-cong-tru-trong-pham-vi-10|phep-cong-phep-tru-khong-nho-trong-pham-vi-100|so-hang-tong-so-bi-tru-so-tru-hieu|phep-cong-qua-10-trong-pham-vi-20|phep-tru-qua-10-trong-pham-vi-20|phep-cong-co-nho-trong-pham-vi-100|phep-tru-co-nho-trong-pham-vi-100|phep-cong-phep-tru-trong-pham-vi-1000|tim-thanh-phan-trong-phep-cong-phep-tru|cong-tru-nhan-chia-trong-pham-vi-10-000|cong-tru-trong-pham-vi-100-000)$/', 'out' => '/^$/',
            'blurb' => 'Cộng, trừ trong phạm vi 10, 20, 100, 1000 và 100 000, cộng trừ có nhớ, đặt tính rồi tính và tìm thành phần chưa biết.'),
        'nhan-va-chia' => array('name' => 'Phép nhân và phép chia',
            'in' => '/^(phep-nhan-bang-nhan-2-bang-nhan-5|phep-chia-bang-chia-2-bang-chia-5|bang-nhan-3-4-bang-chia-3-4|bang-nhan-6-7-8-9-bang-chia-6-7-8-9|tim-thanh-phan-trong-phep-nhan-phep-chia|nhan-so-co-hai-chu-so-voi-so-co-mot-chu-so|gap-len-giam-di-mot-so-lan|phep-chia-het-phep-chia-co-du|nhan-chia-so-co-ba-chu-so-voi-so-co-mot-chu-so|cong-tru-nhan-chia-trong-pham-vi-10-000|nhan-chia-trong-pham-vi-100-000|nhan-voi-so-co-mot-chu-so-va-nhan-voi-10-100-1000|nhan-voi-so-co-hai-chu-so|chia-cho-so-co-mot-chu-so-va-hai-chu-so|dau-hieu-chia-het|so-nguyen-to-uoc-va-boi|uoc-chung-lon-nhat-boi-chung-nho-nhat)$/', 'out' => '/^$/',
            'blurb' => 'Bảng nhân, bảng chia từ 2 đến 9, nhân chia với số có một và hai chữ số, phép chia có dư, gấp lên và giảm đi một số lần.'),
        'phan-so-so-thap-phan' => array('name' => 'Phân số, số thập phân và tỉ số phần trăm',
            'in' => '/^(mot-phan-may|phan-so-tinh-chat-co-ban-rut-gon|quy-dong-mau-so-so-sanh-phan-so|phep-cong-phep-tru-phan-so|phep-nhan-phep-chia-phan-so|phan-so-thap-phan-hon-so|so-thap-phan|so-sanh-lam-tron-so-thap-phan|cong-tru-so-thap-phan|nhan-so-thap-phan|chia-so-thap-phan|ti-so-phan-tram|phan-so|phep-tinh-voi-phan-so|so-thap-phan-ti-so-phan-tram)$/', 'out' => '/^$/',
            'blurb' => 'Một phần mấy, phân số, rút gọn và quy đồng, bốn phép tính với phân số, hỗn số, số thập phân và các phép tính, tỉ số phần trăm.'),
        'bai-toan-co-loi-van' => array('name' => 'Giải bài toán có lời văn',
            'in' => '/^(bai-toan-ve-nhieu-hon-it-hon|bai-toan-giai-bang-hai-buoc-tinh|so-sanh-so-lon-gap-may-lan-so-be|gap-len-giam-di-mot-so-lan|tim-hai-so-khi-biet-tong-va-hieu|tim-hai-so-biet-tong-hieu-va-ti-so|ti-so-ti-le-ban-do)$/', 'out' => '/^$/',
            'blurb' => 'Bài toán nhiều hơn, ít hơn, bài toán hai bước tính, gấp và giảm một số lần, tìm hai số khi biết tổng và hiệu, tổng (hiệu) và tỉ số, tỉ lệ bản đồ.'),
        'bieu-thuc-va-tinh-chat' => array('name' => 'Biểu thức và tính chất phép tính',
            'in' => '/^(bieu-thuc-so|tinh-chat-phep-cong-phep-nhan-tinh-thuan-tien|tim-thanh-phan-trong-phep-cong-phep-tru|tim-thanh-phan-trong-phep-nhan-phep-chia)$/', 'out' => '/^$/',
            'blurb' => 'Tính giá trị biểu thức, thứ tự thực hiện phép tính, tìm thành phần chưa biết, tính chất giao hoán, kết hợp và tính thuận tiện.'),
        'do-luong' => array('name' => 'Đo lường',
            'in' => '/^(do-do-dai-xang-ti-met|xem-gio-dung-va-cac-ngay-trong-tuan|ki-lo-gam-va-lit|ngay-gio-gio-phut-ngay-thang|met-ki-lo-met|tien-viet-nam|mi-li-met-gam-mi-li-lit-nhiet-do|chu-vi-va-dien-tich|xem-dong-ho-thang-nam|tien-viet-nam-den-100-000-dong|yen-ta-tan|de-xi-met-vuong-met-vuong-mi-li-met-vuong|giay-the-ki|viet-so-do-duoi-dang-so-thap-phan-hec-ta|the-tich-don-vi-do-the-tich|so-do-thoi-gian-cong-tru-nhan-chia|van-toc-quang-duong-thoi-gian|dien-tich-the-tich-hinh-hop-chu-nhat-hinh-lap-phuong|hinh-tam-giac-dien-tich-hinh-tam-giac|hinh-thang-dien-tich-hinh-thang|duong-tron-chu-vi-dien-tich-hinh-tron|hinh-phang-trong-thuc-tien|hinh-hop-chu-nhat-lang-tru-dung|hinh-chop-tam-giac-deu-hinh-chop-tu-giac-deu|do-dai-cung-tron-dien-tich-hinh-quat|hinh-tru-hinh-non-hinh-cau)$/', 'out' => '/^$/',
            'blurb' => 'Độ dài, khối lượng, dung tích, nhiệt độ, thời gian, tiền Việt Nam, chu vi, diện tích, thể tích và vận tốc.'),
        'hinh-hoc' => array('name' => 'Hình học',
            'in' => '/^(hinh-phang|khoi-lap-phuong-khoi-hop-chu-nhat-va-vi-tri|diem-doan-thang-duong-gap-khuc-hinh-tu-giac|khoi-tru-khoi-cau|trung-diem-hinh-tron-goc-vuong|goc-nhon-goc-tu-goc-bet-do-goc|duong-thang-vuong-goc-song-song-hinh-binh-hanh-hinh-thoi|hinh-tam-giac-dien-tich-hinh-tam-giac|hinh-thang-dien-tich-hinh-thang|duong-tron-chu-vi-dien-tich-hinh-tron|dien-tich-the-tich-hinh-hop-chu-nhat-hinh-lap-phuong|diem-duong-thang-tia-doan-thang|goc|hinh-co-truc-doi-xung-tam-doi-xung|hinh-phang-trong-thuc-tien|goc-va-duong-thang-song-song|tam-giac-bang-nhau|tam-giac-can-duong-trung-truc|quan-he-giua-cac-yeu-to-trong-tam-giac|hinh-hop-chu-nhat-lang-tru-dung|tu-giac|dinh-li-thales-duong-trung-binh|tam-giac-dong-dang|dinh-li-pythagore|hinh-chop-tam-giac-deu-hinh-chop-tu-giac-deu|duong-tron-vi-tri-tuong-doi-tiep-tuyen|do-dai-cung-tron-dien-tich-hinh-quat|goc-noi-tiep-tu-giac-noi-tiep|hinh-tru-hinh-non-hinh-cau|he-thuc-luong-trong-tam-giac|vecto-tong-hieu-tich-voi-mot-so|tich-vo-huong-cua-hai-vecto|toa-do-va-phuong-trinh-duong-thang|duong-tron-va-ba-duong-conic|quan-he-song-song-trong-khong-gian|quan-he-vuong-goc-trong-khong-gian|vecto-va-cac-phep-toan-trong-khong-gian|he-truc-toa-do-trong-khong-gian|phuong-trinh-mat-phang|phuong-trinh-duong-thang-va-mat-cau)$/', 'out' => '/^$/',
            'blurb' => 'Hình phẳng và khối, điểm, đoạn thẳng, góc vuông, góc nhọn, góc tù, đo góc, đường thẳng song song và vuông góc, hình bình hành, hình thoi, hình tam giác, hình thang, hình tròn.'),
        'thong-ke-va-xac-suat' => array('name' => 'Thống kê và xác suất',
            'in' => '/^(bieu-do-tranh-va-kha-nang-xay-ra|bang-so-lieu-kha-nang-xay-ra|day-so-lieu-bieu-do-cot|so-trung-binh-cong|bieu-do-hinh-quat-tron-ti-so-xuat-hien|du-lieu-va-bieu-do|xac-suat-thuc-nghiem|bieu-do-hinh-quat-va-bieu-do-doan-thang|bien-co-va-xac-suat-cua-bien-co|xac-suat-cua-bien-co|tan-so-va-tan-so-tuong-doi|xac-suat-cua-bien-co-trong-mot-so-mo-hinh|cac-so-dac-trung-cua-mau-so-lieu|quy-tac-dem-hoan-vi-chinh-hop-to-hop|nhi-thuc-newton|xac-suat-co-dien|mau-so-lieu-ghep-nhom|quy-tac-cong-va-quy-tac-nhan-xac-suat|khoang-bien-thien-khoang-tu-phan-vi-do-lech-chuan|xac-suat-co-dieu-kien|cong-thuc-xac-suat-toan-phan-va-bayes)$/', 'out' => '/^$/',
            'blurb' => 'Biểu đồ tranh, bảng số liệu, dãy số liệu, biểu đồ cột, biểu đồ hình quạt tròn, số trung bình cộng và khả năng xảy ra của một sự kiện.'),
        'so-nguyen-so-thuc-luy-thua' => array('name' => 'Số nguyên, số hữu tỉ, số thực, lũy thừa và căn',
            'in' => '/^(so-nguyen|phep-tinh-voi-so-nguyen|so-huu-ti|phep-tinh-voi-so-huu-ti|so-thuc-can-bac-hai|can-bac-hai-va-can-bac-ba|bien-doi-don-gian-bieu-thuc-chua-can|luy-thua-va-logarit)$/', 'out' => '/^$/',
            'blurb' => 'Số nguyên, số hữu tỉ, số thực và các phép tính, căn bậc hai, căn bậc ba, lũy thừa với số mũ thực và lôgarit.'),
        'ti-le-va-ti-le-thuc' => array('name' => 'Tỉ lệ thức và đại lượng tỉ lệ',
            'in' => '/^(ti-le-thuc-day-ti-so-bang-nhau|dai-luong-ti-le-thuan-ti-le-nghich)$/', 'out' => '/^$/',
            'blurb' => 'Tỉ lệ thức, dãy tỉ số bằng nhau, đại lượng tỉ lệ thuận và tỉ lệ nghịch.'),
        'bieu-thuc-dai-so-va-phuong-trinh' => array('name' => 'Biểu thức đại số, phương trình và bất phương trình',
            'in' => '/^(bieu-thuc-dai-so-da-thuc-mot-bien|phep-tinh-voi-da-thuc-mot-bien|don-thuc-va-da-thuc-nhieu-bien|phep-tinh-voi-da-thuc-nhieu-bien|hang-dang-thuc-dang-nho|phan-tich-da-thuc-thanh-nhan-tu|phan-thuc-dai-so|phuong-trinh-bac-nhat-mot-an|he-hai-phuong-trinh-bac-nhat-hai-an|giai-bai-toan-bang-cach-lap-he-phuong-trinh|phuong-trinh-quy-ve-phuong-trinh-bac-nhat|bat-phuong-trinh-bac-nhat-mot-an|phuong-trinh-bac-hai-dinh-li-viete|bat-phuong-trinh-bac-nhat-hai-an|dau-tam-thuc-bac-hai-bat-phuong-trinh-bac-hai)$/', 'out' => '/^$/',
            'blurb' => 'Đa thức, hằng đẳng thức, phân tích thành nhân tử, phân thức, phương trình và hệ phương trình bậc nhất, phương trình bậc hai, bất phương trình.'),
        'ham-so-va-do-thi' => array('name' => 'Hàm số và đồ thị',
            'in' => '/^(ham-so-bac-nhat-va-do-thi|ham-so-y-ax2|ham-so-bac-hai-va-do-thi|ham-so-mu-ham-so-logarit-phuong-trinh-mu)$/', 'out' => '/^$/',
            'blurb' => 'Hàm số bậc nhất, hàm số y = ax², hàm số bậc hai, hàm số mũ và hàm số lôgarit cùng đồ thị của chúng.'),
        'luong-giac' => array('name' => 'Lượng giác',
            'in' => '/^(ti-so-luong-giac-cua-goc-nhon|he-thuc-giua-canh-va-goc-cua-tam-giac-vuong|he-thuc-luong-trong-tam-giac|goc-luong-giac-va-gia-tri-luong-giac|cong-thuc-luong-giac|ham-so-luong-giac-va-phuong-trinh-luong-giac)$/', 'out' => '/^$/',
            'blurb' => 'Tỉ số lượng giác của góc nhọn, hệ thức lượng trong tam giác, góc lượng giác, công thức lượng giác, hàm số và phương trình lượng giác.'),
        'day-so-cap-so' => array('name' => 'Dãy số, cấp số cộng và cấp số nhân',
            'in' => '/^(day-so-cap-so-cong|cap-so-nhan)$/', 'out' => '/^$/',
            'blurb' => 'Dãy số, cấp số cộng, cấp số nhân, số hạng tổng quát và tổng n số hạng đầu.'),
        'giai-tich' => array('name' => 'Giải tích: giới hạn, đạo hàm và tích phân',
            'in' => '/^(gioi-han-cua-day-so-va-ham-so|ham-so-lien-tuc|dao-ham|tinh-don-dieu-va-cuc-tri-cua-ham-so|gia-tri-lon-nhat-gia-tri-nho-nhat-cua-ham-so|duong-tiem-can-cua-do-thi-ham-so|khao-sat-su-bien-thien-va-ve-do-thi-ham-so|nguyen-ham|tich-phan|ung-dung-hinh-hoc-cua-tich-phan)$/', 'out' => '/^$/',
            'blurb' => 'Giới hạn, hàm số liên tục, đạo hàm và ứng dụng (đơn điệu, cực trị, tiệm cận, khảo sát), nguyên hàm, tích phân và ứng dụng.'),
    );
}

function topic_defs_nl() {
    return array(
        'getallen' => array('name' => 'Getallen', 'in' => '/getallen|schatten-en-afronden|^(tellen-tot-10|meer-minder-evenveel|eerste-tweede-derde|splitsen-tot-10|rekenvolgorde|machten-en-wortels|wetenschappelijke-notatie)$/', 'out' => '/^$/',
            'blurb' => 'Tellen, getallen lezen, schrijven, splitsen en ordenen, plaatswaarde, de getallenlijn, grote getallen, afronden en schatten, negatieve getallen, machten en wortels.'),
        'optellen-en-aftrekken' => array('name' => 'Optellen en aftrekken', 'in' => '/optellen|^erbij-en-eraf$/', 'out' => '/^$/',
            'blurb' => 'Erbij en eraf, sommen over het tiental, rijgen en splitsen, handig rekenen met 9 en 99, cijferend optellen en aftrekken en verhaaltjessommen.'),
        'vermenigvuldigen-en-delen' => array('name' => 'Vermenigvuldigen en delen', 'in' => '/^(tafels|vermenigvuldigen|delen|staartdelen|eerlijk-verdelen)$/', 'out' => '/^$/',
            'blurb' => 'Eerlijk verdelen, de tafels, keersommen en deelsommen, delen met rest, keer 10 en 100, splitsen, cijferend vermenigvuldigen en staartdelen.'),
        'breuken-kommagetallen-en-procenten' => array('name' => 'Breuken, kommagetallen en procenten', 'in' => '/^(breuken|kommagetallen|procenten|rekenen-met-breuken|procentuele-verandering)$/', 'out' => '/^$/',
            'blurb' => 'Breuken als deel van een geheel, gelijkwaardige breuken, rekenen met breuken, kommagetallen tot duizendsten, procenten, korting, btw en de groeifactor.'),
        'verhoudingen' => array('name' => 'Verhoudingen', 'in' => '/^(verhoudingen|verhoudingen-en-schaal|evenredigheid)$/', 'out' => '/^$/',
            'blurb' => 'De verhoudingstabel, recepten, prijs per stuk, snelheid, schaal op een kaart en recht en omgekeerd evenredig.'),
        'algebra' => array('name' => 'Algebra en vergelijkingen', 'in' => '/^(letterrekenen|lineaire-vergelijkingen|merkwaardige-producten|ontbinden-in-factoren|kwadratische-vergelijkingen|stelsels-van-vergelijkingen|ongelijkheden|formules-herleiden|vergelijkingen-en-ongelijkheden)$/', 'out' => '/^$/',
            'blurb' => 'Rekenen met letters, haakjes wegwerken, merkwaardige producten, ontbinden in factoren, lineaire en kwadratische vergelijkingen, stelsels, ongelijkheden, formules herleiden en de abc-formule.'),
        'verbanden-en-grafieken' => array('name' => 'Verbanden, formules en grafieken', 'in' => '/^(patronen|assenstelsel|formules-en-grafieken|lineaire-verbanden|parabolen|exponentiele-groei|lineaire-en-exponentiele-verbanden|machtsverbanden-en-logaritmen|functies-en-transformaties|exponentiele-functies-en-logaritmen)$/', 'out' => '/^$/',
            'blurb' => 'Patronen, het assenstelsel, formules en tabellen, lineaire verbanden met y = ax + b, parabolen, exponentiële groei, machtsverbanden, logaritmen en transformaties van functies.'),
        'differentieren-en-integreren' => array('name' => 'Differentiëren en integreren', 'in' => '/^(veranderingen-en-afgeleide|differentieren|raaklijnen-en-extremen|integreren-en-oppervlakte)$/', 'out' => '/^$/',
            'blurb' => 'Het differentiequotiënt, de afgeleide en rekenregels, raaklijnen, toppen en extreme waarden, primitieven, integralen en oppervlakte.'),
        'goniometrie' => array('name' => 'Goniometrie', 'in' => '/^(sinus-cosinus-en-tangens|goniometrische-functies|goniometrische-vergelijkingen)$/', 'out' => '/^$/',
            'blurb' => 'Sinus, cosinus en tangens in een rechthoekige driehoek, radialen en de eenheidscirkel, sinusoïden en goniometrische vergelijkingen.'),
        'meten-tijd-en-geld' => array('name' => 'Meten, tijd en geld', 'in' => '/^(geld|klokkijken|tijd|meten|maten-omrekenen|omtrek-en-oppervlakte|oppervlakte-en-inhoud|meten-en-vergelijken|de-dag-en-de-week|inhoud-en-ruimtefiguren|cirkels|inhoud-van-prisma-en-cilinder)$/', 'out' => '/^$/',
            'blurb' => 'Vergelijken en meten, geld, klokkijken en tijdsduur, het metriek stelsel, omtrek, oppervlakte en inhoud, cirkels, prisma en cilinder.'),
        'meetkunde' => array('name' => 'Meetkunde', 'in' => '/^(vormen-en-figuren|hoeken-en-figuren|vormen-herkennen|waar-is-het|hoeken|stelling-van-pythagoras|sinus-cosinus-en-tangens|gelijkvormigheid|vectoren-en-hoeken|lijnen-en-cirkels)$/', 'out' => '/^$/',
            'blurb' => 'Vormen en plaatswoorden, vlakke en ruimtelijke figuren, hoeken, de stelling van Pythagoras, gelijkvormigheid, sinus, cosinus en tangens, vectoren en cirkels met coördinaten.'),
        'tabellen-en-grafieken' => array('name' => 'Data, statistiek en kans', 'in' => '/^(tabellen-en-grafieken|sorteren-en-tellen|gemiddelde-mediaan-en-modus|kansen|kwartielen-en-boxplots|telproblemen|centrum-en-spreiding|kansrekening|binomiale-verdeling|normale-verdeling)$/', 'out' => '/^$/',
            'blurb' => 'Sorteren en tellen, staafdiagrammen en tabellen, gemiddelde, mediaan en modus, kansen, kwartielen en boxplots, telproblemen, standaardafwijking, de binomiale en de normale verdeling.'),
    );
}
function topic_defs_science_nl() {
    return array(
        'living-things-and-ecosystems' => array('name' => 'Planten, dieren en het menselijk lichaam', 'in' => '/^(dieren-en-hun-jongen|dieren-in-nederland|dieren-in-belgie|fossielen-en-evolutie|het-menselijk-lichaam|lichaam-en-zintuigen|planten|voedselketens|voortplanting-en-erfelijkheid|dieren-om-ons-heen|mijn-lichaam|cellen-en-de-microscoop|ordenen-van-organismen|ecosystemen-en-voedselwebben|voeding-en-vertering|bloedsomloop-en-ademhaling|zintuigen-en-zenuwstelsel|erfelijkheid-en-dna|evolutie|dna-en-eiwitsynthese|genetica-en-kruisingen|stofwisseling-en-enzymen|ecologie-en-populaties|homeostase-en-hormonen|zenuwstelsel-en-zintuigen|afweer-en-immuunsysteem)$/', 'out' => '/^$/',
            'blurb' => 'Planten, dieren en hun jongen, je lichaam en zintuigen, cellen, ordenen van organismen, ecosystemen en voedselketens, organen, erfelijkheid en evolutie.'),
        'matter' => array('name' => 'Materialen en stoffen', 'in' => '/^(materialen|stoffen-en-mengsels|water-ijs-en-waterdamp|drijven-zinken-en-magneten|faseovergangen-en-temperatuur|massa-volume-en-dichtheid|atomen-en-moleculen|chemische-reacties|atoombouw-en-periodiek-systeem|bindingen-en-stofeigenschappen|rekenen-met-de-mol|zuren-en-basen|redoxreacties|reactiesnelheid-en-evenwicht|koolstofchemie-en-polymeren|gassen-en-warmte)$/', 'out' => '/^$/',
            'blurb' => 'Materialen en hun eigenschappen, drijven en zinken, faseovergangen, dichtheid, mengsels, atomen en moleculen en chemische reacties.'),
        'forces-and-motion' => array('name' => 'Krachten, magneten en beweging', 'in' => '/^(eenvoudige-machines|krachten-en-beweging|magneten|snelheid-en-beweging|beweging-en-krachten|cirkelbeweging-en-gravitatie)$/', 'out' => '/^$/',
            'blurb' => 'Magneten, hefbomen, katrollen en tandwielen, zwaartekracht, wrijving en luchtweerstand, krachten optellen en snelheid.'),
        'energy' => array('name' => 'Energie en elektriciteit', 'in' => '/^(elektriciteit-en-stroomkringen|energie-en-duurzaamheid|elektrische-schakelingen|energie-en-vermogen|arbeid-en-energie|ioniserende-straling|gassen-en-warmte)$/', 'out' => '/^$/',
            'blurb' => 'Stroomkringen, geleiders en isolatoren, serie en parallel, spanning en stroom, vermogen, rendement en duurzame energie.'),
        'waves-and-light' => array('name' => 'Licht en geluid', 'in' => '/^(geluid|licht-en-schaduw|licht-en-spiegels|geluid-en-trillingen|trillingen-en-golven)$/', 'out' => '/^$/',
            'blurb' => 'Licht en schaduw, spiegels en kleuren, geluid en trillingen, frequentie en decibel.'),
        'earth-and-space' => array('name' => 'Aarde, weer en heelal', 'in' => '/^(aarde-zon-en-maan|het-zonnestelsel|seizoenen-en-weer|het-weer-en-wat-je-aantrekt)$/', 'out' => '/^$/',
            'blurb' => 'Het weer en de seizoenen, dag en nacht, de schijngestalten van de maan en het zonnestelsel.'),
        'earths-systems' => array('name' => 'Water, klimaat en milieu', 'in' => '/^(klimaat-en-milieu|seizoenen-en-weer|water-in-nederland)$/', 'out' => '/^$/',
            'blurb' => 'De waterkringloop, dijken, polders en de Deltawerken, weer en klimaat, het broeikaseffect en afval scheiden.'),
        'engineering-design' => array('name' => 'Techniek', 'in' => '/^(eenvoudige-machines|techniek-en-uitvindingen)$/', 'out' => '/^$/',
            'blurb' => 'Eenvoudige machines, het ontwerpproces, sterke constructies en uitvindingen.'),
    );
}

function topic_defs_pl() {
    return array(
        'liczby' => array('name' => 'Liczby i system dziesiątkowy', 'in' => '/^(liczby-do-20|liczby-do-100|liczby-do-1000|liczby-naturalne|system-rzymski)$/', 'out' => '/^$/',
            'blurb' => 'Liczenie, zapis i porównywanie liczb, dziesiątki i jedności, oś liczbowa, liczby wielocyfrowe, zaokrąglanie i system rzymski.'),
        'dodawanie-i-odejmowanie' => array('name' => 'Dodawanie i odejmowanie', 'in' => '/^(dodawanie-i-odejmowanie-do-(10|20|100|1000)|dzialania-pisemne|zadania-tekstowe)$/', 'out' => '/^$/',
            'blurb' => 'Dodawanie i odejmowanie w zakresie 10, 20, 100 i 1000, przekraczanie progu dziesiątkowego, działania pisemne i zadania z treścią.'),
        'mnozenie-i-dzielenie' => array('name' => 'Mnożenie i dzielenie', 'in' => '/^(mnozenie-i-dzielenie|tabliczka-mnozenia|dzielenie|kolejnosc-wykonywania-dzialan|dzielniki-i-wielokrotnosci)$/', 'out' => '/^$/',
            'blurb' => 'Tabliczka mnożenia, dzielenie z resztą, kolejność wykonywania działań, dzielniki, wielokrotności i liczby pierwsze.'),
        'ulamki-i-procenty' => array('name' => 'Ułamki i procenty', 'in' => '/^(ulamki-zwykle|ulamki-dziesietne|dzialania-na-ulamkach-zwyklych|dzielenie-ulamkow|ulamki-zwykle-i-dziesietne|procenty|procenty-w-praktyce)$/', 'out' => '/^$/',
            'blurb' => 'Ułamki zwykłe i dziesiętne, skracanie i rozszerzanie, działania na ułamkach, zamiana ułamków, procenty, obniżki, podwyżki i lokaty.'),
        'liczby-calkowite-potegi-i-pierwiastki' => array('name' => 'Liczby wymierne i rzeczywiste, potęgi i pierwiastki', 'in' => '/^(liczby-calkowite|dzialania-na-liczbach-calkowitych|potegi|pierwiastki|notacja-wykladnicza|liczby-wymierne-i-rozwiniecia-dziesietne|liczby-rzeczywiste|logarytmy|przedzialy-i-wartosc-bezwzgledna)$/', 'out' => '/^$/',
            'blurb' => 'Liczby ujemne, liczby wymierne i rozwinięcia dziesiętne, potęgi, pierwiastki, notacja wykładnicza, logarytmy, przedziały i wartość bezwzględna.'),
        'wyrazenia-i-rownania' => array('name' => 'Wyrażenia algebraiczne, równania i nierówności', 'in' => '/^(wyrazenia-algebraiczne|rownania|proporcjonalnosc|uklad-wspolrzednych|rownania-w-zadaniach|przeksztalcanie-wzorow|wzory-skroconego-mnozenia|rownania-i-nierownosci-liniowe|uklady-rownan|rownania-i-nierownosci-kwadratowe|wielomiany|wyrazenia-i-rownania-wymierne)$/', 'out' => '/^$/',
            'blurb' => 'Wyrażenia i wzory skróconego mnożenia, równania i nierówności liniowe i kwadratowe, układy równań, wielomiany, wyrażenia wymierne i proporcjonalność.'),
        'funkcje' => array('name' => 'Funkcje', 'in' => '/^(wlasnosci-funkcji|funkcja-liniowa|przeksztalcenia-wykresow-funkcji|funkcja-kwadratowa|funkcja-wykladnicza)$/', 'out' => '/^$/',
            'blurb' => 'Dziedzina, wartości i miejsca zerowe, funkcja liniowa, kwadratowa i wykładnicza, przekształcenia wykresów i zadania optymalizacyjne.'),
        'ciagi' => array('name' => 'Ciągi liczbowe', 'in' => '/^(ciagi-liczbowe|ciag-arytmetyczny|ciag-geometryczny)$/', 'out' => '/^$/',
            'blurb' => 'Wzór ogólny i rekurencyjny, monotoniczność, ciąg arytmetyczny i geometryczny, suma wyrazów i procent składany.'),
        'miary' => array('name' => 'Miary, czas i pieniądze', 'in' => '/^(pieniadze|zegar-i-kalendarz|mierzenie|kalendarz-i-czas|jednostki-dlugosci-i-masy|obwod-i-pole-prostokata|pole-wielokatow|skala-i-plan|predkosc-droga-i-czas)$/', 'out' => '/^$/',
            'blurb' => 'Złote i grosze, zegar i kalendarz, długość, masa i pojemność, obwód i pole, skala i plan oraz prędkość, droga i czas.'),
        'geometria' => array('name' => 'Geometria', 'in' => '/^(figury-geometryczne|figury-i-obwod|katy-i-figury|katy|trojkaty-i-czworokaty|prostopadloscian-i-szescian|graniastoslupy|ostroslupy|twierdzenie-pitagorasa|kolo-i-okrag|symetrie|trojkaty-szczegolne|odcinki-w-ukladzie-wspolrzednych|graniastoslupy-objetosc-i-pole|podobienstwo-i-twierdzenie-talesa|trygonometria-w-trojkacie-prostokatnym|katy-w-okregu-i-wielokaty|pola-figur-plaskich|trygonometria-katy-do-180|geometria-analityczna|stereometria)$/', 'out' => '/^$/',
            'blurb' => 'Figury płaskie, kąty, trójkąty i czworokąty, bryły, koło i okrąg, symetrie, twierdzenie Pitagorasa i Talesa, trygonometria, geometria analityczna i stereometria.'),
        'dane-i-prawdopodobienstwo' => array('name' => 'Dane, statystyka i prawdopodobieństwo', 'in' => '/^(diagramy-i-srednia|statystyka|prawdopodobienstwo|statystyka-opisowa|kombinatoryka|rachunek-prawdopodobienstwa)$/', 'out' => '/^$/',
            'blurb' => 'Tabele i diagramy, średnia, mediana i odchylenie standardowe, kombinatoryka i rachunek prawdopodobieństwa.'),
    );
}
function topic_defs_science_pl() {
    return array(
        'living-things-and-ecosystems' => array('name' => 'Rośliny, zwierzęta i organizm człowieka', 'in' => '/^(rosliny-i-zwierzeta-wokol-nas|moje-cialo-i-zdrowie|zwierzeta-domowe-i-hodowlane|las-i-jego-mieszkancy|rozwoj-roslin-i-zwierzat|rosliny-i-zwierzeta-w-srodowisku|czlowiek-i-zdrowie|ekosystemy-i-lancuchy-pokarmowe|komorka-i-swiat-organizmow|uklady-narzadow-czlowieka|uklad-pokarmowy-i-odzywianie|uklad-krazenia-i-oddechowy|uklad-nerwowy-i-zmysly|genetyka|ewolucja-i-ekologia|chemiczne-podstawy-zycia|budowa-komorki|metabolizm-enzymy-i-oddychanie|dna-kod-genetyczny-i-podzialy-komorki|genetyka-klasyczna-i-dziedziczenie|ekologia-ewolucja-i-ochrona-przyrody)$/', 'out' => '/^$/',
            'blurb' => 'Rośliny i zwierzęta wokół nas, łańcuchy pokarmowe, komórka i metabolizm, układy narządów człowieka, zdrowie, DNA, genetyka, ekologia i ewolucja.'),
        'matter' => array('name' => 'Substancje i chemia', 'in' => '/^(woda-i-jej-stany|substancje-i-ich-wlasciwosci|mieszaniny-i-przemiany-substancji|budowa-atomu-i-uklad-okresowy|tlen-wodor-i-powietrze|kwasy-i-wodorotlenki|sole-i-reakcje-chemiczne|zwiazki-wegla|wiazania-chemiczne|mol-i-stechiometria|roztwory-kwasy-zasady-i-ph|weglowodory|pochodne-weglowodorow-i-zwiazki-w-zywnosci)$/', 'out' => '/^$/',
            'blurb' => 'Stany skupienia, mieszaniny, budowa atomu, wiązania, mol, roztwory i pH, kwasy, sole, węglowodory i ich pochodne.'),
        'forces-and-motion' => array('name' => 'Siły i ruch', 'in' => '/^(sily-i-ruch|ruch-i-predkosc|sily-i-zasady-dynamiki|kinematyka|dynamika-i-zasady-newtona)$/', 'out' => '/^$/',
            'blurb' => 'Rodzaje sił, tarcie, prędkość i przyspieszenie oraz zasady dynamiki Newtona.'),
        'energy' => array('name' => 'Energia i elektryczność', 'in' => '/^(elektrycznosc-i-magnetyzm|praca-moc-i-energia|prad-elektryczny|prad-elektryczny-i-magnetyzm)$/', 'out' => '/^$/',
            'blurb' => 'Obwody elektryczne, magnesy, praca, moc, energia, prawo Ohma i oszczędzanie energii.'),
        'waves-and-light' => array('name' => 'Światło, dźwięk i fale', 'in' => '/^(swiatlo-i-dzwiek|drgania-i-fale|optyka|fale-swiatlo-i-fizyka-jadrowa)$/', 'out' => '/^$/',
            'blurb' => 'Rozchodzenie się światła i dźwięku, drgania i fale, odbicie, załamanie, soczewki i wady wzroku.'),
        'earth-and-space' => array('name' => 'Ziemia, mapa i kosmos', 'in' => '/^(ziemia-w-ukladzie-slonecznym|kierunki-i-orientacja-w-terenie|kontynenty-i-regiony-swiata|mapa-i-ziemia-we-wszechswiecie|grawitacja-i-astronomia)$/', 'out' => '/^$/',
            'blurb' => 'Kierunki i mapa, Układ Słoneczny, ruchy Ziemi, grawitacja, gwiazdy i galaktyki oraz kontynenty świata.'),
        'earths-systems' => array('name' => 'Pogoda, krajobrazy i ochrona przyrody', 'in' => '/^(pory-roku-i-pogoda|pogoda-i-jej-skladniki|krajobrazy-polski|krajobrazy-i-mapa-polski|ochrona-srodowiska|klimat-i-ochrona-przyrody|ochrona-przyrody-i-roznorodnosc|srodowisko-przyrodnicze-polski|ludnosc-i-gospodarka-polski|klimat-i-strefy-swiata|atmosfera-i-klimaty-swiata|litosfera-i-hydrosfera|ludnosc-i-urbanizacja|rolnictwo-przemysl-i-uslugi|srodowisko-i-gospodarka-polski)$/', 'out' => '/^$/',
            'blurb' => 'Pogoda i klimat, litosfera i hydrosfera, krajobrazy i środowisko Polski, ludność, gospodarka świata oraz ochrona przyrody.'),
    );
}

/* Englisch (Deutschland): slug は deutsch。tenses … communication は他の国の英語でも同じキー */
/* Deutsch (Deutschland): 単元 slug を列挙 */
function topic_defs_deutsch_de() {
    return array(
        'rechtschreibung' => array('name' => 'Rechtschreibung', 'in' => '/^(anlaute-und-endlaute|selbstlaute-und-mitlaute|silben|das-abc|abc-und-woerterbuch|woerter-mit-ck-und-tz|doppelte-mitlaute|ie-und-dehnungs-h|s-laute|ableiten-und-verlaengern|das-und-dass|gross-und-kleinschreibung)$/', 'out' => '/^$/',
            'blurb' => 'Anlaute, Silben und ABC, ck und tz, doppelte Mitlaute, ie und Dehnungs-h, s-Laute, Ableiten und Verlängern, das und dass sowie Groß- und Kleinschreibung.'),
        'wortarten-und-zeitformen' => array('name' => 'Wortarten und Zeitformen', 'in' => '/^(nomen-und-begleiter|einzahl-und-mehrzahl|nomen-verben-adjektive|verben-in-der-gegenwart|wortarten|personalpronomen|gegenwart-und-vergangenheit|perfekt|adjektive-steigern|die-vier-faelle|zeitformen|wortarten-im-ueberblick|kasus-und-praepositionen|die-sechs-zeitformen|aktiv-und-passiv|konjunktiv-ii|konjunktiv-i-und-indirekte-rede|passiv-in-allen-zeitformen)$/', 'out' => '/^$/',
            'blurb' => 'Nomen und Artikel, Verben und ihre Zeitformen, Adjektive, Pronomen, die vier Fälle, Aktiv und Passiv sowie Konjunktiv I und II.'),
        'satzbau-und-zeichensetzung' => array('name' => 'Satzbau und Zeichensetzung', 'in' => '/^(satzzeichen|satzarten|woertliche-rede|subjekt-und-praedikat|satzglieder|satzglieder-und-adverbiale|kommasetzung|attribute|haupt-und-nebensaetze|relativsaetze|adverbialsaetze|komma-bei-infinitivgruppen-und-appositionen|kommasetzung-im-ueberblick)$/', 'out' => '/^$/',
            'blurb' => 'Satzzeichen und Satzarten, wörtliche Rede, Satzglieder, Attribute, Haupt- und Nebensätze, Relativ- und Adverbialsätze und alle wichtigen Kommaregeln.'),
        'wortschatz' => array('name' => 'Wortschatz und Wortbildung', 'in' => '/^(reimwoerter|zusammengesetzte-nomen|gegenteile|wortfamilien|wortfelder-und-synonyme|vorsilben-und-nachsilben|fremdwoerter)$/', 'out' => '/^$/',
            'blurb' => 'Reimwörter, zusammengesetzte Nomen, Gegenteile, Wortfamilien, Wortfelder und Synonyme, Vor- und Nachsilben sowie Fremdwörter.'),
        'literatur' => array('name' => 'Texte und Literatur', 'in' => '/^(maerchen-und-fabeln|gedichte-reim-und-strophe|vergleich-und-metapher|stilmittel|erzaehlperspektive|balladen|kurzgeschichte-und-novelle|metrum-und-versmass|erzaehltechniken|drama-grundbegriffe|lyrik-analysieren|erzaehltexte-analysieren|dramen-analysieren|gedichte-im-epochenvergleich)$/', 'out' => '/^$/',
            'blurb' => 'Märchen und Fabeln, Gedichte, Stilmittel, Erzählperspektive, Balladen, Kurzgeschichten, Drama und die Analyse von Erzähltexten, Gedichten und Dramen.'),
        'literaturgeschichte' => array('name' => 'Literaturgeschichte', 'in' => '/^(epochen-barock-bis-klassik|epochen-romantik-bis-nachkriegszeit|aufklaerung-sturm-und-drang-und-klassik|romantik-realismus-und-moderne|literatur-nach-1945)$/', 'out' => '/^$/',
            'blurb' => 'Literaturepochen vom Barock über Aufklärung, Klassik, Romantik und Realismus bis zur Moderne und zur Literatur nach 1945.'),
        'sprache-und-kommunikation' => array('name' => 'Sprache und Kommunikation', 'in' => '/^(sprachvarietaeten|kommunikationsmodelle|sprachwandel|stilmittel-und-rhetorik|rhetorik-und-reden|sprache-denken-und-wirklichkeit|spracherwerb|gespraeche-analysieren|sprachwandel-und-sprachkritik|rhetorik-im-abitur|sprache-medien-und-gesellschaft)$/', 'out' => '/^$/',
            'blurb' => 'Sprachvarietäten, Kommunikationsmodelle, Rhetorik, Sprachwandel, Spracherwerb, Sprache und Denken sowie Sprache in Medien und Gesellschaft.'),
        'schreiben' => array('name' => 'Schreiben und Sachtexte', 'in' => '/^(bericht-und-beschreibung|argumentieren|eroertern|zeitungstexte|bewerbung-und-lebenslauf|zitieren-und-textbelege|sachtexte-analysieren|argumentation-analysieren|operatoren-im-abitur|interpretieren-und-eroertern)$/', 'out' => '/^$/',
            'blurb' => 'Bericht und Beschreibung, Argumentieren und Erörtern, Zeitungstexte, Bewerbung, Zitieren, Sachtextanalyse und Abituraufsätze.'),
    );
}

/* Deutsch (Österreich, Schweiz): Deutschland と同じ単元。Matura の slug、スイスは ss */
function topic_defs_deutsch_dach($country) {
    $t = topic_defs_deutsch_de();
    foreach ($t as $k => $v) {
        $t[$k]['in'] = str_replace(array('operatoren-im-abitur', 'rhetorik-im-abitur'), array('operatoren-bei-der-matura', 'rhetorik-bei-der-matura'), $v['in']);
        $t[$k]['blurb'] = str_replace('Abituraufsätze', 'Maturaaufsätze', $v['blurb']);
        if ($country === 'ch') { $t[$k]['name'] = str_replace('ß', 'ss', $t[$k]['name']); $t[$k]['blurb'] = str_replace(array('ß', 's-Laute, '), array('ss', ''), $t[$k]['blurb']); }
    }
    return $t;
}

/* Français (France): 単元 slug を列挙 */
/* Lengua Castellana y Literatura (España): slug は単元 slug を列挙 */
function topic_defs_lengua_es() {
    return array(
        'ortografia' => array('name' => 'Ortografía', 'in' => '/^(el-abecedario|mayusculas-y-punto|el-orden-alfabetico|c-qu-g-gu|la-r-y-la-rr|la-b-y-la-v|la-g-y-la-j|la-h|la-ll-y-la-y|los-signos-de-puntuacion|palabras-homofonas|porque-por-que-porque-y-por-que)$/', 'out' => '/^$/',
            'blurb' => 'Letras y sonidos (c, qu, g, gu, r, rr, b, v, g, j, h, ll, y), mayúsculas, signos de puntuación, palabras homófonas y los cuatro porqués.'),
        'acentuacion' => array('name' => 'Sílabas y acentuación', 'in' => '/^(las-silabas|la-silaba-tonica|reglas-de-acentuacion|diptongo-e-hiato|la-tilde-diacritica|la-acentuacion|la-tilde-en-casos-especiales)$/', 'out' => '/^$/',
            'blurb' => 'Sílabas, sílaba tónica, reglas generales de acentuación, diptongos e hiatos, tilde diacrítica, interrogativos y casos especiales.'),
        'gramatica' => array('name' => 'Clases de palabras y el verbo', 'in' => '/^(el-nombre-y-el-articulo|singular-y-plural|masculino-y-femenino|el-adjetivo|el-verbo|el-sustantivo|el-adjetivo-y-sus-grados|los-determinantes|los-pronombres-personales|el-verbo-persona-numero-y-tiempo|tiempos-simples-y-compuestos|adverbios-y-preposiciones|los-modos-verbales|los-verbos-irregulares|las-conjunciones|las-categorias-gramaticales|formas-no-personales-del-verbo|las-perifrasis-verbales|los-valores-de-se|los-valores-de-que)$/', 'out' => '/^$/',
            'blurb' => 'Sustantivo, artículo, adjetivo, determinantes, pronombres, adverbios, preposiciones y conjunciones; el verbo, sus tiempos y modos, perífrasis y los valores de se y que.'),
        'sintaxis' => array('name' => 'La oración', 'in' => '/^(la-oracion|tipos-de-oraciones|sujeto-y-predicado|los-complementos-del-verbo|oraciones-copulativas-y-predicativas|voz-activa-y-pasiva|el-sintagma|el-sujeto-y-sus-tipos|clasificacion-de-la-oracion-simple|oraciones-impersonales-y-pasivas-reflejas|las-oraciones-coordinadas|yuxtaposicion-coordinacion-y-subordinacion|las-subordinadas-sustantivas|las-subordinadas-de-relativo|las-subordinadas-adverbiales|la-oracion-compuesta|las-funciones-de-las-proposiciones)$/', 'out' => '/^$/',
            'blurb' => 'Sujeto y predicado, complementos del verbo, el sintagma, la oración simple, impersonales y pasivas, coordinadas, yuxtapuestas y subordinadas.'),
        'lexico' => array('name' => 'Vocabulario y significado', 'in' => '/^(sinonimos-y-antonimos|prefijos-y-sufijos|palabras-derivadas-y-compuestas|la-formacion-de-palabras|relaciones-semanticas|el-significado-y-el-lexico)$/', 'out' => '/^$/',
            'blurb' => 'Sinónimos y antónimos, prefijos y sufijos, palabras derivadas y compuestas, formación de palabras, relaciones semánticas y cambios de significado.'),
        'textos' => array('name' => 'Textos y comunicación', 'in' => '/^(comprension-lectora|el-cuento-y-la-narracion|los-tipos-de-textos|la-comunicacion-y-las-funciones-del-lenguaje|el-texto-argumentativo|la-cohesion-y-los-marcadores|las-variedades-de-la-lengua|las-lenguas-de-espana|los-textos-periodisticos|las-propiedades-del-texto|las-formas-del-discurso|el-comentario-de-texto|los-textos-academicos-y-la-argumentacion)$/', 'out' => '/^$/',
            'blurb' => 'Comprensión lectora, la narración, tipos de textos, la comunicación, cohesión y marcadores, variedades de la lengua, textos periodísticos, argumentación y comentario de texto.'),
        'literatura' => array('name' => 'Literatura', 'in' => '/^(el-poema-verso-estrofa-y-rima|los-generos-literarios|los-recursos-literarios|las-figuras-literarias|la-metrica|los-subgeneros-literarios|la-literatura-medieval|el-renacimiento|el-barroco|la-ilustracion-y-el-romanticismo|el-realismo-y-el-naturalismo|el-modernismo-y-la-generacion-del-98|la-generacion-del-27-y-la-posguerra|la-poesia-del-siglo-de-oro|el-teatro-del-siglo-de-oro-y-cervantes|la-literatura-del-siglo-xix|la-novela-espanola-del-siglo-xx|la-poesia-espanola-del-siglo-xx|el-teatro-espanol-del-siglo-xx|la-literatura-hispanoamericana)$/', 'out' => '/^$/',
            'blurb' => 'El poema, los géneros y recursos literarios, la métrica y la literatura española e hispanoamericana desde la Edad Media hasta el siglo XX.'),
    );
}

function topic_defs_francais_fr() {
    return array(
        'orthographe' => array('name' => 'Orthographe et homophones', 'in' => '/^(les-lettres-et-l-alphabet|les-syllabes|l-ordre-alphabetique|les-sons-s-et-z|a-ou-a-et-ou-est-on-ou-ont|son-sont-ces-ses-c-est-s-est|ou-ou-la-la-ce-se|orthographe-grammaticale-pour-le-brevet)$/', 'out' => '/^$/',
            'blurb' => 'L’alphabet et les syllabes, l’ordre alphabétique, les sons s et z et les homophones grammaticaux : a ou à, et ou est, on ou ont, son ou sont, ces ou ses, où ou ou, là ou la.'),
        'conjugaison' => array('name' => 'Conjugaison', 'in' => '/^(le-present-etre-avoir-et-verbes-en-er|le-present-de-l-indicatif|le-futur-et-l-imparfait|le-passe-compose|le-passe-simple|le-conditionnel-et-l-imperatif|les-temps-composes|le-present-des-verbes-du-3e-groupe|imparfait-et-passe-simple-dans-le-recit|le-subjonctif-present|les-valeurs-du-present-et-du-conditionnel|les-hypotheses-et-le-conditionnel)$/', 'out' => '/^$/',
            'blurb' => 'Le présent, le futur, l’imparfait, le passé composé et le passé simple, les temps composés, le conditionnel, l’impératif et le subjonctif, avec la valeur des temps.'),
        'grammaire' => array('name' => 'Grammaire et accords', 'in' => '/^(le-nom-et-le-determinant|masculin-et-feminin|singulier-et-pluriel|le-verbe-et-son-sujet|les-accords-dans-le-groupe-nominal|les-classes-de-mots|sujet-verbe-et-complements-d-objet|les-complements-circonstanciels|les-verbes-d-etat-et-l-attribut|l-accord-du-participe-passe-avec-etre|l-accord-du-participe-passe|les-pronoms-personnels|le-groupe-nominal-et-ses-expansions|voix-active-et-voix-passive|discours-direct-et-discours-indirect|l-interrogation|la-negation)$/', 'out' => '/^$/',
            'blurb' => 'Nom et déterminant, genre et nombre, classes de mots, fonctions dans la phrase, accords dans le groupe nominal et du participe passé, pronoms, voix passive, discours rapporté, interrogation et négation.'),
        'phrase' => array('name' => 'La phrase', 'in' => '/^(la-phrase|types-et-formes-de-phrases|la-phrase-simple-et-la-phrase-complexe|la-proposition-subordonnee-relative|les-subordonnees-circonstancielles|l-analyse-de-la-phrase-complexe|cause-consequence-but-concession|les-propositions-subordonnees)$/', 'out' => '/^$/',
            'blurb' => 'Types et formes de phrases, phrase simple et phrase complexe, propositions subordonnées relatives, complétives et circonstancielles, et l’expression de la cause, de la conséquence, du but et de la concession.'),
        'vocabulaire' => array('name' => 'Vocabulaire', 'in' => '/^(les-mots-qui-riment|synonymes-et-contraires|familles-de-mots-prefixes-et-suffixes|sens-propre-et-sens-figure|les-niveaux-de-langue|les-mots-d-origine-grecque-et-latine)$/', 'out' => '/^$/',
            'blurb' => 'Rimes, synonymes et contraires, familles de mots, préfixes et suffixes, sens propre et sens figuré, niveaux de langue et mots d’origine grecque et latine.'),
        'lecture-et-litterature' => array('name' => 'Lecture et littérature', 'in' => '/^(lire-et-comprendre|le-schema-narratif|les-genres-litteraires|fables-et-contes|la-mythologie-grecque-et-romaine|l-odyssee-d-homere|le-moyen-age-et-la-chevalerie|la-comedie-et-moliere|le-realisme-et-le-fantastique|l-autobiographie-et-l-ecriture-de-soi|la-litterature-engagee-et-les-guerres|la-tragedie-et-le-theatre-classique|le-roman-et-le-recit-du-xviiie-au-xxie-siecle|le-theatre-du-xviie-au-xxie-siecle|la-litterature-d-idees-et-la-presse|les-mouvements-litteraires|les-registres-litteraires|les-objets-d-etude-du-bac)$/', 'out' => '/^$/',
            'blurb' => 'Lire et comprendre, schéma narratif, genres littéraires, contes et mythes, l’Odyssée, le Moyen Âge, Molière, réalisme et fantastique, autobiographie, tragédie, roman, théâtre, littérature d’idées et mouvements littéraires.'),
        'poesie-et-figures' => array('name' => 'Poésie et figures de style', 'in' => '/^(poesie-comparaison-metaphore-personnification|les-figures-de-style|la-versification|la-poesie-du-moyen-age-au-xviiie-siecle|la-versification-et-l-analyse-du-poeme)$/', 'out' => '/^$/',
            'blurb' => 'Comparaison, métaphore et personnification, figures de style, versification (syllabes, rimes, strophes) et poésie du Moyen Âge au XVIIIe siècle.'),
        'ecrire-et-argumenter' => array('name' => 'Écrire et argumenter', 'in' => '/^(argumenter-these-arguments-exemples|le-commentaire-de-texte|la-dissertation)$/', 'out' => '/^$/',
            'blurb' => 'Thèse, arguments et exemples, connecteurs logiques, et les exercices du bac de français : le commentaire de texte et la dissertation.'),
    );
}

function topic_defs_italiano_it() {
    return array(
        'ortografia' => array('name' => 'Ortografia', 'in' => '/^(alfabeto-vocali-e-consonanti|le-sillabe|c-e-g-dolci-e-duri|gn-gl-e-sc|le-doppie|maiuscole-e-punto|l-h-del-verbo-avere|e-o-e-c-e-o-ci-sono|l-apostrofo|cu-qu-e-cqu|l-accento|dubbi-ortografici|fonologia-e-ortografia)$/', 'out' => '/^$/',
            'blurb' => 'Alfabeto e sillabe, c e g dolci e duri, gn, gl e sc, le doppie, maiuscole e punteggiatura, l’h del verbo avere, è ed e, l’apostrofo, l’accento e i dubbi ortografici.'),
        'morfologia' => array('name' => 'Grammatica e verbi', 'in' => '/^(l-articolo|maschile-e-femminile|singolare-e-plurale|i-nomi|gli-aggettivi-qualificativi|il-presente-indicativo|passato-presente-e-futuro|le-parti-del-discorso|i-pronomi|i-tempi-dell-indicativo|avverbi-e-preposizioni|congiuntivo-e-condizionale|forma-attiva-passiva-e-riflessiva|l-analisi-grammaticale|il-verbo-modi-e-tempi|aggettivi-e-pronomi|i-tempi-composti-e-il-passato-remoto|pronomi-relativi-e-particelle|la-morfologia-del-verbo)$/', 'out' => '/^$/',
            'blurb' => 'Articoli, nomi e aggettivi, genere e numero, le parti del discorso, i pronomi e tutti i modi e tempi del verbo, con l’analisi grammaticale.'),
        'analisi-logica-e-del-periodo' => array('name' => 'Analisi logica e del periodo', 'in' => '/^(soggetto-e-predicato|complemento-oggetto-e-complementi|l-analisi-logica|l-analisi-del-periodo|le-proposizioni-subordinate|il-periodo-ipotetico|discorso-diretto-e-indiretto)$/', 'out' => '/^$/',
            'blurb' => 'Soggetto, predicato e complementi, coordinate e subordinate, il periodo ipotetico e il discorso diretto e indiretto.'),
        'lessico' => array('name' => 'Lessico', 'in' => '/^(sinonimi-e-contrari|nomi-alterati-derivati-e-composti|lessico-e-dizionario|formazione-delle-parole|la-storia-della-lingua-italiana)$/', 'out' => '/^$/',
            'blurb' => 'Sinonimi e contrari, nomi alterati, derivati e composti, prefissi e suffissi, l’uso del dizionario e la storia della lingua italiana.'),
        'testi-e-scrittura' => array('name' => 'Testi e scrittura', 'in' => '/^(il-testo-narrativo-e-descrittivo|i-tipi-di-testo|il-testo-espositivo|il-testo-argomentativo|connettivi-e-coesione|la-favola-e-la-fiaba|il-mito-e-l-epica|la-narrativa-fabula-e-intreccio|la-comunicazione-e-i-registri|le-tipologie-della-prima-prova)$/', 'out' => '/^$/',
            'blurb' => 'Testo narrativo, descrittivo, espositivo e argomentativo, favole, fiabe e miti, fabula e intreccio, comunicazione e registri e la prima prova dell’esame di Stato.'),
        'poesia-e-figure' => array('name' => 'Poesia e figure retoriche', 'in' => '/^(la-poesia|le-figure-retoriche|il-testo-poetico-e-la-metrica|il-testo-poetico|la-poesia-del-novecento|ungaretti-montale-e-la-poesia-del-novecento)$/', 'out' => '/^$/',
            'blurb' => 'Versi, rime e strofe, metrica, sonetto e canzone, similitudine, metafora e le altre figure retoriche, la poesia del Novecento.'),
        'letteratura' => array('name' => 'Letteratura italiana', 'in' => '/^(la-letteratura-dalle-origini-al-settecento|la-letteratura-dell-ottocento-e-del-novecento|l-epica-classica|i-promessi-sposi|le-origini-della-letteratura-italiana|dante-e-l-inferno|petrarca|boccaccio-e-il-decameron|umanesimo-e-rinascimento|machiavelli-ariosto-e-tasso|il-purgatorio|il-seicento-barocco-e-galileo|l-illuminismo-goldoni-parini|foscolo-e-il-neoclassicismo|manzoni-e-il-romanticismo|leopardi|il-paradiso|verga-e-il-verismo|pascoli-e-d-annunzio|pirandello-e-svevo|il-romanzo-del-novecento)$/', 'out' => '/^$/',
            'blurb' => 'Dalle origini a Dante, Petrarca e Boccaccio, Umanesimo e Rinascimento, Manzoni, Leopardi, Verga, Pascoli, Pirandello e il romanzo del Novecento.'),
    );
}

function topic_defs_portugues_br() {
    return array(
        'ortografia-e-pontuacao' => array('name' => 'Ortografia, acentuação e pontuação', 'in' => '/^(alfabeto|vogais-e-consoantes|silabas|letra-maiuscula|ordem-alfabetica|digrafos|m-antes-de-p-e-b|r-rr-s-ss-c-e-c-cedilha|silaba-tonica|acentuacao|ortografia-x-ch-g-j-s-z|acentuacao-grafica|mal-mau-mas-mais-e-porques|crase|emprego-da-virgula|pontuacao)$/', 'out' => '/^$/',
            'blurb' => 'Alfabeto e sílabas, dígrafos, r e rr, s, ss, c e ç, x e ch, g e j, sílaba tônica e acentuação, mal e mau, os porquês, crase, pontuação e vírgula.'),
        'classes-de-palavras' => array('name' => 'Classes de palavras', 'in' => '/^(masculino-feminino-singular-e-plural|substantivos|adjetivos|pronomes-pessoais|pronomes|genero-numero-e-grau|classes-de-palavras|substantivos-e-adjetivos|numerais|preposicoes-e-contracoes|adverbios-e-adjuntos-adverbiais)$/', 'out' => '/^$/',
            'blurb' => 'Substantivos e adjetivos, gênero, número e grau, numerais, pronomes, advérbios, preposições e as dez classes de palavras.'),
        'verbos' => array('name' => 'Verbos', 'in' => '/^(verbos-presente-passado-e-futuro|verbos-conjugacoes-e-tempos|modos-verbais|verbos-regulares|verbos-irregulares|vozes-verbais|formas-nominais-e-locucoes-verbais)$/', 'out' => '/^$/',
            'blurb' => 'Presente, passado e futuro, as três conjugações, tempos e modos verbais, verbos irregulares, vozes verbais, formas nominais e locuções verbais.'),
        'sintaxe' => array('name' => 'Sintaxe, concordância e regência', 'in' => '/^(frase-oracao-e-periodo|sujeito-e-predicado|tipos-de-predicado|transitividade-verbal|termos-integrantes|termos-acessorios-e-vocativo|periodo-composto-por-coordenacao|oracoes-subordinadas-substantivas|oracoes-subordinadas-adjetivas|oracoes-subordinadas-adverbiais|concordancia|concordancia-verbal-e-nominal|regencia-verbal-e-nominal|colocacao-pronominal|revisao-gramatical)$/', 'out' => '/^$/',
            'blurb' => 'Frase, oração e período, sujeito e predicado, transitividade, termos da oração, orações coordenadas e subordinadas, concordância, regência e colocação pronominal.'),
        'vocabulario-e-sentido' => array('name' => 'Vocabulário e sentido das palavras', 'in' => '/^(sinonimos-e-antonimos|prefixos-e-sufixos|linguagem-figurada|figuras-de-linguagem|denotacao-conotacao-e-paronimos|variacao-linguistica|funcoes-da-linguagem)$/', 'out' => '/^$/',
            'blurb' => 'Sinônimos e antônimos, prefixos e sufixos, sentido figurado e figuras de linguagem, parônimos, variação linguística e funções da linguagem.'),
        'leitura-e-producao-de-textos' => array('name' => 'Leitura e produção de textos', 'in' => '/^(palavras-e-frases|textos-do-dia-a-dia|generos-textuais|discurso-direto-e-dialogo|fabulas-e-contos|discurso-direto-e-indireto|conjuncoes-e-coesao|noticia-e-reportagem|coesao-textual|fato-e-opiniao|texto-dissertativo-argumentativo|coesao-e-coerencia|generos-argumentativos|redacao-do-enem|interpretacao-de-textos)$/', 'out' => '/^$/',
            'blurb' => 'Gêneros textuais, fábulas e contos, discurso direto e indireto, notícia, coesão e coerência, fato e opinião, texto dissertativo-argumentativo e redação do ENEM.'),
        'literatura' => array('name' => 'Literatura', 'in' => '/^(rimas|generos-literarios-e-versificacao|trovadorismo-humanismo-e-classicismo|quinhentismo-e-barroco|arcadismo|romantismo-poesia|romantismo-prosa|realismo-e-naturalismo|parnasianismo-e-simbolismo|pre-modernismo|semana-de-22-e-primeira-geracao-modernista|segunda-geracao-modernista|geracao-de-45-e-literatura-contemporanea|literaturas-de-lingua-portuguesa)$/', 'out' => '/^$/',
            'blurb' => 'Rimas e versificação, do Trovadorismo ao Arcadismo, Romantismo, Realismo, Parnasianismo e Simbolismo, Modernismo, literatura contemporânea e literaturas de língua portuguesa.'),
    );
}

function topic_defs_yuwen_cn() {
    return array(
        'pinyin-and-characters' => array('name' => '拼音、识字和写字', 'in' => '/^(hanyu-pinyin|pinyin-and-words|strokes|radicals|alphabetical-lookup|radical-lookup|similar-characters|polyphonic-characters)$/', 'out' => '/^$/',
            'blurb' => '汉语拼音、笔画和笔顺、偏旁部首、音序和部首查字法、形近字和多音字。'),
        'words-and-idioms' => array('name' => '词语和成语', 'in' => '/^(antonyms|measure-words|synonyms|reduplicated-words|word-collocations|de-di-de|idioms|idiom-completion|xiehouyu|famous-sayings-and-proverbs|parts-of-speech|phrase-types)$/', 'out' => '/^$/',
            'blurb' => '近义词和反义词、量词、ABB式词语、词语搭配、“的地得”、成语、歇后语、名言警句和谚语，以及词性和短语的结构。'),
        'sentences-and-punctuation' => array('name' => '句子和标点', 'in' => '/^(end-punctuation|colons-and-quotation-marks|punctuation|conjunctions|sentence-errors|shortening-sentences|transforming-sentences|similes-and-personification|rhetorical-devices|types-of-sentence-errors|sentence-components|complex-sentences)$/', 'out' => '/^$/',
            'blurb' => '句末标点、冒号和引号、分号省略号破折号书名号、关联词、病句、缩句、句式转换、修辞手法、句子成分和复句。'),
        'poems-and-classical-chinese' => array('name' => '古诗词和文言文', 'in' => '/^(ancient-poems|classical-chinese|classical-chinese-grammar)$/', 'out' => '/^$/',
            'blurb' => '小学和初中必背古诗词：诗句接龙、补全诗句、诗人和朝代，以及《司马光》《桃花源记》《岳阳楼记》等文言文的字词、内容和文言知识。'),
        'reading-and-literature' => array('name' => '阅读和文学常识', 'in' => '/^(fables|myths|four-classic-novels|explanatory-methods|authors-and-works|famous-books|expression-and-narration|description-methods|expository-writing|argumentative-writing)$/', 'out' => '/^$/',
            'blurb' => '寓言故事、神话故事、四大名著、中外作家作品、名著导读，以及表达方式、描写方法、说明文和议论文。'),
    );
}

function topic_defs_korean_kr() {
    return array(
        'hangul-and-sounds' => array('name' => '한글과 소리', 'in' => '/^(consonants-and-vowels|making-syllables|sounds-and-spelling|phonological-changes|speech-sound-system|hangul-creation)$/', 'out' => '/^$/',
            'blurb' => '자음과 모음, 글자의 짜임과 받침, 소리와 글자가 다른 낱말, 음운의 변동, 자음과 모음의 체계, 한글의 창제 원리.'),
        'words-and-vocabulary' => array('name' => '낱말과 어휘', 'in' => '/^(imitative-words|opposite-words|similar-words|confusing-words|describing-words|dictionary-skills|proverbs|homonyms|idioms|four-character-idioms|word-structure|polysemy-and-homonyms|parts-of-speech|word-formation)$/', 'out' => '/^$/',
            'blurb' => '흉내 내는 말, 반대말과 비슷한 말, 국어사전, 속담, 관용 표현, 사자성어, 낱말의 짜임, 다의어와 동음이의어, 품사.'),
        'sentences-and-grammar' => array('name' => '문장과 문법', 'in' => '/^(punctuation-marks|making-sentences|honorifics|spacing|sentence-types|connecting-words|time-expressions|spelling-rules|sentence-agreement|sentence-components|sentence-structure|honorific-system|passive-and-causative)$/', 'out' => '/^$/',
            'blurb' => '문장 부호, 띄어쓰기, 높임 표현, 이어 주는 말, 시간 표현, 맞춤법, 문장의 호응, 문장 성분과 문장의 짜임, 피동과 사동.'),
        'reading-and-writing' => array('name' => '읽기와 쓰기', 'in' => '/^(fact-and-opinion|explanation-methods|claims-and-evidence|debate|media-literacy|argumentation)$/', 'out' => '/^$/',
            'blurb' => '사실과 의견, 설명하는 방법, 주장과 근거, 토론, 매체 자료 읽기, 논증 방법과 오류.'),
        'literature' => array('name' => '문학', 'in' => '/^(figurative-language|story-structure|poetic-expressions|narrative-point-of-view|classical-poetry)$/', 'out' => '/^$/',
            'blurb' => '비유하는 표현, 이야기의 구성, 시의 표현과 심상, 소설의 시점과 갈등, 고전 시가의 갈래.'),
    );
}

function topic_defs_nederlands_nl() {
    return array(
        'spelling' => array('name' => 'Spelling', 'in' => '/^(klanken-en-letters|klankgroepen|rijmen|hoofdletter-en-punt|het-alfabet-en-het-woordenboek|meervoud|verkleinwoorden|ei-ij-au-ou|open-en-gesloten-klankgroep|trema-koppelteken-en-hoofdletters|komma-en-leestekens|directe-rede)$/', 'out' => '/^$/',
            'blurb' => 'Klanken en letters, klankgroepen, hoofdletters en leestekens, meervoud en verkleinwoorden, ei of ij, au of ou, open en gesloten klankgroepen, trema, koppelteken en de komma.'),
        'werkwoordspelling' => array('name' => 'Werkwoordspelling', 'in' => '/^(werkwoorden-tegenwoordige-tijd|werkwoorden-verleden-tijd|voltooid-deelwoord|d-of-t|werkwoordspelling-alles-op-een-rij|werkwoordspelling-lastige-gevallen)$/', 'out' => '/^$/',
            'blurb' => 'Tegenwoordige en verleden tijd, ’t kofschip, het voltooid deelwoord, d of t, en lastige vormen zoals gedownload, verbaast en verbaasd.'),
        'grammatica' => array('name' => 'Grammatica en zinsontleding', 'in' => '/^(de-of-het|woordsoorten|persoonsvorm-en-onderwerp|persoonsvorm-onderwerp-gezegde|lijdend-en-meewerkend-voorwerp|verwijswoorden|hoofdzinnen-en-bijzinnen|woordsoorten-en-voornaamwoorden|zinsontleding|naamwoordelijk-gezegde)$/', 'out' => '/^$/',
            'blurb' => 'De of het, woordsoorten en voornaamwoorden, persoonsvorm, onderwerp en gezegde, lijdend en meewerkend voorwerp, hoofd- en bijzinnen en het naamwoordelijk gezegde.'),
        'woordenschat' => array('name' => 'Woordenschat', 'in' => '/^(tegenstellingen-en-synoniemen|samenstellingen|spreekwoorden-en-gezegden|voorvoegsels-en-achtervoegsels|taalvariatie-en-leenwoorden|stijl-en-register)$/', 'out' => '/^$/',
            'blurb' => 'Tegenstellingen en synoniemen, samenstellingen, spreekwoorden en gezegden, voor- en achtervoegsels, leenwoorden, stijl en register.'),
        'lezen-en-schrijven' => array('name' => 'Lezen en schrijven', 'in' => '/^(signaalwoorden|tekstsoorten-en-tekstdoelen|feit-en-mening|kernzinnen-en-samenvatten|betogen-en-drogredenen|tekststructuren|formele-brief-en-e-mail)$/', 'out' => '/^$/',
            'blurb' => 'Signaalwoorden, tekstsoorten en tekstdoelen, feit en mening, kernzinnen en samenvatten, tekststructuren, betogen en drogredenen, en de formele brief.'),
        'literatuur' => array('name' => 'Literatuur', 'in' => '/^(beeldspraak|vertelperspectief-en-verhaalopbouw|poezie|literatuurgeschiedenis)$/', 'out' => '/^$/',
            'blurb' => 'Beeldspraak, vertelperspectief en verhaalopbouw, poëzie en de Nederlandse literatuurgeschiedenis van de middeleeuwen tot na 1945.'),
    );
}

function topic_defs_guoyu_tw() {
    return array(
        'pinyin-and-characters' => array('name' => '注音、識字和寫字', 'in' => '/^(zhuyin-symbols|zhuyin-and-tones|dictionary-skills|hanyu-pinyin|pinyin-and-words|strokes|radicals|alphabetical-lookup|radical-lookup|similar-characters|polyphonic-characters)$/', 'out' => '/^$/',
            'blurb' => '注音符號、拼讀和聲調、筆畫、部首、注音查字法和部首查字法、破音字。'),
        'words-and-idioms' => array('name' => '詞語和成語', 'in' => '/^(antonyms|measure-words|synonyms|reduplicated-words|word-collocations|de-di-de|idioms|idiom-completion|xiehouyu|famous-sayings-and-proverbs|parts-of-speech|phrase-types)$/', 'out' => '/^$/',
            'blurb' => '近義詞和反義詞、量詞、ABB式詞語、詞語搭配、「的地得」、成語、歇後語、名言佳句和諺語，以及詞性和短語的結構。'),
        'sentences-and-punctuation' => array('name' => '句子和標點', 'in' => '/^(end-punctuation|colons-and-quotation-marks|punctuation|conjunctions|sentence-errors|shortening-sentences|transforming-sentences|similes-and-personification|rhetorical-devices|types-of-sentence-errors|sentence-components|complex-sentences)$/', 'out' => '/^$/',
            'blurb' => '句末標點、頓號冒號和引號、分號刪節號破折號書名號、關聯詞、病句、縮句、句式轉換、修辭、句子成分和複句。'),
        'poems-and-classical-chinese' => array('name' => '古詩詞和文言文', 'in' => '/^(ancient-poems|classical-chinese|classical-chinese-grammar)$/', 'out' => '/^$/',
            'blurb' => '國小和國中必背古詩詞：詩句接龍、補全詩句、詩人和朝代，以及《司馬光》《桃花源記》《岳陽樓記》等文言文的字詞、內容和文言知識。'),
        'reading-and-literature' => array('name' => '閱讀和文學常識', 'in' => '/^(fables|myths|four-classic-novels|explanatory-methods|authors-and-works|famous-books|expression-and-narration|description-methods|expository-writing|argumentative-writing)$/', 'out' => '/^$/',
            'blurb' => '寓言故事、神話故事、四大名著、中外作家作品，以及表達方式、描寫方法、說明文和議論文。'),
    );
}

function topic_defs_english_de() {
    return array(
        'tenses' => array('name' => 'Zeitformen', 'in' => '/(present|past|future|zeitformen|going-to|will-future|^will-|to-be|have-got)/', 'out' => '/(passiv|indirekte)/',
            'blurb' => 'to be, Simple Present mit Fragen und Verneinung, Present Progressive, Simple Past, Present Perfect, Past Progressive, Past Perfect und die Zukunft mit will und going to.'),
        'nouns-and-pronouns' => array('name' => 'Nomen, Artikel und Pronomen', 'in' => '/(plural|a-an|artikel|possessiv|pronomen|some-und-any|much-many|mengen)/', 'out' => '/^$/',
            'blurb' => 'Plural, a und an, this und that, Possessivbegleiter und s-Genitiv, Personal-, Objekt-, Possessiv- und Reflexivpronomen, some und any, much und many.'),
        'adjectives-and-adverbs' => array('name' => 'Adjektive und Adverbien', 'in' => '/(adjektiv|adverb)/', 'out' => '/^$/',
            'blurb' => 'Steigerung der Adjektive, than und as … as, Adverbien der Art und Weise und Häufigkeitsadverbien wie always und never.'),
        'modals-and-conditionals' => array('name' => 'Modalverben und if-Sätze', 'in' => '/(^can-|modal|if-saetze|bedingungs|wish|it-s-time)/', 'out' => '/^$/',
            'blurb' => 'can und can’t, must, have to, mustn’t und needn’t, die Ersatzformen und die if-Sätze Typ 1, 2 und 3, gemischte Bedingungssätze sowie I wish, if only und It’s time.'),
        'sentence-structure' => array('name' => 'Fragen, Präpositionen und Satzbau', 'in' => '/(fragewoerter|fragen-stellen|praepositionen|relativ|kontakt|passiv|indirekte|gerund|infinitiv|question-tags|verbindungs|wortstellung|partizip|typische-fehler|inversion|cleft|satzbau)/', 'out' => '/(simple-present|simple-past)/',
            'blurb' => 'Fragewörter, Präpositionen, Wortstellung, Relativsätze, Passiv, indirekte Rede, Gerundium und Infinitiv, Question Tags, Partizipien, Verbindungswörter, Inversion und Cleft Sentences.'),
        'vocabulary' => array('name' => 'Wortschatz', 'in' => '/(wortschatz|zahlen|uhrzeit|farben|tiere|familie|koerper|essen|kleidung|wetter|schulsachen|wochentage|haus|hobbys|stadt|einkaufen|phrasal|wortbildung|kollokation|falsche-freunde|feste)/', 'out' => '/(lese|dialog|gespraech)/',
            'blurb' => 'Zahlen, Uhrzeit und Datum, Farben, Tiere, Familie, Schule, Essen, Kleidung, Haus, Freizeit, Stadt, Reisen, Medien und Umwelt sowie Phrasal Verbs, Wortbildung und falsche Freunde.'),
        'reading' => array('name' => 'Leseverstehen', 'in' => '/(lese|lesen)/', 'out' => '/^$/',
            'blurb' => 'Kurze Texte wie Steckbriefe, Tagesabläufe, E-Mails und Aushänge sowie längere Sachtexte und Berichte lesen und Fragen dazu beantworten.'),
        'communication' => array('name' => 'Kommunikation und Sprachmittlung', 'in' => '/(dialog|gespraech|sprachmittlung|wegbeschreibung|briefe|e-mails|begruessung)/', 'out' => '/^$/',
            'blurb' => 'Begrüßen und vorstellen, höflich fragen, einkaufen, bestellen, nach dem Weg fragen, telefonieren und deutsche Sätze richtig auf Englisch sagen.'),
    );
}

/* Anglais (France) : slug は français、キーは topic_defs_english_de と同じ */
function topic_defs_english_fr() {
    return array(
        'tenses' => array('name' => 'Les temps', 'in' => '/(present|preterit|past-perfect|futur|to-be|have-got|les-temps)/', 'out' => '/(passif|discours)/',
            'blurb' => 'to be et have got, le présent simple et le présent en be + -ing, le prétérit, le present perfect, le past perfect et le futur avec will et going to.'),
        'nouns-and-pronouns' => array('name' => 'Noms, articles et pronoms', 'in' => '/(pluriel|a-an|possessif|pronoms|some-any)/', 'out' => '/^$/',
            'blurb' => 'Le pluriel, a et an, this et that, les possessifs et le cas possessif, les pronoms personnels, compléments, possessifs et réfléchis, some, any, much et many.'),
        'adjectives-and-adverbs' => array('name' => 'Adjectifs et adverbes', 'in' => '/(comparatif|adverbe)/', 'out' => '/^$/',
            'blurb' => 'Le comparatif et le superlatif, than et as … as, les adverbes de manière et les adverbes de fréquence comme always et never.'),
        'modals-and-conditionals' => array('name' => 'Modaux et conditionnelles', 'in' => '/(^can-|-can$|modaux|conditionnelles|i-wish|it-s-time)/', 'out' => '/^$/',
            'blurb' => 'can et can’t, must, have to, mustn’t, les modaux au passé, les conditionnelles de type 1, 2 et 3 et mixtes, I wish, if only et It’s time.'),
        'sentence-structure' => array('name' => 'Questions, prépositions et construction de la phrase', 'in' => '/(interrogatifs|prepositions|relatives|participes|passif|discours|gerondif|question-tags|mots-de-liaison|erreurs-frequentes|inversion|mise-en-relief|connecteurs|verbes-introducteurs|erreurs-a-eviter)/', 'out' => '/^$/',
            'blurb' => 'Les mots interrogatifs, les prépositions, les relatives, le passif, le discours indirect, -ing ou to, les question tags, les participes, les mots de liaison, l’inversion, la mise en relief et les erreurs fréquentes.'),
        'vocabulary' => array('name' => 'Vocabulaire', 'in' => '/(lexique|nombres|heure|couleurs|animaux|famille|nourriture|meteo|materiel|maison|loisirs|ville|achats|verbes-a-particule|formation-des-mots|collocations|faux-amis)/', 'out' => '/(lire|comprendre|comprehension|dialogue|mediation)/',
            'blurb' => 'Les nombres, l’heure et la date, les couleurs, les animaux, la famille, l’école, la nourriture, la maison, les loisirs, la ville, les voyages, les médias et l’environnement, ainsi que les phrasal verbs, la formation des mots et les faux amis.'),
        'reading' => array('name' => 'Compréhension de l’écrit', 'in' => '/(lire|comprendre|comprehension)/', 'out' => '/^$/',
            'blurb' => 'Lire de petits textes (fiches d’identité, journées, e-mails, affiches), puis des récits, des articles et des textes argumentatifs, et répondre aux questions.'),
        'communication' => array('name' => 'Dialogues et médiation', 'in' => '/(dialogue|mediation|saluer|lettres|e-mails)/', 'out' => '/^$/',
            'blurb' => 'Saluer et se présenter, demander poliment, acheter, commander, demander son chemin, téléphoner, écrire un e-mail formel et dire les choses correctement en anglais.'),
    );
}

/* Inglese (Italia): slug は italiano、キーは topic_defs_english_de と同じ */
function topic_defs_english_it() {
    return array(
        'tenses' => array('name' => 'I tempi verbali', 'in' => '/(present|past|futur|to-be|have-got|tempi)/', 'out' => '/(passivo|discorso|pronomi|presentarsi)/',
            'blurb' => 'to be e have got, il present simple e il present continuous, il past simple e il past continuous, il present perfect, il past perfect e il futuro con will e going to.'),
        'nouns-and-pronouns' => array('name' => 'Nomi, articoli e pronomi', 'in' => '/(plurale|a-an|possessivi|pronomi|some-any)/', 'out' => '/lessico/',
            'blurb' => 'Il plurale, a e an, this e that, i possessivi e il genitivo sassone, i pronomi personali, complemento, possessivi e riflessivi, some, any, much e many.'),
        'adjectives-and-adverbs' => array('name' => 'Aggettivi e avverbi', 'in' => '/(comparativi|avverbi)/', 'out' => '/^$/',
            'blurb' => 'Comparativi e superlativi, than e as … as, gli avverbi di modo e gli avverbi di frequenza come always e never.'),
        'modals-and-conditionals' => array('name' => 'Verbi modali e periodo ipotetico', 'in' => '/(^can-|-can$|modali|periodo-ipotetico|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can e can’t, must, have to e mustn’t, i modali al passato, il periodo ipotetico di primo, secondo, terzo tipo e misto, I wish, if only e It’s time.'),
        'sentence-structure' => array('name' => 'Domande, preposizioni e struttura della frase', 'in' => '/(interrogative|preposizioni|relative|participi|passivo|discorso|gerundio|question-tags|connettivi|errori|inversione|scisse|sintassi|verbi-introduttivi)/', 'out' => '/^$/',
            'blurb' => 'Le parole interrogative, le preposizioni, le frasi relative, il passivo, il discorso indiretto, gerundio o infinito, le question tags, i participi, i connettivi, l’inversione, le frasi scisse e gli errori tipici.'),
        'vocabulary' => array('name' => 'Lessico', 'in' => '/(lessico|numeri|(^|-)ore(-|$)|colori|animali|famiglia|cibo|tempo-e-le|materiale|la-casa|tempo-libero|citta|acquisti|phrasal|formazione|collocazioni|falsi-amici)/', 'out' => '/(capire|comprensione|leggere|dialoghi|mediazione)/',
            'blurb' => 'I numeri, le ore e le date, i colori, gli animali, la famiglia, la scuola, il cibo, la casa, il tempo libero, la città, i viaggi, i media e l’ambiente, e poi phrasal verbs, formazione delle parole, collocazioni e falsi amici.'),
        'reading' => array('name' => 'Comprensione scritta', 'in' => '/(capire|comprensione|leggere|testi-complessi)/', 'out' => '/^$/',
            'blurb' => 'Leggere testi brevi (presentazioni, giornate, e-mail, annunci), poi racconti, articoli e testi argomentativi di livello B1 e B2, e rispondere alle domande.'),
        'communication' => array('name' => 'Dialoghi e mediazione', 'in' => '/(dialoghi|mediazione|salutare|lettere)/', 'out' => '/^$/',
            'blurb' => 'Salutare e presentarsi, chiedere con gentilezza, fare acquisti, ordinare, chiedere la strada, telefonare, scrivere un’e-mail formale e dire le cose in modo corretto in inglese.'),
    );
}

/* Engels (Nederland): slug は Nederlands、キーは topic_defs_english_de と同じ */
function topic_defs_english_nl() {
    return array(
        'tenses' => array('name' => 'Werkwoordstijden', 'in' => '/^(present|past|toekomst|future|alle-tijden|tijden-en|to-be|have-got|persoonlijke-voornaamwoorden)/', 'out' => '/^$/',
            'blurb' => 'to be en have got, de present simple en present continuous, de past simple en past continuous, de present perfect, de past perfect en de toekomst met will en going to.'),
        'nouns-and-pronouns' => array('name' => 'Zelfstandige naamwoorden, lidwoorden en voornaamwoorden', 'in' => '/^(meervoud|a-an|bezittelijke|objectvormen|wederkerende|some-any)/', 'out' => '/^$/',
            'blurb' => 'Het meervoud, a en an, this en that, my, his, her en de ’s, objectvormen, mine en yours, myself en ourselves, some, any, much en many.'),
        'adjectives-and-adverbs' => array('name' => 'Bijvoeglijke naamwoorden en bijwoorden', 'in' => '/^(trappen|bijwoorden)/', 'out' => '/^$/',
            'blurb' => 'De vergrotende en overtreffende trap, than en as … as, bijwoorden van wijze (quickly, well) en bijwoorden van frequentie als always en never.'),
        'modals-and-conditionals' => array('name' => 'Modale werkwoorden en if-zinnen', 'in' => '/^(can-en|modale|if-zinnen|i-wish|gemengde-if|it-s-time)/', 'out' => '/^$/',
            'blurb' => 'can en can’t, must, have to en mustn’t, modale werkwoorden in het verleden, if-zinnen type 1, 2 en 3 en gemengd, I wish, if only en It’s time.'),
        'sentence-structure' => array('name' => 'Vragen, voorzetsels en zinsbouw', 'in' => '/^(vraagwoorden|voorzetsels|betrekkelijke|passive|indirecte|reported|gerund|question-tags|deelwoord|verbindingswoorden|typische|reporting|inversie|nadruk|zinsbouw)/', 'out' => '/^$/',
            'blurb' => 'Vraagwoorden, voorzetsels, betrekkelijke bijzinnen, de passive, reported speech, gerund of infinitief, question tags, deelwoorden, verbindingswoorden, inversie, nadruk en typische fouten van Nederlandstaligen.'),
        'vocabulary' => array('name' => 'Woordenschat', 'in' => '/^(getallen|kleuren|dieren|familie|schoolspullen|eten|weer|klok|huis|hobby|in-de-stad|winkelen|woordenschat|valse|phrasal|woordvorming|collocaties)/', 'out' => '/^$/',
            'blurb' => 'Getallen, tijd en datum, kleuren, dieren, familie, school, eten, het huis, vrije tijd, de stad, reizen, media en milieu, en daarnaast phrasal verbs, woordvorming, collocaties en valse vrienden.'),
        'reading' => array('name' => 'Leesvaardigheid', 'in' => '/^(lezen|leesvaardigheid)/', 'out' => '/^$/',
            'blurb' => 'Korte teksten lezen (profielen, dagindelingen, e-mails, mededelingen), daarna verhalen, zakelijke teksten en betogen tot eindexamenniveau, en vragen beantwoorden.'),
        'communication' => array('name' => 'Gesprekken, schrijven en mediatie', 'in' => '/^(begroeten|gesprekken|mediatie|formele)/', 'out' => '/^$/',
            'blurb' => 'Begroeten en jezelf voorstellen, beleefd iets vragen, winkelen, bestellen, de weg vragen, telefoneren, formele brieven en e-mails schrijven en in het Engels zeggen wat bedoeld wordt.'),
    );
}

/* Język angielski (Polska): slug は polski、キーは topic_defs_english_de と同じ */
function topic_defs_english_pl() {
    return array(
        'tenses' => array('name' => 'Czasy', 'in' => '/^(present|past|przyszlosc|future|przeglad-czasow|czasy-i|czasownik-to-be|have-got|zaimki-osobowe)/', 'out' => '/^$/',
            'blurb' => 'to be i have got, present simple i present continuous, past simple i past continuous, present perfect, past perfect i przyszłość z will i going to.'),
        'nouns-and-pronouns' => array('name' => 'Rzeczowniki, przedimki i zaimki', 'in' => '/^(liczba-mnoga|a-an|zaimki-dzierzawcze|zaimki-w-dopelnieniu|zaimki-zwrotne|some-any)/', 'out' => '/^$/',
            'blurb' => 'Liczba mnoga, a i an, this i that, my, his, her i ’s, zaimki w dopełnieniu, mine i yours, myself i ourselves, some, any, much i many.'),
        'adjectives-and-adverbs' => array('name' => 'Przymiotniki i przysłówki', 'in' => '/^(stopniowanie|przyslowki)/', 'out' => '/^$/',
            'blurb' => 'Stopień wyższy i najwyższy, than i as … as, przysłówki sposobu (quickly, well) i przysłówki częstotliwości, takie jak always i never.'),
        'modals-and-conditionals' => array('name' => 'Czasowniki modalne i okresy warunkowe', 'in' => '/^(can-i|czasowniki-modalne|pierwszy-okres|drugi-okres|trzeci-okres|okresy-warunkowe|mieszane|i-wish|it-s-time)/', 'out' => '/^$/',
            'blurb' => 'can i can’t, must, have to i mustn’t, czasowniki modalne w przeszłości, pierwszy, drugi, trzeci i mieszany okres warunkowy, I wish, if only i It’s time.'),
        'sentence-structure' => array('name' => 'Pytania, przyimki i budowa zdania', 'in' => '/^(slowa-pytajace|przyimki|zdania-wzgledne|strona-bierna|mowa-zalezna|pytania-i-polecenia|gerund|question-tags|konstrukcje|spojniki|typowe|czasowniki-relacjonujace|inwersja|zdania-wyrozniajace|budowa-zdania)/', 'out' => '/^$/',
            'blurb' => 'Słowa pytające, przyimki, zdania względne, strona bierna, mowa zależna, gerund czy bezokolicznik, question tags, imiesłowy, spójniki, inwersja, wyróżnianie i typowe błędy Polaków.'),
        'vocabulary' => array('name' => 'Słownictwo', 'in' => '/^(liczby-|kolory|zwierzeta|rodzina|przybory|jedzenie|pogoda|ktora-godzina|godziny|dom-i|hobby|w-miescie|zakupy|slownictwo|falszywi|phrasal|slowotworstwo|kolokacje)/', 'out' => '/^$/',
            'blurb' => 'Liczby, godziny i daty, kolory, zwierzęta, rodzina, szkoła, jedzenie, dom, czas wolny, miasto, podróże, media i środowisko, a także phrasal verbs, słowotwórstwo, kolokacje i fałszywi przyjaciele.'),
        'reading' => array('name' => 'Czytanie', 'in' => '/^czytanie/', 'out' => '/^$/',
            'blurb' => 'Krótkie teksty (opisy, plany dnia, e-maile, ogłoszenia), a potem opowiadania, teksty informacyjne i publicystyczne aż do poziomu maturalnego – z pytaniami do tekstu.'),
        'communication' => array('name' => 'Rozmowy, pisanie i przetwarzanie tekstu', 'in' => '/^(powitania|dialogi|rozmowy|przetwarzanie|e-maile|wyrazenia-laczace)/', 'out' => '/^$/',
            'blurb' => 'Powitania i przedstawianie się, uprzejme prośby, zakupy, zamawianie, pytanie o drogę, telefon, e-maile i listy formalne, rozprawka i przekazywanie sensu po angielsku.'),
    );
}

function topic_defs_norsk_no() {
    return array(
        'rettskriving' => array('name' => 'Rettskriving og tegnsetting', 'in' => '/^(bokstaver-og-lyder|alfabetet|stor-forbokstav-og-punktum|dobbel-konsonant|stumme-bokstaver|kj-og-skj-lyd|og-eller-a|direkte-tale|komma|sprakriktighet)$/', 'out' => '/^$/',
            'blurb' => 'Bokstaver og lyder, alfabetet, dobbel konsonant, stumme bokstaver, kj- og skj-lyd, og eller å, komma, direkte tale og vanlige språkfeil.'),
        'grammatikk' => array('name' => 'Grammatikk', 'in' => '/^(en-eller-et|entall-og-flertall|ordklasser|natid-og-fortid|bestemt-og-ubestemt-form|gradboying-av-adjektiv|personlige-pronomen|verbets-tider|sterke-og-svake-verb|setningsledd|helsetning-og-leddsetning|de-ti-ordklassene|nynorsk-grammatikk)$/', 'out' => '/^$/',
            'blurb' => 'Kjønn og tall, ordklasser, verbets tider, sterke og svake verb, pronomen, gradbøying, setningsledd og leddsetninger og nynorsk grammatikk.'),
        'ord-og-uttrykk' => array('name' => 'Ord og uttrykk', 'in' => '/^(rim-og-stavelser|motsetninger|sammensatte-ord|synonymer|ordlaging|lanord)$/', 'out' => '/^$/',
            'blurb' => 'Rim og stavelser, motsetninger og synonymer, sammensatte ord, ordlaging og lånord.'),
        'tekster-og-skriving' => array('name' => 'Tekster og skriving', 'in' => '/^(fagtekster|bindeord|skjonnlitteratur-og-sakprosa|argumenterende-tekst|kildekritikk|retorikk|sakprosasjangre|film-og-sammensatte-tekster|utgreiing-og-droefting)$/', 'out' => '/^$/',
            'blurb' => 'Fagtekster, bindeord, sakprosasjangrer, argumentasjon og retorikk, kildekritikk, sammensatte tekster og utgreiing.'),
        'litteratur' => array('name' => 'Litteratur', 'in' => '/^(eventyr-og-fabler|bildesprak|novellen|lyrikk|dramaturgi|fortellerteknikk|litteraturhistorie)$/', 'out' => '/^$/',
            'blurb' => 'Eventyr og fabler, bildespråk, novellen, lyrikk, dramaturgi, fortellerteknikk og norsk litteraturhistorie.'),
        'sprak-i-samfunnet' => array('name' => 'Språket i samfunnet', 'in' => '/^(nynorsk-og-bokmal|sprak-i-norge|sprakhistorie)$/', 'out' => '/^$/',
            'blurb' => 'Bokmål og nynorsk, dialekter, samisk og andre språk i Norge og norsk språkhistorie.'),
    );
}

function topic_defs_dansk_dk() {
    return array(
        'retskrivning' => array('name' => 'Retskrivning og tegnsætning', 'in' => '/^(bogstaver-og-lyde|alfabetet|stort-begyndelsesbogstav-og-punktum|dobbeltkonsonant|nutids-r|stumme-bogstaver|at-eller-og|direkte-tale|komma|sprogrigtighed)$/', 'out' => '/^$/',
            'blurb' => 'Bogstaver og lyde, alfabetet, dobbeltkonsonant, nutids-r, stumme bogstaver, at eller og, komma, direkte tale og typiske fejl.'),
        'grammatik' => array('name' => 'Grammatik', 'in' => '/^(en-eller-et|ental-og-flertal|ordklasser|nutid-og-datid|bestemt-og-ubestemt-form|gradbojning-af-tillaegsord|personlige-stedord|udsagnsordenes-tider|staerke-og-svage-udsagnsord|saetningsled|hovedsaetning-og-ledsaetning)$/', 'out' => '/^$/',
            'blurb' => 'Køn og tal, ordklasser, udsagnsordenes tider, stærke og svage udsagnsord, stedord, gradbøjning, sætningsled og ledsætninger.'),
        'ord-og-udtryk' => array('name' => 'Ord og udtryk', 'in' => '/^(rim-og-stavelser|modsaetninger|sammensatte-ord|synonymer|laaneord)$/', 'out' => '/^$/',
            'blurb' => 'Rim og stavelser, modsætninger og synonymer, sammensatte ord og låneord.'),
        'tekster-og-fremstilling' => array('name' => 'Tekster og fremstilling', 'in' => '/^(faglige-tekster|bindeord|fiktion-og-fakta|argumenterende-tekst|kildekritik|retorik|sagprosagenrer|film-og-multimodale-tekster)$/', 'out' => '/^$/',
            'blurb' => 'Faglige tekster, bindeord, fiktion og fakta, argumentation og retorik, kildekritik, sagprosagenrer og film.'),
        'litteratur' => array('name' => 'Litteratur', 'in' => '/^(eventyr-og-fabler|billedsprog|novellen|lyrik|fortaelleteknik|litteraturhistorie)$/', 'out' => '/^$/',
            'blurb' => 'Eventyr og fabler, billedsprog, novellen, lyrik, fortælleteknik og dansk litteraturhistorie.'),
        'sprog-i-samfundet' => array('name' => 'Sproget i samfundet', 'in' => '/^(dialekter-og-sprog-i-danmark|sproghistorie)$/', 'out' => '/^$/',
            'blurb' => 'Dialekter, rigsdansk, sprogene i Rigsfællesskabet og dansk sproghistorie.'),
    );
}

function topic_defs_svenska_se() {
    return array(
        'stavning-och-skiljetecken' => array('name' => 'Stavning och skiljetecken', 'in' => '/^(ljud-och-bokstaver|vokaler-och-konsonanter|stor-bokstav-och-punkt|alfabetet|dubbelteckning|skiljetecken|sj-och-tj-ljud|och-eller-att|dialog-och-citattecken|kommatering|sprakriktighet)$/', 'out' => '/^$/',
            'blurb' => 'Ljud och bokstäver, alfabetet, dubbelteckning, sj- och tj-ljud, och eller att, stor bokstav, punkt, komma och citattecken samt vanliga språkfel.'),
        'grammatik' => array('name' => 'Grammatik', 'in' => '/^(en-eller-ett|plural|ordklasser|presens-och-preteritum|substantivets-former|adjektivets-komparation|pronomen|starka-och-svaga-verb|verbens-tempus|satsdelar|huvudsats-och-bisats|satsdelar-fordjupning)$/', 'out' => '/^$/',
            'blurb' => 'En- och ett-ord, plural, ordklasser, verbens former och tempus, pronomen, komparation, satsdelar och bisatser.'),
        'ordkunskap' => array('name' => 'Ordkunskap', 'in' => '/^(rim|motsatsord-och-synonymer|sammansatta-ord|ordbildning|lanord)$/', 'out' => '/^$/',
            'blurb' => 'Rim, motsatsord och synonymer, sammansatta ord, prefix och suffix, särskrivning och lånord.'),
        'texter-och-skrivande' => array('name' => 'Texter och skrivande', 'in' => '/^(faktatexter|texttyper|sambandsord|argumenterande-text|debattartikel-och-insandare|retorik-och-stilfigurer|kallkritik|utredande-text-och-kallhanvisning)$/', 'out' => '/^$/',
            'blurb' => 'Faktatexter och texttyper, sambandsord, argumenterande text, debattartiklar, retorik, källkritik och utredande text.'),
        'litteratur' => array('name' => 'Litteratur', 'in' => '/^(sagor-och-fabler|bildsprak|berattarperspektiv-och-berattarteknik|lyrik|novellen-och-dramaturgi|litteraturhistoria)$/', 'out' => '/^$/',
            'blurb' => 'Sagor och fabler, bildspråk, berättarperspektiv, lyrik, novellen och dramaturgin samt svensk litteraturhistoria.'),
        'spraket-i-samhallet' => array('name' => 'Språket i samhället', 'in' => '/^(sprakhistoria|sprak-i-sverige-och-norden)$/', 'out' => '/^$/',
            'blurb' => 'Svenskans historia, nationella minoritetsspråk, språkfamiljer och grannspråken i Norden.'),
    );
}

function topic_defs_phasa_thai_th() {
    return array(
        'akson-lae-kan-sakot' => array('name' => 'พยัญชนะ สระ วรรณยุกต์ และการสะกดคำ', 'in' => '/^(phayanchana|sara|rup-wannayuk|matra-tua-sakot|akson-sam-mu|tua-sakot-mai-trong-matra|kham-khuap-klam|akson-nam|kan-phan-wannayuk|kan-chai-photchananukrom|kham-thi-mak-khian-phit|kham-thap-sap|kan-an-kham-yak|khrueangmai-watton)$/', 'out' => '/^$/',
            'blurb' => 'พยัญชนะ สระ รูปและเสียงวรรณยุกต์ มาตราตัวสะกด อักษรสามหมู่ คำควบกล้ำ อักษรนำ เครื่องหมายวรรคตอน การเรียงคำ การอ่านและเขียนคำยาก'),
        'chanit-lae-kan-sang-kham' => array('name' => 'ชนิดของคำและการสร้างคำ', 'in' => '/^(kham-sam-kham-son|kham-prasom|kham-sam-son-prasom|kham-nam-kham-kriya|chanit-khong-kham|kham-santhan-kham-uthan|kham-yuem|kham-yuem-bali-sanskrit-khmer|kham-samat|kham-son-thi|kham-phong)$/', 'out' => '/^$/',
            'blurb' => 'คำนาม คำกริยา คำสรรพนาม คำวิเศษณ์ คำบุพบท คำสันธาน คำอุทาน คำซ้ำ คำซ้อน คำประสม คำพ้อง คำยืม คำสมาส และคำสนธิ'),
        'khwam-mai-lae-kan-chai-kham' => array('name' => 'ความหมายและการใช้คำ', 'in' => '/^(kham-trongkham|kham-rachasap|rachasap-phra-song|kham-rachasap-phra-maha-kasat|samnuan-suphasit|samnuan-thai|phasa-phut-phasa-khian|radap-phasa)$/', 'out' => '/^$/',
            'blurb' => 'คำตรงข้าม คำราชาศัพท์ คำที่ใช้กับพระสงฆ์ สำนวน สุภาษิต ภาษาพูด ภาษาเขียน และระดับภาษา'),
        'prayok' => array('name' => 'ประโยค', 'in' => '/^(phak-prathan-phak-sadaeng|chanit-khong-prayok|prayok-tam-jutprasong)$/', 'out' => '/^$/',
            'blurb' => 'ภาคประธาน ภาคแสดง ประโยคความเดียว ความรวม ความซ้อน และประโยคตามเจตนาของผู้ส่งสาร'),
        'roi-krong' => array('name' => 'ร้อยกรองและฉันทลักษณ์', 'in' => '/^(klon-suphap|kap-yani|kap-chabang-surangkhanang|khlong-si-suphap)$/', 'out' => '/^$/',
            'blurb' => 'กลอนสุภาพ กาพย์ยานี 11 กาพย์ฉบัง 16 กาพย์สุรางคนางค์ 28 โคลงสี่สุภาพ และคำที่สัมผัสกัน'),
        'kan-an-kan-khian-lae-wannakhadi' => array('name' => 'การอ่าน การเขียน และวรรณคดี', 'in' => '/^(kan-an-jap-jai-khwam|kho-thet-jing-lae-kho-khit-hen|riang-khwam-lae-yo-khwam|phap-phot|kawi-lae-wannakhadi-thai)$/', 'out' => '/^$/',
            'blurb' => 'การอ่านจับใจความ ข้อเท็จจริงและข้อคิดเห็น เรียงความ ย่อความ ภาพพจน์ และกวีกับวรรณคดีไทย'),
    );
}

function topic_defs_tieng_viet_vn() {
    return array(
        'chu-viet-va-chinh-ta' => array('name' => 'Chữ viết, chính tả và dấu câu', 'in' => '/^(bang-chu-cai|thanh-dieu|c-k-g-gh-ng-ngh|van|viet-hoa-va-dau-cau|dau-cham-dau-phay|chinh-ta-tr-ch-s-x|chinh-ta-d-gi-r|chinh-ta-l-n)$/', 'out' => '/^$/',
            'blurb' => 'Bảng chữ cái, thanh điệu, vần, quy tắc c/k, g/gh, ng/ngh, viết hoa, dấu câu và chính tả tr/ch, s/x, d/gi/r, l/n.'),
        'tu-va-tu-loai' => array('name' => 'Từ và từ loại', 'in' => '/^(tu-chi-su-vat-hoat-dong-dac-diem|danh-tu|dong-tu|tinh-tu|dai-tu|ket-tu|tu-don-tu-ghep-tu-lay|so-tu-va-pho-tu|tro-tu-than-tu-tinh-thai-tu|tu-han-viet)$/', 'out' => '/^$/',
            'blurb' => 'Từ chỉ sự vật, hoạt động, đặc điểm, danh từ, động từ, tính từ, đại từ, kết từ, từ đơn, từ ghép, từ láy, số từ, phó từ, trợ từ, thán từ và từ Hán Việt.'),
        'nghia-cua-tu' => array('name' => 'Nghĩa của từ', 'in' => '/^(tu-trai-nghia|tu-dong-nghia|tu-dong-am-va-tu-nhieu-nghia|nghia-tuong-minh-va-ham-y)$/', 'out' => '/^$/',
            'blurb' => 'Từ trái nghĩa, từ đồng nghĩa, từ đồng âm, từ nhiều nghĩa, nghĩa tường minh và hàm ý.'),
        'cau' => array('name' => 'Câu và thành phần câu', 'in' => '/^(cau-gioi-thieu-hoat-dong-dac-diem|cau-ke-hoi-cam-khien|chu-ngu-vi-ngu|trang-ngu|cau-ghep|thanh-phan-biet-lap|loi-dan-truc-tiep-va-gian-tiep|cac-phuong-cham-hoi-thoai)$/', 'out' => '/^$/',
            'blurb' => 'Các kiểu câu, chủ ngữ, vị ngữ, trạng ngữ, câu ghép, thành phần biệt lập, lời dẫn và phương châm hội thoại.'),
        'bien-phap-tu-tu' => array('name' => 'Biện pháp tu từ', 'in' => '/^(bien-phap-so-sanh|bien-phap-nhan-hoa|an-du-hoan-du|noi-qua-va-noi-giam-noi-tranh|bien-phap-tu-tu)$/', 'out' => '/^$/',
            'blurb' => 'So sánh, nhân hóa, ẩn dụ, hoán dụ, nói quá, nói giảm nói tránh, điệp ngữ, liệt kê, chơi chữ, đảo ngữ và câu hỏi tu từ.'),
        'van-hoc-va-tao-lap-van-ban' => array('name' => 'Văn học và tạo lập văn bản', 'in' => '/^(truyen-dan-gian|tho-luc-bat|tuc-ngu|tho-duong-luat|van-nghi-luan|nghi-luan-xa-hoi|tac-gia-tac-pham-lop-[6-9])$/', 'out' => '/^$/',
            'blurb' => 'Truyện dân gian, thơ lục bát, tục ngữ, thơ Đường luật, văn nghị luận và tác giả, tác phẩm lớp 6–9.'),
    );
}

function topic_defs_polski_pl() {
    return array(
        'ortografia-i-interpunkcja' => array('name' => 'Ortografia i interpunkcja', 'in' => '/^(alfabet|gloski-i-sylaby|wielka-litera-i-kropka|pisownia-o-z-kreska-i-u|pisownia-rz-i-z-z-kropka|pisownia-ch-i-h|pisownia-nie|interpunkcja-przecinek)$/', 'out' => '/^$/',
            'blurb' => 'Alfabet, głoski i sylaby, wielka litera, pisownia ó i u, rz i ż, ch i h, pisownia nie oraz przecinek w zdaniu.'),
        'czesci-mowy' => array('name' => 'Części mowy', 'in' => '/^(rzeczownik-czasownik-przymiotnik|liczba-pojedyncza-i-mnoga|czasy-czasownika|przypadki-rzeczownika|stopniowanie-przymiotnika|osoba-i-liczba-czasownika|przyslowek|liczebnik|zaimek|nieodmienne-czesci-mowy|strona-czynna-i-bierna|tryby-czasownika|imieslowy)$/', 'out' => '/^$/',
            'blurb' => 'Rzeczownik i przypadki, czasownik (osoba, czas, tryb, strona), przymiotnik, przysłówek, liczebnik, zaimek, nieodmienne części mowy i imiesłowy.'),
        'skladnia' => array('name' => 'Zdanie i składnia', 'in' => '/^(rodzaje-zdan|podmiot-i-orzeczenie|czesci-zdania|zdanie-pojedyncze-i-zlozone|rodzaje-zdan-podrzednych|imieslowowy-rownowaznik-zdania|mowa-zalezna-i-niezalezna)$/', 'out' => '/^$/',
            'blurb' => 'Rodzaje zdań, podmiot i orzeczenie, części zdania, zdania złożone i podrzędne, imiesłowowy równoważnik zdania i mowa zależna.'),
        'slownictwo' => array('name' => 'Słownictwo i słowotwórstwo', 'in' => '/^(wyrazy-o-przeciwnym-znaczeniu|zdrobnienia|wyrazy-bliskoznaczne|wyrazy-pokrewne|zwiazki-frazeologiczne|slowotworstwo|zapozyczenia-archaizmy-i-neologizmy)$/', 'out' => '/^$/',
            'blurb' => 'Wyrazy przeciwne i bliskoznaczne, zdrobnienia, wyrazy pokrewne, frazeologizmy, słowotwórstwo, zapożyczenia i archaizmy.'),
        'literatura-i-wypowiedzi' => array('name' => 'Literatura i formy wypowiedzi', 'in' => '/^(list-zaproszenie-i-ogloszenie|epitet-porownanie-i-uosobienie|rodzaje-i-gatunki-literackie|srodki-stylistyczne|lektury-i-ich-autorzy|rozprawka-i-argumentacja)$/', 'out' => '/^$/',
            'blurb' => 'List i zaproszenie, środki stylistyczne, rodzaje i gatunki literackie, lektury oraz rozprawka.'),
    );
}

function topic_defs_turkce_tr() {
    return array(
        'ses-ve-yazim' => array('name' => 'Ses, Yazım ve Noktalama', 'in' => '/^(harfler-ve-sesler|heceler|alfabe-sirasi|buyuk-harf-ve-nokta|noktalama-isaretleri|buyuk-harf-ve-kesme-isareti|de-ki-ve-mi-nin-yazimi|ses-olaylari|yazim-kurallari)$/', 'out' => '/^$/',
            'blurb' => 'Harfler ve sesler, heceler, alfabe sırası, büyük harf, noktalama işaretleri, kesme işareti, ‘de’, ‘ki’ ve ‘mi’nin yazımı, ses olayları ve yazım kuralları.'),
        'sozcuk-turleri-ve-ekler' => array('name' => 'Sözcük Türleri ve Ekler', 'in' => '/^(cogul-eki|kok-ve-ek|isimler|sifatlar|fiiller-ve-zamanlar|yapim-ve-cekim-ekleri|zamirler|isim-ve-sifat-tamlamalari|zarflar|edat-baglac-ve-unlem|fiillerde-anlam|haber-kipleri|dilek-kipleri|ek-fiil-ve-birlesik-zamanlar|fiilimsiler|fiilde-cati)$/', 'out' => '/^$/',
            'blurb' => 'Çoğul eki, kök ve ek, isim, sıfat, zamir, zarf, edat, bağlaç ve ünlem, tamlamalar, fiiller, kipler, ek-fiil, fiilimsiler ve fiilde çatı.'),
        'sozcukte-anlam' => array('name' => 'Sözcükte Anlam', 'in' => '/^(kelimeler-ve-nezaket-ifadeleri|es-anlamli-kelimeler|zit-anlamli-kelimeler|es-sesli-kelimeler|gercek-mecaz-ve-terim-anlam|deyimler|atasozleri)$/', 'out' => '/^$/',
            'blurb' => 'Nezaket ifadeleri, eş ve zıt anlamlı kelimeler, eş sesli kelimeler, gerçek, mecaz ve terim anlam, deyimler ve atasözleri.'),
        'cumle-bilgisi' => array('name' => 'Cümle Bilgisi', 'in' => '/^(soru-kelimeleri|cumlenin-ogeleri|cumle-turleri|anlatim-bozukluklari)$/', 'out' => '/^$/',
            'blurb' => 'Soru kelimeleri, cümlenin ögeleri, cümle türleri ve anlatım bozuklukları.'),
        'metin-ve-edebiyat' => array('name' => 'Metin ve Edebiyat', 'in' => '/^(hikaye-unsurlari|konu-ana-fikir-ve-baslik|soz-sanatlari|metin-turleri)$/', 'out' => '/^$/',
            'blurb' => 'Hikâye unsurları, konu, ana fikir ve başlık, söz sanatları ve metin türleri.'),
    );
}

function topic_defs_bahasa_indonesia_id() {
    return array(
        'huruf-dan-ejaan' => array('name' => 'Huruf, Ejaan, dan Tanda Baca', 'in' => '/^(huruf-vokal-dan-konsonan|suku-kata|huruf-kapital-dan-tanda-titik|tanda-baca|kata-baku|penulisan-di-dan-ke|pemakaian-huruf-kapital|ejaan-dan-tanda-baca)$/', 'out' => '/^$/',
            'blurb' => 'Huruf vokal dan konsonan, suku kata, huruf kapital, tanda baca, kata baku, penulisan di dan ke, serta ejaan sesuai EYD.'),
        'kata-dan-kalimat' => array('name' => 'Kata dan Kalimat', 'in' => '/^(kata-benda-kerja-dan-sifat|kata-tanya|imbuhan-me|imbuhan-ber|kata-ulang|imbuhan-pe-an-dan-ke-an|subjek-predikat-objek-dan-keterangan|kata-hubung|kalimat-perintah-ajakan-dan-larangan|kalimat-langsung-dan-tidak-langsung|kalimat-majemuk)$/', 'out' => '/^$/',
            'blurb' => 'Kelas kata, kata tanya, imbuhan me-, ber-, pe-an dan ke-an, kata ulang, unsur kalimat, kata hubung, kalimat langsung, dan kalimat majemuk.'),
        'kosakata' => array('name' => 'Kosakata', 'in' => '/^(kosakata-di-sekitarku|lawan-kata|sinonim|ungkapan-santun|kata-serapan|majas)$/', 'out' => '/^$/',
            'blurb' => 'Kosakata sehari-hari, lawan kata, sinonim, ungkapan santun, kata serapan, dan majas.'),
        'membaca-dan-menulis-teks' => array('name' => 'Membaca dan Menulis Teks', 'in' => '/^(ide-pokok-dan-kalimat-utama|teks-eksplanasi|wawancara|fakta-dan-opini|iklan-dan-teks-persuasi|teks-deskripsi|teks-prosedur|teks-berita|teks-eksposisi|teks-ulasan|pidato-persuasif|teks-laporan-percobaan|teks-tanggapan|teks-diskusi)$/', 'out' => '/^$/',
            'blurb' => 'Ide pokok, fakta dan opini, wawancara, iklan, serta teks deskripsi, prosedur, berita, eksposisi, ulasan, eksplanasi, laporan, tanggapan, diskusi, dan pidato.'),
        'sastra' => array('name' => 'Sastra', 'in' => '/^(dongeng-nusantara|pantun|puisi|puisi-rakyat|teks-narasi-dan-cerita-fantasi|cerpen-dan-unsur-intrinsik)$/', 'out' => '/^$/',
            'blurb' => 'Dongeng Nusantara, pantun, syair, gurindam, puisi, cerita fantasi, dan unsur intrinsik cerpen.'),
    );
}

function topic_defs_bahasa_melayu_my() {
    return array(
        'ejaan-dan-tanda-baca' => array('name' => 'Huruf, Ejaan dan Tanda Baca', 'in' => '/^(huruf-dan-abjad|suku-kata|tanda-baca|kata-pinjaman-dan-ejaan)$/', 'out' => '/^$/',
            'blurb' => 'Huruf dan abjad, suku kata, tanda baca, kata pinjaman dan ejaan baku.'),
        'golongan-kata' => array('name' => 'Golongan Kata dan Imbuhan', 'in' => '/^(kata-nama-am-dan-khas|kata-ganti-nama-diri|kata-kerja-dan-kata-adjektif|penjodoh-bilangan|kata-hubung|kata-sendi-nama|kata-tanya-dan-kata-perintah|imbuhan-awalan|imbuhan-akhiran-dan-apitan|kata-ganda|kata-majmuk|golongan-kata|kata-ganda-dan-majmuk-lanjutan)$/', 'out' => '/^$/',
            'blurb' => 'Kata nama, kata ganti nama, kata kerja, kata adjektif, kata tugas, penjodoh bilangan, imbuhan, kata ganda dan kata majmuk.'),
        'ayat' => array('name' => 'Ayat dan Kesalahan Bahasa', 'in' => '/^(jenis-ayat|ayat-tunggal-dan-ayat-majmuk|ayat-aktif-dan-ayat-pasif|cakap-ajuk-dan-cakap-pindah|jenis-ayat-majmuk|ayat-songsang|frasa-dan-pola-ayat|kesalahan-tatabahasa|kesalahan-bahasa-spm)$/', 'out' => '/^$/',
            'blurb' => 'Jenis ayat, ayat tunggal dan majmuk, ayat aktif dan pasif, cakap ajuk, ayat songsang, pola ayat dan kesalahan bahasa lazim.'),
        'seni-bahasa' => array('name' => 'Seni Bahasa dan Kesusasteraan', 'in' => '/^(simpulan-bahasa|peribahasa|pantun|syair-dan-gurindam|bahasa-istana|gaya-bahasa|unsur-prosa|peribahasa-lanjutan|kesusasteraan-melayu-klasik|sasterawan-negara|peribahasa-dan-ungkapan-spm|unsur-sastera-dan-gaya-bahasa)$/', 'out' => '/^$/',
            'blurb' => 'Simpulan bahasa, peribahasa, pantun, syair, gurindam, gaya bahasa, unsur prosa dan kesusasteraan Melayu.'),
        'penulisan' => array('name' => 'Penulisan dan Laras Bahasa', 'in' => '/^(penanda-wacana|surat-kiriman-rasmi|jenis-karangan|karangan-berformat-spm|laras-bahasa|sejarah-bahasa-melayu)$/', 'out' => '/^$/',
            'blurb' => 'Penanda wacana, surat kiriman, jenis karangan, karangan berformat, laras bahasa dan sejarah bahasa Melayu.'),
    );
}

function topic_defs_english_se() {
    return array(
        'tenses' => array('name' => 'Tempus', 'in' => '/^(present|past|framtid|future|tempus|verbet-to-be|have-got$|personliga-pronomen)/', 'out' => '/^$/',
            'blurb' => 'to be och have got, present simple och present continuous, past simple och past continuous, present perfect, past perfect och framtid med will och going to.'),
        'nouns-and-pronouns' => array('name' => 'Substantiv, artiklar och pronomen', 'in' => '/^(plural|a-an|possessiva|objektsformer|reflexiva|some-any)/', 'out' => '/^$/',
            'blurb' => 'Plural, a och an, this och that, my, his, her och genitiv, objektsformer, mine och yours, myself och ourselves, some, any, much och many.'),
        'adjectives-and-adverbs' => array('name' => 'Adjektiv och adverb', 'in' => '/^(komparation|adverb|frekvensadverb)/', 'out' => '/^$/',
            'blurb' => 'Komparativ och superlativ, than och as … as, adverb för sätt (quickly, well) och frekvensadverb som always och never.'),
        'modals-and-conditionals' => array('name' => 'Modala verb och if-satser', 'in' => '/^(can-och|have-got-och-can|modala|if-satser|blandade|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can och can’t, must, have to och mustn’t, modala verb i dåtid, if-satser typ 1, 2 och 3 och blandade, I wish, if only och It’s time.'),
        'sentence-structure' => array('name' => 'Frågor, prepositioner och meningsbyggnad', 'in' => '/^(fragord|prepositioner|relativsatser|passiv|indirekt|ing-form|question-tags|participkonstruktioner|sambandsord$|vanliga-fel|rapporterande|inversion|betoning|meningsbyggnad)/', 'out' => '/^$/',
            'blurb' => 'Frågeord, prepositioner, relativsatser, passiv, indirekt tal, -ing eller to, question tags, particip, sambandsord, inversion, betoning och typiska fel för svensktalande.'),
        'vocabulary' => array('name' => 'Ordförråd', 'in' => '/^(siffror|tal-|farger|djur|familj|skolsaker|mat-och|vader|vad-ar-klockan|klockan|hemmet|fritid|i-staden|handla|ordforrad|falska|phrasal|ordbildning|kollokationer)/', 'out' => '/^$/',
            'blurb' => 'Tal, klockan och datum, färger, djur, familj, skolan, mat, hemmet, fritid, staden, resor, medier och miljö samt phrasal verbs, ordbildning, kollokationer och falska vänner.'),
        'reading' => array('name' => 'Läsförståelse', 'in' => '/^(las|lasforstaelse)/', 'out' => '/^$/',
            'blurb' => 'Korta texter (profiler, dagen, mejl, anslag) och sedan berättelser, faktatexter och debattinlägg upp till gymnasienivå – med frågor till texten.'),
        'communication' => array('name' => 'Samtal, skrivande och att formulera om', 'in' => '/^(halsa|vardagssamtal|samtal|forklara|formella|formulera|sambandsord-i)/', 'out' => '/^$/',
            'blurb' => 'Hälsa och presentera sig, artiga frågor, handla, beställa, fråga efter vägen, telefon, formella mejl och brev, argumenterande text och att formulera om på engelska.'),
    );
}

function topic_defs_english_cn() {
    return array(
        'tenses' => array('name' => '时态', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be 动词和 have got，一般现在时和现在进行时，一般过去时和过去进行时，现在完成时，过去完成时，将来时 will 和 be going to。'),
        'nouns-and-pronouns' => array('name' => '名词、冠词和代词', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => '名词复数，a 和 an，this 和 that，物主代词和名词所有格，人称代词、宾格代词、名词性物主代词和反身代词，some、any、much 和 many。'),
        'adjectives-and-adverbs' => array('name' => '形容词和副词', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => '形容词的比较级和最高级，than 和 as … as，方式副词和 always、never 等频度副词。'),
        'modals-and-conditionals' => array('name' => '情态动词和条件句', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can 和 can’t，must、have to 和 mustn’t，情态动词完成式，第一、二、三类条件句和混合条件句，I wish、if only 和 It’s time。'),
        'sentence-structure' => array('name' => '句子结构', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => '疑问词，介词，定语从句，被动语态，间接引语，动名词和不定式，反意疑问句，分词，连接词，倒装句，强调句和常见错误。'),
        'vocabulary' => array('name' => '词汇', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => '数字、时间和日期，颜色、动物、家庭、学校、食物、家居、业余活动、城市、旅行、媒体和环境，还有短语动词、构词法、固定搭配和易混词。'),
        'reading' => array('name' => '阅读理解', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => '从人物介绍、日常生活、邮件和通知，到故事、说明文、议论文和较难的语篇：读短文，回答问题。'),
        'communication' => array('name' => '交际与书面表达', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => '打招呼和自我介绍，礼貌地请求，购物和点餐，问路，打电话和邀请，正式书信和电子邮件，以及高考书面表达。'),
    );
}

function topic_defs_english_vn() {
    return array(
        'tenses' => array('name' => 'Các thì', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be và have got, hiện tại đơn và hiện tại tiếp diễn, quá khứ đơn và quá khứ tiếp diễn, hiện tại hoàn thành, quá khứ hoàn thành, tương lai với will và be going to.'),
        'nouns-and-pronouns' => array('name' => 'Danh từ, mạo từ và đại từ', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'danh từ số nhiều, a và an, this và that, tính từ sở hữu và sở hữu cách, đại từ nhân xưng, đại từ tân ngữ, đại từ sở hữu và đại từ phản thân, some, any, much và many.'),
        'adjectives-and-adverbs' => array('name' => 'Tính từ và trạng từ', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'so sánh hơn và so sánh nhất, than và as … as, trạng từ cách thức và trạng từ tần suất như always, never.'),
        'modals-and-conditionals' => array('name' => 'Động từ khuyết thiếu và câu điều kiện', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can và can’t, must, have to và mustn’t, modal + have V3, câu điều kiện loại 1, 2, 3 và hỗn hợp, I wish, if only và It’s time.'),
        'sentence-structure' => array('name' => 'Cấu trúc câu', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'từ để hỏi, giới từ, mệnh đề quan hệ, câu bị động, câu tường thuật, V-ing và to V, câu hỏi đuôi, phân từ, từ nối, đảo ngữ, câu chẻ và lỗi thường gặp.'),
        'vocabulary' => array('name' => 'Từ vựng', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'số, giờ và ngày tháng, màu sắc, con vật, gia đình, trường học, đồ ăn, nhà cửa, giải trí, thành phố, du lịch, truyền thông và môi trường, cùng cụm động từ, cấu tạo từ, kết hợp từ và từ dễ nhầm.'),
        'reading' => array('name' => 'Đọc hiểu', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'từ giới thiệu nhân vật, sinh hoạt hằng ngày, email và thông báo đến truyện, bài thông tin, bài nghị luận và văn bản khó: đọc đoạn văn, trả lời câu hỏi.'),
        'communication' => array('name' => 'Giao tiếp và viết', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'chào hỏi và giới thiệu, nhờ vả lịch sự, mua sắm và gọi món, hỏi đường, gọi điện và mời, thư và email trang trọng, viết cho kỳ thi tốt nghiệp THPT.'),
    );
}

function topic_defs_english_th() {
    return array(
        'tenses' => array('name' => 'Tense', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be และ have got, present simple และ present continuous, past simple และ past continuous, present perfect, past perfect และอนาคตด้วย will และ be going to'),
        'nouns-and-pronouns' => array('name' => 'คำนาม article และสรรพนาม', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'คำนามพหูพจน์, a และ an, this และ that, คำแสดงความเป็นเจ้าของและ ’s, สรรพนามบุรุษ สรรพนามกรรม สรรพนามแสดงความเป็นเจ้าของ และสรรพนามสะท้อน, some, any, much และ many'),
        'adjectives-and-adverbs' => array('name' => 'คุณศัพท์และกริยาวิเศษณ์', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'ขั้นกว่าและขั้นสุด, than และ as … as, กริยาวิเศษณ์บอกลักษณะ และคำบอกความถี่ เช่น always, never'),
        'modals-and-conditionals' => array('name' => 'Modal verb และ if-clause', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can และ can’t, must, have to และ mustn’t, modal + have V3, if-clause แบบที่ 1, 2, 3 และ mixed, I wish, if only และ It’s time'),
        'sentence-structure' => array('name' => 'โครงสร้างประโยค', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'คำแสดงคำถาม คำบุพบท relative clause, passive voice, reported speech, V-ing และ to V, question tag, participle, คำเชื่อม, inversion, cleft sentence และข้อผิดพลาดที่พบบ่อย'),
        'vocabulary' => array('name' => 'คำศัพท์', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'ตัวเลข เวลาและวันที่ สี สัตว์ ครอบครัว โรงเรียน อาหาร บ้าน ยามว่าง เมือง การเดินทาง สื่อ และสิ่งแวดล้อม รวมถึง phrasal verb การสร้างคำ collocation และคำที่มักสับสน'),
        'reading' => array('name' => 'การอ่าน', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'ตั้งแต่บัตรข้อมูลบุคคล กิจวัตรประจำวัน อีเมล และประกาศ ไปจนถึงเรื่องเล่า ข้อความให้ข้อมูล บทแสดงความคิดเห็น และข้อความที่ยาก: อ่านแล้วตอบคำถาม'),
        'communication' => array('name' => 'การสื่อสารและการเขียน', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'การทักทายและแนะนำตัว การขออย่างสุภาพ การซื้อของและสั่งอาหาร การถามทาง การโทรศัพท์และการเชิญ จดหมายและอีเมลทางการ และการเขียนเพื่อเตรียมสอบ TGAT และ A-Level'),
    );
}

function topic_defs_english_id() {
    return array(
        'tenses' => array('name' => 'Tense', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be dan have got, present simple dan present continuous, past simple dan past continuous, present perfect, past perfect, serta masa depan dengan will dan be going to'),
        'nouns-and-pronouns' => array('name' => 'Kata benda, article, dan kata ganti', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'kata benda jamak, a dan an, this dan that, kata kepemilikan dan ’s, kata ganti orang, objek, kepemilikan, dan refleksif, some, any, much, dan many'),
        'adjectives-and-adverbs' => array('name' => 'Kata sifat dan kata keterangan', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'comparative dan superlative, than dan as … as, kata keterangan cara, dan kata keterangan frekuensi seperti always, never'),
        'modals-and-conditionals' => array('name' => 'Modal verb dan conditional', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can dan can’t, must, have to, dan mustn’t, modal + have V3, conditional tipe 1, 2, 3, dan mixed, I wish, if only, dan It’s time'),
        'sentence-structure' => array('name' => 'Struktur kalimat', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'kata tanya, kata depan, relative clause, kalimat pasif, reported speech, V-ing dan to V, question tag, participle, kata penghubung, inversion, cleft sentence, dan kesalahan yang sering terjadi'),
        'vocabulary' => array('name' => 'Kosakata', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'angka, jam dan tanggal, warna, hewan, keluarga, sekolah, makanan, rumah, waktu luang, kota, perjalanan, media, dan lingkungan, serta phrasal verb, pembentukan kata, collocation, dan kata yang sering tertukar'),
        'reading' => array('name' => 'Membaca', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'dari kartu profil, kegiatan sehari-hari, e-mail, dan pengumuman sampai cerita, teks informasi, teks argumentasi, dan teks yang sulit: baca lalu jawab pertanyaannya'),
        'communication' => array('name' => 'Komunikasi dan menulis', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'menyapa dan berkenalan, meminta dengan sopan, berbelanja dan memesan, menanyakan jalan, bertelepon dan mengundang, surat dan e-mail resmi, serta menulis untuk persiapan TKA dan UTBK-SNBT'),
    );
}

function topic_defs_english_mx() {
    return array(
        'tenses' => array('name' => 'Tiempos verbales', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be y have got, present simple y present continuous, simple past y past continuous, present perfect, past perfect y el futuro con will y going to'),
        'nouns-and-pronouns' => array('name' => 'Sustantivos, artículos y pronombres', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'el plural, a y an, this y that, los posesivos y el ’s, pronombres personales, de objeto, posesivos y reflexivos, some, any, much y many'),
        'adjectives-and-adverbs' => array('name' => 'Adjetivos y adverbios', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'comparativos y superlativos, than y as … as, adverbios de modo y adverbios de frecuencia como always y never'),
        'modals-and-conditionals' => array('name' => 'Verbos modales y condicionales', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can y can’t, must, have to y mustn’t, modales en pasado, condicionales tipo 1, 2, 3 y mixtos, I wish, if only e It’s time'),
        'sentence-structure' => array('name' => 'Estructura de la oración', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'palabras interrogativas, preposiciones, oraciones de relativo, voz pasiva, estilo indirecto, gerundio e infinitivo, question tags, participios, conectores, inversión, oraciones de énfasis y errores frecuentes'),
        'vocabulary' => array('name' => 'Vocabulario', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'números, la hora y las fechas, colores, animales, familia, escuela, comida, casa, tiempo libre, ciudad, viajes, medios y medio ambiente, además de phrasal verbs, formación de palabras, colocaciones y falsos amigos'),
        'reading' => array('name' => 'Comprensión lectora', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'desde perfiles, rutinas, correos y avisos hasta relatos, textos informativos, argumentativos y complejos: lee y contesta'),
        'communication' => array('name' => 'Comunicación y escritura', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'saludar y presentarse, pedir con amabilidad, comprar y ordenar, pedir indicaciones, hablar por teléfono e invitar, cartas y correos formales y escritura para exámenes'),
    );
}

function topic_defs_english_ar() {
    $d = topic_defs_english_es();
    foreach ($d as $k => $v) $d[$k]['blurb'] = str_replace(array('lee y contesta', 'escuela', 'redacción', 'redacciones'), array('leé y contestá', 'escuela', 'escritura', 'textos'), $v['blurb']);
    return $d;
}

function topic_defs_english_es() {
    return array(
        'tenses' => array('name' => 'Tiempos verbales', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be y have got, present simple y present continuous, simple past y past continuous, present perfect, past perfect y el futuro con will y going to'),
        'nouns-and-pronouns' => array('name' => 'Sustantivos, artículos y pronombres', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'el plural, a y an, this y that, los posesivos y el ’s, pronombres personales, de objeto, posesivos y reflexivos, some, any, much y many'),
        'adjectives-and-adverbs' => array('name' => 'Adjetivos y adverbios', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'comparativos y superlativos, than y as … as, adverbios de modo y adverbios de frecuencia como always y never'),
        'modals-and-conditionals' => array('name' => 'Verbos modales y condicionales', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can y can’t, must, have to y mustn’t, modales en pasado, condicionales tipo 1, 2, 3 y mixtos, I wish, if only e It’s time'),
        'sentence-structure' => array('name' => 'Estructura de la oración', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'palabras interrogativas, preposiciones, oraciones de relativo, voz pasiva, estilo indirecto, gerundio e infinitivo, question tags, participios, conectores, inversión, oraciones de énfasis y errores frecuentes'),
        'vocabulary' => array('name' => 'Vocabulario', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'números, la hora y las fechas, colores, animales, familia, escuela, comida, casa, tiempo libre, ciudad, viajes, medios y medio ambiente, además de phrasal verbs, formación de palabras, colocaciones y falsos amigos'),
        'reading' => array('name' => 'Comprensión lectora', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'desde perfiles, rutinas, correos y avisos hasta relatos, textos informativos, argumentativos y complejos: lee y contesta'),
        'communication' => array('name' => 'Comunicación y escritura', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'saludar y presentarse, pedir con amabilidad, comprar y pedir en un restaurante, pedir indicaciones, hablar por teléfono e invitar, cartas y correos formales y escritura para la PAU'),
    );
}

function topic_defs_english_br() {
    return array(
        'tenses' => array('name' => 'Tempos verbais', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be e have got, present simple e present continuous, simple past e past continuous, present perfect, past perfect e o futuro com will e going to'),
        'nouns-and-pronouns' => array('name' => 'Substantivos, artigos e pronomes', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'o plural, a e an, this e that, os possessivos e o ’s, pronomes pessoais, objeto, possessivos e reflexivos, some, any, much e many'),
        'adjectives-and-adverbs' => array('name' => 'Adjetivos e advérbios', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'comparativos e superlativos, than e as … as, advérbios de modo e advérbios de frequência como always e never'),
        'modals-and-conditionals' => array('name' => 'Verbos modais e condicionais', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can e can’t, must, have to e mustn’t, modais no passado, condicionais tipo 1, 2, 3 e mistos, I wish, if only e It’s time'),
        'sentence-structure' => array('name' => 'Estrutura da frase', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'palavras interrogativas, preposições, orações relativas, voz passiva, discurso indireto, gerúndio e infinitivo, question tags, particípios, conectivos, inversão, frases de ênfase e erros frequentes'),
        'vocabulary' => array('name' => 'Vocabulário', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'números, horas e datas, cores, animais, família, escola, comida, casa, tempo livre, cidade, viagens, mídia e meio ambiente, além de phrasal verbs, formação de palavras, colocações e falsos cognatos'),
        'reading' => array('name' => 'Leitura', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'de perfis, rotinas, e-mails e avisos a contos, textos informativos, argumentativos e complexos, como no ENEM: leia e responda'),
        'communication' => array('name' => 'Oralidade e escrita', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'cumprimentar e se apresentar, pedir com educação, fazer compras e pedidos, pedir direções, falar ao telefone e convidar, cartas e e-mails formais e escrita para provas'),
    );
}

function topic_defs_english_tr() {
    return array(
        'tenses' => array('name' => 'Zamanlar', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be ve have got, present simple ve present continuous, simple past ve past continuous, present perfect, past perfect ve will ile going to'),
        'nouns-and-pronouns' => array('name' => 'İsimler, artikeller ve zamirler', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => 'çoğul, a ve an, this ve that, iyelik sıfatları ve ’s, şahıs, nesne, iyelik ve dönüşlülük zamirleri, some, any, much ve many'),
        'adjectives-and-adverbs' => array('name' => 'Sıfatlar ve zarflar', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => 'comparative ve superlative, than ve as … as, durum zarfları ve always, never gibi sıklık zarfları'),
        'modals-and-conditionals' => array('name' => 'Modal fiiller ve koşul cümleleri', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can ve can’t, must, have to ve mustn’t, geçmişte modal, type 1, 2, 3 ve karma koşul, I wish, if only ve It’s time'),
        'sentence-structure' => array('name' => 'Cümle yapısı', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => 'soru kelimeleri, edatlar, relative clauses, passive, dolaylı anlatım, gerund ve infinitive, question tags, participles, bağlaçlar, devrik ve vurgulu cümleler, sık yapılan hatalar'),
        'vocabulary' => array('name' => 'Kelime bilgisi', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => 'sayılar, saat ve tarihler, renkler, hayvanlar, aile, okul, yiyecekler, ev, boş zaman, şehir, yolculuk, medya ve çevre; ayrıca phrasal verbs, kelime türetme, collocations ve yanıltıcı kelimeler'),
        'reading' => array('name' => 'Okuma', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => 'tanıtım kartları, rutinler, e-postalar ve duyurulardan hikâyelere, bilgilendirici, tartışmacı ve zor metinlere kadar: oku ve cevapla'),
        'communication' => array('name' => 'İletişim ve yazma', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => 'selamlaşma ve tanışma, kibarca rica, alışveriş ve sipariş, yol sorma, telefonda konuşma ve davet, resmî mektup ve e-postalar, sınav için yazma'),
    );
}

function topic_defs_english_tw() {
    return array(
        'tenses' => array('name' => '時態', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be 動詞和 have got，現在簡單式和現在進行式，過去簡單式和過去進行式，現在完成式，過去完成式，未來式 will 和 be going to。'),
        'nouns-and-pronouns' => array('name' => '名詞、冠詞和代名詞', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => '名詞複數，a 和 an，this 和 that，所有格形容詞和名詞所有格，人稱代名詞、受格代名詞、所有格代名詞和反身代名詞，some、any、much 和 many。'),
        'adjectives-and-adverbs' => array('name' => '形容詞和副詞', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => '形容詞的比較級和最高級，than 和 as … as，方式副詞和 always、never 等頻率副詞。'),
        'modals-and-conditionals' => array('name' => '助動詞和條件句', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can 和 can’t，must、have to 和 mustn’t，助動詞完成式，第一、二、三類條件句和混合條件句，I wish、if only 和 It’s time。'),
        'sentence-structure' => array('name' => '句子結構', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => '疑問詞，介系詞，關係子句，被動語態，間接引述，動名詞和不定詞，附加問句，分詞，連接詞，倒裝句，強調句和常見錯誤。'),
        'vocabulary' => array('name' => '字彙', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => '數字、時間和日期，顏色、動物、家庭、學校、食物、家居、業餘活動、城市、旅行、媒體和環境，還有片語動詞、構詞法、慣用搭配和易混淆字。'),
        'reading' => array('name' => '閱讀理解', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => '從人物介紹、日常生活、郵件和通知，到故事、說明文、議論文和較難的語篇：讀短文，回答問題。'),
        'communication' => array('name' => '溝通與寫作', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => '打招呼和自我介紹，禮貌地請求，購物和點餐，問路，打電話和邀請，正式書信和電子郵件，以及學測英文作文。'),
    );
}

function topic_defs_english_kr() {
    return array(
        'tenses' => array('name' => '시제', 'in' => '/(present|past-|future|to-be|tenses|have-got)/', 'out' => '/(pronoun|passive|reported|vocabulary|reading)/',
            'blurb' => 'be동사와 have got, 현재시제와 현재진행형, 과거시제와 과거진행형, 현재완료, 과거완료, 미래 표현 will과 be going to.'),
        'nouns-and-pronouns' => array('name' => '명사, 관사, 대명사', 'in' => '/(plural|a-an|possessive|pronoun|some-any)/', 'out' => '/vocabulary/',
            'blurb' => '명사의 복수형, a와 an, this와 that, 소유격과 명사의 소유격, 인칭대명사, 목적격, 소유대명사, 재귀대명사, some, any, much, many.'),
        'adjectives-and-adverbs' => array('name' => '형용사와 부사', 'in' => '/(comparatives|adverbs)/', 'out' => '/^$/',
            'blurb' => '형용사의 비교급과 최상급, than과 as … as, 방법의 부사, always와 never 같은 빈도부사.'),
        'modals-and-conditionals' => array('name' => '조동사와 조건문', 'in' => '/(can-and|-can$|modal|conditional|i-wish|its-time)/', 'out' => '/^$/',
            'blurb' => 'can과 can’t, must, have to, mustn’t, 조동사 + have + 과거분사, 1형·2형·3형 조건문과 혼합 조건문, I wish, if only, It’s time.'),
        'sentence-structure' => array('name' => '문장 구조', 'in' => '/(question-words|prepositions|relative|participles|passive|reported|gerund|question-tags|linking|mistakes|inversion|cleft|sentence-structure|reporting)/', 'out' => '/^$/',
            'blurb' => '의문사, 전치사, 관계사절, 수동태, 간접화법, 동명사와 to부정사, 부가의문문, 분사, 연결어, 도치, 강조 구문, 자주 하는 실수.'),
        'vocabulary' => array('name' => '어휘', 'in' => '/(vocabulary|numbers|telling-the-time|time-and-daily|colours|animals|family|food|weather|school-things|home-and|hobbies|town|shopping|phrasal|word-formation|collocations|confusing|ordinal)/', 'out' => '/(reading|dialogues|mediation|formal|writing)/',
            'blurb' => '수, 시각, 날짜, 색깔, 동물, 가족, 학교, 음식, 집, 여가, 도시, 여행, 미디어, 환경, 그리고 구동사, 단어 만들기, 연어, 콩글리시.'),
        'reading' => array('name' => '읽기', 'in' => '/reading/', 'out' => '/^$/',
            'blurb' => '인물 소개, 하루 일과, 이메일, 안내문부터 이야기, 설명하는 글, 논설문, 어려운 글까지: 글을 읽고 물음에 답해요.'),
        'communication' => array('name' => '의사소통과 글쓰기', 'in' => '/(dialogues|mediation|greetings|formal|writing)/', 'out' => '/^$/',
            'blurb' => '인사와 자기소개, 공손한 부탁, 쇼핑과 주문, 길 묻기, 전화와 초대, 격식 있는 편지와 이메일, 영어 글쓰기.'),
    );
}

function topic_defs($country = null, $subject = null) {
    if ($country === 'jp' || $country === 'no' || $country === 'dk') return array();   // Japan, Norway, Denmark: no topic pages yet
    if ($subject === 'social-studies') return topic_defs_social_us();
    if (in_array($subject, array('spanish', 'french', 'german'), true) && in_array($country, array('us', 'uk'), true)) return topic_defs_foreign_lang($country, $subject);
    if ($country === 'uk' && $subject === 'history') return topic_defs_history_uk();
    if ($country === 'uk' && $subject === 'geography') return topic_defs_geography_uk();
    if ($subject === 'ela' || (in_array($country, array('ca-on', 'ca-bc', 'ph'), true) && in_array($subject, array('language', 'english', 'english-language-arts'), true))) return topic_defs_ela();
    if ($subject === 'english' && in_array($country, array('uk', 'au', 'sg', 'in', 'za', 'ng', 'ie', 'nz', 'my'), true)) return topic_defs_english_uk();
    if ($subject === 'english' && $country === 'kr') return topic_defs_english_kr();
    if ($subject === 'english' && $country === 'cn') return topic_defs_english_cn();
    if ($subject === 'english' && $country === 'tw') return topic_defs_english_tw();
    if ($subject === 'english' && $country === 'vn') return topic_defs_english_vn();
    if ($subject === 'english' && $country === 'th') return topic_defs_english_th();
    if ($subject === 'english' && $country === 'id') return topic_defs_english_id();
    if ($subject === 'english' && $country === 'mx') return topic_defs_english_mx();
    if ($subject === 'english' && $country === 'es') return topic_defs_english_es();
    if ($subject === 'english' && $country === 'ar') return topic_defs_english_ar();
    if ($subject === 'english' && $country === 'br') return topic_defs_english_br();
    if ($subject === 'english' && $country === 'tr') return topic_defs_english_tr();
    if ($subject === 'english' && $country === 'it') return topic_defs_english_it();
    if ($subject === 'english' && ($country === 'fr' || $country === 'be-fr')) return topic_defs_english_fr();
    if ($subject === 'deutsch' && $country === 'de') return topic_defs_deutsch_de();
    if ($subject === 'deutsch' && ($country === 'at' || $country === 'ch')) return topic_defs_deutsch_dach($country);
    if ($subject === 'francais' && $country === 'fr') return topic_defs_francais_fr();
    if ($subject === 'francais' && $country === 'be-fr') { $t = topic_defs_francais_fr(); foreach ($t as $k => $v) { $t[$k]['in'] = str_replace('pour-le-brevet', 'pour-le-ce1d', $v['in']); $t[$k]['blurb'] = str_replace(array('du brevet', 'au brevet', 'brevet', ' du bac', ' bac'), array('du CE1D', 'au CE1D', 'CE1D', ' des examens', ' examens'), $v['blurb']); } return $t; }
    if ($subject === 'italiano' && $country === 'it') return topic_defs_italiano_it();
    if ($subject === 'portugues' && $country === 'br') return topic_defs_portugues_br();
    if ($subject === 'yuwen' && $country === 'cn') return topic_defs_yuwen_cn();
    if ($subject === 'guoyu' && $country === 'tw') return topic_defs_guoyu_tw();
    if ($subject === 'korean' && $country === 'kr') return topic_defs_korean_kr();
    if ($subject === 'nederlands' && ($country === 'nl' || $country === 'be-vl')) return topic_defs_nederlands_nl();
    if ($subject === 'svenska' && $country === 'se') return topic_defs_svenska_se();
    if ($subject === 'norsk' && $country === 'no') return topic_defs_norsk_no();
    if ($subject === 'dansk' && $country === 'dk') return topic_defs_dansk_dk();
    if ($subject === 'bahasa-indonesia' && $country === 'id') return topic_defs_bahasa_indonesia_id();
    if ($subject === 'bahasa-melayu' && $country === 'my') return topic_defs_bahasa_melayu_my();
    if ($subject === 'turkce' && $country === 'tr') return topic_defs_turkce_tr();
    if ($subject === 'polski' && $country === 'pl') return topic_defs_polski_pl();
    if ($subject === 'tieng-viet' && $country === 'vn') return topic_defs_tieng_viet_vn();
    if ($subject === 'phasa-thai' && $country === 'th') return topic_defs_phasa_thai_th();
    if ($subject === 'lengua' && $country === 'es') return topic_defs_lengua_es();
    if ($subject === 'espanol' && $country === 'mx') return topic_defs_lengua_es();
    if ($subject === 'lengua' && $country === 'ar') return topic_defs_lengua_es();
    if ($subject === 'english' && ($country === 'de' || $country === 'at')) return topic_defs_english_de();
    if ($subject === 'english' && ($country === 'nl' || $country === 'be-vl')) return topic_defs_english_nl();
    if ($subject === 'english' && $country === 'pl') return topic_defs_english_pl();
    if ($subject === 'english' && $country === 'se') return topic_defs_english_se();
    if ($subject === 'english' && $country === 'ch') { $d = topic_defs_english_de(); foreach ($d as $k => $v) $d[$k]['blurb'] = str_replace('ß', 'ss', $v['blurb']); return $d; }
    if ($subject === 'computing' && $country === 'th') return topic_defs_computing_th();
    if ($subject === 'computing' || $subject === 'computer-science' || $subject === 'digital-technologies' || $subject === 'coding-and-robotics') return topic_defs_computing();
    if ($subject === 'informatik' && $country === 'ch') { $d = topic_defs_informatik_de(); foreach ($d as $k => $v) $d[$k]['blurb'] = str_replace('ß', 'ss', $v['blurb']); return $d; }
    if ($subject === 'informatik') return topic_defs_informatik_de();
    if ($subject === 'informatique') return topic_defs_informatique_fr();
    if ($subject === 'informatica' && $country === 'it') return topic_defs_informatica_it();
    if ($subject === 'informatica' && ($country === 'nl' || $country === 'be-vl')) return topic_defs_informatica_nl();
    if ($subject === 'programmering' && $country === 'se') return topic_defs_programmering_se();
    if ($subject === 'informatyka' && $country === 'pl') return topic_defs_informatyka_pl();
    if ($subject === 'computacao' && $country === 'br') return topic_defs_computacao_br();
    if ($subject === 'tecnologia-y-digitalizacion' && $country === 'es') return topic_defs_tecnologia_es();
    if ($subject === 'cultura-digital' && $country === 'mx') return topic_defs_cultura_digital_mx();
    if ($subject === 'educacion-digital' && $country === 'ar') return topic_defs_educacion_digital_ar();
    if ($subject === 'informatika' && $country === 'id') return topic_defs_informatika_id();
    if ($subject === 'bilisim' && $country === 'tr') return topic_defs_bilisim_tr();
    if ($subject === 'informatics' && $country === 'kr') return topic_defs_informatics_kr();
    if ($subject === 'informatics' && $country === 'tw') return topic_defs_informatics_tw();
    if ($subject === 'informatics' && $country === 'cn') return topic_defs_informatics_cn();
    if ($subject === 'tin-hoc' && $country === 'vn') return topic_defs_tin_hoc_vn();
    if ($subject === 'english') return array();
    if ($subject === 'science' && $country === 'pl') return topic_defs_science_pl();
    if ($country === 'pl' && $subject !== 'science') return topic_defs_pl();
    if ($subject === 'science' && ($country === 'nl' || $country === 'be-vl')) return topic_defs_science_nl();
    if (($country === 'nl' || $country === 'be-vl') && $subject !== 'science') return topic_defs_nl();
    if ($subject === 'science' && ($country === 'de' || $country === 'at')) return topic_defs_science_de();
    if ($subject === 'science' && $country === 'ch') return topic_defs_science_ch();
    if ($subject === 'science' && ($country === 'fr' || $country === 'be-fr')) return topic_defs_science_fr();
    if ($subject === 'science' && ($country === 'es' || $country === 'mx' || $country === 'ar')) return topic_defs_science_es();
    if ($subject === 'science' && $country === 'it') return topic_defs_science_it();
    if ($subject === 'science' && $country === 'br') return topic_defs_science_br();
    if ($subject === 'science' && $country === 'se') return topic_defs_science_se();
    if ($subject === 'science' && $country === 'id') return topic_defs_science_id();
    if ($subject === 'science' && $country === 'vn') return topic_defs_science_vn();
    if ($subject === 'science' && $country === 'tr') return topic_defs_science_tr();
    if ($subject === 'science' && $country === 'th') return topic_defs_science_th();
    if ($subject === 'science' && $country === 'kr') return topic_defs_science_kr();
    if ($subject === 'science' && $country === 'cn') return topic_defs_science_cn();
    if ($subject === 'science' && $country === 'tw') return topic_defs_science_tw();
    if ($subject === 'science') return topic_defs_science($country);
    if ($country === 'br') return topic_defs_br();
    if ($country === 'es' || $country === 'mx' || $country === 'ar') return topic_defs_es();
    if ($country === 'tw') return topic_defs_tw();
    if ($country === 'cn') return topic_defs_cn();
    if ($country === 'kr') return topic_defs_kr_all();
    if ($country === 'de' || $country === 'at') return topic_defs_de();
    if ($country === 'ch') return topic_defs_ch();
    if ($country === 'fr' || $country === 'be-fr') return topic_defs_fr();
    if ($country === 'it') return topic_defs_it();
    if ($country === 'id') return topic_defs_id();
    if ($country === 'tr') return topic_defs_tr();
    if ($country === 'se') return topic_defs_se();
    if ($country === 'vn') return topic_defs_vn();
    if ($country === 'th') return topic_defs_th();
    $d = array(
        'fractions' => array('name' => 'Fractions',
            'in' => '/fraction|halves|thirds|fourths|quarters|mixed-num|improper|fair-shares|partition-shapes|operations-with-rational/',
            'out' => '/decimals-tenths|algebraic-fractions|fractional-equations/',
            'blurb' => 'Start with halves and quarters, then move on to equivalent fractions, comparing fractions, mixed numbers, and adding, subtracting, multiplying and dividing fractions.'),
        'decimals' => array('name' => 'Decimals',
            'in' => '/decimal|thousandths/', 'out' => '/^$/',
            'blurb' => 'Tenths and hundredths first, then place value, comparing and rounding decimals, and adding, subtracting, multiplying and dividing with decimals.'),
        'percents' => array('name' => 'Percents', 'name_gb' => 'Percentages',
            'in' => '/percent|discount|compound-interest/', 'out' => '/^$/',
            'blurb' => 'What percent means, converting between fractions, decimals and percents, finding a percent of an amount, discounts and percent change.',
            'blurb_gb' => 'What percentage means, converting between fractions, decimals and percentages, finding a percentage of an amount, discounts and percentage change.'),
        'ratios-and-rates' => array('name' => 'Ratios and Rates',
            'in' => '/(^|-)ratios?(-|$)|(^|-)rates?(-|$)|proportion|scaling|speed/', 'out' => '/trigonometric|rates-of-change|proportionality-and-similarity/',
            'blurb' => 'Writing ratios, equivalent ratios and ratio tables, unit rates, proportional reasoning and ratio word problems.'),
        'multiplication' => array('name' => 'Multiplication',
            'in' => '/multipl|times-table|arrays|equal-groups|twos-doubling/',
            'out' => '/fraction|decimal|integer|polynomial|scientific|multiples/',
            'blurb' => 'Equal groups and arrays, multiplication facts and tables, multiplying by 10 and 100, and multi-digit multiplication with word problems.'),
        'division' => array('name' => 'Division',
            'in' => '/divi|sharing|equal-groups|fair-shares/',
            'out' => '/fraction|decimal|integer|polynomial|divisib/',
            'blurb' => 'Sharing and grouping, division facts, remainders, short division and long division with word problems.'),
        'addition-and-subtraction' => array('name' => 'Addition and Subtraction',
            'in' => '/add|subtract|number-bonds|make-10|making-10|10-more-and-10-less|ways-to-make|decompose-numbers|decomposing-numbers|ten-more|change-in-quantity|word-problems|part-part-whole|taking-away|problem-solving-to|mental-mathematics|story-sums/',
            'out' => '/fraction|decimal|integer|polynomial|mixed-num|multiplicative|ratio|segment-addition|quadratic|multiplication-and-division-word|measurement-word/',
            'blurb' => 'Number bonds and facts to 20, mental strategies, adding and subtracting with regrouping, and multi-step word problems.',
            'blurb_gb' => 'Number bonds and facts to 20, mental strategies, column addition and subtraction, and multi-step word problems.'),
        'place-value' => array('name' => 'Place Value and Numbers',
            'in' => '/place-value|numbers-to|numbers-up-to|(^|-)count|tens-and-ones|compare-t|comparing-numbers|writing-numbers|roman|large-numbers|billions|ordinal|odd-and-even|skip-counting|powers-and-large|subitising|subitizing|one-more-and-one-less|comparing-quantities|ordering-numbers|^number-lines$|^10-more-10-less|^whole-numbers$|comparing-and-ordering-to|number-symbols-and-names/',
            'out' => '/counterexample|money|coins|fraction|sort-and-count|decompose|decomposing|counting-principle/',
            'blurb' => 'Counting, tens and ones, place value to millions and beyond, comparing and ordering numbers, and odd and even numbers.'),
        'rounding-and-estimation' => array('name' => 'Rounding and Estimation',
            'in' => '/round|estimat|benchmark|calculation-techniques/', 'out' => '/^$/',
            'blurb' => 'Rounding to the nearest 10, 100 and 1000, rounding decimals, and estimating to check answers.'),
        'order-of-operations' => array('name' => 'Order of Operations',
            'in' => '/order-of-operations|numerical-expressions|calculating-with-whole-numbers/', 'out' => '/^$/',
            'blurb' => 'Which operation comes first, working with brackets and exponents, and writing number problems as one expression.'),
        'factors-and-multiples' => array('name' => 'Factors, Multiples and Primes',
            'in' => '/factor|prime|gcf|multiples|divisib/', 'out' => '/multiples-of-10|(?<!prime-)factoris|factoring|missing-factors|factor-theorem/',
            'blurb' => 'Factors and multiples, prime and composite numbers, common factors and common multiples.'),
        'exponents-and-roots' => array('name' => 'Exponents and Square Roots', 'name_gb' => 'Powers, Roots and Indices',
            'in' => '/exponent|irrational|square-root|squares-cubes|perfect-square|cube-root|scientific|powers|square-numbers|indices|index-|standard-form|radical|logarithm|surds/', 'out' => '/powers-of-10|hyperbolic-and-exponential/',
            'blurb' => 'Powers and exponents, perfect squares, square roots and cube roots, and scientific notation.',
            'blurb_gb' => 'Powers and index laws, square and cube numbers, square roots and cube roots, and standard form.'),
        'integers' => array('name' => 'Integers and Negative Numbers',
            'in' => '/integer|negative|absolute|rational-number|real-numbers/', 'out' => '/irrational|absolute-value-equations|absolute-value-functions|absolute-deviation/',
            'blurb' => 'Negative numbers on the number line, comparing integers, absolute value, and adding, subtracting, multiplying and dividing integers.'),
        'algebra' => array('name' => 'Algebra, Equations and Patterns',
            'in' => '/pattern|algebra|direct-variation|formulas-and-solving|^factoring$|^(products-and-)?factorisation$|^parallel-and-perpendicular-lines$|independent-and-dependent-quantities|expression|equation|inequalit|slope|function|equal-sign|equality|equal-and-not|number-sentences|relation|polynomial|missing-numbers|sequence|substitution|expanding|expansion|subject-of|simultaneous|^solving-linear-systems$|^rearranging-formulas$|factor-theorem|quadratic|straight-line|linear-graphs|exponential-graphs|domain-and-range|logarithm|complex-numbers|binomial-theorem|input-output|multi-step-problems|vertex-form|parabolas|discontinuities|end-behavior|nature-of-roots|sigma-notation/',
            'out' => '/geometry-of-straight-lines|triangle-inequality|distance-slope-and-midpoint|order-of-operations-and|angle-relationships|correlation|equations-of-circles|trigonometric|special-angles/',
            'blurb' => 'Number and shape patterns, the equal sign, missing numbers, expressions, one- and two-step equations, inequalities and linear relations.'),
        'quadratics' => array('name' => 'Quadratic Equations and Functions',
            'in' => '/quadratic|nature-of-roots|factoring-polynomials|^factoring$|completing-the-square|vertex-form|parabolas/', 'out' => '/^$/',
            'blurb' => 'Factoring quadratics, solving by factoring, square roots, completing the square and the quadratic formula, and graphing parabolas.',
            'blurb_gb' => 'Expanding and factorising quadratics, solving quadratic equations, completing the square and quadratic graphs.'),
        'money' => array('name' => 'Money and Financial Literacy',
            'in' => '/money|coins|financial|budget|best-buys|interest|exchange|discount-gst|finance|credit-and-loans|saving-and-investing|paying-for-college|annuities|^growth-and-decay$/', 'out' => '/^$/',
            'blurb' => 'Counting coins and bills, making change, budgets, discounts and tax, saving and interest.',
            'blurb_gb' => 'Counting coins and notes, giving change, budgets, discounts, saving and interest.'),
        'time' => array('name' => 'Time',
            'in' => '/time|clock|calendar|days-weeks|days-of-the-week|timetables|duration|elapsed/', 'out' => '/times-table|speed-distance|over-time/',
            'blurb' => 'Telling time on analog and digital clocks, a.m. and p.m., the 24-hour clock, elapsed time and calendars.',
            'blurb_gb' => 'Telling the time on analogue and digital clocks, the 12- and 24-hour clock, how long things take, and calendars.'),
        'measurement' => array('name' => 'Measurement',
            'in' => '/measur|^temperature$|length|mass|capacity|metric|convert|scales|conversion|units-and|liquid-volume|weight/', 'out' => '/angle|converting-fractions|geometric|arc-length|trigonometric|parametric/',
            'blurb' => 'Measuring length, mass and capacity, reading scales, and converting between units.'),
        'area-and-perimeter' => array('name' => 'Area and Perimeter',
            'in' => '/area|perimeter|dimensional-change/', 'out' => '/surface-area-nets|surface-area-of|surface-area-and|area-rules/',
            'blurb' => 'Perimeter by counting and by adding sides, area of rectangles, triangles and other polygons, and area of circles.'),
        'volume' => array('name' => 'Volume and Surface Area',
            'in' => '/volume|surface-area|dimensional-change/', 'out' => '/liquid-volume/',
            'blurb' => 'Volume by counting cubes, volume of cubes, cuboids, prisms and cylinders, capacity, and surface area from nets.'),
        'angles' => array('name' => 'Angles',
            'in' => '/(^|-)angles?(-|$)|turns|transversal|geometry-of-straight-lines/', 'out' => '/special-angles|double-angles/',
            'blurb' => 'Right, acute and obtuse angles, measuring with a protractor, angles on a line and at a point, and angles in shapes.'),
        'shapes' => array('name' => '2D and 3D Shapes',
            'in' => '/shape|midsegment|polygon|quadrilateral|triangle|circles|circumference|prism|3d|2d|nets|objects|parallelogram|rectangles-and-squares|lines-angles|perpendicular|congruence|classify-two|classifying-two|pythagor|trigonometr|arcs-and|elevations|law-of-sines|points-lines|cross-section|euclidean-geometry/',
            'out' => '/^parallel-and-perpendicular-lines$|circle-graph|number-shape|composite-area|similar-shapes|area-of|trigonometric|special-angles/',
            'blurb' => 'Naming and sorting 2D shapes and 3D objects, sides and vertices, triangles and quadrilaterals, circles, nets and solids.'),
        'circles' => array('name' => 'Circles',
            'in' => '/circle|circum|arc-length|arcs-and|sector|chords-and-tangents/', 'out' => '/circle-graph|bisector/',
            'blurb' => 'Parts of a circle, circumference and area, arc length and sectors, central and inscribed angles, tangents and equations of circles.',
            'blurb_gb' => 'Parts of a circle, circumference and area, arcs and sectors, angles in circles and tangents.'),
        'congruence-and-similarity' => array('name' => 'Congruence and Similarity',
            'in' => '/congruen|similar/', 'out' => '/similar-fractions|dissimilar/',
            'blurb' => 'Congruent figures, the SSS, SAS, ASA, AAS and HL shortcuts, similar figures, scale factors and similar triangles.'),
        'symmetry-and-transformations' => array('name' => 'Symmetry and Transformations',
            'in' => '/symmetr|transform|reflection|translation|tessellation|scale-|similar|dilation/', 'out' => '/properties-of-circles|transformations-of-(linear|quadratic)-functions|similar-fractions|dissimilar|proportionality-and-similarity/',
            'blurb' => 'Lines of symmetry, slides, flips and turns, combining transformations, tessellations and scale drawings.'),
        'coordinates-and-position' => array('name' => 'Coordinates and Position',
            'in' => '/coordinat|cartesian|position|direction|maps|location|grid-ref|bearing|loci|distance-and-midpoint|distance-slope-and-midpoint|gradient-midpoint|segments-midpoints|equations-of-circles|conic-sections|ellipses-and-hyperbolas|analytical-geometry/', 'out' => '/composition|velocity/',
            'blurb' => 'Position and direction words, maps and grid references, plotting points and the coordinate plane.'),
        'data-and-graphs' => array('name' => 'Data and Graphs',
            'in' => '/graph|chart|data|plot|stem-and-leaf|tally|pictogra|mean|median|average|statistic|central-tendency|sorting|sort-and-count|two-way|organize|sampling|random-samples|distribution|correlation|statistical-studies|standard-deviation/',
            'out' => '/geometric-mean|bisectors-and-medians|straight-line-graphs|linear-graphs|quadratic-graphs|graphing-|graphs-of-sine|graphs-of-trigonometric|polar-coordinates|exponential-graphs/',
            'blurb' => 'Tally charts, picture graphs and bar graphs, line plots and line graphs, pie charts, the mean, median and mode, and random samples.',
            'blurb_gb' => 'Tally charts, pictograms and bar charts, line graphs and pie charts, and the mean.'),
        'vectors-and-matrices' => array('name' => 'Vectors and Matrices',
            'in' => '/vector|matri/', 'out' => '/^$/',
            'blurb' => 'Vectors in component form, magnitude and direction, vector operations and the dot product, matrix operations, determinants and inverse matrices.'),
        'trigonometry' => array('name' => 'Trigonometry',
            'in' => '/trigonometr|(^|-)sines?(-|$)|cosine|unit-circle|sum-and-difference-formulas|angles-of-elevation|three-dimensions|sinusoidal|degrees-radians|angular-velocity|special-angles|reduction-formulae|double-angles/', 'out' => '/^$/',
            'blurb' => 'Sine, cosine and tangent in right triangles, the laws of sines and cosines, radians and the unit circle, and graphs of sine and cosine.'),
        'calculus' => array('name' => 'Differential Calculus',
            'in' => '/limits-and-first|differentiation|equations-of-tangents|cubic-functions|optimisation/', 'out' => '/^$/',
            'blurb' => 'Limits and first principles, the rules of differentiation, equations of tangents, cubic graphs with stationary points, and optimisation and rates of change.'),
        'probability' => array('name' => 'Probability',  'name_au' => 'Chance and Probability',
            'in' => '/probab|chance|sample-spaces|likelihood|permutations-and-combinations|expected-value|^venn-diagrams|compound-events-and-tree/', 'out' => '/^$/',
            'blurb' => 'Likelihood words, spinners and number cubes, probability as a fraction, experiments and tree diagrams.'),
    );
    if ($country === 'ng') {
        // Nigeria (NERDC topic names): open sentences are algebra, LCM is factors and multiples, decimal fractions are decimals
        $d['algebra']['in'] = substr($d['algebra']['in'], 0, -1) . '|open-sentences/';
        $d['factors-and-multiples']['in'] = substr($d['factors-and-multiples']['in'], 0, -1) . '|lowest-common-multiple/';
        $d['multiplication']['out'] = substr($d['multiplication']['out'], 0, -1) . '|lowest-common-multiple/';
        $d['fractions']['out'] = substr($d['fractions']['out'], 0, -1) . '|^decimal-fractions$/';
        // Primary 1 to JSS 3: directed numbers, commercial arithmetic, variation, number bases
        $d['integers']['in'] = substr($d['integers']['in'], 0, -1) . '|directed-numbers/';
        $d['factors-and-multiples']['in'] = substr($d['factors-and-multiples']['in'], 0, -1) . '|lcm-and-hcf/';
        $d['place-value']['in'] = substr($d['place-value']['in'], 0, -1) . '|tens-and-units/';
        $d['money']['in'] = substr($d['money']['in'], 0, -1) . '|commercial-arithmetic|compound-interest/';
        $d['rounding-and-estimation']['in'] = substr($d['rounding-and-estimation']['in'], 0, -1) . '|approximation/';
        $d['ratios-and-rates']['in'] = substr($d['ratios-and-rates']['in'], 0, -1) . '|^variation$/';
        $d['algebra']['in'] = substr($d['algebra']['in'], 0, -1) . '|quantitative-reasoning/';
        $d['shapes']['out'] = substr($d['shapes']['out'], 0, -1) . '|counting-objects/';
        $d['measurement']['out'] = substr($d['measurement']['out'], 0, -1) . '|central-tendency|area-and-volume-of-solids/';
        $d['area-and-perimeter']['out'] = substr($d['area-and-perimeter']['out'], 0, -1) . '|area-and-volume-of-solids/';
        // SSS 1 to 3
        $d['data-and-graphs']['in'] = substr($d['data-and-graphs']['in'], 0, -1) . '|cumulative-frequency|measures-of-dispersion/';
        $d['data-and-graphs']['out'] = substr($d['data-and-graphs']['out'], 0, -1) . '|graphs-of-quadratic|trigonometric-graphs/';
        $d['measurement']['in'] = substr($d['measurement']['in'], 0, -1) . '|longitude-and-latitude/';
        $d['measurement']['out'] = substr($d['measurement']['out'], 0, -1) . '|measures-of-dispersion/';
        $d['circles']['in'] = substr($d['circles']['in'], 0, -1) . '|chords-and-tangents/';
        $d['calculus']['in'] = substr($d['calculus']['in'], 0, -1) . '|^integration$/';
        $d['number-bases'] = array('name' => 'Number Bases', 'in' => '/number-bases|binary-numbers/', 'out' => '/^$/',
            'blurb' => 'Binary numbers and other bases: place values, changing to and from base ten, and adding, subtracting and multiplying in other bases.');
    }
    if ($country === 'ca-on') {
        // Ontario MCV4U Calculus and Vectors: the calculus strands
        $d['calculus']['name'] = 'Calculus';
        $d['calculus']['blurb'] = 'Rates of change and limits, the definition of the derivative, the power, product, quotient and chain rules, derivatives of exponential and trigonometric functions, curve sketching and optimization.';
        $d['calculus']['in'] = substr($d['calculus']['in'], 0, -1) . '|^rates-of-change-and-limits$|^the-derivative-and-the-power-rule$|^product-quotient-and-chain-rules$|^derivatives-of-exponential-and-trigonometric-functions$|^curve-sketching-and-optimization$/';
        foreach ($d as $k => $v) if ($k !== 'calculus') $d[$k]['out'] = substr($d[$k]['out'], 0, -1) . '|^rates-of-change-and-limits$|^the-derivative-and-the-power-rule$|^product-quotient-and-chain-rules$|^derivatives-of-exponential-and-trigonometric-functions$|^curve-sketching-and-optimization$/';
    }
    if ($country === 'ca-bc' || $country === 'ca-ab') {
        // B.C. Calculus 12 and Alberta Mathematics 31 (same units)
        $d['calculus']['name'] = 'Calculus';
        $d['calculus']['blurb'] = 'Limits and continuity, the definition of the derivative, the rules of differentiation, related rates and optimization, antiderivatives, definite integrals, areas between curves and differential equations.';
        $d['calculus']['in'] = substr($d['calculus']['in'], 0, -1) . '|^limits-and-the-derivative$|^continuity-and-differentiability$|^derivatives-tangents|^product-and-quotient-rules$|^applications-of-derivatives$|^antiderivatives|^integration-techniques$|^areas-between-curves$|^differential-equations$/';
        foreach ($d as $k => $v) if ($k !== 'calculus') $d[$k]['out'] = substr($d[$k]['out'], 0, -1) . '|^areas-between-curves$|^antiderivatives|^applications-of-derivatives$/';

        $d['algebra']['out'] = substr($d['algebra']['out'], 0, -1) . '|^differential-equations$/';
        // B.C. Foundations of Mathematics 11 and 12
        $d['data-and-graphs']['in'] = substr($d['data-and-graphs']['in'], 0, -1) . '|^confidence-intervals-and-margin-of-error$/';
        $d['probability']['in'] = substr($d['probability']['in'], 0, -1) . '|^set-theory-and-venn-diagrams$/';
    }
    if ($country === 'uk' || $country === 'au' || $country === 'sg' || $country === 'ie' || $country === 'nz' || $country === 'my') {
        // A level (Year 12 and 13), and AU senior secondary (Year 11 and 12): calculus, the binomial and normal distributions, partial fractions, mechanics
        $d['calculus']['name'] = 'Calculus';
        $d['calculus']['blurb'] = 'Differentiation, tangents and stationary points, the chain rule, integration techniques, areas under curves, numerical methods and differential equations.';
        $d['calculus']['in'] = substr($d['calculus']['in'], 0, -1) . '|^integration|numerical-methods|differential-equations|maclaurin/';
        $d['probability']['in'] = substr($d['probability']['in'], 0, -1) . '|binomial-distribution|normal-distribution/';
        $d['data-and-graphs']['out'] = substr($d['data-and-graphs']['out'], 0, -1) . '|binomial-distribution|normal-distribution/';
        $d['fractions']['out'] = substr($d['fractions']['out'], 0, -1) . '|partial-fractions/';
        $d['algebra']['in'] = substr($d['algebra']['in'], 0, -1) . '|partial-fractions/';
        // GCSE histograms, iteration and algebraic proof; A level proof, the product and quotient rules and hypothesis tests
        $d['data-and-graphs']['in'] = substr($d['data-and-graphs']['in'], 0, -1) . '|^histograms$/';
        $d['data-and-graphs']['out'] = substr($d['data-and-graphs']['out'], 0, -1) . '|velocity-time/';
        $d['time']['out'] = substr($d['time']['out'], 0, -1) . '|velocity-time/';
        $d['algebra']['in'] = substr($d['algebra']['in'], 0, -1) . '|^iteration$|^proof$/';
        $d['calculus']['in'] = substr($d['calculus']['in'], 0, -1) . '|product-and-quotient-rules/';
        $d['probability']['in'] = substr($d['probability']['in'], 0, -1) . '|hypothesis-testing/';
        $d['mechanics'] = array('name' => 'Mechanics', 'in' => '/kinematics|newtons-laws|moments-and-friction|projectiles|velocity-time-graphs/', 'out' => '/^$/',
            'blurb' => 'Constant acceleration and velocity–time graphs, forces and Newton\'s laws, connected particles, moments, friction and inclined planes, and projectiles.');
    }
    if ($country === 'in') {
        // India (NCERT chapter names): Real Numbers is HCF, LCM and irrational numbers; Arithmetic Progressions are sequences
        $d['factors-and-multiples']['in'] = substr($d['factors-and-multiples']['in'], 0, -1) . '|^real-numbers$/';
        $d['exponents-and-roots']['in'] = substr($d['exponents-and-roots']['in'], 0, -1) . '|^real-numbers$|^number-systems$/';
        $d['integers']['out'] = substr($d['integers']['out'], 0, -1) . '|^real-numbers$/';
        $d['algebra']['in'] = substr($d['algebra']['in'], 0, -1) . '|progression/';
        $d['shapes']['out'] = substr($d['shapes']['out'], 0, -1) . '|trigonometr|areas-related|surface-areas/';
        $d['area-and-perimeter']['out'] = substr($d['area-and-perimeter']['out'], 0, -1) . '|surface-areas/';
        // Class 9: Heron's Formula is the area of a triangle; Euclid's Geometry is points, lines and angles
        $d['area-and-perimeter']['in'] = substr($d['area-and-perimeter']['in'], 0, -1) . '|heron/';
        $d['angles']['in'] = substr($d['angles']['in'], 0, -1) . '|euclid/';
        // Class 9 from 2026-27 (Ganita Manjari)
        $gm = array(
            'algebra' => '^introduction-to-linear-polynomials$|^exploring-algebraic-identities$|^sequences-and-progressions$',
            'area-and-perimeter' => '^area-and-perimeter$', 'circles' => '^area-and-perimeter$',
            'probability' => '^introduction-to-probability$', 'data-and-graphs' => '^understanding-data$',
            'angles' => '^propositions-and-their-converses$', 'congruence-and-similarity' => '^propositions-and-their-converses$',
            'factors-and-multiples' => '^the-world-of-algorithms$',
        );
        foreach ($gm as $k => $re) if (isset($d[$k])) $d[$k]['in'] = substr($d[$k]['in'], 0, -1) . '|' . $re . '/';
        $d['coordinates-and-position']['out'] = substr($d['coordinates-and-position']['out'], 0, -1) . (strlen($d['coordinates-and-position']['out']) > 2 ? '|' : '') . '^propositions-/';
        // Classes 6-8 (Ganita Prakash chapter names)
        $gp = array(
            'factors-and-multiples' => '^prime-time$|common-ground|^number-play$',
            'exponents-and-roots' => 'square-and-a-cube|^power-play$',
            'place-value' => 'story-of-numbers',
            'integers' => 'other-side-of-zero|operations-with-integers',
            'decimals' => 'peek-beyond-the-point',
            'percents' => 'fractions-in-disguise',
            'algebra' => 'finding-the-unknown|we-distribute',
            'data-and-graphs' => 'connecting-the-dots|dots-and-lines',
            'angles' => 'parallel-and-intersecting|three-intersecting|constructions-and-tilings',
            'shapes' => 'three-intersecting|constructions-and-tilings|playing-with-constructions|geometric-themes',
            'circles' => 'playing-with-constructions',
            'congruence-and-similarity' => 'geometric-twins',
        );
        foreach ($gp as $k => $re) $d[$k]['in'] = substr($d[$k]['in'], 0, -1) . '|' . $re . '/';
        $d['time']['out'] = substr($d['time']['out'], 0, -1) . '|^prime-time$/';
        $d['rounding-and-estimation']['out'] = substr($d['rounding-and-estimation']['out'], 0, -1) . '|common-ground/';
        $d['multiplication']['out'] = substr($d['multiplication']['out'], 0, -1) . '|we-distribute/';
        $d['congruence-and-similarity']['in'] = substr($d['congruence-and-similarity']['in'], 0, -1) . '|^triangles$/';
        // Classes 1-5 (Joyful Mathematics and Maths Mela chapter names)
        $jm = array(
            'place-value' => '^thousands-around-us$|^mango-treat$|^making-10$|^fun-with-numbers$|^a-day-at-the-beach$|^double-century$|^house-of-hundreds-1$|^we-the-travellers-1$',
            'addition-and-subtraction' => '^how-many$|^vegetable-farm$|^decoration-for-festival$|^give-and-take$|^vacation-with-my-nani-maa$|^house-of-hundreds-2$|^the-cleanest-village$|^elephants-tigers-and-leopards$|^we-the-travellers-2$',
            'multiplication' => '^how-many-times$|^raksha-bandhan$|^the-transport-museum$|^the-dairy-farm$',
            'division' => '^the-transport-museum$|^coconut-farm$',
            'fractions' => '^fair-share$|^sharing-and-measuring$',
            'factors-and-multiples' => '^animal-jumps$',
            'money' => '^how-much-can-we-spend$|^fun-at-the-fair$|^the-cleanest-village$',
            'time' => '^how-do-i-spend-my-day$|^which-season-is-it$|^racing-seconds$',
            'measurement' => '^linas-family$|^ranis-gift$|^fun-at-class-party$|^filling-and-lifting$|^weigh-it-pour-it$|^far-and-near$',
            'area-and-perimeter' => '^grandmothers-quilt$',
            'shapes' => '^what-is-long-what-is-round$|^shadow-story$|^playing-with-lines$|^toy-joy$|^the-surajkund-fair$',
            'coordinates-and-position' => '^finding-the-furry-cat$|^hide-and-seek$',
            'data-and-graphs' => '^so-many-toys$|^whats-in-a-name$',
            'algebra' => '^utsav$',
        );
        foreach ($jm as $k => $re) $d[$k]['in'] = substr($d[$k]['in'], 0, -1) . '|' . $re . '/';
        $d['rounding-and-estimation']['out'] = substr($d['rounding-and-estimation']['out'], 0, -1) . '|^(shapes|pattern|thousands)-around-us$|what-is-long-what-is-round/';
        $d['addition-and-subtraction']['out'] = str_replace('|ratio|', '|(?<!deco)ratio|', $d['addition-and-subtraction']['out']);
        $d['time']['out'] = substr($d['time']['out'], 0, -1) . '|^how-many-times$/';
        $d['measurement']['out'] = substr($d['measurement']['out'], 0, -1) . '|^symmetrical-designs$|^sharing-and-measuring$/';
        $d['division']['out'] = substr($d['division']['out'], 0, -1) . '|^sharing-and-measuring$/';
        $d['algebra']['out'] = substr($d['algebra']['out'], 0, -1) . '|^shapes-and-patterns$/';
        // Classes 11-12: calculus covers integrals and differential equations too; lines and 3D geometry are coordinate geometry
        $d['calculus']['name'] = 'Calculus';
        $d['calculus']['blurb'] = 'Limits and derivatives, continuity and differentiability, applications of derivatives, integrals, areas under curves and differential equations.';
        $d['calculus']['in'] = substr($d['calculus']['in'], 0, -1) . '|^limits-and-derivatives$|^continuity-and-differentiability$|^application-of-derivatives$|^integrals$|^application-of-integrals$|^differential-equations$/';
        $d['vectors-and-matrices']['in'] = substr($d['vectors-and-matrices']['in'], 0, -1) . '|^determinants$|^three-dimensional-geometry$/';
        $d['coordinates-and-position']['in'] = substr($d['coordinates-and-position']['in'], 0, -1) . '|^straight-lines$|three-dimensional-geometry$/';
        $d['algebra']['in'] = substr($d['algebra']['in'], 0, -1) . '|^linear-programming$/';
        $d['algebra']['out'] = substr($d['algebra']['out'], 0, -1) . '|^vector-algebra$|^differential-equations$|^straight-lines$/';
    }
    return $d;
}

/* British spelling for these countries */
function topic_gb($country) { return in_array($country, array('uk', 'au', 'sg', 'za', 'in', 'ng', 'ie', 'nz', 'my'), true); }

function topic_name($t, $country) {
    if ($country === 'au' && isset($t['name_au'])) return $t['name_au'];
    if (topic_gb($country) && isset($t['name_gb'])) return $t['name_gb'];
    return $t['name'];
}
function topic_blurb($t, $country) {
    if ($country === 'mx' && isset($t['blurb_mx'])) return $t['blurb_mx'];
    return (topic_gb($country) && isset($t['blurb_gb'])) ? $t['blurb_gb'] : $t['blurb'];
}

/* slugs of the topics a unit belongs to (most specific first: definition order) */
function unit_topic_slugs($unit_slug, $country = null, $subject = null) {
    $out = array();
    foreach (topic_defs($country, $subject) as $k => $t) {
        if (preg_match($t['in'], $unit_slug) && !preg_match($t['out'], $unit_slug)) $out[] = $k;
    }
    return $out;
}

/* all units of a country+subject with grade name and order (one query per page) */
function subject_units($c, $s) {
    static $cache = array();
    if (!isset($cache[$c . '/' . $s])) {
        $cache[$c . '/' . $s] = qa('SELECT u.country, u.slug, u.title, u.short_title, u.standard_code, u.key_big, u.updated, u.grade,
                       g.name AS grade_name, g.sort AS gsort
                FROM ws_unit u JOIN ws_grade g ON g.country=u.country AND g.subject=u.subject AND g.slug=u.grade
                WHERE u.country=? AND u.subject=? ORDER BY g.sort, u.sort, u.slug', array($c, $s));
    }
    return $cache[$c . '/' . $s];
}

define('TOPIC_MIN_UNITS', 3);   // a topic with fewer skills gets no page (too thin)

/* topic => list of units, only topics with enough units, in definition order */
function topics_for($c, $s) {
    $all = subject_units($c, $s);
    $res = array();
    foreach (topic_defs($c, $s) as $k => $t) {
        $list = array();
        foreach ($all as $u) {
            if (preg_match($t['in'], $u['slug']) && !preg_match($t['out'], $u['slug'])) $list[] = $u;
        }
        if (count($list) >= TOPIC_MIN_UNITS) $res[$k] = $list;
    }
    return $res;
}

/* "Grade 1 to Grade 8" / "Year 3 to Year 6" / "Primary 1 to Primary 6" */
function topic_range($units) {
    $first = $units[0]['grade_name'];
    $last = $units[count($units) - 1]['grade_name'];
    if ($first === $last) return $units[0]['country'] === 'pl' ? mb_strtolower($first) : $first;
    if ($units[0]['country'] === 'tw' || $units[0]['country'] === 'cn') return $first . '到' . $last;
    if ($units[0]['country'] === 'kr') return $first . '~' . $last;
    if ($units[0]['country'] === 'fr') return 'du ' . $first . ' au ' . $last;
    if ($units[0]['country'] === 'be-fr') return 'de la ' . $first . ' à la ' . $last;
    if ($units[0]['country'] === 'br') return (strpos($first, 'série') !== false ? 'da ' : 'do ') . $first . (strpos($last, 'série') !== false ? ' à ' : ' ao ') . $last;
    if ($units[0]['country'] === 'es' || $units[0]['country'] === 'mx') return 'de ' . $first . ' a ' . $last;
    if ($units[0]['country'] === 'ar') return 'de ' . $first . ' a ' . $last;
    if ($units[0]['country'] === 'id') return $first . ' sampai ' . $last;
    if ($units[0]['country'] === 'tr') return $first . ' – ' . $last;
    if ($units[0]['country'] === 'se') return $first . '–' . $last;
    if ($units[0]['country'] === 'pl') {
        $na = preg_replace('/\D+/', '', $first);
        $nb = preg_replace('/\D+/', '', $last);
        $la = strpos($first, 'Liceum') === 0;
        $lb = strpos($last, 'Liceum') === 0;
        if ($la && $lb) return 'liceum, klasy ' . $na . '–' . $nb;
        if ($lb) return 'od klasy ' . $na . ' szkoły podstawowej do klasy ' . $nb . ' liceum';
        return 'klasy ' . $na . '–' . $nb;
    }
    if ($units[0]['country'] === 'nl' || $units[0]['country'] === 'be-vl') return mb_strtolower($first) . ' t/m ' . mb_strtolower($last);
    if ($units[0]['country'] === 'th') return $first . ' – ' . $last;
    if ($units[0]['country'] === 'vn') return 'từ ' . mb_strtolower($first) . ' đến ' . mb_strtolower($last);
    if ($units[0]['country'] === 'it') return 'dalla ' . strtolower($first) . ' alla ' . strtolower($last);
    return ($units[0]['country'] === 'de' || $units[0]['country'] === 'ch' || $units[0]['country'] === 'at') ? $first . ' bis ' . $last : $first . ' to ' . $last;
}

/* lower case for use inside a sentence, keeping "2D", "3D" */
function topic_lc($name) {
    return preg_replace_callback('/\b[A-Za-z]+\b/', function ($m) { return strtolower($m[0]); }, $name);
}

/* Computing (UK) and Computer Science (US): one set of topics, matched on the unit slug */
function topic_defs_informatique_fr() {
    return array(
        'algorithmique-et-programmation' => array('name' => 'Algorithmique et programmation', 'in' => '/(programmation|fonctions|tableaux|dictionnaires|tris|dichotomie|voisins|recursivite|piles|arbres|graphes|diviser|paradigmes|^(algorithmes-du-quotidien|se-deplacer-sur-une-grille|premiers-pas-avec-scratch|boucles-et-figures|coordonnees-et-deplacements|boucles-et-polygones|conditions-si-alors-sinon|variables|evenements-et-messages|boucles-conditionnelles|operateurs-logiques|listes|programmes-de-calcul|blocs-personnalises|simulation-et-hasard|premiers-programmes-en-python)$)/', 'out' => '/^$/',
            'blurb' => 'Scratch au collège (boucles, conditions, variables, listes, blocs personnalisés), Python, fonctions et tests, tableaux et dictionnaires, tris, dichotomie, algorithmes gloutons, k plus proches voisins, récursivité, piles, arbres, graphes et programmation dynamique.'),
        'representation-des-donnees' => array('name' => 'Représentation des données', 'in' => '/(entiers|booleens|photographie|securisation|^binaire-et-codage$)/', 'out' => '/^$/',
            'blurb' => 'Bases 2, 10 et 16, complément à 2, flottants, booléens, codage du texte, images numériques et chiffrement.'),
        'architecture-et-reseaux' => array('name' => 'Architecture, systèmes et réseaux', 'in' => '/(^internet$|reseaux-et|architecture|processus|routage|objets-connectes|localisation|^materiel-et-logiciels$|^fichiers-et-dossiers$)/', 'out' => '/^$/',
            'blurb' => 'Matériel, logiciels et fichiers, Internet et les protocoles, adresses IP, routage, architecture de von Neumann, système d’exploitation, processus, objets connectés et géolocalisation.'),
        'web-et-donnees' => array('name' => 'Web, données et bases de données', 'in' => '/(le-web|web-et|donnees|bases-de-donnees|^tableur-et-formules$|^rechercher-et-verifier-l-information$)/', 'out' => '/(coordonnees|donnees-personnelles)/',
            'blurb' => 'Recherche et vérification de l’information, tableur, le Web, HTML et HTTP, formulaires, données structurées et fichiers CSV, données en tables, bases de données relationnelles et SQL.'),
        'informatique-et-societe' => array('name' => 'Informatique et société', 'in' => '/(reseaux-sociaux|histoire|^mots-de-passe-et-securite$|^donnees-personnelles-et-identite-numerique$|^cybersecurite$|^le-numerique-et-l-environnement$)/', 'out' => '/^$/',
            'blurb' => 'Mots de passe et cybersécurité, données personnelles, numérique et environnement, réseaux sociaux et graphes, cyberharcèlement, histoire de l’informatique et grandes figures.'),
    );
}

function topic_defs_informatics_tw() {
    return array(
        'programming-and-algorithms' => array('name' => '演算法與程式設計', 'in' => '/^(computational-thinking|algorithms-and-flowcharts|python-variables-and-data-types|conditions-and-loops|lists-and-dictionaries|functions-and-modules|debugging|searching-and-sorting|stacks-and-queues|trees-and-graphs|recursion|modeling-and-simulation|robotics-and-sensors|algorithm-complexity|automata-and-logic)$/', 'out' => '/^$/',
            'blurb' => '運算思維、流程圖、Python 的變數、條件、迴圈、串列和函式、除錯、搜尋與排序、堆疊、佇列、樹與圖、遞迴、模擬、機器人、演算法效率與有限狀態機。'),
        'data-and-ai' => array('name' => '資料表示與人工智慧', 'in' => '/^(data-representation|digital-media-and-compression|twos-complement|artificial-intelligence)$/', 'out' => '/^$/',
            'blurb' => '位元與位元組、二進位與十六進位、文字和影像的數位化、壓縮、2 的補數，以及從資料學習的人工智慧。'),
        'systems-and-networks' => array('name' => '系統平台與網路', 'in' => '/^(files-and-applications|hardware-and-software|networks-and-the-internet|logic-gates|protocols-and-ip-addresses|parallel-and-distributed-computing|how-the-web-works)$/', 'out' => '/^$/',
            'blurb' => '檔案與應用軟體、電腦硬體與軟體、邏輯閘、網路與封包、通訊協定與 IP 位址、平行運算和網際網路的運作。'),
        'spreadsheets-and-databases' => array('name' => '試算表與資料庫', 'in' => '/^(spreadsheets|data-analysis|databases-and-sql)$/', 'out' => '/^$/',
            'blurb' => '試算表的公式與函數、平均數、中位數和眾數、資料表與主鍵，以及 SQL 查詢。'),
        'security-and-society' => array('name' => '資訊安全與社會', 'in' => '/^(digital-citizenship|privacy-and-account-security|misinformation-and-media-literacy|cybersecurity-and-malware|cryptography|law-and-ethics|projects-and-careers)$/', 'out' => '/^$/',
            'blurb' => '網路禮儀與數位足跡、個資法與帳號安全、假訊息與深度偽造、惡意程式、密碼學、著作權與授權，以及資訊職涯。'),
    );
}

function topic_defs_informatics_cn() {
    return array(
        'programming-and-algorithms' => array('name' => '算法与编程', 'in' => '/^(computational-thinking|algorithms-and-flowcharts|python-variables-and-data-types|conditions-and-loops|lists-and-dictionaries|functions-and-modules|debugging|searching-and-sorting|stacks-and-queues|trees-and-graphs|recursion|modeling-and-simulation|robotics-and-sensors|algorithm-complexity|automata-and-logic|what-is-an-algorithm|sequence-branch-and-loop|describing-algorithms-with-flowcharts|solving-problems-with-algorithms|comparing-algorithms|loops-and-conditions-in-control)$/', 'out' => '/^$/',
            'blurb' => '计算思维、流程图、Python 的变量、条件、循环、列表和函数、调试、查找与排序、栈、队列、树与图、递归、仿真、机器人、算法效率与有限状态机。'),
        'data-and-ai' => array('name' => '数据表示与人工智能', 'in' => '/^(data-representation|digital-media-and-compression|twos-complement|artificial-intelligence|data-around-us|coding-information|binary-numbers|images-and-pixels)$/', 'out' => '/^$/',
            'blurb' => '位与字节、二进制与十六进制、文本和图像的数字化、压缩、补码，以及从数据学习的人工智能。'),
        'systems-and-networks' => array('name' => '系统平台与网络', 'in' => '/^(files-and-applications|hardware-and-software|networks-and-the-internet|logic-gates|protocols-and-ip-addresses|parallel-and-distributed-computing|how-the-web-works|online-learning-and-life|searching-for-information-online|digital-devices-and-files|systems-and-processes|sensors-and-actuators|feedback-and-control|small-system-simulation)$/', 'out' => '/^$/',
            'blurb' => '文件与应用软件、电脑硬件与软件、逻辑门、网络与数据包、通信协议与 IP 地址、并行计算和互联网的运作。'),
        'spreadsheets-and-databases' => array('name' => '电子表格与数据库', 'in' => '/^(spreadsheets|data-analysis|databases-and-sql|organizing-data-in-tables)$/', 'out' => '/^$/',
            'blurb' => '电子表格的公式与函数、平均数、中位数和众数、数据表与主键，以及 SQL 查询。'),
        'security-and-society' => array('name' => '信息安全与社会', 'in' => '/^(digital-citizenship|privacy-and-account-security|misinformation-and-media-literacy|cybersecurity-and-malware|cryptography|law-and-ethics|projects-and-careers|online-safety-and-privacy|online-communication-and-sharing)$/', 'out' => '/^$/',
            'blurb' => '网络礼仪与数字足迹、个人信息保护法与账号安全、虚假信息与深度伪造、恶意程序、密码学、著作权与授权，以及信息职业。'),
    );
}

function topic_defs_computing_th() {
    return array(
        'programming-and-algorithms' => array('name' => 'อัลกอริทึมและการเขียนโปรแกรม', 'in' => '/^(step-by-step-problem-solving|block-programming-sequence-and-loops|logical-reasoning|block-programming-with-conditions|computational-thinking|programming-with-variables|abstraction-and-problem-solving|algorithms-and-flowcharts|python-variables-and-data-types|python-conditions|python-loops-and-lists|searching-and-sorting|functions-and-program-development|algorithm-efficiency|app-development-and-ux|software-development-and-projects|debugging-and-testing|modeling-and-simulation)$/', 'out' => '/^$/',
            'blurb' => 'แนวคิดเชิงคำนวณ อัลกอริทึมและผังงาน โปรแกรมบล็อกที่มีการทำซ้ำและเงื่อนไข Python ตัวแปร เงื่อนไข การวนซ้ำ ลิสต์และฟังก์ชัน การค้นหาและการเรียงลำดับ การดีบัก และการจำลอง'),
        'data-and-ai' => array('name' => 'การแทนข้อมูลและปัญญาประดิษฐ์', 'in' => '/^(binary-and-data-representation|artificial-intelligence-and-machine-learning|data-collection-and-cleaning|data-science-and-big-data)$/', 'out' => '/^$/',
            'blurb' => 'บิตและไบต์ เลขฐานสองและฐานสิบหก ตัวอักษรและภาพดิจิทัล การบีบอัด วิทยาการข้อมูล และการเรียนรู้ของเครื่อง'),
        'systems-and-networks' => array('name' => 'ระบบคอมพิวเตอร์ เครือข่าย และอินเทอร์เน็ต', 'in' => '/^(searching-the-internet|internet-and-effective-search|computer-systems-and-networks|cloud-and-online-services|emerging-technologies|internet-of-things-and-sensors|networks-and-ip-addresses)$/', 'out' => '/^$/',
            'blurb' => 'การค้นหาข้อมูลบนอินเทอร์เน็ต ฮาร์ดแวร์และซอฟต์แวร์ แพ็กเก็ตและเกตตรรกะ IoT และเซนเซอร์ ที่อยู่ไอพี DNS และโพรโทคอล'),
        'spreadsheets-and-databases' => array('name' => 'ข้อมูล สถิติ และตารางทำงาน', 'in' => '/^(collecting-and-presenting-data|processing-data-with-software|spreadsheets-and-data|data-visualization|databases-and-sql|statistics-for-data-analysis|data-processing-and-statistics|data-analysis-with-spreadsheets)$/', 'out' => '/^$/',
            'blurb' => 'การรวบรวมและนำเสนอข้อมูล แผนภูมิ สูตรและฟังก์ชันในตารางทำงาน ค่าเฉลี่ย มัธยฐาน ฐานนิยม และพิสัย'),
        'security-and-society' => array('name' => 'ความปลอดภัยและสังคมดิจิทัล', 'in' => '/^(using-technology-safely|evaluating-information-online|copyright-and-digital-footprint|online-safety-and-passwords|copyright-and-computer-law|evaluating-information-and-media-literacy|personal-data-protection|digital-footprint-and-online-reputation|cyber-threats-and-defense|cybersecurity-and-encryption|digital-technology-and-society)$/', 'out' => '/^$/',
            'blurb' => 'รหัสผ่านและข้อมูลส่วนตัว ข่าวปลอม ลิขสิทธิ์และรอยเท้าดิจิทัล พ.ร.บ.คอมพิวเตอร์และ PDPA ความปลอดภัยไซเบอร์ การเข้ารหัสลับ และเทคโนโลยีกับสังคม'),
    );
}

function topic_defs_tin_hoc_vn() {
    return array(
        'programming-and-algorithms' => array('name' => 'Thuật toán và lập trình', 'in' => '/^(thuc-hien-cong-viec-theo-cac-buoc|lap-trinh-truc-quan-voi-scratch|bien-va-cau-truc-re-nhanh|cau-truc-lap-va-chuong-trinh|thuat-toan-va-cau-truc-dieu-khien|tim-kiem-tuan-tu-va-nhi-phan|thuat-toan-sap-xep|lap-trinh-bien-va-re-nhanh|lap-trinh-cau-truc-lap|giai-quyet-van-de-va-mo-phong|python-bien-kieu-du-lieu-va-phep-toan|python-re-nhanh-va-vong-lap|python-danh-sach-xau-va-ham|kiem-thu-va-go-loi-chuong-trinh|danh-sach-va-tim-kiem|sap-xep-va-do-phuc-tap-thuat-toan|mo-phong-va-hoc-may)$/', 'out' => '/^$/',
            'blurb' => 'Làm việc theo các bước, lập trình khối lệnh với biến, rẽ nhánh và lặp, sơ đồ khối, tìm kiếm và sắp xếp, mô phỏng, lập trình Python, kiểm thử và gỡ lỗi.'),
        'data-and-ai' => array('name' => 'Thông tin và biểu diễn dữ liệu', 'in' => '/^(thong-tin-va-xu-li-thong-tin|thong-tin-va-du-lieu|he-nhi-phan-va-phep-toan-logic|tri-tue-nhan-tao|khoa-hoc-du-lieu)$/', 'out' => '/^$/',
            'blurb' => 'Thông tin và dữ liệu, bit và byte, hệ nhị phân và hexa, mã hóa văn bản và hình ảnh, phép toán lôgic.'),
        'systems-and-networks' => array('name' => 'Máy tính, mạng và Internet', 'in' => '/^(may-tinh-va-cach-su-dung|phan-cung-va-phan-mem|sap-xep-de-tim-kiem-va-thu-muc|tim-kiem-thong-tin-tren-internet|mang-may-tinh-va-internet|web-may-tim-kiem-va-thu-dien-tu|thiet-bi-he-dieu-hanh-va-tep|lich-su-may-tinh-va-cong-nghe-so|the-gioi-ki-thuat-so-va-iot|mang-dia-chi-ip-va-giao-thuc|he-dieu-hanh-va-phan-mem-nguon-mo|ben-trong-may-tinh-va-mach-logic|luu-tru-va-trao-doi-thong-tin-tren-mang|thiet-bi-mang-va-giao-thuc)$/', 'out' => '/^$/',
            'blurb' => 'Bộ phận máy tính, phần cứng và phần mềm, hệ điều hành và tệp, mạng máy tính, Internet và tìm kiếm, Internet vạn vật, địa chỉ IP và giao thức.'),
        'spreadsheets-and-databases' => array('name' => 'Bảng tính và ứng dụng tin học', 'in' => '/^(soan-thao-van-ban-va-trinh-chieu|bang-tinh-dien-tu|bang-tinh-dia-chi-sap-xep-va-bieu-do|bang-tinh-ham-dieu-kien|thiet-ke-trang-web-voi-html|co-so-du-lieu-quan-he|truy-van-du-lieu-voi-sql|tao-trang-web-voi-css)$/', 'out' => '/^$/',
            'blurb' => 'Soạn thảo và trình chiếu, công thức và hàm trong bảng tính, địa chỉ ô, sắp xếp, lọc và biểu đồ, hàm IF và COUNTIF, thiết kế trang web với HTML.'),
        'security-and-society' => array('name' => 'Đạo đức, pháp luật và an toàn số', 'in' => '/^(an-toan-khi-dung-may-tinh-va-internet|ban-quyen-va-ton-trong-san-pham|danh-gia-thong-tin-tren-internet|ung-xu-van-hoa-va-an-toan-tren-mang|an-toan-thong-tin-tren-internet|mang-xa-hoi-va-van-hoa-giao-tiep|dao-duc-va-phap-luat-trong-moi-truong-so|phap-luat-va-an-toan-thong-tin|phap-luat-va-dao-duc-trong-moi-truong-so|giao-tiep-va-ung-xu-tren-mang|nghe-nghiep-trong-linh-vuc-tin-hoc)$/', 'out' => '/^$/',
            'blurb' => 'An toàn trên Internet, thông tin cá nhân và mật khẩu, bản quyền, tin giả và độ tin cậy, văn hóa ứng xử trên mạng xã hội, Luật An ninh mạng và mật mã.'),
    );
}

function topic_defs_informatics_kr() {
    return array(
        'algorithms-and-programs' => array('name' => '알고리즘과 프로그래밍', 'in' => '/^(search-and-problem-solving|knowledge-representation-and-reasoning|algorithms-and-flowcharts|algorithms-in-daily-life|block-coding-conditions|block-coding-sequence-and-loops|classes-and-instances|control-structures|data-types-and-input-output|functions|lists|loop-structures|multidimensional-data-structures|problem-decomposition-and-modeling|problem-solving-and-abstraction|problem-solving-with-programming|search-algorithms|searching-and-sorting|selection-structures|sorting-algorithms|variables-and-operators)$/', 'out' => '/^$/',
            'blurb' => '생활 속 알고리즘과 순서도, 블록 코딩의 순차·반복·선택, 파이썬의 변수·조건문·반복문·리스트·함수, 탐색과 정렬, 다차원 데이터 구조, 클래스와 인스턴스.'),
        'computing-systems' => array('name' => '컴퓨팅 시스템', 'in' => '/^(computers-and-software|computing-system-components|operating-systems-and-software|physical-computing|physical-computing-with-sensors|networks-and-the-internet|networks-and-iot)$/', 'out' => '/^$/',
            'blurb' => '입력·처리·출력·저장 장치, CPU와 메모리, 운영체제와 소프트웨어, 네트워크와 IP 주소, 센서로 만드는 피지컬 컴퓨팅과 사물인터넷.'),
        'data-and-information' => array('name' => '데이터', 'in' => '/^(binary-and-digital-data|images-sound-and-compression|collecting-and-organizing-data|data-collection-and-analysis|big-data-analysis|data-compression|data-encryption|data-collection-and-types|data-cleaning|descriptive-statistics|data-visualization|correlation-and-regression|data-analysis-with-tables)$/', 'out' => '/^$/',
            'blurb' => '이진수와 십육진수, 문자·이미지·소리의 디지털 표현, 압축과 암호화, 데이터 수집과 분석, 스프레드시트와 빅데이터 시각화.'),
        'artificial-intelligence' => array('name' => '인공지능', 'in' => '/^(artificial-intelligence-around-us|understanding-artificial-intelligence|machine-learning-practice|ai-ethics|intelligent-agents-and-machine-learning|ai-and-intelligent-agents|machine-learning-basics|model-evaluation|neural-networks-and-deep-learning|ai-ethics-and-society)$/', 'out' => '/^$/',
            'blurb' => '생활 속 인공지능, 지도·비지도·강화 학습, k-최근접 이웃과 정확도, 지능 에이전트, 데이터 편향과 인공지능 윤리.'),
        'digital-culture' => array('name' => '디지털 문화', 'in' => '/^(digital-etiquette-and-safety|personal-information-and-copyright|digital-citizenship-and-copyright|personal-information-and-security|digital-society-and-careers|information-protection-and-security|data-ethics-and-privacy)$/', 'out' => '/^$/',
            'blurb' => '디지털 예절과 안전, 개인정보와 저작권, 안전한 비밀번호와 정보 보안, 디지털 사회의 변화와 진로.'),
    );
}

function topic_defs_computacao_br() {
    return array(
        'algoritmos-e-programacao' => array('name' => 'Algoritmos e programação', 'in' => '/(algoritmos|decomposicao|registros|depuracao|grafos|reuso|recursao|estruturas-de-dados|arvores|automatos|eficiencia|metaprogramacao|avaliacao-de-software|orientada-a-objetos|modelagem|sequencias|repeticao|repeticoes|organizar-objetos|verdadeiro|logica-nao|listas|matrizes|instrucoes|modelos-e)/', 'out' => '/^$/',
            'blurb' => 'Sequência, seleção e repetição em Python, decomposição e funções, listas e registros, depuração, recursão, busca e ordenação, grafos, árvores, autômatos, eficiência e orientação a objetos.'),
        'dados-e-representacao' => array('name' => 'Dados e representação', 'in' => '/(tipos-de-dados|armazenamento|ciencia-de-dados|inteligencia-artificial|informacao-e-codigos|codigo-binario|pixels|dados-e-informacao)/', 'out' => '/^$/',
            'blurb' => 'Tipos de dados, bits e bytes, compressão, bancos de dados e SQL, planilhas, estatística e inteligência artificial.'),
        'redes-e-internet' => array('name' => 'Redes e internet', 'in' => '/(pacotes|protocolos|internet|redes-de-computadores|paralelismo|robotica|navegadores|tecnologias-ao-nosso|hardware|dispositivos|componentes)/', 'out' => '/^$/',
            'blurb' => 'Transmissão em pacotes, protocolos, endereços IP, como funciona a internet, redes de computadores, sistemas distribuídos e robótica.'),
        'seguranca-e-criptografia' => array('name' => 'Segurança e criptografia', 'in' => '/(seguranca|criptografia|dados-pessoais|direito-digital)/', 'out' => '/^$/',
            'blurb' => 'Senhas e autenticação, malware e golpes, cifra de César e XOR, dados pessoais e LGPD, direito digital.'),
        'cultura-digital' => array('name' => 'Cultura digital', 'in' => '/(etica|cidadania|lixo|midias|sociedade|autoria|confiabilidade|trabalho|experiencia|colaborativos|comunidades|direito-digital|confiavel|direitos-autorais|criando-conteudo)/', 'out' => '/^$/',
            'blurb' => 'Ética e cidadania nas redes, notícias falsas, direitos autorais, impactos sociais e ambientais, mundo do trabalho, experiência do usuário e saúde digital.'),
    );
}

function topic_defs_tecnologia_es() {
    return array(
        'programacion-y-algoritmos' => array('name' => 'Programación y algoritmos', 'in' => '/^(algoritmos-secuencia-seleccion-y-repeticion|descomposicion-y-generalizacion|listas-y-diccionarios|depuracion-de-programas|grafos|funciones-y-reutilizacion|recursividad|busqueda-y-ordenacion|estructuras-de-datos|arboles-y-grafos|modelizacion-y-simulacion|robotica)$/', 'out' => '/^$/',
            'blurb' => 'Secuencia, selección y repetición en Python, funciones, listas y diccionarios, depuración, recursividad, búsqueda y ordenación, grafos y árboles, simulación y robótica.'),
        'datos-e-inteligencia-artificial' => array('name' => 'Datos e inteligencia artificial', 'in' => '/^(tipos-de-datos-entradas-y-salidas|almacenamiento-y-compresion-de-datos|bases-de-datos-y-hojas-de-calculo|inteligencia-artificial)$/', 'out' => '/^$/',
            'blurb' => 'Tipos de datos, bits y bytes, compresión, bases de datos y SQL, hojas de cálculo, estadística e inteligencia artificial.'),
        'redes-e-internet' => array('name' => 'Redes e internet', 'in' => '/^(transmision-de-datos-en-paquetes|protocolos-de-red|paralelismo-y-sistemas-distribuidos|como-funciona-internet|redes-de-ordenadores)$/', 'out' => '/^$/',
            'blurb' => 'Paquetes de datos, protocolos, direcciones IP, cómo funciona internet, redes de ordenadores y sistemas distribuidos.'),
        'seguridad-y-privacidad' => array('name' => 'Seguridad y privacidad', 'in' => '/^(datos-personales-y-seguridad|ciberseguridad-y-malware|criptografia|seguridad-y-privacidad|derechos-digitales-y-legislacion)$/', 'out' => '/^$/',
            'blurb' => 'Contraseñas y verificación en dos pasos, malware y engaños, cifrado César y XOR, datos personales, RGPD y derechos digitales.'),
        'ciudadania-digital' => array('name' => 'Ciudadanía digital', 'in' => '/^(etica-y-sostenibilidad-digital|ciudadania-en-las-redes-sociales|residuos-electronicos-y-creacion-digital|uso-critico-de-los-medios-digitales|experiencia-de-usuario|autoria-y-calidad-de-la-informacion|proyectos-colaborativos-y-comunicacion-digital|bienestar-digital-y-comunidades-en-linea|tecnologia-digital-y-sociedad|tecnologias-digitales-y-mundo-laboral)$/', 'out' => '/^$/',
            'blurb' => 'Netiqueta y sostenibilidad, bulos y ciberacoso, derechos de autor, experiencia de usuario, trabajo en equipo, bienestar digital, sociedad y mundo laboral.'),
    );
}

function topic_defs_cultura_digital_mx() {
    $t = topic_defs_tecnologia_es();
    $t['redes-e-internet']['in'] = str_replace('redes-de-ordenadores', 'redes-de-computadoras', $t['redes-e-internet']['in']);
    $t['redes-e-internet']['blurb'] = 'Paquetes de datos, protocolos, direcciones IP, cómo funciona internet, redes de computadoras y sistemas distribuidos.';
    $t['seguridad-y-privacidad']['blurb'] = 'Contraseñas y verificación en dos pasos, malware y engaños, cifrado César y XOR, datos personales, derechos ARCO y leyes del entorno digital.';
    $t['ciudadania-digital']['blurb'] = 'Netiqueta y sostenibilidad, noticias falsas y ciberacoso, derechos de autor, experiencia de usuario, trabajo en equipo, bienestar digital, sociedad y mundo laboral.';
    return $t;
}

function topic_defs_informatika_id() {
    return array(
        'algoritma-dan-pemrograman' => array('name' => 'Algoritma dan pemrograman', 'in' => '/^(berpikir-komputasional|algoritma-dan-pemrograman|tipe-data-variabel-dan-masukan-keluaran|graf|list-dan-dictionary|fungsi-dan-modularisasi|debugging|pencarian-dan-pengurutan|stack-dan-queue|pohon-dan-graf|rekursi|kompleksitas-algoritma|automata-dan-logika)$/', 'out' => '/^$/',
            'blurb' => 'Berpikir komputasional, runtutan, percabangan, dan perulangan, tipe data dan variabel, list, dictionary, dan fungsi dalam Python, debugging, pencarian dan pengurutan, stack, queue, pohon, graf, rekursi, dan kompleksitas algoritma.'),
        'sistem-komputer-dan-data-digital' => array('name' => 'Sistem komputer dan data digital', 'in' => '/^(teknologi-informasi-dan-komunikasi|sistem-komputer|representasi-data-digital|kompresi-dan-media-digital|gerbang-logika|komputasi-paralel-dan-terdistribusi|bilangan-biner-dan-komplemen-dua|robotika-dan-sensor)$/', 'out' => '/^$/',
            'blurb' => 'File dan aplikasi, perangkat keras dan perangkat lunak, bit dan byte, bilangan biner dan heksadesimal, komplemen dua, kompresi gambar dan audio, gerbang logika, komputasi paralel, robotika, dan sensor.'),
        'jaringan-komputer-dan-internet' => array('name' => 'Jaringan komputer dan internet', 'in' => '/^(jaringan-komputer-dan-internet|protokol-dan-alamat-ip|cara-kerja-internet)$/', 'out' => '/^$/',
            'blurb' => 'Paket data, router dan ISP, kecepatan koneksi, protokol TCP/IP, HTTP, HTTPS, dan DNS, alamat IP dan subnet, kabel laut, BTS, dan satelit.'),
        'analisis-data' => array('name' => 'Analisis data dan basis data', 'in' => '/^(analisis-data|pengolahan-data-dan-statistik|basis-data-dan-sql|kecerdasan-artifisial|pemodelan-dan-simulasi)$/', 'out' => '/^$/',
            'blurb' => 'Rumus dan fungsi lembar kerja, rata-rata, median, dan modus, basis data dan SQL, pemodelan dan simulasi, serta pembelajaran mesin dan akurasi model AI.'),
        'dampak-sosial-dan-keamanan' => array('name' => 'Dampak sosial dan keamanan digital', 'in' => '/^(dampak-sosial-informatika|pelindungan-data-pribadi|literasi-digital-dan-hoaks|keamanan-siber-dan-malware|kriptografi|hukum-dan-etika-digital|proyek-dan-karier-informatika)$/', 'out' => '/^$/',
            'blurb' => 'Netiket dan jejak digital, data pribadi dan UU PDP, kata sandi dan malware, sandi Caesar dan kriptografi, hoaks dan literasi digital, UU ITE dan hak cipta, serta proyek dan profesi di bidang informatika.'),
    );
}

function topic_defs_bilisim_tr() {
    return array(
        'algoritma-ve-programlama' => array('name' => 'Algoritma ve programlama', 'in' => '/^(algoritma-ve-hata-ayiklama|blok-tabanli-programlama|blok-tabanli-yazilim-gelistirme|python-ile-programlamaya-giris|kosul-ve-dongu-yapilari|listeler-ve-fonksiyonlar|arama-ve-siralama-algoritmalari|robotik-kodlama)$/', 'out' => '/^$/',
            'blurb' => 'Algoritmalar ve akış şemaları, adımların sırası, robot yönergeleri, blok tabanlı programlamada döngüler, eğer blokları ve değişkenler, yazılım geliştirme süreci ve hata ayıklama.'),
        'bilgisayar-sistemleri-ve-dijital-urunler' => array('name' => 'Bilgisayar sistemleri ve dijital ürünler', 'in' => '/^(bilisim-teknolojileri-ve-gunluk-yasam|bilgisayar-sistemlerinin-bilesenleri|dosya-ve-klasor-yonetimi|gorsel-tasarim-ve-resim-dosyalari|kelime-islemci-ve-sunum-programlari|yenilikci-bilisim-teknolojileri|ses-ve-video-dosyalari|nesnelerin-interneti-ve-akilli-sistemler|bilisim-meslekleri-ve-proje-gelistirme)$/', 'out' => '/^$/',
            'blurb' => 'Bilişim teknolojileri ve günlük yaşam, donanım ve yazılım, bit ve bayt, dosya ve klasörler, piksel ve çözünürlük, kelime işlemci ve sunum, ses ve video dosyaları ve yenilikçi teknolojiler.'),
        'veri-ve-yapay-zeka' => array('name' => 'Veri, elektronik tablolar ve yapay zekâ', 'in' => '/^(elektronik-tablolar|yapay-zeka-uygulamalari|yapay-zeka-araclari-ve-modeller|yapay-zeka-destekli-urun-gelistirme|elektronik-tablolarla-veri-analizi|yapay-zeka-ve-makine-ogrenmesi)$/', 'out' => '/^$/',
            'blurb' => 'Elektronik tablolarda formüller, işlevler ve grafikler, yapay zekâ uygulamaları, eğitim verisi ve etiketler, doğruluk, en yakın komşu, öğrenme türleri ve yapay zekâ destekli ürünler.'),
        'aglar-ve-iletisim' => array('name' => 'Bilgisayar ağları ve iletişim', 'in' => '/^(bilgisayar-aglari-ve-internet|internette-arama-ve-iletisim|internet-ve-aglarin-calismasi)$/', 'out' => '/^$/',
            'blurb' => 'Ağ bileşenleri, kablolu ve kablosuz bağlantılar, paketler ve bağlantı hızı, gelişmiş arama, e-posta ve iletişim araçları.'),
        'bilisim-etigi-ve-guvenlik' => array('name' => 'Bilişim etiği ve siber güvenlik', 'in' => '/^(dijital-vatandaslik|bilisim-etigi-ve-gizlilik|siber-guvenlik-ve-siber-suclar|telif-hakki-ve-lisanslar|siber-guvenlik-ve-dijital-ayak-izi)$/', 'out' => '/^$/',
            'blurb' => 'Dijital vatandaşlık ve netiket, dijital ayak izi, güçlü parola ve KVKK, oltalama ve zararlı yazılımlar, siber suçlar, telif hakkı ve lisans türleri.'),
    );
}

function topic_defs_educacion_digital_ar() {
    $t = topic_defs_tecnologia_es();
    $t['redes-e-internet']['in'] = str_replace('redes-de-ordenadores', 'redes-de-computadoras', $t['redes-e-internet']['in']);
    $t['redes-e-internet']['blurb'] = 'Paquetes de datos, protocolos, direcciones IP, cómo funciona internet, redes de computadoras y sistemas distribuidos.';
    $t['seguridad-y-privacidad']['blurb'] = 'Contraseñas y verificación en dos pasos, malware y engaños, cifrado César y XOR, datos personales, Ley 25.326 y leyes del entorno digital.';
    $t['ciudadania-digital']['blurb'] = 'Netiqueta y sustentabilidad, noticias falsas y ciberacoso, derechos de autor, experiencia de usuario, trabajo en equipo, bienestar digital, sociedad y mundo laboral.';
    return $t;
}

function topic_defs_informatyka_pl() {
    return array(
        'programowanie-i-algorytmy' => array('name' => 'Programowanie i algorytmy', 'in' => '/^(myslenie-komputacyjne|algorytmy-i-programowanie|typy-danych-i-zmienne|grafy|listy-i-slowniki|funkcje|debugowanie|wyszukiwanie-i-sortowanie|stos-i-kolejka|drzewa-i-grafy|rekurencja|modelowanie-i-symulacje|robotyka-i-czujniki|zlozonosc-obliczeniowa|automaty-i-logika|algorytmy-na-co-dzien|pierwsze-kroki-w-scratchu|petle-w-scratchu|warunki-i-zdarzenia|zmienne-w-scratchu|nwd-i-algorytm-euklidesa|liczby-pierwsze-i-rozklad-na-czynniki|sortowanie-przez-scalanie-i-szybkie|przetwarzanie-napisow)$/', 'out' => '/^$/',
            'blurb' => 'Myślenie komputacyjne, programowanie w Pythonie ze zmiennymi, warunkami, pętlami, listami i funkcjami, debugowanie, wyszukiwanie i sortowanie, stos, kolejka, drzewa i grafy, rekurencja, symulacje, robotyka, złożoność obliczeniowa i automaty.'),
        'dane-i-reprezentacja' => array('name' => 'Dane i ich reprezentacja', 'in' => '/^(reprezentacja-danych|kompresja-i-multimedia|kod-u2-i-arytmetyka-dwojkowa|sztuczna-inteligencja|systemy-pozycyjne-i-schemat-hornera|grafika-i-multimedia)$/', 'out' => '/^$/',
            'blurb' => 'Bity i bajty, system dwójkowy i szesnastkowy, tekst i obraz w bitach, kompresja, kod U2 i sztuczna inteligencja, która uczy się na danych.'),
        'sprzet-i-sieci' => array('name' => 'Sprzęt i sieci komputerowe', 'in' => '/^(pliki-foldery-i-aplikacje|sprzet-i-oprogramowanie|sieci-i-internet|logika-i-bramki-logiczne|protokoly-i-adresy-ip|obliczenia-rownolegle|jak-dziala-internet|internet-i-wyszukiwanie-informacji|rysowanie-w-edytorze-grafiki|pisanie-w-edytorze-tekstu|prezentacje-multimedialne|tekst-z-tabelami-i-obrazami|adresacja-i-uslugi-sieciowe|tworzenie-stron-internetowych|nowe-technologie-i-chmura)$/', 'out' => '/^$/',
            'blurb' => 'Pliki i aplikacje, sprzęt i oprogramowanie, bramki logiczne, sieci, pakiety danych, protokoły i adresy IP, obliczenia równoległe i działanie internetu.'),
        'arkusze-i-bazy-danych' => array('name' => 'Arkusze kalkulacyjne i bazy danych', 'in' => '/^(dane-w-arkuszu-kalkulacyjnym|dane-i-statystyka|bazy-danych-i-sql|analiza-danych-w-arkuszu|zapytania-sql-z-laczeniem-tabel)$/', 'out' => '/^$/',
            'blurb' => 'Formuły i funkcje arkusza kalkulacyjnego, średnia, mediana i dominanta, tabele i klucze oraz zapytania SQL.'),
        'bezpieczenstwo-i-spoleczenstwo' => array('name' => 'Bezpieczeństwo i społeczeństwo', 'in' => '/^(bezpiecznie-i-odpowiedzialnie-w-sieci|prywatnosc-i-bezpieczne-konta|falszywe-informacje|cyberbezpieczenstwo|kryptografia|prawo-i-etyka|projekty-i-zawody|bezpieczna-praca-z-komputerem|prawo-autorskie-i-netykieta|licencje-i-otwarte-zasoby)$/', 'out' => '/^$/',
            'blurb' => 'Netykieta i cyfrowy ślad, dane osobowe i RODO, silne hasła, fałszywe informacje i deepfake, złośliwe oprogramowanie, kryptografia, prawo autorskie i zawody informatyczne.'),
    );
}

function topic_defs_programmering_se() {
    return array(
        'programmering-och-algoritmer' => array('name' => 'Programmering och algoritmer', 'in' => '/^(datalogiskt-tankande|algoritmer-och-programmering|datatyper-och-variabler|grafer|listor-och-ordbocker|funktioner|felsokning|sokning-och-sortering|stackar-och-koer|trad-och-grafer|rekursion|modellering-och-simulering|datatyper-och-operatorer|kontrollstrukturer|funktioner-och-rackvidd|klasser-och-objekt|listor-strangar-och-ordbocker|sok-och-sorteringsalgoritmer|datastrukturer|undantagshantering-och-felsokning|grafiska-anvandargranssnitt|arv-och-polymorfism|effektiva-sorteringsalgoritmer|lankade-listor-och-hashtabeller|testning-och-versionshantering|handelsestyrda-program-och-granssnitt)$/', 'out' => '/^$/',
            'blurb' => 'Datalogiskt tänkande och programmering i Python med variabler, villkor, loopar, listor och funktioner, felsökning, sökning och sortering, stackar, köer, träd och grafer, rekursion, simuleringar, klasser och objekt och undantagshantering.'),
        'data-och-representation' => array('name' => 'Data och representation', 'in' => '/^(digital-representation|komprimering-och-digitala-medier)$/', 'out' => '/^$/',
            'blurb' => 'Bitar och byte, binära och hexadecimala tal, text och bild i bitar och komprimering av bilder, ljud och video.'),
        'digitala-system-och-natverk' => array('name' => 'Digitala system och nätverk', 'in' => '/^(filer-mappar-och-program|hardvara-och-mjukvara|natverk-och-internet|logik-och-logiska-grindar|protokoll-och-ip-adresser|styrning-och-sensorer|parallella-och-distribuerade-berakningar|hur-fungerar-internet|fran-kallkod-till-program)$/', 'out' => '/^$/',
            'blurb' => 'Filer och program, hårdvara och mjukvara, logiska grindar, nätverk, datapaket, protokoll och IP-adresser, styrning med sensorer, parallella beräkningar och hur källkod blir ett körbart program.'),
        'kalkylblad-och-data' => array('name' => 'Kalkylblad och data', 'in' => '/^(data-i-kalkylblad|data-och-statistik|filer-och-databaser)$/', 'out' => '/^$/',
            'blurb' => 'Formler och funktioner i kalkylblad, medelvärde, median och typvärde och diagram.'),
        'sakerhet-och-samhalle' => array('name' => 'Säkerhet och samhälle', 'in' => '/^(du-och-den-digitala-varlden|integritet-och-sakra-konton|kallkritik-och-falska-nyheter)$/', 'out' => '/^$/',
            'blurb' => 'Nätikett och ditt digitala fotavtryck, integritet och GDPR, säkra lösenord, källkritik, falska nyheter och deepfakes.'),
    );
}

function topic_defs_informatica_nl() {
    return array(
        'programmeren-en-algoritmen' => array('name' => 'Programmeren en algoritmen', 'in' => '/^(computational-thinking|algoritmen-en-programmeren|datatypen-en-variabelen|grafen|lijsten-en-dictionaries|functies|debuggen|zoeken-en-sorteren|stacks-en-queues|bomen-en-grafen|recursie|modelleren-en-simuleren|robotica-en-sensoren|complexiteit-van-algoritmen|automaten-en-logica)$/', 'out' => '/^$/',
            'blurb' => 'Computational thinking, programmeren in Python met variabelen, keuzes, herhalingen, lijsten en functies, debuggen, zoeken en sorteren, stacks, queues, bomen en grafen, recursie, simulaties, robotica, complexiteit en automaten.'),
        'data-en-representatie' => array('name' => 'Data en representatie', 'in' => '/^(digitale-representatie|compressie-en-media|binaire-getallen-en-twos-complement|kunstmatige-intelligentie)$/', 'out' => '/^$/',
            'blurb' => 'Bits en bytes, binaire en hexadecimale getallen, tekst en beeld in bits, compressie, two’s complement en kunstmatige intelligentie die van data leert.'),
        'digitale-systemen-en-netwerken' => array('name' => 'Digitale systemen en netwerken', 'in' => '/^(bestanden-en-apps|hardware-en-software|netwerken-en-internet|logica-en-logische-poorten|protocollen-en-ip-adressen|parallel-en-gedistribueerd-rekenen|hoe-werkt-internet)$/', 'out' => '/^$/',
            'blurb' => 'Bestanden en apps, hardware en software, logische poorten, netwerken, datapakketten, protocollen en IP-adressen, parallel rekenen en hoe internet werkt.'),
        'spreadsheets-en-databases' => array('name' => 'Spreadsheets en databases', 'in' => '/^(werken-met-data-in-een-spreadsheet|data-en-statistiek|databases-en-sql)$/', 'out' => '/^$/',
            'blurb' => 'Formules en functies in een spreadsheet, gemiddelde, mediaan en modus, tabellen en sleutels en query’s in SQL.'),
        'veiligheid-en-samenleving' => array('name' => 'Veiligheid en samenleving', 'in' => '/^(jij-en-de-digitale-wereld|privacy-en-accountbeveiliging|nepnieuws-en-mediawijsheid|cyberveiligheid-en-malware|cryptografie|recht-en-ethiek|projecten-en-beroepen)$/', 'out' => '/^$/',
            'blurb' => 'Netiquette en je digitale voetafdruk, privacy en de AVG, veilige wachtwoorden, nepnieuws en deepfakes, malware, cryptografie, de Auteurswet en computervredebreuk en beroepen in de informatica.'),
    );
}

function topic_defs_informatica_it() {
    return array(
        'algoritmi-e-programmazione' => array('name' => 'Algoritmi e programmazione', 'in' => '/(algoritmi|python|cicli|liste|funzioni|problemi|ordinamento|ricerca|dizionari|ricorsione|oggetti|pile|merge)/', 'out' => '/^$/',
            'blurb' => 'Algoritmi e diagrammi di flusso, Python con variabili, cicli, liste, funzioni e dizionari, ricerca e ordinamento, ricorsione, programmazione a oggetti e strutture dati.'),
        'codifica-e-architettura' => array('name' => 'Codifica e architettura', 'in' => '/(architettura|sistema-operativo|binario|codifica|logica|numeri-con-segno)/', 'out' => '/^$/',
            'blurb' => 'Architettura del computer e sistema operativo, sistemi binario ed esadecimale, complemento a 2 e virgola mobile, codifica di testo, immagini e suoni, logica booleana e porte logiche.'),
        'reti-e-internet' => array('name' => 'Reti e Internet', 'in' => '/(internet|reti|servizi-di-rete)/', 'out' => '/^$/',
            'blurb' => 'Internet e il Web, HTML, indirizzi IP, protocolli TCP/IP, servizi di rete come DHCP, DNS e NAT.'),
        'basi-di-dati-e-fogli-di-calcolo' => array('name' => 'Basi di dati e foglio elettronico', 'in' => '/(foglio|basi-di-dati|sql)/', 'out' => '/^$/',
            'blurb' => 'Formule e funzioni del foglio elettronico, modello E-R, tabelle e chiavi, interrogazioni in SQL.'),
        'calcolo-e-computazione' => array('name' => 'Calcolo numerico e teoria della computazione', 'in' => '/(calcolo-numerico|integrazione|complessita-computazionale|teoria-della)/', 'out' => '/^$/',
            'blurb' => 'Errori di approssimazione, bisezione e metodo di Newton, rettangoli e trapezi, simulazione, complessità, macchina di Turing e problemi indecidibili.'),
        'sicurezza' => array('name' => 'Sicurezza informatica', 'in' => '/(sicurezza)/', 'out' => '/^$/',
            'blurb' => 'Cifrario di Cesare e cifratura XOR, crittografia simmetrica e asimmetrica, firma digitale, minacce e difese.'),
    );
}

function topic_defs_informatik_de() {
    return array(
        'algorithmen-und-programmieren' => array('name' => 'Algorithmen und Programmieren', 'in' => '/(algorithmen|roboter|schleifen|verzweigungen|variablen|python|listen|funktionen|suchen|sortier|stapel|rekursion|objektorient|komplexitaet|vererbung|datentypen|baeume|graphen)/', 'out' => '/^$/',
            'blurb' => 'Algorithmen im Alltag, Roboter und Blockprogramme, Variablen, Verzweigungen, Schleifen, Listen und Funktionen in Python, Suchen und Sortieren, Rekursion, Datenstrukturen und Objektorientierung.'),
        'daten-und-codierung' => array('name' => 'Daten und Codierung', 'in' => '/(bits|binaer|hexadezimal|bilder-und-toene|zweierkomplement|verschluesselung|kryptologie|zahlendarstellung)/', 'out' => '/^$/',
            'blurb' => 'Bits und Bytes, Binär- und Hexadezimalzahlen, binäres Rechnen und Zweierkomplement, Bilder und Töne digital, Kompression und Verschlüsselung.'),
        'informatiksysteme' => array('name' => 'Informatiksysteme', 'in' => '/(eva-prinzip|dateien|logik|automaten|boolesche|rechnerarchitektur|softwareentwicklung|formale-sprachen)/', 'out' => '/^$/',
            'blurb' => 'Das EVA-Prinzip, Hardware und Software, Dateien und Ordner, logische Gatter und Schaltungen sowie endliche Automaten.'),
        'netze-und-internet' => array('name' => 'Netze und Internet', 'in' => '/(internet-und-www|netzwerke|schichtenmodell)/', 'out' => '/^$/',
            'blurb' => 'Internet und WWW, IP-Adressen, DNS und Datenpakete, Protokolle wie HTTP und TCP und das Schichtenmodell.'),
        'tabellen-und-datenbanken' => array('name' => 'Tabellen und Datenbanken', 'in' => '/(tabellenkalkulation|datenbank)/', 'out' => '/^$/',
            'blurb' => 'Zellen, Formeln und Funktionen in der Tabellenkalkulation, Tabellen und Schlüssel, SQL-Abfragen und Datenbankentwurf.'),
        'informatik-und-gesellschaft' => array('name' => 'Informatik und Gesellschaft', 'in' => '/(sicher-im-internet|datenschutz|gesellschaft|kuenstliche|recht-und)/', 'out' => '/^$/',
            'blurb' => 'Sichere Passwörter und Datenschutz, Urheberrecht, soziale Netzwerke und Fake News, künstliche Intelligenz sowie Recht, Nachhaltigkeit und Verantwortung.'),
    );
}

/* US English Language Arts (Common Core ELA). Unit slugs are English. */
function topic_defs_english_uk() {
    return array(
        'grammar' => array('name' => 'Grammar', 'in' => '/(word-class|subject-and-object|passive|subjunctive|relative-clause|subordinate|tense|modal|standard-english|noun-phrase|adverbial|conjunction|determiner|pronoun|a-or-an|preposition|paragraph|present-perfect|joining|making-nouns|er-and-est|statements|sentences-in-order|complex-sentences|types-of-noun|sentence-functions|phrases-and-clauses|misused|proofreading|standard-australian|editing|types-of-phrases|parallel-structure|sentence-variety)/', 'out' => '/^$/',
            'blurb' => 'Word classes, subject and object, active and passive voice, the subjunctive, relative and subordinate clauses, perfect and progressive tenses, modal verbs and Standard English.'),
        'punctuation' => array('name' => 'Punctuation', 'in' => '/(colon|parenthesis|comma|apostrophe|direct-speech|possessive|question-mark|inverted-comma|hyphen|ellipsis|bullet|full-stop|capital|punctuation|quotation)/', 'out' => '/statements/',
            'blurb' => 'Colons, semi-colons and dashes, commas and brackets for parenthesis, apostrophes, inverted commas for direct speech, hyphens, ellipsis and bullet points.'),
        'spelling-and-vocabulary' => array('name' => 'Spelling and vocabulary', 'in' => '/(suffix|prefix|homophone|spelling|silent-letter|ie-ei|synonym|antonym|formal-language|word-families|word-list|ture-endings|adding-|plurals|ff-ll|days-of|tricky|ful-less|roots|confused-words|spelling-for-gcse|nineteenth-century|misspelt|academic-vocab)/', 'out' => '/^$/',
            'blurb' => 'Suffixes such as -cious, -tial, -able and -ible, homophones, words from the statutory spelling lists, synonyms, antonyms and formal vocabulary.'),
        'reading-and-analysis' => array('name' => 'Reading and analysis', 'in' => '/(figurative|narrative-perspective|poetic|purpose-and-text|tone-and-mood|structural-devices|characterisation|drama-terms|shakespeare|literary-devices|genre-conventions|assessment-objectives|narrative-structure|connotations|writers-attitude|structural-shifts|comparing-writers|spoken-language|note-making|tone-and-word|evaluating-sources|hyperbole|satire|narrative-point)/', 'out' => '/^$/',
            'blurb' => 'Figurative and literary devices, narrative perspective, poetic forms and devices, tone and mood, structure, characterisation, drama terms, Shakespeare’s language and genre conventions.'),
        'writing' => array('name' => 'Writing', 'in' => '/(formal-and-informal|discourse-markers|persuasive|sentence-openers|rhetorical|argument-structure|forms-of-non-fiction|sensory-description|classified|notices|letters-articles|fallac)/', 'out' => '/^$/',
            'blurb' => 'Formal and informal language, discourse markers, persuasive and rhetorical techniques, sentence openers and structuring an argument.'),
    );
}

function topic_defs_foreign_lang($country, $subject) {
    $L = ucfirst($subject);
    return array(
        'present-tense' => array('name' => 'Verbs in the present', 'in' => '/(present|ser$|^subject-pronouns|tener|-verbs-present|stem-changing|irregular-yo|ir-and-ir-a|reflexive|progressive)/', 'out' => '/(perfect|subjunctive)/',
            'blurb' => "Regular and irregular verbs in the present tense, stem-changing verbs, reflexive verbs and the near future in $L."),
        'past-tenses' => array('name' => 'Past tenses', 'in' => '/(preterite|imperfect|present-perfect|pluperfect|passe|perfekt|praeteritum)/', 'out' => '/subjunctive/',
            'blurb' => "The preterite, the imperfect, the present perfect and the pluperfect in $L, and when to use each one."),
        'future-conditional-and-subjunctive' => array('name' => 'Future, conditional and subjunctive', 'in' => '/(future|conditional|subjunctive|si-clauses|commands)/', 'out' => '/^$/',
            'blurb' => "The future and conditional, commands, the subjunctive and if-clauses in $L."),
        'grammar' => array('name' => 'Grammar', 'in' => '/(gender|articles|plurals|adjective|ser-and-estar|gustar|question-words|possessive|demonstratives|object-pronouns|comparatives|por-and-para|saber-and-conocer|cases|word-order)/', 'out' => '/^$/',
            'blurb' => "Nouns and articles, adjective agreement, pronouns, comparisons, possessives and other key points of $L grammar."),
        'vocabulary' => array('name' => 'Vocabulary and communication', 'in' => '/(greetings|numbers|days-months|telling-the-time|family|school|food|house|town|free-time|clothes|weather|body|holidays|jobs|environment|technology|false-friends|reading|translation)/', 'out' => '/^$/',
            'blurb' => "Everyday words and phrases by topic, numbers, dates and time, false friends, reading and translation in $L."),
    );
}

function topic_defs_social_us() {
    return array(
        'history' => array('name' => 'History', 'in' => '/(revolution|republic|expansion|civil-war|immigration|progressive|world-war|depression|cold-war|civil-rights-movement|modern-america|ancient|empire|middle-ages|renaissance|reformation|exploration|enlightenment|revolutions|industrial|imperialism|colon|history|thirteen-colonies|explorers|native|civilizations|new-nation|mesopotamia|islamic|medieval|mesoamerica|age-of-jackson|sectionalism|reconstruction|famous-americans|symbols|classical)/', 'out' => '/(civil-liberties|geography)/',
            'blurb' => 'From the first colonies and the Revolution to the Civil War, the world wars, the Cold War and the civil rights movement, plus ancient and world history.'),
        'civics-and-government' => array('name' => 'Civics and government', 'in' => '/(government|constitution|bill-of-rights|federalism|congress|presidency|courts|liberties|elections|citizenship|civic|rights|communities|three-branches)/', 'out' => '/^$/',
            'blurb' => 'The Constitution and the Bill of Rights, the three branches, checks and balances, federalism, elections and voting, and the rights and duties of citizens.'),
        'geography' => array('name' => 'Geography', 'in' => '/(geograph|maps|regions|continents|climate|population|landforms|physical|states-and-capitals|africa-and|asia-and|europe-and|^the-americas$)/', 'out' => '/^$/',
            'blurb' => 'Maps and globes, latitude and longitude, landforms and climate, regions of the United States and the world, and population and resources.'),
        'economics' => array('name' => 'Economics', 'in' => '/(econom|supply|demand|money|market|trade|banking|personal-finance|scarcity|goods-and-services|business|gdp|inflation|fiscal)/', 'out' => '/^$/',
            'blurb' => 'Scarcity and choices, supply and demand, markets and money, banks and the Federal Reserve, trade and personal finance.'),
    );
}

function topic_defs_history_uk() {
    return array(
        'ancient-civilisations' => array('name' => 'Ancient and world civilisations', 'in' => '/^(ancient-egypt|the-first-civilisations|the-roman-empire|ancient-greece|early-islamic-civilisation|the-maya|the-kingdom-of-benin)$/', 'out' => '/^$/',
            'blurb' => 'Ancient Egypt, Sumer, the Indus Valley and Shang China, the Roman Empire, ancient Greece, Baghdad and early Islamic civilisation, the Maya and the kingdom of Benin.'),
        'britain-before-1066' => array('name' => 'Britain before 1066', 'in' => '/^(stone-age-britain|bronze-and-iron-age-britain|roman-britain|anglo-saxons-and-scots|vikings-and-anglo-saxons)$/', 'out' => '/^$/',
            'blurb' => 'Stone Age, Bronze Age and Iron Age Britain, Roman Britain, the Anglo-Saxons and Scots, and the Viking and Anglo-Saxon struggle for England.'),
        'medieval-britain' => array('name' => 'Medieval Britain 1066–1509', 'in' => '/^(the-norman-conquest|medieval-life-and-the-feudal-system|the-medieval-church-and-the-crusades|magna-carta-and-the-first-parliaments|the-black-death-and-the-peasants-revolt|the-hundred-years-war-and-the-wars-of-the-roses|crime-and-punishment-through-time)$/', 'out' => '/^$/',
            'blurb' => 'The Norman Conquest, the feudal system and castles, the medieval Church, Magna Carta and parliament, the Black Death, the Wars of the Roses, and crime and punishment through time.'),
        'early-modern-britain' => array('name' => 'Tudors and Stuarts 1509–1745', 'in' => '/^(the-tudors-and-the-reformation|elizabeth-i|the-english-civil-war|restoration-revolution-and-union)$/', 'out' => '/^$/',
            'blurb' => 'Henry VIII and the Reformation, Elizabeth I and the Armada, the English Civil War, the Glorious Revolution and the union of England and Scotland.'),
        'industry-and-empire' => array('name' => 'Industry and empire 1745–1901', 'in' => '/^(the-industrial-revolution|the-transatlantic-slave-trade-and-abolition|the-british-empire|victorian-britain-and-reform)$/', 'out' => '/^$/',
            'blurb' => 'The Industrial Revolution, the transatlantic slave trade and its abolition, the British Empire, and Victorian reform and the vote.'),
        'the-twentieth-century' => array('name' => 'The twentieth century', 'in' => '/^(britain-in-the-second-world-war|the-first-world-war|votes-for-women|the-rise-of-the-dictators|the-second-world-war|the-holocaust|britain-since-1945|the-end-of-empire|the-cold-war)$/', 'out' => '/^$/',
            'blurb' => 'The First World War, votes for women, the dictators, the Second World War and the Holocaust, Britain since 1945, the end of empire and the Cold War.'),
    );
}

function topic_defs_geography_uk() {
    return array(
        'locational-knowledge' => array('name' => 'Places and locational knowledge', 'in' => '/^(countries-and-cities-of-the-uk|the-countries-of-europe|north-and-south-america|the-geography-of-africa|the-geography-of-asia)$/', 'out' => '/^$/',
            'blurb' => 'The countries, capitals and features of the UK, Europe, North and South America, Africa and Asia.'),
        'map-skills' => array('name' => 'Maps and geographical skills', 'in' => '/^(compass-points-and-map-symbols|latitude-longitude-and-time-zones|ordnance-survey-map-skills)$/', 'out' => '/^$/',
            'blurb' => 'Compass points, map keys and symbols, four- and six-figure grid references, scale, contour lines, latitude, longitude and time zones.'),
        'physical-geography' => array('name' => 'Physical geography', 'in' => '/^(volcanoes-and-earthquakes|rivers-and-the-water-cycle|biomes-and-climate-zones|mountains|weather-and-climate|rocks-weathering-and-soils|rivers-and-flooding|coasts|glaciation|plate-tectonics|ecosystems-and-biomes|climate-change)$/', 'out' => '/^$/',
            'blurb' => 'Volcanoes and earthquakes, rivers and flooding, coasts and glaciers, weather and climate, rocks and soils, biomes and ecosystems, and climate change.'),
        'human-geography' => array('name' => 'Human geography', 'in' => '/^(settlements-and-land-use|natural-resources-and-energy|trade-and-economic-activity|food-and-farming|population-and-urbanisation|development-and-inequality|economic-activity-and-globalisation|resources-and-sustainability)$/', 'out' => '/^$/',
            'blurb' => 'Settlements and land use, natural resources and energy, farming, trade and globalisation, population and cities, and development and inequality.'),
    );
}

function topic_defs_ela() {
    return array(
        'grammar' => array('name' => 'Grammar and usage', 'in' => '/(parts-of-speech|nouns|pronoun|verbs|verb-tense|subject-verb|comparative|conjunction|adjective|adverb|preposition|sentence|clause|modifier|interjection|voice-and-mood|gerund|participle|infinitive|phrase|fragment|run-on|confused|modal|progressive|relative|determiner|position-word|question-word|verbal|(^|-)voice|mood|parallel|usage)/', 'out' => '/(possessive|proverb|coordinate-adjective|irony|semicolon|colons|foreign)/',
            'blurb' => 'Nouns, pronouns, verbs, adjectives and adverbs, plurals and irregular verbs, verb tenses, subject-verb agreement, comparatives, conjunctions and building simple, compound and complex sentences.'),
        'capitalization-and-punctuation' => array('name' => 'Capitalization and punctuation', 'in' => '/(capitaliz|comma|quotation|possessive|punctuation|apostrophe|semicolon|colon|dash|hyphen|ellipsis|titles|capitals|coordinate-adjective)/', 'out' => '/^$/',
            'blurb' => 'Capital letters in names and titles, commas in addresses, dates and letters, quotation marks in dialogue and apostrophes in possessive nouns.'),
        'spelling' => array('name' => 'Spelling and phonics', 'in' => '/(spelling|phonics|syllable|vowel|blend|digraph|rhym|homophone|decoding|small-letters|first-and-last-sounds|sight-word|misspell)/', 'out' => '/^$/',
            'blurb' => 'Spelling rules for adding endings, tricky high-frequency words, syllables and sound patterns.'),
        'vocabulary' => array('name' => 'Vocabulary and word meaning', 'in' => '/(prefix|suffix|root|context-clue|literal|figurative|idiom|simile|metaphor|shades|synonym|antonym|word-relationship|connotation|dictionary|greek|latin|analog|homograph|compound-word|categor|word-ending|opposite|sorting|allusion|concise|verbal-irony|puns|euphemism|oxymoron|nuance|hyperbole|academic)/', 'out' => '/(spelling)/',
            'blurb' => 'Prefixes, suffixes and root words, context clues, literal and nonliteral language, idioms and similes, and shades of meaning.'),
        'reading-informational-text' => array('name' => 'Reading informational text', 'in' => '/(main-idea|text-feature|cause-and-effect|sequence|text-structure|compare-and-contrast|author|fact-and-opinion|nonfiction|evidence|argument|central-idea|account|inferenc|summar|main-topic|conflicting|fallac|rhetoric|tone-and|sources)/', 'out' => '/^$/',
            'blurb' => 'Main idea and key details, text features like the table of contents, index and glossary, cause and effect, and sequence in nonfiction texts.'),
        'reading-literature' => array('name' => 'Reading literature', 'in' => '/(character|point-of-view|theme|moral|plot|setting|story|poem|poetry|drama|narrator|fable|inferenc|summar|dramatic|tone-and|satire)/', 'out' => '/authors-point-of-view/',
            'blurb' => 'Character traits and feelings, point of view and the narrator, story elements, and the central message of fables and stories.'),
    );
}

function topic_defs_computing() {
    return array(
        'algorithms-and-programming' => array('name' => 'Algorithms and programming', 'in' => '/(algorithm|instruction|robot|sequence|repetition|loop|debug|bug|selection|conditional|variable|flowchart|python|programming|subprogram|function|string|array|iteration|computational|trace|recursion|object|class|java|procedure|robust|testing|abstraction|decomposition|searching-and-sorting|sorting-algorithm|searching-algorithm|big-o|graph-algorithm|data-structure|stack|queue|linked-list|hash|tree|paradigm|casting|methods-scope|text-files|program-design|correcting-errors|(^|-)lists(-|$)|simulation|graphs-and-shortest|reverse-polish|flow-of-control|tuples-and-dictionaries|exception-handling)/', 'out' => '/(search-engine|searching-the-web|database|sql|network|internet|ranking-functions)/',
            'blurb' => 'Algorithms as steps in order, robots and block code, loops, selection and variables, flowcharts, Python and pseudocode, searching and sorting, subprograms, testing and, at A level, data structures and Big O.'),
        'data-representation' => array('name' => 'Binary and data representation', 'in' => '/(binary|hexadecimal|data-representation|characters|images-and-sound|compression|number-system|floating|units-and|twos-complement|encoding)/', 'out' => '/^$/',
            'blurb' => 'Bits and bytes, binary and denary, hexadecimal, binary addition, overflow and shifts, characters and ASCII, images, sound, compression and, at A level, two’s complement and floating point.'),
        'computer-systems' => array('name' => 'Computer systems', 'in' => '/(computer-architecture|computer-organisation|parts-of-a-computer|using-a-computer|inputs|inside-a-computer|hardware|cpu|memory|storage|systems-architecture|processor|assembly|operating-system|system-software|logic|boolean|languages-and-ides|turing|finite-state|regular-expression|systems-software|emerging-technologies)/', 'out' => '/(network|safe)/',
            'blurb' => 'Input, output and storage, the CPU and the fetch–execute cycle, memory, operating systems, Boolean logic and logic gates, programming languages and translators, and the theory of computation.'),
        'networks-and-the-internet' => array('name' => 'Networks and the internet', 'in' => '/(network|internet|error-detection|the-web|searching-the-web|search-engine|packet|protocol|html|web-pages|fault-tolerance|parallel-and-distributed)/', 'out' => '/(security|safe)/',
            'blurb' => 'The internet and the World Wide Web, searching well, packets, IP addresses, routers and DNS, HTML, network topologies and protocols such as TCP/IP.'),
        'data-and-databases' => array('name' => 'Data, spreadsheets and databases', 'in' => '/(database|sql|spreadsheet|data-in-tables|sorting-and-grouping|branching|records|big-data|normalisation|normalization|extracting-information|information-management|ranking-functions)/', 'out' => '/^$/',
            'blurb' => 'Sorting with yes/no questions, branching databases, spreadsheets and formulas, records and fields, searching a database and SQL.'),
        'safety-and-impacts' => array('name' => 'Online safety and impacts of computing', 'in' => '/(safe|safety|responsible|footprint|wellbeing|security|cyber|encryption|ethic|legal|impact|technology-around|effects|bias|crowdsourcing|ipr-|it-act|e-commerce|falsehood)/', 'out' => '/^$/',
            'blurb' => 'Keeping personal information private, strong passwords, being kind online, reliable information, cyber security threats and protection, encryption and the legal, ethical and environmental impacts of computing.'),
    );
}

/* ---------------------------------------------------------------- topic in one grade
   /worksheets/us/math/topics/fractions/grade-4/ : the page for searches like "grade 4 fractions worksheets".
   Languages with a text set in inc/tg_text.php, and only when the grade has at least TOPIC_GRADE_MIN units of the topic. */
require_once __DIR__ . '/tg_text.php';
define('TOPIC_GRADE_MIN', 2);
function topic_grade_lang_ok($country) { return tg_lang($country) !== ''; }
/* grade => units of one topic, only grades with enough units */
function topic_grade_groups($units) {
    $g = array();
    foreach ($units as $u) $g[$u['grade']][] = $u;
    foreach ($g as $k => $list) if (count($list) < TOPIC_GRADE_MIN) unset($g[$k]);
    return $g;
}
/* path of the topic-in-grade page, or '' when there is none */
function topic_grade_path($country, $subject, $tk, $grade) {
    static $cache = array();
    if (!topic_grade_lang_ok($country)) return '';
    $key = $country['code'] . '/' . $subject . '/' . $tk;
    if (!isset($cache[$key])) {
        $all = topics_for($country['code'], $subject);
        $cache[$key] = isset($all[$tk]) ? topic_grade_groups($all[$tk]) : array();
    }
    return isset($cache[$key][$grade]) ? $country['code'] . '/' . $subject . '/topics/' . $tk . '/' . $grade . '/' : '';
}

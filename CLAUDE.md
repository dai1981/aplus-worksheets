# Aplus worksheets（apu2.com/worksheets/）

各国の学習指導要領に沿った、無料のレッスン＋100問クイズ＋印刷用プリント（4ページ）。
ページは PHP が DB から作る動的ページ。**静的HTMLは作らない**（ロリポップのファイル数上限のため）。

## 仕組み

| 場所 | 中身 | 本番への反映 |
|------|------|-------------|
| `site/worksheets/` | PHP・CSS・JS（ページの型枠） | GitHub Actions が FTP で `/aplus/worksheets/` へ |
| `content/catalog.json` | 国・教科・学年 | Actions が `api/sync.php` 経由で DB（ws_country / ws_subject / ws_grade） |
| `content/{国}/{教科}/{学年}/{単元}.json` | 1単元のレッスン・問題 | Actions が DB の ws_unit へ（変わった単元だけ） |
| `tools/gen_*.py` | 単元JSONを作る生成スクリプト | （実行してJSONをコミットする） |
| `tools/check.py` | 公開前チェック | Actions が毎回実行。エラーなら止まる |

main に push すると `.github/workflows/deploy.yml` が「チェック → FTP → DB更新」を自動で行う。
FTP は上書きのみ（`--delete` を絶対に付けない）。DB は ws_ の4テーブルへの REPLACE だけ（DELETE・DROP・ALTER を書かない）。

## 「次の単元」と言われたら

1. 下のロードマップで、まだ `content/` に無い最初の単元を選ぶ
2. `tools/gen_{国}_{教科}_{学年}_{単元}.py` を新しく作る（既存の `gen_us_math_g3_time.py` などと同じ形）
   - 出力: `content/{国}/{教科}/{学年}/{slug}.json`
   - `random.Random(固定の数)` を使い、何度実行しても同じ問題になるようにする
3. `python3 tools/gen_....py` を実行
4. 算数・数学なら `python3 tools/more_build.py unit content/…/{slug}.json`（2周目用の追加問題）。そのあと `python3 tools/check.py` がエラー0・警告0になるまで直す
5. 生成スクリプトとJSONを **main に直接コミット**して push（ブランチ・PRは作らない）
   - メッセージ例: `Add us/math/grade-3/perimeter (3.MD.D.8)`
6. ユーザーには短く日本語で、作った単元と確認URLを伝える
   - 例: https://www.apu2.com/worksheets/us/math/grade-3/perimeter/

## トピック別ページとプレビュー画像（毎回あわせて強くする）

- トピック別ページ `/{国}/{教科}/topics/{topic}/` は `site/worksheets/inc/topics.php` の正規表現（単元 slug に一致）で自動で集まる。3単元以上で公開
- 新しい単元を作ったら、どのトピックに入るか確認する（`unit_topic_slugs()`）。どれにも入らない・違うトピックに入るときは `in`/`out` の正規表現を直す
- 新しい分野が3単元以上たまったら、`topic_defs()` に新しいトピックを足す（name・blurb、英国式は name_gb/blurb_gb）
- プレビュー画像 `.../preview.png`（1200×630、og:image・サイトマップ）は単元・学年・トピックで自動。ファイルは作らない（毎回 PHP の GD で描く）
- 新しい国は `topic_gb()`（英国式の綴り）と core.php の UI 文言を確認する

## 単元JSONの形

```json
{
  "country": "us", "subject": "math", "grade": "grade-3", "slug": "perimeter",
  "title": "H1", "seo_title": "<title>", "short_title": "Perimeter",
  "domain": "学年ページでのグループ見出し（例: Measurement & Data）",
  "standard_code": "3.MD.D.8", "standard_url": "...", "standard_text": "基準の原文",
  "meta_desc": "...", "key_big": "一番大事な考え（大きく表示）", "key_sub": "補足",
  "body_html": "レッスン本文のHTML", "faq": [{"q": "...", "a": "..."}],
  "sets": [ {"title": "セット名", "items": [ {"q": "問題HTML", "c": ["4つの選択肢"], "a": 0, "e": "解説"} ] } ],
  "pdf_url": "", "sort": 7, "updated": "YYYY-MM-DD"
}
```

- セットは **5つ、各20問**（合計100問）。易しい → 難しい の順。最後は文章題
- `sort` は学年ページでの並び順。既存の最大値＋1
- HTML の属性は **シングルクォート**、バックスラッシュ禁止（`check.py` で検出）
- 図は inline SVG（`viewBox='0 0 W H'` を必ず付ける）。時計など正方形の図は印刷で大きく出る
- 分数は `<span class='fr'><span class='fn'>1</span><span class='fd'>4</span></span>`

## 品質ルール（学習者に分かりやすく、正確に）

- 誤答は「よくある間違い」から作る（適当な数字にしない）
- 英語の文法を確認: `1 minute`（複数形にしない）、`p.m.` の後に `.` を重ねない、人名と代名詞の一致
- 場面と数値を現実に合わせる（登校は朝、映画は夜、9:60 のような時刻を作らない）
- 同じ問題を繰り返さない。答えが0になる問題（9:00 to 9:00）を作らない
- `body_html` は「考え方 → 例 → よくある間違い」の順で、短い文で
- 絵文字は使わない（必要ならSVG）
- 正解だけが長い選択肢にしない（誤答も同じくらいの長さの「よくある間違い」に）。英語圏の理科・情報は `python3 tools/trim_answers.py`（長すぎる正解を理由の前で切り、全文は解説へ）と `python3 tools/apply_distractors.py`（tools/distractors/*.json：正解の文 → 同じくらい長い誤答）を、単元を作り直したあとにも実行する。調べるのは scratchpad の give.py のように「正解が誤答の 1.5 倍以上・5 語以上」の割合で
- 長い正解の一覧は `python3 tools/long_answers.py`（国/教科ごとの数）と `python3 tools/long_answers.py us/sat out.json`（まだ誤答のない正解・例の問題・誤答）。新しい誤答は tools/distractors/<名前>.json（{正解: 誤答}）に書いて apply_distractors.py。試験（50 セット）にも当たる。ws_common.balance() も同じ表を当てるので、試験の生成スクリプトで作り直しても残る。自前の balance を持つ生成スクリプトで作り直して消えたときは check.py がエラーにする（apply_distractors.py を実行）

## ロードマップ（効果の高い順）

新しい国は GDP の高い順（中国本土は Google が使えず AdSense の効果が小さいので後回し）

US / Math / Grade 3（Common Core）
1. multiplication-facts ✓ 2. division-facts ✓ 3. rounding ✓ 4. fractions ✓ 5. telling-time ✓ 6. area ✓
7. perimeter ✓
8. add-subtract-within-1000 ✓
9. two-step-word-problems ✓
10. picture-and-bar-graphs ✓
11. line-plots-measurement ✓
12. quadrilaterals ✓
13. mass-and-volume ✓
14. multiply-by-multiples-of-10 ✓
15. properties-of-multiplication ✓
16. partition-shapes ✓

US / Math / Grade 4（Common Core）
1. multi-digit-multiplication ✓
2. long-division ✓
3. equivalent-fractions ✓
4. compare-fractions ✓
5. add-subtract-fractions ✓
6. multiply-fractions-by-whole-numbers ✓
7. decimals-tenths-hundredths ✓
8. place-value-rounding ✓
9. add-subtract-multi-digit ✓
10. factors-multiples-prime ✓
11. multiplicative-comparison-word-problems ✓
12. measurement-conversions ✓
13. area-perimeter-formulas ✓
14. measuring-angles ✓
15. lines-angles-shapes ✓
16. line-symmetry ✓
17. number-shape-patterns ✓
18. line-plots-fractions ✓

Grade 4 からは 1,000 以上の数にカンマを付ける（例: 4,536）。

US / Math / Grade 2（Common Core）— 1000 まで（カンマなし。Grade 3 と同じ）。文は短く、7〜8歳が読める英語で
1. addition-subtraction-facts ✓
2. add-subtract-within-100 ✓
3. word-problems-within-100 ✓
4. place-value ✓
5. counting-money ✓
6. telling-time-5-minutes ✓
7. add-subtract-within-1000 ✓
8. compare-three-digit-numbers ✓
9. skip-counting ✓
10. odd-and-even ✓
11. arrays-repeated-addition ✓
12. measuring-length ✓
13. length-word-problems ✓
14. graphs-and-line-plots ✓
15. shapes-and-attributes ✓
16. halves-thirds-fourths ✓

US / Math / Grade 5（Common Core）— 1,000 以上はカンマ付き
1. add-subtract-fractions-unlike ✓
2. multiply-fractions ✓
3. divide-fractions ✓
4. add-subtract-decimals ✓
5. multiply-divide-decimals ✓
6. volume ✓
7. numerical-expressions ✓
8. coordinate-plane ✓
9. multi-digit-multiplication ✓
10. long-division-two-digit-divisors ✓
11. decimal-place-value-rounding ✓
12. fractions-as-division ✓
13. multiplication-as-scaling ✓
14. measurement-conversions ✓
15. classify-two-dimensional-figures ✓
16. patterns-and-relationships ✓
17. line-plots-fractions ✓

US / Math / Grade 6（Common Core）— 1,000 以上はカンマ付き。負の数は「−」（U+2212）
1. ratios ✓
2. unit-rates ✓
3. ratio-tables ✓
4. percents ✓
5. divide-fractions-by-fractions ✓
6. gcf-and-lcm ✓
7. negative-numbers ✓
8. exponents-order-of-operations ✓
9. one-step-equations ✓
10. writing-evaluating-expressions ✓
11. equivalent-expressions ✓
12. area-of-polygons ✓
13. absolute-value-and-ordering ✓
14. coordinate-plane-four-quadrants ✓
15. inequalities ✓
16. mean-median-mode-range ✓
17. surface-area-nets ✓
18. volume-fractional-edges ✓
19. decimal-operations ✓
20. converting-units-with-ratios ✓

US / Math / Grade 1（Common Core）— 120 まで（カンマなし）。文はとても短く、6〜7歳が読める英語で。絵（SVG）を多く
1. addition-subtraction-within-20 ✓
2. word-problems-within-20 ✓
3. add-three-numbers ✓
4. place-value-tens-ones ✓
5. count-to-120 ✓
6. compare-two-digit-numbers ✓
7. add-within-100 ✓
8. ten-more-ten-less ✓
9. subtract-multiples-of-10 ✓
10. telling-time-hour-half-hour ✓
11. measuring-length ✓
12. equal-sign-missing-numbers ✓
13. addition-subtraction-strategies ✓
14. organize-data ✓
15. shapes-and-attributes ✓
16. halves-and-fourths ✓

UK / Maths / Year 4（National Curriculum in England）— country `uk`、subject `maths`、grade `year-N`、A4。
イギリス英語（colour, metre, maths, pupils, £/p, trapezium, exchange）。1,000 以上はカンマ。standard_code は「Year 4: 分野名」
1. times-tables ✓
2. place-value ✓
3. rounding ✓
4. roman-numerals ✓
5. column-addition-and-subtraction ✓
6. mental-multiplication-and-division ✓
7. short-multiplication ✓
8. fractions ✓
9. decimals ✓
10. money ✓
11. converting-units ✓
12. area-and-perimeter ✓
13. time-12-and-24-hour-clock ✓
14. angles-and-shapes ✓
15. lines-of-symmetry ✓
16. coordinates ✓
17. bar-charts-and-time-graphs ✓

UK / Maths / Year 6（KS2 SATs の学年）— Year 4 と同じルール
1. place-value-and-rounding ✓
2. long-multiplication ✓
3. long-division ✓
4. order-of-operations ✓
5. factors-multiples-and-primes ✓
6. simplifying-and-comparing-fractions ✓
7. adding-and-subtracting-fractions ✓
8. multiplying-and-dividing-fractions ✓
9. fractions-decimals-and-percentages ✓
10. decimal-calculations ✓
11. percentages-of-amounts ✓
12. ratio-and-proportion ✓
13. algebra ✓
14. converting-units ✓
15. area-perimeter-and-volume ✓
16. angles ✓
17. circles-and-nets ✓
18. coordinates-and-transformations ✓
19. pie-charts-and-line-graphs ✓
20. mean ✓

UK / Maths / Year 5 — Year 4 と同じルール
1. place-value-to-a-million ✓
2. rounding ✓
3. roman-numerals-to-1000 ✓
4. column-addition-and-subtraction ✓
5. factors-multiples-and-primes ✓
6. multiplication ✓
7. short-division ✓
8. multiply-and-divide-by-10-100-1000 ✓
9. equivalent-fractions-and-mixed-numbers ✓
10. adding-and-subtracting-fractions ✓
11. multiplying-fractions ✓
12. decimals-and-percentages ✓
13. converting-units ✓
14. area-and-perimeter ✓
15. measuring-angles ✓
16. reflection-and-translation ✓
17. line-graphs-and-tables ✓

UK / Maths / Year 3 — 1,000 まで。文は短く、絵を多く
1. place-value ✓
2. mental-addition-and-subtraction ✓
3. column-addition-and-subtraction ✓
4. 3-4-and-8-times-tables ✓
5. multiplication-and-division ✓
6. fractions ✓
7. tenths-and-adding-fractions ✓
8. measuring-length-mass-and-capacity ✓
9. perimeter ✓
10. money ✓
11. telling-the-time ✓
12. angles-and-lines ✓
13. 2d-and-3d-shapes ✓
14. bar-charts-and-pictograms ✓

UK / Maths / Year 2（KS1）— 100 まで。文はとても短く、絵を多く
1. place-value-to-100 ✓
2. counting-in-2s-3s-5s-and-10s ✓
3. number-bonds-to-20-and-100 ✓
4. adding-and-subtracting-2-digit-numbers ✓
5. 2-5-and-10-times-tables ✓
6. multiplication-and-division ✓
7. fractions ✓
8. money ✓
9. telling-the-time-to-5-minutes ✓
10. measuring ✓
11. 2d-and-3d-shapes ✓
12. position-and-direction ✓
13. pictograms-and-tally-charts ✓

UK / Maths / Year 1（KS1）— 100 まで（計算は 20 まで）。とても短い文、ほぼ全問に絵
1. counting-to-100 ✓
2. number-bonds-to-10-and-20 ✓
3. addition-and-subtraction-within-20 ✓
4. counting-in-2s-5s-and-10s ✓
5. halves-and-quarters ✓
6. length-height-mass-and-capacity ✓
7. money ✓
8. time ✓
9. 2d-and-3d-shapes ✓
10. position-and-direction ✓

UK / Maths / Year 7–9（KS3。National Curriculum の KS3 は 3 学年まとめての内容なので、White Rose 等の一般的な配分で学年に分ける）— Year 4 と同じルール。
生成スクリプトは `gen_uk_maths_y7_*`、共通部品は `tools/uk_ks3.py`（ws_common の上に UK の名前・£・make）。負の数は「−」。standard_code は「KS3: Number」形式（Number／Algebra／Ratio, proportion and rates of change／Geometry and measures／Probability／Statistics）

UK / Maths / Year 7
1. place-value-and-ordering ✓ 2. negative-numbers ✓ 3. order-of-operations ✓ 4. factors-multiples-and-primes ✓ 5. powers-and-roots ✓
6. rounding-and-estimation ✓ 7. fractions-decimals-and-percentages ✓ 8. adding-and-subtracting-fractions ✓ 9. multiplying-and-dividing-fractions ✓
10. percentages-of-amounts ✓ 11. algebraic-notation-and-substitution ✓ 12. simplifying-expressions ✓ 13. solving-equations ✓ 14. sequences ✓
15. ratio-and-proportion ✓ 16. angles ✓ 17. perimeter-and-area ✓ 18. coordinates-and-straight-line-graphs ✓ 19. averages-and-range ✓ 20. probability ✓

UK / Maths / Year 8
1. indices ✓ 2. standard-form ✓ 3. expanding-and-factorising ✓ 4. equations-with-unknowns-on-both-sides ✓ 5. inequalities ✓
6. changing-the-subject-of-a-formula ✓ 7. linear-graphs ✓ 8. percentage-change-and-interest ✓ 9. direct-and-inverse-proportion ✓
10. speed-distance-and-time ✓ 11. circles ✓ 12. volume-and-surface-area-of-prisms ✓ 13. angles-in-parallel-lines-and-polygons ✓
14. transformations ✓ 15. probability-of-combined-events ✓ 16. frequency-tables-and-charts ✓ 17. units-and-scale-drawings ✓

UK / Maths / Year 9
1. pythagoras-theorem ✓ 2. trigonometry ✓ 3. similarity-and-congruence ✓ 4. expanding-and-factorising-quadratics ✓ 5. simultaneous-equations ✓
6. quadratic-graphs ✓ 7. arithmetic-and-geometric-sequences ✓ 8. compound-interest-and-growth ✓ 9. volume-of-cylinders-cones-and-spheres ✓
10. arcs-and-sectors ✓ 11. bearings-and-loci ✓ 12. scatter-graphs-and-correlation ✓ 13. plans-and-elevations ✓ 14. real-life-graphs ✓
15. rounding-and-error-intervals ✓ 16. ratio-problems-and-best-buys ✓

UK / Maths / Year 10–11（KS4、GCSE Mathematics。DfE の GCSE subject content を一般的な配分で 2 学年に分ける）— Year 4 と同じルール。standard_code は「KS4: Algebra」形式、standard_url は GCSE mathematics subject content。
生成スクリプトは `gen_uk_maths_y10_*`・`gen_uk_maths_y11_*`（seed は 910NN・911NN）、共通部品は `tools/uk_gcse.py`：
port(他国の生成スクリプト名, seed, year, slug, sort, strand, std_text, title, short, meta=, rep=[(古い, 新しい)], swap={"one_x": 自前の関数}, set_titles=, body=, faq=, kb=, ks=) で SG Secondary・US 高校の build() を新しい seed と UK の名前・£・数の書き方で動かし、文をイギリス式に直して（ukify：Secondary N→Year N、O-Level→GCSE、$→£、空白区切り→カンマ）書く。
LEAKS（Singapore・GST・$・feet・miles・ringgit・Common Core など）が残ると止まるので、rep で直すか swap で問題関数を替える。US の内容が GCSE と違うとき（関数の四則、漸化式、parent function）は swap と body/faq で UK 版にする。make_gcse() は自前の単元用。seo_title は「Year 10 Maths: Surds Worksheets (GCSE)」
Year 10: 1. indices ✓ 2. standard-form ✓ 3. surds ✓ 4. algebraic-fractions ✓ 5. solving-quadratic-equations ✓ 6. quadratic-equations-in-context ✓ 7. equations-with-algebraic-fractions ✓ 8. inequalities ✓ 9. coordinate-geometry ✓
10. quadratic-graphs-and-turning-points ✓ 11. cubic-reciprocal-and-exponential-graphs ✓ 12. direct-and-inverse-proportion ✓ 13. congruent-and-similar-triangles ✓ 14. area-and-volume-of-similar-shapes ✓ 15. sine-and-cosine-rules ✓ 16. bearings-and-angles-of-elevation ✓ 17. probability-tree-diagrams ✓
Year 11: 1. sequences ✓ 2. composite-and-inverse-functions ✓ 3. transformations-of-graphs ✓ 4. exponential-growth-and-decay ✓ 5. equation-of-a-circle ✓ 6. circle-theorems ✓ 7. chords-and-tangents ✓ 8. vectors ✓ 9. vector-proof ✓ 10. trigonometry-in-3d ✓ 11. venn-diagrams-and-set-notation ✓ 12. cumulative-frequency-and-box-plots ✓
13. histograms ✓ 14. iteration ✓ 15. algebraic-proof ✓ 16. velocity-time-graphs ✓
（5・13〜16 と A level の proof・product-and-quotient-rules・hypothesis-testing-normal-and-correlation は `tools/uk_gap_units.py`（build(slug, year)）と自前の問題 `tools/uk_gap_own.py`。GCSE は seed 91100 + sort で make_gcse、A level は uk_alevel.unit。histogram は文脈ごとに階級幅（HCTX）、v–t グラフの区切りは目盛りの上、乗り物は速さで選ぶ（veh_for））
トピック：chords-and-tangents→circles、^venn-diagrams→probability、^histograms$→data-and-graphs、^iteration$・^proof$→algebra、velocity-time-graphs→mechanics

UK / Maths / Year 12–13（A level Mathematics。DfE の GCE AS and A level subject content。Year 12 は AS の内容、Year 13 は残り）— standard_code は「A level Mathematics: Pure mathematics」（Statistics・Mechanics）、domain は Pure Mathematics／Statistics／Mechanics、standard_url は GCE AS and A level mathematics、seo_title は「Year 12 A Level Maths: Quadratics Worksheets」。
単元の定義は `tools/uk_alevel_units.py`（units() が Year 12、units13() が Year 13。gen_uk_maths_y12_*・y13_* は build(slug, year) を呼ぶだけ。seed は 91000 + 100 × 学年 + sort）。
共通部品は `tools/uk_alevel.py`：mk(他国の生成スクリプト, 関数名, rep=, drop=, ln=True, keep=) で IN Class 11–12・US Algebra 2／Precalculus・SG Sec の問題関数を UK の名前とイギリス式の語（gradient・factorise・cosec・the second quadrant・square units・brackets、ln=True で log→ln）にして使う（IN の生成スクリプトは import すると JSON を書くので、mk は書き込みを止めて import する）。₹・synthetic division・Quadrant などが残る問題は落とす。unit() は単元全体で同じ問題を出さない。
自前の問題は `tools/uk_alevel_own.py`（二次不等式、一次と二次の連立、絶対値、部分分数、媒介変数、微分・接線・停留点、積分、反復法・Newton–Raphson・台形公式、抽出法、二項分布、仮説検定、suvat、v–t グラフ、F = ma、エレベーター、滑車、力の分解、摩擦と斜面、モーメント、放物運動、変化する加速度。g = 9.8）。正弦定理・余弦定理の逆三角関数は arcsin・arccos・arctan だけ（sec⁻¹ などは drop）
Year 12: 1. indices-and-surds ✓ 2. quadratics ✓ 3. equations-and-inequalities ✓ 4. polynomials-and-the-factor-theorem ✓ 5. graphs-and-transformations ✓ 6. straight-lines-and-circles ✓ 7. binomial-expansion ✓ 8. trigonometry ✓ 9. exponentials-and-logarithms ✓
10. differentiation ✓ 11. integration ✓ 12. vectors ✓ 13. statistical-sampling-and-data ✓ 14. probability ✓ 15. binomial-distribution-and-hypothesis-testing ✓ 16. kinematics ✓ 17. forces-and-newtons-laws ✓
Year 13: 1. functions-and-modulus ✓ 2. partial-fractions ✓ 3. sequences-and-series ✓ 4. radians-arcs-and-sectors ✓ 5. trigonometric-functions-and-formulae ✓ 6. differentiation-techniques ✓ 7. integration-techniques ✓ 8. parametric-and-differential-equations ✓
9. numerical-methods ✓ 10. vectors-in-3d ✓ 11. normal-distribution ✓ 12. conditional-probability ✓ 13. moments-and-friction ✓ 14. projectiles-and-variable-acceleration ✓ 15. product-and-quotient-rules ✓ 16. hypothesis-testing-normal-and-correlation ✓
Year 12 に 18. proof ✓（相関の検定の臨界値は問題文に書く。両側 5%・片側 5%・片側 1% の PMCC 表）
UK / Maths は Year 1〜13 まで完了
トピック（topics.php の uk）：calculus の名前を Calculus に（integration・numerical-methods・differential-equations）、binomial-distribution・normal-distribution→probability、partial-fractions→algebra、product-and-quotient-rules→calculus、hypothesis-testing→probability、新トピック mechanics（kinematics・newtons-laws・moments-and-friction・projectiles・velocity-time-graphs）

AU / Maths（Australian Curriculum v9.0）— country `au`、subject `maths`、grade `year-N`、A4。
オーストラリア英語（colour, metre, maths, analog, mixed numeral, column graph, students）。お金は $ と c（1c・2c 硬貨なし）。
数は 4 桁はそのまま（4536）、5 桁以上は空白区切り（10 000、ノーブレークスペース）。standard_code は v9 のコード（例: AC9M3N01）

AU / Maths / Year 3（NAPLAN の学年）
1. place-value-to-10000 ✓
2. adding-and-subtracting ✓
3. mental-strategies-and-number-sentences ✓
4. multiplication-facts-3-4-5-and-10 ✓
5. multiplying-and-dividing ✓
6. fractions ✓
7. money ✓
8. measuring-length-mass-and-capacity ✓
9. telling-the-time ✓
10. angles-as-turns ✓
11. 3d-objects ✓
12. maps-and-locations ✓
13. data-and-graphs ✓
14. chance ✓

AU / Maths / Year 5（NAPLAN の学年）
1. decimals ✓
2. factors-and-multiples ✓
3. comparing-fractions ✓
4. percentages ✓
5. adding-and-subtracting-fractions ✓
6. multiplication ✓
7. division ✓
8. estimation-and-money-problems ✓
9. number-sentences-multiplication-and-division ✓
10. metric-units ✓
11. perimeter-and-area ✓
12. 12-and-24-hour-time ✓
13. measuring-angles ✓
14. nets ✓
15. coordinates-and-transformations ✓
16. line-graphs-and-data ✓
17. chance ✓

AU / Maths / Year 4
1. multiplication-facts-to-10-x-10 ✓
2. decimals-tenths-and-hundredths ✓
3. equivalent-fractions ✓
4. multiplication-and-division-strategies ✓
5. adding-and-subtracting-large-numbers ✓
6. multiplying-and-dividing-by-10-and-100 ✓
7. counting-by-fractions-and-mixed-numerals ✓
8. rounding-and-estimation ✓
9. money-and-financial-problems ✓
10. odd-and-even-numbers ✓
11. number-sentences-addition-and-subtraction ✓
12. reading-scales-and-temperature ✓
13. perimeter-and-area ✓
14. time-am-pm-and-duration ✓
15. comparing-angles ✓
16. grid-references-and-maps ✓
17. symmetry ✓
18. shapes-and-composite-objects ✓
19. data-and-graphs ✓
20. chance ✓

AU / Maths / Year 6（高校準備の学年。NAPLAN はない）
1. integers-and-negative-numbers ✓
2. prime-composite-and-square-numbers ✓
3. comparing-and-ordering-fractions ✓
4. adding-and-subtracting-fractions ✓
5. adding-and-subtracting-decimals ✓
6. multiplying-and-dividing-decimals-by-powers-of-10 ✓
7. percentages-of-quantities ✓
8. estimation-and-financial-problems ✓
9. multiplying-and-dividing-larger-numbers ✓
10. number-patterns ✓
11. order-of-operations-and-equations ✓
12. converting-metric-units ✓
13. area-of-rectangles ✓
14. timetables-and-itineraries ✓
15. angles-on-a-line-and-at-a-point ✓
16. prisms-and-cross-sections ✓
17. cartesian-plane-four-quadrants ✓
18. transformations-and-tessellations ✓
19. interpreting-data ✓
20. probability ✓

AU / Maths / Year 2（文は短く、絵を多く。NAPLAN はない）
1. place-value-to-1000 ✓
2. addition-and-subtraction-facts-to-20 ✓
3. adding-and-subtracting-2-digit-numbers ✓
4. word-problems-and-number-sentences ✓
5. twos-doubling-and-halving ✓
6. multiplying-and-dividing-with-groups ✓
7. money ✓
8. halves-quarters-and-eighths ✓
9. number-patterns ✓
10. telling-the-time-to-the-quarter-hour ✓
11. calendars-and-dates ✓
12. measuring-length-mass-and-capacity ✓
13. turns ✓
14. 2d-shapes ✓
15. maps-and-directions ✓
16. data-tables-and-graphs ✓

AU / Maths / Year 1（とても短い文、ほぼ全問に絵）
1. numbers-to-120 ✓
2. tens-and-ones ✓
3. addition-and-subtraction-within-20 ✓
4. skip-counting-by-2s-5s-and-10s ✓
5. word-problems-and-money ✓
6. sharing-and-grouping ✓
7. repeating-patterns ✓
8. measuring-and-comparing ✓
9. days-weeks-months-and-time ✓
10. shapes-and-objects ✓
11. position-and-directions ✓
12. data-and-tally-marks ✓
13. chance ✓

AU / Maths / Foundation（最初の学年。州ごとに Kindergarten・Prep・Pre-primary・Reception・Transition と呼ぶ。5〜6歳）— grade `foundation`（name「Foundation」、sort 0）。生成スクリプトは `gen_au_maths_f_*`、共通部品は `tools/f_common.py`（k_pics・k_common の上にオーストラリア英語・AU の名前・sky_svg・days_svg・pictograph_svg・pattern_svg・glasses_svg・make）。とても短い文、ほぼ全問に絵。unit.php で educationalLevel に州ごとの呼び名を入れる
1. numbers-to-20 ✓ 2. subitising-to-5 ✓ 3. counting-and-comparing-collections ✓ 4. part-part-whole-to-10 ✓ 5. adding-and-taking-away ✓ 6. sharing-and-grouping ✓
7. repeating-patterns ✓ 8. comparing-length-mass-and-capacity ✓ 9. days-and-times-of-day ✓ 10. shapes ✓ 11. position-and-location ✓ 12. sorting-and-data ✓

AU / Maths / Year 7–8（高校。生成スクリプトは `gen_au_maths_y7_*`・`gen_au_maths_y8_*`、共通部品は `tools/au_hs.py`（ws_common の上に AU の数の書き方・$・make）。負の数は「−」。standard_code は v9 のコード（例: AC9M8N04）、standard_url は v9 の Mathematics ページ）

AU / Maths / Year 7
1. square-numbers-and-square-roots ✓ 2. prime-factorisation-and-index-notation ✓ 3. fractions-decimals-and-percentages ✓ 4. rounding-and-estimation ✓ 5. adding-and-subtracting-fractions ✓ 6. multiplying-and-dividing-fractions ✓
7. percentages-and-discounts ✓ 8. adding-and-subtracting-integers ✓ 9. ratios ✓ 10. formulas-and-substitution ✓ 11. algebraic-expressions ✓ 12. solving-linear-equations ✓
13. area-of-triangles-and-parallelograms ✓ 14. volume-of-prisms ✓ 15. circumference-and-pi ✓ 16. angles-and-parallel-lines ✓ 17. angle-sum-of-triangles-and-polygons ✓ 18. transformations-on-the-cartesian-plane ✓
19. mean-median-mode-and-range ✓ 20. stem-and-leaf-plots ✓ 21. probability ✓

AU / Maths / Year 8
1. irrational-numbers-and-recurring-decimals ✓ 2. index-laws ✓ 3. integers-and-rational-numbers ✓ 4. percentages-profit-and-loss ✓ 5. expanding-and-factorising ✓ 6. linear-equations ✓
7. linear-inequalities ✓ 8. graphing-linear-relations ✓ 9. area-and-perimeter-of-composite-shapes ✓ 10. volume-and-capacity ✓ 11. circumference-and-area-of-circles ✓ 12. time-zones-and-duration ✓
13. rates ✓ 14. pythagoras-theorem ✓ 15. congruent-and-similar-triangles ✓ 16. properties-of-quadrilaterals ✓ 17. sampling-and-data ✓ 18. probability-of-two-events ✓

AU / Maths / Year 9–10（v9 の AC9M9・AC9M10。10A の内容（二次方程式の解の公式、正弦・余弦定理）も Year 10 に入れた）— 生成は `python3 tools/au_y910.py [9|10|slug …]`（1 単元ずつ別のプロセスで。seed は 99000 + 100 × 学年 + sort）。単元は au_y910.UNITS（学年, sort, slug, 種類, 元の生成スクリプト, v9 コード, 原文の要約, title, short, meta, extra）。
共通部品は `tools/au_port.py`：port() は UK Year 9（uk_ks3）・SG Secondary（sg_sec）・US 高校（us_hs）の make() の形の生成スクリプトを新しい seed・AU の名前・$・数の書き方で動かして make を横取り、auify（£→$、10p→10c、pupils→students、standard form→scientific notation、UK の名前・地名→AU、4,536→4536、12,345→12 345）して au_hs.make で書く。ukport() は UK GCSE の生成スクリプト（uk_gcse.port を呼ぶもの）の引数（元のモジュール・rep・swap）を取り出して同じことをする。
LEAKS（£・pence・VAT・GCSE・UK の地名・feet・miles・Singapore など）が残ると止まるので、extra の rep・swap で直す（real-life-graphs は CONV を AUD・€・¥ に、miles→km）。au_hs.domain_of は AC9M10 も読める。トピック：gradient-midpoint→coordinates、^growth-and-decay$→money、compound-events-and-tree→probability
Year 9: 1. real-numbers-and-surds ✓ 2. index-laws-with-integer-exponents ✓ 3. expanding-and-factorising-quadratics ✓ 4. gradient-midpoint-and-distance ✓ 5. quadratic-graphs ✓ 6. real-life-graphs ✓ 7. surface-area-and-volume-of-prisms-and-cylinders ✓ 8. scientific-notation ✓ 9. similarity-and-enlargement ✓ 10. trigonometric-ratios ✓ 11. ratio-rates-and-best-buys ✓ 12. comparing-data-sets ✓ 13. compound-events-and-tree-diagrams ✓
Year 10: 1. algebraic-fractions ✓ 2. simultaneous-equations ✓ 3. inequalities ✓ 4. exponential-and-other-non-linear-graphs ✓ 5. growth-and-decay ✓ 6. volume-and-surface-area-of-composite-objects ✓ 7. bearings-and-angles-of-elevation ✓ 8. congruence-and-similarity-proofs ✓ 9. circle-geometry ✓ 10. box-plots ✓ 11. scatterplots-and-correlation ✓ 12. venn-diagrams-and-conditional-probability ✓ 13. solving-quadratic-equations ✓ 14. sine-and-cosine-rules ✓
AU / Maths / Year 11–12（Australian Curriculum: Senior Secondary Mathematical Methods・Specialist Mathematics。Year 11 は Unit 1–2、Year 12 は Unit 3–4。1 つの学年ページに 2 科目（domain が科目名））— `python3 tools/au_senior.py [11|12|slug …]`（1 単元ずつ別のプロセスで。seed は 98000 + 100 × 学年 + sort）。UK A level の単元（uk_alevel_units・uk_gap_units の proof）を uk_alevel.unit で新しい seed で作り、au_port.auify でオーストラリアの名前・数の書き方に（suvat → constant acceleration）。standard_code は「Mathematical Methods Unit 1: Functions and graphs」。topics.php の uk の A level 調整を au にも
Year 11: quadratics equations-and-inequalities polynomials-and-the-factor-theorem graphs-and-transformations straight-lines-and-circles binomial-expansion probability trigonometry radians-arcs-and-sectors exponentials-and-logarithms sequences-and-series differentiation vectors proof ✓
Year 12: differentiation-techniques integration conditional-probability normal-distribution functions-and-modulus trigonometric-functions-and-formulae vectors-in-3d integration-techniques parametric-and-differential-equations kinematics ✓

CA-ON / Math（Ontario Curriculum 2020）— country `ca-on`（name「Ontario, Canada」）、subject `math`、grade `grade-N`、Letter。生成スクリプトは `gen_caon_math_*`。
カナダ英語（colour, metre, centre, math, grade, students, trapezoid, counterclockwise, bar graph）。お金は $ と ¢（nickel 5¢・dime・quarter・loonie・toonie、ペニーなし）。
数は 4 桁はそのまま、5 桁以上はノーブレークスペース区切り。standard_code は「Grade 3: B2.2」形式。EQAO は Grade 3・6

CA-ON / Math / Grade 3（EQAO の学年）
1. multiplication-facts-for-2-5-and-10 ✓
2. numbers-to-1000 ✓
3. adding-and-subtracting-to-1000 ✓
4. multiplication-and-division ✓
5. fractions-and-fair-shares ✓
6. rounding-and-estimating ✓
7. patterns ✓
8. equations-and-equivalence ✓
9. money-and-making-change ✓
10. telling-time ✓
11. length-and-perimeter ✓
12. mass-and-capacity ✓
13. area ✓
14. 2d-shapes-and-3d-objects ✓
15. location-and-movement ✓
16. data-and-graphs ✓
17. probability ✓

CA-ON / Math / Grade 6（EQAO の学年）
1. fractions-decimals-and-percents ✓
2. integers ✓
3. large-numbers-and-decimals ✓
4. adding-and-subtracting-fractions ✓
5. adding-and-subtracting-decimals ✓
6. multiplying-and-dividing-decimals ✓
7. multiplying-and-dividing-with-fractions ✓
8. factors-primes-and-divisibility ✓
9. ratios-rates-and-percents ✓
10. patterns-and-expressions ✓
11. equations-and-inequalities ✓
12. area-of-polygons ✓
13. measuring-angles ✓
14. cartesian-plane-and-transformations ✓
15. quadrilaterals-and-congruence ✓
16. metric-units-and-time ✓
17. data-and-graphs ✓
18. probability ✓
19. financial-literacy ✓

CA-ON / Math / Grade 4（EQAO なし）
1. multiplication-facts-to-10-x-10 ✓
2. numbers-to-10000 ✓
3. rounding-and-estimating ✓
4. adding-and-subtracting-to-10000 ✓
5. multiplying-by-one-digit-numbers ✓
6. dividing-by-one-digit-numbers ✓
7. fractions ✓
8. decimal-tenths ✓
9. patterns ✓
10. equations-and-inequalities ✓
11. data-and-graphs ✓
12. probability ✓
13. angles-and-rectangles ✓
14. coordinates-and-transformations ✓
15. mass-capacity-and-metric-units ✓
16. elapsed-time ✓
17. area-of-rectangles ✓
18. money-and-financial-literacy ✓

CA-ON / Math / Grade 5（EQAO なし。HST 13% は financial-literacy のみ）
1. multiplication-facts-to-12-x-12 ✓
2. numbers-to-100000 ✓
3. adding-and-subtracting-whole-numbers-and-decimals ✓
4. multiplying-two-digit-numbers ✓
5. dividing-by-two-digit-numbers ✓
6. equivalent-fractions-and-mixed-numbers ✓
7. decimals-to-hundredths ✓
8. fractions-decimals-and-percents ✓
9. multiplying-and-dividing-with-unit-fractions ✓
10. ratios-and-rates ✓
11. patterns ✓
12. expressions-equations-and-inequalities ✓
13. data-and-graphs ✓
14. probability ✓
15. triangles-and-congruence ✓
16. coordinates-and-transformations ✓
17. measuring-angles ✓
18. area-of-parallelograms-and-triangles ✓
19. metric-conversions ✓
20. financial-literacy ✓

CA-ON / Math / Grade 2（200 まで。文は短く、絵を多く）
1. numbers-to-200 ✓
2. counting-to-200 ✓
3. odd-and-even-numbers ✓
4. addition-and-subtraction-facts-to-20 ✓
5. adding-and-subtracting-to-100 ✓
6. equal-groups-and-sharing ✓
7. fractions-and-fair-shares ✓
8. patterns ✓
9. equality-and-missing-numbers ✓
10. data-and-graphs ✓
11. probability ✓
12. 2d-shapes-and-symmetry ✓
13. maps-and-directions ✓
14. measuring-length ✓
15. time ✓
16. money ✓

CA-ON / Math / Grade 1（50 まで。とても短い文、ほぼ全問に絵）
1. numbers-to-50 ✓
2. counting-and-estimating-to-50 ✓
3. addition-and-subtraction-facts-to-10 ✓
4. adding-and-subtracting-to-20 ✓
5. word-problems-to-50 ✓
6. equal-groups-and-fair-shares ✓
7. patterns ✓
8. equal-and-not-equal ✓
9. sorting-and-graphs ✓
10. probability ✓
11. 2d-shapes-and-3d-objects ✓
12. position-and-directions ✓
13. comparing-length-mass-and-capacity ✓
14. calendar-days-weeks-and-months ✓
15. money ✓

CA-ON / Math / Grade 7（EQAO なし。10億まで、負の数は −）
1. powers-and-large-numbers ✓
2. perfect-squares-and-square-roots ✓
3. comparing-fractions-and-decimals ✓
4. fractions-decimals-and-percents ✓
5. adding-and-subtracting-integers ✓
6. adding-and-subtracting-fractions ✓
7. gcf-and-lcm ✓
8. multiplying-and-dividing-fractions ✓
9. multiplying-and-dividing-decimals ✓
10. proportional-reasoning ✓
11. order-of-operations ✓
12. linear-growing-patterns ✓
13. algebraic-expressions ✓
14. equations-and-inequalities ✓
15. circle-graphs-and-data ✓
16. probability-of-independent-and-dependent-events ✓
17. transformations-and-dilations ✓
18. circles ✓
19. surface-area-and-volume ✓
20. exchange-rates-and-interest ✓

CA-ON / Math / Grade 8（EQAO なし。次は Grade 9）
1. scientific-notation ✓
2. square-roots-and-real-numbers ✓
3. percents ✓
4. adding-and-subtracting-integers ✓
5. multiplying-and-dividing-integers ✓
6. operations-with-fractions ✓
7. order-of-operations-with-rational-numbers ✓
8. proportional-relationships ✓
9. linear-relations ✓
10. expressions-and-binomials ✓
11. equations-and-inequalities ✓
12. scatter-plots-and-data ✓
13. probability-venn-and-tree-diagrams ✓
14. tessellations-and-transformations ✓
15. scale-drawings ✓
16. angle-properties ✓
17. pythagorean-theorem ✓
18. composite-area-and-volume ✓
19. interest-and-credit ✓

CA-ON / Math / Grade 9–12（Grade 9 は MTH1W（2021）、Grade 10 は MPM2D（2005）、Grade 11 は MCR3U Functions、Grade 12 は MHF4U・MCV4U（ベクトル）・MDM4U（2007）。Grade 12 のページに 3 科目が並ぶ（domain が「MHF4U: Advanced Functions」など））— 生成は `python3 tools/caon_hsm.py [grade-9|slug …]`（1 単元ずつ別のプロセスで。seed は 230000 + 1000 × 学年 + sort）。単元は caon_hsm.UNITS（US 高校・US Grade 7–8・UK Year 9 の生成スクリプト）。
共通部品は `tools/xport.py`：Country（名前・地名・お金・数の書き方・words・leaks・fix）と port()（make() の形と US Grade 6–8 の write_unit() の形の両方を横取り。rep は文字の置き換え、irep は特定の問題だけの置き換え、drop は問題関数を包んで合う問題を作り直す、swap は関数の差し替え）。
caon_hsm は METRIC（ft→m、miles→km、mph→km/h、lb→kg、gallon→litre）で単位を書き換え、物理の式が変わる問題（−16t² の落下、v² sin 2θ / 32 の射程）は IREP と _app_metric でメートル法（5t²、9.8）に作り直す。fix は uk_text → ca_cs.FIX（-ize）→ m∠→∠、meter→metre。standard_code は「MTH1W, Strand C: Algebra」「MPM2D: Trigonometry」「MHF4U: Trigonometric Functions」。core.php の grade_standard() に ca-on/math の 9–12
Grade 9: exponent-laws simplifying-algebraic-expressions solving-linear-equations rearranging-formulas slope-and-rate-of-change linear-relations scatter-plots-and-lines-of-best-fit volume-of-prisms-cylinders-cones-and-spheres angle-properties simple-and-compound-interest ✓
Grade 10: solving-linear-systems midpoint-and-length-of-a-line-segment equations-of-circles multiplying-polynomials factoring-polynomials solving-quadratic-equations-by-factoring quadratic-formula-and-completing-the-square graphing-quadratic-relations similar-triangles primary-trigonometric-ratios sine-law-and-cosine-law ✓
Grade 11: functions-and-function-notation domain-and-range inverse-functions transformations-of-functions rational-expressions exponent-laws-and-rational-exponents exponential-functions trigonometric-identities sequences-and-series ✓
Grade 12: polynomial-functions dividing-polynomials-and-the-factor-theorem rational-functions logarithms exponential-and-logarithmic-equations radian-measure-and-the-unit-circle graphs-of-sinusoidal-functions compound-angle-formulas solving-trigonometric-equations introduction-to-vectors vector-operations permutations-and-combinations pascals-triangle-and-the-binomial-theorem expected-value-and-probability-distributions the-normal-distribution ✓
Grade 12 の MCV4U Calculus（sort 16〜20、domain「MCV4U: Calculus and Vectors」、standard_code「MCV4U: Rate of Change」など）は `python3 tools/caon_calc.py`（seed は 236000 + 100 × sort。cabc_calc.grab_uk・grab_in で UK A level・IN Class 11–12 の微分の単元を作り、caon_hsm の設定でオンタリオ式に）: rates-of-change-and-limits the-derivative-and-the-power-rule product-quotient-and-chain-rules derivatives-of-exponential-and-trigonometric-functions curve-sketching-and-optimization ✓。topics.php の ca-on に calculus

CA-BC / Math（BC Mathematics Curriculum K–9）— country `ca-bc`（name「British Columbia, Canada」）、subject `math`、grade `grade-N`、Letter。生成スクリプトは `gen_cabc_math_*`。
Ontario と同じカナダ英語・お金・数の書き方。税は GST 5% + PST 7%（HST・13% は使わない）。評価は FSA（Grade 4・7）。
standard_code は「Grade 4: Number」形式、standard_text は BC の Content 原文、standard_url は https://curriculum.gov.bc.ca/curriculum/mathematics/N/core

CA-BC / Math / Grade 4（FSA の学年）
1. multiplication-and-division-facts-to-100 ✓
2. numbers-to-10000 ✓
3. adding-and-subtracting-to-10000 ✓
4. multiplying-and-dividing-by-one-digit-numbers ✓
5. comparing-and-ordering-fractions ✓
6. decimals-to-hundredths ✓
7. adding-and-subtracting-decimals ✓
8. one-step-equations ✓
9. increasing-and-decreasing-patterns ✓
10. 12-and-24-hour-time ✓
11. regular-and-irregular-polygons ✓
12. perimeter ✓
13. line-symmetry ✓
14. bar-graphs-and-pictographs ✓
15. probability-experiments ✓
16. money-and-making-change ✓

CA-BC / Math / Grade 7（FSA の学年）
1. adding-and-subtracting-integers ✓
2. multiplying-and-dividing-integers ✓
3. order-of-operations ✓
4. adding-and-subtracting-decimals ✓
5. multiplying-and-dividing-decimals ✓
6. fractions-decimals-and-percents ✓
7. ratios ✓
8. two-step-equations ✓
9. linear-relations ✓
10. circumference-and-area-of-circles ✓
11. volume-of-prisms-and-cylinders ✓
12. cartesian-coordinates-and-graphing ✓
13. combinations-of-transformations ✓
14. circle-graphs ✓
15. probability-of-two-independent-events ✓
16. financial-percentages ✓

CA-BC / Math / Kindergarten（5〜6歳）— grade `kindergarten`（name「Kindergarten」、sort 0）。10 まで。とても短い文、ほぼ全問に絵。生成スクリプトは `gen_cabc_math_k_*`、共通部品は `tools/bck_common.py`（k_pics・k_common の上にカナダ英語・BC の名前・mcq（10 を超える誤答を落とす）・collect・letters・finish・make）。AU Foundation と BC Grade 1 の問題関数・絵を再利用。standard_code は「Kindergarten: Number」形式
1. numbers-to-10 ✓ 2. ways-to-make-5 ✓ 3. comparing-quantities-to-10 ✓ 4. decomposing-numbers-to-10 ✓ 5. change-in-quantity-to-10 ✓ 6. repeating-patterns ✓
7. equal-and-not-equal ✓ 8. comparing-length-mass-and-capacity ✓ 9. 2d-shapes-and-3d-objects ✓ 10. concrete-graphs ✓ 11. likelihood ✓ 12. canadian-coins ✓

CA-BC / Math / Grade 10–12（Foundations of Mathematics and Pre-calculus 10、Pre-calculus 11、Pre-calculus 12）— grade `foundations-and-pre-calculus-10`（sort 10）・`pre-calculus-11`（11）・`pre-calculus-12`（12）。生成は `python3 tools/cabc_hsm.py [grade|slug …]`（seed は 240000 + 1000 × 学年 + sort）。caon_hsm と同じやり方（xport、METRIC・IREP・fix を共用、B.C. の名前と地名）。core.php の grade_standard()、unit.php の年齢に pre-calculus
10: primary-trigonometric-ratios exponent-laws-and-rational-exponents multiplying-polynomials factoring-polynomials relations-and-functions domain-and-range slope-and-linear-functions systems-of-linear-equations arithmetic-sequences ✓
11: simplifying-radicals absolute-value rational-expressions rational-and-radical-equations quadratic-functions solving-quadratic-equations linear-and-quadratic-inequalities sine-law-and-cosine-law geometric-sequences-and-series ✓
12: transformations-of-functions inverse-functions exponential-functions logarithms exponential-and-logarithmic-equations polynomial-functions the-factor-theorem rational-functions radians-and-the-unit-circle graphs-of-trigonometric-functions trigonometric-identities solving-trigonometric-equations permutations-and-combinations the-binomial-theorem ✓
CA-BC / Math / Foundations of Mathematics 11・12（grade `foundations-of-mathematics-11`（sort 14）・`-12`（sort 15））— cabc_hsm.py の UNITS（n = 31・32、seed は 240000 + 1000 × n + sort、同じ作り方）。FM11 の logical-reasoning は rep で Chicago → Kelowna、32°F → 0°C、scale は 9-inch pizza → 9-cm cookie、FM12 の set theory は ξ → U。topics.php の ca-bc に confidence-intervals → data-and-graphs、set-theory → probability
FM11: logical-reasoning angles-and-parallel-lines angles-in-triangles-and-polygons scale-models-and-similarity quadratic-functions systems-of-inequalities-and-optimization normal-distribution confidence-intervals-and-margin-of-error compound-interest ✓
FM12: compound-interest-growth-and-decay set-theory-and-venn-diagrams probability-and-odds permutations-and-combinations polynomial-functions exponential-functions logarithms sinusoidal-functions conic-sections ✓
CA-BC / Math / Calculus 12（grade `calculus-12`、sort 13）— `python3 tools/cabc_calc.py [slug|番号 …]`（seed は 255000 + 100 × sort、足りないときは +1000）。UK A level の微積分の単元（uk_alevel.unit を横取り）と IN Class 11–12 の微積分の章（in_sr.U の seed を差し替えて import、in_common.write_unit を横取り。log → ln、₹・rupees → $、NCERT の FAQ は落とす）を cabc_hsm.CFG（B.C. の名前・$・-ize）＋ gradient → slope・cosec → csc・factorise → factor・Optimisation → Optimization で書く。standard_code は「Calculus 12: Derivatives」。topics.php の ca-bc で calculus（Calculus）に入れる
limits-and-the-derivative continuity-and-differentiability derivatives-tangents-and-critical-points chain-rule-and-implicit-differentiation product-and-quotient-rules applications-of-derivatives antiderivatives-and-definite-integrals integration-techniques areas-between-curves differential-equations ✓

CA-BC / Math / Grade 1（文はとても短く、絵を多く）
1. numbers-to-20 ✓
2. ways-to-make-10 ✓
3. addition-and-subtraction-to-20 ✓
4. change-in-quantity ✓
5. equal-and-not-equal ✓
6. repeating-patterns ✓
7. measuring-with-non-standard-units ✓
8. 2d-shapes-and-3d-objects ✓
9. concrete-graphs ✓
10. likelihood ✓
11. coins-and-money ✓

CA-BC / Math / Grade 2（文は短く、絵を多く）
1. numbers-to-100 ✓
2. benchmarks-25-50-and-100 ✓
3. addition-and-subtraction-facts-to-20 ✓
4. adding-and-subtracting-to-100 ✓
5. change-in-quantity ✓
6. equality-and-inequality ✓
7. repeating-and-increasing-patterns ✓
8. measuring-length ✓
9. 2d-shapes-and-3d-objects ✓
10. pictographs ✓
11. likelihood ✓
12. coins-to-100-cents ✓

CA-BC / Math / Grade 3
1. numbers-to-1000 ✓
2. fractions ✓
3. adding-and-subtracting-to-1000 ✓
4. multiplication-and-division ✓
5. one-step-equations ✓
6. increasing-and-decreasing-patterns ✓
7. measuring-length-mass-and-capacity ✓
8. time ✓
9. 3d-objects ✓
10. bar-graphs-and-pictographs ✓
11. likelihood-of-simulated-events ✓
12. money-to-100-dollars ✓

CA-BC / Math / Grade 5
1. numbers-to-1000000 ✓
2. decimals-to-thousandths ✓
3. equivalent-fractions ✓
4. benchmarks-and-estimation ✓
5. adding-and-subtracting-whole-numbers ✓
6. multiplication-to-three-digits ✓
7. division-with-remainders ✓
8. adding-and-subtracting-decimals ✓
9. one-step-equations-with-variables ✓
10. pattern-rules ✓
11. area-and-perimeter ✓
12. duration-of-time ✓
13. prisms-and-pyramids ✓
14. single-transformations ✓
15. double-bar-graphs ✓
16. probability-experiments ✓
17. money-and-financial-plans ✓

CA-BC / Math / Grade 6
1. thousandths-to-billions ✓
2. gcf-and-lcm ✓
3. improper-fractions-and-mixed-numbers ✓
4. ratios ✓
5. percents-and-discounts ✓
6. order-of-operations ✓
7. multiplying-and-dividing-decimals ✓
8. one-step-equations ✓
9. patterns-tables-and-graphs ✓
10. perimeter-of-complex-shapes ✓
11. area-of-triangles-parallelograms-and-trapezoids ✓
12. angles ✓
13. volume-and-capacity ✓
14. triangles ✓
15. combinations-of-transformations ✓
16. line-graphs ✓
17. probability ✓
18. budgeting-and-consumer-math ✓

CA-BC / Math / Grade 8
1. squares-cubes-and-roots ✓
2. percents-less-than-1-and-greater-than-100 ✓
3. proportional-reasoning ✓
4. adding-and-subtracting-fractions ✓
5. multiplying-and-dividing-fractions ✓
6. expressions-and-substitution ✓
7. two-step-equations ✓
8. linear-relations ✓
9. surface-area-and-volume ✓
10. pythagorean-theorem ✓
11. views-and-nets ✓
12. central-tendency ✓
13. probability-of-two-independent-events ✓
14. best-buys ✓

CA-BC / Math / Grade 9（Mathematics 9）
1. exponent-laws ✓
2. operations-with-rational-numbers ✓
3. adding-and-subtracting-polynomials ✓
4. multiplying-and-dividing-polynomials ✓
5. linear-equations ✓
6. linear-relations-and-graphs ✓
7. similar-shapes-and-scale-diagrams ✓
8. statistics-in-society ✓
9. budgets-and-transactions ✓

CA-AB / Math（Alberta：K–6 は Alberta Mathematics Kindergarten to Grade 6 Curriculum（2022）、7–9 は Program of Studies（2016）、高校は Mathematics 10C・20-1・30-1・31・20-2・30-2）— country `ca-ab`（name「Alberta, Canada」）、subject `math`、grade `kindergarten`・`grade-1`〜`grade-9`・`mathematics-10c`・`mathematics-20-1`・`mathematics-30-1`・`mathematics-31`・`mathematics-20-2`・`mathematics-30-2`（sort 10〜15）、Letter。
`python3 tools/ab_port.py [grade …] [--check]`：BC の単元（ab_port.GRADES：BC Grade N → Grade N、FPC10 → 10C、PC11 → 20-1（＋FPC10 の arithmetic-sequences）、PC12 → 30-1、Calculus 12 → 31、FM11 → 20-2、FM12 → 30-2。SKIP で 10C の数列・20-2 の不等式と複利・30-2 の複利と円錐曲線・Grade 9 の家計を外す）を移す。問題は BC の "more"（seed をずらした追加問題）を先に使うので、BC のページと同じ問題は約 27%。
直し方：BC の地名 → Alberta の地名（CITY）、Stanley Park → Fish Creek Park、SkyTrain → CTrain、salmon → trout、orca → bison、cedar → spruce、ITEM_FIX で個別の文。PST・フェリー・海・島・2 つの都市の距離・都市の人口の問題は落とす。本文の PST の節は GST_SECTION（Alberta は 5% GST だけ）に替える。BC の課程名（Pre-calculus 11 など）は Alberta の科目名に、FAQ のカリキュラムの話は落とす。
domain は K–6 が Number／Algebra／Geometry／Measurement／Patterns／Time／Statistics／Probability／Financial Literacy、7–9 が Number／Patterns and Relations／Shape and Space／Statistics and Probability、高校は BC と同じ。catalog は `python3 tools/ab_catalog.py`、追加問題は `python3 tools/more_build.py ports --only '^ca-ab/'`（port_units が BC の単元と "more" から作る）。BC の単元を直したら ab_port.py → ab_catalog.py → more_build ports も実行する。core.php の grade_standard・country_tag、unit.php の年齢、ws.js の pageCC（AB）、topics.php（Mathematics 31 は ca-bc の calculus と同じ）、apu2 のトップ（top_data の末尾、build_cc の /ca/）に ca-ab。mq-geo.js と MQ_GEO（リポジトリの外）は ca の AB を使う
Alberta は基礎問題（算数）から。次は Alberta の PAT（Grade 6・9）と Diploma Exams（30-1・30-2）
CA-AB / PAT・Diploma Exams（Alberta の州テストの練習）— subject `pat`（name「PAT」、sort 6、grade grade-6-mathematics・grade-6-english-language-arts・grade-6-science・grade-9-mathematics・grade-9-english-language-arts・grade-9-science）と `diploma-exams`（name「Diploma Exams」、sort 7、grade mathematics-30-1・mathematics-30-2・english-30-1・english-30-2（Part B: Reading）・biology-30・chemistry-30・physics-30・science-30）。1 単元 1000 問。
`python3 tools/ca_ab_exam.py grade-9-science [slug|番号 …] [--dry]`（seed は 3600000 + 1000 × assessment + sort）。ca_eqao のエンジン、単元は `tools/ca_ab_exam_units.py`（AB＝ca-ab の算数の単元＋元の BC の生成スクリプトの変種、S/BC/ON/AU/IN＝理科の単元と生成スクリプト、L＝BC・Ontario の ELA と Texas ELAR の同じ単元、UKE＝UK English（-ise → -ize）、USPC＝US Precalculus）。算数の問題は ab_port.conv_item（Alberta の地名、PST の問題を落とす）、ほかは ab_port.ab_text と ca()（イギリス式の綴り → カナダ式。-wise・-rise・precise などは変えない）。5 けた以上の数は 12 345、ξ → U。catalog は `python3 tools/ca_ab_exam_catalog.py`。ELA の問題は US ELA のバンクから作るので 1 単元に 7 つ前後の元の単元が要る（足りないと SHORT）
Social Studies（PAT grade-6-social-studies・grade-9-social-studies、Diploma social-studies-30-1・30-2）は自前の問題が中心：データは `tools/ab_ss_g6.py`・`ab_ss_g9.py`・`ab_ss_30.py`（dict：T 用語・S 場面・F/X 正誤の文・E 年表（bce=True）・G グループ・Q 資料の文・B 手書き・near で紛らわしいラベルを誤答にしない）、問題の形は `tools/ab_ss.py` の makers（用語・場面・正誤・I/II/III の文・組み合わせ・年代順・仲間はずれ・How many など、誤答は正解と同じくらいの長さ）。
ca_ab_exam_units の SSU(key, 行, USS(US social studies の単元), drop=) で own＝abss_<key>:1200 に US の単元を足す。own の問題は ok_item の US 向けの drop（SS_DROP）を通らない。データを足したら `python3 /tmp/claude-0/ss/yield.py ab_ss_30` のように数える（1 単元で自前 1000 前後）

SG / Maths（MOE 2021 Primary Mathematics Syllabus, Standard）— country `sg`（name「Singapore」）、subject `maths`、grade `primary-N`（表示は「Primary N」/「PN」）、A4。生成スクリプトは `gen_sg_maths_pN_*`。
イギリス英語（colour, metre, maths, cuboid, trapezium, renaming, picture graph, multiplication tables）。単位は ℓ と ml、時刻は「7.30 am」（ドット・ピリオドなし）、24時間制は「1930」。お金は $ と ¢（5¢・10¢・20¢・50¢・$1 硬貨、1¢ は使わない）。GST 9% は P5 のみ。
数は 4 桁はそのまま、5 桁以上はノーブレークスペース区切り（MOE シラバスと同じ）。文章題は bar model（units）を使う。standard_code は「Primary 4: Fractions」形式、standard_url は https://www.moe.gov.sg/primary/curriculum/syllabus

SG / Maths / Primary 6（PSLE の学年。PSLE はここだけタイトルに入れる）
1. dividing-fractions ✓
2. fraction-word-problems ✓
3. percentage ✓
4. ratio ✓
5. ratio-word-problems ✓
6. algebra ✓
7. area-and-circumference-of-circles ✓
8. volume-of-cubes-and-cuboids ✓
9. angles-in-composite-figures ✓
10. average ✓

SG / Maths / Primary 5
1. numbers-to-10-million ✓
2. multiplying-and-dividing-by-10-100-1000 ✓
3. order-of-operations ✓
4. fractions-and-division ✓
5. adding-and-subtracting-mixed-numbers ✓
6. multiplying-fractions ✓
7. decimals-and-measurement ✓
8. percentage ✓
9. discount-gst-and-interest ✓
10. rate ✓
11. area-of-triangles ✓
12. volume-of-cubes-and-cuboids ✓
13. angles ✓
14. triangles ✓
15. parallelograms-rhombuses-and-trapeziums ✓

SG / Maths / Primary 4
1. numbers-to-100000 ✓
2. rounding-and-estimation ✓
3. factors-and-multiples ✓
4. multiplication ✓
5. division ✓
6. mixed-numbers-and-improper-fractions ✓
7. fraction-of-a-set ✓
8. adding-and-subtracting-fractions ✓
9. decimals ✓
10. adding-and-subtracting-decimals ✓
11. multiplying-and-dividing-decimals ✓
12. area-and-perimeter ✓
13. angles ✓
14. rectangles-and-squares ✓
15. line-symmetry ✓
16. nets ✓
17. tables-line-graphs-and-pie-charts ✓

SG / Maths / Primary 3
1. numbers-to-10000 ✓
2. addition-and-subtraction ✓
3. multiplication-tables-6-7-8-and-9 ✓
4. multiplication-and-division ✓
5. equivalent-fractions ✓
6. adding-and-subtracting-fractions ✓
7. money ✓
8. length-mass-and-volume ✓
9. time ✓
10. area-and-perimeter ✓
11. angles ✓
12. perpendicular-and-parallel-lines ✓
13. bar-graphs ✓

SG / Maths / Primary 2（文は短く、絵を多く）
1. numbers-to-1000 ✓
2. odd-and-even-numbers ✓
3. addition-and-subtraction ✓
4. multiplication-tables-2-3-4-5-and-10 ✓
5. multiplication-and-division ✓
6. fractions ✓
7. adding-and-subtracting-fractions ✓
8. money ✓
9. length-mass-and-volume ✓
10. time ✓
11. 2d-shapes-and-patterns ✓
12. 3d-shapes ✓
13. picture-graphs ✓

SG / Maths / Primary 1（とても短い文、ほぼ全問に絵）
1. numbers-to-100 ✓
2. ordinal-numbers ✓
3. number-bonds ✓
4. addition-and-subtraction-within-20 ✓
5. addition-and-subtraction-within-100 ✓
6. multiplication-and-division ✓
7. money ✓
8. length ✓
9. time ✓
10. 2d-shapes ✓
11. picture-graphs ✓

SG / Maths / Secondary 1–4（MOE 2020 O-Level / G3 Mathematics。旧 Express）— grade `secondary-N`（表示は「Secondary N」、sort 7〜10、12〜16歳。Sec 4 が O-Level の学年）。生成スクリプトは `gen_sg_maths_sN_*`、共通部品は `tools/sg_sec.py`（uk_ks3 と同じ API。SG の名前・$・数の書き方、STD_TEXT（シラバス原文）、TITLES、seo_title は make が自動。`adopt(mod, R)` で他国の生成スクリプトの問題関数を SG の名前・$・数の書き方のまま再利用できる）。Sec 3–4 は答えを 3 有効数字・角度は小数第 1 位（O-Level と同じ）。
多くは UK KS3 の生成スクリプトを SG 式に移したもの（£→$、miles→km、VAT→GST 9%、stem-and-leaf diagram）。負の数は「−」。standard_code は「Secondary 1: Ratio and Proportion」形式（N1〜N7・G1〜G5・S1〜S2 の小項目名）、standard_url は MOE 2020 Express/N(A) シラバス PDF

SG / Maths / Secondary 1
1. primes-hcf-and-lcm ✓ 2. integers-and-the-number-line ✓ 3. approximation-and-estimation ✓ 4. ratio ✓ 5. percentage ✓ 6. rate-and-speed ✓
7. algebraic-expressions-and-substitution ✓ 8. simplifying-linear-expressions ✓ 9. number-patterns ✓ 10. linear-equations ✓ 11. linear-graphs-and-gradient ✓
12. angles-triangles-and-quadrilaterals ✓ 13. parallel-lines-and-polygons ✓ 14. perimeter-and-area ✓ 15. volume-and-surface-area-of-prisms-and-cylinders ✓

SG / Maths / Secondary 2
1. expansion-and-factorisation ✓ 2. algebraic-fractions ✓ 3. changing-the-subject-of-a-formula ✓ 4. linear-inequalities ✓ 5. simultaneous-equations ✓
6. quadratic-equations ✓ 7. quadratic-graphs ✓ 8. direct-and-inverse-proportion ✓ 9. map-scales ✓ 10. congruence-and-similarity ✓ 11. pythagoras-theorem ✓
12. trigonometric-ratios ✓ 13. volume-of-cones-and-spheres ✓ 14. mean-median-and-mode ✓ 15. stem-and-leaf-diagrams ✓ 16. frequency-tables-and-grouped-data ✓ 17. probability ✓

SG / Maths / Secondary 3
1. indices ✓ 2. standard-form ✓ 3. quadratic-formula-and-completing-the-square ✓ 4. fractional-equations ✓ 5. quadratic-equation-word-problems ✓
6. simultaneous-linear-inequalities ✓ 7. sketching-quadratic-graphs ✓ 8. power-and-exponential-graphs ✓ 9. coordinate-geometry ✓ 10. congruent-and-similar-triangles ✓
11. area-and-volume-of-similar-figures ✓ 12. sine-and-cosine-rules ✓ 13. bearings-and-angles-of-elevation ✓ 14. arc-length-sector-area-and-radians ✓
15. symmetry-properties-of-circles ✓ 16. angle-properties-of-circles ✓

SG / Maths / Secondary 4（O-Level の学年）
1. sets-and-venn-diagrams ✓ 2. matrices ✓ 3. vectors ✓ 4. vector-geometry ✓ 5. problems-in-three-dimensions ✓
6. cumulative-frequency-and-box-plots ✓ 7. standard-deviation ✓ 8. probability-of-combined-events ✓

SG / Maths / JC 1–2（Singapore-Cambridge GCE A-Level H2 Mathematics 9758）— grade `jc-1`・`jc-2`（name「JC 1」、sort 11・12、unit.php で 17〜19 歳と Junior college）。`python3 tools/sg_jc.py [1|2|slug …]`（seed は 97000 + 100 × JC + sort、名前の置き換えで選択肢が重なったら +1000 でやり直す）。UK A level の単元を uk_alevel.unit で作り、xport.Country で SG の名前・$・数の書き方に。standard_code「H2 Mathematics (9758): 5.3 Integration techniques」、domain は Pure Mathematics／Probability and Statistics。複素数・Maclaurin 級数は自前の `tools/sg_jc_own.py`（c_*（直交形式）・p_*（極形式・指数形式）・m_*（Maclaurin）、UNITS に spec、sg_jc.UNITS の uky は None）: JC 1 の 12. maclaurin-series、JC 2 の 9. complex-numbers・10. complex-numbers-in-polar-form ✓。topics.php の uk/au/sg の calculus に maclaurin
JC 1: functions-and-modulus graphs-and-transformations equations-and-inequalities sequences-and-series binomial-expansion trigonometric-functions-and-formulae vectors-in-3d differentiation differentiation-techniques probability conditional-probability ✓
JC 2: integration integration-techniques partial-fractions parametric-and-differential-equations binomial-distribution-and-hypothesis-testing normal-distribution statistical-sampling-and-data hypothesis-testing-normal-and-correlation ✓

US / Math / Grade 7（Common Core）— 1,000 以上はカンマ付き。負の数は「−」（U+2212）。共通部品は `tools/ws_common.py`
1. adding-and-subtracting-integers ✓
2. multiplying-and-dividing-integers ✓
3. two-step-equations ✓
4. proportional-relationships ✓
5. percent-problems ✓
6. simplifying-expressions ✓
7. circles-area-and-circumference ✓
8. angle-relationships ✓
9. probability ✓
10. two-step-inequalities ✓
11. unit-rates-with-fractions ✓
12. rational-number-word-problems ✓
13. converting-fractions-to-decimals ✓
14. scale-drawings ✓
15. area-surface-area-volume ✓
16. compound-probability ✓
17. random-sampling ✓
18. comparing-data-distributions ✓
19. constructing-triangles-and-cross-sections ✓

US / Math / Grade 8（Common Core）— 1,000 以上はカンマ付き。負の数は「−」。生成スクリプトは `gen_us_math_g8_*`（共通部品は `tools/ws_common.py`）
1. linear-equations ✓
2. systems-of-equations ✓
3. slope ✓
4. functions ✓
5. linear-functions ✓
6. exponent-rules ✓
7. scientific-notation ✓
8. square-and-cube-roots ✓
9. rational-and-irrational-numbers ✓
10. pythagorean-theorem ✓
11. transformations ✓
12. congruence-and-similarity ✓
13. angle-relationships-parallel-lines ✓
14. volume-of-cylinders-cones-spheres ✓
15. scatter-plots ✓
16. two-way-tables ✓
17. distance-on-coordinate-plane ✓

US / Math / Kindergarten（Common Core）— grade `kindergarten`（name「Kindergarten」、sort 0、5〜6歳）。生成スクリプトは `gen_us_math_gk_*`、絵の部品は `tools/k_pics.py`。
20 まで（数えるのは 100 まで）。文はとても短く、5〜6歳が読める英語で。ほぼ全問に絵。standard_code は「K.CC.B.5」形式
1. counting-to-20 ✓
2. counting-to-100 ✓
3. writing-numbers-0-to-20 ✓
4. comparing-numbers ✓
5. addition-within-10 ✓
6. subtraction-within-10 ✓
7. make-10 ✓
8. decompose-numbers-to-10 ✓
9. add-and-subtract-within-5 ✓
10. teen-numbers-tens-and-ones ✓
11. compare-length-and-weight ✓
12. sort-and-count ✓
13. 2d-and-3d-shapes ✓
14. positions ✓
15. build-and-compose-shapes ✓

US / Math / Algebra 1（Common Core 高校）— grade `algebra-1`（name「Algebra 1」、sort 9、14〜15歳）。1,000 以上はカンマ付き。負の数は「−」。生成スクリプトは `gen_us_math_a1_*`、共通部品は `tools/us_hs.py`（au_hs と同じ API。make は CCSS の高校コード「A-REI.B.3」から standard_url を作る。domain は引数で指定）。トピック `quadratics` あり
1. multi-step-equations ✓ 2. literal-equations ✓ 3. multi-step-and-compound-inequalities ✓ 4. absolute-value-equations-and-inequalities ✓ 5. function-notation ✓
6. domain-and-range ✓ 7. forms-of-linear-equations ✓ 8. systems-of-linear-equations ✓ 9. systems-of-linear-inequalities ✓ 10. rational-exponents ✓
11. simplifying-radicals ✓ 12. exponential-growth-and-decay ✓ 13. arithmetic-and-geometric-sequences ✓ 14. polynomial-operations ✓ 15. factoring-polynomials ✓
16. solving-quadratics-by-factoring ✓ 17. quadratic-formula-and-completing-the-square ✓ 18. graphing-quadratic-functions ✓ 19. box-plots-and-standard-deviation ✓ 20. correlation-and-residuals ✓

US / Math / Geometry（Common Core 高校）— grade `geometry`（name「Geometry」、sort 10、15〜16歳）。生成スクリプトは `gen_us_math_ge_*`、共通部品は `tools/us_hs.py`（make に grade="geometry"）と図の部品 `tools/us_geo.py`（Canvas: poly・angle・right・ticks・chevrons・side_label など）。domain は引数で指定。トピック `circles`・`congruence-and-similarity` あり
1. points-lines-and-planes ✓ 2. segment-addition-and-midpoints ✓ 3. distance-and-midpoint-formulas ✓ 4. angle-pairs ✓ 5. conditional-statements-and-proof ✓
6. parallel-lines-and-transversals ✓ 7. slopes-of-parallel-and-perpendicular-lines ✓ 8. rigid-transformations ✓ 9. triangle-angle-theorems ✓ 10. congruent-triangles ✓
11. midsegments-and-triangle-centers ✓ 12. polygons-and-quadrilaterals ✓ 13. dilations-and-similarity ✓ 14. similar-triangles ✓ 15. pythagorean-theorem-and-special-right-triangles ✓
16. right-triangle-trigonometry ✓ 17. law-of-sines-and-cosines ✓ 18. circle-angles-and-arcs ✓ 19. arc-length-and-sector-area ✓ 20. equations-of-circles ✓
21. volume-of-solids ✓ 22. cross-sections-and-solids-of-revolution ✓ 23. conditional-probability ✓

US / Math / Algebra 2（Common Core 高校）— grade `algebra-2`（name「Algebra 2」、sort 11、16〜17歳）。生成スクリプトは `gen_us_math_a2_*`、共通部品は `tools/us_hs.py`（make に grade="algebra-2"）と多項式の部品 `tools/a2_common.py`（poly・pmul・peval・synth・sf・ps・lin）。domain は引数で指定。トピック `trigonometry` あり
1. complex-numbers ✓ 2. polynomial-division-and-remainder-theorem ✓ 3. polynomial-functions-and-zeros ✓ 4. polynomial-identities-and-factoring ✓ 5. rational-expressions ✓
6. rational-and-radical-equations ✓ 7. composition-and-inverse-functions ✓ 8. transformations-of-functions ✓ 9. exponential-functions-and-e ✓ 10. logarithms-and-their-properties ✓
11. exponential-and-logarithmic-equations ✓ 12. sequences-and-series ✓ 13. unit-circle-and-radians ✓ 14. graphs-of-sine-and-cosine ✓ 15. normal-distribution ✓
16. statistical-studies-and-margin-of-error ✓

US / Math / Precalculus（Common Core 高校の (+) 基準）— grade `precalculus`（name「Precalculus」、sort 12、17〜18歳）。生成スクリプトは `gen_us_math_pc_*`、共通部品は `tools/us_hs.py`（make に grade）と `tools/pc_common.py`（pis・trig・vhtml・surd・mat・det_h・vec・curve_svg など）。行列は `<span class='mx m2'>`（ws.css・ws-print.css）。トピック `vectors-and-matrices` あり
1. rational-functions-and-asymptotes ✓ 2. six-trigonometric-functions ✓ 3. inverse-trigonometric-functions ✓ 4. trigonometric-identities ✓ 5. sum-and-difference-formulas ✓
6. solving-trigonometric-equations ✓ 7. complex-numbers-in-polar-form ✓ 8. vectors ✓ 9. vector-operations ✓ 10. matrix-operations ✓
11. determinants-and-inverse-matrices ✓ 12. binomial-theorem ✓ 13. conic-sections ✓ 14. permutations-and-combinations ✓ 15. expected-value ✓
16. polar-coordinates ✓

TW / Math（十二年國教課綱・108課綱）— country `tw`（name「台灣」、lang `zh-TW`）、subject `math`（數學）、grade `grade-N`（國小N年級）、A4。生成スクリプトは `gen_tw_math_gN_*`、共通部品は `tools/tw_common.py`（num・mcq・lesson・make_unit・clock など）。
繁體中文・台灣用語（公分、毫米、公升、毫升、公斤、公克、元、直式、餘數、驗算）。時刻は「上午 9 時 40 分」、時間量は「1 小時 45 分鐘」。4 桁まではそのまま、10,000 以上はカンマ。餘數は「29 ÷ 4 ＝ 7……1」。
standard_code は課綱の學習內容コード（例: N-3-1）、standard_text は課綱の原文。domain は 數與量／空間與形狀／關係／資料與不確定性。body_html は「怎麼想 → 例題 → 常見錯誤」。
UI 文言は core.php の 'zh-TW'。プレビュー画像は Noto Sans TC のサブセットを使うので、**tw の単元を足したら `python3 tools/build_cjk_font.py` を実行してフォントもコミット**する（使う文字だけを入れる）。

TW / Math / Grade 3（國小三年級）
1. numbers-to-10000 ✓ 2. add-subtract-within-10000 ✓ 3. multiply-by-one-digit ✓ 4. division ✓ 5. divide-by-one-digit ✓
6. two-step-word-problems ✓ 7. estimation ✓ 8. fractions ✓ 9. decimals ✓ 10. number-line ✓ 11. millimeters ✓
12. angles ✓ 13. area-square-centimeters ✓ 14. liters-and-milliliters ✓ 15. kilograms-and-grams ✓ 16. time ✓
17. squares-and-rectangles ✓ 18. circles ✓ 19. nets ✓ 20. tables ✓ 21. multiplication-division-relationship ✓ 22. patterns ✓

TW / Math / Grade 4（國小四年級）
1. numbers-to-100-million ✓ 2. multi-digit-multiplication ✓ 3. multi-digit-division ✓ 4. two-step-word-problems ✓ 5. rounding ✓
6. fractions ✓ 7. equivalent-fractions ✓ 8. decimals ✓ 9. number-line ✓ 10. kilometers ✓ 11. angles ✓ 12. rotation ✓
13. area-and-perimeter ✓ 14. volume ✓ 15. time ✓ 16. perpendicular-and-parallel ✓ 17. congruent-figures ✓ 18. triangles ✓
19. quadrilaterals ✓ 20. order-of-operations ✓ 21. calculation-rules ✓ 22. formulas ✓ 23. patterns-odd-and-even ✓ 24. bar-and-line-graphs ✓

TW / Math / Grade 5（國小五年級）
1. place-value ✓ 2. multi-step-word-problems ✓ 3. factors-and-multiples ✓ 4. simplifying-fractions ✓ 5. adding-and-subtracting-fractions ✓
6. multiplying-fractions ✓ 7. fractions-as-division ✓ 8. dividing-fractions ✓ 9. multiplying-decimals ✓ 10. dividing-decimals ✓ 11. percentages ✓
12. rounding-decimals ✓ 13. area-units ✓ 14. metric-tons ✓ 15. volume-and-capacity ✓ 16. time-calculations ✓
17. triangle-and-quadrilateral-properties ✓ 18. area-of-triangles-and-quadrilaterals ✓ 19. sectors ✓ 20. line-symmetry ✓
21. volume-and-surface-area ✓ 22. faces-parallel-and-perpendicular ✓ 23. solids ✓ 24. three-step-problems-and-averages ✓
25. distributive-property ✓ 26. formulas-with-symbols ✓ 27. making-line-graphs ✓

TW / Math / Grade 6（國小六年級）— 圓周率は 3.14
1. prime-factorization ✓ 2. gcf-and-lcm ✓ 3. dividing-fractions ✓ 4. dividing-decimals ✓ 5. word-problems ✓ 6. ratios ✓
7. speed ✓ 8. base-and-compared-quantities ✓ 9. enlargement-and-reduction ✓ 10. map-scales ✓ 11. circumference ✓
12. area-of-circles ✓ 13. volume-of-prisms-and-cylinders ✓ 14. calculation-rules ✓ 15. quantity-relationships ✓
16. classic-word-problems ✓ 17. counting ✓ 18. pie-charts ✓ 19. likelihood ✓

TW / Math / Grade 7（國中七年級）— 負數は「－」（全角）、負數は（－5）とかっこ、式の部品は `tools/tw_g7.py`（sn・par・opv・lin・tidy_sets）
1. positive-and-negative-numbers ✓ 2. number-line-and-absolute-value ✓ 3. adding-and-subtracting-integers ✓
4. multiplying-and-dividing-integers ✓ 5. mixed-operations ✓ 6. laws-of-operations ✓ 7. exponents ✓ 8. scientific-notation ✓
9. primes ✓ 10. standard-factorization ✓ 11. algebraic-expressions ✓ 12. solving-linear-equations ✓ 13. equation-word-problems ✓
14. exponent-laws ✓ 15. systems-of-equations ✓ 16. solving-systems ✓ 17. coordinate-plane ✓ 18. graphs-of-linear-equations ✓
19. ratio-and-proportion ✓ 20. direct-and-inverse-proportion ✓ 21. linear-inequalities ✓ 22. geometry-symbols-and-perpendicular ✓
23. three-views ✓ 24. line-symmetry ✓ 25. statistical-charts ✓ 26. mean-median-mode ✓

TW / Math / Grade 8（國中八年級）— 根式は `tools/tw_g8.py`（poly・pmul・rt・simp・qroots）、線分は `<span class='ov'>AB</span>`
1. multiplication-formulas ✓ 2. polynomials ✓ 3. polynomial-multiplication-and-division ✓ 4. square-roots ✓ 5. operations-with-radicals ✓
6. approximating-square-roots ✓ 7. pythagorean-theorem ✓ 8. distance-formula ✓ 9. factoring ✓ 10. cross-method ✓ 11. quadratic-equations ✓
12. quadratic-formula ✓ 13. cumulative-relative-frequency ✓ 14. arithmetic-sequences ✓ 15. arithmetic-series ✓ 16. geometric-sequences ✓
17. linear-functions ✓ 18. parallel-lines ✓ 19. polygon-angle-sums ✓ 20. congruent-triangles ✓ 21. triangle-properties ✓
22. equilateral-triangle-area ✓ 23. parallelograms ✓ 24. special-quadrilaterals ✓

TW / Math / Grade 9（國中九年級）— 図の部品は `tools/tw_g9.py`（poly_svg・pi・vform・parab）。四分位數は前半・後半の中位數（資料の個數は 4 で割って 1 余る數を避ける）
1. continued-ratios ✓ 2. similar-figures ✓ 3. similar-triangles ✓ 4. proportional-segments ✓ 5. special-right-triangles ✓
6. arc-length-and-sector-area ✓ 7. points-lines-and-circles ✓ 8. inscribed-angles ✓ 9. circumcenter ✓ 10. incenter ✓ 11. centroid ✓
12. quadratic-functions ✓ 13. graphs-of-quadratic-functions ✓ 14. maximum-and-minimum ✓ 15. box-plots ✓ 16. probability ✓
17. lines-and-planes-in-space ✓ 18. surface-area-and-volume ✓ 19. geometric-proofs ✓

TW / Math / Grade 1（國小一年級）— 絵は `tools/tw_pics.py`（k_pics の絵に中國語の aria-label、台灣の硬幣・紙鈔 money_svg）。とても短い文、ほぼ全問に絵
1. numbers-to-100 ✓ 2. addition-meaning ✓ 3. subtraction-meaning ✓ 4. addition-facts-to-18 ✓ 5. subtraction-facts-to-18 ✓
6. add-subtract-within-100 ✓ 7. number-sentences ✓ 8. money ✓ 9. comparing-length ✓ 10. dates-and-time ✓ 11. shapes ✓
12. sorting-and-counting ✓

TW / Math / Grade 2（國小二年級）— 直式・積木・尺・分數の絵は `tools/tw_pics.py`（col・blocks・ruler・frac・array）。短い文、絵を多く
1. numbers-to-1000 ✓ 2. column-addition ✓ 3. column-subtraction ✓ 4. addition-subtraction-word-problems ✓ 5. estimation ✓ 6. money ✓
7. meaning-of-multiplication ✓ 8. multiplication-tables ✓ 9. sharing-and-grouping ✓ 10. two-step-problems ✓ 11. unit-fractions ✓
12. centimeters-and-meters ✓ 13. capacity-weight-and-area ✓ 14. telling-time ✓ 15. years-months-and-days ✓ 16. shapes ✓
17. comparing-and-number-properties ✓ 18. sorting-and-tables ✓

TW / Math / 高中（十二年國教課綱 數學領域，普通型高級中等學校。grade-10〜12 = 高中一〜三年級、sort 10〜12）— `python3 tools/tw_hsm.py [grade-10|slug …]`：中国の高中の単元（cn_hsa・cn_hsb・cn_hsc）を seed + 50000 で作り、cn_common.write_unit を横取りして OpenCC s2twp と TERMS（公分・公斤・函數・變異數・常態分佈・期望值・坐標・內積・向量的長度・圖形…）で台灣の用語にする。簡體字・LEAKS（必修・人教・人民幣…）が残ると止まる。
domain は 108 課綱の主題（數與量／空間與形狀／坐標幾何／代數／函數／資料與不確定性）、standard_code「十二年國教課綱 數學 · 第五學習階段（高中） · 函數」。トピック（topic_defs_tw）に trigonometry・vectors-and-complex-numbers・analytic-geometry・calculus・counting-and-probability を足した。cn_hs* を直したら tw_hsm.py も実行する
高一: quadratic-inequalities lines-and-slope equations-of-circles sequences-and-series data-analysis permutations-and-combinations binomial-theorem probability trigonometric-ratios-and-the-law-of-sines-and-cosines ✓
高二: angles-and-trigonometric-functions trigonometric-identities graphs-of-trigonometric-functions exponents-and-logarithms exponential-and-logarithmic-functions plane-vectors space-vectors lines-and-planes-in-space ellipses hyperbolas parabolas ✓
高三: complex-numbers derivatives applications-of-derivatives random-variables-and-expected-value conditional-probability-and-normal-distribution correlation-and-regression ✓
TW / Math は國小一年級〜高中三年級まで完了
tw のトピック別ページは `topic_defs_tw()`（topics.php、中国語の name・blurb、tw の slug 用の正規表現）。tw の単元を足したらどのトピックに入るか確認する
グラフ・物差しなど印刷で大きく出したい図は `<svg data-pf='lg' ...>` にする

US-TX / Math（Texas Essential Knowledge and Skills, TEKS §111.5 など）— country `us-tx`（name「Texas, USA」、lang en）、subject `math`、grade `grade-N`、Letter。生成スクリプトは `gen_ustx_math_gN_*`、共通部品は `tools/tx_common.py`（Texas の名前・地名、US の綴りと文法の自動修正 us_text、1,000 以上のカンマ自動付与、他国の生成スクリプトの問題関数を使う adopt・run・run_many、Kid・mcq・collect・letters・finish（他国の語の混入を LEAKS で検出）・make、strip_svg（strip diagram）・pv_chart_svg・words）。
US 英語・お金は $ と ¢（ペニーあり、$1・$5・$10・$20 札）。standard_code は TEKS のコード（例: 3.4F、複数は「3.3F, 3.3G」）、standard_text は TEKS 原文、standard_url は TEA の Chapter 111 Subchapter A。STAAR は Grade 3 から。重さは weight（mass と言わない）。多くの単元は US Common Core・Ontario・Australia の問題関数を Texas 向けに再利用（別の seed で別の問題になる）

US-TX / Math / Grade 3（STAAR の最初の学年）
1. place-value-to-100000 ✓ 2. comparing-and-ordering-numbers ✓ 3. rounding-and-estimating ✓ 4. adding-and-subtracting-within-1000 ✓ 5. multiplication-facts ✓
6. division-facts ✓ 7. multiplying-two-digit-by-one-digit ✓ 8. multiplication-and-division-word-problems ✓ 9. missing-factors-and-input-output-tables ✓ 10. odd-and-even-numbers ✓
11. fractions ✓ 12. fractions-on-a-number-line ✓ 13. equivalent-and-comparing-fractions ✓ 14. value-of-coins-and-bills ✓ 15. area ✓ 16. perimeter ✓
17. time-intervals ✓ 18. liquid-volume-and-weight ✓ 19. 2d-and-3d-figures ✓ 20. frequency-tables-dot-plots-and-bar-graphs ✓ 21. personal-financial-literacy ✓

US-TX / Math / Grade 4（STAAR の学年。1,000 以上はカンマ、10億まで）— 生成スクリプトは `gen_ustx_math_g4_*`（多くは US Grade 4 の問題関数を build_sets で再利用。他国の問題関数に People を渡すときはその生成スクリプトの People を使う）
1. place-value-to-billions ✓ 2. comparing-and-rounding-whole-numbers ✓ 3. decimals-tenths-and-hundredths ✓ 4. comparing-decimals-and-number-lines ✓ 5. adding-and-subtracting-whole-numbers-and-decimals ✓ 6. multiplying-by-10-and-100 ✓
7. multiplying-two-digit-numbers ✓ 8. multiplying-by-one-digit-numbers ✓ 9. long-division ✓ 10. estimating-with-rounding-and-compatible-numbers ✓ 11. multiplication-and-division-word-problems ✓ 12. multi-step-problems-and-strip-diagrams ✓
13. input-output-tables-and-number-patterns ✓ 14. decomposing-fractions ✓ 15. equivalent-and-comparing-fractions ✓ 16. adding-and-subtracting-fractions ✓ 17. area-and-perimeter-formulas ✓ 18. lines-angles-and-triangles ✓
19. lines-of-symmetry ✓ 20. measuring-angles ✓ 21. measurement-conversions ✓ 22. measurement-word-problems ✓ 23. frequency-tables-dot-plots-and-stem-and-leaf-plots ✓ 24. personal-financial-literacy ✓

US-TX / Math / Grade 5（STAAR の学年。小数は 1000 分の 1 まで）— 生成スクリプトは `gen_ustx_math_g5_*`（US Grade 5・Grade 4 の問題関数を build_sets で再利用、ほかは自前）。メートル法は mass（STAAR の参考資料と同じ）、ヤード・ポンド法は weight
1. decimal-place-value-to-thousandths ✓ 2. comparing-and-rounding-decimals ✓ 3. estimating ✓ 4. multiplying-three-digit-by-two-digit-numbers ✓ 5. dividing-by-two-digit-divisors ✓ 6. multiplying-decimals ✓
7. dividing-decimals ✓ 8. adding-and-subtracting-fractions ✓ 9. adding-and-subtracting-decimals ✓ 10. multiplying-whole-numbers-and-fractions ✓ 11. dividing-with-unit-fractions ✓ 12. prime-and-composite-numbers ✓
13. multi-step-problems-and-equations ✓ 14. numerical-patterns-and-graphs ✓ 15. order-of-operations ✓ 16. volume-of-rectangular-prisms ✓ 17. perimeter-area-and-volume-problems ✓ 18. classifying-two-dimensional-figures ✓
19. measurement-conversions ✓ 20. coordinate-plane ✓ 21. data-and-scatterplots ✓ 22. personal-financial-literacy ✓

US-TX / Math / Grade 6（STAAR の学年。負の数は「−」）— 生成スクリプトは `gen_ustx_math_g6_*`（US Grade 6・7 の問題関数を build_sets で再利用、ほかは自前）。standard_url は TEA の Chapter 111 Subchapter B（tx_common.make が Grade 6 以上で自動で切り替え）
1. integers-and-rational-numbers ✓ 2. comparing-and-ordering-rational-numbers ✓ 3. adding-and-subtracting-integers ✓ 4. multiplying-and-dividing-integers ✓ 5. dividing-fractions ✓
6. multiplying-and-dividing-decimals ✓ 7. ratios-and-rates ✓ 8. ratio-tables-and-graphs ✓ 9. fractions-decimals-and-percents ✓ 10. percent-problems ✓ 11. converting-units ✓
12. independent-and-dependent-quantities ✓ 13. exponents-and-order-of-operations ✓ 14. expressions-and-equations ✓ 15. equivalent-expressions ✓ 16. triangle-properties ✓
17. area-of-triangles-parallelograms-and-trapezoids ✓ 18. volume-of-rectangular-prisms ✓ 19. one-step-equations ✓ 20. one-step-inequalities ✓ 21. coordinate-plane ✓
22. dot-plots-histograms-and-box-plots ✓ 23. mean-median-range-and-iqr ✓ 24. categorical-data-and-relative-frequency ✓ 25. personal-financial-literacy ✓

US-TX / Math / Grade 7（STAAR の学年）— 生成スクリプトは `gen_ustx_math_g7_*`（US Grade 6〜8 の問題関数を build_sets で再利用。US Grade 7・8 の生成スクリプトはモジュールの R を使うので、新しい seed で R を入れ替える）。他の TX 生成スクリプトを import するときは imports に書く（extra に書くと GRADE が上書きされる）。tx_common.us_text は「an $8」などの冠詞も直す
1. sets-of-rational-numbers ✓ 2. adding-and-subtracting-rational-numbers ✓ 3. multiplying-and-dividing-rational-numbers ✓ 4. rational-number-word-problems ✓ 5. constant-rate-of-change ✓
6. unit-rates-with-fractions ✓ 7. constant-of-proportionality ✓ 8. percent-increase-and-decrease ✓ 9. converting-between-measurement-systems ✓ 10. similar-figures ✓ 11. scale-drawings ✓
12. circumference-and-area-of-circles ✓ 13. area-of-composite-figures ✓ 14. volume-of-prisms-and-pyramids ✓ 15. lateral-and-total-surface-area ✓ 16. linear-relationships ✓
17. two-step-equations ✓ 18. two-step-inequalities ✓ 19. equations-with-angles-and-triangles ✓ 20. probability-and-predictions ✓ 21. sample-spaces-and-compound-events ✓
22. random-samples-and-inferences ✓ 23. comparing-data-with-dot-plots-and-box-plots ✓ 24. sales-tax-income-tax-and-budgets ✓ 25. interest-net-worth-and-incentives ✓

US-TX / Math / Grade 8（STAAR の学年）— 生成スクリプトは `gen_ustx_math_g8_*`（US Grade 7・8 の問題関数を build_sets で再利用。Grade 7 と同じく R を新しい seed に入れ替える）。お金の教育（8.12）は 4 単元
1. sets-of-real-numbers ✓ 2. approximating-irrational-numbers ✓ 3. scientific-notation ✓ 4. ordering-real-numbers ✓ 5. dilations ✓ 6. slope ✓
7. proportional-and-non-proportional-relationships ✓ 8. writing-linear-equations ✓ 9. functions ✓ 10. scatterplots-and-trend-lines ✓ 11. equations-with-variables-on-both-sides ✓
12. systems-of-equations ✓ 13. angle-relationships-and-parallel-lines ✓ 14. transformations ✓ 15. pythagorean-theorem ✓ 16. distance-on-the-coordinate-plane ✓
17. volume-of-cylinders-cones-and-spheres ✓ 18. surface-area-of-prisms-and-cylinders ✓ 19. mean-absolute-deviation ✓ 20. random-samples-and-simulations ✓
21. cost-of-credit-and-loans ✓ 22. saving-and-investing-over-time ✓ 23. payment-methods-and-financial-responsibility ✓ 24. paying-for-college ✓

US-TX / Math / Grade 2（STAAR なし。1,200 まで。文は短く、絵を多く）— 生成スクリプトは `gen_ustx_math_g2_*`（US Grade 2・3、Ontario、AU の問題関数を build_sets で再利用、ほかは自前）。他国の A〜D の絵の問題（`build`・`_abcd`）は生成スクリプトの中で絵を作ってから渡す
1. place-value-to-1200 ✓ 2. comparing-and-ordering-numbers ✓ 3. number-lines ✓ 4. 10-more-10-less-100-more-100-less ✓ 5. addition-and-subtraction-facts-to-20 ✓
6. adding-and-subtracting-two-digit-numbers ✓ 7. adding-and-subtracting-within-1000 ✓ 8. word-problems-and-number-sentences ✓ 9. odd-and-even-numbers ✓ 10. counting-coins ✓
11. equal-groups-multiplication-and-division ✓ 12. halves-fourths-and-eighths ✓ 13. 2d-shapes-and-polygons ✓ 14. 3d-solids ✓ 15. measuring-length ✓ 16. length-word-problems ✓
17. area-with-square-units ✓ 18. telling-time-to-the-minute ✓ 19. pictographs-and-bar-graphs ✓ 20. personal-financial-literacy ✓

US-TX / Math / Grade 1（120 まで。とても短い文、絵を多く）— 生成スクリプトは `gen_ustx_math_g1_*`（US Grade 1・2、AU Year 1、Ontario、TX Grade 2 の問題関数を build_sets で再利用、ほかは自前）。AU の問題関数はオーストラリアの語（kookaburra・c の硬貨など）を keep で落とす
1. numbers-to-120 ✓ 2. comparing-and-ordering-numbers ✓ 3. adding-tens-and-ones ✓ 4. making-10 ✓ 5. addition-and-subtraction-facts-to-20 ✓
6. addition-and-subtraction-strategies ✓ 7. word-problems-within-20 ✓ 8. counting-coins ✓ 9. counting-to-120 ✓ 10. skip-counting-by-2s-5s-and-10s ✓
11. 10-more-and-10-less ✓ 12. equal-sign-and-missing-numbers ✓ 13. adding-three-numbers ✓ 14. 2d-shapes ✓ 15. 3d-solids ✓ 16. halves-and-fourths ✓
17. measuring-length ✓ 18. telling-time-to-the-hour-and-half-hour ✓ 19. tally-marks-and-graphs ✓ 20. personal-financial-literacy ✓

US-TX / Math / Kindergarten（5〜6歳。20 まで、数えるのは 100 まで。とても短い文、ほぼ全問に絵）— grade `kindergarten`（sort 0）。生成スクリプトは `gen_ustx_math_gk_*`（US Kindergarten・AU Foundation・US Grade 2・TX Grade 1 の問題関数を build_sets で再利用、ほかは自前）。自前の問題は pick() で場面を1回ずつ使い、名前だけ違う問題を作らない。tx_common.us_text は ladybird→ladybug、kookaburra→robin も直す
1. counting-to-20 ✓ 2. reading-and-writing-numbers-0-to-20 ✓ 3. subitizing ✓ 4. one-more-and-one-less ✓ 5. comparing-numbers-to-20 ✓ 6. composing-and-decomposing-numbers-to-10 ✓
7. addition-within-10 ✓ 8. subtraction-within-10 ✓ 9. addition-and-subtraction-strategies ✓ 10. counting-to-100-by-ones-and-tens ✓ 11. naming-coins ✓ 12. 2d-shapes ✓
13. 3d-solids ✓ 14. comparing-length-capacity-and-weight ✓ 15. sorting-and-picture-graphs ✓ 16. personal-financial-literacy ✓

US-TX / Math / Algebra I（TEKS §111.39、STAAR Algebra I の科目。高校）— grade `algebra-1`（name「Algebra I」、sort 9）。standard_url は TEA の Chapter 111 Subchapter C（tx_common.make が algebra で自動で切り替え）。生成スクリプトは `gen_ustx_math_a1_*`（US Algebra 1・Algebra 2・Geometry・Grade 8 の問題関数を build_sets で再利用、ほかは自前）。US の固定の文章題（problems()）は半分（10問）だけ使い、残りは別の問題関数で埋める。domain は TEKS の分野名（Linear Functions, Equations, and Inequalities／Quadratic Functions and Equations／Exponential Functions and Equations／Number and Algebraic Methods／Algebraic Reasoning）
1. functions-and-function-notation ✓ 2. domain-and-range ✓ 3. slope-and-rate-of-change ✓ 4. graphing-linear-functions ✓ 5. writing-linear-equations ✓ 6. parallel-and-perpendicular-lines ✓
7. direct-variation ✓ 8. solving-linear-equations ✓ 9. linear-inequalities ✓ 10. systems-of-linear-equations ✓ 11. systems-of-linear-inequalities ✓ 12. correlation-and-lines-of-fit ✓
13. transformations-of-linear-functions ✓ 14. polynomial-operations ✓ 15. dividing-polynomials ✓ 16. factoring ✓ 17. graphing-quadratic-functions ✓ 18. writing-quadratic-functions ✓
19. transformations-of-quadratic-functions ✓ 20. solving-quadratic-equations ✓ 21. exponential-functions ✓ 22. exponents-and-radicals ✓ 23. arithmetic-and-geometric-sequences ✓ 24. literal-equations-and-formulas ✓

US-TX / Math / Geometry（TEKS §111.41。高校）— grade `geometry`（name「Geometry」、sort 10）。standard_url は Subchapter C（tx_common.make は grade- 以外を ch111c にする）。生成スクリプトは `gen_ustx_math_ge_*`（US Geometry・Precalculus・Grade 7、TX Grade 8、AU Year 8 の問題関数を build_sets で再利用、ほかは自前）。domain は TEKS の分野名（Coordinate and Transformational Geometry／Logical Argument and Constructions／Proof and Congruence／Similarity, Proof, and Trigonometry／Two-Dimensional and Three-Dimensional Figures／Circles／Probability）。tx_common.us_text は trapezium→trapezoid も直す
1. points-lines-planes-and-definitions ✓ 2. conditional-statements-and-counterexamples ✓ 3. segments-midpoints-and-partitions ✓ 4. distance-slope-and-midpoint-formulas ✓ 5. equations-of-parallel-and-perpendicular-lines ✓
6. angles-and-parallel-lines ✓ 7. transformations ✓ 8. reflectional-and-rotational-symmetry ✓ 9. triangle-angle-theorems ✓ 10. triangle-inequality-theorem ✓ 11. proving-triangles-congruent ✓
12. midsegments-bisectors-and-medians ✓ 13. quadrilaterals-and-polygon-angles ✓ 14. dilations-and-similar-figures ✓ 15. similar-triangles-and-proportionality ✓ 16. right-triangle-similarity-and-geometric-mean ✓
17. pythagorean-theorem-and-special-right-triangles ✓ 18. trigonometric-ratios ✓ 19. cross-sections-and-solids-of-revolution ✓ 20. dimensional-change ✓ 21. area-of-regular-polygons-and-composite-figures ✓
22. surface-area ✓ 23. volume ✓ 24. circle-angles-chords-tangents-and-secants ✓ 25. arc-length-sector-area-and-radians ✓ 26. equations-of-circles ✓ 27. permutations-and-combinations ✓
28. geometric-probability ✓ 29. independent-and-conditional-probability ✓

US-TX / Math / Algebra II（TEKS §111.40。高校）— grade `algebra-2`（name「Algebra II」、sort 11）。standard_url は Subchapter C。生成スクリプトは `gen_ustx_math_a2_*`（US Algebra 1・Algebra 2・Precalculus の問題関数を build_sets で再利用、ほかは自前）。TX Algebra I で使った US の固定の文章題（problems()）は使わない。親関数の変形は `fam(tr.one_x, "sqrt")` で US Algebra 2 の PARENTS を絞り、1/x・∛x・b^x・log_b x（b は 2・10・e）は自前の `tf(kind)`、f(bx) は自前の `one_bx_maker`。domain は TEKS の分野名（Attributes of Functions and Their Inverses／Systems of Equations and Inequalities／Quadratic and Square Root Functions, Equations, and Inequalities／Exponential and Logarithmic Functions and Equations／Cubic, Cube Root, Absolute Value, and Rational Functions, Equations, and Inequalities／Number and Algebraic Methods／Data）。年（2015 など）は自動でカンマが付くので文章題に書かない
1. parent-functions ✓ 2. inverse-functions ✓ 3. domain-and-range-notation ✓ 4. systems-of-three-equations ✓ 5. linear-quadratic-systems ✓ 6. systems-of-linear-inequalities ✓
7. quadratic-through-three-points ✓ 8. parabolas-focus-and-directrix ✓ 9. completing-the-square-and-vertex-form ✓ 10. quadratic-equations-and-inequalities ✓ 11. square-root-functions-and-equations ✓ 12. exponential-and-logarithmic-functions ✓
13. logarithms ✓ 14. exponential-and-logarithmic-equations ✓ 15. cubic-and-cube-root-functions ✓ 16. absolute-value-functions-equations-and-inequalities ✓ 17. rational-functions ✓ 18. rational-equations-and-inverse-variation ✓
19. complex-numbers ✓ 20. polynomial-operations-and-division ✓ 21. factoring-polynomials ✓ 22. rational-expressions ✓ 23. radicals-and-rational-exponents ✓ 24. data-and-regression ✓

US-TX / Math / Precalculus（TEKS §111.42。高校）— grade `precalculus`（name「Precalculus」、sort 12）。standard_code は「P.2A」形式。生成スクリプトは `gen_ustx_math_pc_*`（US Algebra 2・Precalculus・Geometry の問題関数を build_sets で再利用、ほかは自前）。TX Algebra II・Geometry で使った問題関数は、できるだけ別の問題関数か自前に替える。domain は TEKS の分野名（Functions／Relations and Geometric Reasoning／Number and Measure／Algebraic Reasoning）。不等式の区間表記は自前の `solve_ineq`（pc の生成スクリプト内）
1. composition-of-functions ✓ 2. even-odd-and-inverse-functions ✓ 3. piecewise-and-step-functions ✓ 4. transformations-of-functions ✓ 5. key-features-of-polynomial-functions ✓ 6. end-behavior ✓ 7. asymptotes-of-rational-functions ✓
8. discontinuities ✓ 9. modeling-with-functions ✓ 10. trigonometric-values-of-special-angles ✓ 11. degrees-radians-and-reference-angles ✓ 12. linear-and-angular-velocity ✓ 13. graphs-of-trigonometric-functions ✓ 14. sinusoidal-models ✓
15. inverse-trigonometric-functions ✓ 16. trigonometric-identities ✓ 17. trigonometric-equations ✓ 18. bearings-and-angles-of-elevation ✓ 19. law-of-sines-and-law-of-cosines ✓ 20. vectors ✓ 21. parametric-equations ✓
22. polar-coordinates-and-graphs ✓ 23. conic-sections ✓ 24. ellipses-and-hyperbolas ✓ 25. sequences-series-and-sigma-notation ✓ 26. logarithmic-and-exponential-equations ✓ 27. polynomial-equations-and-inequalities ✓ 28. rational-inequalities ✓

US-TX / STAAR（State of Texas Assessments of Academic Readiness の練習。1 単元 1000 問）— subject `staar`（name「STAAR」、sort 6）、grade は試験：grade-3-math〜grade-8-math、grade-3-reading〜grade-8-reading（Reading Language Arts）、grade-5-science・grade-8-science・grade-8-social-studies と EOC の algebra-i・english-i・english-ii・biology・us-history。
`python3 tools/tx_staar.py grade-5-math [slug|番号 …] [--dry]`（seed は 3700000 + 1000 × assessment + sort）。ca_eqao のエンジンで、US 式の綴りのまま（カナダ式に直さない。LEAK で colour・NGSS・Common Core・AP などを落とす）。単元は `tools/tx_staar_units.py`（reporting category ごとに 2〜4 の TX 単元をまとめる。M＝us-tx の算数＋元の生成スクリプト、L＝us-tx/ela＋tx_ela.py＋ela_run.py の変種、S＝us-tx/science＋元の gen_us_science か tx_own.py、SS＝us/social-studies＋us_ss.py、AP＝us/ap/us-history の単元、OWN(期間) で AP USH の問題関数を own に）。catalog は `python3 tools/tx_staar_catalog.py`。
tx_staar.sandbox は新しい tools のファイルを sandbox に symlink する（cp -rsn）
US / Regents（New York State Regents Examinations の練習。1 単元 1000 問）— country `us`、subject `regents`（name「Regents」、sort 7）、grade は試験：algebra-i・geometry・algebra-ii・life-science-biology・earth-and-space-sciences・chemistry・physics・us-history-and-government・global-history-and-geography-ii・english-language-arts。
`python3 tools/ny_regents.py geometry [slug|番号 …] [--dry]`（seed は 3800000 + 1000 × 試験 + sort）。tx_staar と同じ作り（ca_eqao のエンジン、US 式の綴り）。単元は `tools/ny_regents_units.py`（UM＝us の算数、TM＝us-tx の算数、US＝us の高校理科＋gen_us_science、USG＝us の中学理科、T.S＝us-tx の理科、C＝他国の単元をそのまま、AP＝us/ap の単元、T.SS・T.OWN（AP USH）・OWN_WH（AP World）、T.L＝us-tx/ela）。
算数だけ Texas と Texas の都市（FOREIGN）を落とす（歴史の Texas annexation は残す）。ca_eqao.gen_file に algebra-2（a2）・precalculus（pc）。catalog は `python3 tools/ny_regents_catalog.py`
US / FAST・Florida EOC（Florida の州テストの練習。1 単元 1000 問）— country `us`、subject `fast`（name「FAST」、sort 8、grade grade-3-math〜grade-8-math・grade-3-ela-reading〜grade-10-ela-reading・grade-5-science・grade-8-science）と `florida-eoc`（name「Florida EOC」、sort 9、grade algebra-1・geometry・biology-1・civics・us-history）。
`python3 tools/fl_fast.py grade-5-math [slug|番号 …] [--dry]`（seed は 3900000 + 1000 × assessment + sort）。ny_regents と同じ作り。単元は `tools/fl_fast_units.py`：STAAR（tx_staar_units）と Regents（ny_regents_units）の単元を B.E.S.T. の strand・Florida の reporting category に付け替え、TEKS のコードを消し、お金の教育（TEKS だけ）の単元を外す。読解は us-tx/ela を us/ela＋ela_run の変種に替える。Biology 1 に classification、Civics は自前（us_ap_gov・us_adult_own・us_civics の問題関数を own に）。本文は Texas・TEKS のない最初の元の単元から（fl_fast.texts）。Texas は U.S. History 以外で落とし、£・€ も落とす（G.LEAK の \b£ は効かない）。catalog は `python3 tools/fl_fast_catalog.py`
US / CAASPP（California の州テストの練習。1 単元 1000 問）— country `us`、subject `caaspp`（name「CAASPP」、sort 10）、grade は grade-3〜8・grade-11 の -math と -ela、grade-5-science・grade-8-science・high-school-science（CAST）。`python3 tools/us_caaspp.py grade-5-math [slug|番号 …] [--dry]`（seed は 4000000 + 1000 × assessment + sort）。fl_fast と同じ作り（ok_item・us_fix・balance）。単元は `tools/us_caaspp_units.py`：Grade 3–8 は FAST の算数・読解の単元を Common Core の domain と Smarter Balanced の claim に、Grade 11 は Regents の Algebra II と Geometry の 4 単元・Regents ELA、CAST は STAAR science と Regents の理科 4 科目から 18 単元。LEAK に Florida・B.E.S.T.・New York State。catalog は `python3 tools/us_caaspp_catalog.py`
US / PSSA・Keystone Exams（Pennsylvania の州テストの練習。1 単元 1000 問）— country `us`、subject `pssa`（name「PSSA」、sort 11、grade grade-3〜8 の -ela と -math、grade-4-science・grade-8-science）と `keystone-exams`（name「Keystone Exams」、sort 12、grade algebra-i・biology・literature）。`python3 tools/us_pssa.py grade-5-math [slug|番号 …] [--dry]`（seed は 4100000 + 1000 × assessment + sort）。単元は `tools/us_pssa_units.py`（CAASPP の算数・ELA・理科の単元を PSSA の reporting category に、Grade 4 Science は STAAR Grade 5 の単元、Keystone は Regents Algebra I の 7 単元・STAAR Biology・English I/II と Regents ELA から Fiction/Nonfiction）。catalog は `python3 tools/us_pssa_catalog.py`
US / Georgia Milestones（Georgia の州テストの練習。1 単元 1000 問）— country `us`、subject `georgia-milestones`（name「Georgia Milestones」、sort 13、grade grade-3〜8 の -ela と -math、grade-5-science・grade-8-science（Physical Science）、EOC の algebra-concepts-and-connections・american-literature-and-composition・biology・us-history）。`python3 tools/us_gmas.py grade-5-math [slug|番号 …] [--dry]`（seed は 4200000 + 1000 × assessment + sort）。単元は `tools/us_gmas_units.py`（CAASPP の算数・ELA を Georgia の domain（Numerical Reasoning など）に、Grade 8 Science は CAASPP の物理の単元＋Regents の atomic-structure・electricity-and-circuits、Algebra は Regents Algebra I、American Literature は Regents ELA＋english-ii の revising-and-editing、Biology は STAAR、US History は Regents（civics は除く、HIST）。title が 90 字を超えないよう EOC は SHORT の短い名前）。catalog は `python3 tools/us_gmas_catalog.py`
US / NC EOG・EOC（North Carolina の州テストの練習。1 単元 1000 問）— country `us`、subject `nc-eog-eoc`（name「NC EOG / EOC」、sort 14、grade grade-3〜8 の -reading と -math、grade-5-science・grade-8-science、EOC の nc-math-1・nc-math-3・english-ii・biology）。`python3 tools/us_nc.py grade-5-math [slug|番号 …] [--dry]`（seed は 4300000 + 1000 × assessment + sort）。単元は `tools/us_nc_units.py`（CAASPP の算数・ELA（domain は Reading for Literature／Reading for Informational Text／Language）・理科、NC Math 1・3 は Regents の Algebra I・II、English II は FAST english-ii＋Regents ELA の 3 単元、Biology は STAAR）。catalog は `python3 tools/us_nc_catalog.py`
US / Ohio State Tests（Ohio’s State Tests の練習。1 単元 1000 問）— country `us`、subject `ohio-state-tests`（name「Ohio State Tests」、sort 15、grade grade-3〜8 の -ela と -math、grade-5-science・grade-8-science、EOC の algebra-i・geometry・ela-ii・biology・american-history・american-government）。`python3 tools/us_oh.py grade-5-math [slug|番号 …] [--dry]`（seed は 4400000 + 1000 × assessment + sort）。単元は `tools/us_oh_units.py`（CAASPP の算数・ELA・理科、Algebra I・Geometry は Regents、ELA II は FAST english-ii＋Regents ELA、Biology は STAAR、American History・American Government は FAST の us-history・civics）。catalog は `python3 tools/us_oh_catalog.py`
US / Virginia SOL（Standards of Learning tests の練習。1 単元 1000 問）— country `us`、subject `virginia-sol`（name「Virginia SOL」、sort 16、grade grade-3〜8 の -reading と -math、grade-5-science・grade-8-science、EOC の algebra-i・geometry・algebra-ii・eoc-reading・earth-science・biology・chemistry・virginia-and-us-history・world-history-ii）。`python3 tools/us_va.py grade-5-math [slug|番号 …] [--dry]`（seed は 4500000 + 1000 × assessment + sort）。単元は `tools/us_va_units.py`（CAASPP の算数・ELA・理科を SOL の reporting category に、数学・Earth Science・Chemistry・歴史は Regents、Biology は STAAR）。catalog は `python3 tools/us_va_catalog.py`
US / M-STEP（Michigan Student Test of Educational Progress の練習。1 単元 1000 問）— country `us`、subject `m-step`（name「M-STEP」、sort 17、grade grade-3〜8 の -ela と -math、grade-5・8・11-science、grade-8・11-social-studies）。`python3 tools/us_mi.py grade-5-math [slug|番号 …] [--dry]`（seed は 4600000 + 1000 × assessment + sort）。単元は `tools/us_mi_units.py`（CAASPP の算数・ELA（Reading／Writing／Language）・理科、Grade 11 Science は CAST の 18 単元、Social Studies 8 は Regents の植民地〜南北戦争＋FAST civics の 2 単元、11 は FAST us-history＋civics の 4 単元）。catalog は `python3 tools/us_mi_catalog.py`
US / NJSLA・IAR / ISA・MCAS・TCAP（New Jersey・Illinois・Massachusetts・Tennessee の州テストの練習。1 単元 1000 問）— country `us`、subject `njsla`（name「NJSLA」、sort 18、grade grade-3〜9-ela・grade-3〜8-math・algebra-i・geometry・algebra-ii・grade-5/8/11-science）、`iar-isa`（name「IAR / ISA」、sort 19、grade grade-3〜8 の -ela と -math・grade-5-science・grade-8-science・high-school-science）、`mcas`（name「MCAS」、sort 20、grade grade-3〜8・10 の -ela と -math・grade-5/8-science・biology・introductory-physics）、`tcap`（name「TCAP」、sort 21、grade grade-3〜8 の -ela・-math・-science、grade-6〜8-social-studies、EOC の algebra-i・geometry・algebra-ii・english-i・english-ii・biology・us-history）。
`python3 tools/us_nj.py|us_il.py|us_ma.py|us_tn.py <grade> [slug|番号 …] [--dry]`（seed は 4700000・4800000・4900000・5000000 + 1000 × assessment + sort）。us_mi と同じ作り。単元は `tools/us_nj_units.py`・`us_il_units.py`・`us_ma_units.py`・`us_tn_units.py`（CAASPP の算数・ELA・理科、Regents の Algebra I・Geometry・Algebra II・Physics・ELA、FAST の english-i・ii と us-history、STAAR の biology と grade-8 social studies。MCAS Grade 10 Math は Algebra I＋Geometry の 7 単元。TCAP の理科 3・4・6・7 は tx_staar_units.S で us-tx・us の理科の単元を組み、社会 6・7 は us_ss の単元 3 つずつ＋AP World の単元）。catalog は `python3 tools/us_nj_catalog.py`（il・ma・tn も）
US / ILEARN・AASA / AzSCI・CMAS・SBA / WCAS（Indiana・Arizona・Colorado・Washington の州テストの練習。1 単元 1000 問）— country `us`、subject `ilearn`（name「ILEARN」、sort 22、grade grade-3〜8 の -ela と -math、grade-4-science・grade-6-science、grade-5-social-studies、ECA の biology・us-government）、`aasa-azsci`（name「AASA / AzSCI」、sort 23、grade grade-3〜8 の -ela と -math、grade-5-science・grade-8-science・high-school-science）、`cmas`（name「CMAS」、sort 24、同じ並び）、`sba-wcas`（name「SBA / WCAS」、sort 25、grade grade-3〜8・10 の -ela と -math、grade-5/8-science・high-school-science）。
`python3 tools/us_in.py|us_az.py|us_co.py|us_wa.py <grade> [slug|番号 …] [--dry]`（seed は 5100000・5200000・5300000・5400000 + 1000 × assessment + sort）。us_tn と同じ作り。単元は `tools/us_in_units.py`・`us_az_units.py`・`us_co_units.py`・`us_wa_units.py`（CAASPP の算数・ELA・理科、Indiana の理科 4・6 は TCAP の単元、社会 5 は us_ss grade-5 の 3〜4 単元＋AP USH period 1〜3、U.S. Government は FAST civics、Biology は STAAR。Washington Grade 10 は CAASPP Grade 11 の単元）。Washington は LEAK から Smarter Balanced を外す。catalog は `python3 tools/us_in_catalog.py`（az・co・wa も）
US / MCAP・Missouri MAP・Wisconsin Forward・MCA（Maryland・Missouri・Wisconsin・Minnesota の州テストの練習。1 単元 1000 問）— country `us`、subject `mcap`（name「MCAP」、sort 26、grade grade-3〜8・10 の -ela、grade-3〜8 の -math、algebra-i・geometry・algebra-ii、grade-5/8・high-school-science（MISA）、grade-8-social-studies・government）、`missouri-map`（name「Missouri MAP」、sort 27、grade grade-3〜8 の -ela と -math、grade-5/8-science、EOC の algebra-i・geometry・algebra-ii・english-ii・biology・government）、`wisconsin-forward`（name「Wisconsin Forward」、sort 28、grade grade-3〜8 の -ela と -math、grade-4/8-science、grade-8・10-social-studies）、`mca`（name「MCA」、sort 29、grade grade-3〜8・10 の -reading、grade-3〜8・11 の -math、grade-5/8・high-school-science）。
`python3 tools/us_md.py|us_mo.py|us_wi.py|us_mn.py <grade> [slug|番号 …] [--dry]`（seed は 5500000・5600000・5700000・5800000 + 1000 × assessment + sort）。us_az と同じ作り。単元は `tools/us_md_units.py`・`us_mo_units.py`・`us_wi_units.py`・`us_mn_units.py`（/tmp の mk.py で作った共通の形：CAASPP の算数・ELA・理科、Regents の Algebra I・Geometry・Algebra II、TCAP の grade-4-science・english-ii・biology、FAST civics（government、Wisconsin Grade 10）、STAAR grade 8 social studies）。catalog は `python3 tools/us_md_catalog.py`（mo・wi・mn も）
US / SC READY・ACAP・LEAP 2025・KSA（South Carolina・Alabama・Louisiana・Kentucky の州テストの練習。1 単元 1000 問）— country `us`、subject `sc-ready`（name「SC READY」、sort 30、grade grade-3〜8 の -ela と -math、SCPASS の grade-4/6-science・grade-5/7-social-studies、EOCEP の algebra-1・english-2・biology-1・us-history-and-the-constitution）、`acap`（name「ACAP」、sort 31、grade grade-3〜8 の -ela と -math、grade-4/6/8-science）、`leap`（name「LEAP 2025」、sort 32、grade grade-3〜8 の -ela・-math・-science、grade-6/7-social-studies、algebra-i・geometry・english-i・english-ii・biology・us-history）、`ksa`（name「KSA」、sort 33、grade grade-3〜8・10 の -reading と -math、grade-4/7/11-science、grade-5/8/11-social-studies）。
`python3 tools/us_sc.py|us_al.py|us_la.py|us_ky.py <grade> [slug|番号 …] [--dry]`（seed は 5900000・6000000・6100000・6200000 + 1000 × assessment + sort）。us_mn と同じ作り。単元は `tools/us_sc_units.py`・`us_al_units.py`・`us_la_units.py`・`us_ky_units.py`（/tmp の mk.py で作った形：CAASPP の算数・ELA、TCAP（us_tn_units）の理科 3〜8・社会 6〜8・english-i/ii・biology・us-history、Indiana の grade-5-social-studies、Regents の Algebra I・Geometry、CAASPP の高校理科と Grade 11 の算数・ELA）。catalog は `python3 tools/us_sc_catalog.py`（al・la・ky も）
US / OSTP・OSAS・RISE・ISASP（Oklahoma・Oregon・Utah・Iowa の州テストの練習。1 単元 1000 問）— country `us`、subject `ostp`（name「OSTP」、sort 34、grade grade-3〜8 の -ela と -math、grade-5/8/11-science、us-history）、`osas`（name「OSAS」、sort 35、grade grade-3〜8・11 の -ela と -math、grade-5/8/11-science）、`rise`（name「RISE」、sort 36、grade grade-3〜8 の -ela と -math、grade-4〜8-science）、`isasp`（name「ISASP」、sort 37、grade grade-3〜8・10 の -ela と -math、grade-5/8/10-science）。
`python3 tools/us_ok.py|us_or.py|us_ut.py|us_ia.py <grade> [slug|番号 …] [--dry]`（seed は 6300000・6400000・6500000・6600000 + 1000 × assessment + sort）。us_ky と同じ作り（/tmp の mk.py で units を作る：CAASPP の算数・ELA・理科、Grade 10/11 は CAASPP Grade 11 の単元と CAST、TCAP の理科 4・6・7、TCAP の us-history）。Oregon は LEAK から Smarter Balanced を外す。catalog は `python3 tools/us_ok_catalog.py`（or・ut・ia も）
US / KAP・Nevada SBAC・ATLAS・MAAP（Kansas・Nevada・Arkansas・Mississippi の州テストの練習。1 単元 1000 問）— country `us`、subject `kap`（name「KAP」、sort 38、grade grade-3〜8・10 の -ela と -math、grade-5/8/11-science）、`nevada-sbac`（name「Nevada SBAC」、sort 39、grade grade-3〜8 の -ela と -math、grade-5/8/10-science）、`atlas`（name「ATLAS」、sort 40、grade grade-3〜8・10 の -ela・-math・-science）、`maap`（name「MAAP」、sort 41、grade grade-3〜8 の -ela と -math、grade-5/8-science、EOC の algebra-i・english-ii・biology・us-history）。
`python3 tools/us_ks.py|us_nv.py|us_ar.py|us_ms.py <grade> [slug|番号 …] [--dry]`（seed は 6700000・6800000・6900000・7000000 + 1000 × assessment + sort）。us_ok と同じ作り。Nevada は LEAK から Smarter Balanced を外す。catalog は `python3 tools/us_ks_catalog.py`（nv・ar・ms も）
US / Connecticut SBAC・NSCAS・NM-MSSA・ISAT（Connecticut・Nebraska・New Mexico・Idaho の州テストの練習。1 単元 1000 問）— country `us`、subject `connecticut-sbac`（name「Connecticut SBAC」、sort 42、grade grade-3〜8 の -ela と -math、grade-5/8/11-science（NGSS Science Assessment））、`nscas`（name「NSCAS」、sort 43、grade grade-3〜8 の -ela と -math、grade-5/8-science）、`nm-mssa`（name「NM-MSSA」、sort 44、grade grade-3〜8 の -ela と -math、grade-5/8/11-science（NM-ASR））、`isat`（name「ISAT」、sort 45、grade grade-3〜8・10 の -ela と -math、grade-5/8/11-science）。
`python3 tools/us_ct.py|us_ne.py|us_nm.py|us_id.py <grade> [slug|番号 …] [--dry]`（seed は 7100000・7200000・7300000・7400000 + 1000 × assessment + sort）。us_ks と同じ作り（/tmp の mk.py で units を作る）。Connecticut・Idaho は LEAK から Smarter Balanced を外す。catalog は `python3 tools/us_ct_catalog.py`（ne・nm・id も）
US / DeSSA・Hawaii HSA・WVGSA・NH SAS（Delaware・Hawaii・West Virginia・New Hampshire の州テストの練習。1 単元 1000 問）— country `us`、subject `dessa`（name「DeSSA」、sort 46、grade grade-3〜8 の -ela と -math、grade-5/8/11-science）、`hsa`（name「Hawaii HSA」、sort 47、grade grade-3〜8・11 の -ela と -math、grade-5/8-science、biology（Biology 1 EOC））、`wvgsa`（name「WVGSA」、sort 48、grade grade-3〜8 の -ela と -math、grade-5/8-science）、`nh-sas`（name「NH SAS」、sort 49、grade grade-3〜8 の -ela と -math、grade-5/8/11-science）。
`python3 tools/us_de.py|us_hi.py|us_wv.py|us_nh.py <grade> [slug|番号 …] [--dry]`（seed は 7500000・7600000・7700000・7800000 + 1000 × assessment + sort）。us_ct と同じ作り（/tmp の mk.py で units を作る。Hawaii の grade-11-ela は _hs_ela）。Delaware・Hawaii は LEAK から Smarter Balanced を外す。catalog は `python3 tools/us_de_catalog.py`（hi・wv・nh も）
US / MEA・VTCAP・RICAS・Montana MAST（Maine・Vermont・Rhode Island・Montana の州テストの練習。1 単元 1000 問）— country `us`、subject `mea`（name「MEA」、sort 50、grade grade-3〜8 の -ela と -math、grade-5/8/11-science）、`vtcap`（name「VTCAP」、sort 51、grade grade-3〜9 の -ela と -math、grade-5/8/11-science）、`ricas`（name「RICAS」、sort 52、ELA・Math 3〜8、Science 5/8/11）、`montana-mast`（name「Montana MAST」、sort 53、ELA・Math 3〜8、Science 5/8/11）。
`python3 tools/us_me.py|us_vt.py|us_ri.py|us_mt.py <grade> [slug|番号 …] [--dry]`（seed は 7900000・8000000・8100000・8200000 + 1000 × assessment + sort）。us_wv と同じ作り（/tmp の mk.py で units を作る。Vermont の grade-9 は hs(9)）。catalog は `python3 tools/us_me_catalog.py`（vt・ri・mt も）
US / NDSA・SD-SAA・WY-TOPP・AK STAR・DC CAPE（North Dakota・South Dakota・Wyoming・Alaska・Washington D.C. の州テストの練習。1 単元 1000 問）— country `us`、subject `ndsa`（name「NDSA」、sort 54、grade grade-3〜8・10 の -ela と -math、grade-4/8/10-science）、`sd-saa`（name「SD-SAA」、sort 55、grade grade-3〜8・11 の -ela と -math、grade-5/8/11-science）、`wy-topp`（name「WY-TOPP」、sort 56、grade grade-3〜10 の -ela と -math、grade-4/8/10-science）、`ak-star`（name「AK STAR」、sort 57、grade grade-3〜9 の -ela と -math、grade-5/8/10-science）、`dc-cape`（name「DC CAPE」、sort 58、grade grade-3〜8 の -ela と -math、grade-5/8-science、english-ii・algebra-i・geometry・biology）。
`python3 tools/us_nd.py|us_sd.py|us_wy.py|us_ak.py|us_dc.py <grade> [slug|番号 …] [--dry]`（seed は 8300000・8400000・8500000・8600000・8700000 + 1000 × assessment + sort）。us_mt と同じ作り（/tmp の mk.py で units を作る）。South Dakota は LEAK から Smarter Balanced を外す。catalog は `python3 tools/us_nd_catalog.py`（sd・wy・ak・dc も）。これで 50 州と D.C. の州テストがそろった
州テストの一覧（2026-12-19）：`site/worksheets/inc/us_states.json`（slug・cc・州コード・州名・人口の順位）。/us/ のトップ（build_cc.py の genre "state"、cards.state_tiles）と /worksheets/us/（home_text.php の home_states）は「State tests」にまとめ、人口の多い州から 3 つ（1 行。幅が狭いときは 2 つ）だけ見せて残りは「Show all … state tests」。アイコンは州旗 `site/worksheets/assets/states/{州コード}.svg`（us-state-flags（ISC）の SVG を svgo で小さくしたもの）。Texas STAAR（us-tx）も入る。州テストを足したら us_states.json に足す
US / MAP Growth・i-Ready（NWEA MAP Growth と i-Ready Diagnostic の練習。Math と Reading、Kindergarten〜Grade 8。1 単元 1000 問）— country `us`、subject `map-growth`（name「MAP Growth」、sort 59）・`i-ready`（name「i-Ready」、sort 60）、grade は kindergarten-math〜grade-8-math・kindergarten-reading〜grade-8-reading。
`python3 tools/us_map.py|us_iready.py <grade> [slug|番号 …] [--dry]`（seed は 8800000・8900000 + 1000 × assessment + sort）。us_nd と同じ作り。単元は共通の `tools/us_k8_units.py`（Grade 3〜8 は CAASPP の単元、K〜2 はここで US・Texas・AU Foundation／Year 1–2・Ontario・BC の単元を組む）に、`us_map_units.py`・`us_iready_units.py` が各テストの領域名（DOM）を付ける。i-Ready Reading は文法の領域がないので文法の単元を外す。
ca_eqao.gen_file は kindergarten（us・us-tx は gk、ca-bc は k）と foundation（f）も読む。driver の WORDS で Mum・lollies・ladybird・biscuit を米国式に。catalog は `python3 tools/us_map_catalog.py`・`us_iready_catalog.py`
US / PSAT/NMSQT・ISEE・SSAT・HSPT（大学奨学金と私立校入試の練習。1 単元 1000 問）— country `us`、subject `psat`（name「PSAT/NMSQT」、sort 61、grade math・reading-and-writing）、`isee`（sort 62、grade lower/middle/upper-level-verbal-reasoning・-quantitative-reasoning・-reading-comprehension・-mathematics-achievement）、`ssat`（sort 63、grade elementary/middle/upper-level-quantitative・-verbal・-reading）、`hspt`（sort 64、grade verbal-skills・quantitative-skills・reading・mathematics・language）。
`python3 tools/us_psat.py|us_isee.py|us_ssat.py|us_hspt.py <grade> [slug|番号 …] [--dry]`（ADMIT_TEST を決めて `tools/us_admit.py`（us_map と同じ作り）を動かす。seed は 9000000・9100000・9200000・9300000 + 1000 × section + sort）。単元は `tools/us_admit_units.py`（SAT・ACT・11+ の単元と CAASPP Grade 3–8 の単元を GR(math|ela, 学年, slug…) で level ごとに組む）、自前の問題は `tools/us_admit_own.py`（Quantitative Comparison の 4 つの決まった選択肢 admit_qc・admit_qc_lower、HSPT の verbal logic admit_logic）。catalog は `python3 tools/us_admit_catalog.py`
US-TX / Math は Kindergarten〜Precalculus まで完了。ws_common.num は割り切れない小数で None を返すので、選択肢の文字列に入れるときは `num(x) or num(x, "f")` にする

PH / Math（DepEd MATATAG Curriculum, Mathematics）— country `ph`（name「Philippines」、lang en、hreflang en-ph）、subject `math`、grade `grade-N`、Letter。生成スクリプトは `gen_ph_math_gN_*`、共通部品は `tools/ph_common.py`（tx_common と同じ API。フィリピンの名前・地名、localize で他国の生成スクリプトの名前をフィリピンの名前に置き換え、us_text で US の綴り（round→around、ml→mL、a.m.. の重複も直す）、LEAKS で $・¢・£・inch・miles・Texas などの混入を落とす、peso（₱25、₱1,250、₱45.50）、make）。
US 英語・メートル法だけ・お金は ₱ と centavos（25 centavos 硬貨・₱1 硬貨・₱50〜₱1,000 札）。時刻は「9:30 a.m.」。1,000 以上はカンマ（DepEd の CG は空白区切りだがカンマを使う）。場面はフィリピン（sari-sari store、jeepney、pandesal、Carabao mango、Cebu、Davao）。
standard_code は MATATAG の分野名「Grade 4: Number and Algebra」／「Grade 4: Measurement and Geometry」／「Grade 4: Data and Probability」、standard_text は CG の learning competency の原文、standard_url は Grade 1・4・7 は CG の PDF（ph_common.STD_URLS）。年齢は US と同じ（Grade N = N+5〜N+6 歳、unit.php）。
Grade 4 の分数は CG のとおり分母 10 まで（他国の問題関数は keep の den10・den_q10 で絞る）

PH / Math / Grade 4（MATATAG。Q1〜Q4 の順）
1. angles ✓ 2. triangles-and-quadrilaterals ✓ 3. perimeter ✓ 4. numbers-up-to-1000000 ✓ 5. rounding-and-estimating ✓ 6. adding-and-subtracting-to-1000000 ✓
7. multiplying-whole-numbers ✓ 8. dividing-whole-numbers ✓ 9. multi-step-word-problems-and-money ✓ 10. order-of-operations-mdas ✓ 11. proper-improper-fractions-and-mixed-numbers ✓
12. adding-and-subtracting-similar-fractions ✓ 13. converting-units-of-length-mass-and-capacity ✓ 14. converting-time-and-elapsed-time ✓ 15. comparing-and-ordering-dissimilar-fractions ✓
16. equivalent-fractions-and-simplest-form ✓ 17. factors-and-multiples ✓ 18. adding-and-subtracting-dissimilar-fractions ✓ 19. line-symmetry ✓ 20. reflection-and-glide-reflection ✓
21. decimal-numbers-to-hundredths ✓ 22. comparing-ordering-and-rounding-decimals ✓ 23. patterns ✓ 24. number-sentences-properties-and-equivalent-facts ✓ 25. tables-and-line-graphs ✓

PH / Math / Grade 7（MATATAG。高校の最初の学年）— 生成スクリプトは `gen_ph_math_g7_*`。UK KS3・AU Year 7–8・SG Sec・US Grade 6–8・TX・Ontario・BC の問題関数（one_x・set_x）を再利用。
ph_common.adopt は gbp・aud・sgd などのお金の関数を peso に替える（モジュール独自の money は imports の extra で `mod.money = peso`）。単位換算の単元だけ `ph_common.ALLOW_IMPERIAL = True`（CG が across different systems のため）。
LEAKS にカナダ・オーストラリア・英国・米国の地名と雪のスポーツを入れてある。新しく混ざったら LEAKS に足す。VAT は 12%。「standard form」は「decimal form」に直す
1. classifying-and-drawing-polygons ✓ 2. angle-pairs ✓ 3. interior-and-exterior-angles-of-polygons ✓ 4. percentage-increase-and-decrease ✓ 5. discount-commission-vat-and-simple-interest ✓
6. budgets-and-financial-plans ✓ 7. rates-and-speed ✓ 8. fractions-decimals-and-percentages ✓ 9. ordering-rational-numbers-on-a-number-line ✓ 10. operations-on-rational-numbers ✓
11. square-roots-and-cube-roots ✓ 12. irrational-numbers-on-the-number-line ✓ 13. sets-subsets-union-and-intersection ✓ 14. subsets-of-real-numbers ✓ 15. converting-units-of-measure ✓
16. volume-of-cylinders ✓ 17. volume-of-pyramids ✓ 18. data-collection-and-sampling ✓ 19. frequency-distribution-tables ✓ 20. statistical-graphs ✓
21. integers-and-absolute-value ✓ 22. adding-and-subtracting-integers ✓ 23. multiplying-and-dividing-integers ✓ 24. order-of-operations-gemdas ✓
25. algebraic-expressions ✓ 26. properties-of-equality-and-solving-equations ✓ 27. formulas-and-solving-for-a-variable ✓ 28. scientific-notation ✓ 29. probability-experiments-and-outcomes ✓

PH / Math / Grade 1（MATATAG。100 まで、計算は 20 まで・100 までは繰り上がり／繰り下がりなし。とても短い文、ほぼ全問に絵）— 生成スクリプトは `gen_ph_math_g1_*`。US Grade 1・AU Year 1／Foundation・UK Year 1・SG Primary 1・Ontario・BC・TX Grade 1・AU Year 2（turns・time）の問題関数を再利用。
120 までの問題関数は keep の le100 で絞る。足し算の単元は add20（引き算の話を落とす）。お金は自前の money_svg（₱1・₱5・₱10・₱20 硬貨、₱20・₱50・₱100 札、centavo なし）。
ph_common.run_many は A〜D の絵の問題（"build"）を組み立ててから使う。pence（5p）・puck も LEAKS
1. 2d-shapes ✓ 2. composing-and-decomposing-shapes ✓ 3. counting-to-100 ✓ 4. reading-and-writing-numbers-to-100 ✓ 5. comparing-and-ordering-numbers-to-20 ✓ 6. ordinal-numbers ✓
7. composing-and-decomposing-numbers-to-10 ✓ 8. addition-within-20 ✓ 9. addition-word-problems-within-20 ✓ 10. measuring-length-with-non-standard-units ✓ 11. ordering-numbers-to-100 ✓
12. skip-counting-by-2s-5s-and-10s ✓ 13. tens-and-ones ✓ 14. adding-within-100-without-regrouping ✓ 15. pictographs ✓ 16. subtraction-within-20 ✓
17. missing-numbers-and-equivalent-expressions ✓ 18. subtracting-within-100-without-regrouping ✓ 19. repeating-patterns ✓ 20. halves-and-quarters ✓
21. philippine-money ✓ 22. half-turns-and-quarter-turns ✓ 23. telling-time ✓ 24. days-of-the-week-and-months-of-the-year ✓

PH の次: MATATAG の CG が出ている学年（1・4・7）は完了。Grades 2・3・5・6・8 は CG が公開されたら（DepEd の MATATAG ページを確認）。catalog.json に学年を足す

ZA / Maths（CAPS Mathematics。Intermediate Phase は Grade 4–6）— country `za`（name「South Africa」、lang en、hreflang en-za）、subject `maths`、grade `grade-N`、A4。生成スクリプトは `gen_za_maths_gN_*`、共通部品は `tools/za_common.py`（ph_common と同じ API。南アの名前・地名、localize、gb_text でイギリス式の綴り（colour・metre・trapezium・anti-clockwise・maths・learners・tuck shop・spaza shop・biscuits・sweets）、LEAKS で $・₱・£・inch・Texas・フィリピンや英国の地名などを落とす、rand（R25、R1 250、R45,50）・cents（50c）、make）。
数の書き方は南ア式: 1 000 以上は空白区切り（4 536、10 000。ノーブレークスペース）、小数はコンマ（2,5・R12,50）。za_numbers が SVG の文字も含めて自動で直す（小数が並ぶときは「1,5; 2,5」）。容量は mℓ と ℓ。時刻は 24 時間制「14:30」も使う。
standard_code は CAPS の topic「Grade 4: 1.1 Whole numbers」形式、standard_text は CAPS の concepts and skills の要約、standard_url は CAPS IP Mathematics Gr 4-6 の PDF。domain は CAPS の 5 分野（Numbers, Operations and Relationships／Patterns, Functions and Algebra／Space and Shape (Geometry)／Measurement／Data Handling）。年齢は US と同じ（unit.php）。topic_gb() に za を入れた
Grade 4 の分数は CAPS のとおり halves〜eighths（keep の den8。同値分数は den12）。数は 10 000 まで（le10000）

ZA / Maths / Grade 4（CAPS）
1. whole-numbers-to-10000 ✓ 2. rounding-off-to-10-100-and-1000 ✓ 3. addition-and-subtraction ✓ 4. calculation-techniques ✓ 5. multiplication-tables-to-10-x-10 ✓ 6. multiplication ✓
7. division ✓ 8. multiples-and-factors ✓ 9. properties-of-operations ✓ 10. common-fractions ✓ 11. money-rate-and-ratio-problems ✓ 12. numeric-patterns ✓ 13. geometric-patterns ✓
14. number-sentences ✓ 15. 2d-shapes-and-angles ✓ 16. 3d-objects ✓ 17. symmetry ✓ 18. composite-shapes-and-tessellations ✓ 19. viewing-objects ✓ 20. position-and-movement ✓
21. length ✓ 22. mass ✓ 23. capacity-and-volume ✓ 24. time ✓ 25. temperature ✓ 26. perimeter-area-and-volume ✓ 27. collecting-and-organising-data ✓
28. pictographs-bar-graphs-and-pie-charts ✓ 29. probability ✓

ZA / Maths / Grade 5（CAPS。数は 6 桁まで、小数なし（お金の R45,50 だけ）、分数は twelfths まで、温度は正の数だけ）— 生成スクリプトは `gen_za_maths_g5_*`。G4 の生成スクリプトの問題関数（換算・お金・温度など）も再利用。za_common.gb_text は ZA_PLACES で AU の動物・米国の鳥・Sydney・fall も南ア向けに直す
1. whole-numbers-to-6-digits ✓ 2. rounding-off-to-5-10-100-and-1000 ✓ 3. addition-and-subtraction ✓ 4. calculation-techniques ✓ 5. multiplication ✓ 6. division ✓ 7. multiples-and-factors ✓ 8. properties-of-operations ✓ 9. common-fractions ✓ 10. adding-and-subtracting-fractions ✓ 11. money-rate-and-ratio-problems ✓ 12. numeric-patterns ✓ 13. geometric-patterns ✓ 14. number-sentences ✓ 15. 2d-shapes ✓ 16. angles ✓ 17. 3d-objects ✓ 18. symmetry ✓ 19. transformations ✓ 20. viewing-objects ✓ 21. position-and-movement ✓ 22. length ✓ 23. mass ✓ 24. capacity-and-volume ✓ 25. time ✓ 26. temperature ✓ 27. perimeter-area-and-volume ✓ 28. collecting-and-organising-data ✓ 29. pictographs-bar-graphs-and-pie-charts ✓ 30. probability ✓

ZA / Maths / Grade 6（CAPS。数は 9 桁まで、小数は 3 桁まで（コンマ）、負の数なし、分数は twelfths まで＋100分の1）— 生成スクリプトは `gen_za_maths_g6_*`。時刻表は自前（Gautrain・MyCiTi・Metrorail・Durban bus）。za_ok は SVG の文字と aria-label も LEAKS で調べる（AU・カナダの地名や動物、maple）。gb_text は Year N→Grade N、Pupil・Student→Learner、Fall→Autumn も直す
1. whole-numbers-to-9-digits ✓ 2. rounding-off ✓ 3. addition-and-subtraction ✓ 4. calculation-techniques ✓ 5. multiplication ✓ 6. division ✓ 7. multiples-factors-and-prime-numbers ✓ 8. properties-and-order-of-operations ✓ 9. common-fractions ✓ 10. adding-and-subtracting-fractions ✓ 11. fractions-of-whole-numbers ✓ 12. decimal-fractions ✓ 13. adding-and-subtracting-decimals ✓ 14. multiplying-and-dividing-decimals ✓ 15. percentages ✓ 16. money-rate-and-ratio-problems ✓ 17. numeric-patterns ✓ 18. geometric-patterns ✓ 19. number-sentences ✓ 20. 2d-shapes ✓ 21. angles ✓ 22. 3d-objects ✓ 23. symmetry ✓ 24. transformations-enlargements-and-reductions ✓ 25. position-and-movement ✓ 26. length ✓ 27. mass ✓ 28. capacity-and-volume ✓ 29. time ✓ 30. temperature ✓ 31. perimeter-area-and-volume ✓ 32. collecting-and-organising-data ✓ 33. pictographs-bar-graphs-and-pie-charts ✓ 34. probability ✓

ZA / Maths / Grade 7（CAPS Senior Phase。負の数は「−」、円・π・指数表記は Grade 8 以降なので出さない（keep の ok7））— 生成スクリプトは `gen_za_maths_g7_*`。UK Year 7・AU Year 7 の one_x を collect で多く再利用。standard_url は CAPS SP Mathematics Gr 7-9 の PDF（STD_URL_SP）。
Senior Phase は `za_common.GBP_TO_RAND = True`（UK・AU の問題関数の £・$ を R に、pence を cents に）。za_ok は GST・HST と 15% 以外の VAT を落とす。gb_text は mom→mother。財務（利益・割引・VAT 15%・予算・単利）は自前
1. whole-numbers ✓ 2. multiples-factors-and-prime-factorisation ✓ 3. calculating-with-whole-numbers ✓ 4. ratio-and-rate ✓ 5. financial-maths ✓ 6. exponents ✓ 7. integers ✓ 8. common-fractions ✓ 9. multiplying-fractions ✓ 10. percentages ✓ 11. decimal-fractions ✓ 12. calculating-with-decimals ✓ 13. numeric-and-geometric-patterns ✓ 14. functions-and-relationships ✓ 15. algebraic-expressions ✓ 16. algebraic-equations ✓ 17. graphs ✓ 18. geometry-of-straight-lines ✓ 19. triangles-and-quadrilaterals ✓ 20. 3d-objects ✓ 21. transformation-geometry ✓ 22. area-and-perimeter ✓ 23. surface-area-and-volume ✓ 24. collecting-and-summarising-data ✓ 25. bar-graphs-histograms-and-pie-charts ✓ 26. probability ✓

ZA / Maths / Grade 8（CAPS Senior Phase。円・π・指数表記・ピタゴラスあり。三角比・二次方程式はなし（keep の ok8））— 生成スクリプトは `gen_za_maths_g8_*`。UK Year 7–9・AU Year 7–8・SG Sec 1 の one_x を再利用。財務（割賦・複利・為替）は自前（為替は「Suppose 1 euro = R20」の形で dollar を使わない）。
za_common: gb_text は standard form→scientific notation、za_ok は「= None」の壊れた解説を落とす、collect は ValueError なども飛ばす
1. whole-numbers ✓ 2. financial-maths ✓ 3. integers ✓ 4. exponents ✓ 5. scientific-notation ✓ 6. common-fractions ✓ 7. decimal-fractions ✓ 8. numeric-and-geometric-patterns ✓ 9. functions-and-relationships ✓ 10. algebraic-expressions ✓ 11. algebraic-equations ✓ 12. graphs ✓ 13. geometry-of-straight-lines ✓ 14. triangles-congruence-and-similarity ✓ 15. quadrilaterals-and-polygons ✓ 16. transformation-geometry ✓ 17. 3d-objects ✓ 18. area-and-perimeter ✓ 19. surface-area-and-volume ✓ 20. theorem-of-pythagoras ✓ 21. collecting-and-summarising-data ✓ 22. histograms-pie-charts-and-line-graphs ✓ 23. probability ✓

ZA / Maths / Grade 9（CAPS Senior Phase。負の指数・因数分解（共通因数・平方の差・三項式）・因数分解で解く方程式・指数方程式・円柱あり。三角比・連立方程式・円錐・球はなし（keep の ok9））— 生成スクリプトは `gen_za_maths_g9_*`。SG Sec 1–3・UK Year 8–9・AU Year 8 の one_x を再利用。手数料・家賃は自前、複利・割賦・為替は G8 の問題関数
1. real-numbers ✓ 2. financial-maths ✓ 3. exponents ✓ 4. scientific-notation ✓ 5. numeric-and-geometric-patterns ✓ 6. functions-and-relationships ✓ 7. algebraic-expressions ✓ 8. factorisation ✓ 9. algebraic-equations ✓ 10. linear-graphs ✓ 11. geometry-of-straight-lines ✓ 12. similar-and-congruent-triangles ✓ 13. quadrilaterals-and-polygons ✓ 14. transformation-geometry ✓ 15. 3d-objects-views-and-nets ✓ 16. area-and-perimeter ✓ 17. surface-area-and-volume ✓ 18. theorem-of-pythagoras ✓ 19. collecting-and-summarising-data ✓ 20. scatter-plots-histograms-and-pie-charts ✓ 21. probability ✓

ZA / Maths / Grade 10（CAPS FET Phase。standard_url は CAPS FET Mathematics Gr 10-12 の PDF（STD_URL_FET）。三角比は 0°〜360°、三角方程式は 0°〜90°。複素数・対数・弧度法・正弦／余弦定理・独立事象・有理指数はなし（keep の ok10））— 生成スクリプトは `gen_za_maths_g10_*`。US Algebra 1・Geometry、UK Year 8–9、SG Sec 1–4、AU Year 7–8 の one_x を再利用。特別角・三角方程式・三角関数のグラフ・y = ax² + q・y = a/x + q・y = abˣ + q・逆数比・P(x; y)・単利・インフレ・排反／余事象は自前。
domain は「Algebra and Number Patterns／Functions／Trigonometry／Euclidean and Analytical Geometry／Finance and Growth／Measurement／Statistics and Probability」。
za_common.gb_text（GBP_TO_RAND のとき）は座標 (3, 4)→(3; 4)、m∠→∠、slope→gradient、penny→cent も直す
1. number-system-and-surds ✓ 2. products-and-factorisation ✓ 3. algebraic-fractions ✓ 4. exponents-and-exponential-equations ✓ 5. number-patterns ✓ 6. linear-and-literal-equations ✓ 7. quadratic-equations ✓ 8. simultaneous-equations ✓ 9. linear-inequalities ✓ 10. trigonometric-ratios ✓ 11. special-angles-equations-and-2d-problems ✓ 12. trigonometric-functions ✓ 13. linear-and-quadratic-functions ✓ 14. hyperbolic-and-exponential-functions ✓ 15. euclidean-geometry ✓ 16. analytical-geometry ✓ 17. finance-and-growth ✓ 18. statistics ✓ 19. measurement ✓ 20. probability ✓

ZA / Maths / Grade 11（CAPS FET Phase。対数・弧度法・sec/csc/cot・複合角／2倍角・微分はなし（kp(ok11) で他国の問題関数を絞る））— 生成スクリプトは `gen_za_maths_g11_*`。US Algebra 1・Geometry、SG Sec 3–4、UK Year 8–9、TX Algebra II の one_x を kp() で再利用。判別式・二次不等式・二次数列・接線・傾斜角・y = a(x + p)² + q・y = a/(x + p) + q・y = ab^(x + p) + q・k と p の三角関数グラフ・還元公式・恒等式・一般解・減価償却・実効金利は自前（fk(fun, kind) は種類ごとに 1 つの uniq を共有して、セットをまたいで同じ問題を出さない）。
za_common.gb_text は Law of Sines→Sine rule、perpendicular slopes→perpendicular gradients も直す
1. exponents-and-surds ✓ 2. completing-the-square-and-quadratic-formula ✓ 3. nature-of-roots ✓ 4. quadratic-inequalities ✓ 5. simultaneous-linear-and-quadratic-equations ✓ 6. quadratic-number-patterns ✓ 7. analytical-geometry ✓ 8. quadratic-functions ✓ 9. hyperbolic-and-exponential-functions ✓ 10. trigonometric-functions ✓ 11. reduction-formulae-and-identities ✓ 12. trigonometric-equations ✓ 13. sine-cosine-and-area-rules ✓ 14. euclidean-geometry-circle-theorems ✓ 15. finance-growth-and-decay ✓ 16. probability ✓ 17. statistics ✓

ZA / Maths / Grade 12（CAPS FET Phase、NSC（matric）の学年。弧度法・sec/csc/cot・tan の複合角・nCr・ln/e・積分はなし（kp(ok12)）。kp() は関数ごとに 1 つの uniq を共有し、localize・gb_text 後の文で重複を判定する）— 生成スクリプトは `gen_za_maths_g12_*`。US Algebra 2・Precalculus・Geometry・Algebra 1、SG Sec 4 の one_x を kp() で再利用。年金（将来価値・現在価値・返済額・回数・減債基金）、微分（極限・定義・公式・接線・三次関数・最適化・速度）、数列の和・Σ・無限和、逆関数、対数、円の接線、比例定理、回帰、数え上げは自前。
南アの小数は小数点以下 3 桁がちょうど 3 桁だと za_numbers が千の位の区切りと見なす（0,075 → 0 075）ので、利率は「7,5% ÷ 12」、和は分数で書く。トピック `calculus`（Differential Calculus）を足した
1. arithmetic-and-geometric-sequences-and-series ✓ 2. sigma-notation-and-sum-to-infinity ✓ 3. inverse-functions ✓ 4. logarithms ✓ 5. future-value-annuities-and-sinking-funds ✓ 6. present-value-annuities-and-loans ✓ 7. factor-theorem-and-cubic-polynomials ✓ 8. limits-and-first-principles ✓ 9. rules-of-differentiation ✓ 10. equations-of-tangents ✓ 11. cubic-functions ✓ 12. optimisation-and-rates-of-change ✓ 13. compound-and-double-angles ✓ 14. problems-in-three-dimensions ✓ 15. analytical-geometry-circles ✓ 16. euclidean-geometry-proportionality-and-similarity ✓ 17. regression-and-correlation ✓ 18. counting-principle-and-probability ✓

ZA / Maths / Grade 1–3（CAPS Foundation Phase。standard_url は CAPS FP Mathematics Gr 1-3 の PDF（STD_URL_FP）。G1 は 20 まで（数えるのは 100 まで）、G2 は 99 まで（数えるのは 200 まで）、G3 は 999 まで。とても短い文、絵を多く）— 生成スクリプトは `gen_za_maths_g1_*`・`g2_*`・`g3_*`。
数・計算・文章題・かけ算わり算は自前（num_k・calc_k・story_k・group_k を F(fun, kind, 範囲) で使う。k_pics の絵）、お金は自前（mk(kind, 上限の cents)、10c〜R5 の硬貨と R10〜R200 の札の絵）。図形・位置・時刻・測定・データ・分数・パターンは UK Year 1–3・AU Year 1–3・Ontario Grade 1–3・US Grade 1 のセット関数を run で再利用（le(n) で数の上限、nomoney でお金の問題を落とす）。
za_common: adopt は大文字で始まる地名のリストだけを南アの地名に替える（tree・house などはそのまま）、za_ok は名前や語を置き換えたあとで選択肢が重なる問題を落とす、conkers→marbles、loonies・snowbank などを LEAKS に
ZA / Maths / Grade 1
1. counting-to-100 ✓ 2. numbers-to-20 ✓ 3. tens-and-ones ✓ 4. number-bonds-to-10 ✓ 5. addition-and-subtraction-to-20 ✓ 6. problem-solving-to-20 ✓ 7. grouping-and-sharing ✓ 8. halves-and-quarters ✓ 9. money ✓ 10. patterns ✓ 11. 2d-shapes-and-3d-objects ✓ 12. position-and-direction ✓ 13. time ✓ 14. length-mass-and-capacity ✓ 15. data-handling ✓
ZA / Maths / Grade 2
1. numbers-to-200 ✓ 2. place-value ✓ 3. odd-and-even-numbers ✓ 4. addition-and-subtraction-facts-to-20 ✓ 5. adding-and-subtracting-to-99 ✓ 6. problem-solving-to-99 ✓ 7. multiplication-by-2-5-and-10 ✓ 8. sharing-and-grouping ✓ 9. fractions ✓ 10. money ✓ 11. patterns ✓ 12. 2d-shapes-3d-objects-and-symmetry ✓ 13. position-and-direction ✓ 14. time ✓ 15. length-mass-and-capacity ✓ 16. data-handling ✓
ZA / Maths / Grade 3
1. numbers-to-1000 ✓ 2. place-value ✓ 3. adding-and-subtracting-to-999 ✓ 4. mental-mathematics ✓ 5. problem-solving-to-999 ✓ 6. times-tables-2-3-4-5-and-10 ✓ 7. multiplication-and-division ✓ 8. fractions ✓ 9. money ✓ 10. patterns ✓ 11. 2d-shapes-and-3d-objects ✓ 12. symmetry ✓ 13. position-and-maps ✓ 14. time ✓ 15. length ✓ 16. mass-and-capacity ✓ 17. perimeter-and-area ✓ 18. data-handling ✓

ZA / Maths / Grade R（Reception Year、5〜6歳）— grade `grade-r`（name「Grade R」、sort 0）。standard_url は CAPS Gr R の PDF（STD_URL_R）。10 まで、とても短い文、ほぼ全問に絵。お金（認識だけ）・かけ算わり算はなし。生成スクリプトは `gen_za_maths_gr_*`。US Kindergarten・AU Foundation・SG Primary 1（ordinal）・UK Year 1・US Grade 1 の問題関数を再利用、数・文章題・分ける問題は自前（FC で 10 を超える誤答を近い数に替え、÷ を使わない）。le は「1 cats」のような文法の誤り・kaya などの混入も落とす。図形は circle・triangle・square・rectangle・ball・box だけを答えにする（basic）。unit.php で educationalLevel を Grade R / Reception Year に
1. counting-to-10 ✓ 2. number-symbols-and-names-to-10 ✓ 3. comparing-and-ordering-to-10 ✓ 4. ordinal-numbers-to-tenth ✓ 5. adding-and-taking-away-to-10 ✓ 6. story-sums-to-10 ✓ 7. sharing-and-halves ✓ 8. patterns ✓ 9. 2d-shapes-and-3d-objects ✓ 10. position-and-direction ✓ 11. time ✓ 12. length-mass-and-capacity ✓ 13. sorting-and-data ✓

ZA / Maths は Grade R〜12 まで完了

DE / Mathe（KMK-Bildungsstandards Mathematik Primarbereich, Fassung 2022。学年への配分は各州の Lehrplan の一般的な内容）— country `de`（name「Deutschland」、lang `de`、hreflang de-de）、subject `mathe`（Mathe）、grade `klasse-N`（Klasse N、N+5〜N+6 歳）、A4。生成スクリプトは `gen_de_mathe_kN_*`、共通部品は `tools/de_common.py`（num・dez・eur（3,50 €・45 ct）・Kids（名前と er/sie）・mcq・mix・lesson・example・make_unit・schriftlich（Karopapier の筆算）・zahlenstrahl・dienes・stellenwerttafel・saeulen・strichliste・geld_svg・solid_svg・clock）。
ドイツ語、du で話しかける短い文。記号は 3 · 4（Malpunkt）、12 : 3、17 : 5 = 3 Rest 2。小数はコンマ（2,50 €）、5 桁以上はノーブレークスペース区切り。時刻は「8:15 Uhr」、時間量は「1 h 25 min」。「halb vier」= 3:30 Uhr。
domain は Leitidee（Zahl und Operation／Raum und Form／Muster, Strukturen und funktionaler Zusammenhang／Größen und Messen／Daten und Zufall）、standard_code は「Leitidee Zahl und Operation」、standard_text は要約、standard_url は KMK の Primarbereich Mathe PDF。body_html は「So geht's → Beispiel → Typische Fehler」。
q・c・e の中の < > は &lt; &gt;（faq・standard_text・key は生の < >）。数・名詞の単数（1 Kästchen はよいが 1 Stücke は不可）に注意。
サイトの UI 文言は core.php の 'de'（T と js_text。js の桁区切りは sep = '.'）、学年＋教科の語順は gs()（「Mathe Klasse 3」）、英語の小文字化は lc()。トピックは topics.php の `topic_defs_de()`（ドイツ語の slug 用）。topic.php・topics.php に $de の文言がある

DE / Mathe / Klasse 3
1. zahlen-bis-1000 ✓ 2. zahlen-vergleichen-und-ordnen ✓ 3. runden-und-ueberschlagen ✓ 4. plus-und-minus-bis-1000 ✓ 5. schriftliche-addition ✓ 6. schriftliche-subtraktion ✓ 7. einmaleins ✓
8. multiplizieren-und-dividieren ✓ 9. dividieren-mit-rest ✓ 10. sachaufgaben ✓ 11. geld ✓ 12. laengen ✓ 13. gewichte ✓ 14. uhrzeit-und-zeitspannen ✓
15. koerper-und-figuren ✓ 16. achsensymmetrie ✓ 17. zahlenfolgen-und-muster ✓ 18. diagramme-und-tabellen ✓ 19. wahrscheinlichkeit ✓
DE / Mathe / Klasse 4（Zahlen bis 1 000 000）— 生成スクリプトは `gen_de_mathe_k4_*`（make_unit に grade="klasse-4"）。数詞は de_common.wort、6 桁の位取り表は stellentafel。
長さ・重さ・容量のコンマ表記（3,250 kg）の共通問題は `tools/de_k4_groessen.py`（komma・zwei・lesen・kleiner・groesser・rechnen）。Würfelnetz の折りたたみは K3 の roll・is_net を使う
1. zahlen-bis-1-million ✓ 2. runden-und-ueberschlagen ✓ 3. schriftlich-addieren-und-subtrahieren ✓ 4. schriftliche-multiplikation ✓ 5. schriftliche-division ✓ 6. rechengesetze-und-klammern ✓
7. brueche-im-alltag ✓ 8. sachaufgaben ✓ 9. laengen-mit-komma ✓ 10. gewichte-und-tonnen ✓ 11. rauminhalte ✓ 12. rechnen-mit-geld ✓ 13. zeit-und-kalender ✓ 14. massstab ✓
15. umfang-und-flaecheninhalt ✓ 16. parallel-senkrecht-und-vierecke ✓ 17. wuerfel-und-quader ✓ 18. daten-und-diagramme ✓ 19. kombinatorik-und-wahrscheinlichkeit ✓
DE / Mathe / Klasse 2（Zahlen bis 100。短い文、絵を多く）— 生成スクリプトは `gen_de_mathe_k2_*`（make_unit に grade="klasse-2"）。絵の部品は `tools/de_k2.py`（k_pics の絵にドイツ語の aria-label：hunderterfeld・punktfeld・gruppen・reihe・zahlenstrahl100、DING で物の名前）。
Flächen und Körper・Symmetrie・Diagramme は Klasse 3 の生成スクリプトの問題関数を、モジュールの R を新しい seed に入れ替えて再利用（Diagramme は 100 を超える数を le100 で落とす）
1. zahlen-bis-100 ✓ 2. zahlen-vergleichen-und-ordnen ✓ 3. plus-und-minus-bis-20 ✓ 4. plus-bis-100 ✓ 5. minus-bis-100 ✓ 6. ergaenzen-bis-100 ✓
7. multiplizieren-verstehen ✓ 8. einmaleins-mit-2-5-und-10 ✓ 9. kleines-einmaleins ✓ 10. geteilt-aufteilen-und-verteilen ✓ 11. sachaufgaben ✓ 12. geld ✓
13. laengen ✓ 14. uhrzeit ✓ 15. flaechen-und-koerper ✓ 16. spiegeln-und-symmetrie ✓ 17. zahlenmauern-und-muster ✓ 18. strichlisten-und-diagramme ✓
DE / Mathe / Klasse 1（Zahlen bis 20。とても短い文、ほぼ全問に絵）— 生成スクリプトは `gen_de_mathe_k1_*`（make_unit に grade="klasse-1"）。絵は k_pics（tenframe・dice・bond・box・two_groups・crossed_row・hop_line・pencils・towers・table_scene・box_scene・shelf など）を de_k2.de() でドイツ語の aria-label にして使う。
Formen・Formenmuster は Klasse 2 の生成スクリプトの問題関数を R を入れ替えて再利用。topic の正規表現に verdoppeln（plus-und-minus）・lage-und（geometrie）を足した
1. zahlen-bis-10 ✓ 2. zahlen-bis-20 ✓ 3. zahlen-vergleichen ✓ 4. zerlegen-und-ergaenzen ✓ 5. plus-bis-10 ✓ 6. minus-bis-10 ✓
7. plus-und-minus-bis-20 ✓ 8. plus-und-minus-ueber-die-10 ✓ 9. verdoppeln-und-halbieren ✓ 10. rechengeschichten-und-sachaufgaben ✓ 11. geld ✓
12. laengen-vergleichen-und-messen ✓ 13. uhrzeit-und-tagesablauf ✓ 14. formen-und-koerper ✓ 15. lage-und-richtung ✓ 16. muster-und-zahlenfolgen ✓ 17. strichlisten-und-tabellen ✓
DE / Mathe / Klasse 5（Sekundarstufe I。KMK-Bildungsstandards ESA/MSA 2022、de_common.STD_URL_SEK。make_unit は grade が klasse-5〜10 なら自動で Sek I の URL）— 生成スクリプトは `gen_de_mathe_k5_*`（make_unit に grade="klasse-5"）。
Leitidee に「F」Funktionaler Zusammenhang を足した。負の数を選択肢に入れるときは mcq(…, neg=True)。K3・K4 の問題関数（achsensymmetrie・umfang_und_flaecheninhalt・wuerfel_und_quader・daten_und_diagramme・brueche）を R を入れ替えて再利用。
zahlenstrahl は長いラベルに合わせて左右の余白を広げる。トピック: negative-zahlen・potenzen→zahlen、teiler・primzahl→mal-und-geteilt、strecken・koordinaten・winkel→geometrie、volumen→groessen
1. natuerliche-zahlen-und-stellenwerte ✓ 2. runden-und-schaetzen ✓ 3. negative-zahlen ✓ 4. addieren-und-subtrahieren ✓ 5. multiplizieren-und-dividieren ✓ 6. terme-und-rechengesetze ✓
7. potenzen-und-quadratzahlen ✓ 8. teiler-vielfache-und-primzahlen ✓ 9. brueche-und-anteile ✓ 10. laengen-massen-und-zeit ✓ 11. sachaufgaben-und-kombinatorik ✓ 12. strecken-geraden-und-strahlen ✓
13. koordinatensystem ✓ 14. winkel ✓ 15. achsen-und-punktsymmetrie ✓ 16. flaecheninhalt-und-umfang ✓ 17. volumen-und-oberflaeche-von-quadern ✓ 18. haeufigkeiten-und-diagramme ✓ 19. muster-terme-und-variablen ✓
DE / Mathe / Klasse 6（Sek I）— 生成スクリプトは `gen_de_mathe_k6_*`（make_unit に grade="klasse-6"）、共通部品は `tools/de_k6.py`（bh＝Fraction を HTML の分数に（gemischt=True で帯分数）、dz＝Fraction を正確な小数（コンマ）に、割り切れないときは ValueError、mcq＝誤答が足りないとき None を返して作り直し）。
お金は「%d,%02d €」で表示し、四捨五入は int(x * 100 + 1/2)（round() は偶数丸めになるので使わない）。循環小数は `<span class='ov'>3</span>`。トピック brueche-und-dezimalzahlen（Brüche, Dezimalzahlen und Prozente）を足した。zuordnung・gleichung→muster、kreis・dreieck→geometrie、negative→zahlen
1. brueche-erweitern-und-kuerzen ✓ 2. brueche-vergleichen-und-ordnen ✓ 3. gemischte-zahlen ✓ 4. brueche-addieren-und-subtrahieren ✓ 5. brueche-multiplizieren ✓ 6. brueche-dividieren ✓
7. dezimalzahlen-und-stellenwerte ✓ 8. brueche-und-dezimalzahlen ✓ 9. dezimalzahlen-addieren-und-subtrahieren ✓ 10. dezimalzahlen-multiplizieren-und-dividieren ✓ 11. prozente ✓ 12. rechnen-mit-negativen-zahlen ✓
13. zuordnungen-und-dreisatz ✓ 14. terme-und-gleichungen ✓ 15. kreise-und-kreisdiagramme ✓ 16. dreiecke-und-vierecke ✓ 17. flaecheninhalt-von-parallelogramm-und-dreieck ✓ 18. daten-und-wahrscheinlichkeit ✓
19. sachaufgaben-mit-bruechen-und-dezimalzahlen ✓
DE / Mathe / Klasse 7（Sek I）— 生成スクリプトは `gen_de_mathe_k7_*`（make_unit に grade="klasse-7"）、共通部品は `tools/de_k7.py`（de_k6 の上に mcq（neg=True）・rd（四捨五入）・eur（12,50 €、負は −）・pz（%）・zk）。
負の数は「−」、かっこ付きで（−3）。図はすべて `lg=True`（印刷で大きく。横長の viewBox にすると読みやすい）。トピック: rational→zahlen、zins→brueche-und-dezimalzahlen、terme→muster、prism→geometrie、boxplot→daten-und-zufall
1. rationale-zahlen ✓ 2. rechnen-mit-rationalen-zahlen ✓ 3. prozentrechnung ✓ 4. prozentuale-veraenderung ✓ 5. zinsrechnung ✓ 6. proportionale-und-antiproportionale-zuordnungen ✓
7. terme-umformen ✓ 8. lineare-gleichungen ✓ 9. gleichungen-in-sachaufgaben ✓ 10. winkel-an-geradenkreuzungen ✓ 11. winkelsummen-in-dreiecken-und-vielecken ✓ 12. dreiecke-konstruieren ✓
13. besondere-linien-im-dreieck ✓ 14. flaecheninhalt-von-vierecken ✓ 15. prismen ✓ 16. boxplots-und-kennwerte ✓ 17. wahrscheinlichkeit ✓
DE / Mathe / Klasse 8（Sek I）— 生成スクリプトは `gen_de_mathe_k8_*`（make_unit に grade="klasse-8"）、共通部品は `tools/de_k8.py`（de_k7 の上に expr（項の並び → 2x² − 3x + 5）・gl（y = mx + b）・par（負の数をかっこに）・kosy（座標平面の SVG。目盛りは偶数だけ大きく、lg））。
π は Taschenrechner の値で「auf eine Nachkommastelle」（末尾の 0 も表示）。Definitionsmenge は「D = ℚ ∖ {2}」。連立方程式は「I: …<br>II: …<br>」。トピック lineare-funktionen-und-gleichungssysteme を足した。wurzel→zahlen、ausmultipl・binomisch→muster（mal-und-geteilt の out に ausmultipl）、kongruenz・thales・zylinder→geometrie
1. potenzen-und-zehnerpotenzen ✓ 2. quadratwurzeln-und-reelle-zahlen ✓ 3. ausmultiplizieren-und-ausklammern ✓ 4. binomische-formeln ✓ 5. lineare-funktionen ✓ 6. geradengleichungen-aufstellen ✓
7. lineare-gleichungssysteme-grafisch-loesen ✓ 8. lineare-gleichungssysteme-rechnerisch-loesen ✓ 9. gleichungssysteme-in-sachaufgaben ✓ 10. kongruenzsaetze ✓ 11. satz-des-thales ✓
12. kreisumfang-und-kreisflaeche ✓ 13. zylinder ✓ 14. mehrstufige-zufallsexperimente ✓ 15. bruchterme-und-bruchgleichungen ✓
DE / Mathe / Klasse 9（Sek I）— 生成スクリプトは `gen_de_mathe_k9_*`（make_unit に grade="klasse-9"）、共通部品は `tools/de_k9.py`（de_k8 の上に zahl・zr（四捨五入した小数、末尾の 0 も表示）・qf（ax² + bx + c）・sform（y = a(x − d)² + e、かっこ内はノーブレークスペース）・parabel（放物線の SVG）・rdreieck（直角三角形の SVG、直角は C））。
長さ・お金の答えは分数でなく小数（割り切れないときは zr で丸める）。解の集合は「L = {−5; 3}」。トピック quadratische-funktionen-und-gleichungen を足した（lineare-funktionen-… の out に quadratisch）。potenz・wurzel→zahlen、pythagoras・aehnlich・strahlen・trigonometr・pyramide・kegel・kugel→geometrie、vierfelder→daten-und-zufall
1. potenzgesetze ✓ 2. rechnen-mit-wurzeln ✓ 3. quadratische-funktionen ✓ 4. scheitelpunktform-und-normalform ✓ 5. quadratische-gleichungen ✓ 6. quadratische-gleichungen-in-sachaufgaben ✓
7. satz-des-pythagoras ✓ 8. pythagoras-in-figuren-und-koerpern ✓ 9. aehnlichkeit-und-zentrische-streckung ✓ 10. strahlensaetze ✓ 11. trigonometrie ✓ 12. pyramide-und-kegel ✓ 13. kugel ✓ 14. vierfeldertafeln ✓
DE / Mathe / Klasse 10（Sek I の最後の学年）— 生成スクリプトは `gen_de_mathe_k10_*`（make_unit に grade="klasse-10"）、共通部品は `tools/de_k10.py`（de_k9 の上に pi_txt（π の倍数 → 「3π/2」）・kurve（任意の関数のグラフ。fs=[(f, 色, 名前)]、xr・yr=(lo, hi, 目盛り)、xlab で目盛りの文字を変える（π 単位）、lg））。
Bogenmaß は 180° = π。三角関数の値は「½√3」の形。電卓の答えは小数第 1〜2 位まで（「≈」）。トピック exponential-potenz-und-winkelfunktionen（Exponential-, Potenz- und Winkelfunktionen）を足した（lineare-funktionen-… の out に exponential|potenzfunktion|polynom|sinus、zahlen の out に potenzfunktion）。logarithm→zahlen、bogenmass・einheitskreis・sinussatz→geometrie、erwartungswert→daten-und-zufall
1. exponentialfunktionen ✓ 2. exponentielles-wachstum-und-zerfall ✓ 3. logarithmus ✓ 4. potenzfunktionen ✓ 5. polynomfunktionen ✓ 6. bogenmass-und-kreisausschnitt ✓
7. trigonometrie-am-einheitskreis ✓ 8. sinus-und-kosinusfunktion ✓ 9. sinussatz-und-kosinussatz ✓ 10. erwartungswert ✓
DE / Mathe / Klasse 11–13（gymnasiale Oberstufe：11 = Einführungsphase、12 = Q1、13 = Q2。KMK-Bildungsstandards Mathematik für die Allgemeine Hochschulreife 2012、de_ober.STD_URL_AHR、domain は Leitidee（Algorithmus und Zahl／Messen／Raum und Form／Funktionaler Zusammenhang／Daten und Zufall））— `python3 tools/de_ober.py [klasse-11|slug …]`（seed は 113000 + 1000 × (Klasse − 11) + sort）。
Schweiz Gymnasium の自前の単元（ch_gym_a・b・c の spec）を作り、スイス式をドイツ式に直す（SZ で ss → ß、WORDS で Gipfeli → Brötchen・Velo → Fahrrad・Franken → Euro・Lotto 6 aus 49、C.chf → D.eur、Noten 1–6 のセットは Punkte 0–15 に）。ch_common を import すると de_common が書き換わるので、import の前後で de_common を戻す。最後に ss を含む語の一覧を出すので、ß にすべき語があれば SZ に足す。
トピックは topic_defs_de_gym()（topic_defs_de と topic_defs_ch で共通：differenzial-und-integralrechnung・vektorgeometrie）。ch_gym_* を直したら de_ober.py も実行する
Klasse 11: gleichungssysteme-mit-drei-unbekannten arithmetische-und-geometrische-folgen reihen-und-grenzwerte gebrochenrationale-funktionen-und-asymptoten ableitung-und-tangente ableitungsregeln ✓
Klasse 12: kurvendiskussion extremwertaufgaben stammfunktionen bestimmtes-integral-und-flaechen vektoren skalarprodukt-und-winkel ✓
Klasse 13: geraden-und-ebenen-im-raum kombinatorik bedingte-wahrscheinlichkeit binomialverteilung statistische-kennzahlen ✓
DE / Mathe は Klasse 1〜13 まで完了。次は GDP 順で次の国（日本は国内向けで別サイト。インドは下）

IN / Maths（CBSE 2025-26 / NCERT 教科書の章立て）— country `in`（name「India」、lang en、hreflang en-in）、subject `maths`、grade `class-N`（name「Class N」、N+5〜N+6 歳、unit.php）、A4。生成スクリプトは `gen_in_maths_cN_*`、共通部品は `tools/in_common.py`（sg_sec と同じ API。インドの数の書き方 1,23,456（lakh）・₹（inr）・インドの名前と地名、fv、adopt（他国の生成スクリプトの名前・お金・数をインド式に）、ok（LEAKS で $・GST・Singapore・miles など他国の語を落とす。4 桁以上の小数の選択肢も落とす）、collect は名前と代名詞を除いた問題文で重複を判定、make（CBSE の Unit と NCERT の章番号。q の先頭の図は qfig に入れて後ろへ、図は data-pf='lg'、ハイフンのマイナスを − に））。
1 単元 = NCERT の 1 章（章の名前を slug に）。standard_code は「Class 10, Chapter 4: Quadratic Equations」、domain は CBSE の Unit 名（Number Systems／Algebra／Coordinate Geometry／Geometry／Trigonometry／Mensuration／Statistics and Probability）、standard_text は CBSE シラバスの要約、standard_url は cbseacademic の Maths_Sec_2025-26.pdf。
イギリス式の綴り（colour, metre, factorisation, zeroes, maths）。π は 22/7（半径は 7 の倍数）、segment は π = 3.14・√3 = 1.73。三角比の値は 1/√2・√3/2 の形、高さと距離は 20√3 m の形。topic_gb() に in を入れた。topics.php の topic_defs() に $country === 'in' の調整（real-numbers→factors・exponents、progression→algebra、triangles→congruence-and-similarity、trigonometry・areas-related・surface-areas を shapes から外す）
SG Sec 2–3・US Geometry・AU Year 8 の問題関数を adopt で再利用（連立方程式、因数分解、二次方程式の文章題、相似、接線）

IN / Maths / Class 10（CBSE の board exam の学年）
1. real-numbers ✓ 2. polynomials ✓ 3. pair-of-linear-equations-in-two-variables ✓ 4. quadratic-equations ✓ 5. arithmetic-progressions ✓ 6. triangles ✓ 7. coordinate-geometry ✓
8. introduction-to-trigonometry ✓ 9. some-applications-of-trigonometry ✓ 10. circles ✓ 11. areas-related-to-circles ✓ 12. surface-areas-and-volumes ✓ 13. statistics ✓ 14. probability ✓

IN / Maths / Class 9（CBSE。NCERT の 12 章）— 生成スクリプトは `gen_in_maths_c9_*`。AU Year 8・US Algebra 1・Geometry・SG Sec 1・3 の問題関数を再利用（in_common.gb で米国式の綴り・m∠・CPCTC・HL→RHS などを直す）。
P を点の関数に使うモジュール（gen_sg_maths_s3_angle_properties_of_circles）は adopt しない。Statistics の CBSE Unit は「St」（UNITS）。LEAKS の "None" は「= None」などだけ（"None" という正しい答えを残す）。
度数折れ線の問題は 0 から始まる階級を使わない（仮の階級の階級値が負になるため）。topics.php の in の調整に number-systems→exponents-and-roots、heron→area-and-perimeter、euclid→angles を足した
1. number-systems ✓ 2. polynomials ✓ 3. coordinate-geometry ✓ 4. linear-equations-in-two-variables ✓ 5. introduction-to-euclids-geometry ✓ 6. lines-and-angles ✓
7. triangles ✓ 8. quadrilaterals ✓ 9. circles ✓ 10. herons-formula ✓ 11. surface-areas-and-volumes ✓ 12. statistics ✓

IN / Maths / Class 9 は 2026-27 から CBSE の新シラバスと NCERT Ganita Manjari：章番号・sort・standard_code・seo_title・standard_url は in_common.C9 と class9()（make が level 9 で自動。CBSE Unit IV の三角形・直線と角・ユークリッドは章番号を書かない）。新しい 8 単元は `python3 tools/gen_in_maths_c9_new.py [slug …]`：introduction-to-linear-polynomials exploring-algebraic-identities area-and-perimeter introduction-to-probability sequences-and-progressions propositions-and-their-converses understanding-data the-world-of-algorithms ✓
IN / Maths の生成スクリプトを動かし直したら、`python3 tools/in_maths_own.py`（他国の動物・食べ物・スポーツ・地名・名前をインドのものに。"more" も）→ `python3 tools/apply_distractors.py` を実行する

IN / Maths / Class 6–8（NCERT Ganita Prakash。1 単元 = 1 章。Class 7・8 は Part 1・2 に分かれ、章番号はパートごとに 1 から）— 生成スクリプトは `gen_in_maths_c6_*`・`c7_*`・`c8_*`。
in_common.unit(level, part, chapter, slug, sort, strand, …, spec, R) で作る（part=0 は Class 6、spec は [(セット名, [(maker, 数)])] × 5）。standard_code は「Class 8, Ganita Prakash Part 2, Chapter 1: …」、standard_url は STD_URL_MID（NCERT textbook）、domain は strand N/A/G/M/D（Number／Algebra／Geometry／Mensuration／Data Handling）。sort は Part 1 → Part 2 の通し番号。
unit() は全 maker を mid_ok で包む（MID_LEAKS で surf・backyard・sweets など他国の語を落とす、正解と同じ値の未約分の誤答（5/40 と 1/8）を落とす、a octagon → an octagon）。£ を書く UK の maker は in_common.rs()（£→₹、p→paise）。
UK KS3・AU Year 7–8・SG Sec 1–2・US Geometry、IN Class 9 の statistics（one_bar・one_hist・K）・triangles（ind）、Class 8 number play（one_crypt）、Class 6 prime time（one_common・one_prob）を再利用。topics.php の in の調整に Ganita Prakash の章名（$gp）を足した
Class 6: 1. patterns-in-mathematics ✓ 2. lines-and-angles ✓ 3. number-play ✓ 4. data-handling-and-presentation ✓ 5. prime-time ✓ 6. perimeter-and-area ✓ 7. fractions ✓ 8. playing-with-constructions ✓ 9. symmetry ✓ 10. the-other-side-of-zero ✓
Class 7 Part 1: 1. large-numbers-around-us ✓ 2. arithmetic-expressions ✓ 3. a-peek-beyond-the-point ✓ 4. expressions-using-letter-numbers ✓ 5. parallel-and-intersecting-lines ✓ 6. number-play ✓ 7. a-tale-of-three-intersecting-lines ✓ 8. working-with-fractions ✓
Class 7 Part 2: 1. geometric-twins ✓ 2. operations-with-integers ✓ 3. finding-common-ground ✓ 4. another-peek-beyond-the-point ✓ 5. connecting-the-dots ✓ 6. constructions-and-tilings ✓ 7. finding-the-unknown ✓
Class 8 Part 1: 1. a-square-and-a-cube ✓ 2. power-play ✓ 3. a-story-of-numbers ✓ 4. quadrilaterals ✓ 5. number-play ✓ 6. we-distribute-yet-things-multiply ✓ 7. proportional-reasoning-1 ✓
Class 8 Part 2: 1. fractions-in-disguise ✓ 2. the-baudhayana-pythagoras-theorem ✓ 3. proportional-reasoning-2 ✓ 4. exploring-some-geometric-themes ✓ 5. tales-by-dots-and-lines ✓ 6. algebra-play ✓ 7. area ✓

IN / Maths / Class 1–5（NCERT Joyful Mathematics（Class 1–2）・Maths Mela（Class 3–5）。1 単元 = 1 章）— 生成スクリプトは `gen_in_maths_c1_*`〜`c5_*`、共通部品は `tools/in_prim.py`（ph_common をインド向けにしたもの：インドの名前・地名、us_text（GB_WORDS）でイギリス式の綴り・$/£→₹・cuboid・L と mL・mixed number・Terry Fox Run などの言い換え、in_ok は LEAKS を SVG の文字・aria-label にも使う、collect・run_many・build_sets・finish）とお金の絵 `tools/in_money.py`（1〜20 ルピー硬貨、10〜500 ルピー札。one_name・one_count・one_cmp・one_buy・one_make(lim)）。
in_prim.unit(level, slug, sort, strand, chapter, …, specs, seed, max_num) で作る。specs の部品は `rn(mod("他国の生成スクリプト", seed), "set_x", 数, keep)`（引数を名前から自動で埋める。spots などは rn(..., spots=…) で渡す）と `co(maker, 数)`、数の問題は `num_maker(lo, hi, kinds)`。standard_code は「Class 5, Maths Mela Chapter 9: Coconut Farm」、domain は strand N/G/M/P/D（Numbers and Operations／Shapes and Space／Measurement／Patterns／Data Handling）、standard_url は NCERT textbook。seed は 60N0c（Class N の c 章）。
Class 1–2 は数にカンマなし、Class 3 から 1,000（インド式 1,00,000）。topics.php の in の調整に Class 1–5 の章名（$jm）を足した
Class 1: 1. finding-the-furry-cat ✓ 2. what-is-long-what-is-round ✓ 3. mango-treat ✓ 4. making-10 ✓ 5. how-many ✓ 6. vegetable-farm ✓ 7. linas-family ✓ 8. fun-with-numbers ✓ 9. utsav ✓ 10. how-do-i-spend-my-day ✓ 11. how-many-times ✓ 12. how-much-can-we-spend ✓ 13. so-many-toys ✓
Class 2: 1. a-day-at-the-beach ✓ 2. shapes-around-us ✓ 3. fun-with-numbers ✓ 4. shadow-story ✓ 5. playing-with-lines ✓ 6. decoration-for-festival ✓ 7. ranis-gift ✓ 8. grouping-and-sharing ✓ 9. which-season-is-it ✓ 10. fun-at-the-fair ✓ 11. data-handling ✓
Class 3: 1. whats-in-a-name ✓ 2. toy-joy ✓ 3. double-century ✓ 4. vacation-with-my-nani-maa ✓ 5. fun-with-shapes ✓ 6. house-of-hundreds-1 ✓ 7. raksha-bandhan ✓ 8. fair-share ✓ 9. house-of-hundreds-2 ✓ 10. fun-at-class-party ✓ 11. filling-and-lifting ✓ 12. give-and-take ✓ 13. time-goes-on ✓ 14. the-surajkund-fair ✓
Class 4: 1. shapes-around-us ✓ 2. hide-and-seek ✓ 3. pattern-around-us ✓ 4. thousands-around-us ✓ 5. sharing-and-measuring ✓ 6. measuring-length ✓ 7. the-cleanest-village ✓ 8. weigh-it-pour-it ✓ 9. equal-groups ✓ 10. elephants-tigers-and-leopards ✓ 11. fun-with-symmetry ✓ 12. ticking-clocks-and-turning-calendar ✓ 13. the-transport-museum ✓ 14. data-handling ✓
Class 5: 1. we-the-travellers-1 ✓ 2. fractions ✓ 3. angles-as-turns ✓ 4. we-the-travellers-2 ✓ 5. far-and-near ✓ 6. the-dairy-farm ✓ 7. shapes-and-patterns ✓ 8. weight-and-capacity ✓ 9. coconut-farm ✓ 10. symmetrical-designs ✓ 11. grandmothers-quilt ✓ 12. racing-seconds ✓ 13. animal-jumps ✓ 14. maps-and-locations ✓ 15. data-through-pictures ✓

IN / Maths / Class 11–12（CBSE Senior Secondary 2025-26 / NCERT。1 単元 = 1 章、Class 12 の章番号は Part I・II の通し番号）— 生成スクリプトは `gen_in_maths_c11_*`・`gen_in_maths_c12_*`、共通部品は `tools/in_sr.py`（in_common の上に U()（in_common.unit を level 11・12、part なしで呼ぶ。全 maker を tidy で包み「− −2」→「+ 2」「+ −3」→「− 3」）、use(mod, name, R, pairs)（adopt＋gb＋文字の置き換え。pairs に正規表現も可）、T2（誤答の重複を除く）、poly・xp・sup・pi（π の倍数）・surd・rt（√ の簡約）・frs、ⁿCᵣ の C()・P()、US の <sub>n</sub>C を ⁿC にする NCR）。
standard_code は「Class 12, Chapter 7: Integrals」、standard_url は CBSE SrSec の Maths_SrSec_2025-26.pdf（in_common.STD_URL_SR、level ≥ 11 で自動）、domain は CBSE の Unit（SF Sets and Functions／II Algebra／III Coordinate Geometry／Ca Calculus／VII Statistics and Probability／RF Relations and Functions／V3 Vectors and Three-Dimensional Geometry／LP Linear Programming／Pr Probability）。seed は 9111cc・9121cc。
US Algebra 2・Precalculus・Geometry、TX Algebra II・Precalculus、SG Sec 3–4 の問題関数を use() で再利用（Quadrant II→the second quadrant、ft の問題は落とす）、微積分・ベクトル（î ĵ k̂）・3D・LPP・微分方程式は自前。行列は pc_common.mat／det_h。NCERT の log は自然対数。topics.php の in の調整に calculus（名前を Calculus に）・vectors-and-matrices・coordinates-and-position を足した
Class 11: 1. sets ✓ 2. relations-and-functions ✓ 3. trigonometric-functions ✓ 4. complex-numbers-and-quadratic-equations ✓ 5. linear-inequalities ✓ 6. permutations-and-combinations ✓ 7. binomial-theorem ✓ 8. sequences-and-series ✓ 9. straight-lines ✓ 10. conic-sections ✓ 11. introduction-to-three-dimensional-geometry ✓ 12. limits-and-derivatives ✓ 13. statistics ✓ 14. probability ✓
Class 12: 1. relations-and-functions ✓ 2. inverse-trigonometric-functions ✓ 3. matrices ✓ 4. determinants ✓ 5. continuity-and-differentiability ✓ 6. application-of-derivatives ✓ 7. integrals ✓ 8. application-of-integrals ✓ 9. differential-equations ✓ 10. vector-algebra ✓ 11. three-dimensional-geometry ✓ 12. linear-programming ✓ 13. probability ✓

IN / Maths は Class 1〜12 まで完了。次は GDP 順で次の国

FR / Maths（Programmes 2024 du cycle 2、BO n°41 du 31 octobre 2024、2025 年度から）— country `fr`（name「France」、lang `fr`、hreflang fr-fr）、subject `maths`（Maths）、grade `ce2`（name「CE2」、sort 3、8〜9歳。cp 1・ce1 2・ce2 3・cm1 4・cm2 5、unit.php に年齢あり）、A4。生成スクリプトは `gen_fr_maths_ce2_*`、共通部品は `tools/fr_common.py`（num・dec・eur（3,50 €・45 c）・hm（8 h 15）・dur（1 h 25 min）・fp（: ; ? ! の前にノーブレークスペース。mcq が q と e に自動で使う）・Kids（名前と il/elle）・mcq・mix・lesson（Comment faire → Exemple → Erreurs fréquentes）・make_unit・lettres（数詞）・図：droite・numeration・blocs・barres・argent_svg（€ の硬貨と札）・solide_svg・horloge・posee（筆算）・bande・disque・droite_frac（分数））。
フランス語、tu で話しかける短い文。記号は × と ÷。1 000 以上はノーブレークスペース区切り、小数はコンマ。アポストロフィは ’（まっすぐな ' は使わない）。「de」「que」「à le」の縮約に注意（d’élèves、qu’Ambre、au rond）。
short_title は冠詞なしで大文字始まり（「Fractions」「Addition posée」）。standard_code は「CE2 · Grandeurs et mesures」形式（domain は Nombres, calcul et résolution de problèmes／Grandeurs et mesures／Espace et géométrie／Organisation et gestion des données）、standard_text は要約、standard_url は BO 2024 n°41。
UI 文言は core.php の 'fr'（js の桁区切りはノーブレークスペース、'colon' で「 :」）。トピックは topics.php の `topic_defs_fr()`（nombres・addition-et-soustraction・multiplication-et-division・fractions・problemes・grandeurs-et-mesures・geometrie・donnees）。topic.php・topics.php に $fr の文言。preview.php の大文字は mb_strtoupper（pv_up）
symétrie・solides は DE Klasse 3 の生成スクリプトの関数（grid・mirror・wuerfelnetz・bauplan）を R を入れ替えて使い、文字をフランス語に置き換える

FR / Maths / CE2
1. nombres-jusqu-a-10-000 ✓ 2. comparer-et-ranger-les-nombres ✓ 3. calcul-mental ✓ 4. addition-posee ✓ 5. soustraction-posee ✓ 6. tables-de-multiplication ✓
7. multiplication-posee ✓ 8. division-et-partages ✓ 9. fractions ✓ 10. additionner-et-soustraire-des-fractions ✓ 11. problemes ✓ 12. longueurs-et-perimetres ✓
13. masses-et-contenances ✓ 14. heures-et-durees ✓ 15. monnaie ✓ 16. solides ✓ 17. figures-planes-et-angles-droits ✓ 18. symetrie-axiale ✓
19. se-reperer-et-se-deplacer ✓ 20. tableaux-et-diagrammes ✓

FR / Maths / CM1・CM2（Programmes 2025 du cycle 3、BO n°16 du 17 avril 2025。CM1 は 2025 年度、CM2 は 2026 年度から）— grade `cm1`（sort 4）・`cm2`（sort 5）。
生成スクリプトは `gen_fr_maths_cm1_*` に `build(lv)`（lv = 1 または 2）を書き、`gen_fr_maths_cm2_*` は `build(2)` を呼ぶだけ（seed は 52100 + 100 × lv + 番号）。共通部品は `tools/fr_c3.py`（fr_common の上に dz（整数 → コンマの小数）・lettres_big（999 999 999 までの数詞）・nomfrac（3/4 → trois quarts）・RANGS／RANGP・de（d’élèves）・droite_dec・unit（seo_title を自動、standard_text に「(résumé du programme 2025 du cycle 3)」））。
fr_common.make_unit は cm1・cm2 で standard_url を BO 2025（STD_URL_C3）にし、domain に「P」Proportionnalité と「D」Organisation et gestion de données et probabilités を使う。
範囲：CM1 は 999 999・小数 2 桁・分母 20 まで、CM2 は 999 999 999・小数 3 桁・分母 60 まで。CE2 の生成スクリプトの問題関数（時刻・グラフ・図形・立体・対称）を R を入れ替えて再利用。
set を作ってから list にするときは sorted() してから shuffle（文字列を含む set は実行ごとに順番が変わる）。トピックに nombres-decimaux と algebre-et-proportionnalite を足した
1. nombres（cm1: nombres-jusqu-a-999-999、cm2: nombres-jusqu-a-999-999-999）✓ 2. comparer-encadrer-et-ranger-les-nombres ✓ 3. multiples-et-diviseurs ✓ 4. calcul-mental ✓ 5. addition-et-soustraction-posees ✓
6. multiplication-posee ✓ 7. division（cm1: division-euclidienne、cm2: division-decimale）✓ 8. fractions ✓ 9. comparer-additionner-et-soustraire-des-fractions ✓
10. fraction-d-une-quantite（cm2: fraction-d-une-quantite-et-multiplication）✓ 11. fractions-decimales ✓ 12. nombres-decimaux ✓ 13. egalites-a-trous-et-programmes-de-calcul ✓ 14. problemes ✓
15. proportionnalite ✓ 16. longueurs-et-perimetres ✓ 17. masses-et-contenances ✓ 18. aires ✓ 19. angles ✓ 20. heures-et-durees ✓ 21. figures-planes ✓ 22. symetrie-axiale ✓
23. solides-et-patrons ✓ 24. tableaux-et-graphiques ✓ 25. probabilites ✓

FR / Maths / CP・CE1（Programmes 2024 du cycle 2、BO n°41。CE2 と同じルール）— grade `cp`（sort 1、6〜7歳）・`ce1`（sort 2）。
生成スクリプトは `gen_fr_maths_cp_*` に `build(lv)`（lv = 0 は CP、1 は CE1、seed は 53000 + 100 × lv + 番号）、`gen_fr_maths_ce1_*` は `build(1)` を呼ぶだけ（CE1 だけの 4 単元は自前）。共通部品は `tools/fr_c2.py`（fr_common の上に G・GN、CHOSE（k_pics の絵 → フランス語の名詞と性）、ch・nom・un・le・de、pic（k_pics の SVG にフランス語の aria-label）、pl（1 dizaine / 3 dizaines）、que・de_n（qu’Ambre・d’Ambre）、unit（seo_title を自動、standard_text に「(résumé du programme 2024 du cycle 2)」））。
範囲：CP は 100 まで（計算は 20 まで、2 桁の繰り上がり 1 回まで、お金は整数の €、時刻は heure pile）、CE1 は 999 まで（分数は 1 以下、時刻は quart・demie）。CP はほぼ全問に絵（k_pics・f_common.glasses_svg）。CE2 の生成スクリプトの問題関数（時刻・お金・図形・立体・対称・座標・データ・分数・九九）を R を入れ替えて再利用（CE1 の範囲外は包んで落とす：losange、2 unités、小数 × 整数など）。
トピック：compter→nombres、complements・doubles-et-moities→addition-et-soustraction、tables-d-addition は multiplication の out
CP: 1. nombres-jusqu-a-100 ✓ 2. comparer-et-ranger-les-nombres ✓ 3. compter-et-suites ✓ 4. tables-d-addition ✓ 5. calcul-mental ✓ 6. addition-posee ✓ 7. sens-de-la-soustraction ✓ 8. doubles-et-moities ✓ 9. problemes ✓
10. longueurs ✓ 11. masses-et-contenances ✓ 12. monnaie ✓ 13. lire-l-heure ✓ 14. figures-planes ✓ 15. solides ✓ 16. se-reperer-et-se-deplacer ✓ 17. tableaux-et-diagrammes ✓
CE1: 1. nombres-jusqu-a-1000 ✓ 2. comparer-et-ranger-les-nombres ✓ 3. compter-pair-et-impair ✓ 4. complements-a-la-dizaine-et-a-100 ✓ 5. calcul-mental ✓ 6. addition-posee ✓ 7. soustraction-posee ✓ 8. doubles-et-moities ✓ 9. problemes ✓
10. longueurs-et-perimetres ✓ 11. masses-et-contenances ✓ 12. monnaie ✓ 13. heures-et-durees ✓ 14. figures-planes-et-angles-droits ✓ 15. solides ✓ 16. se-reperer-et-se-deplacer ✓ 17. tableaux-et-diagrammes ✓
18. sens-de-la-multiplication ✓ 19. tables-de-multiplication ✓ 20. fractions ✓ 21. symetrie-axiale ✓

FR / Maths / 6e〜3e（collège。6e は Programme 2025 du cycle 3（BO n°16、2025 年度から）、5e・4e・3e は Programme 2026 du cycle 4（BO 2026 n°10、MENE2602912A））— grade `6e`（sort 6）・`5e`（7）・`4e`（8）・`3e`（9）、unit.php の年齢は 11〜14 歳。
生成スクリプトは `gen_fr_maths_{6e,5e,4e,3e}_*`（seed は 601xx・602xx・603xx・604xx）、共通部品は `tools/fr_c4.py`（fr_common の上に d（Fraction → コンマの小数、割り切れないと ValueError）・dk（桁数を固定）・par（負のときだけかっこ）・fq（Fraction → HTML の分数）・expr（3x − 5）・val・M（正解と同じ値の誤答を落とす mcq(neg=True)）・pl・que・de_n・euro・em（整数の € は ,00 なし）・relabel・figure（三角形などの図：辺の長さ・直角・等しい長さの印。ラベルは外側に）・unit（seo_title と standard_text の末尾を自動））。
fr_common.make_unit：6e は DOMAIN_C3（N/G/E/D/P）と STD_URL_C3、5e〜3e は DOMAIN_C4（N Nombres et calculs／A Calcul littéral et algébrique／F Proportionnalité et fonctions／E Espace et géométrie／D Données et probabilités）と STD_URL_C4。
cycle 4 の新しい programme では素数・素因数分解を扱わない（3e は「diviseurs communs」と「plus grand diviseur commun」で既約分数）。3e の四分位数は collège の定義（Q1 は ⌈n/4⌉ 番目、Q3 は ⌈3n/4⌉ 番目の値）。
ベクトルは `<span class='vec'>AB</span>`（矢印は ws.css・ws-print.css の .vec）。式は改行されないよう NB でつなぐ。図の辺の長さが重なる配置（Thalès）は数を図に書かず問題文に書く。
トピック：nombres-relatifs・puissances-et-racines・calcul-litteral-et-equations・fonctions を足した（topic_defs_fr()）。geometrie に milieu・cone・reperage、donnees に statistique、algebre の ratio は (^|-)ratios?(-|$)（operations の誤一致を避ける）
FR / Maths / 6e: 1. nombres-entiers-et-decimaux ✓ 2. comparer-ranger-et-arrondir ✓ 3. addition-et-soustraction-de-decimaux ✓ 4. multiplication-de-decimaux ✓ 5. division ✓ 6. multiples-diviseurs-et-criteres ✓ 7. priorites-operatoires ✓ 8. fractions-et-nombres-mixtes ✓ 9. calculer-avec-des-fractions ✓ 10. proportionnalite-et-pourcentages ✓ 11. agrandissements-reductions-et-echelles ✓ 12. schemas-en-barres-et-balances ✓ 13. droites-paralleles-et-perpendiculaires ✓ 14. angles ✓ 15. mediatrice-et-cercle ✓ 16. triangles-et-quadrilateres ✓ 17. perimetres-et-aires ✓ 18. volumes ✓ 19. solides-et-patrons ✓ 20. durees ✓ 21. donnees-et-diagrammes ✓ 22. probabilites ✓
FR / Maths / 5e: 1. nombres-relatifs ✓ 2. additionner-et-soustraire-des-relatifs ✓ 3. comparer-additionner-et-soustraire-des-fractions ✓ 4. enchainements-d-operations ✓ 5. carres-et-cubes ✓ 6. calcul-litteral ✓ 7. premieres-equations ✓ 8. proportionnalite ✓ 9. pourcentages-et-proportions ✓ 10. fonctions-tableaux-et-graphiques ✓ 11. reperage-dans-le-plan ✓ 12. symetrie-centrale ✓ 13. angles-et-parallelisme ✓ 14. triangles ✓ 15. parallelogrammes ✓ 16. aires ✓ 17. volumes-et-conversions ✓ 18. statistiques ✓ 19. probabilites ✓
FR / Maths / 4e: 1. multiplier-et-diviser-des-relatifs ✓ 2. operations-sur-les-fractions ✓ 3. puissances ✓ 4. racine-carree ✓ 5. developper-et-factoriser ✓ 6. equations ✓ 7. programmes-de-calcul ✓ 8. proportionnalite-et-ratios ✓ 9. pourcentages-et-coefficients-multiplicateurs ✓ 10. fonctions-et-representations-graphiques ✓ 11. translations ✓ 12. droite-des-milieux ✓ 13. theoreme-de-pythagore ✓ 14. reciproque-et-contraposee-de-pythagore ✓ 15. cercle-circonscrit-au-triangle-rectangle ✓ 16. pyramides-et-cones ✓ 17. statistiques ✓ 18. probabilites ✓
FR / Maths / 3e（brevet）: 1. fractions-irreductibles-et-diviseurs ✓ 2. puissances-et-notation-scientifique ✓ 3. racines-carrees-et-equation-x2-a ✓ 4. developper-et-factoriser ✓ 5. identites-remarquables ✓ 6. equations-produit-nul-et-inequations ✓ 7. pourcentages-ratios-et-echelles ✓ 8. fonctions-image-et-antecedent ✓ 9. fonctions-lineaires-et-affines ✓ 10. theoreme-de-thales ✓ 11. trigonometrie ✓ 12. vecteurs-et-translations ✓ 13. sphere-et-sections ✓ 14. volumes ✓ 15. statistiques ✓ 16. probabilites ✓

FR / Maths / Seconde（lycée。Programme 2026 de seconde générale et technologique、BO 2026 n°14、MENE2602914A）— grade `seconde`（sort 10、15歳）。生成スクリプトは `gen_fr_maths_seconde_*`（seed は 605xx）、共通部品は fr_c4（unit の standard_text 末尾は「(résumé du programme 2026 de seconde)」）。
fr_common.make_unit は seconde で DOMAIN_LY（N Nombres et calculs, algèbre／G Géométrie／F Fonctions／S Statistiques et probabilités／P Algorithmique et programmation）と STD_URL_LY。
連立方程式は `<span class='sys'>式1<br>式2</span>`、Python のコードは `<span class='code'>…<br>…</span>`（字下げは NB、< > は &lt; &gt;、文字列はシングルクォート。ws.css・ws-print.css）。符号表・変化表は生成スクリプト内の自前 SVG。
トピック：valeur-absolue→nombres、arithmetique→multiplication-et-division、systeme・signes→calcul-litteral-et-equations、variations-et-extremums→fonctions、colinearite→geometrie、echantillon→donnees。algorithmique-et-python はトピックなし
1. arithmetique ✓ 2. nombres-reels-et-intervalles ✓ 3. valeur-absolue-et-encadrements ✓ 4. puissances-et-racines-carrees ✓ 5. calcul-litteral ✓ 6. equations-et-inequations ✓ 7. tableaux-de-signes ✓
8. fonctions-generalites ✓ 9. fonctions-de-reference ✓ 10. variations-et-extremums ✓ 11. fonctions-affines ✓ 12. vecteurs ✓ 13. coordonnees-et-colinearite ✓ 14. equations-de-droites ✓
15. systemes-lineaires ✓ 16. geometrie-plane ✓ 17. pourcentages-et-evolutions ✓ 18. statistiques ✓ 19. probabilites ✓ 20. echantillonnage ✓ 21. algorithmique-et-python ✓

FR / Maths / Première（spécialité。Programme 2026 de spécialité de première、BO 2026 n°14、MENE2602917A、2026 年度から）— grade `premiere`（name「Première」、sort 11、16歳）。生成スクリプトは `gen_fr_maths_premiere_*`（seed は 606xx）、共通部品は `tools/fr_ly1.py`（fr_c4 の上に E・nz・P2（ax² + bx + c）・sq（√ の簡約）・pit／pif（π の倍数、pif は HTML の分数）・trig_val（cos・sin の値の正確な文字列）・FR・U（u<sub>n</sub>）・vtab（変化表、dsig で f′ の符号の行）・arbre（重み付き樹形図）・code（Python）・loi（確率分布の表）・kurve・kosy）。
fr_ly1.M は「(x)(」を「x(」に直し、「Voici la loi de X :表 …」は問題文を先にする。環境変数 FRLY_WARN=1 で実行すると、誤答が足りず mcq が数字をずらして補った問題を FILL: で表示する（数字以外の答えで出たら誤答を足す）。
fr_common.make_unit は premiere で DOMAIN_1（A Algèbre／F Analyse／G Géométrie／S Probabilités et statistiques／P Algorithmique et programmation／L Vocabulaire ensembliste et logique）と STD_URL_1、standard_code は「Première spécialité · Analyse」。key_big・key_sub はプレーンテキスト（u(n)、q^n、e^(kt) と書く）。
トピック：suites（Suites numériques）・second-degre・derivation を足した。exponentiel・deriv→fonctions、scalaire・kashi→geometrie、aleatoire・variance→donnees、multiplication-et-division の out に suite。ensembles-et-logique・listes-en-python はトピックなし。
preview.php の pv_wrap の省略ループが末尾の空白で止まらなくなる不具合を直した（変化がなければ抜ける）
1. ensembles-et-logique ✓ 2. suites-numeriques ✓ 3. suites-arithmetiques ✓ 4. suites-geometriques ✓ 5. sommes-et-limites-de-suites ✓ 6. forme-canonique-et-sommet ✓ 7. equations-du-second-degre ✓ 8. signe-du-second-degre ✓
9. nombre-derive-et-tangente ✓ 10. fonctions-derivees ✓ 11. derivee-et-variations ✓ 12. fonction-exponentielle ✓ 13. croissance-et-decroissance-exponentielles ✓ 14. cercle-trigonometrique-et-radian ✓ 15. fonctions-cosinus-et-sinus ✓
16. produit-scalaire ✓ 17. al-kashi-et-applications-du-produit-scalaire ✓ 18. vecteur-normal-et-equations-de-droites ✓ 19. equations-de-cercles-et-paraboles ✓
20. probabilites-conditionnelles ✓ 21. independance-et-probabilites-totales ✓ 22. variables-aleatoires-et-esperance ✓ 23. variance-et-ecart-type ✓ 24. listes-en-python ✓

FR / Maths / Terminale（spécialité。Programme 2026, BO 2026 n°14, MENE2602919A、2027 年度から）— grade `terminale`（sort 12）。単元は `tools/fr_term_a.py`（récurrence・limites de suites・limites de fonctions・continuité・dérivation et convexité・logarithme・fonctions trigonométriques）と `fr_term_b.py`（primitives et équations différentielles・calcul intégral・dénombrement・droites et plans de l’espace・orthogonalité et distances・loi binomiale・concentration）の u_xxx(R)、`fr_term.build(slug)` が作る（seed は 60700 + sort）。gen_fr_maths_terminale_* は build を呼ぶだけ。
fr_common.make_unit は terminale で DOMAIN_1 と STD_URL_T、standard_code「Terminale spécialité · Analyse」。fr_term_a.cq(a, base) は 4 × 3ⁿ の形（係数と底の数字がくっつかないように）。トピックに calcul-integral（Primitives et calcul intégral、MQ は calculus）を足した
raisonnement-par-recurrence limites-de-suites limites-de-fonctions continuite-et-valeurs-intermediaires derivation-et-convexite logarithme-neperien fonctions-trigonometriques primitives-et-equations-differentielles calcul-integral denombrement droites-et-plans-de-l-espace orthogonalite-et-distances-dans-l-espace loi-binomiale sommes-de-variables-aleatoires-et-concentration ✓
BE-FR / Mathématiques S6 は FR terminale から（be_run.FR_MATH に ("terminale", "s6")）。be_common が meta の「mathématiques seconde/première/terminale sur」を S4〜S6 に直す
FR / Maths は CP〜terminale まで完了

IT / Matematica（Indicazioni nazionali per il curricolo。新しい Indicazioni は DM 9 dicembre 2025 n. 221（GU n. 21 del 27/01/2026）、2026/27 年度にクラス 1 から、上の学年は 2012 年版（DM 254/2012）が移行期間中も有効）— country `it`（name「Italia」、lang `it`、hreflang it-it）、subject `matematica`（Matematica）、grade `classe-N`（name「Classe terza」など、classe-prima 6〜7 歳。unit.php に年齢あり）、A4。
生成スクリプトは `gen_it_matematica_c3_*`（seed は 7030N）、共通部品は `tools/it_common.py`（num（4 桁はそのまま 1000、5 桁以上はノーブレークスペース 12 000）・dec（コンマ 2,5）・eur（3,50 €、c=True で 50 cent）・ora（8:15）・dur（1 h 25 min）・pl（1 matita / 3 matite）・Kids（名前と lui/lei）・mcq・lesson（Come si fa → Esempio → Errori frequenti。examples は (q, steps, ans) のタプル）・make_unit（seo_title と standard_code「Classe terza · Numeri」と standard_text の末尾を自動）・lettere（9999 までの数詞）・図：retta・blocchi・tabella_valore（h da u）・istogramma・soldi_svg（硬貨は「10 c」）・solido_svg・orologio・colonna（筆算）・striscia・cerchio）。
イタリア語、tu で話しかける短い文。記号は × と :（割り算）。余りは「23 : 5 = 4 con resto 3」。位は h, da, u（uk）。単位は m, dm, cm, mm, dam, hm, km、kg, hg, dag, g、l, dl, cl, ml。peso lordo / netto / tara。
domain は N Numeri／S Spazio e figure／M Misure／D Relazioni, dati e previsioni／P Problemi、standard_url は MIM の curricolo PDF。q・c・e の中の < > は &lt; &gt;（faq・standard_text・key は生の < >）。環境変数 IT_WARN=1 で、誤答が足りず数字をずらして補った問題を FILL: で表示する。
多くの単元は FR CE2 の生成スクリプトの図（règle・balance・verre doseur・figures・grille・robot）と DE Klasse 3（Würfelnetz・Bauplan・Achsensymmetrie）の問題関数を、モジュールの R を入れ替え、文をイタリア語にして再利用。
UI 文言は core.php の 'it'、トピックは topics.php の `topic_defs_it()`（numeri・addizione-e-sottrazione・moltiplicazione-e-divisione・frazioni-e-decimali・problemi・misure・geometria・dati-e-probabilita）。topic.php・topics.php に $it の文言

IT / Matematica / Classe terza
1. numeri-fino-a-1000 ✓ 2. confrontare-e-ordinare-i-numeri ✓ 3. calcolo-mentale ✓ 4. addizioni-in-colonna ✓ 5. sottrazioni-in-colonna ✓ 6. tabelline ✓ 7. moltiplicazioni-in-colonna ✓
8. divisioni ✓ 9. moltiplicare-e-dividere-per-10-100-1000 ✓ 10. frazioni ✓ 11. numeri-decimali ✓ 12. problemi ✓ 13. misure-di-lunghezza ✓ 14. peso-e-capacita ✓
15. euro ✓ 16. orologio-e-tempo ✓ 17. linee-e-angoli ✓ 18. figure-piane-e-perimetro ✓ 19. solidi ✓ 20. simmetria-e-percorsi ✓ 21. dati-e-probabilita ✓

IT / Matematica / Classe quinta（INVALSI の学年。数は 10 億まで、小数は 1000 分の 1 まで、負の数は「−」（mcq(…, neg=True)））— 生成スクリプトは `gen_it_matematica_c5_*`（seed は 7050N）。make_unit は classe-quarta・quinta で standard_text の末尾を「al termine della classe quinta」に
1. grandi-numeri ✓ 2. numeri-relativi ✓ 3. numeri-romani ✓ 4. numeri-decimali ✓ 5. addizioni-e-sottrazioni-con-i-decimali ✓ 6. moltiplicazioni-e-divisioni-con-i-decimali ✓ 7. divisioni-con-due-cifre-al-divisore ✓
8. multipli-divisori-e-numeri-primi ✓ 9. potenze ✓ 10. espressioni ✓ 11. frazioni ✓ 12. operazioni-con-le-frazioni ✓ 13. percentuali ✓ 14. compravendita ✓ 15. problemi ✓
16. misure-ed-equivalenze ✓ 17. perimetro-e-area-dei-poligoni ✓ 18. cerchio-e-circonferenza ✓ 19. solidi-e-volume ✓ 20. trasformazioni-e-piano-cartesiano ✓ 21. statistica-e-probabilita ✓

IT / Matematica / Classe seconda（INVALSI の学年。100 まで。文は短く、絵を多く）— 生成スクリプトは `gen_it_matematica_c2_*`（seed は 7020N）、絵の部品は `tools/it_c2.py`（k_pics・de_k2 の絵にイタリア語の aria-label：COSE（名詞の単数・複数・性）、cose・nome・un_・quanti（Quanti/Quante）、riga・gruppi・tabella100・punti・retta100・mucchio）。
線・図形・立体・対称・データは classe terza の生成スクリプトの問題関数を R を入れ替えて再利用
1. numeri-fino-a-100 ✓ 2. confrontare-e-ordinare-i-numeri ✓ 3. pari-e-dispari ✓ 4. addizioni-entro-100 ✓ 5. sottrazioni-entro-100 ✓ 6. addizioni-e-sottrazioni-in-colonna ✓ 7. la-moltiplicazione ✓
8. tabelline ✓ 9. la-divisione ✓ 10. doppio-e-meta ✓ 11. problemi ✓ 12. euro ✓ 13. orologio-e-calendario ✓ 14. misure ✓ 15. linee-e-regioni ✓ 16. figure-e-solidi ✓ 17. simmetria-e-percorsi ✓ 18. classificazioni-e-dati ✓

トピック（topic_defs_it）：potenze・pari-e-dispari・espressioni→numeri、doppio→moltiplicazione、percentuali→frazioni-e-decimali、compravendita→problemi、cerchio・trasformazioni・cartesiano→geometria

IT / Matematica / Classe quarta（数は 999 999 まで、小数は 1000 分の 1 まで）— 生成スクリプトは `gen_it_matematica_c4_*`（seed は 7040N）。多くは classe terza・quinta の生成スクリプトの問題関数を R と K（Kids(R)）を入れ替えて再利用。
角度の図（goniometro・angle_fig）と三角形・四角形の図（tri_pts・shape_svg。辺の印 ticks、直角 rights）は `gen_au_maths_y5_angles` を relabel で使う。トピック：multipli→numeri、triangol・quadrilater・isometri・area→geometria
1. numeri-entro-il-milione ✓ 2. addizioni-e-sottrazioni ✓ 3. moltiplicazioni ✓ 4. divisioni ✓ 5. multipli-e-divisori ✓ 6. frazioni ✓ 7. frazione-di-un-numero ✓
8. numeri-decimali ✓ 9. operazioni-con-i-decimali ✓ 10. problemi ✓ 11. misure ✓ 12. compravendita ✓ 13. misure-di-tempo ✓ 14. angoli ✓
15. triangoli ✓ 16. quadrilateri ✓ 17. perimetro ✓ 18. area ✓ 19. isometrie ✓ 20. statistica-e-probabilita ✓

IT / Matematica / Classe prima（20 まで。とても短い文、ほぼ全問に絵）— 生成スクリプトは `gen_it_matematica_c1_*`（seed は 7010N）、絵の部品は `tools/it_c1.py`（k_pics の絵にイタリア語の aria-label：dieci・dado・due（2 つの群と記号）・barrati・scatola・salti・coppia・regoli・carte・retta・piatto・ritmo、num_parola、Q）。
線・図形・位置・測定・時間・分類は classe seconda の生成スクリプトの問題関数を R を入れ替えて再利用（範囲外は包んで落とす）。トピック：amici-del→addizione-e-sottrazione
1. numeri-fino-a-10 ✓ 2. numeri-fino-a-20 ✓ 3. confrontare-i-numeri ✓ 4. amici-del-10 ✓ 5. addizioni-entro-10 ✓ 6. sottrazioni-entro-10 ✓ 7. addizioni-e-sottrazioni-entro-20 ✓
8. problemi ✓ 9. euro ✓ 10. misure ✓ 11. il-tempo ✓ 12. linee-e-figure ✓ 13. posizioni-e-percorsi ✓ 14. ritmi-classificazioni-e-dati ✓

IT / Matematica / Prima media・Seconda media（scuola secondaria di primo grado。grade は prima-media（sort 6）・seconda-media（7）・terza-media（8）、unit.php に年齢あり）— 生成スクリプトは `gen_it_matematica_m1_*`・`m2_*`（seed は 711NN・712NN）、共通部品は `tools/it_media.py`（d（コンマの小数、割り切れないと ValueError）・dk・fq（分数の HTML）・par・sgn・expr・val、M（正解と同じ値の誤答を落とす mcq(neg=True)、IT_WARN=1 で FILL）、W（None・負の数・重複を落とす）、L（lesson）、unit（standard_text の末尾は「al termine della classe terza della scuola secondaria di primo grado」）、figure（fr_c4）・kosy（de_k8）・kurve（de_k10））。
domain に F Relazioni e funzioni を足した。座標は「P(3; 5)」（セミコロン）。seconda media の piano cartesiano は第 1 象限だけ（負の数は terza）。π・√2・√3 は 3,14・1,414・0,866 で計算。
トピック（topic_defs_it）：mcd・insiemi・radice→numeri、segmenti・rette・pitagora・similitudine→geometria、statistic→dati-e-probabilita（out に cartesian）。proporzioni-e-funzioni（rapporti・proporzional・retta・funzion）と calcolo-letterale-ed-equazioni（letterale・monomi・polinomi・equazion）を足した
Prima media: 1. insiemi ✓ 2. numeri-naturali-e-operazioni ✓ 4. potenze ✓ 5. espressioni ✓ 6. divisibilita-e-numeri-primi ✓ 7. mcd-e-mcm ✓ 8. frazioni ✓ 9. operazioni-con-le-frazioni ✓ 10. enti-geometrici-e-segmenti ✓ 11. angoli ✓ 12. rette-parallele-e-perpendicolari ✓ 13. triangoli ✓ 14. poligoni-e-quadrilateri ✓ 15. statistica ✓
Seconda media: 1. numeri-decimali-e-frazioni ✓ 2. radice-quadrata ✓ 3. rapporti-e-proporzioni ✓ 4. proporzionalita-diretta-e-inversa ✓ 5. percentuali ✓ 6. piano-cartesiano-e-grafici ✓ 7. area-dei-poligoni ✓ 8. teorema-di-pitagora ✓ 9. applicazioni-del-teorema-di-pitagora ✓ 10. trasformazioni-isometriche ✓ 11. similitudine-e-talete ✓ 12. probabilita ✓

Terza media（gen_it_matematica_m3_*、seed 713NN。単項式・多項式の部品は `tools/it_m3.py`（mono・P・show・mul・add・evalp）。負の数は sgn で「+3／−3」。π の答えは「10π cm」の形か 3,14）: 1. numeri-relativi ✓ 2. operazioni-con-i-numeri-relativi ✓ 3. calcolo-letterale-monomi ✓ 4. polinomi-e-prodotti-notevoli ✓ 5. equazioni-di-primo-grado ✓ 6. problemi-con-le-equazioni ✓ 7. piano-cartesiano-e-retta ✓ 8. circonferenza-e-cerchio ✓ 9. lunghezza-della-circonferenza-e-area-del-cerchio ✓ 10. poliedri-prismi-e-piramidi ✓ 11. solidi-di-rotazione ✓ 12. probabilita-di-eventi-composti ✓ 13. statistica-e-indici-di-posizione ✓
misure の out に circonferenz（lunghezza-della-circonferenza は geometria だけ）

IT / Matematica / Liceo（liceo scientifico。Indicazioni nazionali per i licei、DM 211/2010。新しい Indicazioni は 2027/28 から）— grade は prima-liceo（sort 9、14歳）〜quinta-liceo（13、18歳、esame di Stato）。生成スクリプトは `gen_it_matematica_l1_*`〜`l5_*`（seed は 72NNN：72100 + 100 × (学年 − 1) + 番号）、共通部品は `tools/it_liceo.py`（it_media・it_m3 の上に nz・E・P2（ax² + bx + c）・poly（[a_n, …, a_0] → 多項式）・ex・sol（x = a ∨ x = b）・vtab・albero・code・uniq・isq・surd・simp_root、show（次数順）、W（None と重複を落とす。負の数も残す、値のまま返す）・WP（正の数だけ）、fr_ly1 の sq・pit・pif・FR・trig_val）。
it_common.make_unit は grade が -liceo で standard_url を STD_URL_LICEI（Gazzetta Ufficiale の DM 211/2010）、standard_text の末尾を「(sintesi degli obiettivi specifici di apprendimento di matematica del liceo scientifico, …)」に。unit.php は liceo の学年で「Indicazioni nazionali per i licei」と表示。domain は A Aritmetica e algebra／G Geometria／F Relazioni e funzioni／Q Dati e previsioni。
答えの「x − −3」「+ −2」は poly・fq で作り、生成後に「+ −」「− −」を grep で確かめる。Fraction を % d に渡さない（fq）。set を回すときは sorted()。生成スクリプトの終了コードを確かめる（パイプで grep すると失敗が見えない）
トピック（topic_defs_it）：geometria-analitica（cartesian・fasci-di-rette・parabola・ellisse・iperbole・geometria-analitica）、esponenziali-e-logaritmi、goniometria-e-trigonometria、analisi（Limiti, derivate e integrali：limiti・continuita・asintot・derivat・massimi・studio-di-funzione・integral・differenzial・dominio-e-segno）を足した。proporzioni-e-funzioni・calcolo-letterale-ed-equazioni の out で重ならないようにしてある
Prima liceo: 1. insiemi-e-logica ✓ 2. numeri-naturali-interi-e-razionali ✓ 3. monomi-e-polinomi ✓ 4. prodotti-notevoli ✓ 5. scomposizione-in-fattori ✓ 6. divisione-tra-polinomi-e-ruffini ✓ 7. equazioni-lineari ✓ 8. disequazioni-lineari ✓ 9. funzioni ✓ 10. statistica ✓ 11. triangoli-e-criteri-di-congruenza ✓ 12. rette-perpendicolari-e-parallele ✓
Seconda liceo: 1. frazioni-algebriche ✓ 2. equazioni-fratte-e-letterali ✓ 3. sistemi-lineari ✓ 4. radicali ✓ 5. piano-cartesiano-e-retta ✓ 6. equazioni-di-secondo-grado ✓ 7. disequazioni-di-secondo-grado ✓ 8. parallelogrammi-e-trapezi ✓ 9. circonferenza-e-poligoni-inscritti ✓ 10. equivalenza-e-teoremi-di-euclide-e-pitagora ✓ 11. similitudine-e-teorema-di-talete ✓ 12. probabilita ✓
Terza liceo: 1. equazioni-e-disequazioni-con-valore-assoluto-e-irrazionali ✓ 2. funzioni-e-loro-proprieta ✓ 3. successioni-e-progressioni ✓ 4. retta-e-fasci-di-rette ✓ 5. parabola ✓ 6. circonferenza-nel-piano-cartesiano ✓ 7. ellisse ✓ 8. iperbole ✓ 9. trasformazioni-geometriche ✓ 10. statistica-bivariata ✓
Quarta liceo: 1. funzione-esponenziale ✓ 2. logaritmi ✓ 3. equazioni-esponenziali-e-logaritmiche ✓ 4. goniometria ✓ 5. formule-goniometriche ✓ 6. equazioni-goniometriche ✓ 7. trigonometria ✓ 8. numeri-complessi ✓ 9. geometria-nello-spazio ✓ 10. calcolo-combinatorio ✓ 11. probabilita-condizionata-e-bayes ✓
Quinta liceo: 1. geometria-analitica-nello-spazio ✓ 2. dominio-e-segno-di-una-funzione ✓ 3. limiti ✓ 4. forme-indeterminate-e-limiti-notevoli ✓ 5. continuita-e-asintoti ✓ 6. derivate ✓ 7. teoremi-del-calcolo-differenziale ✓ 8. massimi-minimi-e-flessi ✓ 9. studio-di-funzione ✓ 10. integrali-indefiniti ✓ 11. integrali-definiti-e-aree ✓ 12. equazioni-differenziali ✓ 13. distribuzioni-di-probabilita ✓

IT / Matematica は classe prima〜quinta liceo まで完了。新しい Indicazioni per i licei が出たら（2027/28）単元を見直す。次は GDP 順で次の国（ロシアは Google 広告が配信されないので後回し）

BR / Matemática（BNCC、Base Nacional Comum Curricular）— country `br`（name「Brasil」、lang `pt-BR`、hreflang pt-br、standard「BNCC」）、subject `matematica`（Matemática）、grade `N-ano`（name「3º ano」、1º ano = 6〜7 歳、unit.php）、A4。
生成スクリプトは `gen_br_matematica_N_*`（seed は 80N0c、絵の部品の R は 809xx）、共通部品は `tools/br_common.py`（num（1.000、4.536：4 桁から点で区切る）・dec（コンマ）・reais（R$ 3,50、c=True で 50 centavos）・hora（8h、8h15）・dur（1 h 25 min）・pl・Kids（名前と ela/ele）・mcq（BR_WARN=1 で FILL、R$ は 1 レアル単位で補う）・lesson（Como pensar → Exemplo → Erros comuns）・make_unit（codes に BNCC の EF03MA05 などを渡し standard_code に、seo_title「Adição – 3º ano: atividades de matemática com gabarito」）・extenso（9.999 までの数詞）・図：reta・material_dourado・quadro_valor（UM C D U）・grafico・dinheiro_svg（硬貨 5〜50 centavos と 1 real、紙幣 R$ 2〜200）・solido_svg・relogio・digital・armada（conta armada、点を外す）・faixa・disco・arranjo・grupos・linha・COISAS（k_pics の物の名前と性））。
fr_common の絵の数（1 000）は brn() で 1.000 に。ポルトガル語、você で話しかける短い文。記号は × と ÷、余りは「23 ÷ 4 = 5 e resto 3」。単位は m・cm・mm、kg・g・mg、L・mL。お金の文は reais() を使う（"R$ %d" を書かない）。
domain は BNCC のユニダージ・テマチカ（N Números／A Álgebra／G Geometria／M Grandezas e medidas／E Probabilidade e estatística）、standard_url は BNCC の PDF。q の文に答えを決める情報（数・選択肢）を入れる（同じ文の問題は重複扱いで作れない）。誤答のリストを [:3] で切らない（mcq が重複を落としてから 3 つ取る）。
UI 文言は core.php の 'pt-BR'（js の桁区切りは '.'）、トピックは topics.php の `topic_defs_br()`（numeros・adicao-e-subtracao・multiplicacao-e-divisao・geometria・grandezas-e-medidas・probabilidade-e-estatistica）、topic.php・topics.php に $pt の文言

BR / Matemática / 3º ano（BNCC EF03MA01〜EF03MA28）
1. numeros-ate-9999 ✓ 2. comparar-e-ordenar-numeros ✓ 3. calculo-mental ✓ 4. adicao ✓ 5. subtracao ✓ 6. problemas-de-adicao-e-subtracao ✓ 7. tabuada ✓ 8. multiplicacao ✓
9. divisao ✓ 10. metade-terca-e-quarta-parte ✓ 11. sequencias-numericas ✓ 12. igualdade ✓ 13. localizacao-e-trajetos ✓ 14. figuras-geometricas-espaciais ✓ 15. figuras-geometricas-planas ✓
16. medidas-de-comprimento ✓ 17. massa-e-capacidade ✓ 18. area ✓ 19. horas-e-intervalos-de-tempo ✓ 20. sistema-monetario ✓ 21. tabelas-e-graficos ✓ 22. probabilidade ✓

BR / Matemática / 5º ano（SAEB の学年。999.999 まで、小数は milésimos まで、分数・porcentagem は 10%・25%・50%・75%・100%）— 生成スクリプトは `gen_br_matematica_5_*`（seed は 805NN、make_unit に grade="5-ano"）。
br_common に dz（整数 × 10^−k → コンマの小数）・quadro_decimal（U, d c m）・reta_frac を足し、quadro_valor は 6 列（CM DM UM C D U）まで。3º ano の生成スクリプト（probabilidade の saco・roleta、figuras espaciais の planificações、DE の bauplan）を R を入れ替えて再利用。
トピック fracoes-e-decimais（Frações, decimais e porcentagem）を足した。contagem→probabilidade-e-estatistica、proporcionalidade→multiplicacao-e-divisao、cartesiano・ampliacao→geometria、perimetro・volume→grandezas-e-medidas
1. numeros-ate-centenas-de-milhar ✓ 2. numeros-decimais ✓ 3. fracoes ✓ 4. fracoes-equivalentes ✓ 5. comparar-e-ordenar-fracoes-e-decimais ✓ 6. porcentagem ✓ 7. adicao-e-subtracao ✓ 8. multiplicacao ✓
9. divisao ✓ 10. multiplicacao-e-divisao-com-decimais ✓ 11. problemas-de-contagem ✓ 12. igualdade-e-termo-desconhecido ✓ 13. proporcionalidade-e-partilha ✓ 14. plano-cartesiano ✓
15. figuras-espaciais-e-planificacoes ✓ 16. poligonos ✓ 17. ampliacao-e-reducao ✓ 18. medidas-e-transformacoes ✓ 19. perimetro-e-area ✓ 20. volume ✓ 21. probabilidade ✓ 22. tabelas-e-graficos ✓

BR / Matemática / 4º ano（BNCC EF04MA01〜EF04MA28。99.999 まで、小数は centésimos まで、分数は単位分数、確率は分数なし）— 生成スクリプトは `gen_br_matematica_4_*`（seed は 804NN、再利用する他学年のモジュールの R は 809NN、make_unit に grade="4-ano"）。
br_common に use(モジュール名, seed, 関数名…, preds=…)（他学年の生成スクリプトを import して R を入れ替え、問題関数を返す）・keep・lim(最大の数, 小数の桁)・nums_in を足した。多くの単元は 3º・5º ano の問題関数を use で再利用（同じ関数を 2 回使うときは同じ seed）。
simetria は DE Klasse 3 の Achsensymmetrie の図を使う。5º poligonos の角度の図は左にはみ出さないように頂点を右へ寄せた。トピック：decimos→fracoes-e-decimais、relacoes-entre・propriedades・multiplos→multiplicacao-e-divisao、prismas→geometria、temperatura→grandezas-e-medidas
1. numeros-ate-dezenas-de-milhar ✓ 2. adicao-e-subtracao ✓ 3. relacoes-entre-as-operacoes ✓ 4. propriedades-e-calculo-mental ✓ 5. multiplicacao ✓ 6. divisao ✓ 7. problemas-de-contagem ✓ 8. fracoes-unitarias ✓
9. decimos-e-centesimos ✓ 10. sequencias-e-multiplos ✓ 11. igualdade ✓ 12. localizacao-e-movimentacao ✓ 13. prismas-e-piramides ✓ 14. angulos-retos-e-nao-retos ✓ 15. simetria-de-reflexao ✓
16. medidas-de-comprimento-massa-e-capacidade ✓ 17. area ✓ 18. horas-e-intervalos-de-tempo ✓ 19. temperatura ✓ 20. sistema-monetario ✓ 21. probabilidade ✓ 22. tabelas-e-graficos ✓

BR / Matemática / 2º ano（BNCC EF02MA01〜EF02MA23。1.000 まで。文は短く、絵を多く）— 生成スクリプトは `gen_br_matematica_2_*`（seed は 802NN、use で再利用する 3º のモジュールの R は 809NN（80901〜80915））、共通部品は `tools/br_2.py`（parts・wrong（3 桁の誤答）・md（cubo grande なしの material dourado）・cdu、padrao（f_common.pattern_svg に図形と色の名前）・opcoes・FORMAS・CORES、mes_svg（月のカレンダー、日曜始まり、marks で丸）・dia_semana・DIAS・MESES）。
多くの単元は 3º ano の問題関数を `use(..., preds=(lim(999, 0),))` で再利用。図形の問題では quadrado も retângulo なので、retângulo を問うときに quadrado を出さない。かけ算は 2・3・4・5 だけ、÷ は使わない（metade・terça parte は「2 つ・3 つの等しいグループに分ける」）。
トピック：quantidades→numeros、calendario→grandezas-e-medidas
1. numeros-ate-1000 ✓ 2. comparar-e-ordenar-numeros ✓ 3. compor-e-decompor-numeros ✓ 4. estimar-e-comparar-quantidades ✓ 5. fatos-basicos-de-adicao-e-subtracao ✓ 6. adicao-e-subtracao ✓
7. problemas-de-adicao-e-subtracao ✓ 8. multiplicacao-por-2-3-4-e-5 ✓ 9. dobro-metade-triplo-e-terca-parte ✓ 10. sequencias-numericas ✓ 11. padroes-e-sequencias-repetitivas ✓
12. localizacao-e-trajetos ✓ 13. figuras-geometricas-espaciais ✓ 14. figuras-geometricas-planas ✓ 15. medidas-de-comprimento ✓ 16. massa-e-capacidade ✓ 17. calendario ✓
18. horas-e-intervalos-de-tempo ✓ 19. sistema-monetario ✓ 20. probabilidade ✓ 21. tabelas-e-graficos ✓ 22. pesquisa-e-organizacao-de-dados ✓

BR / Matemática / 1º ano（BNCC EF01MA01〜EF01MA22。100 まで、計算は 20 まで。とても短い文、ほぼ全問に絵）— 生成スクリプトは `gen_br_matematica_1_*`（seed は 801NN、use で再利用する 2º・3º のモジュールの R は 80970〜80988）、共通部品は `tools/br_1.py`（k_pics の絵にポルトガル語の aria-label：fila・espalhados・quadro_dez・dados・dois_grupos・riscados・torres・lapis・ligacao・caixa、nome・quantos・art・fem、EXTENSO・ORD_M）。
多くの単元は 2º ano の問題関数を `use(..., preds=(lim(20 か 100, 0),))` で再利用。女の子の序数は「a 4ª」。トピック：dezenas・ordinais・classificar→numeros、periodos→grandezas-e-medidas
1. numeros-ate-100 ✓ 2. numeros-ordinais ✓ 3. contar-e-estimar-quantidades ✓ 4. comparar-e-ordenar-numeros ✓ 5. dezenas-e-unidades ✓ 6. fatos-basicos-da-adicao ✓ 7. adicao-e-subtracao-ate-20 ✓
8. problemas-de-adicao-e-subtracao ✓ 9. classificar-e-ordenar-objetos ✓ 10. sequencias-e-padroes ✓ 11. localizacao ✓ 12. figuras-geometricas-espaciais ✓ 13. figuras-geometricas-planas ✓
14. comprimento-massa-e-capacidade ✓ 15. periodos-do-dia ✓ 16. calendario-e-datas ✓ 17. sistema-monetario ✓ 18. probabilidade ✓ 19. tabelas-e-graficos ✓ 20. pesquisa ✓

BR / Matemática / 9º ano（SAEB の学年。BNCC EF09MA01〜EF09MA23。負の数は「−」）— 生成スクリプトは `gen_br_matematica_9_*`（seed は 890NN）、共通部品は `tools/br_9.py`（d（Fraction → ブラジル式の小数。places を付けると末尾の 0 を消す、keep=True で残す）・fq・expr・P2・par・sq（√ の簡約）・M（neg=True の mcq、重複と "None" を落とす）・figure（fr_c4）・kosy（de_k8）・paralelas（平行線と横断線の 8 つの角）・circulo（円と中心角・円周角）・formas（三角形などをまとめて描く。辺の文字は各図形の外側）・tri_pts・unit）。
座標の分数は fq（「(5/2, 3)」の形。小数のコンマと座標のコンマが混ざらないように）。vistas-ortogonais は UK Year 9 plans-and-elevations の問題関数（UK.R を入れ替え、文と図の文字をポルトガル語に置換）。トピック algebra-e-funcoes（Álgebra e funções）を足した
1. numeros-reais ✓ 2. potencias-e-radicais ✓ 3. notacao-cientifica ✓ 4. porcentagens-e-juros-compostos ✓ 5. funcoes ✓ 6. razoes-entre-grandezas ✓ 7. grandezas-proporcionais ✓ 8. produtos-notaveis-e-fatoracao ✓
9. equacoes-do-2-grau ✓ 10. angulos-e-retas-paralelas ✓ 11. angulos-na-circunferencia ✓ 12. semelhanca-de-triangulos ✓ 13. relacoes-metricas-no-triangulo-retangulo ✓ 14. teorema-de-pitagoras ✓ 15. poligonos-regulares ✓
16. distancia-e-ponto-medio ✓ 17. vistas-ortogonais ✓ 18. unidades-de-medida-muito-grandes-e-pequenas ✓ 19. volume-de-prismas-e-cilindros ✓ 20. probabilidade ✓ 21. graficos-e-estatistica ✓ 22. pesquisa-amostral ✓

BR / Matemática / 6º ano（BNCC EF06MA01〜EF06MA34）— 生成スクリプトは `gen_br_matematica_6_*`（seed は 860NN、use で再利用する 5º・9º のモジュールの R は 869NN）。共通部品は br_9（unit に grade="6-ano"、bank（[(問, 答, [誤答])] から選ぶ問題関数）・tab・ntab を足した）。
5º の問題関数（figuras espaciais・poligonos・ampliacao・perimetro e area・medidas・probabilidade・tabelas e graficos）と 9º の graficos を use で再利用。5º perimetro-e-area の L 字の図の文字切れを直した。
トピック：arredondamento→numeros（numeros の out に primos）、mmc・operacoes-com-numeros→multiplicacao-e-divisao、retas→geometria、partilha→algebra-e-funcoes（adicao の out に partilha）
1. numeros-naturais-e-sistema-de-numeracao ✓ 2. operacoes-com-numeros-naturais ✓ 3. multiplos-divisores-e-numeros-primos ✓ 4. mmc-e-mdc ✓ 5. fracoes ✓ 6. operacoes-com-fracoes ✓ 7. numeros-decimais ✓
8. operacoes-com-decimais ✓ 9. arredondamento-e-estimativa ✓ 10. porcentagem ✓ 11. igualdade-e-partilha ✓ 12. plano-cartesiano ✓ 13. prismas-e-piramides ✓ 14. poligonos-triangulos-e-quadrilateros ✓
15. ampliacao-e-reducao ✓ 16. retas-paralelas-e-perpendiculares ✓ 17. grandezas-e-medidas ✓ 18. angulos ✓ 19. perimetro-e-area ✓ 20. probabilidade ✓ 21. tabelas-e-graficos ✓

BR / Matemática / 7º ano（BNCC EF07MA01〜EF07MA37）— 生成スクリプトは `gen_br_matematica_7_*`（seed は 870NN、use で再利用する 5º・6º・9º のモジュールの R は 879NN）。
9º の grandezas-proporcionais・angulos-e-retas-paralelas・poligonos-regulares・volume・graficos・pesquisa-amostral、6º の mmc-e-mdc・probabilidade、5º の volume を use で再利用。
トピック：circunferencia→geometria、algebrica・proporcionalidade-direta・^sequencias$→algebra-e-funcoes（numeros の out に ^sequencias$）、media→probabilidade-e-estatistica
1. multiplos-divisores-mmc-e-mdc ✓ 2. numeros-inteiros ✓ 3. operacoes-com-numeros-inteiros ✓ 4. fracoes-e-seus-significados ✓ 5. numeros-racionais ✓ 6. porcentagem-acrescimos-e-descontos ✓ 7. linguagem-algebrica-e-expressoes ✓
8. sequencias ✓ 9. equacoes-do-1-grau ✓ 10. proporcionalidade-direta-e-inversa ✓ 11. transformacoes-no-plano-cartesiano ✓ 12. angulos-e-retas-paralelas ✓ 13. triangulos ✓ 14. poligonos-e-angulos-internos ✓
15. circunferencia-e-comprimento ✓ 16. area-de-figuras-planas ✓ 17. volume-de-blocos-retangulares ✓ 18. probabilidade-e-frequencia ✓ 19. media-e-amplitude ✓ 20. graficos-de-setores-e-pesquisa ✓

BR / Matemática / 8º ano（BNCC EF08MA01〜EF08MA27）— 生成スクリプトは `gen_br_matematica_8_*`（seed は 880NN、use で再利用する 6º・7º・9º のモジュールの R は 889NN）。共通部品は br_9（unit に grade="8-ano"）。
use は問題関数だけを包むので、図の関数（9º volume の cil など）はモジュールを import して直接使う。histograma は graficos-e-classes-de-frequencia の histo、classes は「10 ⊢ 20」。
トピック：radiciacao→numeros、dizimas→fracoes-e-decimais、principio・tendencia→probabilidade-e-estatistica（media は (^|-)media(-|$)、mediatriz に当たらないように）、sequencias-recursivas→algebra-e-funcoes、transformacoes-geometricas・mediatriz→geometria、grandezas-e-medidas の out に tendencia
1. potencias-e-notacao-cientifica ✓ 2. radiciacao ✓ 3. principio-multiplicativo ✓ 4. porcentagens ✓ 5. dizimas-periodicas ✓ 6. expressoes-algebricas-e-polinomios ✓ 7. equacoes-com-duas-incognitas ✓
8. sistemas-de-equacoes ✓ 9. equacoes-do-2-grau-do-tipo-ax2-b ✓ 10. sequencias-recursivas-e-nao-recursivas ✓ 11. grandezas-proporcionais ✓ 12. congruencia-de-triangulos ✓ 13. mediatriz-bissetriz-e-construcoes ✓
14. transformacoes-geometricas ✓ 15. area-de-figuras-planas-e-do-circulo ✓ 16. volume-e-capacidade ✓ 17. probabilidade ✓ 18. graficos-e-classes-de-frequencia ✓ 19. medidas-de-tendencia-central ✓ 20. pesquisa-amostral ✓

BR / Matemática / Ensino Médio（BNCC EM13MAT101〜EM13MAT511。BNCC の EM は学年に分かれていないので、教科書の一般的な配分で 1ª〜3ª série に分ける）— grade `1-serie`・`2-serie`・`3-serie`（name「1ª série」…、sort 10〜12、unit.php で 15〜18 歳と educationalLevel「Ensino Médio」）。
生成スクリプトは `gen_br_matematica_em1_*`（2ª は em2、3ª は em3。seed は 910NN・920NN・930NN、use で再利用する 8º・9º のモジュールの R は 919NN・929NN・939NN）、共通部品は `tools/br_em.py`（br_9・br_common の上に curva（de_k10.kurve、数を 1.000 の形に）・R2（Fraction → R$ 1.234,56）・pc・sg・unit（grade を必ず渡す））。standard_code は EM13MAT のコード、standard_url は BNCC の PDF（EF と同じ）。
key_big・key_sub・faq は生の < >（q・c・e・body は &lt; &gt;）。トピック：funcao・progressao・sistemas-lineares・logaritmos・maximo-e-minimo→algebra-e-funcoes、grandezas-compostas→grandezas-e-medidas

BR / Matemática / 1ª série
1. notacao-cientifica-e-medidas ✓ 2. grandezas-compostas ✓ 3. funcoes-e-taxa-de-variacao ✓ 4. funcao-afim ✓ 5. funcao-quadratica ✓ 6. maximo-e-minimo-da-funcao-quadratica ✓ 7. funcoes-definidas-por-partes ✓
8. progressao-aritmetica ✓ 9. progressao-geometrica ✓ 10. funcao-exponencial ✓ 11. logaritmos ✓ 12. funcao-logaritmica ✓ 13. sistemas-lineares ✓ 14. tabelas-e-graficos-estatisticos ✓ 15. medidas-de-tendencia-central-e-dispersao ✓

BR / Matemática / 2ª série（br_em に tri_ret（直角三角形、直角は C）・tri（三辺から三角形）・pit（π の倍数）・trig（特別角の sen/cos/tg の文字列））。トピック trigonometria を足した（geometria に isometricas・cilindros・trigonometria-no・leis-dos-senos、grandezas-e-medidas に cilindros・superficies、probabilidade の principio は principio-multiplicativo|principio-fundamental に絞った（Cavalieri に当たらない））
1. trigonometria-no-triangulo-retangulo ✓ 2. leis-dos-senos-e-dos-cossenos ✓ 3. ciclo-trigonometrico-e-radianos ✓ 4. funcoes-seno-e-cosseno ✓ 5. transformacoes-isometricas-e-homotetias ✓ 6. areas-de-superficies ✓ 7. poligonos-regulares-e-ladrilhamentos ✓
8. prismas-e-piramides ✓ 9. cilindros-cones-e-esferas ✓ 10. volumes-e-principio-de-cavalieri ✓ 11. principio-fundamental-da-contagem ✓ 12. permutacoes-arranjos-e-combinacoes ✓ 13. probabilidade-e-espaco-amostral ✓ 14. probabilidade-condicional-e-eventos-sucessivos ✓

BR / Matemática / 3ª série（br_em に code（Python・アルゴリズムの <span class='code'>）・fluxo（フローチャートの SVG）。トピック matematica-financeira（juros・orcamento・financiamento・taxas-e-indices）を足した。probabilidade に correlacao・histograma・box-plot、grandezas-e-medidas に escalas。algoritmos・programacao はトピックなし。グラフの縦軸が 4 桁になるときは千単位にする（左が切れる））
1. juros-simples-e-compostos ✓ 2. orcamento-e-financiamentos ✓ 3. taxas-e-indices ✓ 4. modelos-com-funcoes ✓ 5. histograma-box-plot-e-ramo-e-folhas ✓ 6. pesquisa-amostral-e-relatorio ✓ 7. correlacao-e-reta-de-ajuste ✓
8. algoritmos-e-fluxogramas ✓ 9. introducao-a-programacao ✓ 10. escalas-e-projecoes-cartograficas ✓

BR / Matemática は 1º ano〜3ª série まで完了（EM13MAT のスキルはすべてどこかの単元に入っている）。次は GDP 順で次の国（juros, finanças, índices, modelos, box-plot, pesquisa amostral, regressão, algoritmos, programação, cartografia, polígonos regulares, riscos）

ES / Matemáticas（LOMLOE、Real Decreto 157/2022 の Educación Primaria の saberes básicos）— country `es`（name「España」、lang `es`、hreflang es-es、standard「LOMLOE」）、subject `matematicas`（Matemáticas）、grade `N-primaria`（name「4.º de Primaria」、N+5〜N+6 歳、unit.php）、A4。
生成スクリプトは `gen_es_matematicas_N_*`（seed は 44NNN：4.º は 44001〜）、共通部品は `tools/es_common.py`（num（4 桁はそのまま 4536、5 桁以上はノーブレークスペース 12 345。RAE）・dec・dz（コンマの小数）・eur（3,50 €、c=True で 45 céntimos）・hora（8:15）・dur（1 h 25 min）・pl・Kids（名前と ella/él）・ao・mcq（ES_WARN=1 で FILL）・bank・lesson（Cómo se hace → Ejemplo → Errores frecuentes）・make_unit（seo_title「Fracciones – 4.º de Primaria: fichas de matemáticas con soluciones」、standard_code「4.º de Primaria · Sentido numérico」）・letra（999 999 までの数詞、veintiún mil）・nomfrac（3/4 → tres cuartos）・図：recta（every は値の単位：every=5 * step）・bloques・tabla_valor（CM DM UM C D U）・tabla_decimal・grafico・dinero_svg・cuerpo_svg・reloj・vertical（筆算）・tira・circulo）と測定の部品 `tools/es_medida.py`（LON・MAS・CAP、conv・compound・comparar）。
スペイン語（スペイン）、tú で話しかける短い文。記号は × と :（割り算）、余りは「23 : 5 = 4 y resto 3」。時刻は「las tres y cuarto」「las cuatro menos veinte」、24 時間制は 17:30。単位は km hm dam m dm cm mm、kg g t、L dL cL mL。
domain は LOMLOE の sentidos（N Sentido numérico／M Sentido de la medida／E Sentido espacial／A Sentido algebraico／S Sentido estocástico）、standard_text は saberes básicos の要約、standard_url は BOE-A-2022-3296。角度・三角形・四角形の図は `gen_au_maths_y5_angles`（angle_fig・protractor_svg・tri_pts・shape_svg）を relabel で使う。
q・c・e の中の < > は &lt; &gt;。選択肢は必ず 4 つ（「<」「>」「=」の 3 択は文の比較にする）。同じ文の問題は重複扱いなので、数を問題文に入れる。
UI 文言は core.php の 'es'（js の桁区切りはノーブレークスペース）、トピックは topics.php の `topic_defs_es()`（numeros・suma-y-resta・multiplicacion-y-division・fracciones-y-decimales・problemas・magnitudes-y-medida・geometria・estadistica-y-probabilidad）、topic.php・topics.php に $es の文言

ES / Matemáticas / 4.º de Primaria（segundo ciclo の最後の学年。数は 999 999 まで、小数は centésimas まで）
1. numeros-de-hasta-seis-cifras ✓ 2. comparar-y-redondear-numeros ✓ 3. numeros-romanos ✓ 4. suma-y-resta ✓ 5. calculo-mental-y-estimacion ✓ 6. multiplicacion ✓ 7. division ✓
8. multiplos-y-divisores ✓ 9. problemas-de-dos-operaciones ✓ 10. fracciones ✓ 11. fracciones-equivalentes ✓ 12. numeros-decimales ✓ 13. suma-y-resta-de-decimales ✓
14. medidas-de-longitud ✓ 15. masa-y-capacidad ✓ 16. el-tiempo-y-el-reloj ✓ 17. el-dinero ✓ 18. angulos ✓ 19. triangulos-y-cuadrilateros ✓ 20. perimetro-y-area ✓
21. cuerpos-geometricos ✓ 22. simetria-y-coordenadas ✓ 23. patrones-e-igualdades ✓ 24. graficos-y-tablas ✓ 25. probabilidad ✓

ES / Matemáticas / 5.º・6.º de Primaria（tercer ciclo）— 生成スクリプトは `gen_es_matematicas_6_*` に `build(lv)`（lv = 5 または 6、seed は 40000 + 1000 × lv + 番号）、`gen_es_matematicas_5_*` は `build(5)` を呼ぶだけ（5.º だけの medida-del-tiempo、6.º だけの longitud-y-area-del-circulo は自前）。
共通部品は `tools/es_c3.py`（es_common の上に fq（Fraction → 分数の HTML、mixto=True で帯分数）・d（Fraction → コンマの小数、割り切れないと ValueError）・sg（−3）・W・M（neg=True の mcq））。es_common に letra_big（999 999 999 まで）、tabla_valor は 9 列（CMi DMi UMi …）。4.º の生成スクリプトの問題関数は es_common.use で R を入れ替えて再利用（triangulos-y-cuadrilateros・cuerpos-geometricos・probabilidad）。
範囲：5.º は 9 999 999・小数 3 桁・分母 10 まで・porcentajes は 10/20/25/50/75 %、6.º は 999 999 999・負の数・m.c.m./m.c.d.・分数の × ÷・π = 3,14・m³。
ページ上部（title ≤ 50 字・key_big ≤ 36 字・key_sub ≤ 50 字）は make_unit が assert で止める。トピックに algebra-y-proporcionalidad（patrones・ecuaciones・expresiones・proporcionalidad）を足した。potencias・jerarquia→numeros、area- は magnitudes-y-medida だけ
5.º: 1. numeros-grandes ✓ 2. numeros-enteros ✓ 3. potencias ✓ 4. multiplos-divisores-y-primos ✓ 5. jerarquia-de-las-operaciones ✓ 6. fracciones ✓ 7. operaciones-con-fracciones ✓ 8. numeros-decimales ✓ 9. operaciones-con-decimales ✓ 10. porcentajes ✓ 11. proporcionalidad ✓ 12. expresiones-y-ecuaciones ✓
13. medidas-de-longitud-masa-y-capacidad ✓ 14. medidas-de-superficie ✓ 15. angulos ✓ 16. poligonos-y-circulo ✓ 17. area-de-figuras-planas ✓ 19. cuerpos-y-volumen ✓ 20. coordenadas-y-movimientos ✓ 21. estadistica ✓ 22. probabilidad ✓ 23. medida-del-tiempo ✓
6.º: 1. numeros-grandes ✓ 2. numeros-enteros ✓ 3. potencias-y-raiz-cuadrada ✓ 4. multiplos-divisores-mcm-y-mcd ✓ 5. jerarquia-de-las-operaciones ✓ 6. fracciones ✓ 7. operaciones-con-fracciones ✓ 8. numeros-decimales ✓ 9. operaciones-con-decimales ✓ 10. porcentajes ✓ 11. proporcionalidad ✓ 12. expresiones-y-ecuaciones ✓
13. medidas-de-longitud-masa-y-capacidad ✓ 14. medidas-de-superficie ✓ 15. angulos ✓ 16. poligonos-y-circulo ✓ 17. area-de-figuras-planas ✓ 18. longitud-y-area-del-circulo ✓ 19. cuerpos-y-volumen ✓ 20. coordenadas-y-movimientos ✓ 21. estadistica ✓ 22. probabilidad ✓

ES / Matemáticas / 1.º・2.º・3.º de Primaria（primer ciclo と 3.º）— 1.º・2.º と共有する単元は `gen_es_matematicas_3_*` に `build(lv)`（lv = 1〜3、seed は 30000 + 1000 × lv + 番号）、`gen_es_matematicas_2_*`・`_1_*` は build を呼ぶだけ。
3.º は 4.º と同じ segundo ciclo なので、多くの単元は `tools/es_low.py` の `src(4.º の生成スクリプト名, seed, 関数名…, mx=9999, sin=(…), rep=[(古い文字, 新しい文字)])` で 4.º の問題関数を数の上限・語の除外・文字の置き換え付きで再利用し、`unit(lv, slug, sort, …, spec, seed, pic)` で作る（4.º A → 3.º A など）。
絵は `tools/es_pics.py`（k_pics の絵にスペイン語の aria-label：COSAS（名詞と性）・cuantos・cosas、fila・disperso・marco10・dados・dos_grupos・tachados・torres・lapices・caja・regletas・salto・grupos・matriz・plato）。範囲：1.º は 99 まで（計算は 20 まで）、2.º は 999 まで（かけ算は 2・3・4・5・10 の段）、3.º は 9999 まで。
トピック：estadistica-y-probabilidad の out に tablas-de-multiplicar
3.º: 1. numeros-hasta-9999 ✓ 2. comparar-ordenar-y-redondear ✓ 3. suma-y-resta ✓ 4. calculo-mental ✓ 5. tablas-de-multiplicar ✓ 6. multiplicacion ✓ 7. division ✓ 8. problemas ✓ 9. fracciones ✓ 10. patrones-e-igualdades ✓
11. medidas-de-longitud ✓ 12. masa-y-capacidad ✓ 13. el-reloj-y-el-calendario ✓ 14. el-dinero ✓ 15. perimetro ✓ 16. rectas-y-angulos ✓ 17. poligonos ✓ 18. cuerpos-geometricos ✓ 19. orientacion-y-simetria ✓ 20. graficos-y-tablas ✓ 21. probabilidad ✓

2.º・1.º だけの単元は `gen_es_matematicas_2_*`（build(lv)、lv = 1・2）、`gen_es_matematicas_1_*` は build(1) を呼ぶだけ。2.º の probabilidad・orientación・gráficos は es_low.src で 4.º を再利用（rep で 4.º → 2.º）。
絵と名詞を合わせる（problemas の DIBUJO：canicas→ball など。合う絵がなければ絵なし）。トピック：dobles・repartos→multiplicacion-y-division、mitad-tercio→fracciones-y-decimales、monedas・medir→magnitudes-y-medida（numeros の out に medir）、posiciones・orientacion→geometria、seguro-posible→estadistica-y-probabilidad
2.º: 1. numeros-hasta-999 ✓ 2. comparar-y-ordenar-numeros ✓ 3. suma-y-resta-con-llevadas ✓ 4. calculo-mental ✓ 5. la-multiplicacion ✓ 6. repartos ✓ 7. problemas ✓ 8. mitad-tercio-y-cuarto ✓ 9. patrones-y-series ✓
11. longitud-masa-y-capacidad ✓ 12. el-reloj-y-el-calendario ✓ 13. el-dinero ✓ 14. figuras-planas ✓ 15. cuerpos-geometricos ✓ 16. orientacion-en-el-espacio ✓ 17. graficos-y-tablas ✓ 18. seguro-posible-o-imposible ✓
1.º: 1. numeros-hasta-99 ✓ 2. comparar-y-ordenar-numeros ✓ 3. sumas-y-restas-hasta-20 ✓ 4. sumas-y-restas-hasta-99 ✓ 5. problemas ✓ 6. dobles-y-mitades ✓ 7. patrones-y-series ✓ 8. medir-y-comparar ✓
9. el-reloj ✓ 10. monedas-y-billetes ✓ 11. figuras-planas ✓ 12. cuerpos-geometricos ✓ 13. posiciones ✓ 14. recuento-y-graficos ✓

ES / Matemáticas / ESO（Real Decreto 217/2022。1.º〜3.º と 4.º の saberes básicos を教科書の一般的な配分で学年に分ける）— grade `1-eso`〜`4-eso`（name「1.º de ESO」、sort 7〜10、unit.php で 12〜16 歳と educationalLevel「Educación Secundaria Obligatoria」）。standard_url は BOE-A-2022-4975（es_common.STD_URL_ESO）。
生成スクリプトは `gen_es_matematicas_{1,2,3,4}eso_*`、共通部品は `tools/es_eso.py`（es_c3 の上に E・expr・poly・P2・par・sup・nz・rq・raiz（2√3）・sol（x₁ = …, x₂ = …）・kosy・kurve・figure（スペイン語のラベル）・L・tabla・unit(lv, R, slug, dom, …, sort)・use_（他学年の問題関数を R を入れ替えて使い、× を · にする））。
ESO の掛け算は「·」、負の数は「−」、小数の並びは「; 」で区切る（コンマの小数と紛れないように）。周期小数は `<span class='ov'>3</span>`、連立は `<span class='sys'>…<br>…</span>`。数え上げは C<sub>n,k</sub>・V<sub>n,k</sub>。π は 3,14。
いくつかの学年で同じ分野の単元は、一番下の学年のファイルに build(lv) を書き、ほかの学年はラッパー（`from gen_es_matematicas_2eso_potencias import build; build(4)`）。seed は 47000（1.º）・48000（2.º）・49000（3.º）・50000（4.º）＋番号、共有ファイルは基準の seed ＋ (lv − 基準の学年) × 1000。
トピック：funciones（Funciones）を足した。divisibilidad→multiplicacion-y-division、radicales・logaritmos→numeros、algebraico・polinomios・inecuaciones・sucesiones→algebra-y-proporcionalidad、pitagoras・semejanza・trigonometria・movimientos・analitica・espacio→geometria、combinatoria→estadistica-y-probabilidad。poligonos-y-areas は geometria だけ、areas-y-volumenes-de-cuerpos は magnitudes-y-medida だけ
1.º: 1. divisibilidad ✓ 2. numeros-enteros ✓ 3. potencias-y-raices ✓ 4. fracciones ✓ 5. numeros-decimales ✓ 6. proporcionalidad-y-porcentajes ✓ 7. lenguaje-algebraico ✓ 8. ecuaciones-de-primer-grado ✓ 9. coordenadas-y-graficas ✓ 10. rectas-y-angulos ✓ 11. poligonos-y-areas ✓ 12. circunferencia-y-circulo ✓ 13. estadistica ✓ 14. probabilidad ✓
2.º: 1. fracciones-y-decimales ✓ 2. potencias-y-notacion-cientifica ✓ 3. proporcionalidad-directa-e-inversa ✓ 4. porcentajes ✓ 5. polinomios-e-identidades-notables ✓ 6. ecuaciones-de-primer-y-segundo-grado ✓ 7. sistemas-de-ecuaciones ✓ 8. funciones-lineales ✓ 9. teorema-de-pitagoras ✓ 10. semejanza-y-teorema-de-tales ✓ 11. areas-y-volumenes-de-cuerpos ✓ 12. estadistica ✓ 13. probabilidad ✓
3.º: 1. numeros-racionales-e-irracionales ✓ 2. potencias-y-radicales ✓ 3. sucesiones-y-progresiones ✓ 4. polinomios-y-ruffini ✓ 5. ecuaciones-de-segundo-grado ✓ 6. sistemas-de-ecuaciones ✓ 7. funciones-y-sus-propiedades ✓ 8. funciones-lineales-y-cuadraticas ✓ 9. movimientos-en-el-plano ✓ 10. geometria-del-espacio ✓ 11. estadistica ✓ 12. probabilidad ✓
4.º: 1. numeros-reales-e-intervalos ✓ 2. radicales-y-logaritmos ✓ 3. polinomios-y-fracciones-algebraicas ✓ 4. ecuaciones-y-sistemas ✓ 5. inecuaciones ✓ 6. semejanza ✓ 7. trigonometria ✓ 8. geometria-analitica ✓ 9. funciones-elementales ✓ 10. porcentajes-e-interes-compuesto ✓ 11. estadistica-bidimensional ✓ 12. combinatoria ✓ 13. probabilidad ✓

ES / Matemáticas / Bachillerato（Real Decreto 243/2022、Bachillerato de Ciencias y Tecnología の Matemáticas I・II）— grade `1-bachillerato`・`2-bachillerato`（name「1.º de Bachillerato」、sort 11・12、unit.php で 16〜18 歳と educationalLevel「Bachillerato」）。standard_url は BOE-A-2022-5521（es_common.STD_URL_BACH）、standard_code は「Matemáticas I · Sentido algebraico」形式。
生成スクリプトは `gen_es_matematicas_{1,2}bach_*`（seed は 51000＋番号・52000＋番号）、共通部品は `tools/es_bach.py`（es_eso の上に unit（grade を -bachillerato に）・r2（四捨五入、コンマ）・nf・mat・det_h（行列と行列式、ws.css の .mx）・V・pi_txt・det2・det3・mmul・tr・W）と `tools/es_espacio.py`（空間の V・add・esc・cruz・mod2・plano・param・continua・simp）。
límites・derivadas・aplicaciones de las derivadas は 1.º の生成スクリプトに build(lv) を書き、2.º はラッパー（2.º は L'Hôpital・Bolzano・curvatura・Rolle などを足す）。distribución binomial・normal は gen_es_matematicas_2bach_distribuciones.py の build(kind)。
確率の選択肢は 0〜1 の外を Wp で落とす。「y = x² y y = 3x」のように接続詞の y と変数の y が並ぶ文は「la parábola y = x² y la recta y = 3x」「r: … y s: …」と書く。
トピック：analisis（Límites, derivadas e integrales）を足した。matrices・determinantes・gauss→algebra-y-proporcionalidad、vectores・conicas・triangulos・planos・distancias→geometria、distribucion→estadistica-y-probabilidad、magnitudes-y-medida の out に integrales
1.º（Matemáticas I）: 1. numeros-reales-y-logaritmos ✓ 2. numeros-complejos ✓ 3. ecuaciones-e-inecuaciones ✓ 4. sistemas-metodo-de-gauss ✓ 5. trigonometria ✓ 6. resolucion-de-triangulos ✓ 7. vectores-en-el-plano ✓ 8. geometria-analitica ✓ 9. lugares-geometricos-y-conicas ✓ 10. funciones ✓ 11. limites-y-continuidad ✓ 12. derivadas ✓ 13. aplicaciones-de-las-derivadas ✓ 14. estadistica-bidimensional ✓
2.º（Matemáticas II、PAU）: 1. matrices ✓ 2. determinantes ✓ 3. sistemas-de-ecuaciones-lineales ✓ 4. vectores-en-el-espacio ✓ 5. rectas-y-planos-en-el-espacio ✓ 6. posiciones-angulos-y-distancias ✓ 7. limites-y-continuidad ✓ 8. derivadas ✓ 9. aplicaciones-de-las-derivadas ✓ 10. integrales-indefinidas ✓ 11. integrales-definidas-y-areas ✓ 12. probabilidad ✓ 13. distribucion-binomial ✓ 14. distribucion-normal ✓

ES / Matemáticas Aplicadas a las Ciencias Sociales I・II（Real Decreto 243/2022、Bachillerato de Humanidades y Ciencias Sociales）— grade `1-bachillerato-ccss`・`2-bachillerato-ccss`（name「1.º de Bachillerato CCSS」、sort 13・14、unit.php で 16〜18 歳）。standard_code は「Matemáticas Aplicadas a las CC. SS. I · Sentido numérico」、standard_url は BOE-A-2022-5521。
生成スクリプトは `gen_es_matematicas_{1,2}ccss_*`（seed は 53000＋番号・54000＋番号、use_ で再利用するモジュールは 532xx・541xx・542xx・543xx）、共通部品は `tools/es_ccss.py`（es_bach の上に unit・eu（12 345,60 €）・pc（3,5 %）・dd・phi・Z_CRIT）。
多くは Matemáticas I・II・3.º ESO の問題関数を use_ で再利用し、社会科学の場面（利子、税、需要と供給、限界費用、調査の分割表）の問題を足す。use_ で 1.º CCSS のモジュールを使うときは、先にそのモジュールを import してから、その中で使う 1bach/2bach のモジュールを自分の seed で use_ する（後から import すると R が戻される）。
自前: aritmetica-mercantil（IVA 21 %、TAE、préstamo）、programacion-lineal（region() で整数の頂点、pic() で可行領域の SVG）、muestreo、intervalos-de-confianza（z = 1,645／1,96／2,575、E を先に丸めてから区間）。s_contingencia（1.º CCSS probabilidad）は 2.º でも使う
1.º CCSS: 1. aritmetica-mercantil ✓ 2. numeros-reales-y-logaritmos ✓ 3. ecuaciones-e-inecuaciones ✓ 4. sistemas-de-ecuaciones ✓ 5. funciones ✓ 6. limites-y-continuidad ✓ 7. derivadas ✓ 8. estadistica-bidimensional ✓ 9. probabilidad ✓ 10. distribuciones-binomial-y-normal ✓
2.º CCSS（PAU）: 1. matrices ✓ 2. sistemas-de-ecuaciones-lineales ✓ 3. programacion-lineal ✓ 4. limites-y-continuidad ✓ 5. derivadas-y-aplicaciones ✓ 6. integrales ✓ 7. probabilidad ✓ 8. muestreo-y-distribucion-de-medias ✓ 9. intervalos-de-confianza ✓
トピック：mercantil→fracciones-y-decimales、programacion-lineal→algebra-y-proporcionalidad、muestreo・intervalos-de-confianza→estadistica-y-probabilidad

ES / Matemáticas は 1.º de Primaria〜2.º de Bachillerato（Ciencias y Tecnología と CCSS）まで完了。次は GDP 順で次の国（メキシコ）

MX / Matemáticas（SEP、Plan de Estudio 2022・Nueva Escuela Mexicana、Programa sintético 2024。算数は Saberes y Pensamiento Científico の中の contenidos）— country `mx`（name「México」、lang `es-MX`、hreflang es-mx、standard「NEM」、paper letter＝「tamaño carta」）、subject `matematicas`、grade `N-primaria`（name「3.er grado de primaria」、N+5〜N+6 歳、unit.php）。
生成スクリプトは `gen_mx_matematicas_N_*`（seed は 63NNN）、共通部品は `tools/mx_common.py`（num（SEP と同じく 1 000 以上はノーブレークスペース区切り）・dec（小数は点 2.5）・peso（$25、$3.50、50 centavos）・hora_letra（「cuarto para las cuatro」「diez para las dos」）・Kids（メキシコの名前）・dinero_svg（50¢・$1・$2・$5・$10・$20 硬貨、$20〜$1 000 札）・make_unit／unit（standard_code「Fase 4, 3.er grado · Suma y resta, su relación como operaciones inversas」、standard_url は Programa sintético Fase 4 の PDF、domain は contenido の短い名前））。
スペインの生成スクリプトの問題関数を `src(モジュール名, seed, *関数名, lv=, mx_=最大の数, sin_=, extra=, patch=)` で再利用する。src は mx_text() で €→$・céntimos→centavos・小数のコンマ→点・4 桁の区切り・「:」→「÷」・resto→residuo・語（zumo→jugo、autobús→camión、agujas→manecillas、gráfico→gráfica、colegio→escuela、スペインの地名→メキシコの都市）を直し、LEAKS・LEAK_RE（「las cuatro menos cuarto」・vosotros・tarta など）が残る問題は落とす。sin_ は q の HTML も見る（「cL」は class に当たる）ので、単位の除外は extra に正規表現で書く。patch={"dicho": hora_letra} で時刻の言い方をメキシコ式に。
年（nació・año・cumple を含む問題の 1950〜2050）は区切らない。トピックは topic_defs_es() を共用（blurb_mx あり）。core.php の T・J に 'es-MX'（Grados、Respuestas、Encierra en un círculo、El mejor de México）

MX / Matemáticas / 3.er grado de primaria（Fase 4。9 999 まで、足し算は 3 桁、かけ算の積は 3 桁、わり算は 2 桁 ÷ 1 桁、分数は 2・4・8・16）
1. numeros-hasta-9999 ✓ 2. comparar-y-ordenar-numeros ✓ 3. suma-y-resta ✓ 4. calculo-mental ✓ 5. tablas-de-multiplicar ✓ 6. multiplicacion ✓ 7. division ✓ 8. problemas ✓ 9. fracciones ✓
10. cuerpos-geometricos ✓ 11. figuras-geometricas ✓ 12. medidas-de-longitud ✓ 13. masa-y-capacidad ✓ 14. perimetro ✓ 15. el-reloj-y-el-tiempo ✓ 16. el-dinero ✓ 17. tablas-y-graficas ✓ 18. sucesiones-y-patrones ✓

MX / Matemáticas / 4.º grado de primaria（Fase 4。99 999 まで、ordinales は vigésimo まで、かけ算は 3 桁 × 2 桁、わり算は 3 桁 ÷ 1・2 桁、分数は tercios・quintos・sextos・novenos・décimos、小数は centésimos まで）— 生成スクリプトは `gen_mx_matematicas_4_*`（seed は 640NN、ES 4.º の再利用は 642NN、ES 5.º（ES6 の build を lv=5）は 643NN、自前の R は 641NN）。
mx_common の WORDS で décimas→décimos・centésimas→centésimos、coma debajo de coma→punto debajo de punto、hucha→alcancía、ortoedro→prisma rectangular、valla→cerca、baldosa→loseta、forma compleja→con dos unidades、ha recorrido→recorrió などの完了形も直す。年（año・nació を含む問題の 1000〜2100）は区切らない。
src の filter は ES の書式（小数はコンマ）の文に効くので、小数の正規表現は [.,] にする。答えと同じ値の分数の誤答は落とす（suma-y-resta-de-fracciones の mcq）
1. numeros-hasta-99999 ✓ 2. comparar-y-redondear-numeros ✓ 3. suma-y-resta ✓ 4. multiplicacion ✓ 5. division ✓ 6. dobles-triples-y-mitades ✓ 7. problemas ✓ 8. fracciones ✓ 9. fracciones-equivalentes ✓
10. numeros-decimales ✓ 11. suma-y-resta-de-decimales ✓ 12. suma-y-resta-de-fracciones ✓ 13. longitud-masa-y-capacidad ✓ 14. el-tiempo ✓ 15. perimetro-y-area ✓ 16. prismas-y-piramides ✓ 17. cuadrilateros ✓ 18. tablas-y-graficas ✓

MX / Matemáticas / 5.º・6.º grado de primaria（Fase 5、STD_URL は 2024/08/6.pdf。CONT の Fase 5 の内容: Q Relaciones de proporcionalidad、U Ubicación espacial、L5 Medición de la longitud, masa y capacidad、V Perímetro, área y noción de volumen、B Nociones de probabilidad）— 生成スクリプトは `gen_mx_matematicas_5_*`・`gen_mx_matematicas_6_*`（seed は 650NN・660NN、ES 6.º の build を lv=5 / lv=6 で再利用するのは 653NN・663NN、ES 4.º は 652NN・662NN、自前の R は 651NN・661NN）。
ES6 の numeros_grandes は LV ではなく D（桁数）を使うので src の patch={"D": 9}。mx_common.mx_text は「 : 」（数・語・かっこの前後に空白）を ÷ に、「escala 1 : 100」を 1:100 に直す。4 桁の数は小数点の前でも区切る（1 133.54）
6.º の numeración maya は自前の SVG（maya_svg：punto・raya・caracol、下から上へ 1・20・400）。plano-cartesiano は自前の第 1 象限の SVG（data-pf='lg'）
5.º: 1. numeros-hasta-cientos-de-millones ✓ 2. multiplicacion-y-division ✓ 3. numeros-decimales ✓ 4. operaciones-con-decimales ✓ 5. fracciones ✓ 6. suma-y-resta-de-fracciones ✓ 7. multiplicacion-de-fracciones-por-un-natural ✓ 8. proporcionalidad ✓
9. porcentajes ✓ 10. longitud-masa-y-capacidad ✓ 11. perimetro-y-area ✓ 12. volumen ✓ 13. angulos ✓ 14. poligonos-y-circulo ✓ 15. tablas-y-graficas ✓ 16. probabilidad ✓
6.º: 1. sistemas-de-numeracion ✓ 2. fracciones-y-decimales ✓ 3. suma-y-resta-de-fracciones ✓ 4. operaciones-con-decimales ✓ 5. division-de-fracciones-entre-naturales ✓ 6. proporcionalidad ✓ 7. porcentajes ✓ 8. circunferencia-y-pi ✓
9. poligonos-regulares ✓ 10. plano-cartesiano ✓ 11. perimetro-y-area ✓ 12. volumen ✓ 13. graficas-circulares ✓ 14. media-moda-y-rango ✓ 15. probabilidad ✓

MX / Matemáticas / 1.er・2.º grado de primaria（Fase 3、STD_URL は 2024/06/Programa_Sintetico_Fase_3.pdf。CONT に S3・P3。1.º は 100 まで（計算は 20 まで、2 桁は繰り上がりなし）、かけ算は答え 10 まで。2.º は 1 000 まで、かけ算・わり算は 10 未満。標準単位（cm・kg・L）とお金はなし）— 1.º・2.º で共有する単元は `gen_mx_matematicas_1_*` に `build(lv)`（seed は 60000 + 1000 × lv + 番号、ES の再利用は 6x9xx）、`gen_mx_matematicas_2_*` はラッパー。共通部品は `tools/mx_12.py`（BIG（src の mx_ に渡す。ES の lim は SVG の数字を数えて落とすので、数の範囲は q_le・all_le で絞る）・std_units（標準単位を落とす）・calendario_svg・s_calendario・s_ayer・s_iguales）。
mx_common の WORDS で palmo→cuarta、octógono→octágono、STOP→ALTO、recuento→conteo。SVG の aria-label の gráfico も gráfica に
1.º: 1. numeros-hasta-100 ✓ 2. comparar-y-ordenar-numeros ✓ 3. sucesiones-y-patrones ✓ 4. sumas-y-restas-hasta-20 ✓ 5. calculo-mental ✓ 6. problemas-de-suma-y-resta ✓ 7. sumas-iguales-y-multiplicacion ✓ 8. cuerpos-geometricos ✓ 9. figuras-geometricas ✓ 10. longitud-y-masa ✓ 11. dias-semanas-y-meses ✓ 12. tablas-y-pictogramas ✓
2.º: 1. numeros-hasta-1000 ✓ 2. comparar-y-ordenar-numeros ✓ 3. sucesiones-y-patrones ✓ 4. suma-y-resta ✓ 5. calculo-mental ✓ 6. problemas-de-suma-y-resta ✓ 7. multiplicacion ✓ 8. reparto-y-division ✓ 9. dobles-y-mitades ✓ 10. figuras-geometricas ✓ 11. longitud-masa-y-capacidad ✓ 12. calendario ✓ 13. tablas-y-pictogramas ✓
トピック：calendario・dias-semanas→magnitudes-y-medida、pictogramas→estadistica-y-probabilidad

MX / Matemáticas / 1.er grado de secundaria（Fase 6、STD_URL は 2024/08/7.pdf。CONT は 6FD・6PN・6OP・6RP・6IA・6EC・6FU・6RA・6CF・6CC・6ME・6OR・6TC・6AZ（Fase 6 の 14 contenidos）。grade `1-secundaria`（sort 7、unit.php で 12〜13 歳と educationalLevel「Educación secundaria」）。lv=7（8・9 は 2.º・3.º）
生成スクリプトは `gen_mx_matematicas_1s_*`（seed は 670NN、ES の再利用は 673NN〜675NN）、自前の問題は `tools/mx_s1.py`（setup(R) してから使う。fd_*・pn_context・ec_problem・pc_problem（IVA 16 %、メキシコの値段）・fu_table・fu_graph・ra_notacion・ra_distancia・cf_construccion・cc_rectas・ingles（yarda・pulgada・galón・onza・libra）・cuerpos・circular・sc_figuras・sc_contexto・az_compara。種類を引数で選べる：S.cuerpos("cvAp")）。
ES の問題関数は src() で再利用。スペインの値段は pesos にすると不自然なので extra=(nomoney,) で落とす（nomoney は € も見る）。src は ES の関数の ValueError・AssertionError も None にする。ESO の「·」は「×」に、m.c.d.→MCD、m.c.m.→mcm、選択肢の「-3」→「−3」。確率のコインは rep で cara/cruz→águila/sol（WORDS に入れると cuerpos の caras まで変わる）
1. numeros-con-signo ✓ 2. operaciones-con-numeros-con-signo ✓ 3. fracciones-y-decimales ✓ 4. operaciones-con-fracciones-y-decimales ✓ 5. mcd-y-mcm ✓ 6. sucesiones-aritmeticas ✓ 7. lenguaje-algebraico ✓
8. ecuaciones-lineales ✓ 9. problemas-con-ecuaciones ✓ 10. porcentajes ✓ 11. proporcionalidad ✓ 12. rectas-y-angulos ✓ 13. construcciones-con-regla-y-compas ✓ 14. cuerpos-geometricos ✓
15. rectas-notables-de-la-circunferencia ✓ 16. perimetro-y-area-de-poligonos ✓ 17. perimetro-y-area-del-circulo ✓ 18. conversion-de-unidades ✓ 19. tablas-y-graficas ✓ 20. frecuencias-y-medidas-de-tendencia-central ✓ 21. probabilidad ✓
トピック：construcciones→geometria、conversion-de-unidades→magnitudes-y-medida、mcd-y-mcm→multiplicacion-y-division、tendencia-central→estadistica-y-probabilidad（magnitudes の out）、geometria の out に perimetro-y-area

MX / Matemáticas / 2.º・3.er grado de secundaria（Fase 6。grade `2-secundaria`（sort 8）・`3-secundaria`（sort 9）、lv=8・9）— 生成スクリプトは `gen_mx_matematicas_2s_*`（seed 681NN、ES は 683NN〜684NN）・`gen_mx_matematicas_3s_*`（seed 691NN、ES は 693NN〜694NN）、自前の問題は `tools/mx_s2.py`（setup(R)。rn_recta・prop_ops・alg_figuras・desig・prop_inv・ang_cruce・notables・triangulos・circ_ang・distancias・graf_linea・histograma・prob2・jerarquia・seq_cuad・alg_vol・reparto・variacion・poligonos・solidos・esfera・compuestas・dispersion・prob3・ec2_problema・trig_calc。種類を引数で選ぶ）。
mix の重複チェックは単元全体で共有なので、同じ問題関数を複数のセットで使うときは合計数がその関数の作れる問題数を超えないようにする。ES の因数分解は答えと同じ式を順番違いで誤答にすることがあるので extra=(S.nocommute,)。mx_item は選択肢の「1x」を「x」に直す。三角比は 0〜90° だけ（tg→tan）
2.º: 1. numeros-con-signo-en-la-recta ✓ 2. propiedades-de-las-operaciones ✓ 3. potencias-y-raiz-cuadrada ✓ 4. notacion-cientifica ✓ 5. expresiones-algebraicas-de-perimetros-y-areas ✓ 6. operaciones-con-polinomios ✓ 7. desigualdades ✓ 8. sistemas-de-ecuaciones ✓ 9. proporcionalidad-directa-e-inversa ✓
10. funciones-lineales ✓ 11. angulos-entre-rectas ✓ 12. rectas-y-puntos-notables-del-triangulo ✓ 13. triangulos-y-cuadrilateros ✓ 14. angulos-en-la-circunferencia ✓ 15. distancias-y-desigualdad-del-triangulo ✓ 16. histogramas-y-graficas-de-linea ✓ 17. media-mediana-moda-y-rango ✓ 18. probabilidad-de-eventos ✓
3.º: 1. jerarquia-de-operaciones ✓ 2. sucesiones-cuadraticas ✓ 3. productos-notables-y-factorizacion ✓ 4. areas-y-volumenes-con-expresiones-algebraicas ✓ 5. ecuaciones-cuadraticas ✓ 6. problemas-con-ecuaciones-cuadraticas ✓ 7. variacion-lineal-cuadratica-e-inversa ✓ 8. reparto-proporcional ✓ 9. poligonos-regulares-y-teselados ✓ 10. congruencia-y-semejanza-de-triangulos ✓
11. solidos-de-revolucion-y-desarrollos-planos ✓ 12. volumen-de-prismas-piramides-y-cilindros ✓ 13. esfera-cono-y-cilindro ✓ 14. perimetro-y-area-de-figuras-compuestas ✓ 15. teorema-de-pitagoras ✓ 16. razones-trigonometricas ✓ 17. interpretacion-de-graficas ✓ 18. medidas-de-dispersion ✓ 19. eventos-independientes-y-juegos-justos ✓
トピック（topic_defs_es）：notacion-cientifica・propiedades-de-las-operaciones→numeros、desigualdades・productos-notables・factorizacion・reparto-proporcional→algebra、variacion-→funciones、esfera・trigonometric→geometria、volumen-de-→magnitudes（geometria の out）、histogramas・interpretacion-de-graficas・eventos・dispersion→estadistica（magnitudes の out に con-expresiones・expresiones-algebraicas・dispersion）

MX / Matemáticas / Bachillerato（MCCEMS、Pensamiento Matemático の progresiones de aprendizaje（SEP 2023）と DGB の Temas Selectos de Matemáticas（2024））— grade は科目ごと：`pensamiento-matematico-1`（sort 10、1.er semestre）・`-2`（11）・`-3`（12）・`temas-selectos-1`（13）・`temas-selectos-2`（14）。lv = 10〜14（mx_common.BACH に名前・URL）。
1 単元 = 1 progresión。unit の cont は (グループ, progresión の番号, 名前) のタプルで、standard_code は「Pensamiento Matemático I · Progresión 4: Técnicas de conteo」。unit.php で 15〜18 歳と educationalLevel「Educación media superior (bachillerato)」。
生成スクリプトは `gen_mx_matematicas_pm1_*`（seed は 1001NN、ES の再利用は 1003NN）、自前の問題は `tools/mx_pm1.py`（setup(R)。p1〜p15 に種類を渡す：S.p13("sd")）。bank 型の問題は文が同じだと重複扱いなので、数や場面を文に入れる
Pensamiento Matemático I: 1. variabilidad-y-toma-de-decisiones ✓ 2. probabilidad-frecuencial ✓ 3. probabilidad-teorica ✓ 4. tecnicas-de-conteo ✓ 5. probabilidad-condicional-y-teorema-de-bayes ✓ 6. tipos-de-variables ✓ 7. graficas-estadisticas ✓ 8. tablas-de-doble-entrada ✓ 9. correlacion-y-recta-de-ajuste ✓ 10. valores-atipicos-y-paradoja-de-simpson ✓ 11. muestreo ✓ 12. estudios-observacionales-y-experimentos ✓ 13. medidas-de-tendencia-central-y-dispersion ✓ 14. distribucion-normal ✓ 15. prueba-de-hipotesis ✓
Pensamiento Matemático II（seed 1101NN・ES 1103NN、自前は `tools/mx_pm2.py` の lp1・lp6・lp8・lp10・lp11・lp12。ES の programación lineal のガナンシアは ×100 してペソに）: 1. lenguaje-natural-y-lenguaje-matematico ✓ 2. lenguaje-algebraico-y-productos-notables ✓ 3. modelacion-algebraica ✓ 4. divisibilidad-y-numeros-primos ✓ 5. mcd-y-mcm ✓ 6. numeros-reales ✓ 7. proporcionalidad-y-porcentajes ✓ 8. matematica-financiera ✓ 9. areas ✓ 10. pitagoras-congruencia-y-semejanza ✓ 11. geometria-analitica ✓ 12. funciones-lineales-cuadraticas-y-polinomiales ✓ 13. sistemas-de-ecuaciones-lineales ✓ 14. programacion-lineal ✓
Pensamiento Matemático III（seed 1201NN・ES 1203NN、自前は `tools/mx_pm3.py` の q1〜q15。ES の 1bach límites・derivadas・aplicaciones は lv=1）: 1. origen-del-calculo ✓ 2. recta-tangente ✓ 3. modelacion-con-funciones ✓ 4. analisis-grafico-de-funciones ✓ 5. limites ✓ 6. continuidad ✓ 7. la-derivada ✓ 8. reglas-de-derivacion ✓ 9. razon-de-cambio-instantanea ✓ 10. analisis-de-funciones-con-derivadas ✓ 11. optimizacion ✓ 12. funciones-exponenciales-y-logaritmicas ✓ 13. funciones-trigonometricas ✓ 14. modelacion-con-ecuaciones-diferenciales ✓ 15. teorema-fundamental-del-calculo ✓
Temas Selectos de Matemáticas I（4.º semestre、seed 1301NN・ES 1303NN、自前は `tools/mx_tsm.py` の t1〜t9）: 1. geometria-y-razones-trigonometricas ✓ 2. leyes-de-senos-y-cosenos ✓ 3. geometria-euclidiana-y-no-euclidiana ✓ 4. rectas-y-sistemas-de-ecuaciones ✓ 5. parabola ✓ 6. circunferencia ✓ 7. elipse ✓ 8. ecuacion-general-de-segundo-grado ✓ 9. fractales ✓
Temas Selectos de Matemáticas II（6.º semestre、seed 1401NN・ES 1403NN、自前は mx_tsm の u1〜u7 と mx_pm3）: 1. composicion-y-sistemas-dinamicos ✓ 2. sucesiones-y-series ✓ 3. sumas-de-riemann ✓ 4. integral-indefinida ✓ 5. integral-definida-y-teorema-fundamental ✓ 6. ecuaciones-diferenciales ✓ 7. metodos-numericos ✓
bachillerato の make_unit は自前の問題の 4 桁以上の数も nums_mx で 1 000 区切りにする（「en 2015」などの年は除く）。src の rep は ES の原文（mx_text の前）に効く
MX / Matemáticas / Preescolar（3.er grado de preescolar、Fase 2、STD_URL は 2024/08/3.pdf。5〜6歳。grade `preescolar`（sort 0、lv=0）。CONT は P0N Números・P0E Espacio y formas・P0M Medidas・P0C Clasificación y datos）— 10 まで（数えるのは 20 まで）。とても短い文、ほぼ全問に絵。
生成スクリプトは `gen_mx_matematicas_pre_*`（build(slug) を呼ぶだけ）、単元の定義は `tools/mx_pre_units.py`（spec(slug)。ES 2.º の問題関数は es(mod, *names, n=上限) で lv=1・all_le(n) 付きで再利用、seed は 59900＋モジュール名）、自前の問題は `tools/mx_pre.py`（setup(R)。contar・palabra・antes_despues・serie・salta・comparar・ordinal・ordinal_carrera・historia・descomponer・repartir・dinero・tiempo・medir・clasificar。種類を引数で選ぶ）。
mx_common の単数の修正に canica・paleta・lápiz など。unit.php で educationalLevel「Educación preescolar」
1. contar-hasta-10 ✓ 2. numeros-hasta-el-20 ✓ 3. comparar-colecciones ✓ 4. numeros-ordinales ✓ 5. agregar-y-quitar ✓ 6. separar-y-repartir ✓ 7. monedas-y-billetes ✓ 8. posiciones-y-recorridos ✓ 9. figuras-y-cuerpos ✓ 10. patrones ✓ 11. longitud-peso-y-capacidad ✓ 12. el-tiempo ✓ 13. clasificar-y-registrar-datos ✓
トピック：contar-hasta→numeros、agregar-y-quitar→suma-y-resta、separar-y-repartir→multiplicacion-y-division、clasificar-y-registrar→estadistica-y-probabilidad

MX / Matemáticas は preescolar・primaria・secundaria・bachillerato（Pensamiento Matemático I〜III、Temas Selectos I・II）まで完了。次は GDP 順で次の国

KR / Math（2022 개정 수학과 교육과정。初等 3〜4学年は 2025 年度、5〜6 学年は 2026 年度から）— country `kr`（name「대한민국」、lang `ko`、hreflang ko-kr、standard「2022 개정 교육과정」）、subject `math`（수학）、grade `grade-N`（name「초등 3학년」、unit.php の年齢は US と同じ）、A4。
生成スクリプトは `gen_kr_math_gN_*`、共通部品は `tools/kr_common.py`（num（4 桁はそのまま、5 桁以上はカンマ）・dnum・won・josa（名前・語の助詞：josa('사과', '을/를')）・Names・mcq（誤答が足りないと None）・lesson（생각하는 방법 → 예제 → 자주 하는 실수）・unit(grade, slug, sort, code, std, title, short, meta, key_big, key_sub, think, examples, mist, faq, spec, seed)（seo_title「… | 초등 3학년 수학 학습지 (정답 포함)」と domain は code から自動）・clock（sec で초바늘）・ff・read_num（수 읽기））と図 `tools/kr_pics.py`（点の名前は ㄱㄴㄷ…：line_kind（선분・반직선・직선）・poly（直角の印）・grid_poly・ruler（cm と mm）・beaker・scale（저울）・circle_fig・pic_graph（그림그래프）・frac_bar・frac_circle・number_line、k_pics の絵に韓国語の aria-label：groups・row・array）。
unit() は出力の文を tidy で直す：**数・単位・分数の直後の助詞は自動で読みに合わせる**（12를・13을、3 kg을・5 cm를、8로・6으로、<b>7</b>이）。名前や語の後は josa() を使う。
1 単元のまとまりは kr_g3_mul.py（곱셈 3 単元）・kr_g3_div.py（나눗셈 2）・kr_g3_frac.py（분수・소수 5）・kr_g3_meas.py（들이・무게 2）の build(which)、gen_ はそれを呼ぶだけ。
pick_unique は問題文（q）で重複を判定するので、q に数や名前を入れて変化させる（文が固定の ○× などは数が限られる）。
standard_code は成就基準コード「[4수01-03]」（複数は空白区切り）、standard_text は成就基準の原文、standard_url は NCIC の 2022 수학과 교육과정（kr_common.STD_URL）。domain は 수와 연산／변화와 관계／도형과 측정／자료와 가능성。
UI 文言は core.php の 'ko'（T と js_text）と ko_josa()、トピックは topics.php の `topic_defs_kr()`（whole-numbers・addition-and-subtraction・multiplication-and-division・fractions-and-decimals・estimation・shapes・measurement・data）、topic.php・topics.php に $ko の文言。
プレビュー画像は Noto Sans KR のサブセット（preview.php の PV_CJK = 'kr'、韓国語は空白で改行）。**kr の単元を足したら `python3 tools/build_cjk_font.py` を実行してフォントもコミット**（TC と KR の両方を作る。TC には ハングル、KR には漢字を入れない）

KR / Math / 초등 3학년（3-1 → 3-2 の順）
1. add-and-subtract-three-digit-numbers ✓ 2. lines-rays-and-angles ✓ 3. right-triangles-rectangles-and-squares ✓ 4. meaning-of-division ✓ 5. multiply-two-digit-by-one-digit ✓ 6. length-mm-and-km ✓ 7. time-in-seconds ✓
8. fractions ✓ 9. decimals ✓ 10. multiply-three-digit-by-one-digit ✓ 11. multiply-two-digit-by-two-digit ✓ 12. division-with-remainders ✓ 13. divide-three-digit-by-one-digit ✓ 14. circles ✓
15. fraction-of-a-number ✓ 16. proper-improper-and-mixed-fractions ✓ 17. comparing-fractions ✓ 18. capacity-liters-and-milliliters ✓ 19. weight-kilograms-and-grams ✓ 20. picture-graphs ✓ 21. estimation ✓
KR / Math / 초등 4학년（4-1 → 4-2。生成スクリプトは `gen_kr_math_g4_*`、まとまりは kr_g4_num.py（数・計算・規則）・kr_g4_geo.py（角度・移動・位置・三角形・垂直と平行・四角形・多角形。角度の図は gen_au_maths_y5_angles を relabel）・kr_g4_fd.py（分数・小数。4 학년は약분しないので fs(v, d) で分母を固定）・kr_g4_data.py（막대・꺾은선그래프）の build(which)。助詞は josa、単位で終わる語は unit_josa）
1. large-numbers ✓ 2. comparing-large-numbers ✓ 3. measuring-angles ✓ 4. angle-sums-of-triangles-and-quadrilaterals ✓ 5. multiply-three-digit-by-two-digit ✓ 6. divide-by-two-digit-numbers ✓ 7. sliding-flipping-and-turning-shapes ✓
8. position-and-direction ✓ 9. bar-graphs ✓ 11. number-patterns ✓ 12. equal-sign-and-equations ✓ 13. adding-and-subtracting-fractions ✓ 14. triangles ✓ 15. decimals-hundredths-and-thousandths ✓
16. adding-and-subtracting-decimals ✓ 17. perpendicular-and-parallel-lines ✓ 18. quadrilaterals ✓ 19. line-graphs ✓ 20. polygons ✓
トピック：position→shapes
KR / Math / 초등 5학년（5-1 → 5-2。生成スクリプトは `gen_kr_math_g5_*`、まとまりは kr_g5_num.py（혼합 계산・약수와 배수・최대공약수・수의 범위・어림）・kr_g5_frac.py（약분과 통분・크기 비교・분수의 덧셈과 뺄셈・분수의 곱셈・소수의 곱셈。答えは기약분수）・kr_g5_geo.py（둘레・넓이・합동・대칭・직육면체と전개도）・kr_g5_data.py（규칙과 대응・평균・가능성）。図は `tools/kr_pics56.py`（iso_cubes（앞の矢印つき）・views_panel・box_svg・circle_svg・strip_graph・pie_graph・range_line・sym_grid））
1. order-of-operations ✓ 2. factors-and-multiples ✓ 3. gcf-and-lcm ✓ 4. rules-and-correspondence ✓ 5. simplifying-and-common-denominators ✓ 6. comparing-fractions-and-decimals ✓ 7. adding-and-subtracting-fractions ✓
8. perimeter-of-polygons ✓ 9. area-units-and-rectangles ✓ 10. area-of-parallelograms-triangles-trapezoids-and-rhombuses ✓ 11. range-of-numbers ✓ 12. rounding-up-down-and-off ✓ 13. multiplying-fractions ✓
14. congruent-figures ✓ 15. line-and-point-symmetry ✓ 16. multiplying-decimals ✓ 17. cuboids-and-cubes ✓ 18. averages ✓ 19. likelihood ✓
KR / Math / 초등 6학년（6-1 → 6-2。生成スクリプトは `gen_kr_math_g6_*`、まとまりは kr_g6_num.py（분수・소수의 나눗셈）・kr_g6_ratio.py（비와 비율・백분율・띠/원그래프・비례식・비례배분）・kr_g6_geo.py（각기둥과 각뿔・겉넓이와 부피・쌓기나무・원주・원의 넓이・원기둥/원뿔/구。원주율 3.14））
1. dividing-fractions-by-whole-numbers ✓ 2. prisms-and-pyramids ✓ 3. dividing-decimals-by-whole-numbers ✓ 4. ratios-and-rates ✓ 5. percentages ✓ 6. strip-and-circle-graphs ✓ 7. surface-area-and-volume-of-cuboids ✓
8. dividing-fractions ✓ 9. dividing-decimals ✓ 10. stacking-cubes-and-views ✓ 11. ratios-and-proportions ✓ 12. proportional-distribution ✓ 13. circumference-and-pi ✓ 14. area-of-circles ✓ 15. cylinders-cones-and-spheres ✓
トピック（topic_defs_kr）：factors-and-multiples（약수와 배수）・ratios-and-proportions（규칙과 비율）を足した。order-of→multiplication、range-of→estimation、congruent・symmetry・cuboids・prisms・cylinders・stacking→shapes、perimeter・area・volume・circumference→measurement、averages→data。
助詞：ㄱ〜ㅂ（点・面の名前）は받침ありとして「이에요・과」を直接書く

KR / Math / 초등 1학년・2학년（2022 개정、2024 年度から）— 共通部品は `tools/kr_low.py`（k_pics の絵に韓国語の aria-label と 가나다라：row・scatter・tenframe・rods・bond・two・crossed・cards・chart・pencils・towers・scale・glasses、수 모형 blocks、돈 money（10〜500원 동전・1000원 지폐）、고유어 native・native_c（한 개・스무 개）、ORD（첫째…）。
import すると kr_common.tidy を拡張して、名詞（사과・꽃…）と助数詞（3장을・몇 권을）の後の助詞、받침の後の 예요→이에요・라고→이라고 も直す）。1학년は 100 まで、計算は 20 まで、とても短い文。2학년は 9999 まで、곱셈구구。
まとまりは kr_g1_num（수 3）・kr_g1_calc（덧셈과 뺄셈 4）・kr_g1_geo（모양・비교・시각・규칙 5）・kr_g2_num（세・네 자리 수）・kr_g2_calc（덧셈・뺄셈・세 수・□ 4）・kr_g2_mul（곱셈・곱셈구구）・kr_g2_meas（cm・m・시각과 시간・달력）・kr_g2_geo（도형・쌓기나무・규칙）・kr_g2_data（분류・표와 그래프）の build(which)。
1학년の입체는「상자・둥근 기둥・공 모양」、평면은「□・△・○ 모양」、2학년から삼각형・사각형・원。トピック `patterns`（규칙 찾기）を足した

KR / Math / 초등 1학년（1-1 → 1-2）
1. numbers-to-9 ✓ 2. solid-shapes ✓ 3. addition-and-subtraction-within-9 ✓ 4. comparing-length-weight-area-and-capacity ✓ 5. numbers-to-50 ✓ 6. numbers-to-100 ✓
7. two-digit-addition-and-subtraction ✓ 8. adding-three-numbers-and-making-10 ✓ 9. addition-and-subtraction-within-20 ✓ 10. flat-shapes ✓ 11. telling-time-hours-and-half-hours ✓ 12. patterns ✓
KR / Math / 초등 2학년（2-1 → 2-2）
1. three-digit-numbers ✓ 2. triangles-quadrilaterals-and-circles ✓ 3. stacking-cubes ✓ 4. adding-two-digit-numbers ✓ 5. subtracting-two-digit-numbers ✓ 6. adding-and-subtracting-three-numbers ✓
7. addition-subtraction-relationship-and-missing-numbers ✓ 8. measuring-length-in-cm ✓ 9. sorting ✓ 10. meaning-of-multiplication ✓ 11. four-digit-numbers ✓ 12. multiplication-tables ✓
13. length-in-meters-and-centimeters ✓ 14. telling-time-to-the-minute ✓ 15. calendar-days-weeks-months-and-years ✓ 16. tables-and-graphs ✓ 17. patterns ✓

KR / Math / 중학교 1〜3학년（2022 개정 중학교 수학。grade は grade-7〜grade-9、name「중학교 N학년」、sort 7〜9、unit.php の年齢は N+5〜N+6）— 生成スクリプトは `gen_kr_math_g7_*`〜`g9_*`（2 行のラッパー）、本体は `tools/kr_m1a.py`・`kr_m1b.py`（중1）、`kr_m2a.py`・`kr_m2b.py`（중2）、`kr_m3a.py`・`kr_m3b.py`（중3）の build(key)、seed は 827NN・828NN・829NN。
共通部品は `tools/kr_mid.py`（kr_low・kr_common の上に sup・neg（−、分数）・par・sg・dec・P（多項式）・rt（√ の簡約）・M（4 択、誤答が 3 つそろわないと None）・N（数の答え）・figure（fr_c4）・kosy（de_k8）・kurve（de_k10）。tidy を拡張して「(6, 1)은」「(−3)을」のかっこの後の助詞と、x²을・(2a²)³을 のように上付き数字（제곱）の後の助詞を直す。cm²・m³ はそのまま）。
standard_code は成就基準「[9수02-13]」、domain は 9수01〜04 から自動。助詞の対は받침ありを先に書く（josa(w, "과/와")）。誤答に正解と同じ式が順番違いで入らないようにする（因数分解は (x + 大)(x + 小) にそろえる）。q の文が同じ問題は重複扱いなので、選択肢を q に並べるか数を入れる。
トピック（topic_defs_kr）に number-systems（정수, 유리수, 실수）・algebra（문자와 식）・equations（방정식과 부등식）・functions（함수와 그래프）を足した。shapes・data は中学校の slug も入る（data の out に function|coordinates）。ratios-and-proportions は (^|-)ratios?(-|$)（operations・rational に当たらない）

KR / Math / 중학교 1학년
1. prime-factorization ✓ 2. integers-and-rational-numbers ✓ 3. adding-and-subtracting-integers-and-rational-numbers ✓ 4. multiplying-and-dividing-integers-and-rational-numbers ✓ 5. algebraic-expressions ✓ 6. linear-equations ✓
7. linear-equation-word-problems ✓ 8. coordinates-and-graphs ✓ 9. direct-and-inverse-proportion ✓ 10. points-lines-planes-and-angles ✓ 11. constructions-and-congruent-triangles ✓ 12. polygons ✓
13. circles-and-sectors ✓ 14. polyhedra-and-solids-of-revolution ✓ 15. surface-area-and-volume ✓ 16. representative-values ✓ 17. frequency-distributions-and-histograms ✓ 18. relative-frequency ✓
KR / Math / 중학교 2학년
1. repeating-decimals ✓ 2. exponent-laws-and-monomials ✓ 3. polynomial-operations ✓ 4. linear-inequalities ✓ 5. systems-of-linear-equations ✓ 6. systems-of-equations-word-problems ✓
7. linear-functions ✓ 8. graphs-of-linear-functions ✓ 9. linear-functions-and-equations ✓ 10. isosceles-triangles ✓ 11. circumcenter-and-incenter ✓ 12. properties-of-quadrilaterals ✓
13. similar-figures ✓ 14. parallel-lines-and-segment-ratios ✓ 15. pythagorean-theorem ✓ 16. counting ✓ 17. probability ✓
KR / Math / 중학교 3학년（이차함수의 최댓값・최솟값は高校なので「증가와 감소」にした）
1. square-roots ✓ 2. irrational-and-real-numbers ✓ 3. operations-with-radicals ✓ 4. multiplying-polynomials ✓ 5. factoring ✓ 6. quadratic-equations ✓
7. quadratic-equation-word-problems ✓ 8. quadratic-functions ✓ 9. graphs-of-quadratic-functions ✓ 10. trigonometric-ratios ✓ 11. applications-of-trigonometric-ratios ✓ 12. chords-and-tangents ✓
13. inscribed-angles ✓ 14. variance-and-standard-deviation ✓ 15. box-plots ✓ 16. scatter-plots-and-correlation ✓

KR / Math / 고등학교（2022 개정。科目ごとに grade：`common-math-1`（공통수학1、sort 10）・`common-math-2`（공통수학2、11）・`algebra`（대수、12）・`calculus-1`（미적분Ⅰ、13）・`probability-and-statistics`（확률과 통계、14）。unit.php で typicalAgeRange と educationalLevel「고등학교」）— 生成スクリプトは `gen_kr_math_cm1_*`・`cm2_*`・`alg_*`・`calc1_*`・`ps_*`（2 行のラッパー）、本体は `tools/kr_h1.py`〜`kr_h5.py` の build(key)、seed は 830NN〜834NN。
共通部品は `tools/kr_hs.py`（kr_mid の上に px（係数リスト → 多項式）・padd・pmul・peval・pdiv・cx（복소수）・surd・mx（행렬 .mx）・roots・W・graph（kurve、data-pf='lg'、xlab で π 目盛り））。kr_common.unit は standard_code の [10공수1-…]・[12대수…]・[12미적Ⅰ-…]・[12확통…] から domain（DOMAIN_HS）と seo_title「… | 고등학교 공통수학1 학습지 (정답 포함)」を作る。
key_big・key_sub に「<」を書かない（plain_text の assert）。負の数を %d で出さない（neg）。数・式の後の助詞は tidy が直すが、<sub> の後（₄C₃을）は直らないので文を変える。表は fr_common.table（.sn-table）。점근선は赤い点線を SVG に足す。
トピック（topic_defs_kr_all）：고등학교の slug は topic_hs_kr() で 1 つずつ割り当てる（他のトピックの out に自動で入る。중학교と同じ slug の polynomial-operations・factoring は従来どおり）。新トピック coordinate-geometry・sets-and-logic・exponents-and-logarithms・trigonometry・sequences・calculus・counting・probability-and-statistics

KR / Math / 공통수학1: 1. polynomial-operations ✓ 2. identities-and-remainder-theorem ✓ 3. factoring ✓ 4. complex-numbers ✓ 5. discriminant ✓ 6. roots-and-coefficients ✓ 7. quadratic-equations-and-functions ✓ 8. maximum-and-minimum-of-quadratic-functions ✓
9. cubic-and-quartic-equations ✓ 10. simultaneous-quadratic-equations ✓ 11. linear-inequalities-and-absolute-values ✓ 12. quadratic-inequalities ✓ 13. counting-principles ✓ 14. permutations ✓ 15. combinations ✓ 16. matrices ✓
KR / Math / 공통수학2: 1. distance-and-internal-division ✓ 2. equations-of-lines ✓ 3. distance-from-a-point-to-a-line ✓ 4. equations-of-circles ✓ 5. circles-and-lines ✓ 6. translations-and-reflections ✓ 7. sets ✓ 8. set-operations ✓
9. propositions-and-conditions ✓ 10. necessary-and-sufficient-conditions ✓ 11. absolute-inequalities ✓ 12. functions ✓ 13. composite-and-inverse-functions ✓ 14. rational-functions ✓ 15. irrational-functions ✓
KR / Math / 대수: 1. radicals-and-roots ✓ 2. exponents ✓ 3. logarithms ✓ 4. common-logarithms ✓ 5. exponential-and-logarithmic-functions ✓ 6. exponential-and-logarithmic-equations ✓ 7. radians-and-general-angles ✓
8. trigonometric-functions ✓ 9. graphs-of-trigonometric-functions ✓ 10. law-of-sines-and-cosines ✓ 11. arithmetic-sequences ✓ 12. geometric-sequences ✓ 13. sigma-notation ✓ 14. recursive-sequences-and-induction ✓
KR / Math / 미적분Ⅰ: 1. limits-of-functions ✓ 2. continuity ✓ 3. derivatives ✓ 4. rules-of-differentiation ✓ 5. tangent-lines-and-mean-value-theorem ✓ 6. increasing-decreasing-and-extrema ✓
7. graphs-and-maximum-minimum ✓ 8. equations-inequalities-and-velocity ✓ 9. indefinite-integrals ✓ 10. definite-integrals ✓ 11. area-between-curves ✓ 12. velocity-and-distance ✓
KR / Math / 확률과 통계: 1. permutations-with-repetition ✓ 2. combinations-with-repetition ✓ 3. binomial-theorem ✓ 4. probability-and-addition-rule ✓ 5. conditional-probability ✓ 6. independence-and-multiplication-rule ✓
7. discrete-random-variables ✓ 8. binomial-distribution ✓ 9. normal-distribution（표준정규분포표を問題に入れる）✓ 10. sampling-and-estimation ✓

KR / Math / 유치원（만 5세、2019 개정 누리과정 자연탐구「생활 속에서 탐구하기」）— grade `kindergarten`（name「유치원」、sort 0）。10까지（数えるのは 20까지）。とても短い文、ほぼ全問に絵。
生成スクリプトは `gen_kr_math_k_*`（build を呼ぶだけ）、本体は `tools/kr_k.py`（UNITS に単元を定義、reseed で kr_g1_num・kr_g1_calc・kr_g1_geo・kr_g2_data の R を入れ替えて再利用、위치와 방향・똑같이 나누기・모양/소리의 규칙・세 줄 비교は自前、le(mk, n) で n を超える数を落とす、이름「하나」は使わない）。
kr_common.unit に domain 引数（유치원は 수 세기와 셈／위치와 모양／길이와 무게 비교／규칙 찾기／분류하기）、standard_code は「누리과정 자연탐구: 생활 속에서 탐구하기」、standard_url は STD_URL_NURI。core.php の grade_standard() で유치원の基準名を「2019 개정 누리과정」に（grade.php・unit.php・preview.php）
1. counting-to-10 ✓ 2. numbers-to-20 ✓ 3. comparing-quantities ✓ 4. ordinal-numbers ✓ 5. putting-together-and-taking-apart ✓ 6. adding-and-taking-away ✓ 7. sharing-and-grouping ✓
8. position-and-direction ✓ 9. shapes ✓ 10. comparing-length-weight-and-capacity ✓ 11. patterns ✓ 12. sorting-and-classifying ✓

KR / Math は유치원・초등 1학년〜고등학교（공통수학1・2、대수、미적분Ⅰ、확률과 통계）まで完了。
KR / Math / 미적분Ⅱ（grade `calculus-2`、sort 15）・기하（grade `geometry`、sort 16）— 本体は `tools/kr_h6.py`（미적분Ⅱ、build(key)：seq series explog trig tech dapp itech iapp、seed 836NN）・`kr_h7.py`（기하：para ellip hyper tang space coord vec dot veq、seed 837NN）、gen_kr_math_calc2_*・geo_* は 2 行のラッパー。_fix が「+ −」「1x」「<sup>1</sup>」を直す。kr_common の DOMAIN_HS に 12미적Ⅱ-01〜03・12기하01〜03、topics.php の topic_hs_kr と新トピック conic-sections（이차곡선）・vectors-and-space（벡터와 공간도형）（fields.php にも）。unit.php の年齢は 17〜18
limits-of-sequences series derivatives-of-exponential-and-logarithmic-functions derivatives-of-trigonometric-functions differentiation-techniques applications-of-derivatives integration-techniques applications-of-integrals ✓
parabolas ellipses hyperbolas tangents-to-conic-sections lines-and-planes-in-space coordinates-in-space vector-operations dot-product vector-equations-of-lines-and-circles ✓
次は GDP 順で次の国

CN / Math（义务教育数学课程标准（2022年版）。単元は人教版の順）— country `cn`（name「中国」、lang `zh-CN`、hreflang zh-cn）、subject `math`（数学）、grade `grade-N`（一年级…六年级）、A4。
生成スクリプトは `tools/cn_g1.py`〜`cn_g6.py`（1 学年 1 ファイル、`python3 tools/cn_g5.py [slug…]`。seed は 9N1cc）。共通部品は `tools/cn_common.py`（adopt：台湾版の生成スクリプトを新しい seed で動かし、OpenCC で简体字にして PRE・TERMS で大陸の語（厘米・千克・竖式・数轴・条形统计图・乘法口诀・正比例・周长・棱长 など）に直す。LEAKS で台湾の地名・お金を落とす。build_sets の部品は (maker, 数) か ("tw", モジュール, セット番号, 数[, keep])、数 None は 20 問まで埋める、負の数は最大 |数| 問。run_grade・lesson（怎么想 → 例题 → 常见错误）・unit（seo_title「…｜X年级数学练习题（附答案）」、standard_code「第N学段 · 数与运算」））。
自前の問題は `tools/cn_low.py`（1〜2 年级：位置・数・図形・钟表・人民币・规律）、`cn_mid.py`（竖式・倍・方向・两位数乘法・小数・公顷・鸡兔同笼）、`cn_high.py`（数对・方向和距离・税率利率・圆柱圆锥・鸽巢问题・解方程（正の数だけ））。
domain は 数与运算／数量关系／图形的认识与测量／图形的位置与运动／统计与概率（1〜2 年级は 数据分类）。数は 4 桁でもカンマなし。π は 3.14。
UI 文言は core.php の 'zh-CN'（zt() で繁体字の文言を简体字に）、トピックは topics.php の `topic_defs_cn()`。プレビュー画像は Noto Sans SC（PV_CJK = 'sc'）。**cn の単元を足したら `python3 tools/build_cjk_font.py` を実行してフォントもコミット**
CN / Math / 一年级: position, numbers-within-10, composing-numbers-within-10, addition-and-subtraction-within-10, 3d-shapes, numbers-11-to-20, addition-with-carrying-within-20, telling-time-hours, 2d-shapes, subtraction-with-borrowing-within-20, sorting-and-classifying, numbers-to-100, rmb, add-and-subtract-within-100, finding-patterns, number-sentences ✓
CN / Math / 二年级: centimeters-and-meters, written-addition-and-subtraction-within-100, angles, meaning-of-multiplication, multiplication-tables, telling-time, data-collection, division-within-tables, mixed-operations, division-with-remainders, numbers-to-10000, grams-and-kilograms, estimation ✓
CN / Math / 三年级: hours-minutes-seconds, add-subtract-within-10000, measurement-units, meaning-of-times, multiply-by-one-digit, rectangles-and-squares, fractions, directions, divide-by-one-digit, tables, two-digit-by-two-digit-multiplication, area, years-months-days, decimals, estimation, two-step-problems ✓
CN / Math / 四年级: large-numbers, hectares-and-square-kilometers, measuring-angles, three-digit-by-two-digit, parallel-perpendicular-and-quadrilaterals, divide-by-two-digit, bar-graphs-and-averages, order-of-operations, laws-of-operations, meaning-and-properties-of-decimals, triangles, adding-and-subtracting-decimals, axial-symmetry, rounding-and-approximate-numbers, chickens-and-rabbits, observing-objects ✓
CN / Math / 五年级: multiplying-decimals, position-ordered-pairs, dividing-decimals, likelihood, simple-equations, area-of-polygons, factors-and-multiples, cuboids-and-cubes, meaning-and-properties-of-fractions, rotation, adding-and-subtracting-fractions, line-graphs ✓
CN / Math / 六年级: multiplying-fractions, position-and-direction-2, dividing-fractions, ratios, circles, percentages, pie-charts, negative-numbers, discounts-and-interest, cylinders-and-cones, proportion, pigeonhole-principle ✓
CN / Math / 七〜九年级（初中、第四学段。domain は 数与代数／图形与几何／统计与概率（cn_common.DOMAIN_JH、dom は N・A・G・T・D））— 生成スクリプトは `tools/cn_g7.py`〜`cn_g9.py`（seed は 97101〜・98101〜・99101〜）。台湾の國中の生成スクリプトを adopt で再利用（TERMS で 同旁内角・消元法・方程组・科学记数法・垂直平分线・频数/频率・直角边（股）・勾股定理・≌・∽・≤ ≥・概率・公式法 などに直す。筝形・筊・列联表は no() で落とす）。
自前の問題は `tools/cn_jh.py`（平方根・立方根、不等式组、一元一次方程の応用、分式、加权平均数・方差、旋转・中心对称、反比例函数、锐角三角函数、投影、用频率估计概率）。負の数は台湾版と同じ「－」。build_sets の maker も負の数で「最大 |数| 問」。
小学と同じ slug は使わない（トピックが slug だけで決まるため：八年级は algebraic-fractions・triangles-and-polygons、九年级は circle-geometry）。
CN / Math / 七年级: rational-numbers, adding-and-subtracting-rational-numbers, multiplying-and-dividing-rational-numbers, powers-and-scientific-notation, algebraic-expressions, linear-equations, linear-equation-word-problems, geometric-figures, intersecting-and-parallel-lines, real-numbers, coordinate-plane, systems-of-linear-equations, inequalities, data-collection-and-description ✓
CN / Math / 八年级: triangles-and-polygons, congruent-triangles, axial-symmetry, multiplying-polynomials, multiplication-formulas, factorization, algebraic-fractions, quadratic-radicals, pythagorean-theorem, parallelograms, linear-functions, data-analysis ✓
CN / Math / 九年级: quadratic-equations, quadratic-functions, rotation, circle-geometry, probability, inverse-proportion-functions, similarity, trigonometric-functions, projections-and-views ✓
CN / Math / 高中（普通高中数学课程标准（2017年版2020年修订）、人教A版 2019 の章の順）— grade は教科書：`required-1`（必修第一册、sort 10）・`required-2`（必修第二册）・`elective-1`〜`elective-3`（选择性必修第一〜三册、sort 12〜14）。unit.php で 15〜18 歳と educationalLevel「普通高中」、core.php の grade_standard() で基準名を高中の课标に。standard_url は教育部 2020 年の通知（cn_common.STD_URL_HS）、standard_code は「必修课程 · 函数」形式、domain は 预备知识／函数／几何与代数／概率与统计（DOMAIN_HS、dom は P・F・G・S）。
生成スクリプトは `tools/cn_hsa.py`（必修第一册）、`cn_hsb.py required-2|elective-1`、`cn_hsc.py elective-2|elective-3`（seed は 2011NN・2021NN・2031NN・2041NN・2051NN）。問題はすべて自前、共通部品は `tools/cn_hsu.py`（S・P・poly・lin・rt・pis・iv・sup、mcq は tidy で -3 → －3、「＋ －」→「－」、1x → x を直す）。各 maker は種類（kind）ごとに 20 問以上作れるようにする（足りないと pick が止まる）。kb・ks・title・meta に < を書かない。
初中・小学と同じ slug は使わない（angles-and-trigonometric-functions、equations-of-circles）。トピックに 集合、逻辑与不等式・三角函数・向量与复数・解析几何・数列与导数・计数原理与概率分布 を足した。
preview.php の pv_cjk_safe()：Noto Sans SC/TC/KR にない上付き・下付き文字（⁴〜⁹、ₙ、ŷ、⅓ など）を ^5・n などに置き換える
CN / Math / 必修第一册: sets, logic, quadratic-inequalities, functions, exponents-and-logarithms, exponential-and-logarithmic-functions, angles-and-trigonometric-functions, trigonometric-identities, graphs-of-trigonometric-functions ✓
CN / Math / 必修第二册: plane-vectors, solving-triangles, complex-numbers, solid-geometry, statistics, probability ✓
CN / Math / 选择性必修第一册: space-vectors, lines, equations-of-circles, ellipses, hyperbolas, parabolas ✓
CN / Math / 选择性必修第二册: sequences, derivatives, applications-of-derivatives ✓
CN / Math / 选择性必修第三册: counting-principles, binomial-theorem, random-variables, conditional-probability-and-normal-distribution, paired-data ✓
CN / Math / 幼儿园大班（5～6岁、《3-6岁儿童学习与发展指南》科学领域・数学认知（教育部 2012）。grade `kindergarten`（name「幼儿园大班」、sort 0）。10 以内（数えるのは 20 まで）、とても短い文、ほぼ全問に絵）— 生成スクリプトは `tools/cn_k.py`（seed は 901NN）。cn_low の問題と自前の問題（按群数数・比多少・序数・分与合・実物の加減・長短/高矮/粗細/厚薄/軽重・量的相对性・图形・分类・统计图・规律）。
cn_common.unit は g == 0 で standard_code「数学认知 · 感知和理解数、量及数量关系」（DOMAIN_K：U 目标1・N 目标2・G 目标3）、standard_url は《指南》全文（STD_URL_K、unicef.cn の PDF）。core.php の grade_standard()、unit.php に cn の kindergarten（educationalLevel 幼儿园大班）。一年级と同じ slug は使わない
CN / Math / 幼儿园大班: counting-to-10, numbers-to-20, counting-in-groups, comparing-quantities, ordinal-numbers, splitting-and-combining-numbers, adding-and-taking-away, comparing-length-height-thickness-and-weight, recognizing-shapes, position-and-direction, repeating-patterns, sorting-and-recording ✓
CN / Math は幼儿园大班・小学一年级〜高中（必修・选择性必修）まで完了。mq-geo.js と mq.php の MQ_GEO（このリポジトリの外）に cn があるか確認する

ID / Matematika（Kurikulum Merdeka、Capaian Pembelajaran：Keputusan Kepala BSKAP No. 046/H/KR/2025。数学は BKPDM 020/2026 で変更なし）— country `id`（name「Indonesia」、lang `id`、hreflang id-id、standard「Kurikulum Merdeka」）、subject `matematika`、grade `kelas-N`（name「Kelas N」、unit.php で N+5〜N+6 歳と educationalLevel Sekolah Dasar など）、A4。
生成スクリプトは `tools/id_k4.py [番号…]`（seed は 40400 + sort、問題関数は id_k4a・id_k4b・id_k4c の uN()）、共通部品は `tools/id_common.py`（num（1.000 から点で区切る）・dec（コンマ）・rp（Rp6.750）・Kids（Buku Siswa の名前）・mcq（足りない誤答は桁に合わせた近い数、0 以下は出さない）・lesson（Cara berpikir → Contoh → Kesalahan yang sering terjadi）・make_unit（seo_title「X Kelas 4 SD: Latihan Soal dan Lembar Kerja dengan Kunci Jawaban」、standard_code「Fase B · Bilangan」）・garis_bilangan・nilai_tempat・blok・diagram_batang・bersusun。de_common の絵を D.num を差し替えて使う）。
インドネシア語、kamu で話しかける短い文。記号は × と :（割り算）、余りは「29 : 4 = 7 sisa 1」。単元の範囲は CP の Fase B（kelas 3–4）：数は 10.000 まで、足し算・引き算は 1.000 まで、かけ算・わり算は 100 まで、お金はリブ単位。
domain は CP の elemen（B Bilangan／A Aljabar／P Pengukuran／G Geometri／D Analisis Data dan Peluang）、standard_url は internal-portal.kemdikbud.go.id/download/file/1933。
UI 文言は core.php の 'id'（T と J）、トピックは topics.php の `topic_defs_id()`（data の in は (^|-)data(-|$)、out に datar）、topic.php・topics.php に $idn の文言。みんなでクイズ（mq.js）にはまだ id の言語がない（英語で出る）

ID / Matematika / Kelas 4（Fase B）
1. bilangan-cacah-sampai-10000 ✓ 2. membandingkan-dan-mengurutkan-bilangan ✓ 3. menyusun-dan-menguraikan-bilangan ✓ 4. penjumlahan-dan-pengurangan ✓ 5. perkalian-dan-pembagian ✓ 6. faktor-dan-kelipatan ✓
7. soal-cerita ✓ 8. pecahan ✓ 9. pecahan-senilai ✓ 10. desimal-dan-persen ✓ 11. kalimat-matematika ✓ 12. pola-gambar-dan-pola-bilangan ✓ 13. pengukuran-panjang-dan-berat ✓
14. luas-dan-volume ✓ 15. bangun-datar ✓ 16. menyusun-dan-mengurai-bangun-datar ✓ 17. piktogram-dan-diagram-batang ✓
ID / Matematika / Kelas 5（Fase C：数は 1.000.000 まで、四則は 100.000 まで、KPK・FPB、分数の四則（分数 × ÷ 自然数）、小数は 1 桁、比と比例、角度、時間、立方体・直方体、マス目の地図、確率）— 生成スクリプトは `tools/id_k5.py [番号…]`（seed は 40500 + sort、問題関数は id_k5a（Bilangan 1〜10）・id_k5b（11〜20）の uN()）。
id_common.mcq は分数（<span class='fr'>）の誤答が足りないとき分子・分母を 1 ずらして補う。角度の図は gen_au_maths_y5_angles（protractor_svg・angle_fig）、立体は kr_pics56.iso_cubes（「앞」→ depan）と id_k4b.kubus、jaring-jaring は fold() で立方体に折れるか判定（11 種類）
1. bilangan-cacah-sampai-1000000 ✓ 2. penjumlahan-dan-pengurangan ✓ 3. perkalian ✓ 4. pembagian ✓ 5. kpk-dan-fpb ✓ 6. pecahan-campuran ✓ 7. penjumlahan-dan-pengurangan-pecahan ✓
8. perkalian-dan-pembagian-pecahan ✓ 9. desimal ✓ 10. soal-cerita-uang ✓ 11. kalimat-matematika ✓ 12. pola-bilangan ✓ 13. rasio-dan-proporsi ✓ 14. keliling-dan-luas-bangun-datar ✓
15. mengukur-sudut ✓ 16. durasi-waktu ✓ 17. kubus-dan-balok ✓ 18. peta-berpetak ✓ 19. tabel-frekuensi-dan-diagram ✓ 20. peluang ✓
ID / Matematika / Kelas 3（Fase B：数は 1.000 まで、九九は 10 × 10 まで、分数は単位分数と同分母、お金は Rp20.000 まで）— 生成スクリプトは `tools/id_k3.py [番号…]`（seed は 40300 + sort）。
数・計算・お金は自前（uang_svg：Rp100〜Rp1.000 硬貨、Rp1.000〜Rp20.000 札）。かけ算・わり算・分数・パターン・kalimat matematika・測定・図形・データは Kelas 4 の問題関数を maker(d4, 名前) で取り出し、lim(mk, 1000) で 1.000 までに絞って再利用（文・lesson・faq は Kelas 3 向けに新しく）
1. bilangan-cacah-sampai-1000 ✓ 2. membandingkan-dan-mengurutkan-bilangan ✓ 3. penjumlahan ✓ 4. pengurangan ✓ 5. perkalian ✓ 6. pembagian ✓ 7. pecahan ✓
8. uang ✓ 9. pola-bilangan-dan-gambar ✓ 10. kalimat-matematika ✓ 11. pengukuran-panjang-dan-berat ✓ 12. luas-dan-volume ✓ 13. bangun-datar ✓ 14. piktogram-dan-diagram-batang ✓
ID / Matematika / Kelas 6（Fase C の応用：四則混合、概数、KPK・FPB の文章題、分数・小数・百分率、縮尺、n 番目の数、二段階の方程式、台形・たこ形、三角形の角、体積、8 方位、カレンダー、最頻値）— 生成スクリプトは `tools/id_k6.py [番号…]`（seed は 40600 + sort）。
Kelas 5 の問題関数を maker(d5, 名前) で再利用し、自前の問題を足す（d2：百分の一単位の整数 → 0,25、kompas：8 方位の図、tri_svg：三角形の角、dots_svg：三角数・四角数・長方形数）
1. operasi-hitung-campuran ✓ 2. pembulatan-dan-taksiran ✓ 3. kpk-dan-fpb-dalam-soal-cerita ✓ 4. pecahan-desimal-dan-persen ✓ 5. operasi-hitung-pecahan ✓ 6. operasi-hitung-desimal ✓
7. persen ✓ 8. soal-cerita-pecahan ✓ 9. perbandingan-dan-skala ✓ 10. pola-bilangan-dan-pola-titik ✓ 11. persamaan-sederhana ✓ 12. luas-bangun-datar-dan-gabungan ✓
13. sudut-dan-segitiga ✓ 14. bangun-ruang-dan-volume ✓ 15. lokasi-dan-arah-mata-angin ✓ 16. waktu-jadwal-dan-kalender ✓ 17. modus-dan-penyajian-data ✓ 18. peluang ✓
トピック（topic_defs_id）：operasi-hitung-campuran→perkalian-dan-pembagian、persamaan→aljabar-dan-pola、arah-mata-angin→geometri、bangun-ruang はgeometri だけ、luas- は pengukuran だけ
ID / Matematika / Kelas 1・2（Fase A：Kelas 1 は 20 まで、Kelas 2 は 100 まで（計算は CP のとおり 20 まで）。とても短い文、ほぼ全問に絵）— 生成スクリプトは `tools/id_k12.py 1|2 [番号…]`（seed は 40000 + 100 × 学年 + sort）。
k_pics の絵に pic() でインドネシア語の aria-label（BENDA：apel・bintang・bola…、インドネシア語は複数形なし）。問題関数は m_hitung・m_fakta（cross で 10 を越えるか）・m_cerita・m_pola・m_data（turus・pikto）など、範囲を引数で渡して両学年で使う。0 が答えになる計算は作らない。
balok の絵は自前（balok_svg）。Kelas 2 の平面図形・図形の合成は Kelas 4 の問題関数（id_k4c u15・u16）を maker_of で使う（berapa は 20 までに絞る）。
トピック：posisi→geometri、kesamaan・lompat-hitung→aljabar-dan-pola、mengukur→pengukuran（out に sudut）、puluhan-dan-satuan→bilangan-cacah、setengah→pecahan
Kelas 1: 1. bilangan-sampai-10 ✓ 2. penjumlahan-sampai-10 ✓ 3. pengurangan-sampai-10 ✓ 4. bilangan-11-sampai-20 ✓ 5. membandingkan-dan-mengurutkan-bilangan ✓ 6. penjumlahan-dan-pengurangan-sampai-20 ✓ 7. soal-cerita ✓
8. bangun-datar ✓ 9. bangun-ruang ✓ 10. membandingkan-panjang-dan-berat ✓ 11. pola-gambar-dan-bilangan ✓ 12. posisi-benda ✓ 13. turus-dan-piktogram ✓
Kelas 2: 1. bilangan-sampai-100 ✓ 2. puluhan-dan-satuan ✓ 3. membandingkan-dan-mengurutkan-bilangan ✓ 4. lompat-hitung-dan-bilangan-genap-ganjil ✓ 5. penjumlahan-dan-pengurangan-sampai-20 ✓ 6. kesamaan-dan-tanda-sama-dengan ✓ 7. soal-cerita ✓
8. setengah-dan-seperempat ✓ 9. mengukur-dengan-satuan-tidak-baku ✓ 10. bangun-datar-dan-bangun-ruang ✓ 11. menyusun-dan-mengurai-bangun-datar ✓ 12. pola ✓ 13. turus-dan-piktogram ✓
ID / Matematika / Kelas 7–9（SMP、Fase D）— 生成スクリプトは `tools/id_smp.py 7|8|9 [番号…]`（seed は 40000 + 100 × 学年 + 番号）、単元は `tools/id_smp7.py`・`id_smp8.py`・`id_smp9.py` の UNITS（問題関数はすべて自前のインドネシア語）。
共通部品は id_smp（M＝負の数も残す 4 択、誤答が 3 つそろわないと None。MN・MD は数・小数の答え（unit="rupiah" で Rp、"°" は空白なし）、sn・fq・dz・par・expr・lin・sup・pw、図：numline・kosy（de_k8）・kurve（de_k10）・figure（fr_c4）・poly_ang（多角形と内角）・sejajar（平行線と横断線の 8 つの角）・pie）。float を sn・fq に渡すと ValueError（Fraction を使う）。
id_common.make_unit の seo_title は Kelas 7–9 で「SMP」。トピックに bilangan-bulat-dan-rasional・pangkat-dan-akar・persamaan-dan-fungsi を足した（aritmetika-sosial→pecahan-desimal-dan-persen、statistika→data-dan-peluang）
Kelas 7: 1. bilangan-bulat ✓ 2. operasi-bilangan-bulat ✓ 3. bilangan-rasional ✓ 4. operasi-bilangan-rasional ✓ 5. rasio-dan-proporsi ✓ 6. bentuk-aljabar ✓ 7. persamaan-linear-satu-variabel ✓
8. pertidaksamaan-linear-satu-variabel ✓ 9. aritmetika-sosial ✓ 10. garis-dan-sudut ✓ 11. segitiga-dan-segi-empat ✓ 12. luas-permukaan-dan-volume-kubus-dan-balok ✓ 13. penyajian-data ✓ 14. peluang ✓
Kelas 8: 1. bilangan-berpangkat ✓ 2. notasi-ilmiah ✓ 3. teorema-pythagoras ✓ 4. relasi-dan-fungsi ✓ 5. persamaan-garis-lurus ✓ 6. sistem-persamaan-linear-dua-variabel ✓ 7. faktorisasi-bentuk-aljabar ✓
8. lingkaran ✓ 9. prisma-dan-limas ✓ 10. transformasi-geometri ✓ 11. statistika ✓ 12. peluang-empirik-dan-teoretik ✓
Kelas 9: 1. bentuk-akar ✓ 2. persamaan-kuadrat ✓ 3. fungsi-kuadrat ✓ 4. kesebangunan ✓ 5. kekongruenan ✓ 6. sudut-pusat-dan-sudut-keliling ✓ 7. tabung-kerucut-dan-bola ✓
8. dilatasi ✓ 9. ukuran-penyebaran-data ✓ 10. peluang-kejadian-majemuk ✓ 11. pola-bilangan-dan-barisan ✓
ID / Matematika / Kelas 10–12（SMA。Kelas 10 は Fase E、Kelas 11–12 は Fase F）— 生成スクリプトは `tools/id_smp.py 10|11|12 [番号…]`（seed は 40000 + 100 × 学年 + 番号）、単元は `tools/id_sma10.py`・`id_sma11.py`・`id_sma12.py` の UNITS（id_smp.modname が 10 以上で id_smaN を読む。FASE で standard_text の末尾と fase を切り替え、seo_title は SMA）。
共通部品は id_smp（mat：行列 .mx、det=True で行列式）と id_sma10（LOG・SIN/COS/TAN・surd・sub・neg）、id_sma12（P：{次数: 係数} → 多項式（変数を引数で）・deriv・integ・ev・nPr・nCr）。対数は `<sup>2</sup>log 8`、特別角は「½√3」、区間・不等号は &lt; &gt;。
トピック（topic_defs_id）に trigonometri（trigonometri・aturan-sinus）と kalkulus（limit・turunan・integral）を足した。eksponen・logaritma→pangkat-dan-akar、barisan・polinomial・matriks→aljabar-dan-pola、bunga-majemuk→pecahan-desimal-dan-persen、vektor・dimensi-tiga→geometri、korelasi・simpangan・pencacahan・permutasi→data-dan-peluang。bilangan-kompleks はトピックなし
Kelas 10: 1. eksponen ✓ 2. logaritma ✓ 3. barisan-dan-deret ✓ 4. bunga-majemuk-pertumbuhan-dan-peluruhan ✓ 5. vektor ✓ 6. perbandingan-trigonometri ✓ 7. aturan-sinus-kosinus-dan-luas-segitiga ✓
8. sistem-persamaan-linear-tiga-variabel ✓ 9. sistem-pertidaksamaan-linear-dua-variabel ✓ 10. persamaan-dan-fungsi-kuadrat ✓ 11. statistika-data-berkelompok ✓ 12. peluang-kejadian-saling-lepas-dan-saling-bebas ✓
Kelas 11: 1. komposisi-fungsi-dan-fungsi-invers ✓ 2. persamaan-lingkaran ✓ 3. korelasi-dan-regresi-linear ✓ 4. peluang-bersyarat ✓ 5. polinomial ✓ 6. matriks ✓ 7. fungsi-trigonometri ✓ 8. bilangan-kompleks ✓ 9. ragam-dan-simpangan-baku ✓
Kelas 12: 1. kaidah-pencacahan ✓ 2. permutasi-dan-kombinasi ✓ 3. limit-fungsi-aljabar ✓ 4. turunan-fungsi-aljabar ✓ 5. aplikasi-turunan ✓ 6. integral-tak-tentu ✓ 7. integral-tentu-dan-luas-daerah ✓ 8. transformasi-geometri-dan-komposisinya ✓ 9. dimensi-tiga ✓
ID / Matematika / TK（TK B、5〜6歳、Fase Fondasi）— grade `tk`（name「TK」、sort 0）。10 まで（数えるのは 20 まで）、とても短い文、ほぼ全問に絵、記号（&lt; &gt;）は使わない。生成スクリプトは `tools/id_tk.py [番号…]`（seed は 40000 + 番号）。id_k12（Kelas 1・2）の問題関数を範囲を絞って再利用し、比べる・分ける・時間（f_common.sky_svg・days_svg）・容量（glasses_svg）・分類・色は自前。id_common.make_unit は grade="tk" で seo_title「… untuk TK: Lembar Kerja …」、unit.php で educationalLevel TK B / Taman Kanak-kanak / PAUD
1. membilang-sampai-10 ✓ 2. bilangan-sampai-20 ✓ 3. membandingkan-banyak-benda ✓ 4. urutan-bilangan ✓ 5. menambah-benda ✓ 6. mengurangi-benda ✓ 7. membagi-sama-banyak ✓
8. mengenal-bentuk ✓ 9. posisi-dan-arah ✓ 10. membandingkan-ukuran ✓ 11. waktu-sehari-hari ✓ 12. pola ✓ 13. mengelompokkan-dan-data ✓
ID / Matematika は TK・Kelas 1〜12（SD・SMP・SMA）まで完了。次は GDP 順で次の国

TR / Matematik（Türkiye Yüzyılı Maarif Modeli、İlkokul Matematik Dersi Öğretim Programı 2024）— country `tr`（name「Türkiye」、lang `tr`、hreflang tr-tr、standard「Türkiye Yüzyılı Maarif Modeli」）、subject `matematik`、grade `N-sinif`（name「3. Sınıf」、unit.php で N+5〜N+6 歳と educationalLevel İlkokul／Ortaokul／Lise）、A4。
生成スクリプトは `tools/tr_s3.py [番号…]`（seed は 90300 + 番号、問題関数は tr_s3a（1〜10）・tr_s3b（11〜22）の UNITS）、共通部品は `tools/tr_common.py`（num（1.000 から点で区切る）・dec（コンマ）・tl・kurus・para（kuruş → 3 TL 25 kuruş）・oku（数詞）・saat_oku（「saat üçü on geçiyor」「saat beşe çeyrek var」）・hm（08.30）・Kids・mcq・M（誤答が足りないと None）・lesson（Nasıl düşünürüz? → Örnek → Sık yapılan hatalar）・make_unit（seo_title「Kesirler 3. Sınıf Matematik: Çalışma Kâğıdı ve Cevaplı Test」、key_big ≤ 40・key_sub ≤ 60）・図：sayi_dogrusu・basamak_tablosu・bloklar・sutun_grafigi・cetele・alt_alta・saat_svg）。
トルコ語、sen で話しかける短い文。記号は × と ÷、余りは「bölüm 3, kalan 2」。**数字・人名の直後に接尾辞を付けない**（「345 sayısının」のように語を挟む）。文頭の大文字は tr_s3a.cap（i → İ、ı → I）、疑問の小辞は mi()（「75 dakika mı」）。所有の文は属格＋所有（「Bir küpün kaç köşesi vardır?」）。
domain は S Sayılar ve Nicelikler／I İşlemlerden Cebirsel Düşünmeye／G Nesnelerin Geometrisi／V Veriye Dayalı Araştırma、standard_code は MAT コード（「MAT.3.1.1, MAT.3.1.2」）、standard_url は tymm.meb.gov.tr のプログラム PDF。
UI 文言は core.php の 'tr'（T と js_text、sep '.'）、プレビュー画像の大文字は pv_up（PV_TR で i → İ）、トピックは topics.php の `topic_defs_tr()`（sayilar・toplama-ve-cikarma・carpma-ve-bolme・kesirler・oruntuler-ve-esitlik・olcme・geometri・veri）、topic.php・topics.php に $trk の文言。みんなでクイズ（mq.js）にはまだ tr の言語がない（英語で出る）

TR / Matematik / 3. Sınıf
1. 1000e-kadar-sayilar ✓ 2. sayilari-siralama-ve-yuvarlama ✓ 3. ritmik-sayma ✓ 4. tek-ve-cift-sayilar ✓ 5. oruntuler ✓ 6. kesirler ✓ 7. saat-okuma ✓ 8. zaman-olcu-birimleri ✓ 9. uzunluk-ve-kutle-olcme ✓ 10. paralarimiz ✓
11. toplama-islemi ✓ 12. cikarma-islemi ✓ 13. carpma-islemi ✓ 14. bolme-islemi ✓ 15. dort-islem-problemleri ✓ 16. esitlik ✓ 17. geometrik-cisimler ✓ 18. geometrik-sekiller ✓ 19. cevre-uzunlugu ✓ 20. sivi-olcme ✓ 21. simetri ✓ 22. veri-toplama-ve-nokta-grafigi ✓
TR / Matematik / 4.〜6. Sınıf — 生成スクリプトは `tools/tr_run.py 学年 [番号…]`（seed は 90000 + 100 × 学年 + 番号、単元は tr_sNa・tr_sNb・tr_sNc の UNITS、図や部品は `tools/tr_g.py`：ff・mf・dz・grid_shape・poly（辺の長さ・目盛り・直角）・circle_fig・pie_chart・parallel_fig（平行線と横断線の 8 つの角、コード 1〜8）・stem_leaf・freq_table・dot_plot・withopts（選択肢を問題文に入れて重複を避ける））。角度の図は gen_au_maths_y5_angles の Pic・angle_fig・protractor_svg・shape_svg。
5.〜6. sınıf は Ortaokul Matematik Dersi Öğretim Programı（2026 DÖP、tr_common.STD_URL_ORTA）。domain は C5／C6（İşlemlerle Cebirsel Düşünme（ve Değişimler））・GS Geometrik Şekiller・GN Geometrik Nicelikler・IA İstatistiksel Araştırma Süreci・VO Veriden Olasılığa（4. sınıf の olasılık・veri は OV）。
トルコ語の小文字は tr_common.low()（İ → i、I → ı。.lower() を使わない）。数字の後の接尾辞は固定の文だけに書く（1’den、%20’si）。変数の数字の後には付けない
TR / Matematik / 4. Sınıf
1. alti-basamakli-sayilar ✓ 2. basamak-ve-boluk ✓ 3. siralama-ve-yuvarlama ✓ 4. ritmik-sayma ✓ 5. oruntuler ✓ 6. kesir-cesitleri ✓ 7. denk-kesirler ✓ 8. kesirleri-karsilastirma ✓ 9. bir-coklugun-kesri ✓
10. kesirlerle-toplama-ve-cikarma ✓ 11. uzunluk-ve-kutle-donusumleri ✓ 12. zihinden-toplama-ve-cikarma ✓ 13. dort-basamakli-toplama-ve-cikarma ✓ 14. carpma-ve-bolmede-tahmin ✓ 15. zihinden-carpma-ve-bolme ✓
16. carpma-ve-bolme ✓ 17. dort-islem-problemleri ✓ 18. esitlik-ve-esit-degildir ✓ 19. geometrik-cisimlerin-acinimlari ✓ 20. ucgen-kare-ve-dikdortgen ✓ 21. cevre-ve-alan ✓ 22. acilar ✓ 23. simetri ✓
24. imkansiz-olabilir-kesin ✓ 25. veri-toplama-ve-grafikler ✓
TR / Matematik / 5. Sınıf（2026 DÖP のテーマ順）
1. temel-geometrik-kavramlar ✓ 2. aci-olcme ✓ 3. dogrularin-olusturdugu-acilar ✓ 4. cokgenler ✓ 5. ucgenler-ve-cember ✓ 6. buyuk-sayilar ✓ 7. dogal-sayilarla-problemler ✓ 8. dikdortgenin-cevresi ✓
9. dikdortgenin-alani ✓ 10. cevre-ve-alan-iliskisi ✓ 11. kesirler ✓ 12. ondalik-gosterim ✓ 13. yuzdeler ✓ 14. farkli-gosterimleri-karsilastirma ✓ 15. veri-ve-grafikler ✓ 16. esitlik-ve-islem-ozellikleri ✓
17. islem-onceligi ✓ 18. oruntuler ✓ 19. algoritmalar ✓ 20. olasilik ✓
TR / Matematik / 6. Sınıf（EBOB・EKOK の語は使わない（DÖP のとおり）。π は 3 と 3,14。devirli は <span class='ov'>）
1. carpanlar-ve-katlar ✓ 2. bolunebilme-kurallari ✓ 3. asal-sayilar-ve-asal-carpanlar ✓ 4. ortak-bolenler-ve-ortak-katlar ✓ 5. ondalik-gosterimde-basamak-degeri ✓ 6. kesir-ve-bolme-iliskisi ✓
7. kesirlerle-islemler ✓ 8. ondalik-gosterimlerle-islemler ✓ 9. yuzde-problemleri ✓ 10. uzunluk-olcme ✓ 11. cebirsel-ifadeler ✓ 12. oruntuler-ve-cebirsel-ifadeler ✓ 13. algoritmalar-ve-cebirsel-ifadeler ✓
14. paralel-dogrular-ve-kesen ✓ 15. dortgenler ✓ 16. ucgen-ve-dortgende-acilar ✓ 17. alan-olcu-birimleri ✓ 18. paralelkenar-ve-ucgenin-alani ✓ 19. cember-uzunlugu-ve-pi ✓ 20. merkez-acisi-ve-yay ✓
21. veri-analizi ✓ 22. deneysel-olasilik ✓
トピック（topic_defs_tr）：sayilar・toplama-ve-cikarma・carpma-ve-bolme・carpanlar-ve-bolunebilme・kesirler（Kesirler, Ondalık Gösterim ve Yüzde）・oruntuler-ve-esitlik（Örüntüler, Eşitlik ve Cebir）・olcme・geometri・veri・olasilik
TR / Matematik / 7. Sınıf（2026 DÖP。負の数は「−」、tr_g7.py に sn（符号付きの数・分数）・par・dq・dpar・ondalik（循環小数は <span class='ov'>）・lin・terms・gen（名前の属格：Elif’in・Can’ın・Duru’nun）。単元は tr_s7a（1〜9）・tr_s7b（10〜18）・tr_s7c（19〜27）。立体の図は kr_pics56 の iso_cubes（「앞」→「Ön」）・views_panel・box_svg。DOMAIN に D Dönüşüm・C8 Cebirsel Düşünme ve Değişimler を足した）
1. tam-sayilar-ve-rasyonel-sayilar ✓ 2. rasyonel-sayilarin-ondalik-gosterimi ✓ 3. rasyonel-sayilari-karsilastirma-ve-siralama ✓ 4. rasyonel-sayilarla-toplama-ve-cikarma ✓ 5. rasyonel-sayilarla-carpma-ve-bolme ✓ 6. rasyonel-sayi-problemleri ✓
7. oran ✓ 8. oranti ✓ 9. dogru-oranti-problemleri ✓ 10. cebirsel-ifadelerle-islemler ✓ 11. birinci-dereceden-bir-bilinmeyenli-denklemler ✓ 12. birinci-dereceden-bir-bilinmeyenli-esitsizlikler ✓
13. denklem-ve-esitsizlik-problemleri ✓ 14. sayilarla-ispat-ve-oruntuler ✓ 15. cebirsel-islemler-ve-algoritma ✓ 16. yansima-donusumu ✓ 17. orta-dikme-ve-aciortay ✓ 18. ucgende-kenarortay-aciortay-ve-yukseklik ✓
19. es-kuplerle-yapilar-ve-gorunumleri ✓ 20. dikdortgenler-prizmasinin-yuzey-alani ✓ 21. dikdortgenler-prizmasinin-hacmi ✓ 22. hacim-olcme-birimleri ✓ 23. dairenin-ve-daire-diliminin-alani ✓ 24. eskenar-dortgen-ve-yamugun-alani ✓
25. veri-analizi-ve-ortalama-mutlak-sapma ✓ 26. teorik-olasilik-ve-tumleyen-olay ✓ 27. ayrik-ve-ayrik-olmayan-olaylar ✓
トピックに rasyonel-sayilar（Tam Sayılar ve Rasyonel Sayılar）・oran-ve-oranti・denklemler-ve-esitsizlikler を足した。hacim・hacmi→olcme（geometri の out）、olcme の out は (^|-)aci（hacim の「aci」に当たらないように）、kup・yansima→geometri、olaylar→olasilik
TR / Matematik / 8. Sınıf（2026 DÖP。単元は tr_s8a（1〜12：S・C8）・tr_s8b（13〜23：GS・GN・D・IA・VO）。図は id_smp.kosy・figure（右角は (頂点, A, B)）。「en uzundur・en kısadır」「kaç ayrıta／köşeye／yüze」に注意）
1. uslu-ifadeler ✓ 2. uslu-ifadelerle-islemler ✓ 3. bilimsel-gosterim ✓ 4. karekoklu-ifadeler ✓ 5. rasyonel-ve-irrasyonel-sayilar ✓ 6. gercek-sayilar-ve-sayi-araliklari ✓
7. dik-koordinat-sistemi ✓ 8. dogrusal-iliskiler-ve-fonksiyonlar ✓ 9. dogrusal-fonksiyonlarin-grafikleri ✓ 10. egim ✓ 11. iki-dogrusal-fonksiyonun-durumu ✓ 12. dogrusal-fonksiyon-problemleri-ve-algoritma ✓
13. ucgende-aci-kenar-iliskisi ✓ 14. ucgen-esitsizligi ✓ 15. eslik ✓ 16. benzerlik ✓ 17. pisagor-bagintisi ✓ 18. cisimlerin-yuzey-acinimlari ✓ 19. silindirin-yuzey-alani-ve-hacmi ✓
20. oteleme-donusumu ✓ 21. koordinat-duzleminde-oteleme-ve-yansima ✓ 22. veri-analizi-ve-yorumlama ✓ 23. olasilik-yaklasimlari ✓
トピックに uslu-ve-karekoklu-ifadeler・dogrusal-fonksiyonlar を足した（oruntuler・veri の out に dogrusal、denklemler の out に ucgen-esitsizligi）。eslik・benzerlik・pisagor・oteleme→geometri
TR / Matematik / 1.〜2. Sınıf（İlkokul 2024 程序。1. sınıf は 20 まで（ritmik sayma 100 まで、toplama eldesiz）、2. sınıf は 100 まで（eldeli、çarpma 5 まで、bölme 20 まで kalansız）。とても短い文、ほぼ全問に絵）— `python3 tools/tr_run.py 1|2`、単元は tr_s1a・tr_s2a、問題関数と絵は `tools/tr_p12.py`（k_pics の絵にトルコ語の aria-label、BENDA・SHAPE・CISIM、izgara（yönerge の kareli zemin）、es_svg（eş şekiller、同じ縮尺）、cetvel、A.para_svg のお金）。2. sınıf の simetri は tr_s3b.u21 の問題関数（from_unit）
1. sınıf: 1. 20ye-kadar-sayilar ✓ 2. sira-sayilari ✓ 3. sayilari-karsilastirma ✓ 4. ritmik-sayma ✓ 5. oruntuler ✓ 6. nesne-sayisini-tahmin-etme ✓ 7. uzunluk-ve-kutle-olcme ✓ 8. paralarimiz ✓
9. toplama-islemi ✓ 10. cikarma-islemi ✓ 11. toplama-ve-cikarma-problemleri ✓ 12. esitlik-ve-islemler-arasi-iliski ✓ 13. yon-konum-ve-es-nesneler ✓ 14. geometrik-cisimler ✓ 15. geometrik-sekiller ✓ 16. veri-toplama-ve-nesne-grafigi ✓
2. sınıf: 1. 100e-kadar-sayilar ✓ 2. iki-basamakli-sayilar ✓ 3. sayilari-karsilastirma-ve-siralama ✓ 4. ritmik-sayma ✓ 5. oruntuler ✓ 6. nesne-sayisini-tahmin-etme ✓ 7. butun-yarim-ve-ceyrek ✓ 8. paralarimiz ✓ 9. zaman-olcme ✓ 10. uzunluk-ve-kutle-olcme ✓ 11. toplama-islemi ✓
12. cikarma-islemi ✓ 13. toplama-ve-cikarma-problemleri ✓ 14. carpma-islemi ✓ 15. bolme-islemi ✓ 16. esitlik ✓ 17. geometrik-cisimler ✓ 18. geometrik-sekiller ✓ 19. sivi-olcme ✓ 20. yon-ve-konum ✓ 21. simetri ✓ 22. veri-toplama-ve-grafikler ✓
トピック：nesne-sayisini→sayilar、yarim-ve-ceyrek→kesirler、konum→geometri
TR / Matematik / 9. Sınıf（Lise。Ortaöğretim Matematik DÖP 2026、tr_common.STD_URL_LISE、DOMAIN に SY Sayılar・N Nicelikler ve Değişimler・ES Eşlik ve Benzerlik・AB Algoritma ve Bilişim）— 単元は tr_s9a（1〜4）・tr_s9b（5〜18）。tr_s9a.reuse(mod, "uN", 名前) で 7.〜8. sınıf の問題関数を使う（tr_s9a.setup が MODS の setup を呼ぶ）。グラフの問題は 1 本だけ描いて式を選ばせる（複数の線はラベルが重なる）
1. uslu-ifadeler ✓ 2. koklu-ifadeler ✓ 3. gercek-sayi-araliklari ✓ 4. sayi-kumeleri ✓ 5. gercek-sayilarin-islem-ozellikleri ✓ 6. dogrusal-fonksiyonlar ✓ 7. mutlak-deger-fonksiyonu ✓ 8. dogrusal-denklem-ve-esitsizlik-problemleri ✓ 9. ucgende-aci-ve-kenar-ozellikleri ✓
10. geometrik-donusumler ✓ 11. eslik-ve-benzerlik-kosullari ✓ 12. benzer-ucgenler-olusturma ✓ 13. tales-oklid-ve-pisagor-teoremleri ✓ 14. eslik-ve-benzerlik-problemleri ✓ 15. algoritma-temelli-problemler ✓ 16. mantik-baglaclari-ve-niceleyiciler ✓ 17. tek-nicel-degiskenli-veri ✓ 18. deneysel-ve-teorik-olasilik ✓
10. sınıf の MAT.10.x（DÖP の PDF の 200000 文字目あたり）: Geometrik Şekiller（trigonometrik oranlar、yardımcı elemanlar、alan、sinüs-kosinüs teoremi）、İki kategorik değişken、Sayılar（asal çarpan・bölen、EBOB-EKOK、kalan）…
TR / Matematik / 10. Sınıf（Ortaöğretim DÖP 2026。単元は tr_s10a（1〜10）・tr_s10b（11〜20）、lise の共通部品は `tools/tr_lise.py`（TRIG（特別角の文字列）・TVAL・TRIP（ピタゴラス数）・poly・peval・nCr・nPr・frs・U（meta を自動）・W3（誤答の重複を落とす））。DOMAIN に SAB Sayma, Algoritma ve Bilişim・AN Analitik İnceleme・GC Geometrik Cisimler・DM Değişimin Matematiği・HV Hazır Veriler を足した。
変数の数・角度の後に接尾辞を付けない（「m(A) = 60° olsun」「%30 kadarı」「%40 olasılıkla」）。tr_run の safe は TypeError・KeyError・IndexError も None にする）
1. dik-ucgende-trigonometrik-oranlar ✓ 2. trigonometrik-ozdeslikler ✓ 3. ucgende-yardimci-elemanlar ✓ 4. ucgenin-alani ✓ 5. sinus-ve-kosinus-teoremleri ✓ 6. iki-kategorik-degiskenli-veri ✓ 7. asal-carpanlar-ve-bolenler ✓
8. ebob-ve-ekok ✓ 9. bolunebilme-ve-kalan ✓ 10. fonksiyon-olma-sartlari ✓ 11. karesel-fonksiyon ✓ 12. karekok-ve-rasyonel-fonksiyonlar ✓ 13. ters-fonksiyonlar ✓ 14. fonksiyonlarla-denklem-ve-esitsizlik-problemleri ✓
15. sayma-stratejileri ✓ 16. algoritmik-islemler ✓ 17. iki-nokta-arasi-uzaklik ✓ 18. dogrunun-analitik-incelenmesi ✓ 19. kosullu-olasilik ✓ 20. bayes-teoremi ✓
トピックに fonksiyonlar・trigonometri を足した（olcme の out に kalan、olasilik に sayma-stratejileri・bayes、carpanlar に ebob）
TR / Matematik / 11. Sınıf（単元は tr_s11a（1〜7：veri・dörtgen・çokgen・trigonometrik fonksiyonlar。pis（π の倍数）・tval（特別角の符号付きの値））・tr_s11b（8〜14：trigonometrik denklemler・üstel・logaritma（lg：log₂ 8、底 10 は log）・bileşke・dört işlem））
1. iki-nicel-degiskenli-veri ✓ 2. dortgenlerin-ozellikleri ✓ 3. ozel-dortgenler ✓ 4. cokgenler ✓ 5. cokgen-problemleri ✓ 6. trigonometrik-fonksiyonlar ✓ 7. trigonometrik-fonksiyonlarin-grafikleri ✓
8. trigonometrik-denklemler ✓ 9. ustel-fonksiyon ✓ 10. logaritma ✓ 11. logaritmik-fonksiyon ✓ 12. ustel-ve-logaritmik-denklemler ✓ 13. bileske-fonksiyon ✓ 14. fonksiyonlarda-dort-islem ✓
トピックに ustel-ve-logaritmik-fonksiyonlar を足した（sayilar の out に logaritm（ritmik に当たる）、veri・denklemler・fonksiyonlar の out に trigonometri など）
TR / Matematik / 12. Sınıf（単元は tr_s12a（1〜9：diziler・polinomlar（pmul・pdiv・fct）・çember）・tr_s12b（10〜19：cisimler・limit・türev（deriv）・hazır veriler））
1. aritmetik-diziler ✓ 2. geometrik-diziler ✓ 3. diziler-ve-fonksiyonlar ✓ 4. polinomlar ✓ 5. polinom-bolme-ve-kalan ✓ 6. polinom-ve-rasyonel-denklemler ✓ 7. cemberin-elemanlari ✓ 8. cemberde-acilar ✓ 9. cember-ve-daire-problemleri ✓
10. prizma-ve-silindir ✓ 11. piramit-koni-ve-kure ✓ 12. cisim-problemleri ✓ 13. limit ✓ 14. belirsizlik-ve-sureklilik ✓ 15. turevin-tanimi ✓ 16. turev-kurallari ✓ 17. turevin-geometrik-yorumu ✓ 18. turevin-uygulamalari ✓ 19. hazir-veriler-uzerinde-calisma ✓
トピックに diziler-ve-polinomlar・limit-ve-turev を足した（geometri に cemberin・cemberde・cember-ve-daire・prizma-ve-silindir・piramit-koni）
TR / Matematik / Okul Öncesi（60–72 ay、5〜6歳。Maarif Modeli Okul Öncesi Eğitim Programı 2024 の Matematik alanı MAB.1〜MAB.14、tr_common.STD_URL_OO）— grade `okul-oncesi`（name「Okul Öncesi」、sort 0）。`python3 tools/tr_run.py 0`、単元は tr_s0a（tr_p12 の問題関数を lim(mk, 10) で 10 までに絞って再利用、bakista・paylastir・esit_mi・karsi は自前）。
DOMAIN に SAY Sayma・MM Matematiksel Muhakeme・PC Matematiksel Problem Çözme・MT Matematiksel Temsil・VK Veri ile Çalışma を足した。seo_title は「… Okul Öncesi Matematik (5-6 Yaş): Etkinlik Kâğıdı ve Cevaplar」。unit.php で typicalAgeRange 5-6、core.php の grade_standard() で基準名を Okul Öncesi Eğitim Programı に
1. ritmik-sayma ✓ 2. nesne-sayma ✓ 3. bir-bakista-sayma ✓ 4. butun-ve-parca ✓ 5. geometrik-sekiller ✓ 6. konum-ve-yon ✓ 7. olcme-ve-karsilastirma ✓ 8. oruntuler ✓ 9. karsilastirma-ve-siralama ✓ 10. artma-ve-azalma ✓ 11. paylastirma ✓ 12. veri-toplama-ve-grafik ✓
TR / Matematik は okul öncesi・1.〜12. sınıf まで完了。mq-geo.js と mq.php の MQ_GEO（このリポジトリの外）に tr があるか確認する。次は GDP 順で次の国

CH / Mathematik（Lehrplan 21, Deutschschweiz）— country `ch`（name「Schweiz」、lang `de`（UI は Deutschland と共用）、hreflang de-ch、standard「Kompetenzen des Lehrplans 21」）、subject `mathematik`（Mathematik）、grade `klasse-N`（name「3. Klasse」、unit.php で N+5〜N+6 歳と Primarstufe／Sekundarstufe I）、A4。
`python3 tools/ch_run.py 3 [Nummer …]`、単元は `tools/ch_k3.py` の UNITS（slug, sort, LP21 のコード, Kompetenzbereich, 元）。元が gen_de_mathe_* の名前なら Deutschland の生成スクリプトを新しい seed（130000 + 1000 × Klasse + 番号）で動かし、make_unit の中身を受け取って書く（ch_common.from_de。FIX で個別に直す）。元が関数なら自前（ch_k3_geld：スイスの硬貨・紙幣の絵）。
共通部品は `tools/ch_common.py`：de_common.mcq を差し替えて、すべての問題の文をスイス式に直す（ch_text：ß → ss、1’000（4 けたから ’。年は除く）、小数は点 2.5、3 × 4、3.50 Fr.・45 Rp.、Euro/Cent → Franken/Rappen、Velo・Brötli・Gipfeli・Schulthek・Primarschule、ドイツの都市 → スイスの都市、「Klasse 3」→「3. Klasse」）。5 Rp. で割り切れない金額と LEAKS（€・ct・Euro・ß・Komma など）が残る問題は落とす。名前は de_common.GIRLS/BOYS をスイスの名前に置き換える。
standard_code は LP21 のコード（「MA.1.A.1, MA.1.C.2」）、standard_text は Kompetenz の文（KOMP）、domain は Zahl und Variable／Form und Raum／Grössen, Funktionen, Daten und Zufall、standard_url は Lehrplan 21 Mathematik（St. Gallen の PDF）。トピックは topic_defs_ch()（topic_defs_de を ss・Franken und Rappen に直したもの）

CH / Mathematik / 3. Klasse（Zahlenraum bis 1’000）
1. zahlen-bis-1000 ✓ 2. zahlen-vergleichen-und-ordnen ✓ 3. runden-und-ueberschlagen ✓ 4. plus-und-minus-bis-1000 ✓ 5. schriftliche-addition ✓ 6. schriftliche-subtraktion ✓ 7. einmaleins ✓
8. multiplizieren-und-dividieren ✓ 9. dividieren-mit-rest ✓ 10. sachaufgaben ✓ 11. geld ✓ 12. laengen ✓ 13. gewichte ✓ 14. uhrzeit-und-zeitspannen ✓
15. koerper-und-figuren ✓ 16. achsensymmetrie ✓ 17. zahlenfolgen-und-muster ✓ 18. diagramme-und-tabellen ✓ 19. wahrscheinlichkeit ✓
CH / Mathematik / 4. Klasse（Zahlenraum bis 1 Million。ch_k4.py、rechnen-mit-geld は自前（ch_k3_geld.build4）、daten-und-diagramme は PRE で距離表をスイスの都市に）
1. zahlen-bis-1-million ✓ 2. runden-und-ueberschlagen ✓ 3. schriftlich-addieren-und-subtrahieren ✓ 4. schriftliche-multiplikation ✓ 5. schriftliche-division ✓ 6. rechengesetze-und-klammern ✓ 7. brueche-im-alltag ✓
8. sachaufgaben ✓ 9. laengen-in-dezimalschreibweise ✓ 10. gewichte-und-tonnen ✓ 11. rauminhalte ✓ 12. rechnen-mit-geld ✓ 13. zeit-und-kalender ✓ 14. massstab ✓
15. umfang-und-flaecheninhalt ✓ 16. parallel-senkrecht-und-vierecke ✓ 17. wuerfel-und-quader ✓ 18. daten-und-diagramme ✓ 19. kombinatorik-und-wahrscheinlichkeit ✓
ch_common: from_de の pre(mod) で main の前にモジュールのデータを差し替えられる。Deutschland の文字どおりの名前（Paul, Ben …）は DE_NAMES でスイスの名前に（Kids の名前とは別の名前）
CH / Mathematik / 2. Klasse（Zahlenraum bis 100、Einmaleins。ch_k2.py、geld は FIX で本文・FAQ をスイスの硬貨・紙幣に。5 Fr. は硬貨（Fünffrankenstück）、Noten は 10〜1000 Fr.）
1. zahlen-bis-100 ✓ 2. zahlen-vergleichen-und-ordnen ✓ 3. plus-und-minus-bis-20 ✓ 4. plus-bis-100 ✓ 5. minus-bis-100 ✓ 6. ergaenzen-bis-100 ✓ 7. multiplizieren-verstehen ✓ 8. einmaleins-mit-2-5-und-10 ✓ 9. kleines-einmaleins ✓
10. geteilt-aufteilen-und-verteilen ✓ 11. sachaufgaben ✓ 12. geld ✓ 13. laengen ✓ 14. uhrzeit ✓ 15. flaechen-und-koerper ✓ 16. spiegeln-und-symmetrie ✓ 17. zahlenmauern-und-muster ✓ 18. strichlisten-und-diagramme ✓
CH / Mathematik / 1. Klasse（Zahlenraum bis 20。ch_k1.py、geld は自前（ch_k3_geld.build1））
1. zahlen-bis-10 ✓ 2. zahlen-bis-20 ✓ 3. zahlen-vergleichen ✓ 4. zerlegen-und-ergaenzen ✓ 5. plus-bis-10 ✓ 6. minus-bis-10 ✓ 7. plus-und-minus-bis-20 ✓ 8. plus-und-minus-ueber-die-10 ✓ 9. verdoppeln-und-halbieren ✓
10. rechengeschichten-und-sachaufgaben ✓ 11. geld ✓ 12. laengen-vergleichen-und-messen ✓ 13. uhrzeit-und-tagesablauf ✓ 14. formen-und-koerper ✓ 15. lage-und-richtung ✓ 16. muster-und-zahlenfolgen ✓ 17. strichlisten-und-tabellen ✓
CH / Mathematik / 5. Klasse（ch_k5.py、Deutschland Klasse 5 から。負の数・累乗は Zyklus 3 なので外し、EXTRA の _noneg で問題文に負の数がある問題を落とす）
1. natuerliche-zahlen-und-stellenwerte ✓ 2. runden-und-schaetzen ✓ 3. addieren-und-subtrahieren ✓ 4. multiplizieren-und-dividieren ✓ 5. terme-und-rechengesetze ✓ 6. teiler-vielfache-und-primzahlen ✓ 7. brueche-und-anteile ✓ 8. muster-terme-und-variablen ✓
9. laengen-massen-und-zeit ✓ 10. sachaufgaben-und-kombinatorik ✓ 11. strecken-geraden-und-strahlen ✓ 12. winkel ✓ 13. koordinatensystem ✓ 14. achsen-und-punktsymmetrie ✓ 15. flaecheninhalt-und-umfang ✓ 16. volumen-und-oberflaeche-von-quadern ✓ 17. haeufigkeiten-und-diagramme ✓
CH / Mathematik / 6. Klasse（ch_k6.py、Deutschland Klasse 6 から。分数の乗除・負の数・方程式・平行四辺形の面積は Zyklus 3 なので外した）
1. brueche-erweitern-und-kuerzen ✓ 2. brueche-vergleichen-und-ordnen ✓ 3. gemischte-zahlen ✓ 4. brueche-addieren-und-subtrahieren ✓ 5. dezimalzahlen-und-stellenwerte ✓ 6. brueche-und-dezimalzahlen ✓ 7. dezimalzahlen-addieren-und-subtrahieren ✓
8. dezimalzahlen-multiplizieren-und-dividieren ✓ 9. prozente ✓ 10. zuordnungen-und-dreisatz ✓ 11. sachaufgaben-mit-bruechen-und-dezimalzahlen ✓ 12. dreiecke-und-vierecke ✓ 13. kreise ✓ 14. daten-und-wahrscheinlichkeit ✓
お金は money_ok で 5 Rp. 単位・小数 2 けたでない金額（2.99 Fr.、0.9 Fr.）の問題を落とす
CH / Mathematik / 7.–9. Klasse（Sekundarstufe I、Zyklus 3。ch_k7.py〜ch_k9.py、Deutschland Klasse 7–10 から LP21 のコードと学年に合わせて選んだ。MWST は 8.1 %（Lebensmittel 2.6 %）：ch_k8 の PRE で mwst を差し替え、FIX で本文・FAQ を直す。LEAKS に「19 % Mehrwert」）
7. Klasse: 1. negative-zahlen ✓ 2. rechnen-mit-negativen-zahlen ✓ 3. potenzen-und-quadratzahlen ✓ 4. brueche-multiplizieren ✓ 5. brueche-dividieren ✓ 6. terme-und-gleichungen ✓ 7. terme-umformen ✓ 8. lineare-gleichungen ✓ 9. gleichungen-in-sachaufgaben ✓ 10. prozentrechnung ✓ 11. proportionale-und-antiproportionale-zuordnungen ✓ 12. winkel-an-geradenkreuzungen ✓ 13. winkelsummen-in-dreiecken-und-vielecken ✓ 14. dreiecke-konstruieren ✓ 15. flaecheninhalt-von-parallelogramm-und-dreieck ✓ 16. flaecheninhalt-von-vierecken ✓ 17. prismen ✓ 18. wahrscheinlichkeit ✓
8. Klasse: 1. rationale-zahlen ✓ 2. rechnen-mit-rationalen-zahlen ✓ 3. potenzen-und-zehnerpotenzen ✓ 4. quadratwurzeln-und-reelle-zahlen ✓ 5. ausmultiplizieren-und-ausklammern ✓ 6. binomische-formeln ✓ 7. prozentuale-veraenderung ✓ 8. zinsrechnung ✓ 9. lineare-funktionen ✓ 10. geradengleichungen-aufstellen ✓ 11. besondere-linien-im-dreieck ✓ 12. kongruenzsaetze ✓ 13. satz-des-thales ✓ 14. kreisumfang-und-kreisflaeche ✓ 15. zylinder ✓ 16. boxplots-und-kennwerte ✓ 17. mehrstufige-zufallsexperimente ✓
9. Klasse: 1. lineare-gleichungssysteme-grafisch-loesen ✓ 2. lineare-gleichungssysteme-rechnerisch-loesen ✓ 3. gleichungssysteme-in-sachaufgaben ✓ 4. bruchterme-und-bruchgleichungen ✓ 5. potenzgesetze ✓ 6. rechnen-mit-wurzeln ✓ 7. quadratische-funktionen ✓ 8. quadratische-gleichungen ✓ 9. satz-des-pythagoras ✓ 10. pythagoras-in-figuren-und-koerpern ✓ 11. aehnlichkeit-und-zentrische-streckung ✓ 12. strahlensaetze ✓ 13. pyramide-und-kegel ✓ 14. kugel ✓ 15. vierfeldertafeln ✓
CH / Mathematik / Kindergarten（Zyklus 1 の 2 年、4〜6歳。grade `kindergarten`（sort 0）、`python3 tools/ch_run.py 0`、単元は ch_k0.py。Deutschland Klasse 1 の生成スクリプトから、LIMIT（upto(10) など）で 10 を超える数の問題を落とし、PRE の _soft_mix で足りない分を同じ単元の別の問題関数で埋め、FIX で「Klasse 1」「Schule」などを Kindergarten に直す。unit.php で typicalAgeRange 4-6、topic_defs_ch に KG の slug）
1. zahlen-bis-10 ✓ 2. zaehlen-bis-20 ✓ 3. mengen-vergleichen ✓ 4. zahlen-zerlegen ✓ 5. dazuzaehlen-bis-10 ✓ 6. wegnehmen-bis-10 ✓ 7. formen-und-koerper ✓ 8. lage-und-richtung ✓ 9. muster ✓ 10. laengen-vergleichen ✓ 11. tagesablauf-und-uhr ✓ 12. sortieren-und-zaehlen ✓
CH / Mathematik / Gymnasium 1.〜4. Klasse（Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 20. Juni 2024、ch_common.STD_URL_GYM・KOMP_GYM・DOMAIN_GYM（A Arithmetik und Algebra／N Analysis／G Geometrie／S Stochastik）、codes は「2.2 Differenzialrechnung」形式、standard_code は「RLP Mathematik 2.2 Differenzialrechnung」）— grade `gymnasium-1`〜`gymnasium-4`（name「Gymnasium 1. Klasse」、sort 10〜13、unit.php で 15〜19 歳）。
`python3 tools/ch_run.py 10|11|12|13`（k ≥ 10 は gymnasium-(k − 9)、C.KEEP_DOT = True で Malpunkt · を残す（Skalarprodukt と × を区別））、単元は ch_k10〜ch_k13。Deutschland Klasse 10 の単元は FIX の ch_gym.gymfix で「Klasse 10」を Gymnasium に。
自前の単元は `tools/ch_gym.py`（build(spec)：spec(R) が title・short・meta・kb・ks・think・ex・mist・faq・sets=[(Titel, [(maker, n)])] を返す。mcq（neg=True）・z・fz・par・poly（{指数: 係数}、文字のキーは先に並ぶ）・lin・vec（Spaltenvektor .mx m1）・pt）と ch_gym_a（LGS mit 3 Unbekannten・Folgen・Reihen・gebrochenrationale Funktionen）・ch_gym_b（Vektoren・Skalarprodukt・Geraden und Ebenen・Kombinatorik・bedingte W.・Binomialverteilung）・ch_gym_c（Ableitung・Ableitungsregeln・Kurvendiskussion・Extremwertaufgaben・Stammfunktionen・Integral・Statistik）。
maker ごとの問題の数は scratchpad の mk.py のように 3000 回呼んで確かめる（足りないと pick_unique が止まる）。トピックに differenzial-und-integralrechnung・vektorgeometrie を足した（topic_defs_ch の $gym・$gout）。core.php の grade_standard() で基準名を Rahmenlehrplan に
Gymnasium 1: 1. potenzfunktionen ✓ 2. polynomfunktionen ✓ 3. gleichungssysteme-mit-drei-unbekannten ✓ 4. exponentialfunktionen ✓ 5. exponentielles-wachstum-und-zerfall ✓ 6. logarithmus ✓
Gymnasium 2: 1. bogenmass-und-kreisausschnitt ✓ 2. trigonometrie-am-einheitskreis ✓ 3. sinus-und-kosinusfunktion ✓ 4. sinussatz-und-kosinussatz ✓ 5. arithmetische-und-geometrische-folgen ✓ 6. reihen-und-grenzwerte ✓ 7. gebrochenrationale-funktionen-und-asymptoten ✓
Gymnasium 3: 1. vektoren ✓ 2. skalarprodukt-und-winkel ✓ 3. geraden-und-ebenen-im-raum ✓ 4. kombinatorik ✓ 5. bedingte-wahrscheinlichkeit ✓ 6. erwartungswert ✓ 7. binomialverteilung ✓
Gymnasium 4: 1. ableitung-und-tangente ✓ 2. ableitungsregeln ✓ 3. kurvendiskussion ✓ 4. extremwertaufgaben ✓ 5. stammfunktionen ✓ 6. bestimmtes-integral-und-flaechen ✓ 7. statistische-kennzahlen ✓
CH / Mathematik（Deutschschweiz）は Kindergarten〜9. Klasse と Gymnasium 1.〜4. Klasse まで完了。次はフランス語圏（PER）・イタリア語圏（Ticino）か、GDP 順で次の国

SE / Matematik（Lgr22, kursplanen i matematik。åk 1–3・4–6・7–9 の centralt innehåll を学年に分ける）— country `se`（name「Sverige」、lang `sv`、hreflang sv-se、standard「Lgr22」）、subject `matematik`、grade `arskurs-N`（name「Årskurs N」、unit.php で N+6〜N+7 歳と educationalLevel Grundskolan, lågstadiet／mellanstadiet／högstadiet）、A4。
生成スクリプトは `tools/se_a3.py [nummer…]`（seed は 95300 + 番号、単元は se_a3a（1〜12）・se_a3b（13〜23）の UNITS）、共通部品は `tools/se_common.py`（num（1 000 から空白区切り、ノーブレークスペース）・dec（コンマ）・kr（25 kr、öre なし）・u・ord_（trehundrafyrtiofem）・klocka_ord（kvart över tre、halv fyra = 3.30、fem i halv fyra）・hm（14.30）・Kids（hon/han）・mcq（誤答が足りないと近い数で補う、fill=False で None）・lesson（Så tänker du → Exempel → Vanliga fel）・make_unit（seo_title「X årskurs 3: arbetsblad i matematik med facit」、standard_code「Lgr22 åk 1–3 · Geometri」、standard_text の末尾に「(sammanfattning av det centrala innehållet …)」）・図：tallinje・positionstabell・basemat・stapel・streck・uppstallning・klocka）。
スウェーデン語、du で話しかける短い文。記号は × と :（割り算）、余りは「17 : 5 = 3 rest 2」。単位は mm cm dm m km mil、g hg kg、ml cl dl l。名詞の性に注意（ett klot、ett rätblock、ett äpple、halva pizzan）。
domain は Lgr22 の 6 分野（T Taluppfattning och tals användning／A Algebra／G Geometri／S Sannolikhet och statistik／F Samband och förändring／P Problemlösning）。standard_url は Skolverket の kursplan matematik。symmetri は DE Klasse 3 の生成スクリプトの図（grid・half・mirror・broken・shifted・four）を R を入れ替えて使う。
UI 文言は core.php の 'sv'（T と js_text、sep はノーブレークスペース、lc は 'mb'（mb_strtolower））、トピックは topics.php の `topic_defs_se()`（tal・addition-och-subtraktion・multiplikation-och-division・brak-decimaltal-och-procent・algebra・matning・geometri・statistik-och-sannolikhet、トピックの呼び名は「tema」）、topic.php・topics.php に $sv の文言。みんなでクイズ（mq.js）にはまだ sv の言語がない（英語で出る）

SE / Matematik / Årskurs 3（det första året med nationella prov）
1. tal-till-1000 ✓ 2. jamfora-och-ordna-tal ✓ 3. overslagsrakning-och-rimlighet ✓ 4. huvudrakning ✓ 5. addition-med-uppstallning ✓ 6. subtraktion-med-uppstallning ✓ 7. multiplikation-och-tabellerna ✓ 8. division ✓
9. problemlosning ✓ 10. enkla-brak ✓ 11. likheter-och-likhetstecknet ✓ 12. monster-och-talfoljder ✓ 13. dubbelt-och-halften ✓ 14. pengar ✓ 15. klockan-och-tid ✓ 16. langd ✓ 17. massa-och-volym ✓
18. geometriska-figurer ✓ 19. geometriska-kroppar ✓ 20. symmetri ✓ 21. lagesord-och-stegvisa-instruktioner ✓ 22. tabeller-och-diagram ✓ 23. slump-och-sannolikhet ✓
SE / Matematik / Årskurs 4–6（mellanstadiet。årskurs 6 が nationella prov の学年）— `python3 tools/se_m46.py 4|5|6 [nummer…]`（seed は 95000 + 100 × årskurs + 番号、単元の並びは se_m46.GRADES）。
単元の関数は lv（4・5・6）を受け取り、同じ slug でも範囲と問題が学年で変わる：se_m_a（tal-och-positionssystemet・avrundning-och-overslag・addition-och-subtraktion・multiplikation・division・prioriteringsregler・negativa-tal）、
se_m_b（brak・decimaltal・procent・ekvationer-och-uttryck・monster-och-talfoljder・proportionalitet）、se_m_c（langd-massa-och-volym・tid・omkrets-och-area・vinklar・geometriska-figurer-och-kroppar・symmetri・koordinatsystem・skala）、
se_m_d（tabeller-och-diagram・medelvarde-typvarde-och-median・sannolikhet・kombinatorik・problemlosning）。共通部品は `tools/se_m.py`（R・K・M（負の数も可、誤答が 3 つそろわないと None、値が同じ分数（5/10 と 1/2）は誤答にしない）・fr・fq・d（Fraction → コンマの小数）・tab・PLATS・MAXN）。
範囲：åk 4 は 100 000 まで・小数は hundradelar まで、åk 5 は 1 miljon まで・tusendelar・procent・negativa tal、åk 6 は 10 miljoner・bråk の異分母・2 段階の方程式・skala・volym。se_m46.build は文中の 4 桁以上の数を 1 000 の形にそろえる（SVG・タグと「år 1907」などの年は除く）。
図：角度・分度器・三角形は gen_au_maths_y5_angles、立方体の積み木は kr_pics56.iso_cubes、座標は de_k8.kosy（lo=0）
SE / Matematik / Årskurs 4: 1. tal-och-positionssystemet ✓ 2. avrundning-och-overslag ✓ 3. addition-och-subtraktion ✓ 4. multiplikation ✓ 5. division ✓ 6. problemlosning ✓ 7. brak ✓ 8. decimaltal ✓ 9. ekvationer-och-uttryck ✓ 10. monster-och-talfoljder ✓
11. langd-massa-och-volym ✓ 12. tid ✓ 13. omkrets-och-area ✓ 14. vinklar ✓ 15. geometriska-figurer-och-kroppar ✓ 16. symmetri ✓ 17. koordinatsystem ✓ 18. tabeller-och-diagram ✓ 19. sannolikhet ✓
SE / Matematik / Årskurs 5: 1. tal-och-positionssystemet ✓ 2. avrundning-och-overslag ✓ 3. addition-och-subtraktion ✓ 4. multiplikation ✓ 5. division ✓ 6. prioriteringsregler ✓ 7. negativa-tal ✓ 8. problemlosning ✓ 9. brak ✓ 10. decimaltal ✓ 11. procent ✓ 12. ekvationer-och-uttryck ✓
13. monster-och-talfoljder ✓ 14. proportionalitet ✓ 15. langd-massa-och-volym ✓ 16. tid ✓ 17. omkrets-och-area ✓ 18. vinklar ✓ 19. geometriska-figurer-och-kroppar ✓ 20. symmetri ✓ 21. koordinatsystem ✓ 22. tabeller-och-diagram ✓ 23. medelvarde-typvarde-och-median ✓ 24. sannolikhet ✓ 25. kombinatorik ✓
SE / Matematik / Årskurs 6: 1. tal-och-positionssystemet ✓ 2. avrundning-och-overslag ✓ 3. addition-och-subtraktion ✓ 4. multiplikation ✓ 5. division ✓ 6. prioriteringsregler ✓ 7. negativa-tal ✓ 8. problemlosning ✓ 9. brak ✓ 10. decimaltal ✓ 11. procent ✓ 12. ekvationer-och-uttryck ✓
13. monster-och-talfoljder ✓ 14. proportionalitet ✓ 15. langd-massa-och-volym ✓ 16. omkrets-och-area ✓ 17. vinklar ✓ 18. geometriska-figurer-och-kroppar ✓ 19. skala ✓ 20. koordinatsystem ✓ 21. tabeller-och-diagram ✓ 22. medelvarde-typvarde-och-median ✓ 23. sannolikhet ✓ 24. kombinatorik ✓
トピック（topic_defs_se）に samband-och-forandring（proportionalitet・skala・koordinat）と problemlosning を足した。prioritering→multiplikation-och-division、kombinatorik→statistik-och-sannolikhet
SE / Matematik / Årskurs 7–9（högstadiet）— `python3 tools/se_h79.py 7|8|9 [nummer…]`（seed は 97000 + 100 × årskurs + 番号、単元の並びは se_h79.GRADES）。
単元の関数は lv を受け取る：se_h_a（tal：negativa-tal・prioriteringsregler・delbarhet・brak・decimaltal・potenser・grundpotensform・reella-tal）、se_h_b（algebra：uttryck・ekvationer・mönster och formler・parenteser・formler・olikheter・kvadreringsreglerna・ekvationssystem・x²）、
se_h_c（samband：procent・förändringsfaktor・proportionalitet・funktioner・linjära funktioner・räta linjen・tolka grafer・ränta och lån・exponentiell förändring）、se_h_d（geometri：vinklar・polygoner・area・cirkeln・enheter・skala・volym・begränsningsarea・Pythagoras・likformighet・pyramid/kon/klot・cirkelsektorer）、se_h_e（lägesmått・spridningsmått・diagram・sannolikhet・kombinatorik・problemlösning）。
共通部品は `tools/se_h.py`（se_m の上に M（値が同じ誤答を落とす）・MN（数の答え、割り切れない誤答は落とす、° は空白なし）・MQ（選択肢を問題文に入れて重複を防ぐ）・expr・lin・par・sg・rd・sup・gen（Olles／Elias）・kosy・kurve・figure）。π は「Använd π ≈ 3,14」で答えを正確な小数に。連立は `<span class='sys'>`。図は tr_g.poly（unit_="" で数に単位を付けて渡す）・tr_g.parallel_fig・AU.shape_svg（ラベルが置けないと ValueError）・kr_pics56.box_svg・自前の solid（cylinder・kon・klot・pyramid・prisma）・ladagram
SE / Matematik / Årskurs 7: 1. negativa-tal ✓ 2. prioriteringsregler ✓ 3. delbarhet-och-primtal ✓ 4. brak ✓ 5. decimaltal ✓ 6. potenser-och-kvadratrotter ✓ 7. procent ✓ 8. algebraiska-uttryck ✓ 9. ekvationer ✓ 10. monster-och-formler ✓ 11. proportionalitet ✓ 12. vinklar ✓ 13. omkrets-och-area ✓ 14. cirkeln ✓ 15. enheter ✓ 16. lagesmatt ✓ 17. sannolikhet ✓ 18. problemlosning ✓
SE / Matematik / Årskurs 8: 1. potenser ✓ 2. grundpotensform-och-prefix ✓ 3. parenteser-och-faktorisering ✓ 4. ekvationer ✓ 5. formler ✓ 6. olikheter ✓ 7. procent-och-forandringsfaktor ✓ 8. funktioner-och-grafer ✓ 9. proportionalitet ✓ 10. skala ✓ 11. vinklar-och-polygoner ✓ 12. prisma-och-cylinder ✓ 13. begransningsarea ✓ 14. tabeller-och-diagram ✓ 15. kombinatorik ✓ 16. sannolikhet ✓ 17. problemlosning ✓
SE / Matematik / Årskurs 9（nationella prov）: 1. reella-tal ✓ 2. kvadreringsreglerna ✓ 3. ekvationssystem ✓ 4. ekvationer-med-x2 ✓ 5. linjara-funktioner ✓ 6. rata-linjens-ekvation ✓ 7. tolka-grafer ✓ 8. ranta-och-lan ✓ 9. exponentiell-forandring ✓ 10. pythagoras-sats ✓ 11. likformighet ✓ 12. pyramid-kon-och-klot ✓ 13. cirkelsektorer ✓ 14. spridningsmatt ✓ 15. sannolikhet ✓ 16. problemlosning ✓
SE / Matematik / Årskurs 1–2（lågstadiet）— `python3 tools/se_l12.py 1|2 [nummer…]`（seed は 96000 + 100 × årskurs + 番号）、単元は `tools/se_l.py` の UNITS（lv = 1, 2）。絵は k_pics（P() で svenska aria-label、SAK で物の名前と en/ett）、åk 3 の問題関数を maker(B.u16, "matt") で取り出し lim(mk, 100) で数を絞って再利用（symmetri・lägesord・diagram・slump・figurer och kroppar・längd）。åk 1 は 20 まで（talraden は 100 まで）、åk 2 は 100 まで
SE / Matematik / Årskurs 1: 1. tal-till-20 ✓ 2. talraden-till-100 ✓ 3. jamfora-tal ✓ 4. talkamrater ✓ 5. addition-till-10 ✓ 6. subtraktion-till-10 ✓ 7. addition-och-subtraktion-till-20 ✓ 8. problemlosning ✓ 9. dubbelt-och-halften ✓ 10. monster ✓ 11. pengar ✓ 12. klockan ✓ 13. langd-och-vikt ✓ 14. geometriska-figurer ✓ 15. lagesord ✓ 16. tabeller-och-diagram ✓
SE / Matematik / Årskurs 2: 1. tal-till-100 ✓ 2. tiotal-och-ental ✓ 3. jamfora-och-ordna-tal ✓ 4. udda-och-jamna-tal ✓ 5. huvudrakning ✓ 6. addition-och-subtraktion-till-100 ✓ 7. problemlosning ✓ 8. multiplikation ✓ 9. delning ✓ 10. halvor-och-fjardedelar ✓ 11. monster ✓ 12. pengar ✓ 13. klockan ✓ 14. langd ✓ 15. geometriska-figurer-och-kroppar ✓ 16. symmetri ✓ 17. lagesord-och-programmering ✓ 18. tabeller-och-diagram ✓ 19. slump-och-chans ✓
トピック（topic_defs_se）に potenser-och-reella-tal（Potenser, primtal och reella tal）を足し、samband-och-forandring を「Proportionalitet, funktioner och grafer」に。algebra の out に rata-linjen
SE / Matematik / Förskoleklass（6 歳、Lgr22 kapitel 3）— grade `forskoleklass`（name「Förskoleklass」、sort 0、unit.php で typicalAgeRange 6-7）。`python3 tools/se_f.py [nummer…]`（seed は 96000 + 番号）。
単元は se_f.UNITS（se_l の åk 1–2 の問題関数を名前で取り出し、lim で数を 10〜20 までに絞る。「delning:dela」のように別の単元の関数も使える）。standard_code は「Lgr22 förskoleklass · Taluppfattning och tals användning」、core.php の grade_standard() で基準名を「Lgr22, förskoleklassen」に
1. rakna-till-20 ✓ 2. talraden ✓ 3. jamfora-antal ✓ 4. talkamrater-till-10 ✓ 5. lagga-till ✓ 6. ta-bort ✓ 7. dubbelt-och-dela-lika ✓ 8. monster ✓ 9. former ✓ 10. lagesord ✓ 11. langd-och-vikt ✓ 12. pengar ✓ 13. klockan-och-tid ✓ 14. sortera-och-rakna ✓

SE / Matematik / Gymnasiet（Gy25 ämnesplan i matematik、naturvetenskaps- och teknikprogrammet の c 系列）— grade `matematik-1c`・`matematik-2c`・`matematik-3c`・`matematik-4`・`matematik-5`（name「Matematik nivå 1c」…、sort 10〜14、unit.php で 16〜19 歳と educationalLevel「Gymnasieskolan」、grade_standard() は「Ämnesplan i matematik för gymnasieskolan (Gy25)」）。
`python3 tools/se_gy.py 1c|2c|3c|4|5 [nummer…]`（seed は 98000 + 1000 × ORDER.index(nivå) + 番号、単元の並びは se_gy.COURSES）。単元は `tools/se_g1.py`〜`se_g5.py` の UNITS（引数なしの関数）、共通部品は `tools/se_g.py`（se_h の上に take（åk 7–9 の単元関数から問題関数を取り出す）・nz・xp・pol（{指数: 係数} → 多項式）・deriv・ev・integ・U・graf）。se_g3 に P_（′）・ps・frac_html・rpol・ekx（e<sup>kx</sup>）、se_g4 に cx（a + bi）・pis（π の倍数）・sinv/cosv（特別角の値）・MF（分数の答え）。
standard_code は「Gy25 Matematik nivå 3c · Differential- och integralkalkyl」、standard_url は Skolverket のämnesplan（MATE は 1c・2c、MAT は 3c 以上、se_common.STD_URL_GY）。DOMAIN に FK・AF・TV・SS・LG・DI・KT・TR・DE・DM・PT を足した。talbaser は 2 進数を 1 000 区切りにしないよう se_gy が除外する。
トピック（topic_defs_se）に trigonometri（Trigonometri och vektorer）・derivata-och-integraler・diskret-matematik（Diskret matematik, logik och bevis）を足した
Matematik nivå 1c: 1. potenser-och-rotter ✓ 2. algebra-och-faktorisering ✓ 3. ekvationer-och-formler ✓ 4. funktioner ✓ 5. linjara-funktioner ✓ 6. linjara-olikheter ✓ 7. exponentialfunktioner ✓ 8. potensekvationer ✓ 9. forandringsfaktor ✓ 10. trigonometri ✓ 11. vektorer ✓ 12. sannolikhet ✓ 13. statistik-och-kallkritik ✓ 14. ranta-och-amortering ✓
Matematik nivå 2c: 1. ekvationssystem ✓ 2. kvadreringsreglerna-och-konjugatregeln ✓ 3. andragradsekvationer ✓ 4. andragradsfunktioner ✓ 5. logaritmer ✓ 6. exponentialekvationer ✓ 7. rotekvationer ✓ 8. standardavvikelse-och-percentiler ✓ 9. normalfordelning ✓ 10. regression-och-korrelation ✓ 11. logik-och-bevis ✓ 12. geometriska-satser ✓
Matematik nivå 3c: 1. absolutbelopp-och-rationella-uttryck ✓ 2. polynom ✓ 3. gransvarden ✓ 4. derivatans-definition ✓ 5. deriveringsregler ✓ 6. tangenter ✓ 7. talet-e-och-ln ✓ 8. extrempunkter-och-andraderivata ✓ 9. optimering ✓ 10. primitiva-funktioner ✓ 11. integraler ✓ 12. triangelsatser ✓
Matematik nivå 4: 1. komplexa-tal-i-rektangular-form ✓ 2. komplexa-tal-i-polar-form ✓ 3. polynomekvationer-och-faktorsatsen ✓ 4. enhetscirkeln-och-radianer ✓ 5. trigonometriska-formler ✓ 6. trigonometriska-ekvationer ✓ 7. trigonometriska-grafer ✓ 8. kedjeregeln ✓ 9. produkt-och-kvotregeln ✓ 10. grafer-och-asymptoter ✓ 11. integraler-och-volymer ✓
Matematik nivå 5: 1. differentialekvationer-av-forsta-ordningen ✓ 2. differentialekvationer-av-andra-ordningen ✓ 3. tillampningar-av-differentialekvationer ✓ 4. mangdlara ✓ 5. kombinatorik ✓ 6. talteori-och-kongruensrakning ✓ 7. talbaser ✓ 8. rekursiva-talfoljder ✓ 9. bevismetoder-och-induktion ✓ 10. grafer-och-natverk ✓
SE / Matematik は förskoleklass・årskurs 1〜9・gymnasiet（nivå 1c〜5）まで完了。次は GDP 順で次の国（a・b 系列（1a・1b・2a・2b）は必要なら後で）

NG / Mathematics（NERDC 9-Year Basic Education Curriculum。単元の順は Primary の first・second・third term の scheme of work）— country `ng`（name「Nigeria」、lang en、hreflang en-ng、standard「NERDC 9-Year Basic Education Curriculum: Mathematics」）、subject `maths`（name「Mathematics」）、grade `primary-N`（name「Primary N」、unit.php で N+5〜N+6 歳と educationalLevel「Primary school (9-Year Basic Education)」）、A4。
`python3 tools/ng_p4.py [番号…]`（seed は 150400 + 番号、再利用するモジュールの R は 1509NN）。単元は ng_p4.units() の U(...)、自前の問題は `tools/ng_p4a.py`（skip counting・words・比較・÷10〜50・LCM・HCF・小数・平方・naira と kobo・profit and loss・open sentences・km/m・kg/g・litres/cl・calendar・cardinal points（compass_svg・cp_map）・horizontal/vertical・2D/3D・mode・chance、Roman numerals の rm_write）。
共通部品は `tools/ng_common.py`（ph_common の写し：ナイジェリアの名前と都市、ng_text（US→英国式の綴り、hundred and、pesos→naira、Grade/Year N→Primary N、learners→pupils、standard form→figures）、localize（他国とフィリピンの名前・地名をナイジェリアのものに）、LEAKS、naira（₦1,250.50）、make（seo_title「X – Primary 4 Mathematics Worksheets with Answers (NERDC)」））。US・UK・SG・PH・AU の生成スクリプトの問題関数を mod() で adopt して再利用。
1,000 以上はカンマ、小数は点。お金は ₦ と kobo（₦1 = 100 kobo）。容量は litres と cl。INCH の正規表現が「982 in Roman」「205,040 in words」に当たるので、数の直後に in を書かない。
standard_code は「Primary 4: Number and Numeration」（Number and Numeration／Basic Operations／Algebraic Processes／Measurement／Geometry／Everyday Statistics）、standard_url は https://nerdc.gov.ng/ 。topic_gb() に ng、topics.php に ng の調整（open-sentences→algebra、lowest-common-multiple→factors-and-multiples、decimal-fractions は decimals だけ）

NG / Mathematics / Primary 4
1. whole-numbers-up-to-one-million ✓ 2. skip-counting ✓ 3. comparing-and-ordering-numbers ✓ 4. roman-numerals ✓ 5. addition-and-subtraction ✓ 6. multiplication ✓ 7. division ✓ 8. lowest-common-multiple ✓
9. factors-and-highest-common-factor ✓ 10. fractions ✓ 11. equivalent-fractions-and-adding-fractions ✓ 12. decimal-fractions ✓ 13. multiplying-and-dividing-decimals ✓ 14. squares-and-square-roots ✓ 15. estimation-and-rounding ✓
16. money ✓ 17. open-sentences ✓ 18. length ✓ 19. weight ✓ 20. perimeter-and-area ✓ 21. time ✓ 22. capacity ✓ 23. plane-shapes-symmetry-and-angles ✓ 24. 3d-shapes ✓ 25. everyday-statistics ✓
Primary 1–3・5–6・JSS 1–3 の生成スクリプトは `tools/ng_p1.py`〜`ng_p6.py`・`ng_j1.py`〜`ng_j3.py`（`python3 tools/ng_p5.py [番号…]`。seed は 150N00 + 番号（JSS は 160N00）、再利用するモジュールは 15N9xx・16N9xx）。共通の土台は `tools/ng_unit.py`：
units() に U(slug, 分野, 基準の要約, title, short, meta, key_big, key_sub, sets, think, examples, mistakes, faq) を並べ、main(grade, label, units, base) を呼ぶ。セットの部品は co(自前の maker, 数)、cx(他国の one_x, 数)（お金の問題は落とす）、rs(他国のモジュール, "set_x", 数)（引数は名前から自動：rnd・seen・P・PK・pos・people など。足りないときは rs(..., J=...) で渡す）。
build_sets2 は部品が足りないとき同じセットの他の部品で埋め、他国のセット関数が 4 秒以上かかると打ち切る（無限ループ対策）。le(n) は問題文と正解の数を n 以下に絞る。
自前の問題は `tools/ng_p5a.py`（2 進数・他の進法・温度・利子・割引・手数料・VAT 7.5%・割賦・方位・平均・時刻・速さ・比・2 乗と 3 乗・quantitative reasoning・円）、`tools/ng_low.py`（₦ の硬貨と紙幣の絵 money_svg と LEVEL["MAX"] でお金の上限、Primary 3 の約数、同分母の分数、Primary 1 の絵の問題 p1_*）、`tools/ng_ja.py`（他の進法の計算、複利・減価償却、変分、方程式の文章題）。
ng_common：LABEL（"Primary 5"・"JSS 1"、seo_title に使う）、JSS では "in standard form" を "in figures" に直さない、Year/Grade 7〜9 → JSS 1〜3、ones → units、ℓ → litres、cu cm → cm³、rectangular prism → cuboid、数の空白区切り（70 000）→ カンマ、4 桁以上の小数にもカンマ、"+ −5" → "− 5"、"a octagon" → "an octagon"。adopt は文字列のリストの PLACES だけを置き換える。
2 進数は 1011₂（下付き数字の前の数にはカンマを付けない）。"23 in base b" のように数の直後に in を書かない（INCH で落ちる）。他国のお金（£・$）の問題は ₦ にすると金額が非現実的なので使わない（自前の naira の問題を使う）。
JSS の分野は Number and Numeration／Basic Operations／Algebraic Processes／Mensuration and Geometry／Everyday Statistics、standard_code は「JSS 1: Algebraic Processes」。unit.php で JSS は 12〜15 歳と educationalLevel「Junior Secondary School (Upper Basic Education)」。
トピック（topics.php の ng）：directed-numbers→integers、lcm-and-hcf→factors-and-multiples、commercial-arithmetic・compound-interest→money、approximation→rounding、variation→ratios、quantitative-reasoning→algebra、新しいトピック number-bases（Number Bases）
NG / Mathematics / Primary 1: 1. counting-objects ✓ 2. numbers-up-to-100 ✓ 3. tens-and-units ✓ 4. comparing-numbers ✓ 5. counting-in-2s-5s-and-10s ✓ 6. addition ✓ 7. subtraction ✓ 8. addition-and-subtraction-word-problems ✓ 9. halves-and-quarters ✓ 10. sorting-and-pictograms ✓ 11. money ✓ 12. length-and-capacity ✓ 13. time ✓ 14. shapes ✓
NG / Mathematics / Primary 2: 1. numbers-up-to-200 ✓ 2. counting-in-2s-5s-and-10s ✓ 3. odd-and-even-numbers ✓ 4. addition ✓ 5. subtraction ✓ 6. addition-and-subtraction-word-problems ✓ 7. multiplication ✓ 8. division ✓ 9. fractions ✓ 10. money ✓ 11. length ✓ 12. weight-and-capacity ✓ 13. time ✓ 14. shapes ✓ 15. pictograms ✓
NG / Mathematics / Primary 3: 1. numbers-up-to-999 ✓ 2. odd-and-even-numbers-and-comparing ✓ 3. fractions ✓ 4. equivalent-and-ordering-fractions ✓ 5. addition ✓ 6. subtraction ✓ 7. addition-and-subtraction-word-problems ✓ 8. adding-and-subtracting-fractions ✓ 9. multiplication ✓ 10. division ✓ 11. factors ✓ 12. money ✓ 13. length ✓ 14. perimeter-and-area ✓ 15. capacity ✓ 16. weight ✓ 17. time ✓ 18. calendar ✓ 19. shapes-and-symmetry ✓ 20. pictograms ✓
NG / Mathematics / Primary 5: 1. whole-numbers-up-to-millions ✓ 2. roman-numerals ✓ 3. addition-and-subtraction ✓ 4. multiplication-and-division ✓ 5. prime-numbers-factors-and-multiples ✓ 6. fractions ✓ 7. ratio ✓ 8. adding-and-subtracting-fractions ✓ 9. multiplying-and-dividing-fractions ✓ 10. squares-and-square-roots ✓ 11. estimation-and-rounding ✓ 12. decimals ✓ 13. percentages ✓ 14. algebraic-processes ✓ 15. commercial-arithmetic ✓ 16. perimeter-and-area ✓ 17. volume-and-capacity ✓ 18. time ✓ 19. temperature ✓ 20. bearings-and-directions ✓ 21. angles ✓ 22. plane-shapes ✓ 23. three-dimensional-shapes ✓ 24. length-and-weight ✓ 25. binary-numbers ✓ 26. data-presentation ✓ 27. mean-median-and-mode ✓
NG / Mathematics / Primary 6（Common Entrance）: 1. whole-numbers-up-to-billions ✓ 2. number-bases ✓ 3. factors-lcm-and-hcf ✓ 4. fractions ✓ 5. decimals ✓ 6. percentages ✓ 7. ratio-and-proportion ✓ 8. squares-cubes-and-roots ✓ 9. order-of-operations ✓ 10. algebraic-expressions-and-equations ✓ 11. commercial-arithmetic ✓ 12. length-weight-and-capacity ✓ 13. perimeter-and-area ✓ 14. circles ✓ 15. volume ✓ 16. speed-distance-and-time ✓ 17. angles ✓ 18. plane-shapes-and-solids ✓ 19. averages ✓ 20. data-presentation ✓ 21. probability ✓ 22. quantitative-reasoning ✓
NG / Mathematics / JSS 1: 1. whole-numbers-and-place-value ✓ 2. lcm-and-hcf ✓ 3. fractions ✓ 4. decimals-and-percentages ✓ 5. estimation-and-approximation ✓ 6. number-bases ✓ 7. directed-numbers ✓ 8. order-of-operations ✓ 9. algebraic-expressions ✓ 10. simple-equations ✓ 11. perimeter-and-area ✓ 12. volume-of-cubes-and-cuboids ✓ 13. angles ✓ 14. plane-and-solid-shapes ✓ 15. data-presentation ✓ 16. averages ✓
NG / Mathematics / JSS 2: 1. number-bases ✓ 2. standard-form ✓ 3. approximation-and-significant-figures ✓ 4. squares-and-square-roots ✓ 5. directed-numbers ✓ 6. percentages ✓ 7. commercial-arithmetic ✓ 8. ratio-and-proportion ✓ 9. expansion-and-factorisation ✓ 10. linear-equations ✓ 11. graphs-of-linear-equations ✓ 12. angles-in-parallel-lines-and-polygons ✓ 13. area-of-plane-shapes ✓ 14. volume-of-prisms-and-cylinders ✓ 15. pythagoras-theorem ✓ 16. statistics ✓ 17. probability ✓
NG / Mathematics / JSS 3（BECE）: 1. indices ✓ 2. compound-interest-and-depreciation ✓ 3. variation ✓ 4. factorisation-of-quadratic-expressions ✓ 5. simultaneous-linear-equations ✓ 6. change-of-subject-of-formula ✓ 7. linear-inequalities ✓ 8. similar-shapes ✓ 9. trigonometry ✓ 10. area-and-volume-of-solids ✓ 11. arcs-and-sectors ✓ 12. bearings-and-distances ✓ 13. data-presentation ✓ 14. measures-of-central-tendency ✓ 15. probability ✓
NG / Mathematics / Kindergarten（Nursery 2・KG、5〜6歳、Primary 1 の前の年。grade `kindergarten`（sort 0）、unit.php で educationalLevel Kindergarten / Nursery 2 / ECCDE）— `python3 tools/ng_k.py`（seed は 150000 + 番号、再利用するモジュールは 1580NN）。10 まで（数えるのは 20 まで）、とても短い文、ほぼ全問に絵。
US Kindergarten（gk、引数 K は ng_unit.ARG で Kids）・AU Foundation・SG Primary 1 ordinal（nm は Names）の問題関数を rs() で再利用し、ng_low の p1_* とお金（LEVEL["MAX"] = 50）を足す。noaus で koala・footy などと「1 blue dots」の文法の誤りを落とす。分野は TH_K（Number and Numeration／Basic Operations／Patterns／Measurement／Shapes and Space／Sorting and Data）
1. counting-to-10 ✓ 2. numbers-to-20 ✓ 3. comparing-numbers ✓ 4. ordinal-numbers ✓ 5. number-bonds-to-10 ✓ 6. adding-to-10 ✓ 7. taking-away-within-10 ✓ 8. sharing-and-grouping ✓ 9. naira-money ✓ 10. comparing-length-weight-and-capacity ✓ 11. days-and-times-of-day ✓ 12. shapes ✓ 13. position-and-direction ✓ 14. patterns ✓ 15. sorting-and-data ✓
NG / Mathematics / SSS 1〜3（Senior Secondary School General Mathematics、WAEC・NECO の範囲。SSS 3 が試験の学年）— grade `sss-1`〜`sss-3`（sort 10〜12、unit.php で 15〜18 歳と educationalLevel Senior Secondary School）。`python3 tools/ng_s1.py`〜`ng_s3.py`（seed は 1701NN・1702NN・1703NN、再利用するモジュールは 1719NN・1729NN・1739NN）。分野は ng_s1.TH_S（Number and Numeration／Algebraic Processes／Mensuration／Geometry／Trigonometry／Statistics and Probability／Introductory Calculus／Vectors and Transformation）。
SG Sec 2–4・UK Year 8–9・US Algebra 1/2・Geometry・Precalculus・IN Class 9–12 の one_x を cx() で再利用、自前の問題は `tools/ng_sa.py`（modular arithmetic・logarithms（log 2 = 0.3010 など）・logical reasoning・percentage error・linear と quadratic の連立・微分（d_*）・積分（i_*）・longitude and latitude（R = 6400 km、π = 22/7）・shares・income tax・annuity・loan・0°〜360° の三角比（t_*））。mcq は負の int を落とすので、負の数は sn() で文字列にして渡す。
ng_common：GRADE が sss のとき m∠ → ∠、to the nearest tenth → correct to 1 decimal place、slope → gradient、「+ −分数」→「− 分数」。Grade/Class 10–12 → SSS 1–3。インドの名前・地名、₹・rupee・lakh・India を LEAKS に。「foot of the tower」は INCH にしない。ng_ok は ng_text 後に選択肢が重なる問題を落とす。IN の一部の生成スクリプト（gen_in_maths_c11_sets など）は import すると自分の JSON を書き直す（内容は同じ）。US Algebra 2 の三角関数のグラフは弧度法なので使わない（SSS は度）
SSS 1: 1. number-bases ✓ 2. modular-arithmetic ✓ 3. indices-and-standard-form ✓ 4. logarithms ✓ 5. sets-and-venn-diagrams ✓ 6. logical-reasoning ✓ 7. quadratic-equations ✓ 8. lengths-and-areas-of-plane-shapes ✓ 9. surface-area-and-volume-of-solids ✓ 10. trigonometric-ratios ✓ 11. angles-of-elevation-and-depression ✓ 12. bearings ✓ 13. data-presentation ✓ 14. measures-of-central-tendency ✓ 15. probability ✓
SSS 2: 1. approximation-and-percentage-error ✓ 2. sequences-and-series ✓ 3. completing-the-square-and-quadratic-formula ✓ 4. simultaneous-linear-and-quadratic-equations ✓ 5. linear-inequalities ✓ 6. algebraic-fractions ✓ 7. graphs-of-quadratic-functions ✓ 8. circle-theorems ✓ 9. chords-and-tangents ✓ 10. sine-and-cosine-rules ✓ 11. trigonometric-graphs-and-angles ✓ 12. bearings-and-distances ✓ 13. cumulative-frequency ✓ 14. measures-of-dispersion ✓ 15. probability-of-combined-events ✓
SSS 3: 1. surds ✓ 2. matrices-and-determinants ✓ 3. coordinate-geometry ✓ 4. differentiation ✓ 5. applications-of-differentiation ✓ 6. integration ✓ 7. longitude-and-latitude ✓ 8. vectors ✓ 9. transformations ✓ 10. commercial-arithmetic ✓ 11. permutations-and-combinations ✓
トピック（topics.php の ng）：cumulative-frequency・measures-of-dispersion→data-and-graphs、chords-and-tangents→circles、integration→calculus、longitude-and-latitude→measurement
NG / Mathematics は Kindergarten〜SSS 3 まで完了。mq-geo.js と mq.php の MQ_GEO に ng を足した（2026-11-26）

VN / Toán（Chương trình giáo dục phổ thông 2018、Thông tư 32/2018/TT-BGDĐT の Chương trình môn Toán。単元は SGK Toán «Kết nối tri thức với cuộc sống» の順）— country `vn`（name「Việt Nam」、lang `vi`、hreflang vi-vn、standard「Chương trình GDPT 2018」）、subject `toan`（Toán）、grade `lop-N`（name「Lớp N」）、A4。
生成は `python3 tools/vn_run.py 学年 [sort…]`（seed は 50000 + 100 × 学年 + sort）、単元は `tools/vn_l1.py`〜`vn_l5.py` の UNITS（U(slug, dom, std, title, short, meta, kb, ks, think, ex, mist, faq, sets)）、汎用の問題関数は `tools/vn_p.py`（add・sub・mul・div・div_rem・word_add・word_sub（場面ごとに数の上限）・place_value・lam_tron など）、共通部品は `tools/vn_common.py`（num（4 けたはそのまま、5 けた以上はノーブレークスペース 10 000）・dec（コンマ）・dong（5000 đồng）・doc（数詞：mốt・tư・lăm・linh・không trăm）・mcq・lesson（Cách làm → Ví dụ → Lỗi thường gặp）・make_unit・pic・tia_so・khoi・bieu_do_cot・dong_ho・dat_tinh・tien_svg（100〜500 000 đồng の紙幣））。
ベトナム語、短い文。記号は × と :（割り算）、余りは「17 : 5 = 3 (dư 2)」。時刻は「8 giờ 15 phút」。曜日は文中「thứ Hai」、選択肢「Thứ Hai」。小数はコンマ、π は 3,14。lớp 5 の vn_l5.mcq は誤答が 3 つそろわないと None。
domain は Tiểu học が S Số và phép tính／H Hình học và đo lường／T Một số yếu tố thống kê và xác suất（THCS・THPT 用の DOMAIN_THCS・DOMAIN_THPT もある）。standard_code は「Lớp 5 · Số và phép tính」、standard_url は thuvienphapluat の Thông tư 32、seo_title は「Tỉ số phần trăm lớp 5: phiếu bài tập Toán có đáp án」。title ≤ 60・key_big ≤ 50・key_sub ≤ 95 を assert。
問題文の重複判定は SVG も含むので、絵が同じで文だけ違う問題は作れない。プールは scratchpad の vnpool.py で数える。トピックは topics.php の `topic_defs_vn()`（単元 slug を ^(…)$ で列挙。vn の単元を足したら tp ごとに slug を足す）と fields.php の MQ_TOPIC_FIELD。core.php・views に vi の文言
VN / Toán / Lớp 1: cac-so-tu-0-den-10 nhieu-hon-it-hon-bang-nhau so-sanh-so may-va-may hinh-phang phep-cong-trong-pham-vi-10 phep-tru-trong-pham-vi-10 luyen-tap-cong-tru-trong-pham-vi-10 khoi-lap-phuong-khoi-hop-chu-nhat-va-vi-tri cac-so-co-hai-chu-so so-sanh-so-co-hai-chu-so do-do-dai-xang-ti-met phep-cong-phep-tru-khong-nho-trong-pham-vi-100 xem-gio-dung-va-cac-ngay-trong-tuan ✓
VN / Toán / Lớp 2: so-hang-tong-so-bi-tru-so-tru-hieu bai-toan-ve-nhieu-hon-it-hon phep-cong-qua-10-trong-pham-vi-20 phep-tru-qua-10-trong-pham-vi-20 ki-lo-gam-va-lit phep-cong-co-nho-trong-pham-vi-100 phep-tru-co-nho-trong-pham-vi-100 diem-doan-thang-duong-gap-khuc-hinh-tu-giac ngay-gio-gio-phut-ngay-thang phep-nhan-bang-nhan-2-bang-nhan-5 phep-chia-bang-chia-2-bang-chia-5 khoi-tru-khoi-cau cac-so-trong-pham-vi-1000 met-ki-lo-met phep-cong-phep-tru-trong-pham-vi-1000 bieu-do-tranh-va-kha-nang-xay-ra tien-viet-nam ✓
VN / Toán / Lớp 3: tim-thanh-phan-trong-phep-cong-phep-tru bang-nhan-3-4-bang-chia-3-4 bang-nhan-6-7-8-9-bang-chia-6-7-8-9 tim-thanh-phan-trong-phep-nhan-phep-chia mot-phan-may trung-diem-hinh-tron-goc-vuong nhan-so-co-hai-chu-so-voi-so-co-mot-chu-so gap-len-giam-di-mot-so-lan phep-chia-het-phep-chia-co-du bai-toan-giai-bang-hai-buoc-tinh mi-li-met-gam-mi-li-lit-nhiet-do nhan-chia-so-co-ba-chu-so-voi-so-co-mot-chu-so bieu-thuc-so so-sanh-so-lon-gap-may-lan-so-be cac-so-den-10-000 chu-vi-va-dien-tich cong-tru-nhan-chia-trong-pham-vi-10-000 cac-so-den-100-000 cong-tru-trong-pham-vi-100-000 xem-dong-ho-thang-nam tien-viet-nam-den-100-000-dong nhan-chia-trong-pham-vi-100-000 bang-so-lieu-kha-nang-xay-ra ✓
VN / Toán / Lớp 4: goc-nhon-goc-tu-goc-bet-do-goc so-co-nhieu-chu-so-hang-va-lop so-sanh-va-lam-tron-so-co-nhieu-chu-so yen-ta-tan de-xi-met-vuong-met-vuong-mi-li-met-vuong giay-the-ki tinh-chat-phep-cong-phep-nhan-tinh-thuan-tien tim-hai-so-khi-biet-tong-va-hieu duong-thang-vuong-goc-song-song-hinh-binh-hanh-hinh-thoi nhan-voi-so-co-mot-chu-so-va-nhan-voi-10-100-1000 nhan-voi-so-co-hai-chu-so chia-cho-so-co-mot-chu-so-va-hai-chu-so so-trung-binh-cong day-so-lieu-bieu-do-cot phan-so-tinh-chat-co-ban-rut-gon quy-dong-mau-so-so-sanh-phan-so phep-cong-phep-tru-phan-so phep-nhan-phep-chia-phan-so ✓
VN / Toán / Lớp 5: phan-so-thap-phan-hon-so so-thap-phan so-sanh-lam-tron-so-thap-phan viet-so-do-duoi-dang-so-thap-phan-hec-ta cong-tru-so-thap-phan nhan-so-thap-phan chia-so-thap-phan hinh-tam-giac-dien-tich-hinh-tam-giac hinh-thang-dien-tich-hinh-thang duong-tron-chu-vi-dien-tich-hinh-tron ti-so-ti-le-ban-do tim-hai-so-biet-tong-hieu-va-ti-so ti-so-phan-tram the-tich-don-vi-do-the-tich dien-tich-the-tich-hinh-hop-chu-nhat-hinh-lap-phuong so-do-thoi-gian-cong-tru-nhan-chia van-toc-quang-duong-thoi-gian bieu-do-hinh-quat-tron-ti-so-xuat-hien ✓
VN / Toán / Lớp 6–12（THCS・THPT）— 単元は `tools/vn_l6.py`〜`vn_l12.py` の UNITS、共通部品は `tools/vn_hs.py`（M（誤答が 3 つそろわないと None）・fq・dz（割り切れないと ValueError）・sn・par・sup・pw・poly([a_n..a_0], var)・terms([(係数, 単項)])・lin・rt（(k, m) を返す。文字列は sqrt_s）・surd・S(セット名, (maker, 数)…)・mkn・bank・plot・figure）。
domain は THCS（6–9）が S Số và đại số／H Hình học và đo lường／T Thống kê và xác suất、THPT（10–12）の S は Đại số và một số yếu tố giải tích。区間は [2; 5)、点は (x; y)、ベクトルは <span class='vec'>AB</span>、組合せは C<sub>n</sub><sup>k</sup>、連立は <span class='sys'>、π の答えは「12π cm²」。
vn_common.num はほかの国の部品に書きかえられないよう自前（5 けた以上はノーブレークスペース）、vn_run は build の最初に de_common.num = vn_common.num にする。プールの数は scratchpad の vnpool.py（`python3 vnpool.py 学年`）で確かめる
トピック（topic_defs_vn）に so-nguyen-so-thuc-luy-thua・ti-le-va-ti-le-thuc・bieu-thuc-dai-so-va-phuong-trinh・ham-so-va-do-thi・luong-giac・day-so-cap-so・giai-tich を足した（fields.php の MQ_TOPIC_FIELD にも）
VN / Toán / Lớp 6: tap-hop-cac-so-tu-nhien phep-tinh-voi-so-tu-nhien-luy-thua dau-hieu-chia-het so-nguyen-to-uoc-va-boi uoc-chung-lon-nhat-boi-chung-nho-nhat so-nguyen phep-tinh-voi-so-nguyen hinh-phang-trong-thuc-tien hinh-co-truc-doi-xung-tam-doi-xung phan-so phep-tinh-voi-phan-so so-thap-phan-ti-so-phan-tram diem-duong-thang-tia-doan-thang goc du-lieu-va-bieu-do xac-suat-thuc-nghiem ✓
VN / Toán / Lớp 7: so-huu-ti phep-tinh-voi-so-huu-ti so-thuc-can-bac-hai goc-va-duong-thang-song-song tam-giac-bang-nhau tam-giac-can-duong-trung-truc bieu-do-hinh-quat-va-bieu-do-doan-thang ti-le-thuc-day-ti-so-bang-nhau dai-luong-ti-le-thuan-ti-le-nghich bieu-thuc-dai-so-da-thuc-mot-bien phep-tinh-voi-da-thuc-mot-bien bien-co-va-xac-suat-cua-bien-co quan-he-giua-cac-yeu-to-trong-tam-giac hinh-hop-chu-nhat-lang-tru-dung ✓
VN / Toán / Lớp 8: don-thuc-va-da-thuc-nhieu-bien phep-tinh-voi-da-thuc-nhieu-bien hang-dang-thuc-dang-nho phan-tich-da-thuc-thanh-nhan-tu tu-giac dinh-li-thales-duong-trung-binh du-lieu-va-bieu-do phan-thuc-dai-so phuong-trinh-bac-nhat-mot-an ham-so-bac-nhat-va-do-thi xac-suat-cua-bien-co tam-giac-dong-dang dinh-li-pythagore hinh-chop-tam-giac-deu-hinh-chop-tu-giac-deu ✓
VN / Toán / Lớp 9: he-hai-phuong-trinh-bac-nhat-hai-an giai-bai-toan-bang-cach-lap-he-phuong-trinh phuong-trinh-quy-ve-phuong-trinh-bac-nhat bat-phuong-trinh-bac-nhat-mot-an can-bac-hai-va-can-bac-ba bien-doi-don-gian-bieu-thuc-chua-can ti-so-luong-giac-cua-goc-nhon he-thuc-giua-canh-va-goc-cua-tam-giac-vuong duong-tron-vi-tri-tuong-doi-tiep-tuyen do-dai-cung-tron-dien-tich-hinh-quat ham-so-y-ax2 phuong-trinh-bac-hai-dinh-li-viete tan-so-va-tan-so-tuong-doi xac-suat-cua-bien-co-trong-mot-so-mo-hinh goc-noi-tiep-tu-giac-noi-tiep hinh-tru-hinh-non-hinh-cau ✓
VN / Toán / Lớp 10: menh-de tap-hop-va-cac-phep-toan-tren-tap-hop bat-phuong-trinh-bac-nhat-hai-an he-thuc-luong-trong-tam-giac vecto-tong-hieu-tich-voi-mot-so tich-vo-huong-cua-hai-vecto cac-so-dac-trung-cua-mau-so-lieu ham-so-bac-hai-va-do-thi dau-tam-thuc-bac-hai-bat-phuong-trinh-bac-hai toa-do-va-phuong-trinh-duong-thang duong-tron-va-ba-duong-conic quy-tac-dem-hoan-vi-chinh-hop-to-hop nhi-thuc-newton xac-suat-co-dien ✓
VN / Toán / Lớp 11: goc-luong-giac-va-gia-tri-luong-giac cong-thuc-luong-giac ham-so-luong-giac-va-phuong-trinh-luong-giac day-so-cap-so-cong cap-so-nhan mau-so-lieu-ghep-nhom quan-he-song-song-trong-khong-gian gioi-han-cua-day-so-va-ham-so ham-so-lien-tuc luy-thua-va-logarit ham-so-mu-ham-so-logarit-phuong-trinh-mu quan-he-vuong-goc-trong-khong-gian quy-tac-cong-va-quy-tac-nhan-xac-suat dao-ham ✓
VN / Toán / Lớp 12: tinh-don-dieu-va-cuc-tri-cua-ham-so gia-tri-lon-nhat-gia-tri-nho-nhat-cua-ham-so duong-tiem-can-cua-do-thi-ham-so khao-sat-su-bien-thien-va-ve-do-thi-ham-so vecto-va-cac-phep-toan-trong-khong-gian he-truc-toa-do-trong-khong-gian khoang-bien-thien-khoang-tu-phan-vi-do-lech-chuan nguyen-ham tich-phan ung-dung-hinh-hoc-cua-tich-phan phuong-trinh-mat-phang phuong-trinh-duong-thang-va-mat-cau xac-suat-co-dieu-kien cong-thuc-xac-suat-toan-phan-va-bayes ✓
VN / Toán は Lớp 1〜12 まで完了。みんなでクイズは vn（34 省・市）とベトナム語（vi、fields.php の MQ_FIELD_LANGS にも）に対応。apu2 のトップ（tools/apu2_top の MATH・CC）に vn はまだない

NL / Rekenen-wiskunde（kerndoelen primair onderwijs, SLO 2026）— country `nl`（name「Nederland」、lang `nl`、hreflang nl-nl、standard「Kerndoelen (SLO)」）、subject `rekenen`（name「Rekenen-wiskunde」）、grade `groep-N`（name「Groep N」、unit.php で N+3〜N+4 歳と educationalLevel「Basisschool (primair onderwijs)」）、A4。
生成は `python3 tools/nl_run.py groep [nummer…]`（seed は 30000 + 100 × groep + 番号、並びは nl_run.GRADES）。単元は topic ごとの関数で groep（lv 3〜8）を引数に取り、同じ slug でも範囲と問題が学年で変わる：
`tools/nl_rek.py`（getallen・optellen・tafels・vermenigvuldigen・delen）、`nl_rek2.py`（breuken・kommagetallen・procenten・verhoudingen）、`nl_rek3.py`（geld・tijd・meten・oppervlakte・vormen・grafieken・schatten・negatief）。
共通部品は `tools/nl_common.py`（num（4 けたはそのまま 4536、5 けた以上は点 12.000）・dec（コンマ）・eur（€ 3,50）・woord（数詞：tweeëntwintig）・klok_woord（kwart over drie、half vier = 3.30、tien over half vier = 3.40）・hm（8.15 uur）・Kids（zij/hij）・mcq・lesson（Zo pak je het aan → Voorbeeld → Veelgemaakte fouten）・make_unit・getallenlijn・mab・staaf・onder_elkaar・klok）。
記号は × と :（17 : 5 = 3 rest 2）。domain は G Getallen en bewerkingen／V Verhoudingen／M Meten en meetkunde／B Verbanden、standard_url は SLO の kerndoelen primair onderwijs（juli 2026）の PDF。
問題文の重複判定は単元全体なので、同じ問題関数を複数のセットで使うときはプールの数を確かめる（scratchpad の nldbg.py：`python3 nldbg.py groep`）。
UI 文言は core.php の 'nl'、トピックは topics.php の `topic_defs_nl()`（getallen・optellen-en-aftrekken・vermenigvuldigen-en-delen・breuken-kommagetallen-en-procenten・verhoudingen・meten-tijd-en-geld・meetkunde・tabellen-en-grafieken）、topic.php・topics.php・ranking.php・fields.php（MQ_FIELD_LANGS の 14 番目）に nl の文言
Groep 3: getallen-tot-100 optellen-en-aftrekken-tot-100 geld klokkijken meten vormen-en-figuren ✓
Groep 4: getallen-tot-1000 optellen-en-aftrekken-tot-1000 tafels delen geld klokkijken meten tabellen-en-grafieken ✓
Groep 5: getallen-tot-10000 cijferend-optellen-en-aftrekken tafels vermenigvuldigen delen breuken geld tijd maten-omrekenen omtrek-en-oppervlakte tabellen-en-grafieken schatten-en-afronden ✓
Groep 6: getallen-tot-100000 optellen-en-aftrekken-tot-100000 vermenigvuldigen delen breuken kommagetallen verhoudingen geld tijd maten-omrekenen omtrek-en-oppervlakte hoeken-en-figuren tabellen-en-grafieken schatten-en-afronden ✓
Groep 7: getallen-tot-een-miljoen vermenigvuldigen staartdelen breuken kommagetallen procenten verhoudingen maten-omrekenen oppervlakte-en-inhoud tabellen-en-grafieken schatten-en-afronden ✓
Groep 8: grote-getallen vermenigvuldigen breuken kommagetallen procenten verhoudingen maten-omrekenen oppervlakte-en-inhoud hoeken-en-figuren tabellen-en-grafieken negatieve-getallen ✓
NL / Rekenen / Groep 1–2（kleuters、4〜6 歳）— grade `groep-1-2`（name「Groep 1–2」、sort 1、unit.php で 4-6 歳）。`python3 tools/nl_run.py groep-1-2`（seed は 30000 + 番号）、単元は `tools/nl_k.py`（k_pics・f_common の絵に pic() でオランダ語の aria-label、DING で物の名前と het/de）
tellen-tot-10 getallen-tot-20 meer-minder-evenveel eerste-tweede-derde splitsen-tot-10 erbij-en-eraf eerlijk-verdelen vormen-herkennen waar-is-het meten-en-vergelijken patronen sorteren-en-tellen de-dag-en-de-week ✓
NL / Wiskunde / Klas 1–3（onderbouw vo、conceptkerndoelen rekenen-wiskunde、nl_common.STD_URL_VO・DOMAIN_VO（G・A・V・M・B・D）。subject は rekenen のまま、seo「… klas 2: wiskundewerkbladen met antwoorden」）— `python3 tools/nl_run.py klas-1`（seed は 30000 + 100 × (8 + klas) + 番号）、単元は `tools/nl_vo1.py`〜`nl_vo3.py` の UNITS、共通部品は `tools/nl_voc.py`（sn・sf・par・dd・wr・mq（足りない誤答を近い数で補う）・expr・lin・eq・kosy（de_k8）・rdriehoek（de_k9））
Klas 1: rekenvolgorde rekenen-met-negatieve-getallen rekenen-met-breuken procenten verhoudingen-en-schaal assenstelsel formules-en-grafieken hoeken omtrek-en-oppervlakte inhoud-en-ruimtefiguren gemiddelde-mediaan-en-modus ✓
Klas 2: machten-en-wortels letterrekenen lineaire-vergelijkingen lineaire-verbanden stelling-van-pythagoras cirkels kansen procentuele-verandering inhoud-van-prisma-en-cilinder evenredigheid ✓
Klas 3: wetenschappelijke-notatie merkwaardige-producten ontbinden-in-factoren kwadratische-vergelijkingen parabolen stelsels-van-vergelijkingen ongelijkheden sinus-cosinus-en-tangens gelijkvormigheid exponentiele-groei kwartielen-en-boxplots ✓
トピック（topic_defs_nl）に algebra・verbanden-en-grafieken（fields.php で functions）を足し、tabellen-en-grafieken の名前を「Data, statistiek en kans」に
NL / Wiskunde A・B（bovenbouw havo/vwo、examenprogramma’s。grade `wiskunde-a`（sort 12）・`wiskunde-b`（sort 13）、unit.php で 15〜18 歳と educationalLevel「Voortgezet onderwijs, bovenbouw (havo/vwo)」）— `python3 tools/nl_run.py wiskunde-a`（seed は 30000 + 100 × 12 / 13 + 番号）、単元は `tools/nl_bva.py`・`nl_bvb.py` の UNITS（nl_voc の部品。nl_bva に poly・pval・deriv・sup・d1〜d3、nl_bvb に pis（π の倍数）・exact（特別角）・mono・frac_over・vec（.mx m1 の列ベクトル））。
nl_common.make_unit は wiskunde-* で DOMAIN_BV（AT・VB・VA・ST・FG・DI・GF・MC）、STD_URL_BV（examenblad.nl）、standard_code「Examenprogramma wiskunde A havo/vwo · Statistiek en kansrekening」。ベクトルの後ろに「.」や文を続けない（印刷で改行される）。トピックに differentieren-en-integreren・goniometrie を足した
Wiskunde A: formules-herleiden telproblemen lineaire-en-exponentiele-verbanden machtsverbanden-en-logaritmen veranderingen-en-afgeleide centrum-en-spreiding kansrekening binomiale-verdeling normale-verdeling ✓
Wiskunde B: functies-en-transformaties vergelijkingen-en-ongelijkheden exponentiele-functies-en-logaritmen differentieren raaklijnen-en-extremen integreren-en-oppervlakte goniometrische-functies goniometrische-vergelijkingen vectoren-en-hoeken lijnen-en-cirkels ✓
NL / Rekenen-wiskunde は groep 1–2〜wiskunde A・B まで完了。apu2 のトップ（tools/apu2_top）にもまだない

PL / Matematyka（Podstawa programowa kształcenia ogólnego, szkoła podstawowa。klasy 1–3 は edukacja wczesnoszkolna（edukacja matematyczna）、4–8 は matematyka。Dz.U. 2024 poz. 996 と 2026 poz. 378）— country `pl`（name「Polska」、lang `pl`、hreflang pl-pl、standard「Podstawa programowa」）、subject `matematyka`（Matematyka）、grade `klasa-N`（name「Klasa N」、unit.php で N+6〜N+7 歳と educationalLevel「Szkoła podstawowa」）、A4。
生成は `python3 tools/pl_run.py N [番号…]`（seed は 33000 + 100 × klasa + 番号、単元は tools/pl_m1.py（klasy 1–3）・pl_m4.py（4–5）・pl_m6.py（6–8）の関数 units(lv)）。共通部品は `tools/pl_common.py`（num（4 桁はそのまま、5 桁以上はノーブレークスペース）・dec（コンマ）・zl（3,50 zł、45 gr）・hm（8:15）・pl(n, f1, f2, f5)・npl（数と名詞の格）・slownie（数詞）・Kids・mcq・lesson（Jak to zrobić → Przykład → Częste błędy）・make_unit（seo「Ułamki zwykłe – matematyka, klasa 4: karty pracy z odpowiedziami」、standard_code「Podstawa programowa, matematyka · Ułamki i procenty」）・os_liczbowa・klocki・slupki・pisemnie・zegar）。
記号は ·（掛け算）と :（割り算）、余りは「17 : 5 = 3 r. 2」。動詞は現在形で性の一致を避ける。数と名詞の格（1 kredka / 2 kredki / 5 kredek）は pl()・npl()。domain は L Liczby i działania／U Ułamki i procenty／A Wyrażenia algebraiczne i równania／G Geometria／M Miary i obliczenia praktyczne／D Dane i prawdopodobieństwo。プールの確認は scratchpad の plpool.py
UI 文言は core.php の 'pl'（T、js_text（sep はノーブレークスペース）、share_tools、gs は「Matematyka, klasa 4」、grade_ws は「Matematyka. Klasa 4 – karty pracy」）、トピックは topics.php の `topic_defs_pl()`・`topic_defs_science_pl()`、topic_range は「klasy 1–8」。topic.php・topics.php・ranking.php に pl の文言、fields.php の MQ_FIELD_LANGS の 15 番目
PL / Matematyka / Klasa 1: liczby-do-20 dodawanie-i-odejmowanie-do-10 dodawanie-i-odejmowanie-do-20 pieniadze zegar-i-kalendarz mierzenie figury-geometryczne ✓
PL / Matematyka / Klasa 2: liczby-do-100 dodawanie-i-odejmowanie-do-100 mnozenie-i-dzielenie zadania-tekstowe pieniadze zegar-i-kalendarz mierzenie figury-geometryczne ✓
PL / Matematyka / Klasa 3: liczby-do-1000 dodawanie-i-odejmowanie-do-1000 tabliczka-mnozenia dzielenie zadania-tekstowe pieniadze zegar-i-kalendarz mierzenie figury-i-obwod ✓
PL / Matematyka / Klasa 4: liczby-naturalne system-rzymski dzialania-pisemne kolejnosc-wykonywania-dzialan ulamki-zwykle ulamki-dziesietne katy-i-figury obwod-i-pole-prostokata jednostki-dlugosci-i-masy kalendarz-i-czas ✓
PL / Matematyka / Klasa 5: dzielniki-i-wielokrotnosci dzialania-na-ulamkach-zwyklych ulamki-dziesietne liczby-calkowite katy trojkaty-i-czworokaty pole-wielokatow prostopadloscian-i-szescian skala-i-plan diagramy-i-srednia ✓
PL / Matematyka / Klasa 6: dzielenie-ulamkow ulamki-zwykle-i-dziesietne dzialania-na-liczbach-calkowitych wyrazenia-algebraiczne rownania predkosc-droga-i-czas graniastoslupy procenty ✓
PL / Matematyka / Klasa 7: potegi pierwiastki notacja-wykladnicza procenty wyrazenia-algebraiczne rownania proporcjonalnosc uklad-wspolrzednych liczby-wymierne-i-rozwiniecia-dziesietne trojkaty-i-czworokaty rownania-w-zadaniach ✓
PL / Matematyka / Klasa 8（egzamin ósmoklasisty）: twierdzenie-pitagorasa kolo-i-okrag ostroslupy symetrie prawdopodobienstwo statystyka procenty-w-praktyce przeksztalcanie-wzorow trojkaty-szczegolne odcinki-w-ukladzie-wspolrzednych graniastoslupy-objetosc-i-pole ✓
（klasy 7–8 の追加 7 単元は `tools/pl_m78.py`、pl_m6.units の後ろに足した（既存の単元の sort と seed は変えない）。pl_ml.setup は Kids を作らない＝乱数を消費しないので、既存の単元は変わらない）
PL / Matematyka / Liceum（liceum ogólnokształcące, zakres podstawowy。Podstawa programowa dla liceum, Dz.U. 2018 poz. 467 z późn. zm.、standard_url は Dz.U. 2024 poz. 1019（pl_common.STD_URL_LO））— grade `liceum-1`〜`liceum-4`（name「Liceum, klasa N」、sort 9〜12、unit.php で 14+N〜15+N 歳と educationalLevel「Liceum ogólnokształcące」、core.php の grade_standard() で基準名）。
`python3 tools/pl_run.py liceum-N [numer…]`（lv = 10 + N、seed は 33000 + 100 × lv + numer）。単元は `tools/pl_ml1.py`（klasa 1）・`pl_ml2.py`（2）・`pl_ml3.py`（3・4）の units(lv)、共通部品は `tools/pl_ml.py`（n（Fraction → 数・分数の HTML）・sgn・FR・poly・lin・surd・sq（√ の簡約）・W（誤答が 3 つそろわないと None）・sysx（連立）・iv（区間 ⟨a; b)）・TRIP）。
seo は「X – matematyka, liceum klasa N: karty pracy z odpowiedziami」、standard_code は「Podstawa programowa, matematyka (liceum, zakres podstawowy) · Funkcje」。DOMAIN に F Funkcje・T Trygonometria・C Ciągi を足した。数と名詞の格は plw（2–4 は「są 22 osoby」「grają 23 drużyny」）
Liceum 1: liczby-rzeczywiste logarytmy przedzialy-i-wartosc-bezwzgledna wzory-skroconego-mnozenia rownania-i-nierownosci-liniowe uklady-rownan wlasnosci-funkcji funkcja-liniowa trygonometria-w-trojkacie-prostokatnym podobienstwo-i-twierdzenie-talesa ✓
Liceum 2: przeksztalcenia-wykresow-funkcji funkcja-kwadratowa rownania-i-nierownosci-kwadratowe wielomiany wyrazenia-i-rownania-wymierne katy-w-okregu-i-wielokaty pola-figur-plaskich ✓
Liceum 3: ciagi-liczbowe ciag-arytmetyczny ciag-geometryczny trygonometria-katy-do-180 geometria-analityczna funkcja-wykladnicza ✓
Liceum 4（matura）: stereometria statystyka-opisowa kombinatoryka rachunek-prawdopodobienstwa ✓
トピック（topic_defs_pl）に funkcje・ciagi を足した（fields.php で functions・patterns）。topic_range は liceum だけなら「liceum, klasy 1–4」、両方なら「od klasy 1 szkoły podstawowej do klasy 4 liceum」
PL の次: liceum の zakres rozszerzony（pochodne など）か、klasy 4–6 の単元を増やす

BE / België・Belgique（2 つの言語共同体を別の country に。ca-on・ca-bc と同じ形）— 算数・理科とも、NL・FR の単元をベルギー式に直して作る。
`python3 tools/be_run.py vl|fr [be-graad …]`：1 単元ずつ別のプロセスで、random.Random の seed に OFF（7000、問題が足りないときは +1000 ずつ）を足して元の生成スクリプト（nl_run・nl_sci・gen_fr_maths_*・fr_sci）を動かし、write_unit を横取りして content/be-vl・be-fr に書く。
問題は mcq・it の時点で直し（be_common._vl_node・_fr_node）、他国の語（VL_LEAKS・FR_LEAKS、語の境界で判定）が残る問題・VL_DROP／FR_DROP の文を含む問題は作り直させる。本文・FAQ に残ると止まる（VL_PRE・FR_PRE で事実の文を書き換える）。
都市名は事実の文を壊すので VL は置き換えない。FR は文章題の都市だけ FR_VILLES で置き換え、habitants の問題は Ville A, B …（実在の都市に架空の人口を付けない）。
- be-vl: name「Vlaanderen (België)」、lang nl、hreflang nl-be。subject `wiskunde`（Wiskunde）と `science`（Wetenschappen）。grade は kleuter（3de kleuterklas）・leerjaar-1〜6・secundair-1〜3・biologie・fysica・chemie（derde graad）。
  NL の groep 1–2 → kleuter、groep 3–8 → leerjaar 1–6、klas 1–3 → secundair 1–3、biologie・natuurkunde・scheikunde → biologie・fysica・chemie（wiskunde A/B は使わない、water-in-nederland は除く、dieren-in-nederland → dieren-in-belgie）。
  Vlaamse woorden: kwart na drie・tien na half vier、getallen vanaf 10 000 met spatie、lagere school、boekentas、voetpad、gsm、kasticket、KMI、btw 21 % / 6 %、fysica・chemie、wetenschap en techniek。
  standard_code は「Minimumdoelen wiskunde · Verhoudingen」「Eindtermen eerste graad · Wiskunde」「Eindtermen derde graad · Biologie」、standard_url は vlaanderen.be の nieuwe minimumdoelen（basis）と onderwijsdoelen.be（secundair）。
- be-fr: name「Fédération Wallonie-Bruxelles (Belgique)」、lang fr、hreflang fr-be。subject `maths`（Mathématiques）と `science`（Sciences）。grade は p1〜p6（1re primaire …）・s1〜s6（1re secondaire …）。
  FR の CP〜6e → P1〜P6、5e〜3e → S1〜S3、seconde・première・terminale → S4〜S6（maths の terminale はまだないので s6 は science だけ）。
  Belgicismes: septante・nonante（数詞）、déjeuner（朝）・dîner（昼）・souper（夜）、CE1D・CESS、SNCB・STIB・IRM、grade の語（CP → P1、(4e) → (S2)、en terminale → en S6）。
  standard_code は「Référentiel de mathématiques (tronc commun) · …」（P1〜S3、refMATH.pdf・refSCIENCES.pdf）、S4〜S6 は「Compétences terminales · Mathématiques」（gallilex 41032_001.pdf）。
topics.php は be-vl → topic_defs_nl・science_nl、be-fr → topic_defs_fr・science_fr（slug は元と同じ）。core.php の grade_standard()・subject_standard()、unit.php の年齢に be-vl・be-fr。
NL・FR の生成スクリプトを直したら `python3 tools/be_run.py vl|fr 学年` も実行する。
be-vl wiskunde の secundair-4〜6 は NL の wiskunde A・B の単元を be_run.VL_EXTRA の表で学年に割り当てる（4：functies・vergelijkingen・formules・telproblemen・goniometrische functies・centrum en spreiding、5：verbanden・logaritmen・goniometrische vergelijkingen・vectoren・lijnen en cirkels・kansrekening、6：afgeleide・differentiëren・raaklijnen・integreren・binomiale en normale verdeling。sort は表の順）。meta の「wiskunde A/B-werkbladen ASO」は学年名に直す

AR / Argentina（NAP: Núcleos de Aprendizajes Prioritarios, Consejo Federal de Educación）— country `ar`（name「Argentina」、lang `es-AR`、hreflang es-ar、standard「NAP」、A4）、subject `matematica`（Matemática）と `science`（Ciencias Naturales）、grade `1-grado`〜`6-grado`（「1.er grado」）・`1-ano`〜`6-ano`（「1.er año」、1.er año は 7 grados の州では 7.º grado）。
算数・理科とも España の単元をアルゼンチン式に直して作る：`python3 tools/ar_run.py [mat|sci] [grado …]`（1 単元ずつ別のプロセスで、random.Random の seed に 3000（問題が足りないときは +1000 ずつ）を足して gen_es_matematicas_* と es_sci を動かし、fr_common.pick_unique・sci_common.Unit.take で問題を作った時点で直す）。
España 1.º〜6.º de Primaria → 1.er〜6.º grado、1.º〜4.º de ESO → 1.er〜4.º año、1.º・2.º de Bachillerato → 5.º・6.º año。CCSS、お金の単元（el-dinero・monedas-y-billetes）、riesgos-geologicos は使わない。
直し方は `tools/ar_common.py`：数は 1.000 区切り（4 けたはそのまま）・小数はコンマ。voseo（Calcula → Calculá、puedes → podés。名詞にもなる語（Suma・Cuenta・sumas）は前後を見て直す）。語（autobús → colectivo、zumo → jugo、gafas → anteojos、grifo → canilla、cromos → figuritas。性が変わる語は SWAP で冠詞・形容詞も）。
お金は € を $ にして 1000 倍（2,50 € → $2.500）。解説の € の付かない数は、お金の値なら 1000 倍、割合・問題文の数ならそのまま、それ以外（式の係数など）は «15 mil pesos» にする（money_mil）か落とす。IVA は 21 % だけ。本文・FAQ は例題・段落ごとに同じ値を 1000 倍し、直らないところは MONEY_POST。
España の地名・制度（LEAKS）が残る問題は落とし、本文・FAQ・standard_text に残ると止まる（PRE で事実の文をアルゼンチンの例に：yaguareté、Iberá、Iguazú、INCUCAI、placa de Nazca など）。
standard_code は「NAP Matemática, segundo ciclo · Número y operaciones」（domain は Número y operaciones／Geometría y medida／Álgebra y funciones／Probabilidad y estadística、理科の primaria は Los seres vivos／Los materiales y el mundo físico／La indagación científica／Tecnología、secundaria は España の科目名）、standard_url は educ.ar の NAP（primer ciclo・segundo ciclo・ciclo básico・ciclo orientado）。
core.php に T・J の 'es-AR'（voseo の UI）、grade_standard()・subject_standard() に ar。topics.php は topic_defs_es()・topic_defs_science_es() を共用。España の生成スクリプトを直したら ar_run.py も実行する。

TH / คณิตศาสตร์（หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560。単元は สสวท.（IPST）の教科書の順）— country `th`（name「ประเทศไทย」、lang `th`、hreflang th-th）、subject `math`（คณิตศาสตร์）、grade `prathom-N`（ป.N）・`matthayom-N`（ม.N）、A4。
生成は `python3 tools/th_run.py p4 [sort…]`（ม.1 は m1。seed は 60000 + 100 × 学年（ม.N は 6 + N）+ sort）、単元は `tools/th_pN.py`・`th_mN.py` の UNITS（U(...) を返す関数のリスト）、汎用の問題関数は `tools/th_p.py`、共通部品は `tools/th_common.py`（num（1,000）・dec・baht・hm（9.30 น.）・say（数詞）・mcq（足りないと None）・lesson（วิธีคิด → ตัวอย่าง → ข้อผิดพลาดที่พบบ่อย）・make_unit・図）。
タイ語、短い文。数え方は「名詞 + 数 + 類別詞」（ส้ม 5 ผล）、余りは「17 ÷ 5 = 3 เศษ 2」、単位は ซม.・ม.・กก.。domain は N จำนวนและพีชคณิต／M การวัดและเรขาคณิต／S สถิติและความน่าจะเป็น、standard_url は https://www.ipst.ac.th/curriculum 。
プレビュー画像は Noto Sans Thai + Noto Sans を合わせた NotoSansThaiUI（`python3 tools/build_thai_font.py`。タイ文字すべてを入れるので単元を足しても作り直さない）。GD は GSUB・GPOS を使わないので、preview.php の pv_thai() が声調記号を私用領域の形（.small・.narrow）に置き換える（pv_tt・pv_width が通す）。
UI 文言は core.php の 'th'（T と J）、トピックは topics.php の `topic_defs_th()`（英語の slug の正規表現）、topic.php・topics.php に $th の文言、unit.php に年齢
TH / คณิตศาสตร์ / ป.1（とても短い文、ほぼ全問に絵。絵は `tools/th_pics.py`（k_pics・tw_pics の絵にタイ語の aria-label、KIND で名詞と類別詞、pictograph））: numbers-to-10 addition-and-subtraction-within-10 numbers-11-to-20 addition-and-subtraction-within-20 pictographs measuring-length weighing shapes numbers-to-100 addition-and-subtraction-within-100 patterns ✓
TH / คณิตศาสตร์ / ป.2: numbers-to-1000 addition-and-subtraction time measuring-length weighing multiplication division money volume-and-capacity shapes pictographs ✓
TH / คณิตศาสตร์ / ป.3: numbers-to-100000 addition-and-subtraction pictographs-and-tables multiplication division time money fractions length weight volume-and-capacity shapes-and-symmetry mixed-operations ✓
TH / คณิตศาสตร์ / ม.1（式の部品は `tools/th_m.py`：sn・fs・expr・lin・M（neg=True、誤答 3 つそろわないと None）・MN）: integers geometric-constructions exponents decimals-and-fractions 2d-and-3d-shapes linear-equations ratio-proportion-and-percentage graphs-and-linear-relations statistics ✓
TH / คณิตศาสตร์ / ม.2（`tools/th_m2.py`。ทฤษฎีบทพีทาโกรัスの直角三角形は rt_svg、多項式は P({次数: 係数})）: pythagorean-theorem real-numbers prisms-and-cylinders geometric-transformations exponent-laws polynomials congruence parallel-lines factoring-quadratics statistics ✓
TH / คณิตศาสตร์ / ม.3（`tools/th_m3.py`。แผนภาพกล่อง box_svg、Q₁・Q₃ は前半・後半の中位数）: linear-inequalities factoring-higher-degree-polynomials quadratic-equations similarity quadratic-functions box-plots systems-of-linear-equations circles pyramids-cones-and-spheres probability trigonometric-ratios ✓
TH / คณิตศาสตร์ / ม.4（พื้นฐาน＋เพิ่มเติม、`tools/th_m4.py`。行列は pc_common.mat）: sets logic real-numbers-and-absolute-value polynomials-and-remainder-theorem functions linear-and-quadratic-functions exponential-functions matrices ✓
TH / คณิตศาสตร์ / ม.5（`tools/th_m5.py`）: exponents-and-radicals logarithms trigonometric-functions trigonometric-identities law-of-sines-and-cosines vectors complex-numbers sequences-and-series interest-and-time-value-of-money ✓
TH / คณิตศาสตร์ / ม.6（`tools/th_m6.py`。การแจกแจงปกติは問題に z の表）: counting-principles permutations-and-combinations probability statistics-measures normal-distribution limits-and-continuity derivatives integrals ✓
ม.2〜ม.6 の maker は `k = kk(n)` で種類を選ぶ。セットの題に合わせて `K(maker, 0, 2)` で種類を絞る（th_m.K）。文字列の set を回して選択肢を作らない（sorted() する）
トピック（topic_defs_th）に functions（ฟังก์ชันและกราฟ）・trigonometry（ตรีโกณมิติ）・calculus（แคลคูลัสเบื้องต้น）を足した。TH / คณิตศาสตร์ は ป.1〜ม.6 まで完了
TH / คณิตศาสตร์ / ป.4: numbers-greater-than-100000 comparing-and-rounding addition-and-subtraction lines-rays-and-segments angles multiplication division mixed-operations bar-charts-and-tables fractions adding-and-subtracting-fractions time decimals adding-and-subtracting-decimals rectangles perimeter-and-area ✓
TH / คณิตศาสตร์ / ป.5: fractions adding-and-subtracting-fractions multiplying-and-dividing-fractions decimals multiplying-decimals dividing-decimals percentages parallel-lines quadrilaterals perimeter-and-area-of-quadrilaterals volume-and-capacity line-graphs length-and-weight ✓
TH / คณิตศาสตร์ / ป.6: gcf-and-lcm fraction-operations decimal-operations ratios percentages-profit-and-discount triangles polygons circles solids-and-volume pie-charts patterns ✓
（th_common.make_unit は問題・選択肢・解説の 4 けた以上の整数に自動でカンマを付ける（commas）。π は 22/7（半径は 7 の倍数）か 3.14）

JP / 国語・算数・数学・理科・社会・保健・家庭（学習指導要領。英語漬け.com の /kokugo/・/sansu/・/sugaku/・/rika/・/shakai/・/hoken/・/katei/ のページを移す）— country `jp`（name「日本」、lang `ja`、hreflang ja-jp）、subject `math`（name「算数・数学」）と `science`（name「理科」）、A4。
grade は grade-1〜6（小学N年生）・grade-7〜9（中学1〜3年生）、高校は科目：math-1・math-a・math-2・math-b・math-3・math-c（数学I〜C、sort 10〜15）、physics-basic・chemistry-basic・biology-basic・earth-science-basic・physics・chemistry・biology・earth-science（物理基礎〜地学、sort 10〜17）。
gs() は小学は「算数」、中学は「数学」、高校の科目名（年生がない）はそのまま。grade_standard() は小学校・中学校（平成29年告示）、高等学校（平成30年告示）。unit.php で高校は 15〜18 歳・高等学校。
英語漬け.com と同じ内容なので、apu2 では検索に出さない：inc/noindex.json の countries（page_head が noindex にして hreflang を出さない）、sitemap.php も外す。アプリと「みんなでクイズ」用。
移し方：`python3 tools/jp_import.py <sansu.zip を広げたフォルダ（sansu・sugaku・rika）> [sansu/3nen …]`（省略するとぜんぶ。フォルダと学年の対応は jp_import.FOLDERS。ページの中の JSON の問題、「これだけ おぼえよう」→ key_big・key_sub、その後ろから 100問の見出しの前まで → body_html（ruby はそのまま、属性はシングルクォート、qz-hook は外す）、details → faq、sn-grade の全角空白の後ろ → domain。並びは学年の単元一覧の順）。元の HTML はリポジトリに入れない（ユーザーが zip で送る）。
英語漬け.com のクラス名はほかの国とぶつかるので置き換える（CLS：mx→jmx（帯分数）、mi→jmi、mt・mt3→jmt・jmt3（行列）、rt・rn→jrt・jrn（ルート）、va→vec）。ws.css・ws-print.css に jmx・jrt・jmt・rk-tbl。app.php は jmt を [a b; c d]、jrn を √(…) にする。meta の sub・sup は ₙ・² の文字に。まとめのセットで同じ問題が出るときは選択肢の順を変える（check.py の repeated）
UI 文言は core.php の 'ja'（T・js_text・share_tools）、プレビュー画像は Noto Sans JP（build_cjk_font.py の JP）、トピックはまだなし（topic_defs が jp で空）。app.php は rt・rp を外して漢字だけにする
JP / 算数・数学: 小学1〜6年生（13・12・15・16・17・12 単元）、中学1〜3年生（14・17・19）、数学I・A・II・B・III・C（15・14・20・16・17・14）✓
JP / 理科: 小学3〜6年生（10・11・10・10）、中学1〜3年生（18・20・16）、物理基礎・化学基礎・生物基礎・地学基礎（21・25・21・18）、物理・化学・生物・地学（27・41・24・21）✓
JP / 社会（subject `social`、name「社会」、sort 3。英語漬け.com の /shakai/。**日本史探究・世界史探究（/shakai/nihonshi/・/shakai/sekaishi/）は入れない**：英語漬け.com のまま。app.php の a=list&c=jp&s=social が links で そのページを返し、アプリはそれを開く）:
grade は grade-3〜6（小学N年生）、chu-geography・chu-history・chu-civics（中学地理・中学歴史・中学公民、sort 7〜9、unit.php で 12〜15 歳）、geography-general・history-general・public・geography-inquiry・ethics・politics-economics（地理総合・歴史総合・公共・地理探究・倫理・政治・経済、sort 10〜15）。小学3〜6年生（9・12・17・17）、中学地理 35・中学歴史 30・中学公民 25、地理総合 17・歴史総合 35・公共 35・地理探究 40・倫理 35・政治・経済 35 ✓
地図はページの見えない SVG（symbol・path・clipPath）を <use href> で使っているので、jp_import.expand が中身に置き換える（アプリの SvgXml は別の SVG を見られない）。地図の path は slim_d で相対座標にして短くする。80 文字を超えるファイル名は slug を 80 文字までに切る（DB の slug は VARCHAR(80)）。
地図の多い単元は 1 つで 1MB になるので、sync_db.py は 1 回の取り込みを CHUNK_BYTES（3MB）までにする
JP / 保健（subject `health`、name「保健」、sort 4。英語漬け.com の /hoken/）: grade は elementary（小学生の保健、3〜6年がひとつ、domain は「6年 病気の予防」、sort 1、unit.php で 8〜12 歳）・chu-health（中学保健、sort 7）・high-school（高校保健、sort 10）。12・20・20 単元 ✓
日本の学年ページの見出しは core.php の gws()（「小学3年生の算数プリント」「中学地理プリント」）
JP / 国語（subject `japanese`、name「国語」、sort 0。英語漬け.com の /kokugo/）: grade は grade-1〜9（小学1年生〜中学3年生）と high-school（高校国語、sort 10）。6・8・14・13・16・15・23・20・21・11 単元 ✓
ページの要点は <div class="sn-key"><p class="k1">（key_big）<p class="k2">（key_sub）。漢字表の短いクラス名（c・k・on・kun・w・ex）は CLS で kj- を付ける（ws.css の .kj-tbl）。読解の問題文の改行は <br> にする
JP / 家庭（subject `home`、name「家庭」、sort 5。英語漬け.com の /katei/）: grade は elementary（小学生の家庭科、5・6年、unit.php で 10〜12 歳）・chu-home（中学家庭科＝技術・家庭の家庭分野、sort 7）・high-school（高校家庭科＝家庭基礎、sort 10）。12・20・20 単元 ✓

その後: …（新しい学年・国は `catalog.json` に追加）

AT / Mathematik（Österreich。Lehrplan der Volksschule 2023（Kompetenzbereiche Zahlen und Daten／Operationen／Größen／Ebene und Raum）、Lehrplan der Sekundarstufe I 2023（Mittelschule・AHS-Unterstufe：Zahlen und Maße／Variablen und Funktionen／Figuren und Körper／Daten und Zufall）、AHS-Oberstufe（Grundkompetenzen der SRP：Algebra und Geometrie／Funktionale Abhängigkeiten／Analysis／Wahrscheinlichkeit und Statistik））— country `at`（name「Österreich」、lang de、hreflang de-at、standard「Österreichische Lehrpläne」）、subject `mathematik`、grade `schulstufe-1`〜`schulstufe-12`（name「3. Klasse Volksschule」「1. Klasse Mittelschule/AHS」「5. Klasse AHS」、unit.php で N+5〜N+6 歳）、A4。
生成は `python3 tools/at_math.py [schulstufe-N …] [slug …]`（seed は 800000 + 1000 × Schulstufe + 番号）。Deutschland の生成スクリプト（gen_de_mathe_k1〜k10、Oberstufe は de_ober.build(slug, seed0=)）を新しい seed で動かし、de_common.write_unit を横取りして `tools/at_common.py` の at_text で österreichisch に直して書く（数・€・コンマ・ß・Malpunkt はドイツと同じ）。
並びは at_math.plan()：Schulstufe 1–8 ← DE Klasse 1–8（7 に satz-des-pythagoras）、9 ← DE 9、10 ← DE 10＋Folgen・Reihen、11 ← DE Oberstufe の LGS・gebrochenrationale・Ableitung・Kurvendiskussion・Extremwert・Vektoren・Skalarprodukt・Geraden und Ebenen、12 ← Integral・Kombinatorik・bedingte W.・Binomialverteilung・Statistik（Notendurchschnitt は Noten 1–5 の at_math.noten）。
at_common：WORDS（Jänner、Volksschule、Weckerl、Marille、Topfen、Karfiol、Kasten、Stiege、Schularbeit、Matura、Krapfen、Mistkübel、Gehsteig、Fleischhauer、Zwetschke、Bundesland の文）、ドイツの都市 → österreichische Städte（CITIES）、「Klasse N」→ österreichische Klasse（Klasse 3b はそのまま）、オーストリアの名前（D.GIRLS・BOYS）。D.mcq を包んで LEAKS（Deutschland、KMK、Abitur、Note 6、19 % Mehrwertsteuer など）の問題を作り直させる。Mehrwertsteuer は 20 %・Lebensmittel 10 %（at_math.PRE の mwst_at）。
topics.php は de と同じ topic_defs_de()。新しい DE の単元を足したら at_math.py も実行する（plan() は gen_de_mathe_k* を自動で集める）
AT / Naturwissenschaften・Englisch・Informatik（Österreich）— 算数と同じく Deutschland の単元を新しい seed で作り、at_common.at_text で直す。学年の並び・catalog は `python3 tools/at_catalog.py`（content/at から教科と学年を作り直す。教科を足したら実行）。
・science（name「Naturwissenschaften」）: `python3 tools/at_sci.py [schulstufe-N [n …]]`（seed 810000 + 1000 × Schulstufe + 番号）。1–10 ← DE Klasse 1–10、11 ← DE 11＋DE 12 の奇数番、12 ← DE 12 の偶数番＋DE 13。Volksschule は Sachunterricht（domain は naturwissenschaftlicher／technischer／geografischer Kompetenzbereich）、Sek I・Oberstufe は Biologie und Umweltbildung／Physik／Chemie。PATCH：Feuerwehr 122・Polizei 133、Kernkraftwerke（Zwentendorf 1978、atomfreies Österreich 1999）、Wasserkraft。SUB：GeoSphere Austria、Großglockner など
・english（name「Englisch」）: `python3 tools/en_run.py at schulstufe-N`（en_at_units、seed 149000 + 100 × Schulstufe + 番号）。3–10 ← DE Klasse 3–10、11 ← DE 11＋12、12 ← DE 13（slug の abitur → bei-der-matura・fuer-die-matura、Sprachmittlung は österreichische Matura にないので slug・題を直す）。英文は Germany → Austria、vote at 16、skis
・informatik（name「Informatik」）: `python3 tools/at_inf.py [schulstufe-N]`（seed 820000 + 1000 × Schulstufe + 番号）。5–8 ← DE Klasse 5–8（Digitale Grundbildung）、9 ← DE 9＋10（Informatik, 5. Klasse AHS）。コード（<span class='code'>）の中は直さない。DSGVO の同意年齢は 14 歳
topics.php は de と共用（topic_defs_science_de・english_de・informatik_de）。core.php の subject_standard に at/science・at/english・at/informatik、grade_standard に at の Schulstufe ごとの基準名。DE の理科・英語・情報を直したら at_*.py も実行する
mq-geo.js と mq.php の MQ_GEO（このリポジトリの外）に at（9 Bundesländer）を足す必要がある

IE / Maths（Ireland。NCCA：Primary Mathematics Curriculum 2023（strands Number／Measures／Shape and Space／Data and Chance／Algebra）、Junior Cycle Mathematics（Number／Algebra and Functions／Geometry and Trigonometry／Statistics and Probability）、Leaving Certificate Mathematics（Number／Algebra／Functions／Geometry and Trigonometry／Statistics and Probability））— country `ie`（name「Ireland」、lang en、hreflang en-ie、standard「NCCA curriculum」）、subject `maths`、grade `senior-infants`・`first-class`〜`sixth-class`・`first-year`〜`third-year`・`fifth-year`・`sixth-year`（name「1st Class」「1st Year」、Transition Year はなし、unit.php で年齢）、A4。
UK（England）の単元を学年に：Year 1 → Senior Infants、Year 2 → 1st Class … Year 7 → 6th Class、Year 8 → 1st Year、Year 9 → 2nd Year、Year 10 → 3rd Year（Junior Cycle）、Year 11 → 5th Year、Year 12 → 6th Year（Leaving Cert）。ie_math.SKIP：Roman numerals、ヤードポンド法の converting units・units-and-scale-drawings、Y6 pie-charts（マイルの換算グラフ）、A level の力学。
`python3 tools/ie_math.py gen [Y …]` は UK の生成スクリプトを sandbox（/tmp/claude-0/ie_sb、tools の symlink の写し）で random.Random.seed をずらして動かし（run_shift、OFF は "ie{k}-<ファイル名>"）、出力を VAR に変種ごとに保存。`python3 tools/ie_math.py build [Y …]` は `tools/ie_common.py` の ie_text（£ → €、p → c、pounds/pence → euro/cent、Year N → 学年、National Curriculum・GCSE・KS・SATs → NCCA の言い方、BODMAS → BIMDAS、miles → km、名前と地名、€ 硬貨の色）で直して書く。ヤードポンド法・VAT 20 %・England・euro の換算・MTC の問題は落とし、別の変種の同じセットから埋める（足りなければ同じ単元の別のセット）。catalog は `python3 tools/ie_catalog.py`。
topics.php は uk と同じ（topic_gb・A level の調整に ie）。core.php の country_tag・grade_standard（ie maths）。UK の算数を直したら ie_math.py gen・build も（VAR を消してから）。mq-geo.js と MQ_GEO に ie（26 counties など）を足す必要がある

IE / Science・English・Computer Science（Ireland）— 算数と同じく UK の単元を学年に合わせて使う：`python3 tools/ie_port.py gen|build science|english|computing [Y …]`（sandbox で seed をずらした変種を var2/<教科>/<Y>/<slug>/k.json に、build は ie_common.ie_text で直し、英国だけの問題を落として別の変種で埋める）。
・science（name「Science」）: Year 1–7 → Senior Infants〜6th Class（Primary Science Curriculum）、Year 7–9 KS3・Year 10–11 GCSE → 1st〜3rd Year（Junior Cycle Science）、A level Year 12 → 5th Year、Year 13 → 6th Year（Leaving Certificate Biology・Chemistry・Physics）
・english（name「English」）: Year 1–10 → Senior Infants〜3rd Year、Year 11 → 5th Year（statutory word list・AO の単元は外す）
・computing（name「Computer Science」）: KS3 → 1st〜3rd Year（Junior Cycle Coding）、GCSE・A level → 5th・6th Year（Leaving Certificate Computer Science。UK の法律の単元は外す）。**Third・Fifth・Sixth Year は ie_port ではなく `python3 tools/ie_cs.py third-year|fifth-year|sixth-year [slug]` で作る（コードは Python、法律はアイルランド）**
ie_common：KS3 → (the) Junior Cycle（「100 KS3 grammar」→「100 Junior Cycle grammar」）、GCSE・A level → Leaving Certificate、DfE の「… subject content:」を消す。catalog は `python3 tools/ie_catalog.py`（SUBJ・LEVEL_S）、core.php の subject_standard・grade_standard に ie/science・english・computing。UK の生成スクリプトを直したら var2 を消して gen・build し直す

NZ / Maths・English・Science・Digital Technologies（New Zealand。The New Zealand Curriculum（Years 1–10。maths と English は 2025 年の refreshed curriculum の Phase 1–4）と NCEA（Years 11–13））— country `nz`（name「New Zealand」、hreflang en-nz、standard「The New Zealand Curriculum」）、subject `maths`・`english`・`science`・`digital-technologies`、grade `year-1`〜`year-13`、A4。
AU の単元を NZ の学年に：AU Year N → NZ Year N + 1（Foundation → Year 1、AU Year 12 → NZ Year 13）。`python3 tools/nz_port.py gen|build SUBJECT [auYear …]`（auYear は 0〜12。gen は ie と同じ sandbox で AU の生成スクリプトを seed をずらして動かし nzvar に、build は nz_common で直す。`--check` は書かずに問題を出す）。
nz_common：Year N → Year N + 1、Australian Curriculum・NAPLAN を消す、column graph → bar graph、mixed numeral → mixed number、esky → chilly bin、名前の一部を NZ・Māori の名前に。オーストラリアの地名・動物・制度・5c 硬貨を含む問題は落とし（maths だけは架空のデータの地名・動物を NZ のものに SWAP）、本文は TXT_FIX（季節・硬貨・10c の丸め・GST 15 %）のあと残った文やブロックを消す。消しすぎる単元・問題が足りない単元は作らない（AU のお金・時間帯・カレンダー・季節・海流の単元など）。
standard_code は「NZ Curriculum Mathematics and Statistics · Phase 2 · Number」「NCEA Level 2 Biology」、domain は maths が Number／Algebra／Measurement／Geometry／Statistics／Probability（Years 12–13 は Algebra／Calculus／…）、science が Living World／Material World／Physical World／Planet Earth and Beyond／Nature of Science（Years 12–13 は科目名）。catalog は `python3 tools/nz_catalog.py`。AU の生成スクリプトを直したら nzvar を消して gen・build し直す

MY / Maths・Science・English・Computer Science（Malaysia。KSSR（Year 1–6）・KSSM（Form 1–5、SPM）・STPM／MUET（Form 6））— country `my`（name「Malaysia」、hreflang en-my、standard「KSSR / KSSM」）、subject `maths`・`science`・`english`・`computer-science`、grade `year-1`〜`year-6`・`form-1`〜`form-6`、A4。イギリス英語、RM と sen（数は SG と同じ 5 桁以上はノーブレークスペース区切り）。
SG の単元をマレーシアの学年に：maths は Primary N → Year N、Secondary N → Form N、JC 1 → Form 5（KSSM Additional Mathematics）、JC 2 → Form 6（STPM Mathematics T）。science は Primary 3–6 → Year 3–6、Sec 1–2 → Form 1–2、Sec 3–4 → Form 4–5（Physics・Chemistry・Biology。Form 3 はまだなし）。english は Primary・Secondary をそのまま、JC 1・2 → Form 5・6。computer-science は Sec 3–4 → Form 4–5。
`python3 tools/my_port.py gen|build SUBJECT [SG の学年 …]`（gen は ie_math の sandbox で SG の生成を seed をずらして動かし myvar に、build は `tools/my_common.py` の my_text で直す。`--check` は書かない）。my_common：$ → RM、¢ → sen、dollars → ringgit、per cent はそのまま、Primary・Secondary・JC → Year・Form、O-Level → SPM、A-Level → STPM、SWAP（Jurong → Petaling Jaya など。maths だけ Singapore → Kuala Lumpur・Gardens by the Bay・National Day → Merdeka Day）。シンガポールの制度・地名・RM1 硬貨・RM2 札・GST・PDPA などの問題は落とす。skip：primary-1/money、primary-5/discount-gst-and-interest、secondary-3/ethics-law-and-society。
standard_code は「KSSR Mathematics (Revised 2017) · Year 5 · Number and Algebra」「KSSM Physics · Form 4」、standard_url は bpk.moe.gov.my（Form 6 は mpm.edu.my）。catalog は `python3 tools/my_catalog.py`。SG の生成スクリプトを直したら myvar を消して gen・build し直す
MY science の Form 3（SG にない）は `python3 tools/my_port.py gen|build science3`（CONF science3：UK KS3・KS4 の 10 単元を KSSM Science Form 3 の章に合わせて選ぶ（my_port.F3）、outglob で sandbox の content/uk を読む、write="science"、pence() で p・£ → sen・RM）。
MY computer-science の Form 1–3（KSSM Asas Sains Komputer）は `python3 tools/my_cs.py form-1`（uk_cs_ks3 の Year 7–9、Python、Form 3 に自前の malaysian-ict-law-and-ethics。seed は 500000 + 1000 × form + sort）。
MY は maths 152・science 102・english 108・computer-science 45 単元。mq-geo.js と MQ_GEO（リポジトリの外）に my（16 州・連邦直轄領）を足す必要がある

## 理科（Science）

教科を増やすときは catalog.json の subjects に（国, slug）を足す。理科は subject `science`（name「Science」）。
基準の名前は国の standard（算数用）と別なので、core.php の `subject_standard()` の表に「国/教科 → 基準名」を足す（grade_standard・国ページ・教科ページ・トピックページ・プレビューがこれを使う）。
トピックは教科ごと：topics.php の `topic_defs($country, $subject)` が science なら `topic_defs_science()`（matter・forces-and-motion・energy・living-things-and-ecosystems・earth-and-space・earths-systems・engineering-design）。
生成スクリプトは `gen_{国}_science_{学年}_*`、共通部品は `tools/sci_common.py`：
- `Unit(seed)` の `sets([(セット名, [maker, (maker, 上限), ...]) × 5])`。maker は item を返す関数（None で作り直し）。同じ問題文＋答えは単元の中で1回だけ。1つの maker は1セットに6問まで（(maker, n) で変える。足りないときは自動で少しずつ増やす）
- `bank([(問題, 答え, [誤答3], 解説)])` は手書きの問題（作るときに検査する）
- `item()`・`lesson(考え方HTML, [(例題, [手順], 答え)], [よくある間違い])`・`make(grade, slug, sort, NGSSコード, 原文, title, seo_title, short, meta, key_big, key_sub, body, faq, sets)`（standard_url は NGSS の PE ページ、domain は PS/LS/ESS/ETS から自動）
- 図：`bar_chart`・`pie`・`arrow`・`sun`。食物網は `tools/sci_foodweb.py`（meadow・pond・ocean・forest・desert、手で配置した図、矢印は「食べられるもの → 食べるもの」、plural()）
- 印刷で大きく出す図（食物網・公転・物質の循環・地球と重力）は `<svg data-pf='xl'>`（print.php が全幅にし、入らないときは次の小さい問題を入れる）
問題文に答えを決める数・名前・場面を入れる（同じ文は重複扱い）。誤答は「よくある間違い」から。理科の事実は正確に（食物網の食べるもの、星の距離、水の割合など）

US / Science / Grade 5（NGSS）
1. matter-is-made-of-particles (5-PS1-1) ✓ 2. properties-of-materials (5-PS1-3) ✓ 3. mixtures-and-solutions ✓ 4. physical-and-chemical-changes (5-PS1-4) ✓ 5. conservation-of-mass (5-PS1-2) ✓
6. gravity (5-PS2-1) ✓ 7. energy-in-food (5-PS3-1) ✓ 8. what-plants-need-to-grow (5-LS1-1) ✓ 9. food-webs (5-LS2-1) ✓ 10. decomposers-and-the-cycle-of-matter ✓
11. sun-and-stars (5-ESS1-1) ✓ 12. shadows-day-and-night (5-ESS1-2) ✓ 13. patterns-in-the-night-sky ✓ 14. earths-systems (5-ESS2-1) ✓ 15. water-on-earth (5-ESS2-2) ✓
16. protecting-earths-resources (5-ESS3-1) ✓ 17. engineering-design (3-5-ETS1) ✓

US / Science / Grade 4（NGSS。seed は 401xx）
1. energy-and-speed (4-PS3-1) ✓ 2. energy-transfer (4-PS3-2) ✓ 3. electric-circuits (4-PS3-2) ✓ 4. energy-conversions (4-PS3-4) ✓ 5. collisions (4-PS3-3) ✓
6. waves (4-PS4-1) ✓ 7. light-and-how-we-see (4-PS4-2) ✓ 8. sending-information-with-patterns (4-PS4-3) ✓ 9. plant-structures (4-LS1-1) ✓ 10. animal-structures (4-LS1-1) ✓
11. senses-and-the-brain (4-LS1-2) ✓ 12. rock-layers-and-fossils (4-ESS1-1) ✓ 13. weathering-and-erosion (4-ESS2-1) ✓ 14. earths-features-and-maps (4-ESS2-2) ✓
15. energy-resources (4-ESS3-1) ✓ 16. natural-hazards (4-ESS3-2) ✓
トピック waves-and-light（Waves, Light and Information）を足した。classifier() は分類が 3 つ以下だと what 側の誤答が足りないので、自前の maker を書く。
Unit の重複判定は問題文（図・表を除く文）なので、文に場面・名前・数を入れて変化させる

US / Science / Grade 3（NGSS。seed は 301xx）
1. balanced-and-unbalanced-forces (3-PS2-1) ✓ 2. patterns-of-motion (3-PS2-2) ✓ 3. magnets-and-static-electricity (3-PS2-3) ✓ 4. designing-with-magnets (3-PS2-4) ✓
5. life-cycles (3-LS1-1) ✓ 6. animal-groups (3-LS2-1) ✓ 7. inherited-traits (3-LS3-1) ✓ 8. traits-and-the-environment (3-LS3-2) ✓ 9. fossils-and-past-environments (3-LS4-1) ✓
10. variation-and-survival (3-LS4-2) ✓ 11. habitats-and-survival (3-LS4-3) ✓ 12. environmental-change (3-LS4-4) ✓ 13. weather-data (3-ESS2-1) ✓ 14. climates-of-the-world (3-ESS2-2) ✓
15. weather-hazards (3-ESS3-1) ✓

US / Science / Grade 6–8（NGSS MS は 3 学年まとめての基準なので、California の Preferred Integrated Model の配分で学年に分ける。seed は 601xx・701xx・801xx）
Grade 6（✓ 12 単元すべて）: cells-and-cell-theory (MS-LS1-1)、parts-of-a-cell (MS-LS1-2)、body-systems (MS-LS1-3)、senses-and-the-nervous-system (MS-LS1-8)、particles-and-states-of-matter (MS-PS1-4)、
thermal-energy-and-temperature (MS-PS3-4)、designing-to-control-heat-transfer (MS-PS3-3)、the-water-cycle (MS-ESS2-4)、air-masses-and-weather (MS-ESS2-5)、ocean-and-atmosphere-circulation (MS-ESS2-6)、
global-temperature-and-climate-change (MS-ESS3-5)、engineering-design-process (MS-ETS1-1〜4)
Grade 7（✓ 17 単元すべて）: atoms-and-molecules (MS-PS1-1)、properties-and-chemical-reactions (MS-PS1-2)、synthetic-materials (MS-PS1-3)、conservation-of-atoms (MS-PS1-5)、energy-in-chemical-reactions (MS-PS1-6)、
photosynthesis (MS-LS1-6)、cellular-respiration (MS-LS1-7)、resources-and-populations (MS-LS2-1)、interactions-in-ecosystems (MS-LS2-2)、cycling-of-matter-and-energy-flow (MS-LS2-3)、
ecosystem-changes (MS-LS2-4)、protecting-biodiversity (MS-LS2-5)、the-rock-cycle (MS-ESS2-1)、shaping-earths-surface (MS-ESS2-2)、plate-tectonics (MS-ESS2-3)、natural-resources (MS-ESS3-1)、human-impact-on-the-environment (MS-ESS3-3, MS-ESS3-4)
Grade 8（✓ 22 単元すべて）: newtons-third-law (MS-PS2-1)、forces-and-motion (MS-PS2-2)、electric-and-magnetic-forces (MS-PS2-3, MS-PS2-5)、gravity-and-mass (MS-PS2-4)、kinetic-energy (MS-PS3-1)、potential-energy (MS-PS3-2)、
energy-transfer-and-motion (MS-PS3-5)、wave-properties (MS-PS4-1)、light-and-sound-waves (MS-PS4-2)、digital-signals (MS-PS4-3)、plant-and-animal-reproduction (MS-LS1-4, MS-LS1-5)、
genes-and-mutations (MS-LS3-1)、asexual-and-sexual-reproduction (MS-LS3-2)、fossil-record (MS-LS4-1, MS-LS4-2)、embryo-similarities (MS-LS4-3)、natural-selection (MS-LS4-4, MS-LS4-6)、
artificial-selection-and-genetic-engineering (MS-LS4-5)、earth-moon-sun-system (MS-ESS1-1)、gravity-in-the-solar-system (MS-ESS1-2)、scale-of-the-solar-system (MS-ESS1-3)、geologic-time-scale (MS-ESS1-4)、forecasting-natural-hazards (MS-ESS3-2)
1 つの問題関数が同じ数・同じ文を何度も作らないよう、生成スクリプトの中で once(key, n) を使って回数を決める（名前だけ違う問題を減らす）

US / Science / K–2（NGSS。grade `kindergarten`（sort 0）・`grade-1`・`grade-2`。生成スクリプトは `gen_us_science_gk_*`（seed 91xx）・`g1_*`（101xx）・`g2_*`（201xx））
K–2 は**ページの上を軽く**：make() が title ≤ 40・key_big ≤ 40・key_sub ≤ 90 字を assert。body は `kid_lesson(絵, 太字の一文, [短い要点 3 つ], 例題, よくある間違い)`（絵と一文を先に、例題と間違いは後ろ）。太字の一文は key_big と同じにしない。
絵は `tools/sci_kids.py`（icon・card・row（words が長いとセル幅を自動で広げる）・scene、k_pics の絵も使える）。K はとても短い文でほぼ全問に絵、G1 は短い文で絵を多く。
同じ once のキーを別の問題関数で使わない（("eat", k) のように接頭辞を付ける）。似た答え（「plants and animals」と「plants and small animals」、嵐と竜巻など）を誤答に入れない
Kindergarten: 1. pushes-and-pulls (K-PS2-1) ✓ 2. changing-speed-and-direction (K-PS2-2) ✓ 3. sunlight-warms-earth (K-PS3-1) ✓ 4. shade-structures (K-PS3-2) ✓ 5. what-plants-and-animals-need (K-LS1-1) ✓
6. weather (K-ESS2-1) ✓ 7. how-living-things-change-their-environment (K-ESS2-2) ✓ 8. where-plants-and-animals-live (K-ESS3-1) ✓ 9. severe-weather (K-ESS3-2) ✓ 10. caring-for-earth (K-ESS3-3) ✓
Grade 1: 1. sound-and-vibrations (1-PS4-1) ✓ 2. light-and-seeing (1-PS4-2) ✓ 3. light-and-materials (1-PS4-3) ✓ 4. sending-signals-with-light-and-sound (1-PS4-4) ✓ 5. plant-and-animal-parts (1-LS1-1) ✓
6. parents-and-offspring (1-LS1-2) ✓ 7. young-plants-and-animals (1-LS3-1) ✓ 8. sun-moon-and-stars (1-ESS1-1) ✓ 9. daylight-and-seasons (1-ESS1-2) ✓
Grade 2: 1. properties-of-materials (2-PS1-1) ✓ 2. choosing-materials (2-PS1-2) ✓ 3. building-with-small-pieces (2-PS1-3) ✓ 4. heating-and-cooling (2-PS1-4) ✓ 5. what-plants-need (2-LS2-1) ✓
6. pollination-and-seed-dispersal (2-LS2-2) ✓ 7. habitats-and-biodiversity (2-LS4-1) ✓ 8. fast-and-slow-earth-changes (2-ESS1-1) ✓ 9. stopping-wind-and-water-erosion (2-ESS2-1) ✓
10. maps-of-land-and-water (2-ESS2-2) ✓ 11. solid-and-liquid-water (2-ESS2-3) ✓ 12. solving-problems-like-an-engineer (K-2-ETS1) ✓
トピック（topic_defs_science）：small-pieces・heating-and-cooling→matter、pollinat・offspring・living-things→living-things、engineer→engineering-design、sound-and-vibration→waves-and-light、shade→energy、sunlight-warms→energy だけ

US / Science / 高校（NGSS HS は科目に分かれていないので、一般的な 4 科目に分ける）— grade は科目：`biology`（sort 9）・`chemistry`（10）・`physics`（11）・`earth-and-space-science`（12）。unit.php に年齢と educationalLevel、core.php の gs() は科目名だけ
Biology（gen_us_science_bio_*、seed 901NN。HS-LS1〜LS4）: 1. dna-and-protein-synthesis ✓ 2. levels-of-organization ✓ 3. homeostasis-and-feedback ✓ 4. cell-division-and-differentiation ✓ 5. photosynthesis ✓ 6. carbon-and-macromolecules ✓ 7. cellular-respiration ✓
8. populations-and-carrying-capacity ✓ 9. energy-flow-and-matter-cycling ✓ 10. carbon-cycle ✓ 11. ecosystem-stability-and-biodiversity ✓ 12. group-behavior ✓ 13. meiosis-and-genetic-variation ✓ 14. punnett-squares-and-heredity ✓
15. evidence-for-evolution ✓ 16. natural-selection-and-adaptation ✓ 17. changes-in-trait-frequency ✓ 18. speciation-extinction-and-biodiversity ✓
Chemistry（gen_us_science_chem_*、seed 902NN。HS-PS1・PS2-6・PS3-4。共通データは `tools/sci_chem.py`：EL（元素）・EN/IE/RAD（傾向は実データで確かめた組だけを問う）・valence・ion_charge・atoms（式の原子数、かっこ対応）・split_eq・tally・eq_html・AM（教室用の原子量）・molar・num（カンマ付き）・STOICH（つり合った式））:
1. atomic-structure-and-isotopes ✓ 2. periodic-table-and-trends ✓ 3. chemical-bonding ✓ 4. intermolecular-forces-and-properties ✓ 5. types-of-chemical-reactions ✓ 6. balancing-chemical-equations ✓ 7. the-mole-and-molar-mass ✓
8. stoichiometry ✓ 9. energy-in-chemical-reactions ✓ 10. reaction-rates ✓ 11. chemical-equilibrium ✓ 12. nuclear-chemistry ✓ 13. thermal-energy-and-specific-heat ✓ 14. molecular-structure-and-materials ✓
化学の質量・量は現実に合わせる（Fe:S = 7:4 など、反応しきる量の比）。4 けた以上の数はカンマ（num、または生成後に commas()）
Physics（gen_us_science_phys_*、seed 903NN。HS-PS2・PS3・PS4。共通部品は `tools/sci_phys.py`：num（カンマ、負は −）・sci（× 10 の累乗）・uniq（答えと違う誤答 3 つ。足りないと None）・safe（maker を包み、誤答がそろわない問題を飛ばす）。g = 9.8 m/s²）:
1. motion-and-kinematics ✓ 2. newtons-laws-and-net-force ✓ 3. momentum-and-collisions ✓ 4. impulse-and-collision-safety ✓ 5. gravitational-force ✓ 6. electric-force-and-coulombs-law ✓ 7. electromagnetism-and-induction ✓ 8. kinetic-and-potential-energy ✓
9. conservation-of-energy ✓ 10. energy-conversion-and-efficiency ✓ 11. electric-and-magnetic-fields ✓ 12. wave-properties ✓ 13. digital-and-analog-signals ✓ 14. wave-particle-duality ✓ 15. electromagnetic-radiation-and-matter ✓ 16. wave-technologies ✓
物理の数値は現実に合わせる（衝突後の運動エネルギーが前より増えない、ランプの強さなど）。人の名前を使う問題は who で代名詞を避ける
Earth and Space Science（gen_us_science_ess_*、seed 904NN。HS-ESS1〜3。sci_phys の num・uniq・safe を使う）: 1. the-sun-and-nuclear-fusion ✓ 2. the-big-bang ✓ 3. stars-and-the-origin-of-elements ✓ 4. keplers-laws-and-orbits ✓ 5. plate-tectonics-and-crust-age ✓ 6. earths-early-history ✓
7. landforms-and-earth-processes ✓ 8. earths-interior-and-mantle-convection ✓ 9. feedbacks-in-earth-systems ✓ 10. climate-and-energy-flow ✓ 11. water-and-earth-materials ✓ 12. carbon-cycle-and-earth-systems ✓ 13. coevolution-of-life-and-earth ✓
14. natural-resources-and-hazards ✓ 15. sustainability-and-human-impact ✓ 16. climate-change-data-and-models ✓
トピック：big-bang・kepler・orbit・universe→earth-and-space、matter の out に nuclear-fusion・earth-materials、living-things の out に climate-and-energy
US / Science は Kindergarten〜Grade 8・高校 4 科目（Biology・Chemistry・Physics・Earth and Space Science）まで完了。次は他の国の理科か、GDP 順で次の国の算数

UK / Science（National Curriculum in England, science programmes of study）— country `uk`、subject `science`、grade `year-N`、A4。生成スクリプトは `gen_uk_science_yN_*`（seed は 6NNcc：Year 6 は 616cc）、共通部品は `tools/uk_sci.py`（sci_common の上に make_uk(year, slug, sort, topic, std_text, …)：standard_code「Year 6: Light」、domain は programme of study の見出し（Light、Electricity、Animals, including humans、Living things and their habitats、Evolution and inheritance、Working scientifically）、standard_url は GOV.UK の science programmes of study。UK の名前（uk_ks3.People）。LEAKS で color・meter・liter・behavior・gray・aluminum・flashlight・Mom・inch など米国の語を落とす（newton meter は除く））と図 `tools/uk_sci_pics.py`（circuit・parallel・symbol：英国の回路記号（cell・battery・lamp・switch_open/closed・buzzer・motor・gap・wire）、layers（地層と化石）、seeing（光源→物→目の光線図）、shadow_setup）。
イギリス英語（colour, metre, litre, centre, torch, Mum, aluminium, fibre, mould, favourite, pupils）。sci_common.make に country・url を足した（Year 1・2 は K–2 と同じくページ上部を軽く）。Unit.take は TypeError・KeyError なども None 扱い。
**Unit の重複判定は問題文（タグを除く）＋正解なので、図だけ違う問題は同じ文にしない**（文に数・名前・選択肢を入れる）
UK / Science / Year 6
1. classifying-living-things ✓ 2. classification-keys ✓ 3. micro-organisms ✓ 4. the-circulatory-system ✓ 5. diet-exercise-and-lifestyle ✓ 6. transporting-nutrients-and-water ✓ 7. fossils ✓ 8. inheritance-and-variation ✓
9. adaptation-and-evolution ✓ 10. how-light-travels ✓ 11. how-we-see ✓ 12. shadows-and-reflection ✓ 13. circuit-symbols ✓ 14. brightness-and-voltage ✓ 15. circuits-and-switches ✓ 16. working-scientifically ✓
トピック：classif・circulatory・diet-・nutrient・^fossils$・micro-organism→living-things、voltage→energy、how-we-see・reflection→waves-and-light（earth-and-space の out に reflection）、working-scientifically（新トピック、3 単元以上で公開）
UK / Science / Year 5（seed 615cc）
1. life-cycles ✓ 2. reproduction-in-plants-and-animals ✓ 3. growing-up-and-old-age ✓ 4. properties-of-materials ✓ 5. dissolving-and-solutions ✓ 6. separating-mixtures ✓ 7. reversible-and-irreversible-changes ✓
8. the-solar-system ✓ 9. day-night-and-the-moon ✓ 10. gravity ✓ 11. air-and-water-resistance ✓ 12. friction ✓ 13. levers-pulleys-and-gears ✓ 14. working-scientifically ✓（Year 6 の問題関数を import し、EXP・CONC・seed を入れ替えて再利用）
トピック：resistance・friction・lever→forces-and-motion、growing-up→living-things、reversible→matter
UK / Science / Year 4（seed 614cc。Year 6 の生成スクリプトを import して U・R・P を新しい seed に入れ替え、uk_sci.USED.clear() してから問題関数を再利用できる）
1. grouping-living-things ✓ 2. using-classification-keys ✓ 3. changing-environments ✓ 4. the-digestive-system ✓ 5. teeth ✓ 6. food-chains ✓ 7. solids-liquids-and-gases ✓
8. changes-of-state ✓ 9. the-water-cycle ✓ 10. how-sounds-are-made ✓ 11. pitch-and-volume ✓ 12. electrical-appliances-and-circuits ✓ 13. conductors-and-insulators ✓ 14. working-scientifically ✓
uk_sci の LEAKS は「sound meter・newton meter」など計器の meter を除く（英国でも計器は meter）
**セットの配分を書く前に、各問題関数が作れる問題の数を数える**（ちょうど同じ数だと soft cap で足りなくなる。余裕をもたせる）
UK / Science / Year 3（seed 613cc。図は uk_sci_pics の plant(labels)（花・葉・茎・根に A〜D）と magnets(a, b)・_bar（棒磁石、N は赤・S は青））
1. parts-of-a-flowering-plant ✓ 2. what-plants-need-to-grow ✓ 3. how-water-moves-in-plants ✓ 4. flowers-pollination-and-seeds ✓ 5. food-and-nutrition ✓ 6. skeletons-and-muscles ✓ 7. comparing-and-grouping-rocks ✓
8. how-fossils-are-formed ✓ 9. soils ✓ 10. light-and-dark ✓ 11. shadows ✓ 12. pushes-pulls-and-surfaces ✓ 13. magnets-attract-and-repel ✓ 14. magnetic-materials ✓ 15. working-scientifically ✓
Year 5・6 の問題関数を再利用（reproduction・diet・fossils・light・shadows・friction・working scientifically）。2 つのモジュールを使うときは両方の U・R・P を同じ Unit にする（shadows）。
光の実験は暗い所の植物の高さを測らない（暗所の植物は伸びる）。葉の数にする。鋼の釘で引っかけるのは granite・basalt・obsidian 以外（marble・slate も傷が付く）。英国の 1p・2p 硬貨は鋼なので磁石の問題に硬貨を使わない
pool を数える: `cd tools; python3 sci_pool.py モジュール名 g_x g_y`（maker を 5000 回呼んで問題文＋答えの種類を数える）。図だけ違う問題は数に入らない
トピック：nutrition・skeleton・fossils-are→living-things、fossils-are・^soils$→earths-systems（out に water-moves）、^shadows$→waves-and-light
UK / Science / Year 2（KS1。seed 612cc。ページの上は軽く（title ≤ 40・key_big ≤ 40・key_sub ≤ 90）、body は kid_lesson（K.row の絵＋太字の一文）。共通部品は `tools/uk_ks1.py`（sci_kids の絵に英国の名前：bug → ladybird、flashlight → torch。card・row・which_of）。LEAKS に ladybug
1. living-dead-and-never-alive ✓ 2. habitats ✓ 3. microhabitats ✓ 4. simple-food-chains ✓ 5. seeds-and-bulbs ✓ 6. what-plants-need-to-stay-healthy ✓
7. animals-and-their-young ✓ 8. what-animals-need-to-survive ✓ 9. staying-healthy ✓ 10. uses-of-everyday-materials ✓ 11. changing-the-shape-of-materials ✓ 12. working-scientifically ✓
**set の配分は pool を数えてから書く。`if False`・`(g, 0)`・`[...][:n]` のような仮の書き方を set に残さない**（`grep -n "if False\|, 0)" ファイル` で確かめる）
誤答に正解と同じ意味の選択肢を入れない（「too cold」が 2 つ、「melt」が 2 つなど）。答えの種類（good・cold・hot など）で誤答を選ぶ
トピック：living-dead・seeds-and-bulbs・staying-healthy→living-things
UK / Science / Year 1（KS1。seed 611cc。Year 2 と同じルール。人の体の図は uk_sci_pics.body(labels)（体の右側から線を引き、ラベルの縦位置は 30 px 以上あける））
1. garden-and-wild-plants ✓ 2. deciduous-and-evergreen-trees ✓ 3. parts-of-a-plant ✓ 4. animal-groups ✓ 5. carnivores-herbivores-and-omnivores ✓ 6. animal-bodies ✓
7. parts-of-the-body ✓ 8. the-five-senses ✓ 9. objects-and-materials ✓ 10. properties-of-materials ✓ 11. four-seasons ✓ 12. weather-and-day-length ✓
性質の問題の誤答は物ごとに手で書く（紙やすりに「dull」も当てはまるため）。天気の誤答は近い天気（stormy と windy、foggy と cloudy、frosty と snowy）を外す
トピック：carnivore・evergreen→living-things、day-length→earth-and-space、four-seasons→earths-systems
UK / Science / KS3 Year 7–9（National Curriculum の KS3 science は 3 学年まとめての内容なので、一般的な配分で学年に分ける）— seed は 617cc・618cc・619cc。make_ks3(year, slug, sort, subject, topic, …)：standard_code「KS3 Biology: Cells and organisation」、domain は Biology／Chemistry／Physics。
US の NGSS 生成スクリプトの問題関数は `uk_sci.adopt_us(モジュール名, U)`（U・R・UK の People を入れる）と `ukm(maker)`（UKSP でイギリス式に直す：colour・metre・aluminium・caesium・non-metal・reactivity series・displacement・fertiliser・rubbish・power station・sledge・toilet など。米国の語・単位が残ると落とす。名前・数字・表を除いた文で重複を判定するので、データだけ違う同じ問題は 1 回）で再利用する。
US の生成スクリプトの数は ukm を通すと少なくなる。sci_pool.py で ukm した名前（us_x = ukm(M.g_x)）を数えてから配分を書く。US の族の番号（17・18）は使わない（UK は group 7・0）。不溶の金属酸化物（鉄・銅）を「アルカリ性」にしない。お金は 100p 以上を £1.04 の形に
Year 7: 1. cells ✓ 2. specialised-cells-and-organisation ✓ 3. skeleton-and-muscles ✓ 4. human-reproduction ✓ 5. plant-reproduction ✓ 6. particles-and-states-of-matter ✓ 7. elements-atoms-and-compounds ✓ 8. acids-and-alkalis ✓ 9. mixtures-and-separation ✓ 10. forces ✓ 11. sound ✓ 12. light ✓ 13. space ✓
Year 8: 1. food-and-digestion ✓ 2. breathing-and-gas-exchange ✓ 3. respiration ✓ 4. photosynthesis ✓ 5. ecosystems-and-food-webs ✓ 6. periodic-table ✓ 7. metals-and-non-metals ✓ 8. chemical-reactions ✓ 9. rocks-and-the-rock-cycle ✓ 10. the-atmosphere-and-climate ✓ 11. electricity ✓ 12. magnetism-and-electromagnets ✓ 13. energy-and-power ✓
Year 9: 1. inheritance-and-dna ✓ 2. variation-and-evolution ✓ 3. health-and-drugs ✓ 4. exothermic-and-endothermic-reactions ✓ 5. reactivity-and-extraction ✓ 6. materials ✓ 7. speed-and-motion ✓ 8. pressure ✓ 9. work-and-moments ✓ 10. waves ✓ 11. thermal-energy ✓ 12. gravity-and-space ✓
KS3 の範囲を超える US の問題（ΔH・kJ/mol・g/mol・逆反応の活性化エネルギー）は包んで落とす。KS3 の用語：resultant force・polythene・ethene・fibreglass
トピック：digestion・gas-exchange・health-and-drugs→living-things、metals-and・extraction→matter、^pressure$・moments→forces-and-motion、gravity-and-space→earth-and-space も
UK / Science / KS4 Year 10–11（GCSE Combined Science。AQA などの一般的な配分で 2 学年に分ける）— seed は 620cc・621cc。make_ks4(year, slug, sort, subject, topic, …)：standard_code「KS4 Biology: Bioenergetics」、domain は Biology／Chemistry／Physics。
共通部品は `tools/uk_ks4.py`：U4(seed) → (U, R, P, us)。us("chem_reaction_rates", "g_rate", drop=(…), rep=((古い, 新しい), …)) で US 高校の問題関数をイギリス式（ukm）にして使う（rep で文字を置き換え、drop で語を含む問題を落とす）。us.uk(モジュール, 関数) で UK の生成スクリプトの問題関数を同じ U・R・P で使う。build(U, year, slug, sort, subject, topic, std, title, short, meta, kb, ks, think, ex, mist, faq, sets)。
生成スクリプトは `if __name__ == "__main__":` の後で build を呼ぶ（sci_pool.py で import しても JSON を書かない）。体積は cm³、血糖は mmol/L、g = 9.8 N/kg、photon・ATP・meiosis I は使わない（rep・drop で消す）。UKSP に trolley・lorry・ionise・fertilise などを足した
Year 10: 1. cell-structure-and-transport ✓ 2. cell-division ✓ 3. organisation-and-enzymes ✓ 4. infection-and-response ✓ 5. atomic-structure-and-the-periodic-table ✓ 6. bonding-and-structure ✓ 7. quantitative-chemistry ✓ 8. chemical-changes ✓ 9. energy-changes ✓ 10. energy ✓ 11. electricity ✓ 12. particle-model-and-density ✓ 13. atomic-structure-and-radioactivity ✓
Year 11: 1. photosynthesis-and-respiration ✓ 2. homeostasis-and-hormones ✓ 3. genetics-and-evolution ✓ 4. ecology ✓ 5. rates-and-equilibrium ✓ 6. organic-chemistry ✓ 7. chemical-analysis ✓ 8. chemistry-of-the-atmosphere ✓ 9. using-resources ✓ 10. forces-and-motion ✓ 11. waves-and-the-electromagnetic-spectrum ✓ 12. magnetism-and-electromagnetism ✓
トピック：infection・enzyme・^ecology$→living-things（out に bonding-and-structure）、quantitative・chemical-analysis・organic→matter、atmosphere→earths-systems、forces-and-motion の out に electromagnetic-spectrum
UK / Science / Year 12–13（A level Biology・Chemistry・Physics。DfE の GCE AS and A level subject content。Year 12 は AS の内容、Year 13 は残り。1 つの学年ページに 3 科目が並ぶ（domain が Biology／Chemistry／Physics））— standard_code は「A level Chemistry: Physical chemistry」形式、standard_url は GOV.UK の GCE AS and A level biology, chemistry, physics and psychology、seo_title は「Year 12 A Level Physics: Electricity Worksheets」。
問題は `tools/al_bio.py`・`al_chem.py`・`al_phys.py`（すべて自前。各モジュールの R を build が入れ替える。maker は k=None で種類を選び、K(f, "kind", …) で種類を固定）。UNITS(year) に U(subject, sort, slug, topic, std, title, short, meta, kb, ks, think, ex, mist, faq, sets) を並べる。
共通部品は `tools/uk_alsci.py`：nf（3 有効数字、1,000 からカンマ、10⁻³ 未満・10⁶ 以上は × 10ⁿ）、nq（数の答え。誤答は実際の間違いから、すべて整数なら整数で表示、3 つそろわないと None）、tq（文の答え）、once_maker（手書きの問題の bank）、build(mod, year, slug)（seed は 700000 + 100 × 学年 + sort、「-5」を「−5」に、米国式の語を LEAK で止める）。gen_uk_science_y12_*・y13_* は build を呼ぶだけ。
bank は単元全体で 1 回ずつしか使えないので、使う数より 3〜5 行多く書く。pool は scratchpad の alpool.py（maker を 4000 回呼んで種類を数える）で確かめてから配分を書く。定数は data sheet の値（h = 6.63 × 10⁻³⁴、g = 9.81、R = 8.31、Kw = 1.00 × 10⁻¹⁴）、A<sub>r</sub> は小数第 1 位
Year 12: Biology 1. biological-molecules ✓ 2. cells-and-the-immune-system ✓ 3. exchange-and-transport ✓ 4. genetic-information-and-variation ✓／Chemistry 6. atomic-structure-and-amount-of-substance ✓ 7. bonding-and-energetics ✓ 8. kinetics-and-equilibria ✓ 9. redox-and-inorganic-chemistry ✓ 10. organic-chemistry-alkanes-alkenes-and-alcohols ✓／Physics 11. particles-and-quantum-phenomena ✓ 12. waves-and-optics ✓ 13. mechanics-and-materials ✓ 14. electricity ✓
Year 13: Biology 1. photosynthesis-respiration-and-energy-transfer ✓ 2. response-and-homeostasis ✓ 3. genetics-populations-and-evolution ✓ 4. gene-expression-and-biotechnology ✓／Chemistry 5. thermodynamics-and-rate-equations ✓ 6. acids-bases-and-electrode-potentials ✓ 7. transition-metals ✓ 8. further-organic-chemistry-and-analysis ✓／Physics 9. circular-motion-and-oscillations ✓ 10. thermal-physics-and-ideal-gases ✓ 11. gravitational-and-electric-fields ✓ 12. capacitors-and-magnetic-fields ✓ 13. nuclear-physics ✓
トピック：biological-molecules・exchange-and-transport→living-things、kinetics・acids-bases・transition-metals→matter、mechanics・gravitational→forces-and-motion、thermal・capacitor→energy、genetic-information は energy・waves の out
UK / Science は Year 1〜13（KS1〜KS4 Combined Science、A level Biology・Chemistry・Physics）まで完了。次は他の国の理科

IN / Science（CBSE 2025-26 Science syllabus / NCERT 教科書。1 単元 = 1 章）— country `in`、subject `science`、grade `class-N`、A4。standard_code は「Class 10, Chapter 11: Electricity」、domain は CBSE の Unit（Chemical Substances – Nature and Behaviour／World of Living／Natural Phenomena／Effects of Current／Natural Resources）、standard_url は cbseacademic の Science_Sec_2025-26.pdf（in_sci.STD_URL）。core.php の subject_standard() に 'in/science'。
共通部品は `tools/in_sci.py`（U(sort, slug, chapter, unit_name, std, title, short, meta, kb, ks, think, ex, mist, faq, sets)、pairs(rows, fwd, back)（表から両方向の問題）、K(f, *kinds)、build(mod, level, slug)：seed は 720000 + 100 × level + sort、インドの名前、「-5」→「−5」、LEAK（米国式の語と $・£・pupils・GCSE・miles など）で止める）。数は uk_alsci の nf・nq・tq・once_maker。
単元の定義は `tools/in_sci10.py`（UNITS(level)）＝ in_sci10a（化学 Ch 1–4）＋ in_sci10b（生物 Ch 5–8・13）＋ in_sci10c（物理 Ch 9–12：New Cartesian sign convention、鏡 1/v + 1/u = 1/f、レンズ 1/v − 1/u = 1/f、P = 1/f、V = IR、₹ の kWh、Fleming の左手の法則、220 V・50 Hz）。gen_in_science_c10_* は build を呼ぶだけ。
IN / Science / Class 10: 1. chemical-reactions-and-equations ✓ 2. acids-bases-and-salts ✓ 3. metals-and-non-metals ✓ 4. carbon-and-its-compounds ✓ 5. life-processes ✓ 6. control-and-coordination ✓ 7. how-do-organisms-reproduce ✓ 8. heredity ✓
9. light-reflection-and-refraction ✓ 10. the-human-eye-and-the-colourful-world ✓ 11. electricity ✓ 12. magnetic-effects-of-electric-current ✓ 13. our-environment ✓
トピック：carbon-and-its→matter、life-processes・control-and-coordination・our-environment→living-things、human-eye→waves-and-light、light-reflection は energy の out
IN / Science / Class 9（CBSE の Unit：Matter – Its Nature and Behaviour／Organization in the Living World／Motion, Force and Work／Food; Food Production。standard_text は CBSE 2025-26 の原文。separating the components of a mixture と commercial unit of energy（kWh）は CBSE が除外）— 単元の定義は `tools/in_sci9.py`（UNITS(9) ＝ in_sci9a 化学 Ch 1–4 ＋ in_sci9b 生物 Ch 5・6・12 ＋ in_sci9c 物理 Ch 7–11）。gen_in_science_c9_* は build を呼ぶだけ。
in_sci9 は TRIM = True：build が 3 有効数字の末尾の 0 を消し（60.0 → 60、0.500 → 0.5）、4 けた以上の整数にカンマを付ける（「in 1665」のような年は除く）。in_sci9b.odd_one(groups, q, qn) は「Which of these is a pulse?」「… is not …?」の問題。g は 9.8（PE・power は問題文に「Take g = 10 m/s²」）、π は 22/7
1. matter-in-our-surroundings ✓ 2. is-matter-around-us-pure ✓ 3. atoms-and-molecules ✓ 4. structure-of-the-atom ✓ 5. the-fundamental-unit-of-life ✓ 6. tissues ✓ 7. motion ✓ 8. force-and-laws-of-motion ✓ 9. gravitation ✓ 10. work-and-energy ✓ 11. sound ✓ 12. improvement-in-food-resources ✓
2026-27 から Class 9 は新しい教科書 Exploration（13 章）：章番号・題・sort・standard_code は `tools/in_sci9d.py` の EXP・NEW・renumber()（in_sci.build が class-9 で自動）。新しい 5 単元（entering-secondary-science simple-machines reproduction-how-life-continues patterns-in-life-diversity-and-classification earth-as-a-system）も in_sci9d ✓。旧課程の 3 単元（matter-in-our-surroundings・gravitation・improvement-in-food-resources）は最後に「More practice」として残す
トピック：^gravitation$→forces-and-motion、unit-of-life・^tissues$・food-resources→living-things（earths-systems の out に food-resources、living-things の out に structure-of-the-atom）
IN / Science / Class 6–8（NCERT Curiosity。1 単元 = 1 章。CBSE の Unit はないので domain は The Nature of Science／The World of the Living／Materials／Physical Phenomena／Earth and Space）— 単元の定義は `tools/in_sciN.py`（BOOK = "Curiosity"、STD_URL は NCERT の教科書ページ（Class 6 は textbook.php?fecu1=0-12）、TRIM = True）＝ in_sciNa ＋ in_sciNb。
in_sci.build は mod.BOOK があると standard_code を「Class 6, Curiosity Chapter 4: Exploring Magnets」、seo_title を「(NCERT Curiosity Chapter 4)」にし、standard_url に mod.STD_URL を使う。
in_sci6a に Class 6–8 用の odd_one（説明は「X: ラベル.」の形で動詞の数の一致を避ける。non-・in…able・opaque などの否定のラベルでは「not」の問題を作らない）と nq（単位の前に空白、100 万以上・0.001 未満・負の誤答を落とす）
IN / Science / Class 6: 1. the-wonderful-world-of-science ✓ 2. diversity-in-the-living-world ✓ 3. mindful-eating-a-path-to-healthy-body ✓ 4. exploring-magnets ✓ 5. measurement-of-length-and-motion ✓ 6. materials-around-us ✓
7. temperature-and-its-measurement ✓ 8. a-journey-through-states-of-water ✓ 9. methods-of-separation-in-everyday-life ✓ 10. living-creatures-exploring-their-characteristics ✓ 11. natures-treasures ✓ 12. beyond-earth ✓
トピック：separation→matter、^temperature-and→energy、living-world・living-creatures→living-things、beyond-earth→earth-and-space（earths-systems の out）、natures-treasures→earths-systems、world-of-science→working-scientifically
IN / Science / Class 7（STD_URL は textbook.php?gecu1=0-12）: 1. the-ever-evolving-world-of-science ✓ 2. exploring-substances-acidic-basic-and-neutral ✓ 3. electricity-circuits-and-their-components ✓ 4. the-world-of-metals-and-non-metals ✓
5. changes-around-us-physical-and-chemical ✓ 6. adolescence-a-stage-of-growth-and-change ✓ 7. heat-transfer-in-nature ✓ 8. measurement-of-time-and-motion ✓ 9. life-processes-in-animals ✓ 10. life-processes-in-plants ✓ 11. light-shadows-and-reflections ✓ 12. earth-moon-and-the-sun ✓
LEAKS の " nan" は空白つきの部分一致なので nanosecond も止まる。トピック：acidic-basic・physical-and-chemical→matter、adolescence→living-things
IN / Science / Class 8（STD_URL は textbook.php?hecu1=0-13）: 1. exploring-the-investigative-world-of-science ✓ 2. the-invisible-living-world-beyond-our-naked-eye ✓ 3. health-the-ultimate-treasure ✓ 4. electricity-magnetic-and-heating-effects ✓
5. exploring-forces ✓ 6. pressure-winds-storms-and-cyclones ✓ 7. particulate-nature-of-matter ✓ 8. nature-of-matter-elements-compounds-and-mixtures ✓ 9. the-amazing-world-of-solutes-solvents-and-solutions ✓ 10. light-mirrors-and-lenses ✓
11. keeping-time-with-the-skies ✓ 12. how-nature-works-in-harmony ✓ 13. our-home-earth-a-unique-life-sustaining-planet ✓
in_sci.build の TRIM のカンマは年に付けない（「(1986)」「the year 2026」「of 1987」「since 1973」の形と「2023 was」。単位が続く数にはカンマ）。年を文頭に書かない（「The year 2024 is…」と書く）
set を回して選択肢を作らない（文字列の set は実行ごとに順番が変わる。sorted() する）。生成スクリプトを 2 回動かして md5 が同じか確かめる
トピック：^health-the・nature-works→living-things、time-with-the-skies→earth-and-space（out に our-home-earth）、cyclone→earths-systems
IN / Science / Class 3–5（NCERT Our Wondrous World（EVS: The World Around Us、2025 年の新しい教科書）。subject は science のまま、seo_title は「Class 3 EVS Worksheet」（in_sciN.SUBJ = "EVS"）、BOOK = "Our Wondrous World"、STD_URL は NCERT の教科書ページ）— 単元は `tools/in_sciN.py` ＝ in_sciNa ＋ in_sciNb。domain は教科書のテーマ（Our Families and Communities／Life Around Us／Water／Food and Health／Things Around Us など）。とても短い文、₹ のお金の問題は in_sci3a.c_money
Class 1–2 は NCERT に理科・EVS の教科がない（Joyful Mathematics・英語・ヒンディー語などだけ）ので作らない
IN / Science / Class 3: 1. family-and-friends ✓ 2. going-to-the-mela ✓ 3. celebrating-festivals ✓ 4. getting-to-know-plants ✓ 5. plants-and-animals-live-together ✓ 6. living-in-harmony ✓ 7. water-a-precious-gift ✓ 8. food-we-eat ✓ 9. staying-healthy-and-happy ✓ 10. this-world-of-things ✓ 11. making-things ✓ 12. taking-charge-of-waste ✓
トピック：world-of-things・making-things→matter、food-we-eat・living-in-harmony→living-things、charge-of-waste→earths-systems（family・mela・festivals はトピックなし）
IN / Science / Class 4: 1. living-together ✓ 2. exploring-our-neighbourhood ✓ 3. nature-trail ✓ 4. growing-up-with-nature ✓ 5. food-for-health ✓ 6. happy-and-healthy-living ✓ 7. how-things-work ✓ 8. how-things-are-made ✓ 9. different-lands-different-lives ✓ 10. our-sky ✓
in_sci4.NOCOMMA = {"1098"}：TRIM のカンマを付けない数（電話番号）。鳥の「feet」も LEAK で止まるので toes・claws と書く
トピック：nature-trail・food-for-health・healthy-living→living-things、things-are-made→matter、how-things-work→forces-and-motion、different-lands→earths-systems
IN / Science / Class 5: 1. water-the-essence-of-life ✓ 2. journey-of-a-river ✓ 3. the-mystery-of-food ✓ 4. our-school-a-happy-place ✓ 5. our-vibrant-country ✓ 6. some-unique-places ✓ 7. energy-how-things-work ✓ 8. clothes-how-things-are-made ✓ 9. rhythms-of-nature ✓ 10. earth-our-shared-home ✓
domain は教科書のテーマ（Life Around Us／Health and Well-being／Incredible India／Things Around Us／Our Amazing Planet）。日の出・日の入りの問題は現実の時刻に合わせる（6 月の Delhi は 5 時台〜7 時台）
トピック：mystery-of-food・our-shared-home→living-things、journey-of-a-river→earths-systems、rhythms-of-nature→earth-and-space、^how-things-work$→forces-and-motion（Class 5 の energy-how-things-work は energy だけ）
IN / Science / Class 11–12（CBSE Senior Secondary 2025-26 / NCERT Physics・Chemistry・Biology。1 単元 = 1 章。1 つの学年ページに 3 科目が並ぶ（domain が Physics／Chemistry／Biology）。sort は学年の中で Physics → Chemistry → Biology の通し番号）— 単元は `tools/in_s11p.py`・`in_s11c.py`・`in_s11b.py`（Class 12 は in_s12*）の UNITS()、まとめは `tools/in_sci11.py`（TRIM・G98 = True）。gen_in_science_c11_* は build を呼ぶだけ（seed は 720000 + 100 × 学年 + sort）。
共通部品は `tools/in_srs.py`：SU(subj, sort, slug, chapter, …, chname=)（standard_code「Class 11 Physics, Chapter 5: Laws of Motion」、seo「… Class 11 Physics Worksheet with Answers (NCERT Chapter 5)」、standard_url は CBSE の Physics／Chemistry／Biology_SrSec_2025-26.pdf）、A(al_phys などの maker, kinds)（UK A level の問題関数を使う）、N（数の答え）、B（bank）。化学・生物は T() で UK の単位を NCERT 式に（dm³→L、cm³→mL、mol dm⁻³→mol L⁻¹、Mr→molar mass）。g = 9.8（G98 で 9.81 も直す）。
自前の数値 maker は ri()・rf() で数を広く散らして pool を確保する（固定のタプルだと pool が足りない）。生物は OD(groups)（項目はグループ間で重複不可。FAM（_fam）で同じ系統のグループから誤答を選ぶ）と pairs と bank が中心。bank の使用数は行数 − 3 まで
Class 11: Physics 1. units-and-measurements ✓ 2. motion-in-a-straight-line ✓ 3. motion-in-a-plane ✓ 4. laws-of-motion ✓ 5. work-energy-and-power ✓ 6. system-of-particles-and-rotational-motion ✓ 7. gravitation ✓ 8. mechanical-properties-of-solids ✓ 9. mechanical-properties-of-fluids ✓ 10. thermal-properties-of-matter ✓ 11. thermodynamics ✓ 12. kinetic-theory ✓ 13. oscillations ✓ 14. waves ✓
／Chemistry 15. some-basic-concepts-of-chemistry ✓ 16. structure-of-atom ✓ 17. classification-of-elements-and-periodicity-in-properties ✓ 18. chemical-bonding-and-molecular-structure ✓ 19. chemical-thermodynamics（NCERT Ch 5 Thermodynamics）✓ 20. equilibrium ✓ 21. redox-reactions ✓ 22. organic-chemistry-some-basic-principles-and-techniques ✓ 23. hydrocarbons ✓
／Biology 24. the-living-world ✓ 25. biological-classification ✓ 26. plant-kingdom ✓ 27. animal-kingdom ✓ 28. morphology-of-flowering-plants ✓ 29. anatomy-of-flowering-plants ✓ 30. structural-organisation-in-animals ✓ 31. cell-the-unit-of-life ✓ 32. biomolecules ✓ 33. cell-cycle-and-cell-division ✓ 34. photosynthesis-in-higher-plants ✓ 35. respiration-in-plants ✓ 36. plant-growth-and-development ✓ 37. breathing-and-exchange-of-gases ✓ 38. body-fluids-and-circulation ✓ 39. excretory-products-and-their-elimination ✓ 40. locomotion-and-movement ✓ 41. neural-control-and-coordination ✓ 42. chemical-coordination-and-integration ✓
トピック：chemical-thermodynamics・kinetic-theory→matter と energy、properties-of-solids・fluids→matter と forces-and-motion、rotational-motion→forces-and-motion、oscillations→forces-and-motion と waves-and-light、breathing・excretory・locomotion・^biomolecules$→living-things（matter の out に anatomy（atom に当たる））
Class 12（単元は `tools/in_s12p.py`・`in_s12c.py`・`in_s12b.py`、まとめは `tools/in_sci12.py`。sort は Physics 1–14 → Chemistry 15–24 → Biology 25–37）: Physics 1. electric-charges-and-fields ✓ 2. electrostatic-potential-and-capacitance ✓ 3. current-electricity ✓ 4. moving-charges-and-magnetism ✓ 5. magnetism-and-matter ✓ 6. electromagnetic-induction ✓ 7. alternating-current ✓ 8. electromagnetic-waves ✓ 9. ray-optics-and-optical-instruments ✓ 10. wave-optics ✓ 11. dual-nature-of-radiation-and-matter ✓ 12. atoms ✓ 13. nuclei ✓ 14. semiconductor-electronics ✓
／Chemistry 15. solutions ✓ 16. electrochemistry ✓ 17. chemical-kinetics ✓ 18. the-d-and-f-block-elements ✓ 19. coordination-compounds ✓ 20. haloalkanes-and-haloarenes ✓ 21. alcohols-phenols-and-ethers ✓ 22. aldehydes-ketones-and-carboxylic-acids ✓ 23. amines ✓ 24. biomolecules ✓
／Biology 25. sexual-reproduction-in-flowering-plants ✓ 26. human-reproduction ✓ 27. reproductive-health ✓ 28. principles-of-inheritance-and-variation ✓ 29. molecular-basis-of-inheritance ✓ 30. evolution ✓ 31. human-health-and-disease ✓ 32. microbes-in-human-welfare ✓ 33. biotechnology-principles-and-processes ✓ 34. biotechnology-and-its-applications ✓ 35. organisms-and-populations ✓ 36. ecosystem ✓ 37. biodiversity-and-conservation ✓
OD のグループ名は答えが二通りに読めないようにする（「a hormone of the menstrual cycle」と「a hormone made by the placenta」は両方に oestrogen が入るので不可。作る場所で分ける）。class-12 の biomolecules（化学）は slug が Class 11 生物と同じなので living-things に入る
トピック：haloalkanes・alcohols-phenols・aldehydes-ketones・^amines$・coordination・d-and-f-block・electrochemistry・^nuclei$・semiconductor→matter、alternating-current・electrostatic-potential→energy、electric-charges→forces-and-motion、ray-optics→waves-and-light、biotechnology・human-health・microbes-in-human・reproductive-health→living-things
IN / Science は Class 3〜12 まで完了（Class 1–2 は NCERT に EVS がない）。次は他の国の理科

SG / Science（MOE Primary Science Syllabus 2023。Primary 3〜6）— country `sg`、subject `science`、grade `primary-N`、A4。生成スクリプトは `gen_sg_science_pN_*`（seed は 63000 + 100 × N + sort）、共通部品は `tools/sg_sci.py`
（sci_common・uk_sci の上に SG の名前（sg_sec）、make_sg(level, slug, sort, theme, topic, …)：standard_code「Primary 6: Energy forms and uses (Photosynthesis)」、domain はテーマ（Diversity／Cycles／Systems／Interactions／Energy）、standard_url は MOE の syllabus ページ。
LEAKS（米国式の綴り、Year N・GCSE・£・badger など英国だけの語）と英国の名前が残ると止まる。UK の問題関数は adopt_uk(モジュール, U) と sgm(maker) で SG の名前にして使える）。
イギリス式の綴り。場面はシンガポール（Hydrilla、balsam、pandan、hibiscus、rain tree、hawker、MRT）。名前だけ違う問題を作らない（once のキーに名前・植物名を入れない）。PSLE 形式の実験（表・変数・公平な実験）を最後のセットに
P3: 1. living-and-non-living-things ✓ 2. classifying-living-things ✓ 3. diversity-of-materials ✓ 4. life-cycles-of-animals ✓ 5. life-cycles-of-plants ✓ 6. magnets ✓
P4: 1. plant-parts-and-functions ✓ 2. digestive-system ✓ 3. matter ✓ 4. light-and-shadows ✓ 5. heat-and-temperature ✓ 6. heat-conductors-and-insulators ✓
P5: 1. reproduction-in-plants ✓ 2. reproduction-in-humans ✓ 3. water-and-changes-of-state ✓ 4. the-water-cycle ✓ 5. cells ✓ 6. plant-transport-system ✓ 7. respiratory-and-circulatory-systems ✓ 8. electrical-circuits ✓ 9. conductors-and-circuit-diagrams ✓
P3〜P5 の生成スクリプトは UK の問題関数を `use(U, "gen_uk_science_…", rep=[(古い, 新しい)], drop=[語])` で使う（S.g_x は SG の名前・イギリス式、S.B1 は手書きの問題（bank）のリスト。drop で SG のシラバスにない語（vacuole・mitochondria・particle・voltage など）を含む問題を落とす）。sgm は SG_REP で英国の物（jumper・oak tree・woodland・robin など）を直し、a/an を直す。数の問題を作る関数が多いときは `upto(f, n)` で単元全体の数を制限する。回路図は uk_sci_pics.circuit・parallel、温度計の図は gen_sg_science_p4_heat_and_temperature.thermo。トピック：light-and-shadows は earth-and-space の out
P6: 1. photosynthesis ✓ 2. energy-forms-and-conversion ✓ 3. forces-and-their-effects ✓ 4. frictional-force ✓ 5. gravitational-and-elastic-spring-force ✓ 6. food-chains-and-food-webs ✓ 7. habitats-populations-and-communities ✓ 8. adaptations ✓ 9. mans-impact-on-the-environment ✓
P6 の食物網は `tools/sg_webs.py`（mangrove swamp・school garden・pond・coral reef。add() で実行時だけ sci_foodweb に足す。sci_foodweb.WEBS を US の単元が使うので sci_foodweb.py は書き換えない）。ばねばかりの図は gen_sg_science_p6_forces_and_their_effects の balance_svg と g_read（目盛り 10 N／50 N に合わせて物を選ぶ）。
upto(f, n) は重複で捨てられた問題も数えるので、他国の問題関数を upto で使うときはセットの数に余裕をもたせる。トピック：^adaptations$→living-things、mans-impact→living-things と earths-systems
SG / Science / Lower Secondary Science（MOE 2021 G2/G3 Lower Secondary Science Syllabus。Sec 1–2 の 2 年分を学校の一般的な配分で分ける）— grade `secondary-1`（sort 7）・`secondary-2`（sort 8）。生成スクリプトは `gen_sg_science_s1_*`・`s2_*`（seed は 64000 + 100 × 学年 + sort）、共通部品は `tools/sg_lss.py`
（make_lss(level, slug, sort, theme, topic, …)：standard_code「Secondary 2: Electrical Systems」、domain は The Scientific Endeavour／Diversity／Models／Interactions／Systems、standard_url は MOE の LSS シラバス PDF。luse(U, モジュール) は sg_sci.use に SEC_REP（pupils→students、oesophagus→gullet (oesophagus)）と SEC_DROP（W = mg の g、V = IR、moments、ions、音速など LSS にない内容）を足したもの。
sgnum() が数を SG 式に直す（4 桁はそのまま、5 桁以上はノーブレークスペース）。seo(level, 名前) で seo_title。PSLE・pupil は使わない（make_lss が止める））。
LSS にない内容：W = mg の計算、V = IR、モーメントの式、イオン、音（Topic 9 は力とエネルギーだけ）。UK KS3・SG P5/P6 の問題関数を再利用（P5・P6 のモジュールは import して U・R・P を入れ替える。P5 の語は sec() で xylem・phloem・stomata に）。
sg_sci.sgm の a/an の修正は「0.5 A and」を「An」にしないように直した。gen_uk_science_y7_cells の「They where」を直した
Sec 1: 1. the-scientific-endeavour ✓ 2. physical-properties-of-matter ✓ 3. elements-compounds-and-mixtures ✓ 4. separation-techniques ✓ 5. ray-model-of-light ✓ 6. cells ✓ 7. particulate-nature-of-matter ✓ 8. atoms-and-molecules ✓
Sec 2: 1. forces-and-pressure ✓ 2. energy-and-work-done ✓ 3. heat-transfer-and-its-effects ✓ 4. chemical-changes ✓ 5. acids-and-alkalis ✓ 6. interactions-within-ecosystems ✓ 7. electrical-systems ✓ 8. human-digestive-system ✓ 9. transport-systems-in-living-things ✓ 10. human-sexual-reproductive-system ✓
core.php：grade_standard() で sg の science は secondary なら「MOE Lower Secondary Science Syllabus (2021)」。トピック：scientific-endeavour→working-scientifically、reproductive-system→living-things
SG / Science / Upper Secondary（Singapore-Cambridge O-Level Physics 6091・Chemistry 6092・Biology 6093、Sec 3–4。1 つの学年ページに 3 科目が並ぶ（domain が Physics／Chemistry／Biology））— grade `secondary-3`（sort 9）・`secondary-4`（sort 10）。生成スクリプトは `gen_sg_science_s3_*`・`s4_*`、seed は seed_of(学年, 科目, sort) = 65000 + 100 × 学年 + 20 × 科目の番号 + sort。
共通部品は `tools/sg_ol.py`：OL(seed) → (U, R, P, src)。src(モジュール, 関数名, rep=, drop=) で UK・US・SG の問題関数を SG の名前・イギリス式にして使う（読み込んだ gen_・al_ モジュールの U・R・P をこの単元に向ける。OL_DROP で UK・US・Year・A level・£・feet・miles を落とす）。
make_ol(学年, 科目, slug, sort, topic, 原文の要約, title, short, meta, kb, ks, think, ex, mist, faq, sets)：standard_code「O-Level Physics (6091): Kinematics」、seo「Secondary 3 Physics: Kinematics Worksheets (O-Level 6091 with Answers)」。数は sgnum（5 桁以上はノーブレークスペース）、a/an は _AN2（1 文字のラベル A・B の前は直さない）。英国の名前・PSLE・GCSE・Year N・学生の意味の pupil（目の pupil はよい）・Physics の 9.8 が残ると止まる。
部品：nq（3 有効数字、末尾の 0 を消す）・ex（問題のデータは丸めずに書く）・rows(R, 表, 順, 逆)・pool(R, 手書きの行)・graph（折れ線、data-pf='lg'）・keep。O-Level の g は 10 N/kg。答えは 3 有効数字（角度は小数第 1 位）
sg_sci.sgm の a/an の直しは and・is・in・or・of・at・as・are・if の前の A を An にしない（A and B など）。遺伝子型の選択肢は大文字小文字だけ違うと重複扱い（item が小文字で比べる）なので「Tt (heterozygous)」の形にする
Sec 3 — Physics: 1. physical-quantities-units-and-measurement ✓ 2. kinematics ✓ 3. dynamics ✓ 4. turning-effect-of-forces ✓ 5. pressure ✓ 6. energy ✓ 7. kinetic-particle-model-of-matter ✓ 8. thermal-processes ✓ 9. thermal-properties-of-matter ✓ 10. general-wave-properties ✓ 11. electromagnetic-spectrum ✓ 12. light ✓
／Chemistry: 13. experimental-chemistry ✓ 14. particulate-nature-of-matter ✓ 15. chemical-bonding-and-structure ✓ 16. chemical-calculations ✓ 17. acid-base-chemistry ✓ 18. qualitative-analysis ✓
／Biology: 19. cell-structure-and-organisation ✓ 20. movement-of-substances ✓ 21. biological-molecules ✓ 22. nutrition-in-humans ✓ 23. nutrition-and-transport-in-flowering-plants ✓ 24. transport-in-humans ✓ 25. respiration-in-humans ✓
Sec 4 — Physics: 1. static-electricity ✓ 2. current-of-electricity ✓ 3. dc-circuits ✓ 4. practical-electricity ✓ 5. magnetism ✓ 6. electromagnetism ✓ 7. electromagnetic-induction ✓ 8. radioactivity ✓
／Chemistry: 9. redox-chemistry ✓ 10. patterns-in-the-periodic-table ✓ 11. chemical-energetics ✓ 12. rate-of-reactions ✓ 13. organic-chemistry ✓ 14. maintaining-air-quality ✓
／Biology: 15. excretion-in-humans ✓ 16. homeostasis-coordination-and-response ✓ 17. infectious-diseases ✓ 18. molecular-genetics ✓ 19. reproduction ✓ 20. inheritance ✓ 21. organisms-and-their-environment ✓
新しい 6091 にない内容（ノギス・マイクロメーターの読み、気体の法則、凹レンズ、CRO、温度の単元）は出さない。Sound は General Wave Properties に入れ、Radioactivity を足した
トピック：^kinematics$・^dynamics$・turning-effect→forces-and-motion、electromagnetic-spectrum→waves-and-light、physical-quantities→working-scientifically、^radioactivity$・chemical-calculations・qualitative-analysis など→matter、air-quality→earths-systems、movement-of-substances・transport-in-humans・excretion-in-humans・infectious-diseases→living-things
SG / Science は Primary 3〜Secondary 4（O-Level Physics・Chemistry・Biology）まで完了。次は他の国の理科

AU / Science（Australian Curriculum v9.0 Science。Foundation〜Year 10）— country `au`、subject `science`、grade `foundation`・`year-N`、A4。生成スクリプトは `gen_au_science_f_*`・`gen_au_science_yN_*`（seed は seed_of(学年, sort) = 66000 + 100 × 学年 + sort）。
standard_code は v9 のコード（AC9S5U01、inquiry は「AC9S8I01, …」）、domain は strand（Biological sciences／Chemical sciences／Earth and space sciences／Physical sciences／Science inquiry）、standard_url は v9 の Science ページ。core.php の subject_standard() に 'au/science'。
共通部品は `tools/au_sci.py`：AU(seed) → (U, R, P, src)。src(他国の生成スクリプト, "g_x", rep=, drop=) で UK・US・SG の問題関数を AU の名前・オーストラリア英語にして使う（aum：ukm → AU の名前 → AU_REP（esky・footpath・icy pole・slater・column graph・jumper・gum tree・lift・windscreen・gumboot・bicarb soda・neuron・tonnes・jewellery・stabilise・autumn・cupboard など）→ a/an。名前と数字を除いた文＋正解で単元の中の重複を落とす）。
src.B(モジュール, "B1") はバンク全体を 1 つの maker にする（U.sets の中にリストを書くと黙って無視されるため）。src.mod(名前) は他の生成スクリプト（AU の Year 6〜9 の working scientifically など）を R・U・P をそろえて import する。limit(f, n) は単元全体の上限、keep(f, pred) で絞る。
make_au(year, slug, sort, code, strand, std_text, title, short, meta, key_big, key_sub, think, ex, mist, faq, sets, allow=, pic=)：LEAKS（米国・英国・シンガポールの語、北半球の季節 SEASON_RE、£・$ 以外の通貨など）が残ると止まる（意図した語は allow=）。Foundation〜Year 2 は pic=（K.row の絵）で kid_lesson、think は (一文, [要点3つ])、title ≤ 40・key_big ≤ 40・key_sub ≤ 90。
大きな数は "{:,}".format(n) で書く（sgnum が 5 桁以上をノーブレークスペース区切りにする。先に空白で区切ると壊れる）。食物網は `tools/au_webs.py`（bush・billabong・reef・outback。au_webs.add() のあと SG Primary 6 の食物網の問題関数で WEBS = au_webs.NAMES）。
他国の問題関数のプールは scratchpad の inv.py で数えてから配分を書く（足りないと U.sets が「not enough questions」で止まる。どのセットかは dbg.py）。AU_REP の動物の置き換え（badger→wombat、hedgehog→echidna、squirrel→possum）で食べ物や絵が合わなくなる問題は drop で落とす。季節は南半球（12〜2 月が夏）、北部は wet/dry season。g = 9.8 N/kg（UK の 10 N/kg の問題は Year 8 の PE だけ）
Foundation: 1. features-of-plants-and-animals ✓ 2. grouping-living-things ✓ 3. how-objects-move ✓ 4. materials-and-their-properties ✓
Year 1: 1. needs-of-living-things ✓ 2. habitats ✓ 3. daily-and-seasonal-changes ✓ 4. pushes-and-pulls ✓
Year 2: 1. earth-and-the-sky ✓ 2. sound ✓ 3. changing-the-shape-of-materials ✓ 4. breaking-and-building-with-materials ✓
Year 3: 1. living-and-non-living-things ✓ 2. life-cycles ✓ 3. soils-rocks-and-minerals ✓ 4. heat-sources-and-heat-transfer ✓ 5. solids-liquids-and-changes-of-state ✓ 6. working-scientifically ✓
Year 4: 1. producers-consumers-and-decomposers ✓ 2. food-chains-and-food-webs ✓ 3. the-water-cycle ✓ 4. friction-and-contact-forces ✓ 5. gravity-and-magnetism ✓ 6. natural-and-made-materials ✓ 7. working-scientifically ✓
Year 5: 1. structural-adaptations ✓ 2. behavioural-adaptations ✓ 3. weathering-erosion-and-deposition ✓ 4. slow-and-rapid-changes-to-earths-surface ✓ 5. light-sources-and-how-light-travels ✓ 6. shadows-reflection-and-refraction ✓ 7. solids-liquids-and-gases ✓ 8. working-scientifically ✓
Year 6: 1. physical-conditions-of-habitats ✓ 2. the-solar-system ✓ 3. day-night-and-seasons ✓ 4. electric-circuits ✓ 5. conductors-insulators-and-energy ✓ 6. reversible-and-irreversible-changes ✓ 7. working-scientifically ✓
Year 7: 1. classification-and-dichotomous-keys ✓ 2. food-webs-and-ecosystems ✓ 3. earth-sun-and-moon ✓ 4. balanced-and-unbalanced-forces ✓ 5. particle-theory ✓ 6. mixtures-and-separation ✓ 7. working-scientifically ✓
Year 8: 1. cells ✓ 2. body-systems ✓ 3. plate-tectonics ✓ 4. rock-cycle ✓ 5. energy-transfers-and-transformations ✓ 6. elements-compounds-and-mixtures ✓ 7. physical-and-chemical-change ✓ 8. working-scientifically ✓
Year 9: 1. nervous-and-endocrine-systems ✓ 2. reproduction ✓ 3. the-carbon-cycle ✓ 4. waves-sound-and-light ✓ 5. conservation-of-energy-and-efficiency ✓ 6. atomic-structure-and-radioactivity ✓ 7. chemical-reactions-and-equations ✓ 8. working-scientifically ✓
Year 10: 1. genetics-and-inheritance ✓ 2. evolution-and-natural-selection ✓ 3. the-big-bang-and-the-universe ✓ 4. global-systems-and-climate-change ✓ 5. newtons-laws-of-motion ✓ 6. the-periodic-table ✓ 7. reaction-types-and-rates ✓ 8. working-scientifically ✓
トピック：nervous-and-endocrine・adaptation→living-things、^the-carbon-cycle$・seasonal-changes→earths-systems（out に earth-sun・earth-and-the-sky）、objects-move→forces-and-motion、energy の out に waves-sound-and-light
AU / Science / Year 11–12（Australian Curriculum: Senior Secondary Biology・Chemistry・Physics・Earth and Environmental Science。Year 11 は Unit 1–2、Year 12 は Unit 3–4。1 つの学年ページに 4 科目が並ぶ（domain が科目名））— 州の科目（QCE・WACE・HSC・VCE）とは別に、全国共通の ACARA の senior 版に合わせた。
standard_code は「Physics Unit 2: Waves」（科目＋Unit 番号＋sub-unit）、standard_text の末尾に「(Senior Secondary Physics, Unit 2: Linear motion and waves)」、standard_url は australiancurriculum.edu.au/senior-secondary-curriculum/science/{科目}、seo_title は「Year 12 Physics: Special Relativity Worksheets (Australian Curriculum)」。
生成スクリプトは `gen_au_science_y11_*`・`y12_*`（build を呼ぶだけ）、単元は `tools/au_sr11b.py`・`au_sr11c.py`・`au_sr11p.py`・`au_sr11e.py`（Year 12 は au_sr12*）の UNITS()、まとめは `au_sr11.py`・`au_sr12.py`。seed は au_sci.seed_of(学年, sort)。sort は学年の中で Biology → Chemistry → Physics → EES の通し番号。
共通部品は `tools/au_sr.py`：SR(subject, unit, sort, slug, topic, std, title, short, meta, kb, ks, think, ex, mist, faq, sets, allow=)、sets は lambda X: [...]。
X.ch(モジュール, slug, セット番号, 学年, only=, rep=, drop=) で UK A level（al_bio・al_chem・al_phys、学年 12・13）と IN Class 11–12（in_s11b〜in_s12p）の単元のセットをそのまま 1 つの maker にする（IN の odd-one-out「Which of these is …」は落とす）。X.al(al_* の関数, 種類…)、X.gen(gen_ モジュール, "g_x")、X.pool(行)、X.w(自前の maker)、X.f(factory(R))。
すべて au_sci.aum を通る（AU の名前・綴り・単位、重複は単元で 1 回）。GEN_REP で nonrenewable・hurricane・wildfire を直し、mg/dL・kcal・NCERT・A level などの問題は落とす。Biology と Chemistry だけ cm³→mL、dm⁻³→L⁻¹（mol/L）。g = 9.8。数のカンマは外して sgnum（5 桁以上はノーブレークスペース）。文中の " は curly quotes に。ore grade・Golden Mile のように LEAKS の語を使う単元は allow=("grade", "mile")。
自前の数値問題：相対論（γ・時間の遅れ・ローレンツ収縮・ミューオン・E = mc²・相対論的運動量）、Wien の法則、F = BIL・トルク、鉱石の品位と埋蔵量の年数、地震（マグニチュード・S–P 時間・津波の速さ √(gd)）。
Year 11: Biology 1. biodiversity-and-classification ✓ 2. ecosystem-dynamics ✓ 3. cells-and-membranes ✓ 4. enzymes-photosynthesis-and-respiration ✓ 5. multicellular-organisms ✓／Chemistry 6. atomic-structure-and-the-periodic-table ✓ 7. bonding-and-properties-of-materials ✓ 8. moles-and-chemical-reactions ✓ 9. intermolecular-forces-and-gases ✓ 10. aqueous-solutions-and-acidity ✓ 11. rates-of-reaction ✓
／Physics 12. heating-processes ✓ 13. ionising-radiation-and-nuclear-reactions ✓ 14. electrical-circuits ✓ 15. linear-motion-and-force ✓ 16. waves ✓／EES 17. earth-systems-and-the-geosphere ✓ 18. atmosphere-hydrosphere-and-biosphere ✓ 19. energy-for-earth-processes ✓ 20. atmospheric-and-ocean-circulation ✓ 21. biogeochemical-cycles ✓
Year 12: Biology 1. dna-genes-and-protein-synthesis ✓ 2. cell-division-and-inheritance ✓ 3. mutations-and-biotechnology ✓ 4. evolution-and-population-genetics ✓ 5. homeostasis ✓ 6. infectious-disease-and-immunity ✓／Chemistry 7. chemical-equilibrium ✓ 8. acids-bases-and-ph ✓ 9. oxidation-and-reduction ✓ 10. electrochemical-cells ✓ 11. organic-chemistry ✓ 12. chemical-synthesis-and-analysis ✓
／Physics 13. projectile-and-circular-motion ✓ 14. gravitational-fields-and-orbits ✓ 15. electromagnetism ✓ 16. special-relativity ✓ 17. quantum-theory ✓ 18. the-standard-model ✓／EES 19. mineral-and-energy-resources ✓ 20. water-soil-and-renewable-resources ✓ 21. managing-environmental-impacts ✓ 22. geological-hazards ✓ 23. climate-change-and-weather-hazards ✓
core.php の grade_standard() で Year 11–12 の基準名を「Australian Curriculum: Senior Secondary …」に、unit.php で educationalLevel に Senior secondary。トピックは新しい slug を ^…$ で足した（他の国の割り当ては変えていない）
AU / Science は Foundation〜Year 12 まで完了。次は他の国の理科

CA-ON / Science（The Ontario Curriculum, Grades 1–8: Science and Technology, 2022）— country `ca-on`、subject `science`、grade `grade-N`、Letter。各学年 4 strand（B Life Systems／C Matter and Energy／D Structures and Mechanisms／E Earth and Space Systems。A STEM Skills は単元の中で）。
standard_code は「Grade 4: B2.4, B2.5」、domain は strand 名、standard_text の末尾に「(summary of the Ontario Science and Technology curriculum, 2022, Strand B: Life Systems – Habitats and Communities)」、standard_url は dcp.edu.gov.on.ca の grade-N/strands。seo_title は「Grade 4 Science: Light Worksheets (Ontario Curriculum)」。
単元の定義は `tools/caon_sci1.py`〜`caon_sci8.py` の UNITS()（CU(strand, sort, slug, code, std, title, short, meta, kb, ks, think, ex, mist, faq, sets, pic=)、sets は lambda X）、gen_caon_science_gN_* は caon_sci.build を呼ぶだけ。seed は 67000 + 100 × 学年 + sort。
共通部品は `tools/caon_sci.py`：X.gen(他国の生成スクリプト, "g_x", rep=, drop=, n=)・X.B(バンク)・X.pool(行)・X.rows(表, fwd, back, extra=)・X.f(factory)（自前の数値問題。raw なので数だけ違う問題も別に数える）。
すべて cam() を通る：uk_sci.ukm でイギリス式にしてから CA_REP でカナダ英語（colour・centre・metre・litre・grey・fibre はそのまま、-ize、aluminum、tire、truck、gasoline、flashlight、Mom、candy、cookie、garbage、sidewalk、ladybug、sow bug、spring scale、bar graph、esophagus、soccer ball、thumbtack、mL、a.m.）とカナダの名前に。LEAKS（米国式の綴り、英国・豪州の語と動物、Year N、£・pence、inch・mile・°F、UK・U.S.）と南半球の季節（SEASON_RE）が残る問題は落とす。sound level meter などの計器は meter でよい。名前と数字を除いた問題文＋正解で単元の中の重複を落とす。
Grade 1–2 はページの上を軽く（pic に sci_kids.row か自前の SVG、think は (一文, [要点3つ])、title ≤ 40・key_big ≤ 40・key_sub ≤ 90）。Grade 5 の FORCE_ROWS（構造と力）は Grade 7 form-and-function でも使う。
プールの数は scratchpad の probe.py（モジュール:関数）と cainv.py（単元ごと）で数え、足りないセットは dbg.py で見つける
CA-ON / Science / Grade 1: 1. living-and-non-living-things ✓ 2. needs-of-living-things ✓ 3. the-body-and-senses ✓ 4. energy-in-our-lives ✓ 5. objects-and-materials ✓ 6. everyday-structures ✓ 7. day-night-and-weather ✓ 8. the-four-seasons ✓
CA-ON / Science / Grade 2: 1. animal-life-cycles ✓ 2. animal-features-and-groups ✓ 3. animals-and-people ✓ 4. solids-and-liquids ✓ 5. heating-and-cooling ✓ 6. simple-machines ✓ 7. pushes-pulls-and-movement ✓ 8. air-and-water-in-the-environment ✓ 9. caring-for-air-and-water ✓
CA-ON / Science / Grade 3: 1. plant-parts-and-needs ✓ 2. plant-life-cycles-and-seeds ✓ 3. plants-and-people ✓ 4. forces-and-motion ✓ 5. magnets-and-static-electricity ✓ 6. strong-and-stable-structures ✓ 7. soils ✓ 8. soils-and-the-environment ✓
CA-ON / Science / Grade 4: 1. habitats-and-communities ✓ 2. food-chains-and-food-webs ✓ 3. adaptations-and-human-impact ✓ 4. light ✓ 5. sound ✓ 6. pulleys-and-gears ✓ 7. rocks-and-minerals ✓ 8. weathering-and-erosion ✓
CA-ON / Science / Grade 5: 1. respiratory-and-circulatory-systems ✓ 2. digestive-and-other-organ-systems ✓ 3. healthy-body-systems ✓ 4. properties-of-matter ✓ 5. physical-and-chemical-changes ✓ 6. forces-acting-on-structures ✓ 7. energy-and-resources ✓
CA-ON / Science / Grade 6: 1. classifying-living-things ✓ 2. protecting-biodiversity ✓ 3. static-electricity ✓ 4. electric-circuits ✓ 5. forces-of-flight ✓ 6. flight-in-nature-and-technology ✓ 7. the-solar-system ✓ 8. earth-moon-and-sun ✓ 9. space-exploration ✓
CA-ON / Science / Grade 7: 1. interactions-in-ecosystems ✓ 2. human-impact-and-sustainability ✓ 3. pure-substances-and-mixtures ✓ 4. solutions-and-separating-mixtures ✓ 5. form-and-function ✓ 6. heat-and-temperature ✓ 7. heat-in-the-environment ✓
CA-ON / Science / Grade 8: 1. cells-and-cell-theory ✓ 2. cell-processes-and-organization ✓ 3. fluids-density-and-buoyancy ✓ 4. fluid-pressure-and-technology ✓ 5. systems-and-mechanical-advantage ✓ 6. water-on-earth-and-the-water-cycle ✓ 7. water-quality-and-conservation ✓
トピック：structures の単元（everyday・strong-and-stable・forces-acting-on・form-and-function）→engineering-design（living の out）、flight は energy・waves-and-light の out で forces-and-motion、fluids→matter、simple-machines・systems-and-mechanical-advantage→forces-and-motion、space-exploration→earth-and-space、soils-and-the-environment→earths-systems
CA-ON / Science / Grade 9–12（高校。Grade 9 は SNC1W（2022）、Grade 10 は SNC2D Academic（Grades 9 and 10: Science, 2008）、Grade 11–12 は大学進学コース SBI3U・SCH3U・SPH3U・SBI4U・SCH4U・SPH4U（Grades 11 and 12: Science, 2008）。1 つの学年ページに 3 科目が並ぶ（domain が「Biology (SBI3U)」）。Grade 9–10 は strand ごとに 2 単元、Grade 11–12 は strand ごとに 1 単元）— standard_code は「SBI3U: D3.1, D3.2」、standard_url は SNC1W の strands ページ／science910_2008.pdf／2009science11_12.pdf、seo_title は「Grade 11 Biology (SBI3U): Evolution Worksheets (Ontario)」。core.php の grade_standard() で Grade 9–12 の基準名を切り替え。
単元は `tools/caon_hs9.py`〜`caon_hs12.py` の UNITS()（HU(course, strand, sort, slug, code, std, …, sets)）、gen_caon_science_g9_*〜g12_* は caon_hs.build を呼ぶだけ（seed は caon_sci.seed_of）。共通部品は `tools/caon_hs.py`：caon_sci.X に X.ch(UK A level・IN Class 11–12 の単元, slug, セット番号, year)・X.al を足したもの。HS_REP で -ise・-yse を -ize・-yze に、anticlockwise→counterclockwise、earthed→grounded、9.81→9.8、mol dm⁻³→mol/L（生物・化学は cm³→mL）。HS_DROP で RTP・24 dm³・g = 10 N/kg・インドの鏡とレンズの符号規約（1/v、u = −）・シンガポールの地名を落とす。
鏡とレンズはオンタリオの式（1/f = 1/d₀ + 1/dᵢ、実像が正、M = −dᵢ/d₀）の自前の問題 caon_hs10.optics。気体の体積は STP 22.4 L/mol・SATP 24.8 L/mol（caon_hs11.molar_volume）。宇宙開発（Canadarm・RADARSAT）・気候変動の適応と緩和・酸性雨（カナディアン・シールド、Sudbury）・目は手書きの問題
Grade 9 (SNC1W): 1. ecosystems-and-sustainability ✓ 2. climate-change-and-ecosystems ✓ 3. atoms-and-the-periodic-table ✓ 4. elements-and-compounds ✓ 5. static-and-current-electricity ✓ 6. circuits-ohms-law-and-energy ✓ 7. the-sun-and-the-solar-system ✓ 8. the-universe-and-space-exploration ✓
Grade 10 (SNC2D): 1. cells-and-cell-division ✓ 2. tissues-organs-and-systems ✓ 3. chemical-reactions-and-equations ✓ 4. acids-and-bases ✓ 5. climate-change ✓ 6. climate-change-impacts-and-solutions ✓ 7. light-and-reflection ✓ 8. refraction-and-lenses ✓
Grade 11: SBI3U 1. diversity-of-living-things ✓ 2. evolution ✓ 3. genetic-processes ✓ 4. animals-structure-and-function ✓ 5. plants-anatomy-growth-and-function ✓／SCH3U 6. matter-chemical-trends-and-chemical-bonding ✓ 7. chemical-reactions ✓ 8. quantities-in-chemical-reactions ✓ 9. solutions-and-solubility ✓ 10. gases-and-atmospheric-chemistry ✓／SPH3U 11. kinematics ✓ 12. forces ✓ 13. energy-and-society ✓ 14. waves-and-sound ✓ 15. electricity-and-magnetism ✓
Grade 12: SBI4U 1. biochemistry ✓ 2. metabolic-processes ✓ 3. molecular-genetics ✓ 4. homeostasis ✓ 5. population-dynamics ✓／SCH4U 6. organic-chemistry ✓ 7. structure-and-properties-of-matter ✓ 8. energy-changes-and-rates-of-reaction ✓ 9. chemical-systems-and-equilibrium ✓ 10. electrochemistry ✓／SPH4U 11. dynamics ✓ 12. energy-and-momentum ✓ 13. gravitational-electric-and-magnetic-fields ✓ 14. the-wave-nature-of-light ✓ 15. revolutions-in-modern-physics ✓
トピック：新しい slug を ^…$ で足した（elements-and-compounds・gases-and-atmospheric-chemistry→matter、tissues-organs-and-systems・biochemistry・metabolic-processes→living-things、refraction-and-lenses・revolutions-in-modern-physics→waves-and-light、light の 2 単元は energy の out）
CA-ON / Science は Grade 1〜12 まで完了。次は BC の理科（K〜Grade 10）か、他の国の理科。Grade 11–12 の college・workplace コース（SBI3C・SCH4C など）・SES4U・SNC2P は必要なら後で

CA-BC / Science（BC's Curriculum: Science K–10 と Grade 11–12 の科目）— country `ca-bc`、subject `science`、grade `kindergarten`・`grade-N`、Letter。K–10 は Big Idea ごとに 1〜2 単元、domain は Biology／Chemistry／Physics／Earth and Space Science。Grade 11 のページに Chemistry 11・Life Sciences 11・Physics 11・Earth Sciences 11、Grade 12 のページに Anatomy and Physiology 12・Chemistry 12・Physics 12・Geology 12（domain が科目名）。
standard_code は「Grade 4: Biology」（科目は科目名）、standard_url は curriculum.gov.bc.ca/curriculum/science/{K|N}/core と /11/chemistry など。seo_title は「Grade 4 Science: Biomes Worksheets (BC Curriculum)」「Physics 12: Special Relativity Worksheets (BC Curriculum)」。core.php の subject_standard()・grade_standard() に ca-bc。
単元は `tools/cabc_s0.py`（K–2）・`cabc_s3.py`（3–5）・`cabc_s6.py`（6–8）・`cabc_s9.py`（9–10）・`cabc_s11.py`（11–12）の UNITS(grade)、gen_cabc_science_{k|gN}_* は cabc_sci.build を呼ぶだけ。seed は 69000 + 100 × 学年 + sort（K = 0）。
共通部品は `tools/cabc_sci.py`：BU(area, sort, slug, std, title, short, meta, kb, ks, think, ex, mist, faq, sets, pic=, allow=)、sets は lambda X: S(X, [(セット名, "モジュール:slug:セット番号") または (セット名, [(部品, 数)])])。
"caon_sci1〜8・caon_hs9〜12・au_sr11*・au_sr12*:slug:N" はその単元のセットを BC の X で作り直して使う（X.o）、"al_*・in_s*:slug:N" は X.ch。GM(X, "us_science_g8_x", "g_a", "B1", n=20) は他国の生成スクリプトの問題関数を分けて使う。
オンタリオの地名・制度（Toronto・Great Lakes・EQAO・HST・SNC1W・13 % など、BC_DROP）を含む問題は落とす。Ontario の生成スクリプトの UK の語が「Ontario」に置き換わることがあるので GM も _clean で落とす
Kindergarten: features-of-plants-and-animals ✓ familiar-materials ✓ pushes-pulls-and-motion ✓ weather-and-seasons ✓
Grade 1: living-things-and-their-features ✓ materials-and-their-properties ✓ light-and-sound ✓ patterns-in-the-sky-and-land ✓
Grade 2: life-cycles ✓ changing-materials ✓ forces-and-magnets ✓ water-and-the-water-cycle ✓
Grade 3: biodiversity-and-ecosystems ✓ food-chains-and-food-webs ✓ matter-and-particles ✓ thermal-energy ✓ landforms-and-erosion ✓
Grade 4: sensing-and-responding ✓ biomes ✓ phases-of-matter ✓ energy-and-energy-transformations ✓ earth-moon-and-sun ✓
Grade 5: body-systems ✓ solutions-and-solubility ✓ simple-machines-and-power ✓ the-rock-cycle-and-earth-resources ✓
Grade 6: nervous-and-endocrine-systems ✓ excretory-and-reproductive-systems ✓ mixtures-and-separation ✓ newtons-laws-and-gravity ✓ the-solar-system-and-galaxy ✓ space-exploration-and-extreme-environments ✓
Grade 7: evolution-and-natural-selection ✓ elements-and-compounds ✓ electromagnetism-and-electricity ✓ fossils-and-geologic-time ✓ climate-change ✓
Grade 8: cells-and-cell-theory ✓ micro-organisms-and-immunity ✓ kinetic-molecular-and-atomic-theory ✓ light-and-electromagnetic-radiation ✓ plate-tectonics ✓
Grade 9: asexual-and-sexual-reproduction ✓ atoms-and-the-periodic-table ✓ ionic-and-covalent-compounds ✓ electric-circuits-and-ohms-law ✓ matter-cycles-and-earths-spheres ✓ sustainability-and-human-impact ✓
Grade 10: dna-and-inheritance ✓ mutations-and-selection ✓ chemical-reactions ✓ acids-and-bases ✓ nuclear-energy-and-radiation ✓ energy-transformations ✓ the-big-bang-and-the-universe ✓
Grade 11: Chemistry 11（atomic-theory-and-electron-configuration・chemical-bonding-and-molecular-shape・the-mole-and-stoichiometry・solutions-and-concentration・reactions-and-energy-changes・organic-chemistry）✓／Life Sciences 11（classification-of-living-things・cells-and-viruses・evolution・energy-transformations-in-living-things・reproduction-and-life-cycles）✓／Physics 11（kinematics・projectile-motion・forces-and-newtons-laws・energy-work-and-power・dc-circuits・waves-and-sound）✓／Earth Sciences 11（earth-materials-and-the-rock-cycle・plate-tectonics・the-atmosphere-and-weather・energy-budget-and-climate-change・water-and-the-oceans・the-solar-system-and-stars）✓
Grade 12: Anatomy and Physiology 12（biological-molecules-and-enzymes・dna-and-protein-synthesis・genomics-and-biotechnology・homeostasis-and-the-nervous-and-endocrine-systems・digestive-respiratory-and-circulatory-systems・health-disease-and-immunity）✓／Chemistry 12（reaction-kinetics・chemical-equilibrium・solubility-equilibrium・acids-bases-and-ph・oxidation-and-reduction・electrochemical-cells）✓／Physics 12（special-relativity・static-equilibrium-and-torque・circular-motion・gravitation-and-orbits・electric-forces-and-fields・magnetic-forces-and-induction・momentum-and-impulse）✓／Geology 12（minerals-and-rocks・geologic-time-and-dating・earthquakes-and-seismic-waves・plate-tectonics-and-volcanoes・surface-processes）✓
トピック：新しい slug を ^…$ で足した（biomes・sensing-and-responding・health-disease-and-immunity→living-things、simple-machines-and-power・static-equilibrium-and-torque→forces-and-motion、surface-processes→earths-systems、ionic-and-covalent-compounds→matter、space-exploration-and-extreme-environments→earth-and-space。earthquakes-and-seismic-waves は energy・waves の out）
CA-BC / Science は Kindergarten〜Grade 12 まで完了

ZA / Science（CAPS。Grades 4–6 は Natural Sciences and Technology（Intermediate Phase）、7–9 は Natural Sciences（Senior Phase）、10–12 は Physical Sciences と Life Sciences（FET。1 つの学年ページに domain「Physical Sciences: Chemistry」「Physical Sciences: Physics」「Life Sciences」が並ぶ））— country `za`、subject `science`、grade `grade-N`、A4。
standard_code は「Grade 10 Physical Sciences: Electrostatics」形式、Grades 4–9 の domain は strand（Life and Living／Matter and Materials／Energy and Change／Planet Earth and Beyond）、standard_url は WCED の NST ページ・DBE の CAPS SP NS／FET Physical Sciences／FET Life Sciences の PDF、seo_title は「Grade 12 Physical Sciences: Doppler Effect Worksheets (CAPS)」。core.php の subject_standard() と grade_standard() に za/science。
単元は `tools/za_s4.py`（G4–6）・`za_s7.py`（G7–9）・`za_s10.py`・`za_s11.py`・`za_s12.py` の UNITS(grade)、gen_za_science_gN_* は za_sci.build を呼ぶだけ（seed は 71000 + 100 × 学年 + sort）。FET の自前の問題・手書きの pool は `tools/za_fet.py`（U、M（部品に数を割り振る）、share（電荷の分配）・vpm（鉛直投射）・doppler・gold_grade、DOPPLER・FERT・VERT・HUMAN・PLANT・MINE・SKEL・BODY・LAND などの pool、PHYLA・PGROUP の rows 表）。
共通部品は `tools/za_sci.py`（cabc_sci.X の上に南アの名前（za_common）・ZA_REP（イギリス式、learners、mol·dm⁻³、lift、colourless・favour・behaviour、-ise）・LEAKS・ZA_DROP（他国の地名、RTP、g = 10、インドのレンズの符号）、num（コンマの小数・4 536、FET の化学・物理は m·s⁻¹ などの SI）、kb・ks・std の <sub> は外す）。S(X, [(セット名, "mod:slug:N[:year]" か [(部品, 数)])]) で caon_hs・au_sr・cabc_s（year が要る）・al_*・in_s* の単元のセット、GM で他国の生成スクリプトの問題関数。
in_s* の odd-one-out（Which of these is …）は caon_hs.X.ch が落とすので、in_s11b の分類・plant-kingdom・animal-kingdom などはほぼ使えない（自前の pool・rows にする）。pool の行数ぎりぎりまで取ると take が足りなくなる（行数の 8 割まで）。zbct のように 1 プロセスで続けて作ると結果が変わることがあるので、生成スクリプトは 1 つずつ別のプロセスで動かして確かめる
Grade 4: living-and-non-living-things ✓ plants-and-animal-habitats ✓ solids-liquids-and-gases ✓ energy-and-energy-transfer ✓ energy-and-sound ✓ the-earth-the-sun-and-the-moon ✓
Grade 5: animal-skeletons ✓ food-chains-and-life-cycles ✓ metals-and-non-metals ✓ stored-energy-and-electricity ✓ energy-and-movement ✓ the-surface-of-the-earth-and-fossils ✓
Grade 6: photosynthesis-and-nutrition ✓ ecosystems-and-food-webs ✓ mixtures-and-solutions ✓ mixtures-and-water-resources ✓ electric-circuits ✓ the-solar-system ✓
Grade 7: the-biosphere-and-biodiversity ✓ sexual-reproduction-and-variation ✓ properties-of-materials-and-separating-mixtures ✓ acids-bases-and-the-periodic-table ✓ sources-of-energy-and-potential-and-kinetic-energy ✓ heat-transfer-and-insulation ✓ the-sun-the-earth-and-the-moon ✓
Grade 8: photosynthesis-and-respiration ✓ interactions-in-the-environment ✓ micro-organisms ✓ atoms-and-the-particle-model ✓ chemical-reactions ✓ static-electricity-and-electric-circuits ✓ visible-light ✓ the-solar-system-and-beyond ✓
Grade 9: cells-and-systems-in-the-human-body ✓ human-reproduction ✓ circulatory-respiratory-and-digestive-systems ✓ compounds-and-reactions-with-oxygen ✓ acids-bases-and-ph ✓ forces ✓ electric-cells-resistance-and-circuits ✓ the-earth-as-a-system-and-mining ✓ the-birth-life-and-death-of-stars ✓
Grade 10: Chemistry（classification-of-matter・states-of-matter-and-the-kinetic-molecular-theory・the-atom・the-periodic-table・chemical-bonding・physical-and-chemical-change・reactions-in-aqueous-solution・quantitative-aspects-of-chemical-change・the-hydrosphere）✓／Physics（transverse-pulses-and-waves・sound・electromagnetic-radiation・magnetism・electrostatics・electric-circuits・vectors-scalars-and-motion-in-one-dimension・mechanical-energy）✓／Life Sciences（the-chemistry-of-life・cells-the-basic-units-of-life・cell-division-mitosis・plant-and-animal-tissues・support-and-transport-systems-in-plants・support-systems-in-animals・transport-systems-in-mammals・biosphere-to-ecosystems・biodiversity-and-classification・history-of-life-on-earth）✓
Grade 11: Physics（vectors-in-two-dimensions・newtons-laws-and-application-of-newtons-laws・newtons-law-of-universal-gravitation・geometrical-optics・2d-and-3d-wavefronts・electrostatics-coulombs-law-and-electric-fields・electromagnetism・electric-circuits-ohms-law-and-power）✓／Chemistry（atomic-combinations-molecular-structure・intermolecular-forces・ideal-gases-and-thermal-properties・quantitative-aspects-of-chemical-change・energy-and-chemical-change・acids-and-bases・redox-reactions・the-lithosphere-and-mining）✓／Life Sciences（biodiversity-of-micro-organisms・biodiversity-of-plants・biodiversity-of-animals・photosynthesis・animal-nutrition・cellular-respiration・gaseous-exchange・excretion-in-humans・population-ecology・human-impact-on-the-environment）✓
Grade 12（NSC）: Physics（momentum-and-impulse・vertical-projectile-motion・work-energy-and-power・doppler-effect・electric-circuits-and-internal-resistance・electrodynamics・optical-phenomena-and-properties-of-materials）✓／Chemistry（organic-molecules・rate-and-extent-of-reaction・chemical-equilibrium・acids-bases-and-titrations・electrochemical-reactions・the-chemical-industry-fertilisers）✓／Life Sciences（dna-the-code-of-life・meiosis・reproduction-in-vertebrates・human-reproduction・genetics-and-inheritance・nervous-system-and-senses・endocrine-system-and-homeostasis・plant-responses-to-the-environment・evolution・human-evolution）✓
トピック：ZA の slug を ^…$ で足した（topics.php の topic_defs_science。classification-of-matter・electric-cells-resistance-and-circuits・optical-phenomena・electric-circuits-and-internal-resistance は out で直した）
ZA / Science は Grade 4〜12 まで完了。
ZA / Science / Grade R–3（CAPS Life Skills: Beginning Knowledge、Foundation Phase）— 単元は `tools/za_s0.py`（caon_sci1〜3・cabc_s0 の単元のセットを cabc_sci._part で使い、_south で月名の入った北半球の問題を落とす）、gen_za_science_gr_*・g1_*〜g3_*。za_sci は学年 0〜3 で subject を Life Skills、standard_code「Grade 1 Life Skills (Beginning Knowledge): …」、grade-r のフォルダに書く。core.php の grade_standard() で「CAPS Life Skills: Beginning Knowledge (Foundation Phase)」
Grade R: my-body-and-senses plants-and-animals-around-us materials-around-us weather-and-the-sky ✓／Grade 1: living-and-non-living-things needs-of-plants-and-animals materials-and-their-properties day-and-night ✓／Grade 2: animal-groups-and-homes animal-life-cycles solids-and-liquids water-in-our-lives ✓／Grade 3: parts-of-plants-and-what-they-need seeds-and-growing-plants soil light-and-sound forces-and-magnets ✓

PH / Science（DepEd MATATAG Science Curriculum, Grades 3–10。理科は Grade 3 から。四半期ごとに 1 分野）— country `ph`、subject `science`、grade `grade-N`、Letter。アメリカ英語、learners、フィリピンの名前と地名。
domain は Grades 3–6 が Materials／Living Things／Force, Motion, and Energy／Earth and Space、Grades 7–10 が Science of Materials／Life Science／Force, Motion, and Energy／Earth and Space Science（学年ごとの四半期の順は ph_sci.QUARTER）。standard_code は「Grade 8, Quarter 3: Earth and Space Science」、standard_url は DepEd の MATATAG ページ、seo_title は「Grade 9 Science: Typhoons Worksheets (MATATAG)」、meta は set の見出しから自動。core.php の subject_standard() に ph/science。
単元は `tools/ph_s3.py`（G3–6）・`ph_s7.py`（G7–10）の UNITS(grade)、gen_ph_science_gN_* は ph_sci.build を呼ぶだけ（seed は 73000 + 100 × 学年 + sort）。
共通部品は `tools/ph_sci.py`：PU（自前の文）と CP(area, sort, slug, "mod:slug[:year]", std, **上書き)（caon_sci*・caon_hs*・cabc_s*・au_sr*・za_s* の単元の文と 5 セットを使う。a・b・ex・mist・faq・sets・title で上書き）。問題は共通の流れ（イギリス式）を通ってから、build の us() でアメリカ式（color・center・meter・-ize（語尾の決まった語だけ。organism・Polaris は変えない）・gasoline・flashlight・mom・bar graph）と 1,000 区切り（年は除く）に直す。
LEAKS に他国の地名・動物（kangaroo・moose・lion…）・雪とスポーツ・winter・autumn、R と €。最後の検査（_bad_final）はアメリカ式の語を通す。フィリピン独自の内容は `tools/ph_pools.py`（TYPHOON（PAGASA の Signal No. 1〜5）・VOLCANO（Mayon・Taal・Pinatubo、PHIVOLCS）・QUAKE・SEASON_PH（amihan・habagat）・TIDES・PH_ECO・PH_ENDANGERED・SKILLS・WEATHER・CONST）。
caon・cabc の K–2 の単元は think が絵つきなので CP できない（PU で文を書いてセットだけ使う）
Grade 3: science-in-daily-life ✓ materials-and-their-uses ✓ living-and-non-living-things ✓ basic-needs-of-living-things ✓ moving-objects ✓ light-and-sound ✓ the-non-living-environment ✓ patterns-in-weather ✓ the-sun-moon-and-stars ✓
Grade 4: materials-and-their-uses ✓ gathering-scientific-information ✓ body-systems-of-plants-and-animals ✓ plants-animals-and-habitats ✓ animal-life-cycles ✓ food-chains ✓ forces-and-movement ✓ magnets ✓ sound-light-and-heat-energy ✓ soils ✓ characteristics-of-weather ✓ characteristics-of-the-sun ✓
Grade 5: matter-and-its-three-states ✓ scientific-investigation ✓ body-systems-in-animals ✓ microorganisms ✓ life-cycles-of-living-things ✓ specialized-plant-structures ✓ contact-and-non-contact-forces ✓ friction-and-gravity ✓ static-electricity ✓ conductors-insulators-and-simple-circuits ✓ landforms-rocks-and-minerals ✓ weathering-and-erosion ✓ the-water-cycle-and-weather-disturbances ✓ the-solar-system ✓
Grade 6: changes-of-state ✓ physical-and-chemical-changes ✓ mixtures-and-separation-techniques ✓ the-circulatory-system ✓ plant-reproduction ✓ vertebrates-and-invertebrates ✓ food-webs-and-interactions ✓ simple-machines ✓ sound-waves ✓ volcanoes ✓ seasons-and-earths-motions ✓ constellations ✓
Grade 7: the-particle-model-of-matter ✓ solutions-solubility-and-concentration ✓ planning-and-recording-investigations ✓ the-microscope-and-cells ✓ cellular-reproduction ✓ levels-of-biological-organization ✓ energy-transfer-in-ecosystems ✓ balanced-and-unbalanced-forces ✓ distance-displacement-and-velocity ✓ heat-transfer ✓ earthquakes ✓ the-suns-influence-on-earth ✓
Grade 8: organ-systems-working-together ✓ heredity ✓ taxonomic-classification ✓ photosynthesis-respiration-and-cycles ✓ the-atom-and-subatomic-particles ✓ elements-and-compounds ✓ the-periodic-table ✓ continents-and-crustal-features ✓ typhoons ✓ tides ✓ acceleration-and-motion-graphs ✓ work-and-energy ✓ renewable-energy ✓ properties-of-light ✓
Grade 9: newtons-laws-of-motion ✓ electric-circuits ✓ electromagnetic-waves ✓ plate-boundaries-and-continental-drift ✓ structure-of-the-earth-and-geologic-time ✓ the-solar-system-and-space-technologies ✓ dna-and-mutations ✓ biodiversity-and-endangered-species ✓ ecosystems-in-the-philippines ✓ chemical-bonding ✓ properties-of-compounds-and-chemical-formulas ✓
Grade 10: plate-tectonics-and-mountain-formation ✓ global-climate ✓ climate-change-and-sustainability ✓ projectile-motion ✓ momentum-and-collisions ✓ generation-and-distribution-of-electricity ✓ renewable-and-non-renewable-energy ✓ chemical-reactions-and-equations ✓ acids-bases-and-salts ✓ rates-of-reaction ✓ homeostasis ✓ mechanisms-of-evolution ✓ biotechnology ✓ carrying-capacity-and-population-growth ✓
PH / Science / Grade 11–12（DepEd Strengthened Senior High School Curriculum。Grade 11 は全員が学ぶ General Science（Term 1 Physical Science・Term 2 Chemistry and Life Science・Term 3 Earth and Space Science）、Grade 12 のページは STEM の選択科目（Biology 1・2、Chemistry 1、Physics 1・2、Earth and Space Science 1。Grade 11 か 12 で学ぶ）を並べる（domain は Physical Science／Life Science／Earth and Space Science／Biology／Chemistry／Physics））— 単元は `tools/ph_s11.py` の UNITS(11)・UNITS(12)（G・GC は General Science、E・EC は選択科目。PU・CP に course と q（Term／Quarter の番号））。
ph_sci.build は grade ≥ 11 で standard_code を「Physics 1, Quarter 2: Dynamics」「Grade 11 General Science, Term 1: …」、seo_title を「Physics 1: … Worksheets (Strengthened SHS)」、standard_url を科目の PDF（URL_COURSE、General Science は URL_SHS）にする。フィリピン独自の問題は ph_pools の CHEMISTS（Banzon・Lim-Sylianco など）・HOUSEHOLD・PH_GEO（Philippine Mobile Belt・Huxley's line）・DRRM（NDRRMC・go bag・hazard map）。core.php の grade_standard() に ph/science の Grade 11・12
Grade 11: physics-in-daily-life ✓ translational-and-rotational-motion ✓ simple-and-compound-machines ✓ the-physics-of-fluids ✓ utilization-of-electricity ✓ understanding-and-using-light-and-sound ✓ chemists-and-their-impact ✓ household-and-personal-care-products ✓ chemical-reactions-in-everyday-life ✓ solutions-in-the-environment ✓ unifying-themes-of-life-science ✓ the-importance-of-cells ✓ organ-systems-working-together ✓ philippine-ecosystems ✓ uniqueness-of-planet-earth ✓ uniqueness-of-the-philippines ✓ uses-of-earth-materials ✓ geologic-and-hydrometeorological-processes ✓ natural-hazards-and-disaster-preparedness ✓
Grade 12: Biology 1（the-cell・the-cell-cycle・transport-mechanisms・photosynthesis・cellular-respiration）✓／Biology 2（plant-tissues-and-organs・animal-tissues・organ-systems-in-animals）✓／Chemistry 1（scientific-measurement・quantum-theory-and-electronic-structure・isotopes-and-atomic-mass・percentage-composition-and-formulas・chemical-nomenclature・chemical-bonds-and-properties）✓／Physics 1（measurement-and-kinematics・forces-and-newtons-laws・work-energy-and-power・momentum-and-impulse・rotational-mechanics・periodic-motion）✓／Physics 2（gravitation・fluid-mechanics・heat-and-thermodynamics）✓／Earth and Space Science 1（the-universe-and-the-solar-system・history-and-structure-of-the-earth・minerals-rocks-and-soils・energy-sources）✓
トピック：新しい slug を ^…$ で足した（work-energy-and-power は in・za と共通の slug なので forces-and-motion に足していない）
PH / Science は Grade 3〜12 まで完了。Chemistry 2・Earth and Space Science 2 などの残りの選択科目は DepEd の CG が出たら

NG / Science（2025 年の改訂カリキュラムの教科名：Primary 1–3 Basic Science、Primary 4–6 Basic Science and Technology、JSS 1–3 Intermediate Science、SSS は Biology・Chemistry・Physics（WAEC・NECO）。1 つの SSS の学年ページに 3 科目が並ぶ（domain が科目名））— country `ng`、subject `science`、grade は数学と同じ primary-N・jss-N・sss-N、A4。イギリス英語（colour・metre・-ise・aeroplane・anticlockwise・programme・rubbish・mol dm⁻³）、pupils（Primary）・students（JSS・SSS）、1,000 以上はカンマ。
domain は Basic が NERDC のテーマ（Learning About Our Environment／Living and Non-Living Things／You and Energy／Science and Development）、standard_code は「Primary 4 Basic Science and Technology: You and Energy」「SSS 2 Physics: Waves」、seo_title は「… Worksheets (NERDC)」「(WAEC/NECO)」、standard_url は nerdc.gov.ng。core.php の subject_standard()・grade_standard() に ng/science。
単元は `tools/ng_s.py` の T（学年 → (テーマ, slug, "モジュール:slug:学年")）で、NC が他国の X 形式の単元（ph_s3・ph_s7・ph_s11・za_s4・za_s7・za_s10〜12・cabc_s11 など）の文とセットを使う（Philippine の単元は自分のセットの一覧をそのまま）。O[slug] に sub=[(古い文, 新しい文)]（フィリピン・南アの話をナイジェリアの話に：NiMet・harmattan・Kainji・NigeriaSat・Zuma Rock・Great Green Wall・Lake Chad など）と fill={セット名: [足すセット]}（足りないセット）。gen_ng_science_{primary1|jss1|sss1}_* は ng_sci.build(ng_s, 学年, slug) を呼ぶだけ（seed は 74000 + 100 × (primary N／JSS 6 + N／SSS 9 + N) + sort）。
共通部品は `tools/ng_sci.py`（ph_sci と同じ形。build の最初に _patch() する：ph_s* を import すると au_sci がフィリピン向けに戻るため。全部のセットの問題を _light で通し、フィリピン・南ア・北米の語（typhoon・PAGASA・jeepney・Karoo・oak・robin・bear・snow・summer の場面など）と他国の名前・お金を落とす。最後に米国式の綴りが残ると止まる）
Primary 1: science-in-daily-life ✓ living-and-non-living-things ✓ basic-needs-of-living-things ✓ materials-and-their-uses ✓ moving-objects ✓ light-and-sound ✓ the-non-living-environment ✓ patterns-in-weather ✓ the-sun-moon-and-stars ✓
Primary 2: plants-animals-and-habitats ✓ animal-life-cycles ✓ food-chains ✓ forces-and-movement ✓ magnets ✓ sound-light-and-heat-energy ✓ soils ✓ characteristics-of-the-sun ✓
Primary 3: gathering-scientific-information ✓ body-systems-of-plants-and-animals ✓ matter-and-its-three-states ✓ life-cycles-of-living-things ✓ contact-and-non-contact-forces ✓ characteristics-of-weather ✓ landforms-rocks-and-minerals ✓ the-solar-system ✓
Primary 4: scientific-investigation ✓ body-systems-in-animals ✓ microorganisms ✓ specialized-plant-structures ✓ friction-and-gravity ✓ static-electricity ✓ conductors-insulators-and-simple-circuits ✓ weathering-and-erosion ✓
Primary 5: changes-of-state ✓ physical-and-chemical-changes ✓ mixtures-and-separation-techniques ✓ the-circulatory-system ✓ plant-reproduction ✓ vertebrates-and-invertebrates ✓ simple-machines ✓ sound-waves ✓
Primary 6: photosynthesis-and-nutrition ✓ food-webs-and-interactions ✓ metals-and-non-metals ✓ mixtures-and-water-resources ✓ stored-energy-and-electricity ✓ electric-circuits ✓ the-surface-of-the-earth-and-fossils ✓ constellations ✓
JSS 1: planning-and-recording-investigations ✓ the-particle-model-of-matter ✓ solutions-solubility-and-concentration ✓ the-microscope-and-cells ✓ levels-of-biological-organization ✓ energy-transfer-in-ecosystems ✓ balanced-and-unbalanced-forces ✓ distance-displacement-and-velocity ✓ heat-transfer ✓ the-suns-influence-on-earth ✓
JSS 2: cellular-reproduction ✓ organ-systems-working-together ✓ taxonomic-classification ✓ photosynthesis-respiration-and-cycles ✓ the-atom-and-subatomic-particles ✓ elements-and-compounds ✓ acceleration-and-motion-graphs ✓ work-and-energy ✓ properties-of-light ✓ renewable-energy ✓
JSS 3: heredity ✓ human-reproduction ✓ the-periodic-table ✓ chemical-bonding ✓ newtons-laws-of-motion ✓ electric-circuits ✓ electromagnetic-waves ✓ structure-of-the-earth-and-geologic-time ✓ the-solar-system-and-space-technologies ✓ climate-change-and-sustainability ✓
SSS 1: Biology（biodiversity-and-classification・cells-the-basic-units-of-life・biosphere-to-ecosystems・photosynthesis・animal-nutrition）✓／Chemistry（classification-of-matter・states-of-matter-and-the-kinetic-molecular-theory・the-atom・the-periodic-table・chemical-bonding）✓／Physics（scientific-measurement・vectors-scalars-and-motion-in-one-dimension・forces-and-newtons-laws・energy-work-and-power・heat-and-thermodynamics）✓
SSS 2: Biology（transport-systems-in-mammals・gaseous-exchange・cellular-respiration・excretion-in-humans・population-ecology）✓／Chemistry（quantitative-aspects-of-chemical-change・ideal-gases-and-thermal-properties・acids-and-bases・redox-reactions・energy-and-chemical-change）✓／Physics（transverse-pulses-and-waves・sound・geometrical-optics・projectile-motion・momentum-and-impulse）✓
SSS 3: Biology（nervous-system-and-senses・endocrine-system-and-homeostasis・genetics-and-inheritance・evolution・human-impact-on-the-environment）✓／Chemistry（organic-molecules・rate-and-extent-of-reaction・chemical-equilibrium・electrochemical-reactions・the-lithosphere-and-mining）✓／Physics（electrostatics-coulombs-law-and-electric-fields・electric-circuits-ohms-law-and-power・electromagnetism・electrodynamics・optical-phenomena-and-properties-of-materials）✓
NG / Science は Primary 1〜SSS 3 まで完了（slug は他国と共通なので topics.php の変更なし）。NERDC が改訂版の詳しい単元表を出したら並びを見直す

CN / 科学（义务教育科学课程标准（2022年版）。単元は教科版の順）— country `cn`、subject `science`（科学）、grade `grade-N`（一年级…六年级）、A4。简体字で直接書く（OpenCC は使わない）。
生成は `python3 tools/cn_sci.py 学年 [slug|番号…]`（seed は 95000 + 100 × 学年 + 番号）、単元は `tools/cn_s1.py`（一・二年级）・`cn_s3.py`（三・四）・`cn_s5.py`（五・六）の UNITS(g)。
cn_sci.U(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: [(セット名, [(部品, 数)])] × 5。部品は K.P(rows, fwd, back)（対の表。正しい／まちがった「配对」の問題も作る）・K.G(groups, pos, neg)（pos・neg に必ず {g} を入れる）・K.TF(正しい文, [(まちがい, 正しくは)], topic)・K.B(手書きの行)・K.F(fn)。
domain は 物质科学／生命科学／地球与宇宙科学／技术与工程（dom は M・L・E・T）、standard_code は「第二学段（3～4年级） · 物质科学」、standard_url は教育部の課標ページ（cn_common.STD_URL）。繁体字とラテン文字（cm・kg・mL・N などを除く）が残ると止まる。
バンクは使う数より 2〜4 行多く書く（ちょうどだと足りなくなる）。表が 3 行以下の P は問題が作れない。容量は scratchpad の cn/cap.py で確かめる
トピックは topics.php の `topic_defs_science_cn()`（中国語の名前、単元 slug を ^(…)$ で列挙。他の国の理科のトピックは変えない）
一年级: plants ✓ comparing-and-measuring ✓ objects-around-us ✓ animals ✓
二年级: our-earth-home ✓ materials ✓ magnets ✓ ourselves ✓
三年级: water ✓ air ✓ weather ✓ motion-of-objects ✓ life-cycle-of-animals ✓ sun-earth-and-moon ✓
四年级: sound ✓ breathing-and-digestion ✓ motion-and-force ✓ growth-of-plants ✓ electric-circuits ✓ rocks-and-soil ✓
五年级: light ✓ changes-of-earths-surface ✓ measuring-time ✓ healthy-living ✓ living-things-and-environment ✓ ship-research ✓ heat ✓ environment-and-us ✓
六年级: the-tiny-world ✓ motion-of-the-earth ✓ energy ✓ tools-and-technology ✓ little-engineers ✓ biodiversity ✓ changes-of-matter ✓ the-universe ✓
CN / 理科（初中・高中）— 初中は义务教育物理・化学・生物学・地理课程标准（2022年版）、高中は普通高中课程标准（2017年版2020年修订）。単元は人教版の順。grade は grade-7〜grade-12（name 七年级〜九年级、高一・高二・高三）、1 つの学年ページに科目が並ぶ（domain が 物理／化学／生物学／地理、dom は P・C・B・D）。
standard_code は初中「第四学段（7～9年级） · 物理」、高中「普通高中物理 · 必修第一册」（U(..., part=教科書名) が必須）、standard_url は初中が cn_common.STD_URL、高中が STD_URL_HS。seo_title「…｜高一物理练习题（附答案）」。core.php の grade_standard() で学年ごとの基準名
単元は `tools/cn_s7.py`（生物・地理）、`cn_s8.py` ＝ cn_s8p・cn_s8b・cn_s8d、`cn_s9.py` ＝ cn_s9p・cn_s9c、`cn_s10.py` ＝ cn_s10p・c・b・d、`cn_s11.py` ＝ cn_s11p・c・b・d、`cn_s12.py`（4 科目）。`python3 tools/cn_sci.py 学年`（seed は 95000 + 100 × 学年 + 番号）
高中の単元は `tools/cn_hs.py` の H(dom, part, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T=[3 つの表 (セット名, rows, fwd, back[, extra])], TF の正誤, topic, calc=)：セットは表 3 つ・計算（calc 15 問＋表 5 問）か混合・正誤。数の問題は `tools/cn_num.py`（num：10 万以上と 0.001 未満は 6.02×10²³、nq：誤答 3 つがそろわないと None、単位の前に空白（° % ‰ は空白なし））。物理は g 取 10 m/s²
K.P の rows に (k, v, tag) を書くと誤答は同じ tag の行からだけ取る。2 値の表は extra で誤答を足す。kb・ks・title・what に「<」を書かない。cn_sci.py は __main__ ではなく import した cn_sci で動かす（LATIN の判定が別になるため）
CN / 理科 七年级（生物学・地理）: living-things-and-the-biosphere the-cell levels-of-organization green-plants photosynthesis-and-respiration human-reproduction-and-development nutrition-and-digestion breathing-and-circulation excretion-and-regulation the-earth-and-maps land-and-ocean weather-and-climate population-and-settlements asia-and-world-regions ✓
CN / 理科 八年级（物理・生物学・地理）: mechanical-motion sound-phenomena changes-of-state light-phenomena lenses-and-their-applications mass-and-density force motion-and-force-8 pressure buoyancy work-and-mechanical-energy simple-machines major-groups-of-animals animal-movement-and-behavior bacteria-fungi-and-viruses classification-and-biodiversity reproduction-and-development heredity-and-variation evolution-of-life infectious-disease-and-health territory-population-and-ethnic-groups terrain-and-climate rivers-and-lakes natural-resources transport-agriculture-and-industry four-geographic-regions ✓
CN / 理科 九年级（物理・化学）: internal-energy heat-engines current-and-circuits voltage-and-resistance ohms-law electric-power household-electricity electricity-and-magnetism information-and-energy into-the-world-of-chemistry air-and-oxygen atoms-molecules-and-elements water-and-chemical-formulas chemical-equations carbon-and-its-oxides combustion-and-fuels metals-and-metal-materials solutions acids-and-bases salts-and-fertilizers chemistry-and-life ✓
CN / 理科 高一（必修）: 物理 describing-motion uniformly-accelerated-motion forces-and-equilibrium force-and-motion-relationships projectile-and-circular-motion universal-gravitation-and-spaceflight work-energy-and-mechanical-energy／化学 classification-and-ionic-reactions redox-reactions sodium-and-chlorine amount-of-substance iron-and-metal-materials periodic-law-and-chemical-bonds sulfur-nitrogen-and-silicon reaction-energy-and-rate organic-compounds／生物学 molecules-of-the-cell cell-structure transport-across-membranes enzymes-and-atp cellular-respiration-and-photosynthesis cell-cycle-and-differentiation mendelian-inheritance meiosis-and-sex-linked-inheritance dna-structure-and-replication gene-expression mutation-and-breeding evolution-and-speciation／地理 earth-in-the-universe atmosphere-on-earth water-on-earth landforms vegetation-and-soil natural-disasters population-distribution-and-migration urbanization-and-urban-structure industrial-and-agricultural-location transport-and-regional-development human-environment-and-sustainability ✓
CN / 理科 高二（物理必修第三册・选择性必修）: 物理 electrostatic-field circuits-and-electrical-energy momentum-and-its-conservation mechanical-vibrations-and-waves light magnetic-forces-on-currents-and-charges electromagnetic-induction-and-alternating-current／化学 thermochemistry reaction-rate-and-chemical-equilibrium ionic-equilibria-in-solution electrochemistry atomic-structure-and-properties molecular-structure-and-properties crystal-structure-and-properties／生物学 homeostasis-and-nervous-regulation hormonal-regulation immune-regulation plant-life-regulation populations communities ecosystems humans-and-the-environment／地理 earth-motions plate-tectonics-and-landforms weather-systems atmospheric-circulation-and-climate ocean-currents integrity-and-differentiation regions-and-regional-development interregional-connections ✓
CN / 理科 高三（选择性必修第三册・选择性必修3）: 物理 molecular-kinetic-theory-and-gases laws-of-thermodynamics quantum-and-atomic-structure atomic-nucleus／化学 organic-compounds-and-hydrocarbons hydrocarbon-derivatives biomolecules-and-polymers／生物学 fermentation-engineering cell-engineering genetic-engineering／地理 resources-and-national-security environment-and-national-security ✓
トピック（topic_defs_science_cn）：化学→matter、力学→forces-and-motion、熱・電気・光・波・原子→energy、生物→living-things-and-ecosystems、地球仪・地球の運動→earth-and-space、ほかの地理（人文地理を含む）→earths-systems
CN / 科学・理科は小学一年级〜高三まで完了。次は他の国の理科（地理の選択性必修2 の残り、地理 選択性必修3 の残りは必要なら後で）

TW / 自然科學（十二年國教課綱 自然科學領域、108課綱）— country `tw`、subject `science`（name「自然科學」）、grade `grade-3`〜`grade-12`（國小三年級〜高中三年級。國小一、二年級は生活課程なのでなし）、A4。
`python3 tools/tw_sci.py 学年 [slug …]`（`--check` で中国の話が残る欄を表示。seed は 96000 + 100 × 学年 + 番号）。中国の理科の単元（cn_s*）を import して、cn_sci.it を tw_it に差し替え、問題を OpenCC s2tw（s2twp は 支持→支援・程序→程式 になるので使わない）と TERMS（位能・力學能・莫耳數・重量百分濃度・酵素・粒線體・族群・天擇・等加速度・正向力／壓力（CN の 压强→壓力、压力→正向力）・冷次定律・勞侖茲力・陰電性・游離能・混成・官能基・地函・滯留鋒…）で台灣の言葉にする。
中国だけの話（我國・長江・人民幣・天宮…、LEAKS）を含む表の行・問題は落とし（TK の P・G・TF・B）、ADD・ADD_G・ADD_TF・ADD_B で台灣の行（臺灣黑熊・櫻花鉤吻鮭・墾丁國家公園・臺北盆地…）を足す。単元の説明・FAQ は FIX で台灣の話に直す。問題が少し足りないときは同じ単元の他のセットの部品で埋める
単元の並び（GRADES）は台灣の教科書の一般的な配分：國小三〜六＝cn 小学（三年級に植物・動物・磁鐵を足す）、國中七＝生物、八＝理化（光・聲・熱と化学すべて）、九＝理化（力・電）と地球科學、高一＝部定必修 物理・化學・生物・地球科學、高二・高三＝加深加廣選修。domain は國小が 物質與能量／生命世界／地球與太空／科技與工程、國中が 生物／理化／地球科學、高中が 物理／化學／生物／地球科學。standard_code は「第四學習階段（國中） · 理化」「第五學習階段（高中） · 部定必修物理」、standard_url は國家教育研究院の自然科學領域課綱 PDF
トピックは topics.php の topic_defs_science_tw()（cn の正規表現に台灣の名前と説明）。core.php の subject_standard()・grade_standard() に tw/science
TW / 自然科學 は國小三年級〜高中三年級（153 単元）まで完了

KR / 과학（2022 개정 과학과 교육과정。초등 3~4학년군・5~6학년군は各 16 영역、중학교 1~3학년군は 23 영역、고등학교は 공통 과목 통합과학1·2 と 일반 선택 물리학·화학·생명과학·지구과학）— country `kr`、subject `science`（과학）、A4。
grade は grade-3〜grade-6（초등）、grade-7〜grade-9（중학교 1〜3학년）、`integrated-science-1`・`integrated-science-2`・`physics`・`chemistry`・`life-science`・`earth-science`（name「통합과학1」…、sort 10〜15、unit.php で 15〜17 歳と educationalLevel 고등학교、core.php の gs() は科目名だけ）。
초등은 영역 (1)~(8) を 3·5학년、(9)~(16) を 4·6학년、중학교は 중1 = 7 영역（2025 年の教科書）、중2・중3 = 8 영역ずつ。
生成は `python3 tools/kr_sci.py 学年 [slug|番号…]`（seed は 85000 + 100 × 学年の番号（고등학교は 10〜15）+ 番号）、単元は `tools/kr_s3.py`（3·4학년）・`kr_s5.py`（5·6학년）・`kr_s7.py`〜`kr_s9.py`（중학교）・`kr_s10.py`（통합과학1·2）・`kr_s11.py`（물리학·화학）・`kr_s12.py`（생명과학·지구과학）の UNITS(grade)。問題はすべて自前の韓国語。
kr_sci.H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T=[3 つの表], TFt, TFf, topic, tp, calc=, bank=)：表は (セット名, rows, fwd, back[, extra]) か (セット名, {グループ: [物]})、セットは表 3 つ・(calc 15 + 表 5) か混合・正誤。tp は topics.php のトピック。
助詞：‘{k}’・‘{v}’ の直後の助詞（은/는・이/가・을/를・과/와・으로/로）は kr_sci.fix_josa が中身の最後の文字（単位は kr_common.unit_josa）に合わせて直す。文のような値（…한다）を ‘{v}’ 물건은? の形にしない（「다음 설명에 알맞은 것은? ‘{v}’」にする）。
正誤の文は kr_sci.polite が「…다.」を「…ㅂ니다./…습니다.」にそろえる（正しい文とまちがいの文の文体で答えが分からないように）。「25 %」は pct で「25%」に。数は 1,000 からカンマ（kr_sci.num）、nq の単位は 초・분・시간・배・개・가지などは空白なし。
standard_code は「초등학교 3~4학년군 · 물질」「중학교 1~3학년군 · 운동과 에너지」「물리학 · 힘과 에너지」形式（domain は 초·중が 운동과 에너지／물질／생명／지구와 우주／과학과 사회、고등학교は 영역名）、standard_url は NCIC。core.php の subject_standard() に kr/science。
トピックは topics.php の topic_defs_science_kr()（単元 slug を ^(…)$ で列挙。science-and-society（과학과 사회）を足した。mq の分野には入らない）。プールの数は scratchpad の kr/cap.py で確かめる
KR / 과학 / 초등 3학년: 1. forces-in-our-lives 2. animal-life 3. plant-life 4. life-cycles 5. objects-and-materials 6. earth-and-the-sea 7. properties-of-sound 8. infectious-diseases-and-healthy-living ✓
KR / 과학 / 초등 4학년: 1. using-magnets 2. changes-of-state-of-water 3. changes-of-the-land 4. diverse-living-things 5. observing-the-night-sky 6. living-things-and-the-environment 7. various-gases 8. climate-change-and-our-lives ✓
KR / 과학 / 초등 5학년: 1. rock-layers-and-fossils 2. properties-of-light 3. dissolving-and-solutions 4. human-body-structure-and-function 5. separating-mixtures 6. weather-and-our-lives 7. heat-and-our-lives 8. resources-and-energy ✓
KR / 과학 / 초등 6학년: 1. acids-and-bases 2. motion-of-objects 3. plant-structure-and-function 4. earths-motions 5. seasonal-changes 6. combustion 7. using-electricity 8. science-and-my-career ✓
KR / 과학 / 중학교 1학년: 1. science-and-sustainable-life 2. organization-and-diversity-of-life 3. heat 4. changes-of-state-of-matter 5. action-of-forces 6. properties-of-gases 7. the-solar-system ✓
KR / 과학 / 중학교 2학년: 1. composition-of-matter 2. electricity-and-magnetism 3. plants-and-energy 4. animals-and-energy 5. changes-of-the-geosphere 6. light-and-waves 7. characteristic-properties-of-matter 8. hydrosphere-and-ocean-circulation ✓
KR / 과학 / 중학교 3학년: 1. laws-of-chemical-reactions-and-energy 2. atmosphere-and-weather 3. motion-and-energy 4. stimulus-and-response 5. reproduction-and-heredity 6. stars-and-the-universe 7. science-technology-and-civilization 8. disasters-and-safety ✓
KR / 과학 / 통합과학1: 1. basic-quantities-and-measurement 2. origin-of-elements 3. periodic-table-and-elements 4. chemical-bonding-and-properties 5. electrical-properties-of-materials 6. earth-system 7. mechanical-systems 8. life-systems-and-information-flow ✓
KR / 과학 / 통합과학2: 1. oxidation-and-reduction 2. acids-bases-and-neutralization 3. geologic-time-and-biodiversity 4. ecosystems-and-environment 5. global-environmental-change 6. energy-conversion-and-power-generation 7. renewable-energy 8. science-and-future-society ✓
KR / 과학 / 물리학: 1. motion-and-newtons-laws 2. momentum-and-equilibrium 3. energy-and-heat 4. electric-fields-and-circuits 5. magnetic-fields-and-induction 6. light-and-matter ✓
KR / 과학 / 화학: 1. mole-and-chemical-equations 2. atomic-structure-and-periodicity 3. chemical-bonds-and-molecular-shape 4. chemical-equilibrium 5. acids-bases-and-ph 6. neutralization-and-redox ✓
KR / 과학 / 생명과학: 1. characteristics-of-life 2. human-metabolism 3. neurons-and-the-nervous-system 4. homeostasis 5. immunity-and-disease 6. chromosomes-and-cell-division 7. human-genetics ✓
KR / 과학 / 지구과학: 1. plate-tectonics 2. rocks-and-geologic-history 3. weather-systems 4. ocean-and-atmosphere-interaction 5. planets-and-the-solar-system 6. stars-and-the-universe ✓
KR / 과학 は초등 3학년〜고등학교（통합과학1·2、물리학·화학·생명과학·지구과학）まで完了。진로 선택（역학과 에너지 など）は必要なら後で

ID / IPA（Kurikulum Merdeka の Capaian Pembelajaran。SD は IPAS（kelas 3–6、IPA の章だけ）、SMP は IPA（kelas 7–9）、SMA kelas 10 は IPA（Fase E）、kelas 11–12 は Fisika・Kimia・Biologi（Fase F。1 つの学年ページに 3 科目が並ぶ（domain が科目名））。単元は Kemendikbud の Buku Siswa の順）— country `id`、subject `science`（name「IPA」）、grade `kelas-N`、A4。
生成は `python3 tools/id_sci.py kelas-N [slug|番号…]`（seed は 86000 + 100 × 学年 + 番号）、単元は `tools/id_s3.py`（kelas 3・4）・`id_s5.py`（5・6）・`id_s7.py`〜`id_s12.py` の UNITS("kelas-N")。問題はすべて自前のインドネシア語。
id_sci.H(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T=[3 つの表], TFt, TFf, topic, tp, calc=, bank=)：kr_sci.H と同じ形（表は (セット名, rows, fwd, back[, extra]) か (セット名, {グループ: [物]})、セットは表 3 つ・(calc 15 + 表 5) か混合・正誤）。TF の文は「.」で終える。数は 1.000（点）・小数はコンマ（id_sci.num・nq）。esc() が q・c・e・body の「< 」「 >」を &lt; &gt; に、「...」を「…」にする（check.py の double period）。
domain は SD・SMP が Makhluk Hidup／Zat dan Perubahannya／Energi, Gaya, dan Gerak／Bumi dan Antariksa／Sains dan Lingkungan、kelas 11–12 が Fisika／Kimia／Biologi。standard_code は「Fase D · Zat dan Perubahannya」、standard_url は id_common.STD_URL、seo_title は「… Kelas 7 IPA: Latihan Soal … dengan Kunci Jawaban」（≤6 は IPAS、11–12 は科目名）。title ≤ 60・kb ≤ 60・ks ≤ 150 を assert（cap.py は見ないので生成で確かめる）。
組み合わせの表（P）は、誤答の組が実は正しくなるもの（因果の連鎖、複数を食べる動物など）を使わない。遺伝子型のように大文字小文字だけ違う選択肢は item が重複扱いにする。
トピックは topics.php の topic_defs_science_id()（単元 slug を ^(…)$ で列挙、インドネシア語の名前。working-scientifically の 4 単元は mq の分野なし）。core.php の subject_standard() に id/science
ID / IPA / Kelas 3: 1. mengenal-hewan-di-sekitar-kita ✓ 2. siklus-hidup-makhluk-hidup ✓ 3. metamorfosis ✓ 4. komponen-biotik-dan-abiotik ✓ 5. hubungan-antarmakhluk-hidup ✓ 6. energi-di-sekitar-kita ✓ 7. bentang-alam-indonesia ✓
ID / IPA / Kelas 4: 1. perubahan-bentuk-energi ✓ 2. fotosintesis ✓ 3. gaya-dan-gaya-gesek ✓ 4. gaya-magnet ✓ 5. musim-dan-iklim-indonesia ✓ 6. efek-rumah-kaca-dan-gas-karbon ✓ 7. keanekaragaman-hayati ✓ 8. menjadi-pahlawan-lingkungan ✓
ID / IPA / Kelas 5: 1. ekosistem ✓ 2. rantai-dan-jaring-makanan ✓ 3. siklus-air ✓ 4. masa-pubertas ✓ 5. cahaya-dan-sifatnya ✓ 6. bayangan-dan-warna ✓ 7. bunyi-dan-perambatannya ✓ 8. pemantulan-dan-peredaman-bunyi ✓
ID / IPA / Kelas 6: 1. sistem-gerak-manusia ✓ 2. sistem-saraf ✓ 3. kesehatan-sistem-gerak ✓ 4. bumi-matahari-dan-bulan ✓ 5. rotasi-dan-revolusi-bumi ✓ 6. sistem-tata-surya ✓ 7. energi-tak-terbarukan ✓ 8. energi-terbarukan ✓ 9. bumi-kita-terancam-bahaya ✓
ID / IPA / Kelas 7: 1. hakikat-sains-dan-metode-ilmiah ✓ 2. laboratorium-dan-pengukuran ✓ 3. wujud-zat-dan-model-partikel ✓ 4. perubahan-wujud-zat ✓ 5. perubahan-fisika-dan-kimia ✓ 6. massa-jenis ✓ 7. suhu-dan-termometer ✓ 8. kalor-dan-perpindahannya ✓ 9. pemuaian ✓ 10. gerak-lurus ✓ 11. gaya-dan-hukum-newton ✓ 12. klasifikasi-makhluk-hidup ✓ 13. ekologi-dan-interaksi ✓ 14. sistem-tata-surya ✓ 15. pengaruh-gerak-bumi-dan-bulan ✓
ID / IPA / Kelas 8: 1. makanan-dan-nutrisi ✓ 2. sistem-pencernaan ✓ 3. sistem-peredaran-darah ✓ 4. sistem-pernapasan ✓ 5. sistem-ekskresi ✓ 6. usaha-dan-energi ✓ 7. pesawat-sederhana ✓ 8. tekanan-zat-padat-dan-cair ✓ 9. tekanan-gas-dan-penerapannya ✓ 10. getaran-dan-gelombang ✓ 11. cahaya-dan-alat-optik ✓ 12. pemisahan-campuran ✓ 13. tanah-dan-kehidupan ✓
ID / IPA / Kelas 9: 1. pertumbuhan-dan-perkembangan ✓ 2. sistem-koordinasi ✓ 3. sistem-reproduksi-manusia ✓ 4. homeostasis ✓ 5. listrik-statis ✓ 6. listrik-dinamis ✓ 7. kemagnetan-dan-induksi ✓ 8. reaksi-kimia ✓ 9. asam-basa-dan-garam ✓ 10. laju-reaksi ✓ 11. kromosom-dna-dan-gen ✓ 12. pewarisan-sifat ✓ 13. bioteknologi ✓ 14. isu-isu-lingkungan ✓
ID / IPA / Kelas 10: 1. besaran-satuan-dan-dimensi ✓ 2. angka-penting-dan-ketidakpastian ✓ 3. virus-dan-peranannya ✓ 4. struktur-atom ✓ 5. sistem-periodik-unsur ✓ 6. hukum-dasar-kimia ✓ 7. kimia-hijau ✓ 8. keanekaragaman-hayati-dan-klasifikasi ✓ 9. bakteri-dan-fungi ✓ 10. energi-terbarukan ✓ 11. perubahan-iklim ✓
ID / IPA / Kelas 11: Fisika（vektor-dan-gerak-parabola・dinamika-gerak-hukum-newton・gerak-melingkar・momentum-dan-impuls・fluida-statis・fluida-dinamis・gelombang-mekanik-dan-bunyi・termodinamika）✓／Kimia（ikatan-kimia-dan-bentuk-molekul・stoikiometri・termokimia・laju-reaksi-dan-kesetimbangan・hidrokarbon-dan-minyak-bumi）✓／Biologi（sel-dan-organel・transpor-membran・jaringan-tumbuhan・jaringan-hewan・sistem-imun）✓
ID / IPA / Kelas 12: Fisika（listrik-statis-dan-kapasitor・rangkaian-arus-searah・medan-magnet-dan-induksi-elektromagnetik・gelombang-elektromagnetik・fisika-kuantum・fisika-inti-dan-radioaktivitas）✓／Kimia（asam-basa-dan-ph・larutan-penyangga-dan-hidrolisis・sifat-koligatif-larutan・redoks-dan-elektrokimia・senyawa-karbon-dan-gugus-fungsi・polimer-dan-biomolekul）✓／Biologi（enzim-dan-metabolisme・respirasi-seluler-dan-fotosintesis・dna-dan-sintesis-protein・pembelahan-sel・pola-pewarisan-sifat・mutasi・evolusi）✓

ID / IPA は kelas 3〜12（SD IPAS・SMP IPA・SMA IPA／Fisika・Kimia・Biologi）まで完了。SD kelas 1–2 は IPAS がない（Fase A は IPAS なし）。kelas 11–12 の Biologi の残り（sistem organ の詳しい章）は必要なら後で

DE / Naturwissenschaften（Klasse 1–4 は Sachunterricht（GDSU Perspektivrahmen Sachunterricht 2013、domain は Lebende Natur／Nicht lebende Natur／Technik／Wetter, Erde und Himmel）、Klasse 5–6 は Naturwissenschaften（Biologie／Physik）、Klasse 7–10 は Biologie・Chemie・Physik（KMK-Bildungsstandards MSA 2004 i. d. F. vom 13.06.2024。1 つの学年ページに 3 科目が並ぶ（domain が科目名））。州ごとの Lehrplan に共通する一般的な配分で学年に分ける）— country `de`、subject `science`（name「Naturwissenschaften」）、grade `klasse-N`、A4。
生成は `python3 tools/de_sci.py klasse-N [slug|番号…]`（seed は 87000 + 100 × 学年 + 番号）、単元は `tools/de_s1.py`（Kl 1・2）・`de_s3.py`（3・4）・`de_s5.py`（5・6）・`de_s7.py`〜`de_s10.py` の UNITS(grade)。問題はすべて自前のドイツ語。
de_sci.H は id_sci.H と同じ形（表 3 つ・混合（calc 15 + T[1] 5、なければ T0 7 + T1 7 + T2 6）・正誤）。表の 6 番目の要素 match=False で「Welches Paar passt …」を作らない（値が重なる表）。行の 3 番目に tag を書くと誤答は同じ tag の行からだけ。
item は選択肢を小文字で比べるので、AA と aa のように大文字小文字だけ違う選択肢・キーを作らない（言葉を足す）。表の値は互いに排他的に（複数の食べ物を食べる動物、重なる栄養素などを避ける）。G の文は「Was gehört (nicht) zu {g}?」で g は与格（den Insekten）。正誤の文は「.」で終える。
数はドイツ式（小数はコンマ、5 桁以上はノーブレークスペース、6,02 · 10²³、単位の前にノーブレークスペース）、引用符は „…“。g ≈ 10 N/kg と問題文に書く。Kl 1–2 は title・kb ≤ 40、ks ≤ 100。
standard_code は「Perspektivrahmen Sachunterricht · Naturwissenschaftliche Perspektive」「Bildungsstandards Chemie (MSA)」、standard_url は Klinkhardt の Perspektivrahmen PDF と IQB の Bildungsstandards PDF（de_sci.STD_URL）、seo_title は「Kräfte – Physik Klasse 7: Arbeitsblätter mit Lösungen」。core.php の subject_standard()・grade_standard() に de/science。
トピックは topics.php の topic_defs_science_de()（ドイツ語の name、単元 slug を ^(…)$ で列挙。de の単元を足したら tp ごとに slug を足す）
DE / Naturwissenschaften / Klasse 1: unser-koerper-und-die-sinne tiere-um-uns-herum pflanzen-und-ihre-teile jahreszeiten-und-wetter stoffe-und-ihre-eigenschaften ✓
DE / Naturwissenschaften / Klasse 2: haustiere-und-ihre-pflege vom-samen-zur-pflanze wasser-eis-und-dampf magnete gesunde-ernaehrung-und-zaehne ✓
DE / Naturwissenschaften / Klasse 3: tiere-im-wald baeume-und-fruehblueher luft-und-wind licht-und-schatten schwimmen-und-sinken stabile-bauwerke-und-bruecken wetter-beobachten-und-messen ✓
DE / Naturwissenschaften / Klasse 4: der-menschliche-koerper lebensraum-wiese-und-teich strom-und-stromkreis schall-und-hoeren feuer-und-brandschutz hebel-und-einfache-maschinen sonne-erde-und-mond wasserkreislauf-und-wasser-sparen ✓
DE / Naturwissenschaften / Klasse 5: kennzeichen-des-lebendigen wirbeltierklassen saeugetiere-und-gebisse bluetenpflanzen tiere-im-winter temperatur-und-thermometer waerme-und-ihre-ausbreitung magnetismus ✓
DE / Naturwissenschaften / Klasse 6: zellen-und-mikroskop ernaehrung-und-verdauung atmung-und-blutkreislauf skelett-und-muskeln pubertaet-und-entwicklung licht-und-sehen schall elektrischer-stromkreis ✓
DE / Naturwissenschaften / Klasse 7: oekosystem-wald fotosynthese-und-zellatmung oekosystem-see wirbellose-tiere stoffe-und-ihre-eigenschaften teilchenmodell-und-aggregatzustaende gemische-und-trennverfahren chemische-reaktionen verbrennung-und-sauerstoff reflexion-und-brechung linsen-und-optische-geraete geschwindigkeit-und-bewegung kraefte ✓
DE / Naturwissenschaften / Klasse 8: vom-einzeller-zum-vielzeller sinnesorgane nervensystem-und-gehirn infektionen-und-immunsystem atombau-und-periodensystem metalle-und-redoxreaktionen salze-und-ionenbindung dichte-und-masse druck-und-auftrieb arbeit-energie-und-leistung einfache-maschinen-und-hebelgesetz ✓
DE / Naturwissenschaften / Klasse 9: hormone-und-regelung genetik-dna-und-zellteilung vererbung-und-mendel oekologie-und-stoffkreislaeufe saeuren-und-laugen neutralisation-und-stoffmenge molekuele-und-elektronenpaarbindung elektrischer-widerstand-und-ohmsches-gesetz elektrische-energie-und-leistung elektromagnetismus ✓
DE / Naturwissenschaften / Klasse 10: evolution gentechnik-und-biotechnologie stoffwechsel-und-enzyme kohlenwasserstoffe alkohole-und-carbonsaeuren kunststoffe radioaktivitaet kernenergie-und-energieversorgung beschleunigte-bewegung newtonsche-gesetze induktion-und-generator ✓
DE / Naturwissenschaften / Klasse 11–13（gymnasiale Oberstufe：11 = Einführungsphase、12 = Qualifikationsphase 1、13 = Qualifikationsphase 2。KMK-Bildungsstandards für die Allgemeine Hochschulreife in Biologie, Chemie und Physik（18.06.2020）。1 つの学年ページに 3 科目が並ぶ）— 単元は `tools/de_s11.py`〜`de_s13.py`。
de_sci.build は n ≥ 11 で standard_code を「Bildungsstandards Physik (Allgemeine Hochschulreife)」、standard_url を KMK の AHR ページ（STD_URL_AHR）、seo_title に「(Oberstufe)」。core.php の grade_standard() で基準名を AHR に、unit.php で educationalLevel「Gymnasiale Oberstufe」。
計算は calc（各単元 15 問）。数はドイツ式（num：3 有効数字、1,6 · 10⁻¹⁹）。表の値は互いに排他的に（「Was ändert sich?」のような重なる表は作らない）
Klasse 11: zellbiologie-und-biomembranen enzyme-und-enzymkinetik zellatmung-und-energiestoffwechsel oekologie-populationen-und-umweltfaktoren molekuelstruktur-und-zwischenmolekulare-kraefte funktionelle-gruppen-und-isomerie reaktionsgeschwindigkeit chemisches-gleichgewicht kinematik-und-wurfbewegungen impuls-und-stoesse kreisbewegung-und-gravitation mechanische-schwingungen ✓
Klasse 12: proteinbiosynthese-und-genregulation neurobiologie-und-synapsen molekulargenetische-methoden humangenetik-und-stammbaumanalyse saeure-base-gleichgewichte-und-ph-wert titration-und-puffer redoxreaktionen-und-elektrochemie batterien-akkus-und-elektrolyse elektrisches-feld-und-kondensator magnetfeld-und-lorentzkraft elektromagnetische-induktion wellen-und-interferenz ✓
Klasse 13: fotosynthese-lichtreaktion-und-calvin-zyklus evolutionstheorie-und-artbildung energiefluss-und-stoffkreislaeufe oekosysteme-und-nachhaltigkeit organische-reaktionsmechanismen aromaten-und-farbstoffe kunststoffe-und-polymerisation naturstoffe-kohlenhydrate-fette-und-proteine quantenobjekte-und-photoeffekt atomhuelle-und-spektren atomkern-und-radioaktivitaet elektromagnetische-schwingungen-und-wellen ✓
DE / Naturwissenschaften は Klasse 1〜13 まで完了
FR / Sciences（CP–CE2 は Questionner le monde（cycle 2）、CM1–6e は Sciences et technologie（cycle 3）：programme de sciences et technologie, arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026（CP・CM1 は 2026 年度、CE1・CE2・CM2・6e は 2027 年度から）。5e–3e は physique-chimie と SVT（programmes du cycle 4, BO n° 31 du 30 juillet 2020、学年への配分は一般的な進度）、seconde は physique-chimie と SVT（2019）、première・terminale は enseignements de spécialité physique-chimie と SVT。1 つの学年ページに 2 科目が並ぶ（domain が科目名））— country `fr`、subject `science`（name「Sciences」）、grade は数学と同じ cp〜premiere と `terminale`（name「Terminale」、sort 12、unit.php で 17 歳）、A4。
生成は `python3 tools/fr_sci.py 学年 [slug|番号…]`（seed は 76000 + 100 × n + 番号、n は cp 1〜terminale 12）、単元は `tools/fr_sc2.py`（cp・ce1・ce2）・`fr_sc3.py`（cm1・cm2）・`fr_sc6.py`・`fr_sc5.py`・`fr_sc4.py`・`fr_sc3e.py`・`fr_sc10.py`（seconde）・`fr_sc11.py`（première）・`fr_sc12.py`（terminale）の UNITS(grade)。問題はすべて自前のフランス語。
fr_sci.H は de_sci.H と同じ形（表 3 つ・混合（calc 15 + T[1] 5、なければ T0 7 + T1 7 + T2 6）・Vrai ou faux ?）。G のグループ名は「des herbivores」「du vivant」の形（Lequel fait partie {g} ?）。esc() が「de le → du」「à les → aux」「de eau → d’eau」などの縮約と、: ; ? ! の前のノーブレークスペース、「1 000」のノーブレークスペースを直す。
数はフランス式（num：3 有効数字、小数はコンマ、1 000 から区切る、10⁶ 以上と 10⁻³ 未満は 6,02 × 10²³）。kb・ks・title・what に < > を書かない（「sous 7」「inférieur à K」）。大文字小文字だけ違う選択肢（n と N、AA と aa）は it() が捨てる。
standard_code は「Programme du cycle 3 · Matière, mouvement et énergie」「Programme du cycle 4 · Physique-chimie」「Spécialité de terminale · Sciences de la vie et de la Terre」、standard_url は BO 2026 n°24（cycle 2・3）、eduscol の cycle 4、lycée は eduscol（PC）と education.gouv.fr の lycée programmes（SVT）。seo_title「Le pH – Physique-chimie 3e : fiches et exercices corrigés」。core.php の subject_standard()・grade_standard() に fr/science
トピックは topics.php の topic_defs_science_fr()（フランス語の name、単元 slug を ^(…)$ で列挙。engineering-design は Objets techniques et numérique、mq の分野には入らない）
FR / Sciences / CP: le-vivant-et-le-non-vivant l-eau-solide-et-liquide les-aliments le-corps-et-la-sante les-objets-techniques ✓
FR / Sciences / CE1: les-besoins-des-plantes les-regimes-alimentaires-des-animaux les-cinq-sens l-air-et-l-eau le-circuit-electrique les-dents-et-les-repas ✓
FR / Sciences / CE2: le-cycle-de-vie-des-plantes la-croissance-des-animaux les-chaines-alimentaires mesurer-les-masses-et-les-volumes les-muscles-et-l-effort l-information-et-les-robots ✓
FR / Sciences / CM1: les-melanges-et-leur-separation les-ombres-et-les-phases-de-la-lune classer-le-vivant la-reproduction-des-animaux la-meteo-et-les-mesures le-cerveau-et-la-puberte les-objets-et-la-programmation ✓
FR / Sciences / CM2: les-etats-de-la-matiere les-circuits-electriques les-mouvements-et-le-systeme-solaire les-fossiles-et-les-temps-geologiques les-risques-naturels-et-le-climat digestion-circulation-et-reproduction concevoir-et-fabriquer-un-objet ✓
FR / Sciences / 6e: les-changements-d-etat-et-les-paliers masse-et-volume les-melanges-et-l-air la-vitesse-et-le-mouvement jour-nuit-et-saisons l-energie-et-les-circuits cellules-especes-et-parente pollinisation-et-decomposition sante-conservation-et-fermentation ✓
FR / Sciences / 5e: particules-et-etats-de-la-matiere melanges-et-solutions mouvements-et-vitesse circuits-en-serie-et-en-derivation la-lumiere-et-sa-propagation respiration-et-milieux-de-vie digestion-et-nutriments paysages-erosion-et-roches le-coeur-et-la-circulation ✓
FR / Sciences / 4e: atomes-molecules-et-transformations-chimiques masse-volumique tension-intensite-et-loi-d-ohm le-son-et-les-signaux forces-et-interactions reproduction-sexuee-et-asexuee puberte-et-reproduction-humaine seismes-volcans-et-tectonique meteo-climat-et-changement-climatique ✓
FR / Sciences / 3e: atomes-ions-et-noyau acides-bases-et-ph poids-et-gravitation energie-cinetique-et-conservation puissance-et-energie-electrique genetique-adn-et-chromosomes evolution-et-selection-naturelle immunite-et-vaccination systeme-nerveux-et-reflexes ✓
FR / Sciences / seconde: corps-purs-melanges-et-solutions atome-et-tableau-periodique la-quantite-de-matiere transformations-chimiques transformations-nucleaires mouvement-et-forces ondes-sonores-et-lumiere signaux-electriques-et-capteurs l-organisme-pluricellulaire biodiversite-et-evolution geosciences-sols-et-agrosystemes corps-humain-sexualite-et-microbiote ✓
FR / Sciences / première: composition-d-un-systeme-chimique suivi-d-une-transformation-et-avancement oxydoreduction-et-titrage structure-des-molecules-et-cohesion chimie-organique-et-combustions interactions-fondamentales-et-champs mouvement-et-forces-premiere energie-mecanique-et-travail ondes-mecaniques-progressives lumiere-lentilles-et-photon energie-electrique-et-rendement replication-mitose-et-mutations expression-du-patrimoine-genetique enzymes-et-metabolisme structure-et-dynamique-du-globe ecosystemes-et-services-ecosystemiques immunite-innee-et-adaptative ✓
FR / Sciences / terminale: acides-bases-ph-et-pka cinetique-chimique evolution-spontanee-et-piles synthese-organique-et-rendement lois-de-newton-et-mouvements orbites-et-lois-de-kepler thermodynamique-et-transferts-thermiques diffraction-interferences-et-doppler condensateur-et-circuit-rc radioactivite-et-decroissance brassages-genetiques-et-meiose evolution-et-histoire-des-especes datation-et-histoire-de-la-terre la-plante-et-la-domestication climats-passes-et-futurs cerveau-comportements-et-stress ✓
FR / Sciences は CP〜terminale まで完了

ES / Ciencias（LOMLOE。1.º〜6.º de Primaria は Conocimiento del Medio Natural, Social y Cultural（RD 157/2022）の理科の部分（domain は La vida en nuestro planeta／Materia, fuerzas y energía／Iniciación en la actividad científica／Tecnología y digitalización）、
1.º〜4.º de ESO は Biología y Geología・Física y Química（RD 217/2022。1.º ESO は BG、2.º ESO は FQ、3.º・4.º は両方）、1.º de Bachillerato は Biología, Geología y Ciencias Ambientales と Física y Química、
2.º de Bachillerato は Biología・Química・Física・Geología y Ciencias Ambientales（RD 243/2022。1 つの学年ページに科目が並ぶ（domain が科目名））。学年への配分は一般的な教科書の順）— country `es`、subject `science`（name「Ciencias」）、grade は数学と同じ（N-primaria・N-eso・N-bachillerato）、A4。
生成は `python3 tools/es_sci.py 学年 [slug|番号…]`（seed は 78000 + 100 × n + 番号、n は 1-primaria 1〜2-bachillerato 12）、単元は `tools/es_sc1.py`（1.º・2.º）・`es_sc3.py`（3.º・4.º）・`es_sc5.py`（5.º・6.º）・`es_sc7.py`〜`es_sc12.py` の UNITS(grade)。問題はすべて自前のスペイン語。
es_sci.H は fr_sci.H と同じ形（表 3 つ・混合（calc 15 + T[1] 5、なければ T0 7 + T1 7 + T2 6）・¿Verdadero o falso?）。G のグループ名は「los herbívoros」「el tronco」の形（¿Cuál pertenece a {g}?、esc() が a el → al、de el → del に）。
**表の逆向きの問題（back）で値が句のときは D =「¿Qué corresponde a esta descripción: {v}?」**（「¿Qué órgano {v}?」は値の動詞・名詞で文法が崩れる）。冠詞の付いたテンプレート（「¿Qué es el {k}?」）は表のキーの性・数がそろっているときだけ。
グループの項目と表の値は互いに排他的に（成体の植物も水が要る、雷は低くて大きい、などの重なりを作らない）。ok_text は ¿?・¡! の数、「a el」「de el」、ß などの他言語の文字（ü・â は可）を止める。割り算の「 : 」は可。
数はスペイン式（num：3 有効数字、小数はコンマ、5 けた以上はノーブレークスペース、4 けたはそのまま、6,02 · 10²³）。g = 9,8 m/s²、ESO・Bachillerato の掛け算は「·」。% は「25 %」（空白あり）。title ≤ 60・kb ≤ 60・ks ≤ 150（1.º・2.º は 40・40・100）、kb・ks・title・what に < > を書かない。
standard_code は「LOMLOE Primaria (segundo ciclo) · Materia, fuerzas y energía」「LOMLOE ESO · Física y Química」「LOMLOE Bachillerato · Química」、standard_url は es_common.STD_URL・STD_URL_ESO・STD_URL_BACH、seo_title は「El mol – Física y Química 3.º de ESO: fichas con soluciones」。core.php の subject_standard()・grade_standard() に es/science。
トピックは topics.php の topic_defs_science_es()（スペイン語の name、単元 slug を ^(…)$ で列挙。es の単元を足したら tp ごとに slug を足す）
ローカルの tools/schema.sql は standard_code が VARCHAR(40) のまま（本番は 175 文字のコードが入っているので広げてある）。ローカルで表示を試すときだけ ALTER する
ES / Ciencias / 1.º de Primaria: los-seres-vivos los-animales las-plantas el-cuerpo-y-los-sentidos los-materiales empujar-y-tirar ✓
ES / Ciencias / 2.º de Primaria: vertebrados-e-invertebrados la-vida-de-las-plantas los-habitats la-alimentacion-sana el-agua-y-sus-estados la-luz-y-el-sonido ✓
ES / Ciencias / 3.º de Primaria: los-animales-vertebrados los-animales-invertebrados la-nutricion-de-las-plantas el-aparato-locomotor la-materia-y-sus-propiedades las-fuerzas el-metodo-cientifico ✓
ES / Ciencias / 4.º de Primaria: los-reinos-de-los-seres-vivos los-sentidos-y-el-sistema-nervioso la-digestion-y-la-respiracion los-ecosistemas-y-las-cadenas-alimentarias las-mezclas la-energia-y-sus-fuentes las-maquinas ✓
ES / Ciencias / 5.º de Primaria: la-celula-y-los-tejidos la-circulacion-y-la-excrecion masa-volumen-y-densidad cambios-fisicos-y-quimicos el-calor-y-la-temperatura la-luz la-programacion-y-los-robots ✓
ES / Ciencias / 6.º de Primaria: los-microorganismos la-reproduccion-humana la-salud-y-los-habitos-saludables la-electricidad-y-el-magnetismo fuerzas-y-movimiento el-sonido la-energia-y-el-desarrollo-sostenible ✓
ES / Ciencias / 1.º de ESO: metodo-cientifico-y-laboratorio el-universo-y-el-sistema-solar la-tierra-y-la-luna minerales-y-rocas la-atmosfera la-hidrosfera la-celula-y-la-organizacion-de-los-seres-vivos la-clasificacion-de-los-seres-vivos las-plantas los-animales-invertebrados los-animales-vertebrados los-ecosistemas ✓
ES / Ciencias / 2.º de ESO: magnitudes-y-unidades la-materia-y-sus-propiedades estados-de-agregacion-y-teoria-cinetica sustancias-puras-y-mezclas los-cambios-quimicos el-movimiento las-fuerzas la-energia calor-y-temperatura la-luz-y-el-sonido ✓
ES / Ciencias / 3.º de ESO: la-organizacion-del-cuerpo-humano alimentacion-y-nutricion aparatos-digestivo-y-respiratorio aparatos-circulatorio-y-excretor sistema-nervioso-y-endocrino la-reproduccion-humana salud-y-enfermedad el-relieve-y-los-agentes-geologicos el-atomo-y-la-tabla-periodica enlace-quimico-y-formulacion el-mol-y-las-reacciones-quimicas la-electricidad ✓
ES / Ciencias / 4.º de ESO: la-celula-y-el-ciclo-celular genetica-mendeliana adn-y-biotecnologia la-evolucion la-tectonica-de-placas la-historia-de-la-tierra ecologia-y-medio-ambiente cinematica las-leyes-de-newton presion-y-fluidos trabajo-energia-y-potencia reacciones-quimicas-y-estequiometria quimica-del-carbono ✓
ES / Ciencias / 1.º de Bachillerato: ecologia-y-sostenibilidad historia-de-la-tierra-y-de-la-vida dinamica-y-composicion-terrestre fisiologia-e-histologia-animal fisiologia-e-histologia-vegetal los-microorganismos-y-formas-acelulares estructura-atomica-y-enlace-quimico gases-y-disoluciones estequiometria-y-termoquimica quimica-organica cinematica-del-punto-material dinamica energia-mecanica-y-trabajo ✓
ES / Ciencias / 2.º de Bachillerato: las-biomoleculas la-celula-eucariota el-metabolismo-celular genetica-molecular microbiologia-y-biotecnologia inmunologia modelo-cuantico-y-propiedades-periodicas enlace-quimico-y-geometria-molecular cinetica-quimica equilibrio-quimico acidos-y-bases reacciones-redox-y-electroquimica campo-gravitatorio campo-electrico campo-magnetico-e-induccion ondas-y-optica fisica-moderna riesgos-geologicos recursos-naturales-y-sostenibilidad ✓
ES / Ciencias は 1.º de Primaria〜2.º de Bachillerato まで完了

IT / Scienze（Indicazioni nazionali per il curricolo 2012 のスキエンツェ（primaria・secondaria di primo grado）、liceo scientifico は DM 211/2010 の Fisica と Scienze naturali（Biologia・Chimica・Scienze della Terra）。liceo は 1 つの学年ページに科目が並ぶ（domain が Fisica／Biologia／Chimica／Scienze della Terra））— country `it`、subject `science`（name「Scienze」）、grade は数学と同じ（classe-prima〜classe-quinta、prima-media〜terza-media、prima-liceo〜quinta-liceo）、A4。
生成は `python3 tools/it_sci.py 学年 [slug|番号…]`（seed は 79000 + 100 × n + 番号、n は classe-prima 1〜quinta-liceo 13）、単元は `tools/it_sc1.py`（classe prima・seconda）・`it_sc3.py`（terza・quarta）・`it_sc5.py`（quinta）・`it_sc6.py`〜`it_sc8.py`（media）・`it_sc9.py`〜`it_sc13.py`（liceo）の UNITS(grade)。問題はすべて自前のイタリア語。
it_sci.H は es_sci.H と同じ形（表 3 つ・混合（calc 15 + T[1] 5、なければ T0 7 + T1 7 + T2 6）・Vero o falso?）。G のグループ名は「gli erbivori」の形（Quale appartiene a {g}? → agli erbivori）。esc() が前置詞＋冠詞を縮約し（a gli → agli、su le → sulle、di l’ → dell’。冠詞が大文字の「di Le Châtelier」は直さない）、文字に挟まれた ' を ’ にする。表の逆向きで値が句のときは D =「A che cosa corrisponde questa descrizione: {v}?」。
数はイタリア式（num：3 有効数字、小数はコンマ、5 けた以上はノーブレークスペース、6,02 × 10²³）、g = 9,8。title ≤ 60・kb ≤ 60・ks ≤ 150（classe prima・seconda は 40・40・100）。グループの項目と表の値は互いに排他的に（極性分子と水素結合、溶解した固体の分離など）。
standard_code は「Indicazioni nazionali · Scienze, scuola primaria · Oggetti, materiali e trasformazioni」「Indicazioni nazionali per i licei · Scienze naturali (Chimica)」、standard_url は it_common.STD_URL・STD_URL_LICEI、seo_title は「La cellula – Scienze classe quinta: schede ed esercizi con soluzioni」（liceo は科目名）。core.php の subject_standard()・grade_standard() に it/science。
トピックは topics.php の topic_defs_science_it()（イタリア語の name、単元 slug を ^(…)$ で列挙）
IT / Scienze / classe prima: esseri-viventi-e-non-viventi i-cinque-sensi gli-animali le-piante i-materiali ✓
IT / Scienze / classe seconda: il-ciclo-vitale-delle-piante animali-e-ambienti l-acqua-e-i-suoi-stati solidi-liquidi-e-gas le-stagioni-e-il-tempo ✓
IT / Scienze / classe terza: il-metodo-scientifico la-materia l-acqua l-aria il-suolo ecosistemi ✓
IT / Scienze / classe quarta: classificazione-dei-viventi le-piante-e-la-fotosintesi invertebrati vertebrati il-calore catene-alimentari ✓
IT / Scienze / classe quinta: la-cellula-e-il-corpo-umano apparato-digerente-e-respiratorio circolazione-ed-escrezione sistema-nervoso-e-sensi l-energia luce-e-suono il-sistema-solare ✓
IT / Scienze / prima media: metodo-scientifico-e-misure stati-della-materia calore-e-temperatura idrosfera-atmosfera-e-suolo la-cellula classificazione-dei-viventi le-piante gli-animali ecosistemi ✓
IT / Scienze / seconda media: trasformazioni-chimiche acidi-e-basi il-moto le-forze leve-ed-equilibrio pressione-e-galleggiamento apparato-locomotore alimentazione-e-digestione respirazione-e-circolazione ✓
IT / Scienze / terza media: sistema-nervoso-e-ormoni riproduzione-e-genetica evoluzione elettricita magnetismo energia-e-fonti onde-luce-e-suono vulcani-e-terremoti rocce-e-minerali universo-e-sistema-solare ✓
IT / Scienze / prima liceo: grandezze-e-misure vettori-e-forze equilibrio-dei-solidi equilibrio-dei-fluidi materia-miscugli-e-sostanze leggi-ponderali-e-teoria-atomica caratteristiche-dei-viventi la-terra-nel-sistema-solare idrosfera-e-atmosfera ✓
IT / Scienze / seconda liceo: cinematica dinamica ottica-geometrica temperatura-e-calore la-mole la-cellula-e-le-membrane mitosi-e-meiosi biodiversita-ed-evoluzione ✓
IT / Scienze / terza liceo: lavoro-ed-energia quantita-di-moto-e-urti gravitazione-universale gas-perfetti-e-teoria-cinetica struttura-dell-atomo tavola-periodica legami-chimici genetica-mendeliana dna-e-sintesi-proteica minerali-e-rocce ✓
IT / Scienze / quarta liceo: termodinamica onde-e-suono ottica-ondulatoria campo-elettrico corrente-elettrica stechiometria-e-soluzioni equilibrio-chimico acidi-basi-e-ph ossidoriduzioni-ed-elettrochimica anatomia-e-fisiologia-umana ✓
IT / Scienze / quinta liceo: campo-magnetico induzione-elettromagnetica onde-elettromagnetiche relativita-ristretta fisica-quantistica-e-nucleare chimica-organica biochimica-e-metabolismo biotecnologie tettonica-delle-placche atmosfera-e-cambiamenti-climatici ✓
IT / Scienze は classe prima〜quinta liceo（liceo scientifico）まで完了

MX / Ciencias（preescolar・primaria は NEM の Saberes y Pensamiento Científico（Programas sintéticos 2024、Fase 2〜5）、secundaria は Fase 6 の Biología（1.º）・Física（2.º）・Química（3.º）、bachillerato は MCCEMS の Ciencias Naturales, Experimentales y Tecnología の 6 UAC（1 学期 1 つ。grade は la-materia-y-sus-interacciones・conservacion-de-la-energia・ecosistemas・reacciones-quimicas・la-energia-en-la-vida-diaria・organismos-herencia-y-evolucion、sort 10〜15、unit.php に年齢））— country `mx`、subject `science`（name「Ciencias」）、tamaño carta。
生成は `python3 tools/mx_sci.py 学年 [slug|番号…]`（seed は 58000 + 100 × n + 番号）。単元はすべて ES の理科（es_sc*）の単元を mx_sci.GRADES の表で学年に割り当てて使う（slug も ES と同じなので topics.php は topic_defs_science_es() を共用）。
mx_sci の変換：es_sci.esc → PATCH（España・Doñana・lince ibérico・grifo・ordenador などをメキシコの例に）→ mx_common.mx_text（小数点、1 000、語彙）→ div（「 : 」→「 ÷ 」）。他国の語は SCI_LEAKS を語の境界で調べ（「cromo」が cromosoma に当たらないように M.LEAKS は使わない）、問題は落とし、本文・FAQ などに残ると止まる（PATCH に足す）。
standard_code は「Fase 4, 3.er grado · Saberes y Pensamiento Científico」「Fase 6, 2.º grado · Saberes y Pensamiento Científico (Física)」「MCCEMS · Ciencias Naturales, Experimentales y Tecnología · …」、standard_url は mx_common.STD_URL と Progresiones del MCCEMS 2024。core.php の subject_standard()・grade_standard()、gs()（bachillerato の UAC 名はそのまま）に mx/science
MX / Ciencias は preescolar〜bachillerato（107 単元）まで完了

BR / Ciências（BNCC。1º〜9º ano は Ciências（EF01CI01〜EF09CI17、unidades temáticas Matéria e energia／Vida e evolução／Terra e Universo）、Ensino Médio 1ª〜3ª série は Ciências da Natureza e suas Tecnologias（EM13CNT）を Física・Química・Biologia の単元に分ける（BNCC の EM は学年に分かれていないので、教科書の一般的な配分）。1 つのシリーズの学年ページに 3 科目が並ぶ（domain が科目名））— country `br`、subject `science`（name「Ciências」）、grade は数学と同じ（N-ano・N-serie）、A4。
生成は `python3 tools/br_sci.py 学年 [slug|番号…]`（seed は 75000 + 100 × n + 番号、n は 1-ano 1〜3-serie 12）、単元は `tools/br_sc1.py`（1º・2º）・`br_sc3.py`（3º・4º）・`br_sc5.py`〜`br_sc9.py`・`br_em1.py`〜`br_em3.py` の UNITS(grade)。問題はすべて自前のポルトガル語。
br_sci.H(dom, slug, codes, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=) は it_sci.H と同じ形に BNCC コードのリスト（codes）を足したもの。表の 7 番目の要素で説明の書式（fe、「O genótipo {k} é {v}」）を変えられる（dot() が先頭を大文字にするので、aa のような小文字のキーに使う）。
esc() が a/de/em/por ＋ o/a/os/as を縮約する（ao・à・do・na・pelo…）。G のグループ名は「os herbívoros」の形（pertence a {g} → aos herbívoros）。fwd の問題文は {k} で始めない（小文字で始まる）。逆向きで値が句のときは D =「A que corresponde esta descrição: {v}?」。
数はブラジル式（num：3 有効数字、4 けたから 1.000、小数はコンマ、6,02 × 10²³）。計算の文の大きな数も num() で書く（%d で 1000 と書かない）。g = 10 m/s²（問題文に書く）。title ≤ 60・kb ≤ 60・ks ≤ 150（1º・2º は 40・40・100）、kb・ks・title・what に < > を書かない。BAD に è・ñ は入れない（ampère・El Niño）。
standard_code は「BNCC Ciências · EF05CI02, EF05CI03」「BNCC Ensino Médio · Ciências da Natureza · EM13CNT204」、standard_url は BNCC の EF の PDF と EM の PDF（br_sci.STD_URL_EM）、seo_title は「Ciclo da água – Ciências 5º ano: atividades com gabarito」「Cinemática – Física 1ª série do Ensino Médio: atividades com gabarito」。core.php の subject_standard()・grade_standard() に br/science。
トピックは topics.php の topic_defs_science_br()（単元 slug を ^(…)$ で列挙、ポルトガル語の name）。topic_range() は série のとき「da … à …」
BR / Ciências / 1º ano: materiais-dos-objetos o-corpo-humano higiene-e-saude dia-e-noite ✓
BR / Ciências / 2º ano: materiais-e-prevencao-de-acidentes os-animais as-plantas o-sol-a-sombra-e-o-calor ✓
BR / Ciências / 3º ano: som luz-e-visao ciclo-de-vida-dos-animais grupos-de-animais a-terra-e-o-solo ✓
BR / Ciências / 4º ano: misturas transformacoes-reversiveis-e-irreversiveis cadeias-alimentares microrganismos pontos-cardeais-e-calendarios ✓
BR / Ciências / 5º ano: propriedades-dos-materiais ciclo-da-agua consumo-consciente-e-reciclagem digestao-e-respiracao circulacao-e-excrecao alimentacao-saudavel constelacoes-e-movimentos-da-terra fases-da-lua-e-instrumentos-opticos ✓
BR / Ciências / 6º ano: misturas-homogeneas-e-heterogeneas transformacoes-quimicas separacao-de-misturas a-celula niveis-de-organizacao sistema-nervoso-e-visao sistema-locomotor estrutura-da-terra rochas-e-fosseis forma-e-movimentos-da-terra ✓
BR / Ciências / 7º ano: maquinas-simples calor-e-temperatura combustiveis-e-maquinas-termicas ecossistemas-brasileiros impactos-ambientais saude-e-vacinas composicao-do-ar-e-efeito-estufa camada-de-ozonio placas-tectonicas-terremotos-e-vulcoes ✓
BR / Ciências / 8º ano: fontes-e-tipos-de-energia circuitos-eletricos consumo-de-energia-eletrica usinas-de-energia reproducao-dos-seres-vivos puberdade-e-sistema-genital fases-da-lua-e-eclipses estacoes-do-ano clima-e-tempo ✓
BR / Ciências / 9º ano: estados-fisicos-e-modelo-de-particulas reacoes-quimicas-e-conservacao-da-massa estrutura-atomica ondas-luz-e-cores radiacoes-e-tecnologia hereditariedade evolucao biodiversidade-e-unidades-de-conservacao sistema-solar-e-universo ✓
BR / Ciências / 1ª série（Física・Química・Biologia）: cinematica leis-de-newton energia-mecanica-e-trabalho gravitacao modelos-atomicos-e-tabela-periodica ligacoes-quimicas funcoes-inorganicas estequiometria bioquimica-celular citologia ecologia ✓
BR / Ciências / 2ª série（Física・Química・Biologia）: termologia optica-geometrica ondulatoria hidrostatica solucoes termoquimica cinetica-quimica equilibrio-quimico fisiologia-humana botanica zoologia ✓
BR / Ciências / 3ª série（Física・Química・Biologia）: eletrostatica eletrodinamica magnetismo-e-inducao fisica-moderna eletroquimica quimica-organica reacoes-organicas-e-polimeros radioatividade genetica biotecnologia evolucao-biologica ✓
BR / Ciências は 1º ano〜3ª série まで完了

SE / NO（Lgr22：årskurs 1–3 は NO（biologi・fysik・kemi の共通の centralt innehåll）、årskurs 4–9 は kursplanerna i biologi, fysik och kemi。gymnasiet は Gy25 の ämnesplaner：Biologi (BIOG) nivå 1・2、Fysik (FYSK) nivå 1b・2、Kemi (KEMI) nivå 1・2）— country `se`、subject `science`（name「NO」）、A4。
grade は arskurs-1〜arskurs-9（sort 1〜9）と科目ごとの biologi-1（10）・fysik-1b（11）・kemi-1（12）・biologi-2（13）・fysik-2（14）・kemi-2（15）。förskoleklass には NO の教科がないので作らない。
生成は `python3 tools/se_sci.py 学年 [slug|番号…]`（seed は 77000 + 100 × n + 番号、n は arskurs-N が N、gymnasiet は 10〜15）、単元は `tools/se_sn1.py`（åk 1–3）・`se_sn4.py`（4–6）・`se_sn7.py`〜`se_sn9.py`・`se_sgb.py`（biologi）・`se_sgf.py`（fysik、g = 9,82）・`se_sgk.py`（kemi）の UNITS(grade)。問題はすべて自前のスウェーデン語。
se_sci.H(dom, area, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, s4=)：dom は B・F・K、area は centralt innehåll の見出し（AREA：AR Året runt i naturen／KH Kropp och hälsa／KR Kraft och rörelse／MA Material och ämnen／SU Systematiska undersökningar、NM Natur och miljö／BK Kropp och hälsa／FN Fysiken i naturen och samhället／KN Kemin i naturen, i samhället och i människokroppen、gymnasiet の biologi EE・CG・FA、kemi ME・RJ・KA・LK、fysik はグループ分けの見出し RK・EL・ST・VA・UN）。
表・グループ・正誤は it_sci.H と同じ形（「Vilket par stämmer?」「Vilket av dessa hör till {g}?」「Vilket påstående om … är sant?」、逆向きで値が句なら D =「Vad passar in på beskrivningen: {v}?」）。表の行の 3 番目に tag を書くと誤答は同じ tag の行からだけ（意味の違う値が紛れないように）。
dot() は説明の先頭を大文字にするが、式（s = …）・遺伝子型（aa）・pH などは変えない。数はスウェーデン式（num：3 有効数字、4 けたから 1 000（ノーブレークスペース）、小数はコンマ、6,02 · 10²³）。esc() が「20 000」の空白をノーブレークスペースに。比は「3:2」（「 : 」は ok_text が止める）。title ≤ 60・kb ≤ 60・ks ≤ 150（åk 1–2 は 40・40・100）、kb・ks・title に < を書かない。
standard_code は「Lgr22 NO åk 1–3 · Kraft och rörelse」「Lgr22 Biologi åk 7–9 · Natur och miljö」「Gy25 Kemi nivå 2 · Reaktioner och jämvikt」（fysik は「Gy25 Fysik nivå 1b」）、domain は åk 1–3 が centralt innehåll の見出し、åk 4–9 が科目名、gymnasiet が見出し。standard_url は Skolverket の kursplan（biologi・fysik・kemi）と syllabuswebb の BIOG・FYSK・KEMI。core.php の subject_standard()・grade_standard()、gs()（「Biologi nivå 1」はそのまま）、unit.php で gymnasiet の年齢（nivå 1 は 16〜18、nivå 2 は 17〜19）。
トピックは topics.php の topic_defs_science_se()（単元 slug を ^(…)$ で列挙、スウェーデン語の name）
SE / NO / Årskurs 1: arstiderna kroppen-och-sinnena material-och-egenskaper vatten-is-och-anga ✓
SE / NO / Årskurs 2: vaxter-och-svampar naringskedjor tyngdkraft-friktion-och-balans blandningar-och-losningar ✓
SE / NO / Årskurs 3: halsa-och-levnadsvanor dag-natt-och-solsystemet sortera-och-atervinna undersokningar-och-experiment ✓
SE / NO / Årskurs 4: ekosystem-i-narmiljon arter-och-djurgrupper vader-och-vind ljus-och-ljud partikelmodellen-och-vatten luft-och-forbranning ✓
SE / NO / Årskurs 5: fotosyntes-och-cellandning kroppens-organsystem elektriska-kretsar krafter-och-rorelse losningar-syror-och-baser kost-och-halsa ✓
SE / NO / Årskurs 6: pubertet-och-fortplantning livets-utveckling energi-och-energikallor solsystemet-och-arstiderna vardagskemikalier ravaror-och-atervinning ✓
SE / NO / Årskurs 7: cellen-och-mikroskopet ekosystem-och-kretslopp virus-bakterier-och-antibiotika densitet-och-tryck rorelse-och-hastighet ljusets-brytning-och-ljud amnen-och-separationsmetoder atomer-och-periodiska-systemet vatten-och-luft ✓
SE / NO / Årskurs 8: matsmaltning-blod-och-andning nervsystem-hormoner-och-stress sexualitet-och-reproduktion krafter-och-newtons-lagar elektricitet-och-ohms-lag magnetism-och-elektromagnetism kemiska-reaktioner-och-formler syror-baser-och-ph metaller-och-korrosion ✓
SE / NO / Årskurs 9: genetik-dna-och-genteknik evolution-och-naturligt-urval biologisk-mangfald-och-ekosystemtjanster energi-och-energiomvandlingar stralning-och-karnenergi universum vaxthuseffekten-och-klimatet kolforeningar-och-organisk-kemi branslen-och-energi plaster-och-material ✓
SE / NO / Biologi nivå 1: ekosystemens-struktur-och-barkraft mangfald-och-hallbarhet evolution-och-livets-uppkomst celler-och-virus genetik-och-proteinsyntes organsystem-och-halsa ✓
SE / NO / Biologi nivå 2: manniskans-paverkan-pa-ekosystem systematik-och-organismgrupper djurs-beteende fotosyntes-cellandning-och-membrantransport bioteknik-och-gentekniska-metoder nerv-och-hormonsystemet immunsystemet-och-infektioner ✓
SE / NO / Fysik nivå 1b: rorelse-och-acceleration krafter-och-impuls tryck-och-gaser energi-och-arbete elektricitet-och-elektriska-falt karnfysik-och-stralning ✓
SE / NO / Fysik nivå 2: svangningar-och-cirkular-rorelse kastrorelse-och-partiklar-i-falt vagor-interferens-och-diffraktion elektromagnetisk-induktion relativitet-och-kvantfysik universum-och-spektra ✓
SE / NO / Kemi nivå 1: atombyggnad-och-kemisk-bindning substansmangd-och-stokiometri losningar-och-koncentration syror-baser-och-titrering redox-och-elektrokemi organisk-kemi-och-energi ✓
SE / NO / Kemi nivå 2: reaktionshastighet-och-mekanismer kemisk-jamvikt syra-basjamvikt-och-buffert termokemi-entalpi-och-gibbs livets-kemi instrumentell-analys ✓
SE / NO は årskurs 1〜9 と gymnasiet（Biologi 1・2、Fysik 1b・2、Kemi 1・2）まで完了（95 単元）。naturkunskap・Fysik 1a などは必要なら後で

VN / Khoa học（Chương trình GDPT 2018。lớp 1–3 は Tự nhiên và Xã hội の理科の chủ đề（Thực vật và động vật／Con người và sức khỏe／Trái Đất và bầu trời）、lớp 4–5 は Khoa học、lớp 6–9 は Khoa học tự nhiên、lớp 10–12 は Vật lí・Hóa học・Sinh học（1 つの学年ページに 3 科目が並ぶ（domain が科目名））。単元は SGK Kết nối tri thức の順）— country `vn`、subject `science`（name「Khoa học」）、grade `lop-N`、A4。
生成は `python3 tools/vn_sci.py lop-N [slug|番号…]`（seed は 88000 + 100 × lớp + 番号）、単元は `tools/vn_s1.py`（lớp 1–3）・`vn_s4.py`（4–5）・`vn_s6.py`〜`vn_s12.py` の UNITS(grade)。問題はすべて自前のベトナム語。
vn_sci.H は id_sci.H と同じ形（表 3 つ・混合（calc 15 + T[1] 5、なければ T0 7 + T1 7 + T2 6）・Đúng hay sai?）。逆向きは「… nào {v}?」、グループは「Đâu là {g}?」「Đâu không phải là {g}?」。表の値は 4 種類以上（2〜3 種類の値の表は問題が作れない。グループ表にする）、グループは各 6 項目以上。
数はベトナム式（num：3 有効数字、小数はコンマ、5 けた以上はノーブレークスペース、6,02 × 10²³。4 けた以上の非整数も 3 有効数字に丸める）。物理は g = 10 m/s²（問題文に書く）、化学は điều kiện chuẩn 24,79 L/mol。化学名は SGK 新版の IUPAC 英語名（oxygen, sodium, carbon dioxide）。lớp 1–2 は title・kb ≤ 40、ks ≤ 100、ほかは 60・60・150、kb・ks・title・what に < を書かない。
standard_code は「Lớp 7 · Khoa học tự nhiên · Năng lượng và sự biến đổi」「Lớp 11 · Hóa học」、standard_url は Thông tư 32（vn_common.STD_URL）、seo_title は「Định luật Ohm – Khoa học tự nhiên lớp 9: phiếu bài tập có đáp án」。core.php の subject_standard()・grade_standard() に vn/science。
トピックは topics.php の topic_defs_science_vn()（単元 slug を ^(…)$ で列挙、ベトナム語の name）。容量の確認は scratchpad の vdbg.py（足りないセット）・vlen.py（ページ上部の長さ）・vss.py（見本）
VN / Khoa học / Lớp 1: cay-xung-quanh-em con-vat-xung-quanh-em co-the-va-cac-giac-quan bau-troi-va-thoi-tiet ✓
VN / Khoa học / Lớp 2: thuc-vat-va-dong-vat-song-o-dau co-quan-van-dong-ho-hap-va-bai-tiet cac-mua-va-thien-tai ✓
VN / Khoa học / Lớp 3: cac-bo-phan-cua-thuc-vat cac-bo-phan-cua-dong-vat co-quan-tieu-hoa-tuan-hoan-va-than-kinh mat-troi-trai-dat-va-mat-trang be-mat-trai-dat ✓
VN / Khoa học / Lớp 4: tinh-chat-va-vai-tro-cua-nuoc su-chuyen-the-va-vong-tuan-hoan-cua-nuoc khong-khi anh-sang am-thanh nhiet-va-vat-dan-nhiet thuc-vat-va-dong-vat-can-gi-de-song nam dinh-duong-va-an-toan-thuc-pham chuoi-thuc-an-trong-tu-nhien ✓
VN / Khoa học / Lớp 5: dat-va-bao-ve-moi-truong-dat hon-hop-va-dung-dich su-bien-doi-cua-chat nang-luong-va-mach-dien nang-luong-mat-troi-gio-va-nuoc-chay su-sinh-san-cua-thuc-vat-va-dong-vat vi-khuan su-sinh-san-va-tuoi-day-thi sinh-vat-va-moi-truong ✓
VN / Khoa học / Lớp 6: mo-dau-ve-khoa-hoc-tu-nhien cac-phep-do cac-the-cua-chat oxygen-va-khong-khi vat-lieu-nhien-lieu-nguyen-lieu-luong-thuc hon-hop-va-tach-chat te-bao tu-te-bao-den-co-the phan-loai-the-gioi-song virus-vi-khuan-nguyen-sinh-vat-va-nam da-dang-thuc-vat-va-dong-vat luc-va-bieu-dien-luc nang-luong-va-su-chuyen-hoa trai-dat-va-bau-troi ✓
VN / Khoa học / Lớp 7: phuong-phap-va-ky-nang-hoc-tap-mon-khtn nguyen-tu-va-nguyen-to-hoa-hoc bang-tuan-hoan-cac-nguyen-to phan-tu-va-lien-ket-hoa-hoc hoa-tri-va-cong-thuc-hoa-hoc toc-do-chuyen-dong am-thanh anh-sang-va-guong-phang tu-truong quang-hop-o-thuc-vat ho-hap-te-bao-va-trao-doi-khi trao-doi-nuoc-va-chat-dinh-duong cam-ung-o-sinh-vat sinh-truong-va-phat-trien sinh-san-o-sinh-vat ✓
VN / Khoa học / Lớp 8: dung-cu-va-hoa-chat-phong-thi-nghiem phan-ung-hoa-hoc-va-nang-luong mol-va-ti-khoi-chat-khi dung-dich-va-nong-do dinh-luat-bao-toan-khoi-luong-va-phuong-trinh-hoa-hoc toc-do-phan-ung-va-chat-xuc-tac acid-base-va-thang-ph oxide-muoi-va-phan-bon khoi-luong-rieng-va-ap-suat moment-luc-va-don-bay dien nhiet-nang-va-truyen-nhiet he-van-dong-va-he-tieu-hoa he-tuan-hoan-ho-hap-va-bai-tiet than-kinh-noi-tiet-va-sinh-san he-sinh-thai-va-moi-truong ✓
VN / Khoa học / Lớp 9: nang-luong-co-hoc khuc-xa-anh-sang-va-thau-kinh dinh-luat-ohm-va-doan-mach nang-luong-dien-va-cong-suat-dien cam-ung-dien-tu-va-dong-dien-xoay-chieu kim-loai-va-day-hoat-dong-hoa-hoc phi-kim-va-khai-thac-tai-nguyen hydrocarbon-va-nhien-lieu ethylic-alcohol-va-acetic-acid lipid-carbohydrate-protein-va-polymer di-truyen-va-nhiem-sac-the dot-bien-va-ung-dung-di-truyen tien-hoa ✓
VN / Khoa học / Lớp 10: mo-dau-va-sai-so-phep-do dong-hoc dong-luc-hoc-va-ba-dinh-luat-newton nang-luong-cong-va-cong-suat dong-luong-va-va-cham chuyen-dong-tron-va-bien-dang cau-tao-nguyen-tu bang-tuan-hoan-va-dinh-luat-tuan-hoan lien-ket-hoa-hoc phan-ung-oxi-hoa-khu nang-luong-hoa-hoc toc-do-phan-ung-hoa-hoc nguyen-to-nhom-halogen thanh-phan-hoa-hoc-cua-te-bao cau-truc-te-bao trao-doi-chat-qua-mang chuyen-hoa-nang-luong-va-enzyme chu-ki-te-bao-nguyen-phan-va-giam-phan cong-nghe-te-bao-va-vi-sinh-vat ✓
VN / Khoa học / Lớp 11: dao-dong song truong-dien-va-tu-dien dong-dien-va-mach-dien can-bang-hoa-hoc-va-ph nitrogen-va-sulfur dai-cuong-hoa-hoc-huu-co hydrocarbon dan-xuat-halogen-alcohol-phenol hop-chat-carbonyl-va-carboxylic-acid trao-doi-chat-o-thuc-vat trao-doi-chat-o-dong-vat cam-ung-o-sinh-vat-11 sinh-truong-phat-trien-va-sinh-san co-the-la-he-thong-mo ✓
VN / Khoa học / Lớp 12: vat-li-nhiet khi-li-tuong tu-truong-va-cam-ung-dien-tu vat-li-hat-nhan-va-phong-xa ester-lipid-va-xa-phong carbohydrate hop-chat-chua-nitrogen polymer-va-vat-lieu pin-dien-va-dien-phan kim-loai-va-nguyen-to-chuyen-tiep di-truyen-phan-tu quy-luat-di-truyen di-truyen-quan-the-va-ung-dung co-che-tien-hoa-va-phat-sinh-su-song sinh-thai-hoc-quan-the quan-xa-he-sinh-thai-va-sinh-quyen ✓
VN / Khoa học は lớp 1〜12 まで完了（139 単元）

US-TX / Science（Texas Essential Knowledge and Skills for Science, 19 TAC Chapter 112。K–5 は §112.2〜112.7、6–8 は §112.26〜112.28（adopted 2021）、高校は Biology §112.42・Chemistry §112.43・Physics §112.45・Earth Systems Science §112.49）— country `us-tx`、subject `science`、grade は kindergarten・grade-1〜grade-8・biology・chemistry・physics・earth-systems-science（sort 9〜12、unit.php に年齢）、Letter。
生成は `python3 tools/tx_sci.py [学年 [番号…]]`（seed は 89000 + 100 × n + sort、問題が足りないときは +7 ずつ 6 回まで）。単元は tx_sci.G（学年 → [(US の生成スクリプト, TEKS コード, domain)]、並び順が sort）。
各単元は US NGSS の gen_us_science_* を別のプロセスで新しい seed と Texas の名前（tx_common.GIRLS・BOYS を ws_common に）で動かし、make を横取りして us-tx に書く（slug・title・本文・FAQ・問題は US と同じ形、meta は「Free Texas Grade 4 science worksheets … (TEKS 4.12B)」、seo_title の末尾に (TEKS)）。本文・問題に NGSS・Grade N・middle/high school が残ると止まる。
standard_code は TEKS のコード（「4.12B」「B.5A, B.12A」「ESS.8A」）、standard_text は tx_sci.T の要約＋「(summary of the Texas Essential Knowledge and Skills for Science, Grade 4, 19 TAC §112.6)」、domain は K–8 が strand（Matter and Energy／Force, Motion, and Energy／Earth and Space／Organisms and Environments／Scientific and Engineering Practices）、高校は科目の分野。standard_url は TEA の ch112a・ch112b・ch112c の PDF。
トピックは US と同じ slug なので topic_defs_science() のまま。core.php の subject_standard()・grade_standard() に us-tx/science。STAAR science は Grade 5・Grade 8・Biology
Kindergarten 7・Grade 1 8・Grade 2 14・Grade 3 14・Grade 4 16・Grade 5 13・Grade 6 14・Grade 7 16・Grade 8 12・Biology 18・Chemistry 12・Physics 15・Earth Systems Science 13（172 単元）✓
US-TX / Science の自前の単元（再利用した単元にない TEKS の内容、78 単元）: `python3 tools/tx_own.py 学年 [slug|番号…]`（seed は 89500 + 100 × n + sort、sort は tx_sci.G の単元のあとに続く）。単元は `tools/tx_own_lo.py`（K–5）・`tx_own_ms.py`（6–8）・`tx_own_hs.py`（高校 4 科目）の UNITS(grade)。
tx_own.H(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=, pic=) は vn_sci・tr_sci と同じ形の英語版（表は (セット名, rows, fwd, back[, extra[, fe]])、fe は説明の書式「{k} is a {v}」、グループの説明は「X: group.」）。K–2 は think = (一文, [要点 3 つ]) と pic（sci_kids のアイコン）で kid_lesson、title・kb ≤ 40、ks ≤ 90。esc() が a/an を直す（an RNA・an LCD。uni・use・eu・one は a のまま）。
**表の fwd/back の文法に注意**：「What do {k} do?」は単数・複数が混ざると崩れるので「What is the job of {k}?」＋値を「to …」にし、back は「Which part is used {v}?」。scratchpad の tpl.py のような雑なチェックで「What do a …」「it help」を探す
standard_text は単元の要約＋「(summary of the Texas Essential Knowledge and Skills for Science, Grade 6, 19 TAC §112.26)」、meta は「Free Texas Grade 6 science worksheets on … (TEKS 6.6C): …」。topics.php の topic_defs_science() に新しい slug を ^…$ で足した（classifying-matter・wave-behavior・natural-climate-change・testing-forces は out で直した）
K: sorting-objects rocks-air-and-wind uses-of-rocks-soil-and-water plant-life-cycle ✓／G1: sorting-objects-and-parts-of-a-whole using-heat soil-and-moving-water weather-and-daily-choices using-and-saving-water food-chains animal-bodies-and-life-cycles ✓
G2: pushes-pulls-and-collisions the-sun-the-moon-and-telescopes measuring-weather natural-and-manmade-resources producers-and-consumers plant-parts-and-their-jobs animal-groups-and-life-cycles ✓
G3: solids-liquids-gases-and-changes-of-state forms-of-energy sun-earth-moon-and-the-planets how-soil-forms using-and-conserving-natural-resources migration-hibernation-and-dormancy energy-in-food-chains ✓／G4: classifying-matter-by-properties ✓
G5: mixtures-keep-their-properties testing-forces-with-ramps-and-rockets complete-circuits-and-energy sedimentary-rocks-and-fossil-fuels healthy-ecosystems structures-and-behaviors-for-survival ✓
G6: pure-substances-and-mixtures metals-nonmetals-and-metalloids density net-force-and-unbalanced-forces seasons-and-tides earths-layers levels-of-organization-and-cell-types ✓
G7: solutions-and-dissolving speed-velocity-and-distance-time-graphs newtons-first-law-and-inertia earth-conditions-watersheds-and-oceans classifying-living-things ✓
G8: elements-compounds-and-the-properties-of-water acids-and-bases stars-galaxies-and-the-universe natural-climate-change-and-the-carbon-cycle adaptations-and-survival ✓
Biology: prokaryotes-eukaryotes-and-viruses cell-membrane-transport cell-cycle-regulation-and-cancer mutations-and-molecular-technologies enzymes plant-systems ecological-relationships-and-the-nitrogen-cycle ✓
Chemistry: electron-configurations-and-lewis-structures light-and-emission-spectra naming-compounds-and-writing-formulas percent-composition-and-empirical-formulas gas-laws solutions-and-molarity acids-bases-and-ph ✓
Physics: vectors-and-scalars projectile-and-circular-motion charge-and-electric-circuits work-and-power simple-harmonic-motion wave-behavior-mirrors-and-lenses polarization-and-quantum-applications ✓
Earth Systems Science: formation-of-the-solar-system-and-moon relative-and-radiometric-dating plate-boundaries reading-topographic-and-geologic-maps ocean-circulation atmosphere-layers-and-the-greenhouse-effect weather-systems-and-el-nino extreme-weather-and-its-impacts ✓
US-TX / Science は Kindergarten〜高校 4 科目（250 単元）まで完了。IPC・Astronomy・Aquatic Science は必要なら後で

CH / Naturwissenschaften（Lehrplan 21：1.–6. Klasse は NMG Natur, Mensch, Gesellschaft（NMG.1〜NMG.5）、7.–9. Klasse は NT Natur und Technik（NT.2〜NT.9）。Gymnasium 1.–4. Klasse は Biologie・Chemie・Physik（Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 2024）。1 つの学年ページに科目が並ぶ）— country `ch`、subject `science`（name「Naturwissenschaften」）、grade は数学と同じ（klasse-1〜9・gymnasium-1〜4。Kindergarten はなし）、A4。
生成は `python3 tools/ch_sci.py [学年 [番号…]]`（seed は 140000 + 1000 × n + 番号、n は klasse-N が N、gymnasium-N が 9 + N）。各単元は DE の理科（de_sci の単元：1.–6. Klasse ← DE Klasse 1–6、7.–9. ← 7–9、Gymnasium 1.–4. ← DE 10–13）を新しい seed で作り、ch_common.ch_text でスイス式（ss、小数点、1’000、×（Gymnasium は ·）、スイスの名前、Velo など）にする。
SUB で Deutschland → Schweiz・DWD → MeteoSchweiz・Abitur → Matura など、PATCH で単元の表・正誤の文・FAQ を直す（クロージャの T・TFt・TFf を書き換える）：Abfalltrennung（Altpapier-・PET-・Kehricht-・Grüngutsammlung、Glassammelstelle）、Notruf（Feuerwehr 118・Polizei 117）、Energiestrategie 2050・Kernkraftwerke（Beznau・Gösgen・Leibstadt、Mühleberg 2019 abgeschaltet）。LEAKS（Deutschland・deutsch・Bundesland・Nordsee・Pfand・€・ß・KMK など）が残ると止まる。
standard_code は「NMG.1, NMG.4」「NT.5」（Kompetenzbereich）、Gymnasium は「RLP Physik (Gymnasiale Maturitätsschulen)」、standard_text は DE の要約＋「(Zusammenfassung; Lehrplan 21, Fachbereich Natur und Technik, NT.5 Mechanische und elektrische Phänomene untersuchen)」、domain は Kompetenzbereich の短い名前（Körper und Gesundheit／Tiere, Pflanzen und Lebensräume／Stoffe, Energie und Bewegungen／Phänomene der Natur／Technik、NT は Stoffe／Chemische Reaktionen／Energie／Mechanik und Elektrizität／Sinne und Signale／Körperfunktionen／Fortpflanzung und Entwicklung／Ökosysteme）、Gymnasium は科目名。
standard_url は NMG が ag.lehrplan.ch の Fachbereich NMG の PDF、NT が lehrplan21.ch、Gymnasium が ch_common.STD_URL_GYM。seo_title は「Druck und Auftrieb – Natur und Technik 8. Klasse: Arbeitsblätter mit Lösungen」。core.php の subject_standard()・grade_standard() に ch/science、トピックは topics.php の topic_defs_science_ch()（topic_defs_science_de の ß → ss）
1.–6. Klasse 41・7.–9. Klasse 34・Gymnasium 1.–4. Klasse 47（122 単元）✓
CH / Naturwissenschaften は 1. Klasse〜Gymnasium 4. Klasse まで完了。Kindergarten（NMG、`tools/ch_s0.py`、de_sci.H でスイス式に自前、`python3 tools/ch_sci.py kindergarten`）: tierkinder wo-tiere-wohnen mein-koerper tag-und-nacht das-wetter schwimmen-oder-sinken ✓。フランス語圏（PER）・イタリア語圏は必要なら後で

TR / Fen Bilimleri（Türkiye Yüzyılı Maarif Modeli。3.–8. sınıf は Fen Bilimleri Dersi Öğretim Programı 2024（1 単元 ≒ 1 ünite、大きい ünite は 2 単元に）、9.–12. sınıf は Fizik（2026 DÖP）・Kimya（2025）・Biyoloji（2026 DÖP）。1 つの lise の学年ページに 3 科目が並ぶ（domain が Fizik／Kimya／Biyoloji））— country `tr`、subject `science`（name「Fen Bilimleri」）、grade `N-sinif`、A4。
生成は `python3 tools/tr_sci.py N-sinif [slug|番号…]`（seed は 92000 + 100 × sınıf + 番号）、単元は `tools/tr_f3.py`（3・4）・`tr_f5.py`（5・6）・`tr_f7.py`（7・8）・`tr_l9.py`〜`tr_l12.py` の UNITS(grade)。問題はすべて自前のトルコ語。
tr_sci.H(dom, un, uname, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp, calc=, bank=)：un・uname は ünite 番号と名前（standard_code「FB.5.4 · Işığın Dünyası」「FİZ.11.2 · Elektrik ve Manyetizma」）。表・グループ・正誤は vn_sci と同じ形（「Aşağıdaki eşleştirmelerden hangisi doğrudur?」「Aşağıdakilerden hangisi ‘{g}’ grubundadır?」「… hakkında aşağıdakilerden hangisi doğrudur?」）。
**‘{k}’ の直後に接尾辞を付けない**（「‘{k}’ hangi …?」「Şu durumda … ? ‘{k}’」の形にする）。数・単位の後の接尾辞は固定の文だけ（N’luk・m/s’dir）。先頭の大文字は up1（i → İ）、小文字にするときは i̇ が出ないようにする。数はトルコ式（num：4 けたから 1.000、小数はコンマ、6,02 × 10²³、% は前に「%25」）。g = 10 m/s²（問題文に書く）。title・kb ≤ 60、ks ≤ 150、kb・ks・title・what・faq に < > を書かない（faq の < … > はタグとして消える）。
domain は 3.–8. sınıf が Canlılar ve Yaşam／Madde ve Doğası／Fiziksel Olaylar／Dünya ve Evren／Fen, Çevre ve Sürdürülebilirlik／Bilimin Doğası。standard_url は tymm.meb.gov.tr の 2024programfen345678Onayli.pdf と mufredat.meb.gov.tr の fizikdöp・kimya・biyolojidöp。seo_title は「Basit makineler 8. Sınıf Fen Bilimleri: Çalışma Kâğıdı ve Cevaplı Test」（lise は科目名）。core.php の subject_standard()・grade_standard() に tr/science。
トピックは topics.php の topic_defs_science_tr()（単元 slug を ^(…)$ で列挙、トルコ語の name）。tools/tr_s3.py は算数の 3. sınıf なので理科は tr_f*。容量の確認は scratchpad の tdbg.py（足りないセットとページ上部の長さ）
TR / Fen Bilimleri / 3. Sınıf: bilimsel-kesif-yolculugu canlilar-dunyasina-yolculuk yer-bilimciler-is-basinda maddeyi-taniyalim-karistirip-ayiralim hareketi-kesfediyorum yasamimizi-kolaylastiran-elektrik topragi-taniyorum-tarimi-kesfediyorum canlilarin-yasam-alanlarina-yolculuk ✓
TR / Fen Bilimleri / 4. Sınıf: bilime-yolculuk saglikli-besleniyorum dunyamizi-kesfedelim maddenin-degisimi miknatisi-kesfediyorum enerji-dedektifleri isigin-pesinde surdurulebilir-sehirler-ve-topluluklar ✓
TR / Fen Bilimleri / 5. Sınıf: gokyuzundeki-komsularimiz-ve-biz kuvveti-taniyalim canlilarin-yapisina-yolculuk isigin-dunyasi maddenin-dogasi yasamimizdaki-elektrik surdurulebilir-yasam-ve-geri-donusum ✓
TR / Fen Bilimleri / 6. Sınıf: gunes-sistemi-ve-tutulmalar kuvvetin-etkisinde-hareket canlilarda-ureme-buyume-ve-gelisme denetleyici-ve-duzenleyici-sistemler isigin-yansimasi-ve-renkler maddenin-ayirt-edici-ozellikleri elektrigin-iletimi-ve-direnc surdurulebilir-yasam-ve-etkilesim ✓
TR / Fen Bilimleri / 7. Sınıf: uzay-cagi kuvvet-ve-enerjiyi-kesfedelim sindirim-sistemi dolasim-solunum-ve-bosaltim-sistemleri isigin-kirilmasi-ve-mercekler atomun-yapisi-ve-saf-maddeler karisimlar-ve-ayrilmasi elektriklenme surdurulebilir-yasam-ve-enerji ✓
TR / Fen Bilimleri / 8. Sınıf: mevsimler-ve-iklim basit-makineler dna-ve-genetik-kod kalitim-mutasyon-ve-adaptasyon sesin-dunyasi periyodik-tablo kimyasal-tepkimeler-asitler-ve-bazlar elektrigin-yolculugu surdurulebilir-yasam-ve-madde-donguleri ✓
TR / Fen Bilimleri / 9. Sınıf: fizik-bilimi-ve-kariyer-kesfi nicelikler-ve-vektorler hareket-ve-hareket-turleri basinc-ve-kaldirma-kuvveti isi-ve-sicaklik kimya-hayattir atomdan-periyodik-tabloya kimyasal-baglar molekuller-arasi-etkilesimler-ve-sivilar nanoparcaciklar-ve-surdurulebilirlik biyoloji-ve-bilimsel-arastirma canlilarin-temel-bilesenleri hucre-ve-madde-gecisleri siniflandirma-ve-biyocesitlilik ✓
TR / Fen Bilimleri / 10. Sınıf: sabit-hizli-ve-sabit-ivmeli-hareket is-enerji-ve-guc elektrik-devreleri-ve-ohm-yasasi dalgalar kimyasal-tepkimeler mol-ve-stokiyometri gazlar cozeltiler yesil-kimya-ve-cevre fotosentez-ve-kemosentez sindirim-ve-emilim hucresel-solunum-ve-fermantasyon ekosistem-ekolojisi madde-donguleri-ve-surdurulebilirlik ✓
TR / Fen Bilimleri / 11. Sınıf: serbest-dusme-ve-iki-boyutta-hareket newtonun-hareket-yasalari-ve-surtunme duzgun-cembersel-hareket elektriksel-kuvvet-ve-alan manyetizma-ve-induksiyon aydinlanma-ve-aynalar kirilma-ve-mercekler tepkimelerde-enerji tepkime-hizi kimyasal-denge asit-baz-dengesi-ve-ph cozunurluk-dengesi nanoteknoloji-ve-yesil-hidrojen bitkilerde-tepki sinir-sistemi-ve-duyu-organlari destek-hareket-ve-bagisiklik homeostazi ✓
TR / Fen Bilimleri / 12. Sınıf: tork-ve-denge itme-ve-momentum yay-ve-enerjinin-korunumu kirinim-girisim-ve-elektromanyetik-dalgalar modern-fizik atom-ve-nukleer-fizik redoks-ve-metalik-aktiflik elektrokimyasal-hucreler hibritlesme-ve-molekul-geometrisi hidrokarbonlar fonksiyonel-gruplar nanobilim-ve-surdurulebilir-kimya hucre-bolunmeleri ureme-ve-gelisme nukleik-asitler-ve-gen-ifadesi kalitim biyoteknoloji ✓
TR / Fen Bilimleri は 3. sınıf〜12. sınıf まで完了（111 単元）。1.–2. sınıf は Hayat Bilgisi の中なので作らない

NL / Natuur en techniek（kerndoelen primair onderwijs, SLO）— country `nl`、subject `science`（name「Natuur en techniek」）、grade `groep-3`〜`groep-8`、A4。
生成は `python3 tools/nl_sci.py groep-N [slug|番号…]`（seed は 89600 + 100 × groep + 番号）、単元は `tools/nl_s3.py`（groep 3–5）・`nl_s6.py`（6–8）の UNITS(grade)。問題はすべて自前のオランダ語。
nl_sci.H は vn_sci.H と同じ形（表の 6 番目の要素 False で「Welk paar hoort (NIET) bij elkaar?」を作らない）。グループ名が否定（geen …、minder …、wat … niet）のときは「Welke hoort niet bij de andere drie?」。
**組み合わせの表で、誤答の組が実は正しくなるもの（因果の連鎖、二通りに読める性質、複数のものを食べる動物）を使わない**（tag で誤答を同じ種類の行に絞るか、値を言い換える）。
domain は L Planten en dieren／M Mens en gezondheid／S Materialen en verschijnselen／A Aarde en heelal／T Techniek、standard_code は「Kerndoelen natuur en techniek · Materialen en verschijnselen」。トピックは topics.php の `topic_defs_science_nl()`（単元 slug を ^(…)$ で列挙）。core.php の subject_standard() に nl/science
Groep 3: planten dieren-en-hun-jongen seizoenen-en-weer ✓／Groep 4: lichaam-en-zintuigen materialen magneten ✓／Groep 5: water-ijs-en-waterdamp licht-en-schaduw dieren-in-nederland eenvoudige-machines ✓
Groep 6: voedselketens geluid elektriciteit-en-stroomkringen aarde-zon-en-maan ✓／Groep 7: het-menselijk-lichaam krachten-en-beweging energie-en-duurzaamheid het-zonnestelsel water-in-nederland ✓
Groep 8: voortplanting-en-erfelijkheid stoffen-en-mengsels klimaat-en-milieu techniek-en-uitvindingen fossielen-en-evolutie ✓
Groep 1–2（nl_s0.py）: dieren-om-ons-heen mijn-lichaam het-weer-en-wat-je-aantrekt drijven-zinken-en-magneten ✓
Klas 1–3（onderbouw vo、conceptkerndoelen mens en natuur、nl_sci.STD_URL_VO、domain は Biologie／Natuurkunde／Scheikunde（DOM の BI・NK・SK）、単元は `tools/nl_s9.py` の K1〜K3、calc は c_dichtheid・c_snelheid・c_kracht・c_elektro・c_energie・c_temp・c_atoom・c_massa・c_erf）。core.php の grade_standard() で klas の基準名
Klas 1: cellen-en-de-microscoop ordenen-van-organismen ecosystemen-en-voedselwebben faseovergangen-en-temperatuur massa-volume-en-dichtheid licht-en-spiegels ✓
Klas 2: voeding-en-vertering bloedsomloop-en-ademhaling zintuigen-en-zenuwstelsel krachten-en-beweging elektrische-schakelingen geluid-en-trillingen ✓
Klas 3: erfelijkheid-en-dna evolutie atomen-en-moleculen chemische-reacties energie-en-vermogen snelheid-en-beweging ✓
理科のトピックに waves-and-light（Licht en geluid）を足した（geluid・licht-en-schaduw は energy から移した）
NL / Biologie・Natuurkunde・Scheikunde（bovenbouw havo/vwo、examenprogramma’s。grade `biologie`（sort 12）・`natuurkunde`（13）・`scheikunde`（14）、seed は 89600 + 100 × 12〜14 + 番号）— `python3 tools/nl_sci.py biologie`、単元は `tools/nl_s12.py` の UNITS(grade)（calc は c_erf2・c_eco・c_beweging・c_energie・c_schakeling・c_golf・c_straling・c_cirkel・c_warmte・c_mol・c_ph・c_reactie）。
nl_sci.build は n ≥ 12 で standard_code「Examenprogramma natuurkunde havo/vwo」、standard_url は examenblad.nl の vakpagina（STD_URL_BV）。esc() は「Ijzer」を「IJzer」に直す。表の値が重なるもの（単位の「joule」と「N m」など）は誤答の組が正しくなるので避ける
Biologie: dna-en-eiwitsynthese genetica-en-kruisingen stofwisseling-en-enzymen ecologie-en-populaties homeostase-en-hormonen zenuwstelsel-en-zintuigen afweer-en-immuunsysteem ✓
Natuurkunde: beweging-en-krachten arbeid-en-energie elektrische-schakelingen trillingen-en-golven ioniserende-straling cirkelbeweging-en-gravitatie gassen-en-warmte ✓
Scheikunde: atoombouw-en-periodiek-systeem bindingen-en-stofeigenschappen rekenen-met-de-mol zuren-en-basen redoxreacties reactiesnelheid-en-evenwicht koolstofchemie-en-polymeren ✓
NL / Natuur en techniek は groep 1–2〜bovenbouw havo/vwo まで完了

PL / Przyroda（Podstawa programowa: klasy 1–3 edukacja przyrodnicza、4–6 przyroda、7–8 biologia・chemia・fizyka・geografia（1 つの学年ページに 4 科目、domain が科目名））— country `pl`、subject `science`（name「Przyroda」）、grade `klasa-N`、A4。
生成は `python3 tools/pl_sci.py klasa-N [slug|番号…]`（seed は 90600 + 100 × klasa + 番号）、単元は `tools/pl_s1.py`（1–3）・`pl_s4.py`（4–6）・`pl_s7.py`（7–8）の UNITS(grade)。問題はすべて自前のポーランド語。
pl_sci.H は nl_sci.H と同じ形（「Która para (NIE) pasuje do siebie?」「Co (NIE) należy do grupy „{g}”?」「Które zdanie o %s jest prawdziwe/fałszywe?」の topic は前置格（o substancjach）、計算は calc（g = 10 N/kg と問題文に書く））。表の値は互いに排他的に。kb・ks・title に < を書かない（ok_text が二重の空白で止める）。
standard_code は「Podstawa programowa, przyroda · Substancje i zjawiska」「Podstawa programowa · Biologia」、standard_url は Dz.U. の PDF。トピックは generic の science キー（living-things-and-ecosystems など）に pl の名前（topic_defs_science_pl）。プールの確認は scratchpad の plsdbg.py
Klasa 1: rosliny-i-zwierzeta-wokol-nas pory-roku-i-pogoda moje-cialo-i-zdrowie ✓／Klasa 2: zwierzeta-domowe-i-hodowlane las-i-jego-mieszkancy woda-i-jej-stany ✓／Klasa 3: rozwoj-roslin-i-zwierzat krajobrazy-polski ochrona-srodowiska ✓
Klasa 4: kierunki-i-orientacja-w-terenie pogoda-i-jej-skladniki rosliny-i-zwierzeta-w-srodowisku substancje-i-ich-wlasciwosci czlowiek-i-zdrowie ✓／Klasa 5: ziemia-w-ukladzie-slonecznym krajobrazy-i-mapa-polski ekosystemy-i-lancuchy-pokarmowe sily-i-ruch komorka-i-swiat-organizmow ✓／Klasa 6: elektrycznosc-i-magnetyzm swiatlo-i-dzwiek uklady-narzadow-czlowieka mieszaniny-i-przemiany-substancji klimat-i-ochrona-przyrody ✓
Klasa 7: uklad-pokarmowy-i-odzywianie uklad-krazenia-i-oddechowy uklad-nerwowy-i-zmysly substancje-i-ich-wlasciwosci budowa-atomu-i-uklad-okresowy tlen-wodor-i-powietrze ruch-i-predkosc sily-i-zasady-dynamiki praca-moc-i-energia srodowisko-przyrodnicze-polski ludnosc-i-gospodarka-polski ✓
Klasa 8: genetyka ewolucja-i-ekologia ochrona-przyrody-i-roznorodnosc kwasy-i-wodorotlenki sole-i-reakcje-chemiczne zwiazki-wegla prad-elektryczny drgania-i-fale optyka kontynenty-i-regiony-swiata klimat-i-strefy-swiata ✓
PL / Przyroda / Liceum（zakres podstawowy、liceum-1〜3、sort 9〜11。1 つの学年ページに biologia・chemia・fizyka・geografia）— `python3 tools/pl_sci.py liceum-N`（n = 10 + N、seed は 90600 + 100 × n + 番号）、単元は `tools/pl_sl1.py`〜`pl_sl3.py` の UNITS。standard_code は「Podstawa programowa (liceum, zakres podstawowy) · Chemia」、standard_url は STD_URL_LO、seo「X – chemia, liceum klasa 2: karty pracy z odpowiedziami」
Liceum 1: chemiczne-podstawy-zycia budowa-komorki budowa-atomu-i-uklad-okresowy wiazania-chemiczne kinematyka dynamika-i-zasady-newtona mapa-i-ziemia-we-wszechswiecie atmosfera-i-klimaty-swiata ✓
Liceum 2: metabolizm-enzymy-i-oddychanie dna-kod-genetyczny-i-podzialy-komorki mol-i-stechiometria roztwory-kwasy-zasady-i-ph praca-moc-i-energia grawitacja-i-astronomia litosfera-i-hydrosfera ludnosc-i-urbanizacja ✓
Liceum 3: genetyka-klasyczna-i-dziedziczenie ekologia-ewolucja-i-ochrona-przyrody weglowodory pochodne-weglowodorow-i-zwiazki-w-zywnosci prad-elektryczny-i-magnetyzm fale-swiatlo-i-fizyka-jadrowa rolnictwo-przemysl-i-uslugi srodowisko-i-gospodarka-polski ✓
表の値が重なる組（同じ答えが 2 つの行に当てはまる）は match=False にするか表をグループに替える。逆向きの問題は「Do czego odnosi się opis: {v}?」「Która nazwa pasuje do opisu: {v}?」のように性・数で崩れない形にする
PL / Przyroda は klasy 1–8 と liceum 1–3 まで完了（70 単元）。liceum klasa 4 は zakres rozszerzony だけなので作っていない。

TH / วิทยาศาสตร์（หลักสูตรแกนกลางฯ 2551 ฉบับปรับปรุง 2560 กลุ่มสาระวิทยาศาสตร์และเทคโนโลยี。ป.1–ม.3 は วิทยาศาสตร์、ม.4–6 は ชีววิทยา・เคมี・ฟิสิกส์・โลก ดาราศาสตร์ และอวกาศ（1 つの学年ページに 4 科目、domain が科目名）。単元は สสวท. の教科書の順）— country `th`、subject `science`（name「วิทยาศาสตร์」）、grade は数学と同じ prathom-N・matthayom-N、A4。
生成は `python3 tools/th_sci.py 学年 [slug|番号…]`（seed は 94000 + 100 × n + sort、n は ป.N が N、ม.N が 6 + N）、単元は `tools/th_s1.py`（ป.1–3）・`th_s4.py`（ป.4–6）・`th_s7.py`（ม.1–3）・`th_s10.py`（ม.4–6）の UNITS(grade)。問題はすべて自前のタイ語。
th_sci.H は vn_sci.H と同じ形（「ข้อใดจับคู่ถูกต้อง」「ข้อใดเป็น{g}」「ข้อความใดถูกต้องเกี่ยวกับ…」）。正誤の文は「.」で終えない、二重の空白を書かない（タイ語の区切りは 1 つの空白かカンマ）。大文字小文字だけ違う選択肢（TT と tt）は作らない（言葉で書く）。グループは 2 つ以上 × 5〜7 項目、表の値は互いに排他的に（同じ値が 2 行にあると問題が減る）。
数は 1,000 区切り（th_common.commas）。物理は g = 10 m/s²、気体は STP 22.4 dm³。domain は ป.–ม.3 が L สิ่งมีชีวิต／P สารและพลังงาน（แรง）／E โลกและอวกาศ、ม.4–6 が B ชีววิทยา／C เคมี／F ฟิสิกส์／O โลก ดาราศาสตร์ และอวกาศ。standard_code は「ป.4 · วิทยาศาสตร์ · …」「ม.5 · เคมี」、seo は「… วิทยาศาสตร์ ป.4 – แบบฝึกหัดพร้อมเฉลย」。容量の確認は scratchpad の ths/cap.py
トピックは topics.php の topic_defs_science_th()（単元 slug を ^(…)$ で列挙、タイ語の name）。core.php の subject_standard() に th/science
ป.1: materials-around-us parts-of-our-bodies plants-and-animals-around-us the-sky-and-rocks ✓／ป.2: animal-life-cycles light-and-seeing plant-needs-and-life-cycle properties-of-materials soil ✓／ป.3: electrical-energy forces-and-magnets needs-of-animals-and-humans sun-day-night-and-air ✓
ป.4: flowering-plants-and-classifying-living-things light-and-materials materials-and-states-of-matter moon-and-solar-system vertebrates ✓／ป.5: adaptations-and-food-chains changes-of-matter forces-friction-and-sound stars-and-the-water-cycle ✓／ป.6: eclipses-rocks-and-weather electricity-and-circuits nutrients-and-digestion separating-mixtures ✓
ม.1: cells plant-life-processes pure-substances-and-solutions heat-energy atmosphere-and-weather ✓／ม.2: human-body-systems separation-techniques forces-work-and-energy earth-resources ✓／ม.3: genetics ecosystems chemical-reactions electricity waves-and-light earth-sun-moon-and-space ✓
ม.4: chemistry-of-life-and-cells atoms-and-periodic-table chemical-bonding motion-and-newtons-laws earth-structure-and-plate-tectonics ✓／ม.5: genetics-and-evolution plant-biology moles-and-stoichiometry gases-and-reaction-rates work-energy-momentum-and-waves atmosphere-and-oceans ✓／ม.6: human-systems-and-immunity acids-bases-and-electrochemistry organic-chemistry-and-polymers electricity-magnetism-and-modern-physics stars-galaxies-and-the-universe ✓
TH / วิทยาศาสตร์ は ป.1〜ม.6 まで完了（57 単元）

## 社会（Social Studies）

US / Social Studies（NCSS C3 Framework for Social Studies State Standards 2013）— country `us`、subject `social-studies`（name「Social Studies」、sort 4）、grade `grade-3`〜`grade-8`（sort 3〜8）と高校の科目 `us-history`（9）・`us-government`（10）・`world-history`（11）・`world-geography`（12）・`economics`（13）。gs() は高校の科目名をそのまま。問題はすべて自前の英語。
生成は `python3 tools/us_ss.py <grade> [slug|番号]`（seed は 3100000 + 1000 × GRADES の順番 + sort）。単元は `tools/us_ss_<grade の - を _>.py` の UNITS()、部品は `tools/us_ss_common.py`（unit(dom H/C/G/E, C3 コード, slug, title, short, std, what, kb, ks, think, ex, mist, faq, [3 つの表], 正しい文, [(誤り, 正しくは)], topic, tp)、表は YEARS（年は文字列、同じ年を 2 行に書かない：「Which of these happened in 1774?」が 2 つ正解になる）・WHO・TERM・PLACE、または (名前, rows, fwd, back[, extra]) の自前の表）。
エンジンは tx_own の H を包んだもので、SK が「正解が 4 語以上で誤答の最長の 1.3 倍を超える」問題を捨て、build が assert する（長い正解で答えが分からないように）。表の値の長さはそろえる。fwd の問題文に答えが出ないように（「The War of 1812 began. In what year…」は不可）。
standard_code は「C3 Framework: D2.His.1.6-8」、standard_url は socialstudies.org/standards/c3、domain は History／Civics／Geography／Economics。トピックは topics.php の `topic_defs_social_us()`（history・civics-and-government・geography・economics）、home_text の subject_kind で地球のアイコン
Grade 3: maps-and-globes landforms-and-bodies-of-water communities local-state-and-national-government needs-wants-goods-and-services american-symbols-and-holidays ✓
Grade 4: regions-of-the-united-states states-and-capitals natural-resources-and-the-economy native-american-cultures three-branches-of-government famous-americans ✓
Grade 5: early-civilizations-of-the-americas european-explorers thirteen-colonies road-to-revolution american-revolution the-constitution the-new-nation ✓
Grade 6: early-humans-and-mesopotamia ancient-egypt ancient-india ancient-china ancient-greece ancient-rome ✓
Grade 7: the-islamic-world medieval-africa medieval-china-and-japan medieval-europe mesoamerica-and-the-andes renaissance-and-reformation ✓
Grade 8: the-early-republic the-age-of-jackson westward-expansion sectionalism-and-slavery the-civil-war reconstruction ✓
高校: U.S. History 12・U.S. Government 10・World History 10・World Geography 10・Economics 8 ✓（US Social Studies は 87 単元）

UK / History・Geography（National Curriculum in England: history and geography programmes of study、KS2〜KS3）— country `uk`、subject `history`（sort 5）・`geography`（sort 6）、grade `year-3`〜`year-9`、A4。イギリス式の綴り（civilisation・colour・centre。uk_ss.py が tx_own.BAD を差し替えて米国式を止める）。問題はすべて自前の英語。
生成は `python3 tools/uk_ss.py history|geography year-N [slug|番号]`（seed は 3200000（history）・3300000（geography）+ 1000 × 学年 + sort）。単元は `tools/uk_hi_year_N.py`・`uk_geo_year_N.py` の UNITS()、部品は `tools/uk_ss_common.py`（us_ss の SK・long_ok と同じ長い正解の防止。TERM・WHO・PLACE に WHEN（「When did this happen? {k}.」と「Which of these happened {v}?」、値は「in 1066」「about 3000 BC」）・WHAT・FEATURE（「Which description fits {k}?」「Which of these is {v}?」）、unit は calc=（地図・時差・人口の計算）も渡せる）。
domain は history が British history／Ancient and world history／Local and thematic history、geography が Locational knowledge／Place knowledge／Physical geography／Human geography／Geographical skills and fieldwork。standard_code は「KS3 History: British history」。
表の逆向きの問題（back）で 2 つの行が当てはまらないようにする（「a primary-sector job」が 2 行、「flat land for crops」が 2 行など）。値が重なる表は back=None にする（Jobs and sectors）。トピックは topics.php の `topic_defs_history_uk()`・`topic_defs_geography_uk()`（slug を ^(…)$ で列挙）
History: Year 3 stone-age-britain bronze-and-iron-age-britain ancient-egypt the-first-civilisations／Year 4 the-roman-empire roman-britain anglo-saxons-and-scots／Year 5 vikings-and-anglo-saxons ancient-greece crime-and-punishment-through-time／Year 6 early-islamic-civilisation the-maya the-kingdom-of-benin britain-in-the-second-world-war／Year 7 the-norman-conquest medieval-life-and-the-feudal-system the-medieval-church-and-the-crusades magna-carta-and-the-first-parliaments the-black-death-and-the-peasants-revolt the-hundred-years-war-and-the-wars-of-the-roses／Year 8 the-tudors-and-the-reformation elizabeth-i the-english-civil-war restoration-revolution-and-union the-industrial-revolution the-transatlantic-slave-trade-and-abolition the-british-empire victorian-britain-and-reform／Year 9 the-first-world-war votes-for-women the-rise-of-the-dictators the-second-world-war the-holocaust britain-since-1945 the-end-of-empire the-cold-war ✓
Geography: Year 3 countries-and-cities-of-the-uk compass-points-and-map-symbols volcanoes-and-earthquakes／Year 4 rivers-and-the-water-cycle the-countries-of-europe settlements-and-land-use／Year 5 north-and-south-america biomes-and-climate-zones mountains latitude-longitude-and-time-zones／Year 6 natural-resources-and-energy trade-and-economic-activity food-and-farming／Year 7 ordnance-survey-map-skills weather-and-climate rocks-weathering-and-soils rivers-and-flooding the-geography-of-africa／Year 8 coasts glaciation plate-tectonics population-and-urbanisation the-geography-of-asia／Year 9 ecosystems-and-biomes climate-change development-and-inequality economic-activity-and-globalisation resources-and-sustainability ✓

## 情報（Computing / Computer Science）

教科は uk `computing`（name「Computing」、sort 3）と us `computer-science`（name「Computer Science」、sort 3）。問題はすべて自前の英語。コードは国の試験に合わせる：KS1–2 はブロック（blk）、KS3 は Python（py）、GCSE・A level は OCR Exam Reference Language（erl）、US AP CSP は College Board の疑似コード（csp）、AP CSA は Java（java）。
エンジン：`tools/cs_code.py`（1 つの AST を py・erl・csp・java・blk で表示 html(prog, d) と実行 run(prog, d)）、`tools/cs_common.py`（U(...)・K（P・G・TF・B・F）・build。UK はイギリス式（UK_BAD で米国式の語を止める）、US は us_text で直す。a_an は A・B などの記号の後の and/or を直さない）、
問題関数は `cs_gen.py`（ロボット・繰り返し・変数・分岐・表計算・フローチャート）・`cs_gen2.py`（2 進数・16 進数・単位・画像と音のサイズ・ASCII・RLE・Caesar・論理・パスワード・HTML・データベース）・`cs_gen3.py`（コードのトレース・探索と整列・論理回路）・`cs_gen4.py`（テストデータ・2 次元配列・乱数・型変換・トレース表・ファイル読み込み）・`cs_gen5.py`（A level：2 の補数・浮動小数点・ブール代数・スタックとキュー・LMC・Big O・グラフ（BFS/DFS・Dijkstra）・二分探索木・連結リスト・ハッシュ・再帰・逆ポーランド・正規表現・有限オートマトン・関数型・OOP・Vernam）、
事実の表は `cs_facts.py`（KS1–3）・`cs_facts2.py`（GCSE）・`cs_facts3.py`（A level）、絵は `cs_pics.py`。コードの表示は `<span class='code'>`（ws.css でスマホは横スクロール）。
生成：`python3 tools/uk_cs.py year-N [slug|番号]`（seed は 160000 + 1000 × 学年 + sort、単元は uk_cs_ks1・ks2・ks3・gcse・alevel の UNITS(grade)）。学年を足したら `python3 tools/cs_catalog.py` → build_app_ids.py → check.py。
standard_code は「GCSE 1.2 Memory and storage」「A level 1.4 Boolean algebra」形式、standard_url は GOV.UK の computing programmes of study・GCSE subject content・GCE AS and A level subject content。トピックは topics.php の topic_defs_computing()。
セットの配分は問題関数ごとの問題数（重複なし）を数えてから書く（scratchpad の gpool.py：`python3 gpool.py uk_cs_gcse year-10`）。TF は 1 つの topic で（真＋偽）× 2 問まで、足りないときは topic を変えて 2 つに分ける
UK / Computing は Year 1〜13（KS1・KS2・KS3・GCSE・A level、111 単元）まで完了。

US / Computer Science（CSTA K–12 Computer Science Standards 2017、AP CSP・AP CSA の Course and Exam Description）— grade は kindergarten・grade-1〜grade-8・intro-to-computer-science（sort 9）・ap-computer-science-principles（10）・ap-computer-science-a（11）。
`python3 tools/us_cs.py 学年 [slug|番号]`（seed は 170000 + 1000 × GRADES の順番 + sort）。K–8 は同じ年齢の UK の単元（US Grade N = UK Year N + 1）を us_cs.K8 の表で CSTA コード・分野（AP／DA／CS／NI／IC）付きで使い、cs_common.us_text のあと us_cs.FIX で米国式に（ad・cell phone・curb・store・decimal・NCMEC など）。法律の単元は us_cs.us_law_unit（CFAA・COPPA・FERPA・copyright・fair use）。
Intro は `tools/us_cs_hs.py`（GCSE の単元を uk_cs_gcse._y10("py")・_y11("py") で Python にし、OVR で文を Python 向けに）。AP CSP は `tools/us_cs_csp.py`＋`tools/cs_csp.py`（参照シートの疑似コード、リストは 1 から、ロボット・RANDOM・fault tolerance・speedup）、AP CSA は `tools/us_cs_csa.py`＋`tools/cs_csa.py`（Java、2025 CED の 4 単元：継承なし、テキストファイルあり）。コードの字下げはノーブレークスペース（NB = "\u00a0"）
US / Computer Science は Kindergarten〜AP CSA（124 単元）まで完了。次は他の国の情報

DE / Informatik（Grundsätze und Standards für die Informatik in der Schule, Gesellschaft für Informatik, Sekundarstufe I 2008）— country `de`、subject `informatik`（name「Informatik」、sort 4）、grade `klasse-5`〜`klasse-10`。問題はすべて自前のドイツ語、コードは Python（7 年から）とブロック（5・6 年）。
生成：`python3 tools/de_inf.py klasse-7 [slug|番号]`（seed は 150000 + 100 × Klasse + 番号）。単元は `tools/de_i5.py`（Klasse 5・6）・`de_i7.py`（7・8）・`de_i9.py`（9・10）の UNITS(grade)、`de_inf.I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)`、sets は lambda K（de_sci.K の P・G・TF・F）。問題関数は `tools/de_inf_gen.py`（roboter・reihenfolge(_vor)・block_wenn・bin2dez・dez2bin・hex_q・bin_add・caesar・rle・py_*・logik・bubble・selection・insertion・binaer_suche・sql・stapel・rekursion・zweierkomplement・laufzeit・automat・tabellenkalk）。
domain は I Information und Daten／A Algorithmen／S Sprachen und Automaten／IS Informatiksysteme／G Informatik, Mensch und Gesellschaft、standard_code は「Bildungsstandards Informatik (GI) · Algorithmen」。de_inf.ok_text は英語の語（<b> と „…“ の中は除く）・二重の空白・まっすぐな引用符を止める。
プールが小さい問題関数（wahrheitstabelle 8・laufzeit 11・sql_wahl 11・bildgroesse 13・rekursion 22）は単元の合計で数を超えない。学年を足したら `python3 tools/cs_catalog.py`。トピックは topics.php の `topic_defs_informatik_de()`
DE / Informatik は Klasse 5〜13 まで完了。Oberstufe（Klasse 11–13、GI Bildungsstandards Informatik Sek II 2016、standard_code「Bildungsstandards Informatik Sek II (GI) · …」、seo に (Oberstufe)）は `tools/de_io.py`（自前の問題 oop・vererbung・mergeq・rek2・boole・ieee・baum・graph・dijkstra・rsa・subnetz・joinq・grammatik・asm・halte・komplex。G のグループ名は与格）
Klasse 11: objektorientierte-modellierung vererbung-und-polymorphie effiziente-sortierverfahren rekursive-algorithmen zahlendarstellung-im-computer boolesche-algebra-und-schaltnetze ✓
Klasse 12: abstrakte-datentypen baeume-und-suchbaeume graphen-und-graphenalgorithmen relationale-datenbanken-und-sql netzwerke-und-protokolle kryptologie-und-rsa ✓
Klasse 13: formale-sprachen-und-grammatiken endliche-automaten-und-kellerautomaten berechenbarkeit-und-komplexitaet rechnerarchitektur-und-maschinensprache softwareentwicklung-und-projekte informatik-und-gesellschaft ✓

IN / Computer Science（CBSE Computer Science (083), Senior Secondary 2025-26）— country `in`、subject `computer-science`（name「Computer Science」、sort 3）、grade `class-11`・`class-12`。Python。イギリス式の綴り（in_cs.BAD は math を許す：Python のモジュール名）。
生成：`python3 tools/in_cs.py class-11 [slug|番号]`（seed は 180000 + 1000 × Class + sort）。単元は `tools/in_cs_units.py` の UNITS(grade) → [(U, CBSE の Unit キー, 要約)]、自前の問題関数は `tools/in_cs_gen.py`（octal・py_string・py_list・py_tuple・py_dict・py_loop・py_func・py_module・py_except・py_file・py_stack・sql_agg・sql_where・rel_terms・net_calc・ident）、ほかは cs_gen2・cs_gen3（"py"）・cs_gen5。
standard_code は「Class 11, Unit II: Computational Thinking and Programming – 1」、1 KB = 1024 bytes（CBSE）。cs_common.build は cfg の bad で禁止語の正規表現を替えられる
IN / Computer Science は Class 11・12（26 単元）まで完了。
IN / Computer Applications（CBSE 165）Class 9–10：`python3 tools/in_cs9.py class-9`（seed は 180000 + 1000 × Class + sort）。in_cs9.ROWS で KS3・GCSE の単元（Python）と自前の単元（in_cs9_gen：za_cs の internet・emerge・ecom をインド向け（UPI・1930）、indian-it-law-and-cyber-ethics（IT Act 2000・DPDP Act 2023・Copyright Act 1957・CERT-In））を並べる。domain は CBSE 165 の Unit（Basics of IT／Cyber Safety／Office Tools／Networking／HTML／Cyber Ethics／Lab Exercises (Python)）。Class 9 12・Class 10 11 単元 ✓

FR / Informatique（SNT : programme de seconde, BO spécial n° 1 du 22 janvier 2019；NSI : spécialité de première (même BO) et de terminale (BO spécial n° 8 du 25 juillet 2019)）— country `fr`、subject `informatique`（name「Informatique」、sort 4）、grade `seconde`（SNT）・`premiere`・`terminale`（NSI）。問題はすべて自前のフランス語、コードは Python。
生成：`python3 tools/fr_inf.py premiere [slug|番号]`（seed は 190000 + 1000 × n + 番号、n は 10〜12）。単元は `tools/fr_i10.py`・`fr_i11.py`・`fr_i12.py` の UNITS()、`fr_inf.I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)`（sets は lambda K、K は fr_sci.K）。問題関数は `tools/fr_inf_gen.py`（Python のコードは exec して答えを出す：pyout・pynum。bases・complement2・texte・booleen・porte・affect・boucle・condition・tableau・tuple_dico・fonction・chaine・tri_insertion・tri_selection・dichotomie・glouton・knn・table_donnees・ip_reseau・debit・image・graphe・pile_file・recursif・arbre・sql・ordonnancement・rip・cesar・xor・tri_fusion・prog_dyn・occurrences・poo）。
TF は 1 つの topic で 20 問作ると足りないので 10 + 10 に分ける。standard_code は「Programme de SNT · Internet」「Spécialité NSI de première · Algorithmique」。トピックは topics.php の `topic_defs_informatique_fr()`、MQ_TOPIC_FIELD にも入れた
FR / Informatique は seconde（SNT 8）・première（NSI 14）・terminale（NSI 12）の 34 単元まで完了。
FR / Informatique / collège（6e〜3e、grade 6e・5e・4e・3e、n = 6〜9）：`python3 tools/fr_inf.py 5e`。単元は `tools/fr_icol.py` の U6〜U9（GR の 4 つ目は「fr_icol:U6」）、Scratch の問題は `tools/fr_icol_gen.py`（ブロックはフランス語の Scratch 3 の文：quand le drapeau vert est cliqué・répéter・si … alors・mettre … à・ajouter … à、負の数は f()・p()）、3e の Python は fr_inf_gen。domain は AP Algorithmique et programmation（programmes de mathématiques et de technologie、standard_url は BO cycle 3 / cycle 4）と CRCN の ID・EN・PS・CO（standard_url は eduscol の compétences numériques）。fp が ? ! : ; の前に NBSP を入れるので、パスワードなどの答えにこれらを使わない。「 .mp3」のような空白＋点は ok_text が止める。6e〜4e 7 単元・3e 6 単元 ✓

IT / Informatica（Indicazioni nazionali per i licei, DM 211/2010：liceo scientifico, opzione scienze applicate, Informatica）— country `it`、subject `informatica`（name「Informatica」、sort 4）、grade `prima-liceo`〜`quinta-liceo`。問題はすべて自前のイタリア語、コードは Python。
生成：`python3 tools/it_inf.py terza-liceo [slug|番号]`（seed は 200000 + 1000 × n + 番号、n は prima-liceo 9 … quinta-liceo 13）。単元は `tools/it_i1.py`（prima・seconda）・`it_i3.py`（terza・quarta）・`it_i5.py`（quinta）の UNITS(grade)、`it_inf.I(dom, slug, …, sets)`（sets は lambda K、K は it_sci.K）。
it_inf.esc は <span class='code'> の外だけ it_sci.esc（前置詞＋冠詞の縮約）をかけ、' と " は &#39; &quot; に。問題関数は `tools/it_inf_gen.py`（Python は実行して答えを出す：basi・somma_bin・complemento2・testo・immagine・unita・rle・booleano・porta・assegna・ciclo・selezione・lista・dizionario・funzione・stringa・ord_insertion・ord_selection・bubble・ricerca_bin・complessita・foglio・ip・velocita・pila_coda・ricorsione・oggetti・sql・cesare・xor・merge・turing・bisezione・passi_bisezione・errori・trapezi）。
プールが小さい問題関数（passi_bisezione 9・immagine 16・porta 24・complessita 22・selezione 31・trapezi 34・bisezione 36・testo 45）は単元の合計で数を超えない。domain は DM 211 の 8 分野（AC Architettura dei computer／SO Sistemi operativi／AL Algoritmi e linguaggi di programmazione／DE Elaborazione digitale dei documenti／RC Reti di computer／IS Struttura di Internet e servizi／CS Computazione, calcolo numerico e simulazione／BD Basi di dati）、standard_code は「Indicazioni nazionali per i licei · Informatica (opzione scienze applicate) · Basi di dati」。
トピックは topics.php の `topic_defs_informatica_it()`、MQ_TOPIC_FIELD にも入れた。学年を足したら `python3 tools/cs_catalog.py`
IT / Informatica は prima〜quinta liceo（31 単元）まで完了

CA-ON / Computer Studies（The Ontario Curriculum：Grade 10 は ICD2O Digital Technology and Innovations in the Changing World（2022）、Grade 11 は ICS3U、Grade 12 は ICS4U（Computer Studies, Grades 10 to 12, 2008））— country `ca-on`、subject `computer-science`（name「Computer Studies」、sort 3）、grade `grade-10`〜`grade-12`。Python。
生成：`python3 tools/ca_cs.py grade-11 [slug|番号]`（seed は 210000 + 1000 × grade + sort）。単元は ca_cs.ROWS（UK の GCSE・A level の単元を Python で使い、GCSE は us_cs_hs.OVR、A level の OOP・Boolean algebra は OVR_A で文を直す。法律は自前の law_unit（Criminal Code・PIPEDA・Copyright Act と fair dealing・CASL・AODA））。
ca_cs.fix：カナダ式（-ize、program、math、students、decimal、postal code、garbage）と、cs_gen5 の OCR 疑似コード（function … endfunction、class … endclass、private、new、MOD、DIV）を code span の中で Python に直す（erl_py）。standard_code は「ICS3U, Strand A: Programming Concepts and Skills」、domain は strand 名。トピックは topic_defs_computing
CA-ON / Computer Studies は Grade 10〜12（34 単元）まで完了

BR / Computação（BNCC Computação：complemento à BNCC, Parecer CNE/CEB nº 2/2022, Resolução CNE/CEB nº 1/2022。EF06CO01〜EF09CO10 と EM13CO01〜EM13CO26。EM は学年に分かれていないので一般的な順で 1ª〜3ª série に分ける）— country `br`、subject `computacao`（name「Computação」、sort 4）、grade `6-ano`〜`9-ano`・`1-serie`〜`3-serie`。問題はすべて自前のポルトガル語、コードは Python。
生成：`python3 tools/br_inf.py 8-ano [slug|番号]`（seed は 220000 + 1000 × n + 番号、n は 6〜12）。単元は `tools/br_i6.py`（6º・7º）・`br_i8.py`（8º・9º）・`br_iem.py`（1ª〜3ª série）の UNITS(grade)、`br_inf.I(dom, slug, codes, title, short, std, what, kb, ks, think, ex, mist, faq, sets)`（dom は eixo：PC Pensamento computacional／MD Mundo digital／CD Cultura digital、codes は BNCC のコード、sets は lambda K（br_sci.K、P の説明は「“{k}”: {v}」））。表だけの単元は br_iem.std(K, 表, グループ, 正誤, topic1, topic2)。
問題関数は `tools/br_inf_gen.py`（Python は実行して答えを出す：bases・soma_bin・texto・imagem・unidades・rle・complemento2・booleano・porta・atribui・tipos・laco・selecao・lista・registro・funcao・texto_py・depura（どの行が誤りか）・insercao・selecao_ord・bolha・busca・complexidade・recursao・pilha_fila・grafo・arvore・automato・ip・velocidade・pacotes・planilha（=SOMA、=CONT.SE）・sql・estatistica・cesar・xor・senha・paralelo・robo・sensor・acuracia・vizinho・simula・ordem_superior・objetos・merge）。数は 1.000（4 けたから点）、100 万以上の整数も正確に（nq）。
standard_code は「BNCC Computação · EF08CO01」、standard_url は gov.br の BNCC Computação 付属文書 PDF。br_sci.ok_text を code・table の外にかけるので、文に「 !」「 :」や二重の空白を書かない（コードの字下げはノーブレークスペース）。トピックは topics.php の `topic_defs_computacao_br()`、MQ_TOPIC_FIELD にも入れた
BR / Computação は 6º ano〜3ª série（43 単元）まで完了。
BR / Computação / 1º〜5º ano（EF01CO01〜EF05CO11、profez.com.br で各学年のコードを確認）— 単元は `tools/br_i1.py`（コードなし：setas na malha・código secreto A = 1・repita N vezes・enquanto・matriz B3・registro・cartões binários・RGB・listas・grafos・NÃO/E/OU・seleção。std() で 5 セット）、br_inf.GR に 1-ano〜5-ano、I() の正規表現は EF0[1-9]CO。数え方は quant()（Quantas palmas／Quantos pulos）
1º: organizar-objetos-e-padroes sequencias-do-dia-a-dia informacao-e-codigos tecnologias-ao-nosso-redor seguranca-e-cuidados-com-a-tecnologia ✓／2º: modelos-e-atributos algoritmos-com-repeticao instrucoes-de-maquina hardware-e-software tecnologia-no-cotidiano-e-seguranca ✓／3º: verdadeiro-ou-falso repeticoes-com-condicao decomposicao dados-e-informacao dispositivos-de-entrada-e-saida navegadores-e-busca dados-pessoais-na-internet ✓／4º: matrizes-e-coordenadas registros repeticoes-aninhadas codigo-binario pixels-e-cores criando-conteudo-digital etica-e-informacao-confiavel ✓／5º: listas grafos logica-nao-e-ou algoritmos-com-selecao componentes-do-computador armazenamento-e-sistema-operacional informacao-confiavel-e-direitos-autorais tecnologia-trabalho-e-sociedade ✓

AU / Digital Technologies（Australian Curriculum v9.0, Technologies: Digital Technologies F–10）— country `au`、subject `digital-technologies`（name「Digital Technologies」、sort 3）、grade `foundation`・`year-1`〜`year-10`。
生成：`python3 tools/au_cs.py year-5 [slug|番号]`（seed は 230000 + 1000 × 学年（foundation 0）+ sort）。AU Year N = UK Year N + 1 の UK の単元を au_cs.ROWS の表で v9 のコード（AC9TDI6K04 など）・sub-strand（Digital systems／Data representation／Acquiring, managing and analysing data／Investigating and defining／Generating and designing／Producing and implementing／Evaluating／Collaborating and managing／Privacy and security）付きで使う。
Year 5–6 は visual programs なので Python の単元は Year 7 から。Year 9–10 は GCSE の単元（Python、us_cs_hs.OVR）と A level の OOP（ca_cs.OVR_A・erl_py）。法律は自前の law_unit（Criminal Code Act 1995・Privacy Act 1988 と Australian Privacy Principles・Copyright Act 1968 と fair dealing・Spam Act 2003・Online Safety Act 2021 と eSafety Commissioner）。au_cs.fix でオーストラリア式（-ise、students、decimal、$・c、postcode は 4 桁）
AU / Digital Technologies は Foundation〜Year 10（81 単元）まで完了

KR / 정보（2022 개정 정보과 교육과정。초등 5·6학년은 실과의 ‘디지털 사회와 인공지능’ 영역（SW·AI 교육）、중학교 정보は学校で 1~2 学年に学ぶ内容を중1〜3 に分けた、고등학교 정보 [12정01]〜[12정05]）— country `kr`、subject `informatics`（name「정보」、sort 4）、grade `grade-5`〜`grade-9`・`high-school`（name「고등학교」、sort 10）。問題はすべて自前の韓国語、コードはブロック（초등、`[3번 반복하기]` の形）と Python（중・고）。
生成：`python3 tools/kr_inf.py grade-7 [slug|番号]`（seed は 240000 + 1000 × n + 番号、n は grade-N が N、high-school が 10）。単元は `tools/kr_i5.py`（5·6학년）・`kr_i7.py`（중학교）・`kr_ih.py`（고등학교）の UNITS(grade)、表・正誤の文は `tools/kr_i_data.py`（VQ・VB・TF(K, (正しい文, [(まちがい, 正しくは)]), topic)。TF の文は「…니다.」で終える）、問題関数は `tools/kr_inf_gen.py`（robot・block_loop・block_if・seq_order（초등）、bases・bin_add・text_code・image・sound・units・rle・compress・comp2、boolean・gate、assign・types・io_conv・loop・select・grade_if・listq・matrix・dictq・func・stringq・debug・objects・recursion・stack_queue、search・bubble・selection_sort・insertion・merge・complexity、ip・speed・packets、sheet・stats・table_count、caesar・xor・password、sensor・iot、accuracy・knn・ml_kind・regress・simulate）。
kr_inf.fix がコードと表の外だけ kr_common.tidy・kr_sci.fix_josa をかける（数字の後の助詞は自動）。**英字・語の直後に助詞を書かない**（「<b>%s</b>를」ではなく josa(x, "은/는") か「평문이 <b>…</b>입니다」の形）。domain は 컴퓨팅 시스템／데이터／알고리즘과 프로그래밍／인공지능／디지털 문화、standard_code は「중학교 정보 · 데이터」「초등학교 실과 · 디지털 사회와 인공지능 · …」。
トピックは topics.php の `topic_defs_informatics_kr()`（algorithms-and-programs・computing-systems・data-and-information・artificial-intelligence・digital-culture。単元 slug を ^(…)$ で列挙）、MQ_TOPIC_FIELD にも入れた。学年を足したら `python3 tools/cs_catalog.py`、`python3 tools/build_cjk_font.py`
KR / 정보 は초등 5학년〜고등학교（45 単元）まで完了。
KR / 정보 / 선택 과목：인공지능 기초（grade `ai-basics`、sort 11）・데이터 과학（`data-science`、sort 12）— `tools/kr_ihx.py`（bfs_dfs・tree_size・rule_infer・perceptron・prec_rec・stat_desc・outlier・missing・corr・chart・linfit と表）、kr_inf.GR に追加、standard_code「고등학교 인공지능 기초 · 인공지능」、seo「… | 고등학교 인공지능 기초 학습지 (정답 포함)」、core.php の gs() は科目名だけ
ai-basics: ai-and-intelligent-agents search-and-problem-solving knowledge-representation-and-reasoning machine-learning-basics model-evaluation neural-networks-and-deep-learning ai-ethics-and-society ✓
data-science: data-collection-and-types data-cleaning descriptive-statistics data-visualization correlation-and-regression data-analysis-with-tables data-ethics-and-privacy ✓

ES / Tecnología y Digitalización（LOMLOE, Real Decreto 217/2022：1.º〜3.º ESO は Tecnología y Digitalización の情報の部分（saberes básicos A〜E）、4.º ESO は Digitalización（bloques A〜D））— country `es`、subject `tecnologia-y-digitalizacion`（name「Tecnología y Digitalización」、sort 4）、grade `1-eso`〜`4-eso`。問題はすべて自前のスペイン語、コードは Python。
生成：`python3 tools/es_inf.py 3-eso [slug|番号]`（seed は 250000 + 1000 × curso + sort）。単元は `tools/es_i1.py`（1.º・2.º）・`es_i3.py`（3.º）・`es_i4.py`（4.º）の UNITS(grade)、`es_inf.I(dom, slug, …, sets)`（dom は C・D・E・B（1.º〜3.º）と DA・DB・DC・DD（4.º）、sets は lambda K、K は es_sci.K（P の説明は「«{k}»: {v}」））。表だけの単元は es_i4.std(K, 表, グループ, 正誤, topic1, topic2)。
問題関数は `tools/es_inf_gen.py`（br_inf_gen のスペイン語版。Python は実行して答えを出す。数は 4 けたはそのまま・5 けた以上はノーブレークスペース（mil）、割り算は「 : 」、表計算は =SUMA・=MAX・=CONTAR.SI(…;…)、SQL は Alumno(nombre, grupo, nota)、お金・法律はスペイン（DNI、RGPD・LOPDGDD、AEPD、INCIBE の 017、punto limpio、14 歳の consentimiento digital））。
es_inf.ok_text は es_sci.ok_text を code・table の外にかけ、factorial の「6!」は数えない。standard_code は「LOMLOE ESO · Digitalización · Seguridad y bienestar digital」、standard_url は BOE-A-2022-4975。
トピックは topics.php の `topic_defs_tecnologia_es()`（programacion-y-algoritmos・datos-e-inteligencia-artificial・redes-e-internet・seguridad-y-privacidad・ciudadania-digital、単元 slug を ^(…)$ で列挙）、MQ_TOPIC_FIELD にも入れた
1.º ESO: tipos-de-datos-entradas-y-salidas algoritmos-secuencia-seleccion-y-repeticion descomposicion-y-generalizacion almacenamiento-y-compresion-de-datos transmision-de-datos-en-paquetes etica-y-sostenibilidad-digital ✓
2.º ESO: listas-y-diccionarios depuracion-de-programas grafos funciones-y-reutilizacion protocolos-de-red ciudadania-en-las-redes-sociales residuos-electronicos-y-creacion-digital ✓
3.º ESO: recursividad busqueda-y-ordenacion estructuras-de-datos arboles-y-grafos modelizacion-y-simulacion robotica paralelismo-y-sistemas-distribuidos como-funciona-internet datos-personales-y-seguridad uso-critico-de-los-medios-digitales ✓
4.º ESO（Digitalización）: redes-de-ordenadores experiencia-de-usuario bases-de-datos-y-hojas-de-calculo autoria-y-calidad-de-la-informacion proyectos-colaborativos-y-comunicacion-digital ciberseguridad-y-malware criptografia seguridad-y-privacidad bienestar-digital-y-comunidades-en-linea inteligencia-artificial tecnologia-digital-y-sociedad derechos-digitales-y-legislacion tecnologias-digitales-y-mundo-laboral ✓
ES / Tecnología y Digitalización は 1.º〜4.º ESO（36 単元）まで完了。Bachillerato（Tecnología e Ingeniería）は情報ではないので作らない。es_inf_gen の問題関数は ar（Argentina）の情報にも使える

MX / Cultura Digital（MCCEMS の recurso sociocognitivo Cultura Digital I・II・III、progresiones de aprendizaje SEP 2023。bachillerato の 1.er〜3.er semestre）— country `mx`、subject `cultura-digital`（name「Cultura Digital」、sort 4）、grade `cultura-digital-1`〜`-3`（name「Cultura Digital I」…、sort 10〜12、unit.php で 15〜17 歳、core.php の gs() は科目名だけ）。
生成：`python3 tools/mx_inf.py cultura-digital-2 [slug|番号]`（seed は 260000 + 1000 × n + sort）。単元は España の es_i1・es_i3・es_i4 の単元を mx_inf.GRADES の表で並べ直して使う（slug も同じ。redes-de-ordenadores だけ redes-de-computadoras）。
categoría は CI Ciudadanía digital／CC Comunicación y colaboración／PA Pensamiento algorítmico／CR Creatividad digital、standard_code は「MCCEMS · Cultura Digital I · Ciudadanía digital」、standard_url は Progresiones de aprendizaje - Cultura Digital の PDF。
直し方（mx_inf.conv）：コード・表の中は人名と都市名だけ（Lucía → Ximena など。答えがずれないように）、ほかの文は MXR（ordenador → computadora、bulo → noticia falsa、ultrafalso → deepfake、vídeo → video、DNI → CURP、punto limpio → centro de acopio、017 de INCIBE → 088・Policía Cibernética、CONTAR.SI の「;」→「,」）→ mx_common.mx_text。2 進数は mask してから直す（1011 が「1 011」にならないように）。
España の法律・機関の表は patch() でメキシコのものに（Ley Federal de Protección de Datos Personales en Posesión de los Particulares、derechos ARCO、aviso de privacidad、Ley Federal del Derecho de Autor、Ley Olimpia、dominio público は死後 100 年）、単元の文は OV で上書き。MX_LEAKS（語頭の一致）が残る問題は作り直し、単元の文に残ると止まる
Cultura Digital I: etica-y-sostenibilidad-digital ciudadania-en-las-redes-sociales datos-personales-y-seguridad ciberseguridad-y-malware bienestar-digital-y-comunidades-en-linea derechos-digitales-y-legislacion uso-critico-de-los-medios-digitales autoria-y-calidad-de-la-informacion proyectos-colaborativos-y-comunicacion-digital almacenamiento-y-compresion-de-datos como-funciona-internet transmision-de-datos-en-paquetes ✓
Cultura Digital II: tipos-de-datos-entradas-y-salidas algoritmos-secuencia-seleccion-y-repeticion descomposicion-y-generalizacion listas-y-diccionarios funciones-y-reutilizacion depuracion-de-programas grafos recursividad busqueda-y-ordenacion estructuras-de-datos arboles-y-grafos ✓
Cultura Digital III: bases-de-datos-y-hojas-de-calculo modelizacion-y-simulacion robotica inteligencia-artificial redes-de-computadoras protocolos-de-red paralelismo-y-sistemas-distribuidos criptografia experiencia-de-usuario residuos-electronicos-y-creacion-digital seguridad-y-privacidad tecnologia-digital-y-sociedad tecnologias-digitales-y-mundo-laboral ✓
トピックは topic_defs_cultura_digital_mx()（topic_defs_tecnologia_es の写しに redes-de-computadoras とメキシコ向けの blurb）。es_i*.py・es_inf_gen.py を直したら mx_inf.py も実行する。secundaria（Tecnología）は情報だけの科目ではないので作らない

AR / Educación Digital（NAP de Educación Digital, Programación y Robótica, Res. CFE 343/18、secundaria）— country `ar`、subject `educacion-digital`（name「Educación Digital」、sort 4）、grade `1-ano`〜`4-ano`（1〜3 は ciclo básico、4 は ciclo orientado）。
生成：`python3 tools/ar_inf.py 2-ano [slug|番号]`（seed は 270000 + 1000 × año + sort）。España の es_i1・es_i3・es_i4 の単元をそのまま学年に対応させる（1-eso → 1-ano … 4-eso → 4-ano、redes-de-ordenadores → redes-de-computadoras）。
直し方（ar_inf.conv）：コード・表の中は人名と都市名だけ、ほかの文は ARR（ordenador の冠詞と性、bulo → noticia falsa、vídeo → video、tres en raya → ta-te-ti）と VOS（voseo を句ごとに。ar_common._vos は 3 人称の «reduce»・«Simplifica» まで変えるので ar_inf の中では単語だけの _vos に差し替える）→ ar_common.apply。
España の法律・機関の表は patch() でアルゼンチンのものに（Ley 25.326 de Protección de los Datos Personales と hábeas data、AAIP、Ley 11.723、Ley 26.388 delitos informáticos、Ley 26.904 grooming、Ley Olimpia 27.736、Ley 27.078 Argentina Digital（neutralidad de la red）、Línea 102、UFECI、dominio público は死後 70 年）、単元の文は OV。DNI はアルゼンチンにもあるのでそのまま。
standard_code は「NAP Educación Digital, Programación y Robótica · secundaria, ciclo básico · …」、standard_url は NAP EDPR の PDF。トピックは topic_defs_educacion_digital_ar()（topic_defs_tecnologia_es の写し）。es_i*.py・es_inf_gen.py を直したら ar_inf.py も実行する
AR / Educación Digital は 1.er〜4.º año（36 単元）まで完了

ID / Informatika（Capaian Pembelajaran Informatika, Kurikulum Merdeka, BSKAP No. 046/H/KR/2025：kelas 7–9 は Fase D、kelas 10 は Fase E。Fase F（kelas 11–12）は選択科目なので作らない）— country `id`、subject `informatika`（name「Informatika」、sort 4）、grade `kelas-7`〜`kelas-10`。問題はすべて自前のインドネシア語、コードは Python。
生成：`python3 tools/id_inf.py kelas-8 [slug|番号]`（seed は 280000 + 1000 × kelas + sort）。単元は `tools/id_i7.py`（kelas 7・8）・`id_i9.py`（kelas 9・10）の UNITS(grade)、`id_inf.I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)`（dom は CP の elemen：BK・TIK・SK・JKI・AD・AP・DSI・PLB、sets は lambda K（id_sci.K、P の説明は「‘{k}’: {v}」））。
問題関数は `tools/id_inf_gen.py`（es_inf_gen のインドネシア語版。数は 1.000（点）、小数はコンマ、Python は実行して答えを出す。表計算は =SUM・=COUNTIF(…;…)・=AVERAGE、SQL は Siswa(nama, kelas, nilai)、法律は UU PDP 27/2022・UU ITE・UU Hak Cipta 28/2014・Komdigi・BSSN）。
id_inf.ok_text は id_sci.ok_text を code・table の外にかける（「 .docx」のような拡張子は可）。standard_code は「Capaian Pembelajaran Informatika · Fase D · Algoritma dan Pemrograman」。トピックは topics.php の `topic_defs_informatika_id()`（単元 slug を ^(…)$ で列挙）、MQ_TOPIC_FIELD にも入れた
Kelas 7: berpikir-komputasional teknologi-informasi-dan-komunikasi sistem-komputer jaringan-komputer-dan-internet analisis-data algoritma-dan-pemrograman tipe-data-variabel-dan-masukan-keluaran representasi-data-digital dampak-sosial-informatika ✓
Kelas 8: graf kompresi-dan-media-digital gerbang-logika protokol-dan-alamat-ip pengolahan-data-dan-statistik list-dan-dictionary fungsi-dan-modularisasi debugging pelindungan-data-pribadi ✓
Kelas 9: pencarian-dan-pengurutan stack-dan-queue pohon-dan-graf rekursi pemodelan-dan-simulasi robotika-dan-sensor komputasi-paralel-dan-terdistribusi cara-kerja-internet literasi-digital-dan-hoaks ✓
Kelas 10: basis-data-dan-sql keamanan-siber-dan-malware kriptografi kompleksitas-algoritma bilangan-biner-dan-komplemen-dua automata-dan-logika kecerdasan-artifisial hukum-dan-etika-digital proyek-dan-karier-informatika ✓
ID / Informatika は Kelas 7〜12（50 単元）まで完了。Kelas 11–12（Fase F）は `tools/id_i11.py`（自前の問題 `tools/id_inf_gen2.py`：oop・strategi（greedy・brute force・merge・knapsack）・jadwal（FCFS・SJF・Round Robin）・telusur（BFS/DFS）・dijkstra・sql_join・hashq・arsitektur・bersih・subnet）、id_inf.GR に kelas-11・12
Kelas 11: pemrograman-berorientasi-objek strategi-algoritmik penelusuran-graf-dan-jalur-terpendek arsitektur-komputer sistem-operasi-dan-penjadwalan protokol-jaringan-dan-subnetting pembersihan-dan-visualisasi-data rekayasa-perangkat-lunak ✓
Kelas 12: basis-data-relasional pengembangan-web pembelajaran-mesin keamanan-informasi komputasi-awan-dan-iot lisensi-dan-hak-kekayaan-intelektual ✓

TR / Bilişim Teknolojileri ve Yazılım（Türkiye Yüzyılı Maarif Modeli, Bilişim Teknolojileri ve Yazılım Dersi Öğretim Programı (5 ve 6. Sınıflar), 2025。zorunlu ders は 5・6. sınıf だけ）— country `tr`、subject `bilisim`（name「Bilişim Teknolojileri ve Yazılım」、sort 4）、grade `5-sinif`・`6-sinif`。問題はすべて自前のトルコ語、コードはブロック（[3 kez tekrarla]・[eğer … ise]・puanı 2 değiştir。DÖP のとおり blok tabanlı）。
生成：`python3 tools/tr_inf.py 5-sinif [slug|numara]`（seed は 290000 + 1000 × sınıf + sort）。単元は `tools/tr_i5.py` の UNITS(grade)、`tr_inf.I(tema, kodlar, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)`（tema は programın 6 teması 1〜6、kodlar は ["6.1", "6.2"] → standard_code「BTY.5.6.1, BTY.5.6.2 · Yazılım Tasarımı ve Programlama」、domain は tema 名。sets は lambda K（tr_sci.K、P の説明は「‘{k}’: {v}」））。
問題関数は `tools/tr_inf_gen.py`（robot・block_loop・block_if・degisken・seq_order・block_debug・search、birimler・resim・rle・ses（ses boyutu・fps・MB）、tablo（=TOPLA・=MAK・=MİN・=ORTALAMA・=EĞERSAY(A1:A4;">10")・$ ile sabitleme）、hiz・paket、sifre（PIN・parola・Sezar）、dogruluk・komsu・ogrenme・sensor）。数は 1.000（点）、変数・数の直後に接尾辞を付けない。standard_url は mufredat.meb.gov.tr の bilişim döp PDF。
トピックは topics.php の `topic_defs_bilisim_tr()`（algoritma-ve-programlama・bilgisayar-sistemleri-ve-dijital-urunler・veri-ve-yapay-zeka・aglar-ve-iletisim（2 単元、非公開）・bilisim-etigi-ve-guvenlik）、MQ_TOPIC_FIELD にも入れた
5. Sınıf: bilisim-teknolojileri-ve-gunluk-yasam dijital-vatandaslik bilgisayar-sistemlerinin-bilesenleri dosya-ve-klasor-yonetimi gorsel-tasarim-ve-resim-dosyalari kelime-islemci-ve-sunum-programlari bilgisayar-aglari-ve-internet bilisim-etigi-ve-gizlilik yapay-zeka-uygulamalari algoritma-ve-hata-ayiklama blok-tabanli-programlama ✓
6. Sınıf: yenilikci-bilisim-teknolojileri elektronik-tablolar ses-ve-video-dosyalari internette-arama-ve-iletisim siber-guvenlik-ve-siber-suclar telif-hakki-ve-lisanslar yapay-zeka-araclari-ve-modeller blok-tabanli-yazilim-gelistirme yapay-zeka-destekli-urun-gelistirme ✓
TR / Bilişim は 5〜8. sınıf まで完了。7–8. sınıf（seçmeli ders、5–6 の temas の上に。standard_code「Seçmeli Bilişim Teknolojileri ve Yazılım (7 ve 8. sınıf) · tema」、codes は空）は `tools/tr_i7.py`（Python：py_temel・py_kosul・py_dongu・py_liste・py_fonk・py_hata、arama・siralama）: 7: python-ile-programlamaya-giris kosul-ve-dongu-yapilari algoritma-ve-hata-ayiklama robotik-kodlama elektronik-tablolarla-veri-analizi siber-guvenlik-ve-dijital-ayak-izi ✓／8: listeler-ve-fonksiyonlar arama-ve-siralama-algoritmalari yapay-zeka-ve-makine-ogrenmesi nesnelerin-interneti-ve-akilli-sistemler internet-ve-aglarin-calismasi bilisim-meslekleri-ve-proje-gelistirme ✓

CH / Informatik（Lehrplan 21, Modullehrplan Medien und Informatik（MI.1 Medien, MI.2 Informatik）: 5.–9. Klasse；Gymnasium は Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 2024, Grundlagenfach Informatik）— country `ch`、subject `informatik`（name「Informatik」、sort 4）、grade `klasse-5`〜`klasse-9`・`gymnasium-1`。
生成：`python3 tools/ch_inf.py [klasse-7 [Nummer …]]`（seed は 300000 + 1000 × n + Nummer、n は klasse-N が N、gymnasium-1 が 10）。Deutschland の Informatik（de_inf の単元、DE Klasse 5–9 → 5.–9. Klasse、Klasse 10 → Gymnasium 1）を新しい seed で作り、de_inf.write_unit を横取りして ch に書く。
fix()：SUB で DSGVO → Datenschutzgesetz (DSG)（in der EU → in der Schweiz、unter 16 Jahren → noch nicht urteilsfähig）、personenbezogene Daten → Personendaten、そのあと ß → ss、„…“ → «…»、コードの外だけ 12 000 → 12’000（区切りのない 0/1 の数＝2 進数はそのまま）・· → ×・ch_common.WORDS（Komma・Mathe の行を除く、Kommazahl → Dezimalzahl）、スイスの名前（コードの中も）。LEAKS が残ると止まる。
standard_code は「Lehrplan 21 · MI.2.2」（domain は Datenstrukturen／Algorithmen／Informatiksysteme／Leben in der Mediengesellschaft、DE の I・A・S・IS・G から）、Gymnasium は「RLP Informatik (Gymnasiale Maturitätsschulen) · Algorithmen」。seo は「Rekursion – Medien und Informatik 9. Klasse: Arbeitsblätter mit Lösungen」。
トピックは topic_defs_informatik_de（blurb の ß → ss）。de_i*.py・de_inf_gen.py を直したら ch_inf.py も実行する
CH / Informatik は 5. Klasse〜Gymnasium 1. Klasse（36 単元）まで完了

NL / Informatica（klas 1–3 は SLO の conceptkerndoelen digitale geletterdheid（onderbouw vo、2025、3 domeinen・9 kerndoelen）、klas 4 は examenprogramma informatica havo/vwo（kern A–F と keuzethema's、Stcrt. 2016, 52085））— country `nl`、subject `informatica`（name「Informatica」、sort 4）、grade `klas-1`〜`klas-4`（klas-4 は「Klas 4 (havo/vwo)」）。問題はすべて自前のオランダ語、コードは Python。
生成：`python3 tools/nl_inf.py klas-2 [slug|nummer]`（seed は 310000 + 1000 × klas + sort）。単元は `tools/nl_i1.py`（klas 1・2）・`nl_i3.py`（klas 3・4）の UNITS(grade)、問題関数は `tools/nl_inf_gen.py`（id_inf_gen のオランダ語版。数は nl_sci.num（4 けたはそのまま、5 けた以上は 12.345）、表計算は =SOM・=MAX・=GEMIDDELDE・=AANTAL.ALS(…;…)、SQL は Leerling(naam, klas, punten)、法律は AVG・Autoriteit Persoonsgegevens・Auteurswet・computervredebreuk・Digital Services Act、publiek domein は 70 年）。
nl_sci.ok_text は英語の and を止めるので、Python の and・or・not は <b>…</b> で囲む（nl_inf.ok_text が <b> の中を除く）。domain は kerndoel（Digitale systemen／Digitale media en informatie／Veiligheid en privacy／Data／Programmeren／Creëren met digitale technologie／Digitale technologie, jezelf en de ander）と examenprogramma の domein（A Vaardigheden／B Grondslagen／C Informatie／E Architectuur／F Interactie／H Databases／I Cognitive computing）。
standard_code は「Conceptkerndoelen digitale geletterdheid · kerndoel 7 Programmeren」「Examenprogramma informatica havo/vwo · B Grondslagen」、seo は「Recursie – informatica klas 3: werkbladen met antwoorden」。トピックは topics.php の `topic_defs_informatica_nl()`（単元 slug を ^(…)$ で列挙）、MQ_TOPIC_FIELD にも入れた
NL / Informatica は klas 1〜klas 4 havo/vwo（36 単元）まで完了

PL / Informatyka（Podstawa programowa kształcenia ogólnego: szkoła podstawowa, klasy IV–VIII（Dz.U. 2024 poz. 996）、liceum ogólnokształcące, zakres podstawowy（Dz.U. 2024 poz. 1019））— country `pl`、subject `informatyka`（name「Informatyka」、sort 4）、grade `klasa-6`〜`klasa-8`・`liceum-1`（sort 9）。問題はすべて自前のポーランド語、コードは Python。
生成：`python3 tools/pl_inf.py klasa-7 [slug|numer]`（seed は 320000 + 1000 × n + numer、n は klasa-N が N、liceum-1 が 11）。単元は `tools/pl_i6.py`（klasa 6・7）・`pl_i8.py`（klasa 8・liceum 1）の UNITS(grade)、`pl_inf.I(dom, slug, …, sets)`（dom は podstawa の działy I〜V、sets は lambda K（pl_sci.K、P の説明は「„{k}”: {v}」、TF の topic は前置格「o …」））。
問題関数は `tools/pl_inf_gen.py`（nl_inf_gen のポーランド語版。数は pl_sci.num、数と名詞の格は pl_common.pl、表計算は =SUMA・=MAX・=ŚREDNIA・=LICZ.JEŻELI(…;…)、SQL は Uczen(imie, klasa, punkty)、ロボットは naprzód・w prawo・w lewo、法律は RODO・UODO・PESEL・CERT Polska・art. 267 kk・prawo autorskie（70 年）、相談は 116 111）。
pl_sci.ok_text は英語の and を止めるので、Python の and・or・not は <b>…</b> で囲む。standard_code は「Podstawa programowa, informatyka · II. Programowanie i rozwiązywanie problemów…」、liceum は「(liceum, zakres podstawowy)」。
**fields.php の subject_group() の正規表現に informatyka を足した**（informati[a-z]* では informatyka に当たらない）。トピックは topics.php の `topic_defs_informatyka_pl()`、MQ_TOPIC_FIELD にも入れた
PL / Informatyka は klasa 6〜liceum klasa 1（36 単元）まで完了。Klasy 4–5（`tools/pl_i4.py`、Scratch の bloki は code() で「kiedy kliknięto zieloną flagę」「powtórz 4 razy」の形、s_x・s_nested・s_shape・s_var・s_if・s_order）: klasa 4: bezpieczna-praca-z-komputerem rysowanie-w-edytorze-grafiki pisanie-w-edytorze-tekstu algorytmy-na-co-dzien pierwsze-kroki-w-scratchu internet-i-wyszukiwanie-informacji ✓／klasa 5: petle-w-scratchu warunki-i-zdarzenia zmienne-w-scratchu prezentacje-multimedialne tekst-z-tabelami-i-obrazami prawo-autorskie-i-netykieta ✓。liceum 2–3 は `tools/pl_i11.py`（liceum 2：nwd-i-algorytm-euklidesa liczby-pierwsze-i-rozklad-na-czynniki systemy-pozycyjne-i-schemat-hornera sortowanie-przez-scalanie-i-szybkie przetwarzanie-napisow analiza-danych-w-arkuszu、liceum 3：zapytania-sql-z-laczeniem-tabel tworzenie-stron-internetowych grafika-i-multimedia adresacja-i-uslugi-sieciowe licencje-i-otwarte-zasoby nowe-technologie-i-chmura ✓。自前の問題 nwd・pierwsze・horner・scalanie・napisy・join・www。pl_inf.GR の n は 12・13）

TW / 資訊科技（十二年國民基本教育課程綱要 科技領域：資訊科技。國中 7〜9 年級は部定課程、高中は部定必修「資訊科技」）— country `tw`、subject `informatics`（name「資訊科技」、sort 4）、grade `grade-7`〜`grade-9`・`grade-10`（name「高中」）。問題はすべて自前の繁體中文（台灣の用語：程式、資料、演算法、串列、字典、堆疊、佇列、遞迴、位元組、試算表、伺服器、網路）、コードは Python。
生成：`python3 tools/tw_inf.py grade-8 [slug|番号]`（seed は 330000 + 1000 × 学年 + 番号）。単元は `tools/tw_i7.py`（grade-7・8）・`tw_i9.py`（grade-9・10）の UNITS(grade)、`tw_inf.I(dom, slug, …, sets)`（dom は課綱の學習內容 A 演算法／P 程式設計／S 系統平台／D 資料表示、處理及分析／T 資訊科技應用／H 資訊科技與人類社會）。K は tw_inf.K（cn_sci.K の繁體版：P・G・TF・B・F）。
問題関数は `tools/tw_inf_gen.py`（pl_inf_gen の繁體中文版。数は tw_common.num（10,000 から区切り）、表計算は =SUM・=AVERAGE・=COUNTIF(…,…)、SQL は Student(name, class, score)、法律は個資法・著作權法（死後 50 年）・刑法の妨害電腦使用罪、相談は 165・TWCERT/CC・iWIN）。
tw_inf.ok_text は OpenCC s2tw で 1 文字ずつ簡體字を検出する（台・干・里・占・布・只・才・祕 は許可）。title・kb ≤ 40、ks ≤ 80。**tw の単元を足したら `python3 tools/build_cjk_font.py`**。トピックは topics.php の `topic_defs_informatics_tw()`（programming-and-algorithms など）、MQ_TOPIC_FIELD にも入れた
TW / 資訊科技 は國中七年級〜高中（36 単元）まで完了。高中の加深加廣選修（進階程式設計など）は必要なら後で

BE / Informatica・Informatique（België: Vlaanderen は eindtermen eerste en tweede graad secundair onderwijs, sleutelcompetentie digitale competentie en mediawijsheid；FWB は secondaire supérieur の informatique（référentiel FMTTN du tronc commun の続き））— country `be-vl` の subject `informatica`（grade secundair-1〜4）と `be-fr` の subject `informatique`（grade s4〜s6）。
算数・理科と同じく `python3 tools/be_run.py vl inf`・`python3 tools/be_run.py fr inf`（kind nli・fri）：NL の nl_inf（klas-1〜4 → secundair-1〜4）と FR の fr_inf（seconde・première・terminale → s4〜s6）を seed + 7000 で動かし、nl_sci.it・fr_sci.it を fix_item で包んで書く。コード（<span class='code'>）の中は B.apply が変えない。
be_common の置き換え：AMS-IX → BNIX（Brussel）、Autoriteit Persoonsgegevens → Gegevensbeschermingsautoriteit (GBA)、BSN → rijksregisternummer、Auteurswet → wet op het auteursrecht、computervredebreuk → hacking、Kindertelefoon → Awel (102)・Child Focus (116 000)、Fraudehelpdesk → Meldpunt van de FOD Economie；FR は 3018 → 103 (Écoute-Enfants)、「en NSI/SNT (…)」→「en informatique (…)」（LEAKS にも足した）。
standard_code は「Eindtermen eerste graad · Digitale competentie en mediawijsheid · Programmeren」「Humanités générales · Informatique · Programmation」。トピックは topic_defs_informatica_nl・topic_defs_informatique_fr を共用。NL・FR の情報を直したら be_run.py も実行する
BE / Informatica は 1ste〜4de jaar secundair（36 単元）、Informatique は 4e〜6e secondaire（34 単元）まで完了

SE / Programmering（Lgr22：grundskolan には独立した情報の教科がないので、årskurs 7–9 は kursplanerna i matematik（algoritmer och programmering）と teknik（digitala system, säkerhet, digitalisering）の centralt innehåll。gymnasiet は Gy25 ämnet programmering, Programmering nivå 1）— country `se`、subject `programmering`（name「Programmering」、sort 4）、grade `arskurs-7`〜`arskurs-9`・`programmering-1`（name「Programmering nivå 1」、sort 10、unit.php で 16〜18 歳と Gymnasieskolan）。問題はすべて自前のスウェーデン語、コードは Python。
生成：`python3 tools/se_inf.py arskurs-8 [slug|nummer]`（seed は 340000 + 1000 × n + nummer、programmering-1 は n = 10）。単元は `tools/se_i7.py`（åk 7・8）・`se_i9.py`（åk 9・Programmering nivå 1）の UNITS(grade)、問題関数は `tools/se_inf_gen.py`（nl_inf_gen のスウェーデン語版に、Programmering nivå 1 用の klass（クラスと物体）・rackvidd（スコープ）・undantag（try/except）を足した。数は se_sci.num（4 けたから 1 000）、表計算は =SUMMA・=MAX・=MEDEL・=ANTAL.OM(…;…)、SQL は Elev(namn, klass, poang)、法律・機関は GDPR・IMY・personnummer・BRIS 116 111・SVT Verifierat・Netnod・SMHI）。
se_sci.ok_text は二重の空白・まっすぐな引用符・同じ語の繰り返し（「ändras ändras」）を止める。コードの外に字下げを書くときはノーブレークスペース。domain は åk 7–9 が Algoritmer och programmering／Digitala system och nätverk／Data och information／Digitalisering och samhälle（standard_code「Lgr22 åk 7–9 · Teknik · Digitala system och nätverk」、standard_url は matematik か teknik の kursplan）、gymnasiet が Grundläggande programmering／Objektorientering／Algoritmer och datastrukturer／Felsökning och undantagshantering／Programmet och dess miljö（「Gy25 Programmering nivå 1 · Objektorientering」、syllabuswebb の PRR）。
トピックは topics.php の `topic_defs_programmering_se()`（programmering-och-algoritmer・data-och-representation・digitala-system-och-natverk・kalkylblad-och-data・sakerhet-och-samhalle）、MQ_TOPIC_FIELD にも入れた
SE / Programmering は årskurs 7〜9 と Programmering nivå 1・2 まで完了。nivå 2（grade `programmering-2`、sort 11、n = 11）は `tools/se_i10.py`（自前の問題 arv・mergeq・rek2・hashq・lankad・dijkstra・fil・testfall）: arv-och-polymorfism rekursion effektiva-sorteringsalgoritmer lankade-listor-och-hashtabeller trad-och-grafer filer-och-databaser testning-och-versionshantering handelsestyrda-program-och-granssnitt ✓

SG / Computing（Singapore-Cambridge SEC G3 Computing K349（2027 年から。旧 O-Level 7155）：Module 1 Computing Fundamentals、2 Algorithms and Programming（Python）、3 Spreadsheets、4 Networking、5 Impact of Computing）— country `sg`、subject `computer-science`（name「Computing」、sort 4）、grade `secondary-3`・`secondary-4`。
生成：`python3 tools/sg_cs.py secondary-3 [slug|番号]`（seed は 350000 + 1000 × level + sort）。Ontario と同じく GCSE の単元を Python で使い（us_cs_hs.OVR、OCR の疑似コードは ca_cs.erl_py）、イギリス式のまま（denary も）。
自前の問題は `tools/sg_cs_gen.py`（表計算・architecture・parity・checksum・check digit・Singapore law・licences）と `tools/sg_cs_gen2.py`（K349 で足した 6 単元：twos-complement-and-extended-ascii、nand-nor-xor-and-boolean-laws、text-date-and-ranking-functions、dictionaries-and-text-algorithms、home-networks-packets-and-addresses、artificial-intelligence-and-online-falsehoods）。
standard_code は「G3 Computing (K349): 1.2 Data Representation」、domain は Module 名、standard_url は K349 の PDF。K349 にない内容（画像と音、binary search、整列、翻訳プログラム）は standard_text と guide にそう書く。topics は topic_defs_computing
SG / Computing は Secondary 3（14）・Secondary 4（12）の 26 単元

TH / วิทยาการคำนวณ（หลักสูตรแกนกลางฯ 2551 ฉบับปรับปรุง 2560、สาระที่ 4 เทคโนโลยี มาตรฐาน ว 4.2。単元は สสวท. の教科書の内容）— country `th`、subject `computing`（name「วิทยาการคำนวณ」、sort 4）、grade `prathom-4`〜`prathom-6`・`matthayom-1`〜`matthayom-4`。問題はすべて自前のタイ語、コードはブロック（ป.、`[ทำซ้ำ 3 ครั้ง]` の形）と Python（ม.）。
生成：`python3 tools/th_inf.py matthayom-2 [slug|番号]`（seed は 360000 + 1000 × n + 番号、ป.N は n = N、ม.N は 6 + N）。単元は `tools/th_i4.py`（ป.4–6）・`th_i7.py`（ม.1–4）の UNITS(grade)、表と正誤の文は同じファイル、問題関数は `tools/th_inf_gen.py`（robot・block_loop・block_if・block_debug・seq_order・flow（文で書いたผังงาน）、bases・texto・imagen・unidades・rle、booleano・gate、asigna・tipos・bucle・seleccion・grade_if（4/3/2/1/0）・lista・registro・funcion・texto_py・depura、insertion・selection・bubble・search、ip・speed・packet、sheet・stats・chart、caesar・password、sensor・accuracy・knn・simulate）。
th_inf.std_sets(K, 表1, 表2, 3つ目, tf1, tf2, mix, セット名) で 5 セット（3つ目はリストでもよい）。K は th_sci.K。同じ G の表を 2 回使うときは pos・neg の文を変える（同じ文は重複扱い）。意味の重なる行は P の行に tag を付けて誤答を絞る（BUG 表）。
standard_code は「มาตรฐาน ว 4.2 วิทยาการคำนวณ · ม.2 · การเขียนโปรแกรม」（domain は A แนวคิดเชิงคำนวณและอัลกอริทึม／P การเขียนโปรแกรม／D ข้อมูลและสารสนเทศ／I อินเทอร์เน็ตและการค้นหาข้อมูล／C ระบบคอมพิวเตอร์และเครือข่าย／S การใช้เทคโนโลยีสารสนเทศอย่างปลอดภัยและรับผิดชอบ）、standard_url は th_common.STD_URL。法律は พ.ร.บ.คอมพิวเตอร์・PDPA。th_common.commas は使わない（2 進数に付くため、数は th_inf_gen.mil）。
トピックは topics.php の `topic_defs_computing_th()`（キーは tw と同じ programming-and-algorithms・data-and-ai・systems-and-networks・spreadsheets-and-databases・security-and-society なので MQ_TOPIC_FIELD はそのまま）
TH / วิทยาการคำนวณ は ป.4〜ม.6（48 単元）まで完了。ม.5–6 は `tools/th_i11.py`（ม.5：データの収集と整理・可視化・データベースと SQL・統計・PDPA・クラウド、ม.6：アプリと UI/UX・開発工程・アルゴリズムの効率・新技術・デジタルフットプリント・サイバー脅威。自前の問題 clean・sql・steps・sdlc）

VN / Tin học（Chương trình môn Tin học, Chương trình GDPT 2018。単元は SGK Tin học «Kết nối tri thức» の内容）— country `vn`、subject `tin-hoc`（name「Tin học」、sort 4）、grade `lop-3`〜`lop-10`。問題はすべて自前のベトナム語、コードはブロック（lớp 3–9、`[lặp lại 3 lần]` の形。THCS も教科書は lập trình trực quan）と Python（lớp 10）。
生成：`python3 tools/vn_inf.py lop-7 [slug|番号]`（seed は 370000 + 1000 × lớp + 番号）。単元は `tools/vn_i3.py`（lớp 3–5、U() と表）・`vn_i6.py`（lớp 6–10）の UNITS(grade)、問題関数は `tools/vn_inf_gen.py`（th_inf_gen のベトナム語版に bin_add・sheet_if（IF）・html を足した。数は vn_common.num、小数はコンマ）。K は vn_sci.K、FQ は「‘{k}’ là gì?」。
domain は chủ đề A Máy tính và cộng đồng／B Mạng máy tính và Internet／C Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin／D Đạo đức, pháp luật và văn hóa trong môi trường số／E Ứng dụng tin học／F Giải quyết vấn đề với sự trợ giúp của máy tính、standard_code は「Chương trình môn Tin học (GDPT 2018) · Lớp 7 · Chủ đề F: …」、standard_url は vn_common.STD_URL。title・kb ≤ 60、ks ≤ 150、文中に「 .docx」のような空白＋点を書かない（vn_sci.ok_text）。
トピックは topics.php の `topic_defs_tin_hoc_vn()`（キーは tw と同じなので MQ_TOPIC_FIELD はそのまま）
VN / Tin học は lớp 3〜12（55 単元）まで完了。lớp 11–12 は `tools/vn_i11.py`（共通部分と 2 つの định hướng から：OS・ハードと論理回路・オンライン保存・法律（Luật An ninh mạng、Nghị định 13/2023）・CSDL と SQL・探索・整列と計算量／AI・ネットワーク機器・ネット上の振る舞い・HTML と CSS・データ科学・シミュレーションと機械学習・情報の仕事。自前の問題 sql・buoc・css。DOM に G Hướng nghiệp với tin học）

PH / ICT（DepEd Strengthened Senior High School curriculum の TechPro クラスター「ICT Support and Computer Programming Technologies」。新しい SHS には学術の情報科目がないので、Grade 11 は Computer Programming (Java)、Grade 12 は Computer Systems Servicing）— country `ph`、subject `computer-science`（name「ICT」、sort 4）、grade `grade-11`・`grade-12`。US 英語。
生成：`python3 tools/ph_cs.py grade-11 [slug|番号]`（seed は 380000 + 1000 × grade + sort）。Grade 11 は US AP CSA の 17 単元（us_cs_csa、Java）をそのまま使い、domain を Java Fundamentals and Objects／Selection and Iteration／Classes and Methods／Arrays, Algorithms and Files に。
Grade 12 は GCSE の単元（systems-architecture・memory-and-storage・systems-software・units-binary-and-hexadecimal・networks-and-topologies・protocols-and-layers・network-security）と自前の単元（`tools/ph_cs_gen.py`：computer-assembly-and-tools（工具・部品・安全・組み立ての順）、network-cabling-and-ip-configuration（T568A/B の色の順、ストレート／クロス、サブネットマスクとホスト数、プライベートアドレス）、network-servers-and-services（DHCP・DNS・ファイル／プリントサーバー、ポート番号、権限）、hardware-troubleshooting-and-maintenance（6 段階のトラブルシューティング、症状と原因、予防／事後保守）、philippine-ict-laws-and-ethics（RA 10173・10175・8293・8792・9995・11313、NPC・DICT・CICC 1326））。
leak で AP・College Board・exam・GCSE・$・£ などを止める。standard_code は「Strengthened SHS TechPro · Computer Systems Servicing · Setting Up Computer Networks」、standard_url は DepEd の strengthened SHS program ページ。トピックは topic_defs_computing（slug で自動）
PH / ICT は Grade 11・12（29 単元）まで完了

ZA / Computer Applications Technology（CAPS CAT Grades 10–12。IT（Delphi）はコードの書き方が合わないので CAT にした）— country `za`、subject `computer-science`（name「Computer Applications Technology」、sort 4）、grade `grade-10`〜`grade-12`。イギリス英語、learners。
生成：`python3 tools/za_cs.py grade-10 [slug|番号]`（seed は 390000 + 1000 × grade + sort）。GCSE（uk_cs_gcse）・KS3（uk_cs_ks3：html-and-css・online-safety・databases-and-sql・encryption・cyber-security）、SG の表計算の 2 単元（sg_cs.u_sheet1・u_sheet2、名前とお金は sg_cs_gen.NAMES・money を差し替え）、PH の troubleshooting と、自前の単元（`tools/za_cs_gen.py`：internet-and-e-communication（URL の部分、ダウンロード時間とデータ量）、information-management、emerging-technologies、e-commerce-and-online-banking、south-african-ict-law-and-ethics（POPIA・Cybercrimes Act・ECTA・Copyright Act・PAIA・RICA））。
fix：コード・表の外の 1,024 → 1 024、$ → R（$B$2 の $ は変えない）、CEOP → SAPS・Childline 116、AVR → UPS。domain は CAPS の 6 分野（Systems／Network／Internet Technologies、Information Management、Social Implications、Solution Development）、standard_code は「CAPS CAT Grade 10 · Solution Development」。topic_defs_computing に emerging-technologies・information-management・e-commerce を足した
ZA / Computer Applications Technology は Grade 10〜12（23 単元）まで完了
ZA / Coding and Robotics（DBE Coding and Robotics curriculum、Senior Phase。subject `coding-and-robotics`（name「Coding and Robotics」、sort 5）、grade `grade-7`〜`grade-9`）— `python3 tools/za_cr.py grade-7`（seed は 395000 + 1000 × grade + sort）。uk_cs_ks3 の Year 7–9 を Python で、Grade 9 の英国の法律は za_cs.u_law。strand は Pattern Recognition and Problem Solving／Algorithms and Coding／Robotics Skills／Internet and E-Communication Skills／Application Skills。fields.php・home_text.php・cards.py の情報の正規表現と topics.php の topic_defs に coding-and-robotics ✓
SG の Secondary 1–2 には情報の正式な教科がないので作らない

NG / Digital Technologies（NERDC の改訂カリキュラム（2025 年度から）：Digital Technologies は JSS 1–3 の教科で、SSS では 5 つの必修科目の 1 つ）— country `ng`、subject `computer-science`（name「Digital Technologies」、sort 4）、grade `jss-1`〜`jss-3`・`sss-1`〜`sss-3`。イギリス英語、students、₦。
生成：`python3 tools/ng_cs.py jss-2 [slug|番号]`（seed は 400000 + 1000 × n + sort、n は jss-N が 6 + N、sss-N が 9 + N）。JSS は KS3 の単元（JSS N = Year 6 + N、Python。UK の法律の ethical-legal-and-environmental-issues は使わず、JSS 3 に emerging-technologies（AI））、SSS は GCSE の単元（us_cs_hs.OVR）・SG の表計算（名前とお金は sg_cs_gen.NAMES・money を ₦ に）・ZA の自前の単元（za_cs.S を ng_cs_gen にして使う。表は ng_cs_gen.L で learners・cellphone・EFT・isiZulu などを直す）と自前の nigerian-ict-law-and-ethics（Nigeria Data Protection Act 2023・NDPC、Cybercrimes Act 2015、Copyright Act 2022、NITDA・NCC・EFCC・NIMC、Evidence Act 2011。USSD・BVN の e-commerce）。
domain は Computer Systems／Data and Information／Algorithms and Programming／Networks and the Internet／Digital Applications／Digital Safety, Ethics and Law／Emerging Technologies、standard_code は「NERDC Digital Technologies SSS 2 · Algorithms and Programming」、standard_url は nerdc.gov.ng。leak で UK・SG・PH・ZA の語を止める
NG / Digital Technologies は JSS 1〜SSS 3（54 単元）まで完了

CN / 信息科技（义务教育信息科技课程标准（2022年版）第四学段（7～9年级）、普通高中信息技术课程标准（2017年版2020年修订）必修1 数据与计算・必修2 信息系统与社会）— country `cn`、subject `informatics`（name「信息科技」、sort 4）、grade `grade-7`〜`grade-9`（七〜九年级）・`grade-10`（name「高中」）。
生成：`python3 tools/cn_inf.py grade-8 [slug|番号]`（seed は 410000 + 1000 × 学年 + 番号）。台湾の資訊科技（tw_i7・tw_i9・tw_inf_gen、tw_inf.build）を新しい seed で動かし、tw_inf.write_unit を横取りして簡体字にする：PRE（繁体字のまま、台湾の制度 → 中国：个人信息保护法、网络安全法と刑法、96110・110、12377、CNCERT/CC、CNNIC、知识共享（CC）、著作権は死後 50 年、地名・名前、位元組 → 字节）、
台湾の 列（row）・欄（column）を 行・列 に入れ替え（rowcol）、OpenCC tw2sp、POST（电子表格・单元格・列表・栈・队列・补码・二进制・顺序查找・二分查找・二叉搜索树・SQL 查询・逻辑门・子网掩码・局部变量・并行计算・信息茧房・虚假信息…）、名前（浩宇・梓轩・欣怡…）と成績の 甲 → 良。コードの中も同じ変換（文字数・バイト数が変わらない語だけ）。
繁体字・LEAKS（台湾・TWCERT・iWIN・个资・程式・资讯・网路・位元・试算表…）が残ると止まる。domain は義務教育が逻辑主线（数据・算法・网络・信息处理・信息安全・人工智能、LINE）、高中が 数据与计算・信息系统与社会。standard_code は「义务教育信息科技课程标准 · 第四学段（7～9年级） · 算法」「普通高中信息技术课程标准 · 必修2 信息系统与社会」。
tw_i*.py・tw_inf_gen.py を直したら cn_inf.py も実行する。トピックは topics.php の `topic_defs_informatics_cn()`（tw を簡体字にしたもの、キーは同じ）。core.php の subject_standard()・grade_standard() に cn/informatics。`python3 tools/build_cjk_font.py`
CN / 信息科技 は七年级〜高中（36 単元）まで完了。
CN / 信息科技 / 三〜六年级（第二学段：三年级 在线学习与生活、四年级 数据与编码／第三学段：五年级 身边的算法、六年级 过程与控制（小型系统模拟））— 単元は `tools/cn_i3.py`（简体字で直接書く。tw_inf.I・K を使い、cn_inf は grade-3〜6 では台湾用語の置き換えをせず OpenCC t2s だけ（tw2sp は 文件夹→文档夹 のように簡体字の語も変えるので使わない））。`python3 tools/cn_inf.py grade-3`、standard_code「义务教育信息科技课程标准 · 第二学段（3～4年级） · 数据」
三年级: online-learning-and-life searching-for-information-online online-communication-and-sharing online-safety-and-privacy digital-devices-and-files ✓／四年级: data-around-us organizing-data-in-tables coding-information binary-numbers images-and-pixels ✓／五年级: what-is-an-algorithm sequence-branch-and-loop describing-algorithms-with-flowcharts solving-problems-with-algorithms comparing-algorithms ✓／六年级: systems-and-processes sensors-and-actuators feedback-and-control loops-and-conditions-in-control small-system-simulation ✓

US-TX / Computer Science（Technology Applications TEKS, 19 TAC Chapter 126, adopted 2022（K–8：§126.1・126.2・126.3・126.8・126.9・126.10・126.17・126.18・126.19）、高校は Chapter 127 Subchapter O：Fundamentals of Computer Science §127.788、AP Computer Science Principles §127.772、AP Computer Science A §127.771）— country `us-tx`、subject `computer-science`（name「Computer Science」、sort 3）、grade `kindergarten`〜`grade-8`・`fundamentals-of-computer-science`（sort 9）・`ap-computer-science-principles`（10）・`ap-computer-science-a`（11）。
生成：`python3 tools/tx_cs.py grade-4 [slug|番号]`（seed は 175000 + 1000 × GRADES の順番 + sort）。US の情報（us_cs.units、Fundamentals は us の intro-to-computer-science）を新しい seed で作り、K–8 は CSTA の分野から TEKS の strand（CT Computational Thinking 1・2、CI Creativity and Innovation 4、DL Data Literacy 5〜7、DE・DS Digital Citizenship 8・9／10、PT Practical Technology Concepts 11・12）に割り当て、standard_code は「4.1, 4.2」、standard_text は strand の要約＋「(summary of the Texas Essential Knowledge and Skills for Technology Applications, Grade 4, 19 TAC §126.9, adopted 2022)」。
Fundamentals は「TEKS §127.788 (Algorithms and Programming)」と自前の要約（HS_SUM）、AP は「TEKS §127.772; AP CSP 3.12–3.14 (…)」。standard_url は TEA の ch126a.pdf・ch126b.pdf・ch127o.pdf。core.php の subject_standard()・grade_standard() に us-tx/computer-science。us_cs・us_cs_hs・us_cs_csp・us_cs_csa を直したら tx_cs.py も実行する
US-TX / Computer Science は Kindergarten〜AP Computer Science A（124 単元）まで完了

CA-BC / Computer Science（BC's Curriculum：Grade 6–9 は ADST の Computational Thinking・Computers and Communications Devices・Digital Literacy、Computer Studies 10（ADST）、Computer Science 11・12（Mathematics））— country `ca-bc`、subject `computer-science`（name「Computer Science」、sort 3）、grade `grade-6`〜`grade-9`・`computer-studies-10`・`computer-science-11`・`computer-science-12`（unit.php で年齢）。
生成：`python3 tools/cabc_cs.py grade-7 [slug|番号]`（seed は 420000 + 1000 × 学年 + sort）。UK の単元（KS2・KS3、GCSE・A level の Python 版）を cabc_cs.ROWS で並べ、ca_cs.fix でカナダ式（-ize、cellphone、postal code、OCR の疑似コード → Python）、FIX で CEOP → Cybertip.ca、London Underground → SkyTrain。Grade 6 はブロック、7 から Python。法律は自前の law_unit（Criminal Code、B.C. の PIPA・FIPPA、Copyright Act と fair dealing、CASL、Accessible British Columbia Act）。
standard_code は「ADST 7: Computational Thinking」「Computer Science 12: Data and Algorithms」、standard_url は curriculum.gov.bc.ca の ADST・Computer Studies 10・Computer Science 11／12。leak に Ontario・AODA・PIPEDA（British Columbia は除く）。core.php の subject_standard()・grade_standard() に ca-bc/computer-science
CA-BC / Computer Programming 11・12（ADST、grade `computer-programming-11`（sort 13）・`-12`（14））：cabc_cs.py の CP_UNITS で US AP CSA（us_cs_csa、Java）の単元を分ける（11 = Unit 1–2、12 = Unit 3–4）。CFG_CP は us=True、cp_fix がコードの外だけ behaviour・on the exam → in this course（ca_cs.fix は Java のコードを Python に変えてしまうので使わない）。seed は 420000 + 1000 × 21／22 + sort
CA-BC / Computer Science は Grade 6〜Computer Science 12 と Computer Programming 11・12（77 単元）まで完了

情報の国際比較（2026-12-07）：ランキングの教科に computing（各国の computing・computer-science・informatik…。inc/fields.php の subject_group()）を足した。分野は cs-algorithms・cs-data・cs-systems・cs-networks・cs-databases・cs-society（mq_fields、MQ_TOPIC_FIELD で topic_defs_computing と topic_defs_informatik_de のトピックを割り当て）。
新しい国の情報を足したら、その国のトピックを MQ_TOPIC_FIELD に入れ、subject_group() の正規表現に教科の slug を足す（br の computacao・au の digital-technologies は足した）。ranking.php の $RK_CS が教科名（言語ごと）。subject_group() は vn の toan・nl の rekenen・be-vl の wiskunde も math にする

## 国語（英語圏以外）

DE / Deutsch（KMK-Bildungsstandards im Fach Deutsch：Primarbereich 2022、Erster/Mittlerer Schulabschluss 2022、Allgemeine Hochschulreife 2012）— country `de`、subject `deutsch`（name「Deutsch」、sort 0）、grade `klasse-1`〜`klasse-13`、A4。問題はすべて自前のドイツ語。
生成は `python3 tools/de_deu.py klasse-N [slug|番号 …]`（seed は 160000 + 100 × Klasse + 番号）。単元は `tools/de_dd1.py`（K1–2）・`de_dd3.py`（3–4）・`de_dd5.py`（5–6）・`de_dd7.py`（7–8）・`de_dd9.py`（9–10）・`de_dd11.py`（11–13）の UNITS(grade)。
I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: std5(K, [3 つの部分], 正しい文, [(間違い, 正しくは)], Thema(Akkusativ), mix=)。部分は ("Name", rows, fwd, back[, dict]) か ("Name", {Gruppe: [...]}, pos, neg) か ("Name", [(maker, n)])。
語彙は `tools/de_deu_lex.py`（Nomen・Verben・Adjektive）、問題関数は `tools/de_deu_gen.py`（Rechtschreibung・Wortarten・Zeitformen・Kasus・Komma・Passiv・Konjunktiv・Reim und Metrum・Zitieren など）、表は `tools/de_deu_tab.py`〜`de_deu_tab4.py`（Stilmittel、Epochen、Kommunikation、Rhetorik、Fehlschlüsse、Operatoren、Werke und Autoren、Erzähltheorie、Spracherwerb）。
大文字小文字だけ違う選択肢は ela_common.item_cs。プールの数は scratchpad の ddpool.py（`python3 ddpool.py klasse-N [番号]` を tools で）。domain は R Richtig schreiben／S Sprache und Sprachgebrauch untersuchen／L Lesen／T Sich mit Texten und Medien auseinandersetzen／W Schreiben／Z Sprechen und Zuhören。
catalog は `python3 tools/de_deu_catalog.py`、トピックは topics.php の `topic_defs_deutsch_de()`（単元 slug を ^(…)$ で列挙。単元を足したら入れる）、core.php の subject_standard・grade_standard に de/deutsch、アイコンは本（home_text.php・cards.py）。fields.php のランキングの教科には入れていない
Klasse 1〜13（90 単元）✓

FR / Français（programmes de français：cycle 2 は BO n° 41 du 31 octobre 2024、cycle 3（CM1・CM2・6e）は BO n° 16 du 17 avril 2025、cycle 4 は BO n° 10 du 5 mars 2026、lycée は seconde・première の programme。terminale は philosophie なのでなし）— country `fr`、subject `francais`（name「Français」、sort 0）、grade `cp`〜`premiere`、A4。問題はすべて自前のフランス語。
生成は `python3 tools/fr_fra.py 学年 [slug|番号 …]`（seed は 165000 + 100 × n + sort、n は cp 1 … premiere 11）。単元は `tools/fr_ff1.py`（CP–CE2）・`fr_ff4.py`（CM1–CM2）・`fr_ff6.py`（6e–5e）・`fr_ff8.py`（4e–3e）・`fr_ff10.py`（seconde・première）の UNITS(grade)、I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: std5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)（部分は表・グループ・[(K.F(maker), n)]。小さな表は dict(match=True)）。
活用は `tools/fr_fra_lex.py`（11 の時制・不規則動詞・助動詞と一致）、問題関数は `tools/fr_fra_gen.py`（アルファベット・音節・韻・限定詞・性数・活用・同音異義語・品詞と機能・受動態・過去分詞の一致・詩の音節と韻・関係代名詞・間接話法・否定など）。大文字小文字だけ違う選択肢は ela_common.item_cs。
fr_sci.esc は que・de を縮約するので、「que est un pronom」「Parce que exprime」のような語の話は fr_fra.esc の _UNQ が元に戻す（新しい形が出たら _UNQ に足す）。プールの数は scratchpad の frpool.py（`python3 frpool.py 学年`）。
domain は L Lecture et compréhension de l’écrit／E Écriture／G grammaire et conjugaison／O orthographe／V lexique／C Culture littéraire et artistique（lycée は DOM_LY）、standard_code は「Programme de français du cycle 4 · Étude de la langue : lexique」。catalog は `python3 tools/fr_fra_catalog.py`、トピックは topics.php の `topic_defs_francais_fr()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard・grade_standard に fr/francais、アイコンは本
CP〜première（78 単元）✓

ES / Lengua Castellana y Literatura（LOMLOE：RD 157/2022 Primaria、RD 217/2022 ESO、RD 243/2022 Bachillerato（Lengua Castellana y Literatura I・II））— country `es`、subject `lengua`（name「Lengua Castellana y Literatura」、sort 0）、grade は算数と同じ 1-primaria〜2-bachillerato、A4。問題はすべて自前のスペイン語。
生成は `python3 tools/es_len.py 学年 [slug|番号 …]`（seed は 168000 + 100 × n + sort）。単元は `tools/es_ll1.py`（1.º・2.º）・`es_ll3.py`（3.º・4.º）・`es_ll5.py`（5.º・6.º）・`es_ll7.py`（1.º・2.º ESO）・`es_ll9.py`（3.º・4.º ESO）・`es_ll11.py`（Bachillerato）の UNITS(grade)。
I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: std5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)（部分は ("名", rows, fwd, back[, dict]) の表・("名", {grupo: [...]}, pos, neg) のグループ・("名", [(K.F(maker), n)])。表のキーが文（. ? ! » で終わる）なら match=False と fe「{v}: {k}」が既定。値が 3 種類以下の表は extra で誤答を足す）。
語の部品は `tools/es_len_lex.py`（音節・強勢・tilde の規則、conj（活用）・participio・gerundio・plural、faltas（wordfreq で実在しない綴りだけ））、問題関数は `tools/es_len_gen.py`、韻律は `tools/es_metrica.py`（computo：音節・sinalefa・最後の語の強勢。«y» を含む詩行は使わない）。
back の文型は値の品詞に合わせる（値が句なら「¿Qué … corresponde a esta definición: {v}?」）。domain は G Gramática／O Ortografía／V Léxico／L Comprensión lectora／E Textos y discurso／C Educación literaria／H Las lenguas y sus hablantes。
catalog は `python3 tools/es_len_catalog.py`、トピックは topics.php の `topic_defs_lengua_es()`（単元 slug を ^(…)$ で列挙。単元を足したら入れる）、core.php の subject_standard・grade_standard に es/lengua、アイコンは本
1.º〜6.º de Primaria（49 単元）・1.º〜4.º de ESO（32）・1.º・2.º de Bachillerato（16）✓

MX / Español（Nueva Escuela Mexicana: campo formativo Lenguajes, Programas sintéticos 2024（Fases 3〜6）と MCCEMS: Lengua y Comunicación I〜III）— country `mx`、subject `espanol`（name「Español」、sort 0）、grade は 1〜6-primaria・1〜3-secundaria・lengua-y-comunicacion-1〜3（sort 10〜12、unit.php で 15〜17 歳）、tamaño carta。
`python3 tools/mx_len.py [学年 [slug|番号 …]]`（引数なしは学年ごとに別のプロセスで全部。seed は 178000 + 100 × n + 番号、問題が足りないときは +7 ずつ）。España の Lengua の単元（es_ll*）を mx_len.GRADES の表で学年に割り当てる（las lenguas de España・las variedades・スペイン文学史の単元は使わない。literatura hispanoamericana は Lengua y Comunicación III）。
vosotros は使わない：L.conj が vosotros で None、imperativo の複数は ustedes（= subjuntivo）、es_ll5.imper_fill を差し替え。vosotros の活用形（VOS）・España の語（LEN_LEAKS：zumo・ordenador・móvil・piso・coger・euro など）が残る問題は落とす（ortografía や sílabas の答えが変わるので語は置き換えない）。
置き換えるのは都市名（CITY：Madrid → Ciudad de México など）・tarta → pastel（EXACT でデータごと）・本文の PATCH だけ。mx_text（数・時制の書き換え）は使わない。トピックは topic_defs_lengua_es() を共用。es_ll* を直したら mx_len.py も実行する
1.º〜6.º de primaria（48 単元）・1.º〜3.º de secundaria（24）・Lengua y Comunicación I〜III（10）✓

AR / Lengua（NAP de Lengua（primaria, primer y segundo ciclo）・Lengua（secundaria, ciclo básico）・Lengua y Literatura（ciclo orientado））— country `ar`、subject `lengua`（name「Lengua」、sort 0）、grade は 1-grado〜6-grado・1-ano〜6-ano、A4。
`python3 tools/ar_len.py [学年 [slug|番号 …]]`（引数なしは学年ごとに別のプロセス。seed は 188000 + 100 × n + 番号、足りないときは +7）。España の Lengua の単元（es_ll*）を ar_len.GRADES で割り当てる（1〜6-grado ← 1〜6 primaria（las-lenguas-de-espana は除く）、1・2-ano ← 1・2 ESO、3-ano ← 3 ESO の 4＋4 ESO の 2、4-ano ← 4 ESO の 2＋1 Bach の 3、5・6-ano ← 2 Bach の文法と comentario・literatura hispanoamericana）。
voseo：L.conj の vos は presente だけ vos の形（cantás・sos・vas）、vosotros は None、命令形は vos（cantá・andá・sé）、問題文・本文の文頭の命令形も imp() で Completá・Leé・Elegí に。España の語・vosotros の形（VOS_ALL）が残る問題は落とす。tarta → torta はデータごと、都市は CITY（Madrid → Buenos Aires など）。
standard_code は「NAP Lengua, primer ciclo de la primaria · …」、standard_url は educ.ar の NAP。catalog は `python3 tools/ar_len_catalog.py`、トピックは topic_defs_lengua_es() を共用。es_ll* を直したら ar_len.py も実行する
1.er〜6.º grado（48 単元）・1.er〜6.º año（34）✓

IT / Italiano（Indicazioni nazionali per il curricolo（primaria・secondaria di primo grado）と Indicazioni nazionali per i licei（lingua e letteratura italiana, DM 211/2010））— country `it`、subject `italiano`（name「Italiano」、sort 0）、grade は算数と同じ classe-prima〜quinta-liceo、A4。問題はすべて自前のイタリア語。
生成は `python3 tools/it_ita.py 学年 [slug|番号 …]`（seed は 198000 + 100 × n + sort、n は classe-prima 1 … quinta-liceo 13）。単元は `tools/it_it1.py`（prima・seconda）・`it_it3.py`（terza・quarta）・`it_it5.py`（quinta）・`it_it6.py`（media）・`it_it9.py`（prima・seconda liceo）・`it_it11.py`（terza〜quinta liceo）の UNITS(grade)。
I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: std5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)。it_it9.U は部分に lambda K を書ける版、it_it11.lit は「作品の表・用語の表（Che cosa indica «{k}»?）・グループ」の文学の単元。
活用・冠詞・名詞は `tools/it_ita_lex.py`、問題関数は `tools/it_ita_gen.py`（coniuga・tempo_di・participio・ausiliare・articolo・plurale・sillabe、印つきの文の pos・logica・periodo（データは it_ita_bank.py）、rima・ipotetico）。
K は it_sci.K（P の back は同じ値の行を誤答にしない。match=False の表は 1 行 1 問なので、足りないときは別の表と合わせる）。it_sci.esc が「a il → al」に縮約する（大文字の冠詞 Il・I は縮約しない）ので、作品名の前に前置詞を書くときは小文字の冠詞か「Quale descrizione corrisponde a {k}?」の形に。「Che cos’è {k}?」は複数の語（le Satire）に使わない。入れ子の «» は “ ” に。
ページ上部は classe prima・seconda が title・kb ≤ 40、ks ≤ 100、ほかは 60・60・150。プールの確認は scratchpad の itpool.py・itdbg.py。
domain は Indicazioni の 5 つ（Ascolto e parlato／Lettura／Scrittura／Acquisizione ed espansione del lessico／Elementi di grammatica esplicita）、liceo は Lingua／Letteratura。catalog は `python3 tools/it_ita_catalog.py`、トピックは topics.php の `topic_defs_italiano_it()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard・grade_standard に it/italiano、アイコンは本
classe prima〜quinta liceo（86 単元）✓

BR / Língua Portuguesa（BNCC Língua Portuguesa（Ensino Fundamental）と Linguagens e suas Tecnologias – Língua Portuguesa（Ensino Médio））— country `br`、subject `portugues`（name「Língua Portuguesa」、sort 0）、grade は算数と同じ 1-ano〜9-ano・1-serie〜3-serie、A4。問題はすべて自前のポルトガル語。
生成は `python3 tools/br_por.py 学年 [slug|番号 …]`（seed は 238000 + 100 × n + sort）。単元は `tools/br_pp1.py`（1º・2º）・`br_pp3.py`（3º〜5º）・`br_pp6.py`（6º・7º）・`br_pp8.py`（8º・9º）・`br_pp10.py`（1ª〜3ª série）の UNITS(grade)。
I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: std5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)（部分は表・グループ・("名", [(maker, n)])）。br_pp10 は U(…, parts, tft, tff, topic) で部分に lambda K を書ける。K は br_por.KF（br_sci.K に F(fn, *args) と G2(groups, pos, neg, ex)）。
活用・名詞・音節は `tools/br_por_lex.py`、問題関数は `tools/br_por_gen.py`（音節・強勢・韻・活用・lacuna（穴うめ。半分は「Qual frase está correta?」）・escrita（綴り）・tagq）、印つきの文は `tools/br_por_bank.py`。
br_pp6 の _cls(rows, ex, q, back)（分類：値は 4 種類以上）・_back(rows, ex, q)（「Qual destas … tem {v}?」だけ）・qual（[trecho|função] の文）、br_pp8 の marca(bank, labs)・certa(rows, good_q, bad_q)（正しい文と誤りの文の組）。
domain は L Leitura/escuta／P Produção de textos／O Oralidade／A Análise linguística/semiótica／C Campo artístico-literário（Ensino Médio だけ）。esc は de/em/por/a ＋冠詞を縮約するので「Qual é a união de de + o」のような文を書かない。大文字小文字だけ違う選択肢は ela_common.item_cs。プールの確認は scratchpad の brdbg.py・brlen.py・brshow.py
catalog は `python3 tools/br_por_catalog.py`、トピックは topics.php の `topic_defs_portugues_br()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard・grade_standard に br/portugues、アイコンは本（home_text.php・cards.py）
1º〜9º ano（66 単元）・1ª〜3ª série（22）✓

CN / 语文（义务教育语文课程标准（2022年版）。単元は統編版の内容）— country `cn`、subject `yuwen`（name「语文」、sort 0）、grade `grade-N`、A4。问题はすべて自前の简体中文。
生成は `python3 tools/cn_yw.py 学年 [slug|番号 …]`（seed は 170000 + 100 × 学年 + sort）。単元は `tools/cn_yw1.py`（一・二年级）・`cn_yw3.py`（三・四）・`cn_yw5.py`（五・六）・`cn_yw7.py`（七〜九）の UNITS(g)（cn_yw.module_of）。
U(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: std5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)（部分は表・{グループ: [...]}・[(K.F(maker), n)]）。dom は S 识字与写字／R 阅读与鉴赏／E 表达与交流／T 梳理与探究。
部品：`cn_yw_gen.py`（pypinyin・cnradical・strokes で拼音・声调・笔画・部首の問題。部首の名前は NAMEABLE だけ）、`cn_yw_poems.py`（古诗 P と poem_q・poem_fill）、データは `cn_yw_data.py`（多音字・的地得・成语・修辞・关联词・病句・寓言・神话・歇后语）と `cn_yw_data5.py`（文言文 WY・四大名著・说明方法・缩句・标点・作家作品・名言・句式转换）。
cn_yw.build・kr_kor.build は auto_faq で「よくある間違い（mist の 2 つ）」「解き方（think の 1 文目＋例題）」の FAQ を足す（tw_yw も通る）。cn_yw.build は入れ子の引用符を “‘…’” に直す（nest）。cn_sci.LATIN を外して拼音を許す。一・二年级は title・kb ≤ 40、ks ≤ 90。プールの確認は scratchpad の dbg5.py（`python3 dbg5.py 学年 番号` を tools で）。
catalog は `python3 tools/cn_yw_catalog.py`、トピックは topics.php の `topic_defs_yuwen_cn()`、core.php の subject_standard に cn/yuwen、アイコンは本。単元を足したら `python3 tools/build_cjk_font.py`
初中（七〜九年级）のデータは `cn_yw_data7.py`（文言文 WY7〜WY9 を cn_yw_data5.WY に足す、词性・表达方式・描写・短语・病句类型・说明顺序・句子成分・复句・论证方法・通假字・古今异义・词类活用・文言句式・名著 MZ79）、古诗词は cn_yw_poems.P2（max(学年) ≥ 7 のときだけ使うので小学の問題は変わらない）。cn_yw7.same(rows, q) は「同じ種類の別の例を選ぶ」問題
一年级〜九年级（59 単元）✓。次は KR 국어（高中语文は必要なら後で）

AT / CH Deutsch（Österreich: Lehrplan der Volksschule・Mittelschule/AHS-Unterstufe・AHS-Oberstufe、Schweiz: Lehrplan 21 Deutsch と Rahmenlehrplan Gymnasiale Maturitätsschulen）— subject `deutsch`（sort 0）。
`python3 tools/dach_deu.py at|ch [grade [n …]]`、catalog は AT が `python3 tools/at_catalog.py`、CH が `python3 tools/dach_deu.py catalog`。Deutschland の Deutsch の単元（de_deu）を新しい seed（AT 930000・CH 950000 + 1000 × 学年 + 番号）で作り、国の言い方に直す。
語の問題の答えが変わらないよう語彙（Jänner・Velo など）は置き換えない。直すのは Abitur → Matura（slug の im-abitur → bei-der-matura）、Grundschule → Volksschule/Primarschule、Klasse N、例文の都市（Berlin → Wien/Bern、Zugspitze → Großglockner/Dufourspitze）、CH の Euro → Franken。
AT: Schulstufe 1–11 ← DE Klasse 1–11、12 ← DE 12 + 13。CH: 1.–9. Klasse ← DE 1–9（s-laute は除く）、Gymnasium 1–4 ← DE 10–13。CH は ß → ss・„“ → «»、ß をなくすと選択肢が重なる・ß という文字を話題にする問題は作り直す（NoSZ。daß の誤答は「das,」に）。
standard_code は「Lehrplan der Volksschule · Deutsch · Schreiben」「Lehrplan 21 · Deutsch · D.5 Sprache(n) im Fokus」。トピックは topic_defs_deutsch_dach()。de_dd* を直したら dach_deu.py も実行する
AT Deutsch 90 単元・CH Deutsch 89 単元 ✓
BE-FR / Français（référentiel de français et de langues anciennes du tronc commun（refFRALA）、S4–S5 は compétences terminales）— subject `francais`（sort 0）、grade p1〜s5。`python3 tools/be_run.py fr fra [p1 …]`（kind frf：France の fr_fra の単元を cp→p1 … premiere→s5 で作る）、catalog は `python3 tools/befr_fra_catalog.py`。
国語なので文学の事実（France・Paris・Notre-Dame de Paris）は変えない：be_common._fra_node は学年・試験（brevet → CE1D、bac → examens）・septante・souper だけ、FRA_LEAKS・FRA_DROP。slug の pour-le-brevet → pour-le-ce1d。fr_fra を直したら be_run.py fr fra も実行する。78 単元 ✓


NL / Nederlands（kerndoelen Nederlands primair onderwijs（SLO）と conceptkerndoelen Nederlands onderbouw vo）— country `nl`、subject `nederlands`（name「Nederlands」、sort 0）、grade `groep-3`〜`groep-8`・`klas-1`〜`klas-3`、A4。問題はすべて自前のオランダ語。
生成は `python3 tools/nl_ned.py 学年 [slug|番号 …]`（seed は 330000 + 1000 × n + sort、n は groep-N が N、klas-N が 8 + N）。単元は `tools/nl_nd3.py`（groep 3–5）・`nl_nd6.py`（6–8）・`nl_nd9.py`（klas 1–3）の UNITS(grade)。
I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: S5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)（部分は表・{groep: [...]}・("名", [(K.F(maker, *args), n)])）。K は nl_ned.K（nl_sci.K に F(fn, *a) と 3 通りの文の TF）。
問題関数は `tools/nl_ned_gen.py`（弱変化動詞 VERBS と ’t kofschip の ww_pres・ww_past・ww_vd・ww_dt、印つきの文 [stuk|label] の mark_find・mark_name、spell・gap・音節・ABC・韻）。大文字小文字だけ違う選択肢は item_cs。プールの確認は scratchpad の ndbg.py（`python3 ndbg.py klas-2` を tools で）。
domain は S Spelling／G Taalbeschouwing en grammatica／W Woordenschat／L Lezen／C Schrijven／M Mondelinge taalvaardigheid／T Literatuur、standard_code は「Kerndoelen Nederlands · Spelling」「Conceptkerndoelen Nederlands onderbouw vo · …」。
catalog は `python3 tools/nl_ned_catalog.py`、トピックは topics.php の `topic_defs_nederlands_nl()`（単元 slug を ^(…)$ で列挙。be-vl も共用）、core.php の subject_standard・grade_standard に nl/nederlands、アイコンは本
groep 3〜klas 3（45 単元）✓
BE-VL / Nederlands（minimumdoelen Nederlands basisonderwijs、eindtermen Nederlands eerste en tweede graad）— subject `nederlands`（sort 0）、grade leerjaar-1〜6・secundair-1〜3。`python3 tools/be_run.py vl ned [leerjaar-1 …]`（kind nlf：groep-N → leerjaar-(N−2)、klas-N → secundair-N）、catalog は `python3 tools/bevl_ned_catalog.py`。
語の問題の答えを変えないよう、be_common の _ned_node は事実の文と地名だけを直す（NED_PRE：Koningsdag → nationale feestdag、Waddengebied → het Zwin、Fries → Duits（officiële taal in België）、Amsterdam → Brussel、Zuid-Holland → West-Vlaanderen など、Nederlandse literatuur → Nederlandstalige literatuur。stoep・Nederlandse などの語は変えない）。NED_LEAKS が残ると止まる。nl_nd* を直したら be_run.py vl ned も実行する。45 単元 ✓

SE / Svenska（Lgr22 kursplanen i svenska、åk 1–3・4–6・7–9 の centralt innehåll）— country `se`、subject `svenska`（name「Svenska」、sort 0）、grade `arskurs-1`〜`arskurs-9`、A4。問題はすべて自前のスウェーデン語。
生成は `python3 tools/se_sve.py arskurs-N [slug|nummer …]`（seed は 340000 + 1000 × åk + nummer）。単元は `tools/se_sv1.py`（åk 1–3）・`se_sv4.py`（4–6）・`se_sv7.py`（7–9）の UNITS(grade)、エンジンは nl_ned と同じ形（I・S5・K（se_sci.K に F(fn, *a) と TF））。
問題関数は `tools/se_sve_gen.py`（VERB・STRONG の verbform・verbtyp、NOUN の genus・plural・bestamd、ADJ の kompar、印つきの文 [ord|etikett] の mark_find・mark_name(extra=)、spell・gap・abc・rhyme・count_syll）。se_sci.ok_text が同じ語の繰り返し（「ett ett-ord」「och och」）・まっすぐな引用符・「 .」を止めるので、文と表の並びに注意。
domain は L Läsa och skriva／T Berättande texter och faktatexter／S Tala, lyssna och samtala／K Informationssökning och källkritik／R Språkbruk／G Grammatik och ordkunskap／H Språk och litteratur i samhället、standard_code は「Lgr22 Svenska åk 4–6 · Grammatik och ordkunskap」。
catalog は `python3 tools/se_sve_catalog.py`、トピックは topics.php の `topic_defs_svenska_se()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard・grade_standard に se/svenska、アイコンは本。プールの確認は scratchpad の ndbg.py（`python3 ndbg.py arskurs-5 1,2,3,4,5 se_sve`）
årskurs 1〜9（45 単元）✓

ID / Bahasa Indonesia（Capaian Pembelajaran Bahasa Indonesia, Kurikulum Merdeka：kelas 1–2 Fase A、3–4 Fase B、5–6 Fase C、7–9 Fase D）— country `id`、subject `bahasa-indonesia`（name「Bahasa Indonesia」、sort 0）、grade `kelas-1`〜`kelas-9`、A4。問題はすべて自前のインドネシア語。
生成は `python3 tools/id_bin.py kelas-N [slug|番号 …]`（seed は 350000 + 1000 × kelas + sort）。単元は `tools/id_bi1.py`（kelas 1–3）・`id_bi4.py`（4–6）・`id_bi7.py`（7–9）の UNITS(grade)、エンジンは se_sve と同じ形（I・S5・K（id_sci.K に F と、複数語を ‘…’ で引く G））。
問題関数は `tools/id_bin_gen.py`（huruf・suku kata（SUKU）・imbuhan meN-（men() の規則、1 音節は menge-）・ber-・pe-an（pean()）、kata baku、di/ke（DI・KE）、huruf kapital（item_cs）、印つきの文 [kata|label] の mark_find・mark_name、ide pokok（deduktif/induktif）、pantun・syair の suku kata と sajak、kalimat langsung）。build は q・e の先頭を大文字に、「!.」「?.」を直す。G のグループ名を「bukan …」で始めない（「Manakah yang bukan bukan」になる）。
domain は M Menyimak／B Membaca dan Memirsa／P Berbicara dan Mempresentasikan／T Menulis、standard_code は「Capaian Pembelajaran Bahasa Indonesia · Fase C · Menulis」。catalog は `python3 tools/id_bin_catalog.py`、トピックは topics.php の `topic_defs_bahasa_indonesia_id()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard・grade_standard に id/bahasa-indonesia、アイコンは本。プールの確認は scratchpad の ndbg.py（`python3 ndbg.py kelas-5 1,2,3,4,5 id_bin`）
Kelas 1〜9（45 単元）✓
SMA（kelas 10 Fase E、11–12 Fase F）は `tools/id_bi10.py`・`id_bi11.py`・`id_bi12.py`（id_bin.MODULE が n ≥ 10 で id_bi{n}。選択肢が大文字小文字だけ違う問題は id_bi12.spell_cs（item_cs））
Kelas 10: teks-laporan-hasil-observasi teks-anekdot hikayat teks-negosiasi debat teks-biografi majas-dan-puisi ✓
Kelas 11: teks-eksplanasi teks-ceramah proposal-kegiatan karya-ilmiah teks-resensi teks-drama kalimat-efektif ✓
Kelas 12: surat-lamaran-pekerjaan novel-sejarah angkatan-sastra-indonesia teks-editorial penalaran-dalam-paragraf kritik-dan-esai kata-baku-dan-penyuntingan ✓

TR / Türkçe（Türkiye Yüzyılı Maarif Modeli Türkçe Dersi Öğretim Programı：İlkokul 1–4・Ortaokul 5–8）— country `tr`、subject `turkce`（name「Türkçe」、sort 0）、grade `1-sinif`〜`8-sinif`、A4。問題はすべて自前のトルコ語。
生成は `python3 tools/tr_tur.py N-sinif [slug|番号 …]`（seed は 360000 + 1000 × sınıf + sort）。単元は `tools/tr_tu1.py`（1–3）・`tr_tu4.py`（4–6）・`tr_tu7.py`（7–8）の UNITS(grade)、エンジンは id_bin と同じ形（I・S5・K（tr_sci.K に F と G の「‘{g}’ grubundadır」））。
問題関数は `tools/tr_tur_gen.py`（harf・alfabe・hece（2 母音の間の最後の子音は次の音節へ）・büyük ünlü uyumu・çoğul・bulunma eki、印つきの文 [kelime|etiket] の mark_find・mark_name、gap・spell・sent_right/sent_wrong（誤答はほかの行の間違った文）、büyük harf（item_cs）、zaman・kip・ek-fiil・birleşik zaman の活用（FIIL・EKFIIL・BIRLESIK））。
**‘{k}’ の直後に接尾辞を付けない**（tr_sci と同じ）。mark_find の文は誤答の語が 3 つ以上あるよう長めに、印以外に同じ品詞の語を入れない。domain は D Dinleme/İzleme・K Konuşma・O Okuma・Y Yazma、standard_code は「Türkçe Dersi Öğretim Programı · 5. Sınıf · Okuma」。
catalog は `python3 tools/tr_tur_catalog.py`、トピックは topics.php の `topic_defs_turkce_tr()`、core.php の subject_standard・grade_standard に tr/turkce、アイコンは本。プールの確認は scratchpad の ndbg.py（`python3 ndbg.py 5-sinif 1,2,3,4,5 tr_tur`）
1. sınıf〜8. sınıf（40 単元）✓

PL / Język polski（Podstawa programowa: edukacja polonistyczna klasy I–III、język polski klasy IV–VIII）— country `pl`、subject `polski`（name「Język polski」、sort 0）、grade `klasa-1`〜`klasa-8`、A4。問題はすべて自前のポーランド語。
生成は `python3 tools/pl_pol.py klasa-N [slug|numer …]`（seed は 380000 + 1000 × klasa + sort）。単元は `tools/pl_po1.py`（1–3）・`pl_po4.py`（4–6）・`pl_po7.py`（7–8）の UNITS(grade)、エンジンは tr_tur と同じ形（I・S5・K（pl_sci.K に F））。
問題関数は `tools/pl_pol_gen.py`（alfabet（ABC の順、litera_po・abc_first・abc_order）、nsyl・sylaby・podzial、印つきの文 [słowo|etykieta] の mark_find・mark_name、gap・fill・spell・spell2（variants で rz/ż・ó/u・ch/h などを入れ替えた誤答）、sent_right/sent_wrong）。
G の問いは「Który wyraz należy do grupy: {g}?」の形にする（「Który wyraz to {g}?」は複数形のグループ名で文法が崩れる）。mark_find の文は 5 語以上（誤答の語が足りないと None）。domain は klasy 1–3 が Czytanie／Pisanie／Kształcenie językowe／Mówienie i słuchanie、4–8 が Kształcenie literackie i kulturowe／Kształcenie językowe／Tworzenie wypowiedzi。
catalog は `python3 tools/pl_pol_catalog.py`、トピックは topics.php の `topic_defs_polski_pl()`、core.php の subject_standard・grade_standard に pl/polski、アイコンは本
klasa 1〜8（41 単元）✓

VN / Tiếng Việt – Ngữ văn（Chương trình môn Ngữ văn, GDPT 2018。lớp 1–5 は Tiếng Việt、lớp 6–9 は Ngữ văn）— country `vn`、subject `tieng-viet`（name「Tiếng Việt – Ngữ văn」、sort 0）、grade `lop-N`、A4。問題はすべて自前のベトナム語。
生成は `python3 tools/vn_tv.py lop-N [slug|番号 …]`（seed は 390000 + 1000 × lớp + sort）。単元は `tools/vn_tv1.py`（lớp 1–3）・`vn_tv4.py`（4–5）・`vn_tv6.py`（6–7）・`vn_tv8.py`（8–9）の UNITS(grade)、エンジンは pl_pol と同じ形（I・S5・K（vn_sci.K に F））。
問題関数は `tools/vn_tv_gen.py`（chu_sau・thanh・fill_ck（c/k・g/gh・ng/ngh。誤答は反対側の綴り 3 つ）・mark_find（誤答は同じ文の他の印 2 つ＋他の文の別ラベルの印。[語|xx] の印を足すと同じ文から誤答が出せる）・mark_name・gap・sent_right/sent_wrong・variants（tr/ch・s/x・d/gi/r・l/n・語尾・hỏi/ngã の入れ替えを音節ごとに組み合わせる）・spell・luc_bat）。
例題の答えに「,」「?」だけを書かない（vn_sci.ok_text が「 ,」で止める。「dấu phẩy」と書く）。mix は他のセットで使い切った問題関数を避けて明示する。domain は R Đọc／W Viết／S Nói và nghe／L Kiến thức tiếng Việt／V Kiến thức văn học、standard_code は「Lớp 7 · Ngữ văn · Kiến thức tiếng Việt」。
catalog は `python3 tools/vn_tv_catalog.py`、トピックは topics.php の `topic_defs_tieng_viet_vn()`、core.php の subject_standard に vn/tieng-viet、アイコンは本
lớp 1〜9（45 単元）✓

TH / ภาษาไทย（หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560 กลุ่มสาระการเรียนรู้ภาษาไทย）— country `th`、subject `phasa-thai`（name「ภาษาไทย」、sort 0）、grade `prathom-1`〜`prathom-6`・`matthayom-1`〜`matthayom-3`、A4。問題はすべて自前のタイ語。
生成は `python3 tools/th_tt.py 学年 [slug|番号 …]`（seed は 430000 + 1000 × n + sort、n は ป.N が N、ม.N が 6 + N）。単元は `tools/th_tt1.py`（ป.1–3）・`th_tt4.py`（ป.4–6）・`th_tt7.py`（ม.1–3）の UNITS(grade)、エンジンは vn_tv と同じ形（I・S5・K（th_sci.K に F と、名前に「ไม่」がある群では「ไม่ใช่」を聞かない G））。
問題関数は `tools/th_tt_gen.py`（CONS 44 字と名前、อักษรสามหมู่（MID・HIGH）、รูปวรรณยุกต์ mark_q、พจนานุกรム順 dict_first・dict_seq、vn_tv_gen の mark_find・mark_name・gap をタイ語の文で）、th_tt4 の rhyme_q・rhyme_pair（สัมผัสสระ）、th_tt7 の spell_ok・spell_bad（つづり）・facts（手書きの 4 択）・read_ok・read_pick・read_bad（読み方）。
タイ語の文は「.」で終えない。表の値が 3 種類以下なら extra で誤答を足す。文字列の set を回さない。domain は R การอ่าน／W การเขียน／S การฟัง การดู และการพูด／L หลักการใช้ภาษาไทย／V วรรณคดีและวรรณกรรม、standard_code は「หลักสูตรแกนกลางฯ ภาษาไทย · ป.4 · หลักการใช้ภาษาไทย」。
catalog は `python3 tools/th_tt_catalog.py`、トピックは topics.php の `topic_defs_phasa_thai_th()`、core.php の subject_standard に th/phasa-thai、アイコンは本
ป.1: phayanchana sara rup-wannayuk matra-tua-sakot kham-trongkham ✓／ป.2: akson-sam-mu tua-sakot-mai-trong-matra kham-khuap-klam kham-sam-kham-son khrueangmai-watton ✓／ป.3: akson-nam kan-phan-wannayuk kham-nam-kham-kriya kham-prasom kan-chai-photchananukrom ✓
ป.4: chanit-khong-kham kham-rachasap samnuan-suphasit phak-prathan-phak-sadaeng kan-an-jap-jai-khwam ✓／ป.5: kham-santhan-kham-uthan rachasap-phra-song kham-yuem klon-suphap chanit-khong-prayok ✓／ป.6: kham-sam-son-prasom kham-phong kap-yani samnuan-thai phasa-phut-phasa-khian ✓
ม.1: kham-yuem-bali-sanskrit-khmer kap-chabang-surangkhanang kham-rachasap-phra-maha-kasat prayok-tam-jutprasong phap-phot ✓／ม.2: kham-samat kham-son-thi khlong-si-suphap kham-thi-mak-khian-phit kho-thet-jing-lae-kho-khit-hen ✓／ม.3: kham-thap-sap radap-phasa riang-khwam-lae-yo-khwam kan-an-kham-yak kawi-lae-wannakhadi-thai ✓

TW / 國語文（十二年國教課綱 語文領域—國語文）— country `tw`、subject `guoyu`（name「國語文」、sort 0）、grade `grade-1`〜`grade-9`、A4。seo は國小「國語」、國中「國文」。
`python3 tools/tw_yw.py 学年 [slug|番号 …]`：中国の语文の単元（cn_yw*）を cn の seed ＋ 40000 で作り、cn_yw.write_unit を横取りして OpenCC s2twp と TERMS（刪節號・驚嘆號・誇飾・代名詞・連接詞・國中、s2twp の誤変換 型別・彆・物件 を戻す）で台灣の言葉に、引號は「」『』。
拼音・簡體字の筆畫と部首・音序・形近字・多音字・名著導讀（tw_yw.DROP）は使わず、自前の `tools/tw_yw_own.py`（繁體字で直接書く。pypinyin の注音（輕聲 ˙ は前に）・strokes・cnradical：zhuyin-symbols・zhuyin-and-tones・strokes（一年級）、radicals・dictionary-skills（二年級、部首は水部・人部の形、部首外の筆畫は氵3・亻2・扌3）、polyphonic-characters（三年級、台灣の讀音の破音字 PY））を各学年の最初に置く。
簡體字の検査は s2tw で変わる字（台・著・里・采・岳・后（后羿）・干（干戈）などは許可）。domain は 標音符號與運用／識字與寫字／文字篇章／閱讀／寫作。topics.php の `topic_defs_guoyu_tw()`。cn_yw* を直したら tw_yw.py も実行する
國小一年級〜國中九年級（54 単元）✓

KR / 국어（2022 개정 국어과 교육과정。単元は国定教科書の内容）— country `kr`、subject `korean`（name「국어」、sort 0）、grade `grade-1`〜`grade-9`（초등 1학년〜중학교 3학년）、A4。問題はすべて自前の韓国語。
生成は `python3 tools/kr_kor.py grade-N [slug|番号 …]`（seed は 260000 + 1000 × 学年 + sort）。単元は `tools/kr_k1.py`（1〜3학년）・`kr_k4.py`（4〜6학년）・`kr_k7.py`（중학교）の UNITS(grade)。
I(dom L/R/W/G/T/M, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets)、sets は lambda K: S5(K, [3 部分], 正しい文, [(間違い, 正しくは)], topic, mix=)（部分は表・{그룹: [...]}・[(K.F(maker), n)]。TF の文は「…다.」で終える（polite で ‘…니다.’ に））。
kr_kor.fix は tidy・fix_josa・pct のあと、‘ㄱ’・‘ㄱ, ㄷ, ㅂ’ のように자모で終わる引用の後の助詞を読み（기역・비읍）に合わせ、「다.: 」を「다: 」にする。助詞は ‘{k}’ の直後なら自動、引用符のない {v} の後に助詞を書かない。kr_kor.K.P は問題文の ‘…’ に出た語を選択肢に入れない。
domain は 듣기·말하기／읽기／쓰기／문법／문학／매체、standard_code は「초등학교 3~4학년군 · 문법」、seo「… | 초등 4학년 국어 학습지 (정답 포함)」。1〜2학년は title・kb ≤ 40、ks ≤ 90。プールの確認は scratchpad の kdbg.py（`python3 kdbg.py grade-4 2` を tools で）。
catalog は `python3 tools/kr_kor_catalog.py`、トピックは topics.php の `topic_defs_korean_kr()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard に kr/korean、アイコンは本。単元を足したら `python3 tools/build_cjk_font.py`
초등 1학년〜중학교 3학년（44 単元）✓

MY / Bahasa Melayu（DSKP KSSR Bahasa Melayu（Tahun 1–6）と DSKP KSSM Bahasa Melayu（Tingkatan 1–5））— country `my`、subject `bahasa-melayu`（name「Bahasa Melayu」、sort 0）、grade `year-1`〜`year-6`・`form-1`〜`form-5`、A4。問題はすべて自前のマレー語。
生成は `python3 tools/bm.py year-4 [slug|nombor …]`（seed は 370000 + 1000 × n + nombor、n は year-N が N、form-N が 6 + N）。単元は `tools/bm_y1.py`（Tahun 1–3）・`bm_y4.py`（4–6）・`bm_f1.py`（Tingkatan 1–5）の UNITS(grade)、エンジンは id_bin と同じ形（I・S5・K（id_sci.K、問いはマレー語に ms() で直す））。
部品は bm.py の pick4・mark_find・mark_name・gap・spell(cs=)・sent・abjad_*・suku。BAD でインドネシア語の語（kalimat・kata benda・jawaban）を止める。domain は L Mendengar dan Bertutur／R Membaca／W Menulis／S Aspek Seni Bahasa／G Aspek Tatabahasa、standard_code は「DSKP KSSM Bahasa Melayu · Tingkatan 3 · Aspek Tatabahasa」。
catalog は `python3 tools/my_catalog.py`（SUBJ に bahasa-melayu、学年の説明はマレー語）、トピックは topics.php の `topic_defs_bahasa_melayu_my()`、core.php の subject_standard に my/bahasa-melayu、アイコンは本。プールの確認は scratchpad の bmdbg.py
Tahun 1〜Tingkatan 5（44 単元）✓

NO / Norsk・DK / Dansk（LK20 læreplan i norsk (NOR01-07)、Fagplan for dansk）— subject `norsk`（name「Norsk」、sort 0、grade `1-trinn`〜`10-trinn`）と `dansk`（name「Dansk」、sort 0、grade `1-klasse`〜`9-klasse`）、A4。問題はすべて自前。
生成は `python3 tools/nm.py no|dk [学年] [slug|番号 …]`（seed は no 350000・dk 360000 + 1000 × 学年 + 番号）。エンジンは `tools/nm.py`（LANGS に言語ごとの文言・domain・standard_code、I・S5・K（se_sci.K を包み、スウェーデン語の問いをその言語に）・mark_find・mark_name・spell・gap・abc_first・rhyme・count_syll・forms）。
単元は `tools/nm_no1.py`（1–4）・`nm_no5.py`（5–7）・`nm_no8.py`（8–10）・`nm_dk1.py`（1–3）・`nm_dk4.py`（4–6）・`nm_dk7.py`（7–9）の UNITS(n)。ok_text は ä・ö・” を止める（Oehlenschläger は可）、slug は ASCII。
小さい例の表（1 行 1 問の match=False）は問題が足りなくなるので、グループ（G）か自前の maker（rimmønster など）にする。domain は no が LK20 の kjerneelementer（Tekst i kontekst／Kritisk tilnærming til tekst／Muntlig kommunikasjon／Skriftlig tekstskaping／Språket som system og mulighet／Språklig mangfold）、dk が Læsning／Fremstilling／Fortolkning／Kommunikation。
catalog は `python3 tools/no_catalog.py`・`python3 tools/dk_catalog.py`、トピックは topics.php の `topic_defs_norsk_no()`・`topic_defs_dansk_dk()`（単元 slug を ^(…)$ で列挙）、core.php の subject_standard に no/norsk・dk/dansk、アイコンは本
Norsk 1.–10. trinn（48 単元）・Dansk 1.–9. klasse（42 単元）✓

## 英語（外国語としての英語、subject `english`）

国ごとの英語教育の基準に沿って、説明と指示はその国のことば、問題文は英語（イギリス英語、アポストロフィは ’、空欄は ____）。聞き取りはまだない。英語圏の国語（ELA）は後で。
エンジンは言語に依らない部品と、国ごとの言語パック・単元表に分けてある：
- `tools/en_core.py`（class En(R, P)：文法の問題関数。不規則動詞 IRREG、be・have got・複数形・a/an・現在形・進行形・過去形・現在完了・未来・比較・代名詞・関係詞・if 1〜3・受動態・間接話法・動名詞と不定詞・付加疑問・連結語・句動詞 PHRASAL・語形成 WF・分詞構文 PART・コロケーション COLL・I wish・助動詞＋have・フォーマルな言い方 FORMAL・ドイツ語話者のよくある間違い ERR・数・時刻・日付・お金）
- `tools/en_vocab.py`（THEMES の語彙と絵：de_en・en_de・spell（誤答は wordfreq で実在の語を除く。`pip install wordfreq --break-system-packages`）・odd・group・colour_pic・icon_pic）
- `tools/en_read.py`（profile・routine・holiday・notice・passages(level)・dialogue・situation。本文は `<span class='pas'>`、ws.css・ws-print.css の .pas）と `tools/en_texts.py`（自作の読解文、level 7〜10）
- 言語パック `tools/en_de.py`（T：指示と解説の文、THEME・DE：語の訳、FALSE_FRIENDS）。新しい国はこのパックと単元表を作る
- 単元表 `tools/en_de_k3.py`〜`en_de_k10.py` の UNITS（`en_de_units.U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)`、sets は lambda E, V, X: [(セット名, [(maker, 数)]) × 5]、bank() は手書きの問題）
- 生成：`python3 tools/en_run.py de klasse-N [番号|slug …]`（seed は 120000 + 100 × Klasse + 番号）。学年を足したら `python3 tools/en_de_catalog.py`（content に学年があるときだけ catalog に足す）
問題関数ごとの問題数（重複なし）は scratchpad の t1.py のように数えてから配分を書く（足りないと「not enough questions」で止まる）。誤答が正解にもなる組（must と have to、so that と so、but と whereas など）を作らない

DE / Englisch（Klasse 3–4 は Lehrplan Englisch Grundschule（NRW 2021 など、A1）、Klasse 5–10 は KMK-Bildungsstandards für die erste Fremdsprache 2023）— country `de`、subject `english`（name「Englisch」、sort 3）、grade `klasse-N`。
domain は G Grammatik／W Wortschatz／L Leseverstehen／K Kommunikation und Sprachmittlung、standard_code は「Bildungsstandards erste Fremdsprache · Grammatik」「Lehrplan Englisch Grundschule · Wortschatz」。トピックは topics.php の topic_defs_english_de()（ドイツ語の slug の正規表現）。core.php の subject_standard()・grade_standard() に de/english
Klasse 3: begruessung-und-vorstellen zahlen-und-wochentage farben-und-kleidung tiere familie-und-koerper schulsachen-und-schulfaecher essen-und-trinken wetter-und-jahreszeiten ✓
Klasse 4: zahlen-bis-100 uhrzeit to-be-i-am-you-are have-got-und-can haus-und-wohnung hobbys-und-freizeit in-der-stadt einkaufen-und-geld lesen-steckbriefe-und-tagesablauf ✓
Klasse 5: personalpronomen-und-to-be have-got plural a-an-this-that possessivbegleiter-und-s-genitiv simple-present simple-present-fragen-und-verneinung haeufigkeitsadverbien can-und-cant fragewoerter praepositionen-der-zeit-und-des-ortes uhrzeit-und-tagesablauf zahlen-und-datum wortschatz-schule-und-familie wortschatz-haus-und-freizeit leseverstehen alltagsdialoge ✓
Klasse 6: present-progressive simple-present-oder-present-progressive simple-past-von-be simple-past-regelmaessige-verben simple-past-unregelmaessige-verben simple-past-fragen-und-verneinung some-any-much-many steigerung-der-adjektive zukunft-will-und-going-to objektpronomen-und-possessivpronomen wortschatz-essen-kleidung-und-einkaufen wortschatz-stadt-und-verkehr leseverstehen-ferien-und-freizeit dialoge-einkaufen-und-unterwegs ✓
Klasse 7: present-perfect present-perfect-since-und-for present-perfect-oder-simple-past past-progressive if-saetze-typ-1 adverbien-der-art-und-weise relativsaetze modalverben-und-ersatzformen reflexivpronomen-und-pronomen wortschatz-reisen-und-gesundheit wortschatz-medien-und-berufe leseverstehen gespraeche-weg-telefon-einladungen ✓
Klasse 8: present-perfect-progressive past-perfect passiv if-saetze-typ-2 indirekte-rede gerundium-und-infinitiv question-tags falsche-freunde wortschatz-umwelt-und-natur leseverstehen sprachmittlung ✓
Klasse 9: if-saetze-typ-3 passiv-in-allen-zeitformen indirekte-fragen-und-aufforderungen partizipialkonstruktionen verbindungswoerter phrasal-verbs wortbildung wortschatz-arbeit-und-gesellschaft leseverstehen formelle-briefe-und-e-mails ✓
Klasse 10: zeitformen-im-ueberblick modalverben-in-der-vergangenheit i-wish-und-if-only bedingungssaetze-im-ueberblick kollokationen-und-phrasal-verbs typische-fehler wortschatz-technik-und-gesellschaft leseverstehen sprachmittlung-und-formelle-sprache ✓
Klasse 11–13（gymnasiale Oberstufe、Bildungsstandards für die fortgeführte Fremdsprache, Allgemeine Hochschulreife, KMK 2012。en_de_units.build は n ≥ 11 で STD_URL_AHR・SRC_AHR、standard_code「Bildungsstandards fortgeführte Fremdsprache (Abitur) · …」）。
上級の文法の問題関数は `tools/en_adv.py`（en_core の最後で En に足す）：inversion・cleft・mixed_cond・unreal（It’s time, I’d rather, had better, as if）・future_perf・reporting（Berichtsverben）・passive_report（He is said to …）・discourse（Verbindungswörter）。mode="fill"（空欄）／"choose"（Welcher Satz ist richtig?）／None。解説の T キーは en_de・en_fr の adv_choose・rv_q・pr_q・inv*・cleft_*・mixed_*・unreal_*・fperf・fprog・rv_*・pr_*・dc_*。
語彙テーマ global・economy（en_vocab、en_de・en_fr に訳）、読解文 level 11（en_texts の 8 本）
Klasse 11: future-perfect-und-future-progressive gemischte-bedingungssaetze it-s-time-would-rather-und-had-better berichtsverben-und-indirekte-rede wortschatz-globalisierung-und-migration verbindungswoerter-in-der-eroerterung ✓
Klasse 12: inversion hervorhebung-mit-cleft-sentences passiv-mit-berichtsverben wortschatz-wirtschaft-und-arbeitswelt leseverstehen-anspruchsvolle-texte sprachmittlung-und-formelle-texte ✓
Klasse 13: zeitformen-und-bedingungssaetze-im-abitur satzbau-und-stil indirekte-rede-und-passiv-im-abitur wortschatz-fuer-das-abitur typische-fehler-im-abitur sprachmittlung-und-textproduktion-im-abitur ✓
FR / Anglais（école élémentaire は Programmes de LVER, arrêté du 26 février 2026（BO n° 12 du 19 mars 2026、CE1・CE2 は pré-A1、6e 入学時に A1）、collège・lycée は arrêté du 5 mai 2025（BO n° 22 du 29 mai 2025、3e で A2〜B1、lycée で B2））— country `fr`、subject `english`（name「Anglais」、sort 3）、grade は ce1〜terminale（CP はなし）。
言語パック `tools/en_fr.py`（T をフランス語に、tu で話しかける。t() が « » と : ; ? ! の前にノーブレークスペースを入れる。FR（単語の訳）・THEME・FALSE_FRIENDS（actually, library, eventually, sensible …）・PHRASAL_L1（phrasal verbs の訳）・ERR（francophones のよくある間違い：I have 15 years, I am agree, since three years, informations, explain me, the people is …）・SIT（en_read の SIT と同じキーで、フランス語話者の間違いを誤答に）・DIA_FIX（I’m from Germany → France））。
en_core.phrasal・errors と en_read.situation・dialogue はパックに PHRASAL_L1・ERR・SIT・DIA_FIX があればそれを使う（de は従来どおり）。
単元は `tools/en_fr_<grade>.py` の UNITS、`tools/en_fr_units.py` の U(…, sets) で、sets に `ref("klasse-6", "present-progressive", [フランス語のセット名 5 つ])` と書くと Deutschland の単元のセットの作り方をそのまま使い、問題はフランス語のパックで作る（seed は 125000 + 100 × n + 番号、n は ce1 2 … premiere 11）。英語の文の Germany は France に（SWAP）。
domain は G Grammaire／W Lexique／L Compréhension de l’écrit／K Interaction et médiation、standard_code は「Programme de langues vivantes (collège) · Grammaire」、seo_title は「Le présent simple – Anglais 6e : fiches d’exercices corrigées」。title・kb ≤ 60、ks ≤ 150。
生成：`python3 tools/en_run.py fr 6e [numéro|slug …]`、学年を足したら `python3 tools/en_fr_catalog.py`。トピックは topics.php の `topic_defs_english_fr()`（キーは de と同じ）。core.php の fr_elide() でフランス語の「de + 母音」を「d’」に（Fiches d’Anglais）
CE1: saluer-et-se-presenter les-nombres-et-les-jours les-couleurs-et-les-vetements les-animaux la-famille-et-le-corps ✓
CE2: le-materiel-scolaire-et-les-matieres la-nourriture-et-les-boissons la-meteo-et-les-saisons les-nombres-jusqu-a-100 l-heure ✓
CM1: to-be-i-am-you-are have-got-et-can la-maison les-loisirs la-ville-et-les-transports les-achats-et-l-argent ✓
CM2: to-be-pronoms-personnels have-got le-pluriel-des-noms a-an-this-that les-mots-interrogatifs lire-des-textes-courts dialogues-du-quotidien ✓
6e: possessifs-et-cas-possessif le-present-simple present-simple-questions-et-negation les-adverbes-de-frequence can-et-cant prepositions-de-temps-et-de-lieu l-heure-et-la-journee nombres-ordinaux-et-dates lexique-ecole-et-famille lexique-maison-animaux-et-loisirs comprehension-ecrite ✓
5e: le-present-en-be-ing present-simple-ou-be-ing le-preterit-de-be le-preterit-des-verbes-reguliers le-preterit-des-verbes-irreguliers le-preterit-questions-et-negation some-any-much-many comparatif-et-superlatif le-futur-will-et-going-to pronoms-complements-et-possessifs lexique-nourriture-vetements-et-achats lexique-ville-et-transports comprendre-un-texte dialogues-achats-cafe-et-voyages ✓
4e: le-present-perfect present-perfect-since-et-for present-perfect-ou-preterit le-preterit-en-be-ing les-conditionnelles-de-type-1 les-adverbes-de-maniere les-relatives les-modaux-et-leurs-equivalents pronoms-reflechis-et-pronoms lexique-voyages-sante-et-emotions lexique-medias-et-metiers comprendre-des-recits dialogues-chemin-telephone-et-invitations ✓
3e: present-perfect-en-be-ing le-past-perfect le-passif les-conditionnelles-de-type-2 le-discours-indirect gerondif-ou-infinitif les-question-tags les-faux-amis lexique-environnement-et-nature comprendre-des-articles-et-des-recits mediation-que-dire-en-anglais ✓
seconde: les-conditionnelles-de-type-3 le-passif-a-tous-les-temps questions-et-ordres-au-discours-indirect les-participes-et-les-relatives les-mots-de-liaison les-verbes-a-particule la-formation-des-mots lexique-travail-et-societe comprendre-des-textes-informatifs lettres-et-e-mails-formels ✓
premiere: les-temps-en-revision les-modaux-au-passe i-wish-et-if-only les-conditionnelles-en-revision collocations-et-verbes-a-particule erreurs-frequentes-des-francophones lexique-sciences-technologie-et-societe comprendre-des-textes-argumentatifs mediation-et-langue-formelle ✓
terminale: l-inversion la-mise-en-relief les-conditionnelles-mixtes it-s-time-i-d-rather-et-had-better le-futur-anterieur-et-le-futur-progressif les-verbes-introducteurs le-passif-des-verbes-de-rapport les-connecteurs-de-l-argumentation lexique-mondialisation-et-economie comprendre-des-textes-du-baccalaureat erreurs-a-eviter-au-baccalaureat ✓（多くは ref で DE Klasse 11–13 の単元のセット）
FR / Anglais は CE1〜terminale まで完了。CP は必要なら後で

IT / Inglese（Indicazioni nazionali per il curricolo 2012：primaria A1・secondaria di primo grado A2、Indicazioni nazionali per i licei DM 211/2010：B2）— country `it`、subject `english`（name「Inglese」、sort 3）、grade は classe-prima〜quinta-liceo（数学と同じ 13 学年）。
言語パック `tools/en_it.py`（T をイタリア語に、tu で話しかける。« » は空白なし。IT（単語の訳）・THEME・FALSE_FRIENDS（actually, library, sensible, camera, factory, argument, magazine, educated, pretend …）・PHRASAL_L1・ERR（italiani のよくある間違い：I have 15 years, depends from, older of me, informations, I did a mistake …）・SIT・DIA_FIX（Italy））。
単元は `tools/en_it_<grade>.py`（grade の - は _）の UNITS、`tools/en_it_units.py` の U(…, sets)。sets は ref で DE の単元のセット（classe-prima〜terza = DE Klasse 3–4、quarta・quinta = Klasse 5、prima-media = 6、seconda-media = 7、terza-media = 8、prima-liceo = 9、seconda-liceo = 10、terza〜quinta-liceo = 11〜13）。seed は 126000 + 100 × n + 番号（n は classe-prima 1 … quinta-liceo 13）。SWAP で Germany → Italy、Bonn → Bologna。
standard_code は「Indicazioni nazionali · Inglese, scuola primaria · Grammatica」「Indicazioni nazionali per i licei · Lingua inglese · Lessico」、seo_title は「Il present simple – Inglese classe quinta: schede ed esercizi con soluzioni」。lesson は it_common.lesson（Come si fa → Esempio → Errori frequenti）。
生成：`python3 tools/en_run.py it classe-quinta [numero|slug …]`、学年を足したら `python3 tools/en_it_catalog.py`。トピックは topics.php の `topic_defs_english_it()`（キーは de と同じ）
IT / Inglese は classe prima〜quinta liceo（109 単元）まで完了

CN / 英语（义务教育英语课程标准（2022年版）：三年级〜九年级、普通高中英语课程标准（2017年版2020年修订）：高一〜高三）— country `cn`、subject `english`（name「英语」、sort 3）、grade `grade-3`〜`grade-12`（三年级〜高三）。
言語パック `tools/en_cn.py`（T を简体中文に、引号は“ ”。CN（単語の訳）・THEME・FALSE_FRIENDS は中国語には同源語がないので「易混词」（borrow/lend、watch/see、quiet/quite、advice/advise など。行どうしで語や訳が重ならないようにする）・PHRASAL_L1・ERR（中国の生徒のよくある間違い：although … but、because … so、open the light、I very like、there have、eat medicine、he/she の混同など。T に err_ キー）・SIT・DIA_FIX（China））。
単元は `tools/en_cn_grade_N.py` の UNITS、`tools/en_cn_units.py`（seed は 127000 + 100 × 学年 + 番号、lesson は cn_common.lesson（怎么想 → 例题 → 常见错误）、SWAP で Germany → China、Bonn → Hangzhou、q・e の「： 」などの後の空白を消す）。ref の対応：三年级 = DE Klasse 3、四年级 = Klasse 3〜4、五年级 = Klasse 4、六年级 = Klasse 4〜5、七年级 = 5、八年级 = 6、九年级 = 7＋Klasse 8 の passiv、高一 = 8〜9（falsche-freunde は confusing-words（易混词））、高二 = 10〜11、高三 = 12〜13。slug は英語。
standard_code は「义务教育英语课程标准 · 三级（7～9年级） · 语法知识」「普通高中英语课程标准 · 选择性必修课程 · 词汇知识」（domain は 语法知识／词汇知识／阅读理解／交际与表达）、seo_title は「现在完成时｜九年级英语练习题（附答案）」。
生成：`python3 tools/en_run.py cn grade-9 [番号|slug …]`、学年を足したら `python3 tools/en_cn_catalog.py`、そのあと `python3 tools/build_cjk_font.py`。トピックは topics.php の `topic_defs_english_cn()`（キーは de と同じ）、core.php の subject_standard()・grade_standard() に cn/english
CN / 英语 は三年级〜高三（109 単元）まで完了

KR / 영어（2022 개정 영어과 교육과정：초등학교 3~6학년, 중학교, 고등학교는 공통영어1·2（grade-10）・영어Ⅰ·Ⅱ（grade-11）・영어 독해와 작문（grade-12））— country `kr`、subject `english`（name「영어」、sort 3）、grade `grade-3`〜`grade-12`（고등학교 N학년）。
言語パック `tools/en_ko.py`（T を韓国語に。**{w}・{form} などの直後に助詞を付けない**（“{w}”의、矢印、コロンで書く）。KO（単語の訳）・THEME・FALSE_FRIENDS はコングリッシュ（노트북 → laptop／notebook = 공책、커닝、콘센트、헬스장、파이팅、점퍼、미팅、borrow/lend など 34 行）・ERR（韓国の生徒の間違い：I’m boring／bored、contact to、enter into、go to home、go to shopping、resemble with、冠詞の脱落、eat medicine。T に err_bored などのキー）・SIT（mobile の誤答に handphone）・DIA_FIX（Korea））。
単元は `tools/en_ko_grade_N.py`（cn と同じ slug・ref、韓国語の文）、`tools/en_ko_units.py`（seed は 128000 + 100 × 学年 + 番号、lesson は kr_common.lesson、SWAP で Germany → Korea、Bonn → Busan、seo_title「현재완료 | 중학교 3학년 영어 학습지 (정답 포함)」、standard_code「2022 개정 영어과 교육과정 · 중학교 1~3학년군 · 언어 형식」、standard_url は NCIC）。grade-10 の confusing-words は「콩글리시와 헷갈리는 말」。
生成：`python3 tools/en_run.py kr grade-9 [番号|slug …]`、学年を足したら `python3 tools/en_ko_catalog.py`、そのあと `python3 tools/build_cjk_font.py`。トピックは topics.php の `topic_defs_english_kr()`、core.php の subject_standard()・grade_standard() に kr/english
KR / 영어 は초등 3학년〜고등학교 3학년（109 単元）まで完了

TW / 英語（十二年國民基本教育課程綱要 語文領域—英語文（108課綱）：第二〜第五學習階段）— country `tw`、subject `english`（name「英語」、sort 3）、grade `grade-3`〜`grade-12`（國小三年級〜高中三年級）。
中国の英語（en_cn*）を OpenCC s2twp と臺灣の語（現在簡單式・關係子句・間接引述・附加問句・不定詞・介系詞・助動詞・片語動詞・頻率副詞・受格・字彙・單字・介副詞・連接詞・捷運・公車・餐廳・會考・學測・NT$、引号は「」）に直して作った：言語パック `tools/en_tw.py`、単元 `tools/en_tw_grade_N.py`（slug・ref は cn と同じ）、`tools/en_tw_units.py`（seed は 129000 + 100 × 学年 + 番号、lesson は cn_common.lesson の見出しを繁體字に）。
standard_code は「十二年國教課綱 英語文 · 第四學習階段（國中） · 語言知識（文法與句構）」、standard_url は naer の英語文課程綱要 PDF、seo_title は「現在完成式｜國中九年級英語練習題（附答案）」。學測の問題形式は綜合測驗・中譯英・英文作文（語法填空・單句改錯は使わない）。
生成：`python3 tools/en_run.py tw grade-9 [番号|slug …]`、学年を足したら `python3 tools/en_tw_catalog.py`、そのあと `python3 tools/build_cjk_font.py`。トピックは topics.php の `topic_defs_english_tw()`、core.php の subject_standard()・grade_standard() に tw/english
TW / 英語 は國小三年級〜高中三年級（109 単元）まで完了

VN / Tiếng Anh（Chương trình môn Tiếng Anh, Chương trình GDPT 2018：tiểu học lớp 3–5 は bậc 1、THCS は bậc 2、THPT は bậc 3）— country `vn`、subject `english`（name「Tiếng Anh」、sort 3）、grade `lop-3`〜`lop-12`。
言語パック `tools/en_vi.py`（T をベトナム語に。VI（単語の訳）・THEME・FALSE_FRIENDS（borrow/lend などの từ dễ nhầm）・PHRASAL_L1。ERR・SIT の英語の文は en_cn と同じ（Mặc dù… nhưng、Vì… nên、mở đèn、rất thích、uống thuốc は中国語話者と同じ間違い。Beijing → Hanoi））。
単元は `tools/en_vi_lop_N.py`（slug・ref は中国の英語と同じ、文はベトナム語）、`tools/en_vi_units.py`（seed は 131000 + 100 × 学年 + 番号、lesson は vn_common.lesson（Cách làm → Ví dụ → Lỗi thường gặp）、SWAP で Germany → Vietnam、Bonn → Da Nang）。
standard_code は「Chương trình môn Tiếng Anh (GDPT 2018) · Trung học cơ sở (bậc 2) · Ngữ pháp」（domain は Ngữ pháp／Từ vựng／Đọc hiểu／Giao tiếp và viết）、standard_url は Thông tư 32（vn_common.STD_URL）、seo_title は「Thì hiện tại hoàn thành – Tiếng Anh lớp 9: phiếu bài tập có đáp án」。
lớp 9 は thi vào lớp 10、lớp 12 は thi tốt nghiệp THPT（trắc nghiệm、viết luận なし。sắp xếp câu・câu đồng nghĩa）。
生成：`python3 tools/en_run.py vn lop-9 [番号|slug …]`、学年を足したら `python3 tools/en_vi_catalog.py`。トピックは topics.php の `topic_defs_english_vn()`、core.php の subject_standard()・grade_standard() に vn/english
VN / Tiếng Anh は lớp 3〜lớp 12（109 単元）まで完了

TH / ภาษาอังกฤษ（หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560 กลุ่มสาระการเรียนรู้ภาษาต่างประเทศ）— country `th`、subject `english`（name「ภาษาอังกฤษ」、sort 3）、grade `prathom-3`〜`prathom-6`・`matthayom-1`〜`matthayom-6`（ป.1–2 はなし）。
言語パック `tools/en_th.py`（T をタイ語に。TH（単語の訳）・THEME・FALSE_FRIENDS（borrow/lend などの คำที่มักสับสน）・PHRASAL_L1。ERR・SIT の英語の文は en_cn と同じ（แม้ว่า…แต่、เพราะ…จึง、เปิดไฟ、ชอบมาก、กินยา は中国語話者と同じ間違い。Beijing → Bangkok））。
単元は `tools/en_th_<grade>.py`（slug・ref は中国の英語と同じ：ป.3 = grade-3 … ม.6 = grade-12、文はタイ語）、`tools/en_th_units.py`（seed は 132000 + 100 × 学年（ป.N = N、ม.N = 6 + N）+ 番号、lesson は th_common.lesson（วิธีคิด → ตัวอย่าง → ข้อผิดพลาดที่พบบ่อย）、SWAP で Germany → Thailand、Bonn → Chiang Mai）。
standard_code は「หลักสูตรแกนกลางฯ ภาษาต่างประเทศ (ภาษาอังกฤษ) · ช่วงชั้น ม.1–3 · ไวยากรณ์」（domain は ไวยากรณ์／คำศัพท์／การอ่าน／การสื่อสารและการเขียน）、standard_url は academic.obec.go.th、seo_title は「Present perfect ภาษาอังกฤษ ม.3 – แบบฝึกหัดพร้อมเฉลย」。
ม.3 は O-NET・สอบเข้า ม.4、ม.6 は TCAS の TGAT・A-Level（選択式、作文なし）。タイ語の文に二重の空白を書かない（区切りは「; 」）。
生成：`python3 tools/en_run.py th matthayom-3 [番号|slug …]`、学年を足したら `python3 tools/en_th_catalog.py`。トピックは topics.php の `topic_defs_english_th()`、core.php の subject_standard()・grade_standard() に th/english
TH / ภาษาอังกฤษ は ป.3〜ม.6（109 単元）まで完了

ID / Bahasa Inggris（Capaian Pembelajaran Bahasa Inggris, Kurikulum Merdeka, BSKAP No. 046/H/KR/2025：kelas 3–4 Fase B、5–6 Fase C、7–9 Fase D、10 Fase E、11–12 Fase F）— country `id`、subject `english`（name「Bahasa Inggris」、sort 3）、grade `kelas-3`〜`kelas-12`。
言語パック `tools/en_id.py`（T をインドネシア語に、kamu で話しかける。ID（単語の訳）・THEME・FALSE_FRIENDS（borrow/lend などの kata yang sering tertukar）・PHRASAL_L1。ERR・SIT の英語の文は en_cn と同じ（meskipun… tetapi、karena… maka、menyalakan lampu、sangat suka、minum obat、dia → he/she は中国語話者と同じ間違い。Beijing → Jakarta））。
単元は `tools/en_id_kelas_N.py`（slug・ref は中国の英語と同じ：kelas N = grade-N、文はインドネシア語）、`tools/en_id_units.py`（seed は 133000 + 100 × kelas + 番号、lesson は id_common.lesson（Cara berpikir → Contoh → Kesalahan yang sering terjadi）、SWAP で Germany → Indonesia、Bonn → Bandung）。
standard_code は「Capaian Pembelajaran Bahasa Inggris · Fase D · Tata bahasa」（domain は Tata bahasa／Kosakata／Membaca／Komunikasi dan menulis）、standard_url は id_common.STD_URL、seo_title は「Present perfect – Bahasa Inggris Kelas 9 SMP: Latihan Soal dengan Kunci Jawaban」。
kelas 12 は TKA（Bahasa Inggris は SMA の必須科目）と UTBK-SNBT（Literasi dalam Bahasa Inggris）。どちらも選択式で作文なし。
生成：`python3 tools/en_run.py id kelas-9 [番号|slug …]`、学年を足したら `python3 tools/en_id_catalog.py`。トピックは topics.php の `topic_defs_english_id()`、core.php の subject_standard()・grade_standard() に id/english
ID / Bahasa Inggris は Kelas 3〜Kelas 12（109 単元）まで完了

MX / Inglés（Nueva Escuela Mexicana: Programa sintético 2024, campo formativo Lenguajes (inglés)：primaria 3.º–4.º = Fase 4、5.º–6.º = Fase 5、secundaria = Fase 6。bachillerato は MCCEMS（inglés））— country `mx`、subject `english`（name「Inglés」、sort 3）、grade `3-primaria`〜`6-primaria`・`1-secundaria`〜`3-secundaria`・`1-bachillerato`〜`3-bachillerato`（name「1.er año de bachillerato」、sort 10〜12、unit.php で 15〜18 歳）。
言語パック `tools/en_mx.py`（T をメキシコのスペイン語に、tú で話しかける。引用符は “ ”。MX（単語の訳：playera・chamarra・recámara・alberca・camión・celular・jitomate）・THEME・FALSE_FRIENDS（actually/actualmente、library/librería、embarrassed/embarazada、carpet/carpeta、exit/éxito、realize/realizar、molest/molestar …）・PHRASAL_L1・ERR（en_it と同じキー：I have 15 years、I am agree、depends of、explain me、informations、married with …）・SIT・DIA_FIX（Mexico）、時計は「reloj de manecillas」）。
単元は `tools/en_mx_<grade>.py`（grade の - は _。slug・ref は中国・インドネシアの英語と同じ：3-primaria = grade-3 … 3-bachillerato = grade-12）、`tools/en_mx_units.py`（seed は 134000 + 100 × n + 番号、n は 3-primaria 3 … 3-bachillerato 12、lesson は es_common.lesson（Cómo se hace → Ejemplo → Errores frecuentes）、SWAP で Germany → Mexico、Bonn → Guadalajara）。
standard_code は「Programa sintético, Lenguajes (inglés) · Fase 6 · Gramática」「MCCEMS · Inglés, bachillerato · Vocabulario」（domain は Gramática／Vocabulario／Comprensión lectora／Comunicación y escritura）、standard_url は mx_common.STD_URL（Fase ごと）と MCCEMS の Progresiones PDF、seo_title は「Present perfect – Inglés 3.er grado de secundaria: ejercicios con respuestas」。
生成：`python3 tools/en_run.py mx 1-secundaria [número|slug …]`、学年を足したら `python3 tools/en_mx_catalog.py`。トピックは topics.php の `topic_defs_english_mx()`、core.php の subject_standard()・grade_standard() に mx/english
MX / Inglés は 3.er grado de primaria〜3.er año de bachillerato（109 単元）まで完了

BR / Inglês（BNCC：Língua Inglesa は Ensino Fundamental – Anos Finais（6º〜9º ano）、Ensino Médio は Linguagens e suas Tecnologias）— country `br`、subject `english`（name「Inglês」、sort 3）、grade `6-ano`〜`9-ano`・`1-serie`〜`3-serie`。
言語パック `tools/en_br.py`（T をブラジルのポルトガル語に、você で話しかける。BR（単語の訳）・THEME・FALSE_FRIENDS（actually/atualmente、library/livraria、pretend/pretender、push/puxar、college/colégio、parents/parentes、lunch/lanche、exquisite/esquisito、prejudice/prejuízo、data/data …。good と false の語が行どうしで重ならないようにする）・PHRASAL_L1。ERR・SIT は en_mx と同じ（Happy cumpleaños! → Happy aniversário!）、DIA_FIX（Brazil））。
単元は `tools/en_br_<grade>.py`、`tools/en_br_units.py`（seed は 135000 + 100 × n + 番号、n は 6-ano 6 … 3-serie 12、lesson は br_common.lesson、SWAP で Germany → Brazil、Bonn → Curitiba）。slug・ref はメキシコの英語と同じ：6º ano = mx 3〜5-primaria（16）、7º ano = 6-primaria＋1-secundaria（18）、8º = 2-secundaria、9º = 3-secundaria、1ª〜3ª série = 1〜3-bachillerato。
standard_code は「BNCC Língua Inglesa · 9º ano · Conhecimentos linguísticos」「BNCC Ensino Médio · Linguagens (Língua Inglesa) · Leitura」（domain は Conhecimentos linguísticos／Vocabulário／Leitura／Oralidade e escrita）、standard_url は br_common.STD_URL と br_sci.STD_URL_EM、seo_title は「Present perfect – Inglês 9º ano: atividades com gabarito」。3ª série は ENEM・vestibulares。
生成：`python3 tools/en_run.py br 9-ano [número|slug …]`、学年を足したら `python3 tools/en_br_catalog.py`。トピックは topics.php の `topic_defs_english_br()`、core.php の subject_standard()・grade_standard() に br/english
BR / Inglês は 6º ano〜3ª série（109 単元）まで完了

TR / İngilizce（Türkiye Yüzyılı Maarif Modeli, İngilizce Dersi Öğretim Programı 2024：temel eğitim 2.〜8. sınıf、ortaöğretim 9.〜12. sınıf）— country `tr`、subject `english`（name「İngilizce」、sort 3）、grade `2-sinif`〜`12-sinif`。
言語パック `tools/en_tr.py`（T をトルコ語に、sen で話しかける。**{w}・{form}・{n} の直後に接尾辞を付けない**（“{w}” kelimesinin… の形）。TR（単語の訳）・THEME・FALSE_FRIENDS（トルコ語に入った語：sempatik/sympathetic、aktüel/actual、pasta/cake、spiker/speaker、kolej/college、klima/climate、magazin、pansiyon、karton、ajanda、hostes…と borrow/lend などの混同語）・PHRASAL_L1。ERR は en_mx と en_ko の bored・contact・enter・go_home・go_shopping・resemble（I am agree、depends from、married with、listen music、go to home は トルコ語話者にも多い）、SIT は en_mx、DIA_FIX（Turkey））。
単元は `tools/en_tr_N_sinif.py`（slug・ref はメキシコの英語と同じ：2-sinif = mx 3-primaria … 8-sinif = 3-secundaria、9・10 = 1・2-bachillerato、11-sinif = 3-bachillerato の前半 6、12-sinif = 後半 6）、`tools/en_tr_units.py`（seed は 136000 + 100 × sınıf + 番号、lesson は tr_common.lesson（Nasıl düşünürüz? → Örnek → Sık yapılan hatalar）、SWAP で Germany → Turkey、Bonn → İzmir）。9-sinif の confusing-words はトルコ語の yanıltıcı kelimeler。
standard_code は「Maarif Modeli İngilizce · 8. Sınıf · Dil bilgisi」（domain は Dil bilgisi／Kelime bilgisi／Okuma／İletişim ve yazma）、standard_url は tymm.meb.gov.tr の İngilizce dersi temel eğitim・9-12 のページ、seo_title は「Present perfect – 8. Sınıf İngilizce: Çalışma Kâğıdı ve Cevaplı Test」。8. sınıf は LGS、12. sınıf は YKS-YDT（選択式）。
生成：`python3 tools/en_run.py tr 8-sinif [numara|slug …]`、学年を足したら `python3 tools/en_tr_catalog.py`。トピックは topics.php の `topic_defs_english_tr()`、core.php の subject_standard()・grade_standard() に tr/english
TR / İngilizce は 2. Sınıf〜12. Sınıf（109 単元）まで完了

ES / Inglés（LOMLOE：Lengua Extranjera、Primaria RD 157/2022・ESO RD 217/2022・Bachillerato RD 243/2022（Lengua Extranjera I・II））— country `es`、subject `english`（name「Inglés」、sort 3）、grade `3-primaria`〜`6-primaria`・`1-eso`〜`4-eso`・`1-bachillerato`・`2-bachillerato`。
メキシコの英語（en_mx*）をスペインのスペイン語に直して作った：言語パック `tools/en_es.py`（ES：zumo・patata・camiseta・jersey・coche・autobús・móvil・billete・ordenador ではなく portátil・deberes・piscina・vaqueros、menos cuarto、vosotros、reloj de agujas、DIA_FIX は Spain）、
単元は `tools/en_es_<grade>.py`（3〜6-primaria = mx 3〜6-primaria、1〜3-eso = mx 1〜3-secundaria、4-eso = mx 1-bachillerato、1-bachillerato = mx 2-bachillerato、2-bachillerato = mx 3-bachillerato。地名はスペインに）、`tools/en_es_units.py`（seed は 137000 + 100 × n + 番号、n は 3-primaria 3 … 2-bachillerato 12、SWAP で Germany → Spain、Bonn → Valencia）。
standard_code は「LOMLOE ESO · Lengua Extranjera (Inglés) · Gramática」「LOMLOE Bachillerato · Lengua Extranjera II (Inglés) · Vocabulario」、standard_url は es_common.STD_URL・STD_URL_ESO・STD_URL_BACH、seo_title は「Present perfect – Inglés 3.º de ESO: fichas con soluciones」。2.º de Bachillerato は PAU。
生成：`python3 tools/en_run.py es 1-eso [número|slug …]`、学年を足したら `python3 tools/en_es_catalog.py`。トピックは topics.php の `topic_defs_english_es()`、core.php の subject_standard()・grade_standard() に es/english
ES / Inglés は 3.º de Primaria〜2.º de Bachillerato（109 単元）まで完了。アルゼンチン（ar/english）は ar_run.py と同じやり方で en_es から作れる

AR / Inglés（NAP de Lenguas Extranjeras, Res. CFE 181/12：primaria 3.er〜6.º grado・secundaria 1.er〜6.º año）— country `ar`、subject `english`（name「Inglés」、sort 3）、grade `3-grado`〜`6-grado`・`1-ano`〜`6-ano`。
España の英語の単元（en_es_<grade>.py）を `tools/en_ar_units.py` がそのまま使う（3〜6-grado = es 3〜6-primaria、1〜4-ano = es 1〜4-eso、5・6-ano = es 1・2-bachillerato）。文は ar_common.apply で voseo・語・学年名に、英文の地名は EN（Valencia → Córdoba、Mallorca → Bariloche、paella → empanadas など）、PAU → exámenes de ingreso。
言語パック `tools/en_ar.py`（en_es の T・ES をアルゼンチン式に：birome, cartuchera, remera, campera, pileta, colectivo, subte, celular, heladera, placard…）。seed は 138000 + 100 × n + 番号（n は 3-grado 3 … 6-ano 12）。ar_common.leaks が残ると止まる（言語名の español・castellano は可）。
standard_code は「NAP Lenguas Extranjeras (inglés) · ciclo básico de la secundaria · Gramática」、standard_url は educ.ar の NAP Lenguas Extranjeras、seo_title は「Present perfect – Inglés 3.er año: fichas con respuestas」。
生成：`python3 tools/en_run.py ar 1-ano [número|slug …]`、学年を足したら `python3 tools/en_ar_catalog.py`。トピックは topics.php の `topic_defs_english_ar()`（es を voseo に）、core.php の subject_standard()・grade_standard() に ar/english
AR / Inglés は 3.er grado〜6.º año（109 単元）まで完了

CH / Englisch（Lehrplan 21, Englisch als erste Fremdsprache ab der 3. Klasse (FS1E)；Gymnasium は Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 2024）— country `ch`、subject `english`（name「Englisch」、sort 3）、grade `klasse-3`〜`klasse-9`・`gymnasium-1`〜`gymnasium-4`。
Deutschland の英語の単元（en_de_kN の UNITS、言語パック en_de.P）を `tools/en_ch_units.py` がそのまま使う（klasse-3〜9 = DE Klasse 3〜9、gymnasium-1〜4 = DE Klasse 10〜13）。chx() でスイス式に（ss、«…»、Abitur → Matura、Oberstufe → Gymnasium、Grundschule → Primarschule、das Tram、Velo、Klasse N → N. Klasse）、英文は SWAP（Germany → Switzerland、Bonn → Bern、cars → watches）。
seed は 139000 + 100 × n + 番号（n は klasse-N が N、gymnasium-N が 9 + N。問題が足りないときは +7 ずつ）。LEAKS（ß・Deutschland・Abitur・Oberstufe・Germany・„ など）が残ると止まる。
standard_code は「Lehrplan 21 Englisch · FS1E.5 Sprache(n) im Fokus: Grammatik」「RLP Englisch (Gymnasiale Maturitätsschulen) · Wortschatz」、seo_title は「Present Perfect – Englisch 7. Klasse: Arbeitsblätter mit Lösungen」。
生成：`python3 tools/en_run.py ch klasse-7 [Nummer|slug …]`、学年を足したら `python3 tools/en_ch_catalog.py`。トピックは topic_defs_english_de を共用、core.php の subject_standard()・grade_standard() に ch/english
CH / Englisch は 3. Klasse〜Gymnasium 4. Klasse（109 単元）まで完了

BE-FR / Anglais（Fédération Wallonie-Bruxelles：référentiel de langues modernes du tronc commun（P3–S3、refLM）、compétences terminales en langues modernes（S4–S6））— country `be-fr`、subject `english`（name「Anglais」、sort 3）、grade `p3`〜`p6`・`s1`〜`s6`（LM1 は P3 から）。
France の英語の単元（en_fr_<grade>.py、言語パック en_fr.P）を `tools/en_befr_units.py` がそのまま使う（p3 = ce2 … s3 = 3e、s4〜s6 = seconde〜terminale。CE1 は使わない）。文は be_common._fr_node（septante、dîner/souper、CE1D・CESS、ベルギーの都市）、英文は SWAP（France → Belgium）。FR_VILLES の Nice は外す（Nice to meet you）、英文の Bruxelles は Brussels に。S3 では CE1D を「les examens」に。
seed は 141000 + 100 × n + 番号（n は p3 3 … s6 12、足りないときは +7）。standard_code は「Référentiel de langues modernes (tronc commun) · Grammaire」「Compétences terminales · Langues modernes (anglais) · Lexique」、standard_url は ifpc の refLM.pdf と gallilex 23977_001.pdf。
生成：`python3 tools/en_run.py be-fr s2 [numéro|slug …]`、学年を足したら `python3 tools/en_befr_catalog.py`。トピックは topic_defs_english_fr を共用、core.php の subject_standard()・grade_standard() に be-fr/english
BE-FR / Anglais は 3e primaire〜6e secondaire（97 単元）まで完了

BE-VL / Engels（eindtermen Engels eerste, tweede en derde graad secundair onderwijs, Vlaanderen。Engels は secundair から）— country `be-vl`、subject `english`（name「Engels」、sort 3）、grade `secundair-1`〜`secundair-6`（4〜6 は英語だけの学年、unit.php で 15〜17 歳）。
Nederland の英語の単元（en_nl_<grade>.py、言語パック en_nl を DIA_FIX だけ Belgium にした Pack）を `tools/en_bevl_units.py` がそのまま使う（secundair-1 = groep 7＋8、2 = klas 1、3 = klas 2、4 = klas 3、5 = klas 4＋klas 5 の前半 9、6 = klas 5 の後半 6＋klas 6）。
文は be_common._vl_node（Vlaams：gsm, kasticket, frieten …。言語の「Nederlandse」は守る）、meta の「Engels klas 5 (havo/vwo):」は学年名に、eindexamen・centraal examen → examen、英文は SWAP（the Netherlands → Belgium、Utrecht → Ghent、tulip bulbs → chocolates）。LEAKS（VL_LEAKS＋Netherlands・Dutch・havo・vwo など）が残ると止まる。
seed は 146000 + 100 × n + 番号（足りないときは +7）。standard_code は「Eindtermen Engels eerste graad · Grammatica」、standard_url は onderwijsdoelen.be、seo_title は「Present perfect – Engels 3de jaar secundair: werkbladen met oplossingen」。
生成：`python3 tools/en_run.py be-vl secundair-3 [nummer|slug …]`、学年を足したら `python3 tools/en_bevl_catalog.py`。トピックは topic_defs_english_nl を共用、core.php の subject_standard()・grade_standard() に be-vl/english
BE-VL / Engels は 1ste〜6de jaar secundair（92 単元）まで完了

NL / Engels（kerndoelen moderne vreemde talen, SLO 2025：groep 5–8・klas 1–3、examenprogramma Engelse taal en cultuur havo/vwo：klas 4–6）— country `nl`、subject `english`（name「Engels」、sort 3）、grade `groep-5`〜`groep-8`・`klas-1`〜`klas-6`（klas-4・5 は「(havo/vwo)」、klas-6 は「(vwo)」。unit.php で klas 4 以上は bovenbouw）。
言語パック `tools/en_nl.py`（T をオランダ語に、je で話しかける。“…”。NL（単語の訳）・THEME・FALSE_FRIENDS（eventueel/eventually、braaf/brave、slim、chef、map、de brand、ik wil/I will、raar/rare、de stage …）・PHRASAL_L1・SIT（Nederlandstaligen の間違い：I have it cold、Congratulations with your birthday、I live here for three years）・DIA_FIX）。ERR は en_core の既定（ドイツ語話者と同じ間違い）で、解説は T の err_ キー。
単元は `tools/en_nl_<grade>.py`（オランダ語の slug・文）、すべて ref で DE の単元のセット（groep-5 = Klasse 3、groep-6 = 4、groep-7・8 = 5 の前半・後半、klas-1 = 6 … klas-4 = 9、klas-5 = 10＋11、klas-6 = 12＋13）。`tools/en_nl_units.py`（seed は 143000 + 100 × n + 番号、n は groep-N が N、klas-N が 8 + N、足りないときは +7。lesson は nl_common、SWAP で Germany → the Netherlands（She lives in ____ Germany は France に。the が要るため）、cars → tulip bulbs、Bonn → Utrecht、„…“ → “…”。LEAKS が残ると止まる）。
standard_code は「Kerndoelen Engels onderbouw vo (SLO) · Grammatica」「Examenprogramma Engelse taal en cultuur havo/vwo · Leesvaardigheid」、standard_url は SLO の kerndoelen MVT PDF と examenblad.nl の Engels。seo_title は「Present perfect – Engels klas 2: werkbladen met antwoorden」。
生成：`python3 tools/en_run.py nl klas-2 [nummer|slug …]`、学年を足したら `python3 tools/en_nl_catalog.py`。トピックは topics.php の `topic_defs_english_nl()`（キーは de と同じ、slug の頭で判定）、core.php の subject_standard()・grade_standard() に nl/english
NL / Engels は groep 5〜klas 6（109 単元）まで完了。en_nl.P は BE-VL（Vlaanderen）の Engels にも使える

PL / Język angielski（Podstawa programowa: język obcy nowożytny。szkoła podstawowa Dz.U. 2024 poz. 996：klasy 1–3（I etap）・klasy 4–8（II.1、A2+、egzamin ósmoklasisty）、liceum Dz.U. 2024 poz. 1019：wariant III.1（matura））— country `pl`、subject `english`（name「Język angielski」、sort 3）、grade `klasa-1`〜`klasa-8`・`liceum-1`〜`liceum-4`。
言語パック `tools/en_pl.py`（T をポーランド語に、ty で話しかける。„…”。PL（単語の訳）・THEME・FALSE_FRIENDS（aktualnie/actually、ewentualnie/eventually、sympatyczny、dres/dress、pensja/pension、recepta/receipt、data/data、konkurs …）・PHRASAL_L1・ERR（Polacy の間違い：I have 15 years、since three years、My mother is nurse（przedimek なし）、listen music、wait on、married with …）・SIT（Sto lat → A hundred years! など）・DIA_FIX（Poland））。
単元は `tools/en_pl_<grade>.py`（ポーランド語の slug・文）、ref で DE の単元のセット（klasa-1 = Klasse 3、klasa-2 = 4、klasa-3・4 = 5 の前半・後半、klasa-5 = 6 … klasa-8 = 9、liceum-1 = 10 … liceum-4 = 13）。セットを自前で書くときは sets に lambda E, V, X（klasa-1 rodzina-i-cialo）。`tools/en_pl_units.py`（seed は 144000 + 100 × n + 番号、n は klasa-N が N、liceum-N が 8 + N、足りないときは +7。lesson は pl_common、SWAP で Germany → Poland（She lives in ____ Germany は France）、Bonn → Kraków、„…“ → „…”）。
standard_code は「Podstawa programowa, język angielski (klasy 4–8) · Gramatyka」、standard_url は eli.gov.pl の Dz.U. 2024/996 と 2024/1019。seo_title は「Present perfect – język angielski, klasa 6: karty pracy z odpowiedziami」。
生成：`python3 tools/en_run.py pl klasa-6 [numer|slug …]`、学年を足したら `python3 tools/en_pl_catalog.py`。トピックは topics.php の `topic_defs_english_pl()`、core.php の subject_standard()・grade_standard() に pl/english（liceum の数学の行は english を除く）
PL / Język angielski は klasa 1〜liceum klasa 4（109 単元）まで完了

SE / Engelska（Lgr22：kursplanen i engelska, centralt innehåll i årskurs 1–3・4–6・7–9（nationella prov i åk 6 och 9）、Gy25：ämnesplanen i engelska, nivå 1–3）— country `se`、subject `english`（name「Engelska」、sort 3）、grade `arskurs-1`〜`arskurs-9`・`engelska-1`〜`engelska-3`（name「Engelska nivå N」、sort 10〜12、unit.php で 16〜19 歳と Gymnasieskolan）。
言語パック `tools/en_sv.py`（T をスウェーデン語に、du で話しかける。”…”。SV（単語の訳）・THEME・FALSE_FRIENDS（eventuellt/eventually、aktuell/actual、gift、chef、semester、glass、kind、rock、novell、biljon、barn、brand、vrist、sky …。両方の意味がある語（mening、simpel、lokal、kontrollera）は入れない）・PHRASAL_L1・ERR（svensktalande の間違い：I am 15 years、since three years、Yesterday went I、She is nurse、informations、listen on、wait on、married with、for two years ago、he broke the arm）・SIT・DIA_FIX（Sweden））。clock は se_common.klocka。
単元は `tools/en_se_<grade>.py`（スウェーデン語の slug・文）、ref で DE の単元のセット（arskurs-1 = Klasse 3、2 = 4、3・4 = 5 の前半・後半、5 = 6 … 8 = 9、arskurs-9 = 10、engelska-1〜3 = 11〜13）。`tools/en_se_units.py`（seed は 145000 + 100 × n + 番号、n は arskurs-N が N、engelska-N が 9 + N、足りないときは +7。lesson は se_common、SWAP で Germany → Sweden（She lives in ____ Germany は France）、Bonn → Uppsala、„…“ → ”…”）。
standard_code は「Lgr22 Engelska åk 4–6 · Grammatik」「Gy25 Engelska nivå 2 · Ordförråd」（domain は Grammatik／Ordförråd／Läsförståelse／Tala, skriva och samtala）、standard_url は Skolverket の kursplan engelska と syllabuswebb の ENGE。seo_title は「Present perfect – engelska årskurs 6: arbetsblad med facit」。
生成：`python3 tools/en_run.py se arskurs-6 [nummer|slug …]`、学年を足したら `python3 tools/en_se_catalog.py`。トピックは topics.php の `topic_defs_english_se()`、core.php の subject_standard()・grade_standard() に se/english
SE / Engelska は årskurs 1〜Engelska nivå 3（109 単元）まで完了

JP / 英語（アプリ用。jp は検索に出さない）— country `jp`、subject `english`（name「英語」、sort 6）、grade `grade-3`〜`grade-9`（小学3年生〜中学3年生）・`high-school-1`〜`high-school-3`（高校1〜3年生）。
言語パック `tools/en_ja.py`（T を日本語に、です・ます。JA（単語の訳）・THEME・FALSE_FRIENDS（和製英語：ノートパソコン/notebook、カンニング/cunning、コンセント/consent、マンション/mansion、トレーナー/trainer、クレーム/claim、ストーブ/stove、バイク/bike …）・PHRASAL_L1。ERR・SIT の英語の文は en_ko と同じ（I’m boring、contact to、go to home、take medicine など）、DIA_FIX（Japan））。
単元は `tools/en_ja_<grade>.py`（中学は日本の教科書の順に組みかえた：中1 に現在進行形と過去形、中2 に比較・不定詞と動名詞・受け身、中3 に現在完了進行形・分詞・間接疑問・仮定法と I wish）、ref で DE の単元のセット。`tools/en_ja_units.py`（seed は 147000 + 100 × n + 番号、n は grade-N が N、high-school-K が 9 + K。lesson は自前（考え方 → 例題 → よくあるまちがい）、SWAP で Germany → Japan、Bonn → Osaka）。
standard_code は「中学校学習指導要領 外国語（英語） · 文法」、seo_title は「現在完了｜中学3年生の英語プリント（答えつき）」。core.php の subject_standard()・grade_standard() に jp/english。アプリの MenuScienceComponent は jp でも英語のタイルを出す。
生成：`python3 tools/en_run.py jp grade-9 [番号|slug …]`、学年を足したら `python3 tools/en_ja_catalog.py`。JP / 英語 は小学3年生〜高校3年生（109 単元）まで完了

次の国の英語は GDP 順（イタリア・スペイン・日本以外のアジアなど）。言語パック en_xx.py と単元表 en_xx_kN.py を作り、en_run.py に国を足す。CH（Deutschschweiz）は topic_defs_english_de を共用できる

## 単元ページの形（2026-12-06 から全ページ）

- h1 のすぐ下で「10問ラウンド」（各セットから1問ずつ、やさしい順。まちがえた・まだ出ていない問題を先に）。その下にセット1〜10のボタン・レッスン・印刷・次の単元
- 単元JSONは今までどおり5セット×20問。ページ（unit.php）が各セットを前半・後半に分けて 10問×10セットにする（core.php の ten_mode・set_shape）
- 順位は「実力スコア」：最近の50問（ラウンドとセット）の正解 ＋ 仮の20問（60%）で計算（ws.js の skOf、端末の wsm:<単元>）。mq.php の a=mix（v=2）が qz_mskill の分布で上位◯%を返す。20人そろうまでは目安
- 文言は inc/mix_text.php（全言語。T と js_text に足す）
- 問題数（2026-12-12）：10問チャレンジの見出しの選択（.sn-nq）で 3・5・10・20・30・50・100 問を選べる（端末の ws:mxn、全ページ共通）。mixPick は N 問を各セットに均等に割り振る。ベスト・ランキング（mixStand・liveRank）は10問のときだけ。タイトルと「次の10問」は n10() で数を替える。解く前は「1 / 10」の代わりに選択を出す（.sn-pre）
- 復習（2026-12-12）：セットや10問チャレンジでまちがえた問題は端末の wsm:<単元> の m に残る（セットの問題も「セット番号-番号」の id）。30分以上あけて来たら、10問チャレンジは m の問題から出す（上に .rv-note）。解き終わりは「まちがえた問題をもう一度」を緑のボタンに。学年ページの上の .rv-box に復習がある単元（古い順に5つ）。印刷ページの上に「画面で解く」（.pr-quiz）。文言は inc/review_text.php。GA4 に review_round・review_open・print_to_quiz
- 続きから・残り（2026-12-12）：解いている途中の状態を端末の wsr:<key>（問題の id・何問目・点・答え）に1日残し、次に開くと続きから（上に .rs-note「はじめから」）。解いている途中は見出しの「3 / 10」の右に「はじめから」のボタン（.sn-re、restart()、GA4 に quiz_restart。340px 以下は矢印だけ）。進み具合のバーはなし。解いている間は見出しに正解数・まちがい数（.sn-tally、ベストの印の代わり）。1問目の正解は大きな花火と fsWord。解き終わりは星5つ（FX.stars：2割ごとに1つ、10問なら2問で1つ。点数が数え上がり、星が1つずつ金の火花で付く。5 は紙吹雪・花火・星が光る、4 は金の花火と少しの紙吹雪、3 は金の火花と nice6）。正解の印は日本語のページ（html lang ja）だけ〇、ほかの国は ✓（svgMark）。文言は inc/review_text.php（rsNote・rsReset）。GA4 に quiz_resume

- 追加問題（2026-12-17、算数・数学）：単元JSONの "more"（gzip した [[セット1の問題…], …] の base64）に、同じ生成スクリプトを seed をずらして動かした「数字の違う問題」を各セット最大60問。
  sync.php が sets_json の最後に {"more": …} として入れ、views は core.php の sets_of() で読む（more_of・has_more）。unit.php が10問チャレンジに data-more（api/more.php?p=…、読むだけ）を付け、
  ws.js は解いたことのある人には最初に（1.5秒まで待つ）、初めての人には4秒後に読み込む。10問チャレンジはまだ出ていない元の問題 → 追加問題 → 見た問題の順、セットの「もう一度」（fresh()）はまだ見ていない問題を先に。印刷・アプリは元の100問だけ
  作り方：`python3 tools/more_build.py run 1 2`（gen_*.py）・`run2 1 2 3`（国ごとの生成スクリプト RUNNERS。sitecustomize で子プロセスも seed をずらし、リポジトリには書かない）→ `merge` → `ports`（ie・nz・my）→ `nordic no`・`nordic dk`（Apertium）→ `python3 tools/enrich_types.py`。
  **算数・数学の単元を作り直した・足した・問題を増やしたら `python3 tools/more_build.py unit`**（生成スクリプトはファイルをまるごと書き直すので "more" は消える。引数なしで "more" のない単元をすべて、パスを渡すとその単元だけ。元の生成スクリプトを新しい seed で動かし、merge・ports・nordic・enrich_types まで行う）。
  追加問題を作れない単元は tools/more_none.json に入る。check.py は "more" の問題を検査し、"more" がなく more_none.json にもない算数の単元を警告する
- 型を足す（2026-12-17）：`tools/enrich_types.py` が、数字を除いた問題文の種類が 15 未満の算数・数学の単元（5〜7歳の学年と jp は除く）の各セットで、多い型の問題を6問（追加問題は12問）置き換える。
  E1 答え合わせ（元の問題＋「答えは X。正しい？」）、E2 逆に考える（答えが X になる問題はどれ）、E3 まちがい探し（式と答え4つ）、E4 □に入る数（式の問題）。文言は L（言語ごと）。新しい言語は L に足す
- 暗記カード（2026-12-16）：ws.js が .mx-tabs（なければ .qz-hook の後）に「暗記カード」のボタン（.fc-open）を足し、押すか #flashcards で assets/fc.js を読む。カードはページの全セットの問題（表：問題、裏：正解と解説、「選択肢を見る」）。「わかった／まだ」で端末の wsf:<単元>（Leitner の箱）に記録、1ラウンド20枚（まだ・新しい順）。文言は inc/flash_text.php。GA4 に flashcards_open・flashcards_round

## 成績ページ（/worksheets/me/、2026-12-17）

- ログインなし。端末に秘密の鍵（localStorage の ws:me = {k, c}）、サーバーは鍵の SHA-256 だけを持つ。名前・メールは受け取らない
- 引き継ぎコード（12 文字、0 O 1 I なし、表示は K7QM-4XPA-9TRD）を別の端末の成績ページで入れると、その端末も同じ学習者になる（その端末の成績は足される）。QR コードは me/?code=… を開く（cdnjs の qrcode-generator）
- 保存：ws.js の meSave がクイズを解き終わるたびに ws:meq に入れ、api/me.php の a=save で送る（セット番号、0 は10問チャレンジ。best は丸ごと解いたときだけ）。最初の1回で端末の記録（wsq:・wsm:・ws:day）も送る（a=new の imp）
- 表は ws_user（id・code）・ws_device（dkey・user_id）・ws_score（user_id・unit（app-ids.json の番号）・setno・best・plays・ok_sum・n_sum…）・ws_day（user_id・day・ok・q）・ws_day_sub（user_id・day・subj（国/教科）・ok・q（0 は端末から取り込んだ正解数だけ）・sec）。api/me.php が初回に CREATE TABLE IF NOT EXISTS
- グラフ（Studyplus ふう、2026-12-17）：「解いた問題数と正解率」「勉強時間」の 2 つ、日（7 日）・週（8 週）・月（6 か月）の切り替え（端末の ws:mep）、教科ごとの積み上げ（色は全期間で多い順の 8 教科、残りは「その他」）。時間は ws.js の this.ms（1 問 60 秒まで）＋1 問 5 秒（解説）、時間がない記録は 1 問 25 秒の目安（me_sec）。ws_day にあって ws_day_sub にない分は「その他」
- あとでログインを足すときは ws_login（provider・sub・user_id）を新しく作り、ログインした端末の ws_device をその user_id に向ける（今の表は変えない）
- ページは views/me.php（noindex、?lang= で言語）と assets/me.js、文言は inc/me_text.php（19 言語＋es-AR・es-MX・en-GB）。ヘッダーの「成績」ボタン（site_header）と、クイズの結果の下のリンク（WS_T.meLink）から開く

## みんなでクイズ ランキング（/worksheets/ranking/）

- ページの形は英語漬け.com の /mq/ranking.html に合わせる（views/ranking.php：見出しを低く・操作をぎゅっと、まだ解いていない人への箱 rk-start（その言語の国の教科へのリンク）、下の説明 rk-about、「上位 ◯%」を大きく＋ゲージ、この問題をもう一度。文言は inc/rank_text.php の 15 言語）
- 本体は eigo-duke.com の共通ファイル（`/common/php/mq.php`・`/common/js/mq.js`・`mq-geo.js`・`mq-rank.js`）。このリポジトリには `views/ranking.php`（ページの型枠）と `api/mq.php`（共通ファイルを読むだけ）だけ
- 集計テーブルは mq.php と同じ DB の qz_area・qz_done・qz_stat・qz_unit（mq.php が自動で作る。qz_stat・qz_unit は足すだけ）
- クラス：先生の端末に名前なしのクラス番号（16けた）を残し（localStorage の mq:cls、クラス名は端末の中だけ）、結果を qz_cres（クラス番号×単元×日、足すだけ）に記録。クラスの継続比較・上位 ◯% の表示はまだ（データだけためている）
- 文言は ja・en・zh（繁體）・zhs（简体、html lang zh-CN）・ko・id・tr・sv・vi・de・fr・it・es・pt（mq.js の W、mq-rank.js の T。soloTop・soloFew・soloOne も全言語）。apu2 のランキングは ?lang=de・?lang=ko・?lang=zh-CN・?lang=sv などで言語を切り替え（views/ranking.php の $RK）
- mq-geo.js の n・lv は [ja, en, zh, de, fr, it, es, pt, ko, zhs, id, tr, sv, vi] の 14 個。地域名は「その国のことば|English」、その国のことばで出す言語の番号は nl（kr は [8]、cn は [9, 2, 0]、id は [10]、tr は [11]、ch は [3, 4, 5]、se は [12]、vn は [13]、ないときは [0]）。国は 23（id 38 州・tr 81 県・ch 26 州を 2026-11-25、se 21 län・ng 37 州を 2026-11-26、vn 34 省・市（2025 年の統合後）とベトナム語の文言を 2026-11-29、nl 12 provincies・pl 16 województw・be 11（10 州＋Bruxelles、nl [4] で仏語名）・ar 24 provincias（nl [6]）・th 77 จังหวัด を 2026-11-30 に追加（国は 28。nl・pl・th は nl [] で English）。mq.php の page_area に be-vl・be-fr → be。MQ_VER・VER は 20261129a のまま）。生成は geo.py（eigo-duke 側の作業フォルダ）
- 共通ファイルを直すときは、ユーザーの手元の写しが古いことがある。前回納品した版（MQ_VER・VER の日付が新しいもの）をもとにする。MQ_VER（mq.php）と VER（mq.js）はそろえて上げる
- 国・地域のコードは mq-geo.js と mq.php の MQ_GEO をそろえる（新しい国を足したら両方に）
- GA4 のクイズのイベント（2026-12-10 から、ws.js の logPlay）：quiz_start・quiz_complete（quiz_kind first／repeat／miss）・quiz_abandon（途中で閉じた、pagehide）、quiz_set・score・questions・percent つき。DB はこれまでどおり各端末の最初の1回だけ（a=solo。10問チャレンジは set=mix）
- 単元ページの上の「まず3問」（2026-12-01 から）：mq.js の いちばん下の かたまり（英語漬け.com と共通）。.qz-hook と入れかえて、ページの100問から3問をその場で解かせる。1回目は図・穴うめ・「正しい」文、2回目からは「今日の3問」（まだ出していない問題をランダム）、セットの記録（wsq:）がある人は「復習の3問」（満点でないセットから。成績つきの .qz-hook は下に残す）。端末の qt:<単元> に回数・出した問題・前回の点。100問の成績には入れない。GA4 に quiz_try_start / quiz_try_answer / quiz_try_done / quiz_try_cta（mode・visit つき）。文言は mq.js の text()（ページの <html lang>。新しい言語の国を足したら text() にも足す）。止めるのは ?try=0 か data-qz-try="off"
- 管理画面 /mq/admin.html（eigo-duke.com）は 2026-11-26 からパスワードなし（mq.php の adm_ は認証しない。読むだけ）
- 分野で国をくらべる（?sub=math&fd=fractions）：分野は `site/worksheets/inc/fields.php`（mq_fields に 12 言語の名前、MQ_TOPIC_FIELD で各国のトピック → 分野、MQ_SCI_FIELD、トピックに入らない単元は slug で補う）。`php tools/build_mq_fields.php` が inc/mq-fields.json（分野 → 単元）を作る（Actions も FTP の前に実行）。api/mq.php の $MQ_FIELD_FILE で mq.php に渡し、k_filter が fd の単元だけに絞る。新しい国・トピックを足したら MQ_TOPIC_FIELD に入れる（build_mq_fields.php が分野なしの単元を数える）。単元ページの Ranking ボタンはその単元の分野の国別比較を開く
- ひとりで解いた結果の地域：結果の下に地域を選ぶ欄（mq-geo.js をそのとき読む）。選んだ地域は localStorage の mq:area（みんなでクイズと共通）。a=solo に rg を送り、mq.php が qz_sstat の地域の行と qz_srhist（ひとりで × 地域の点数分布）に記録。地域・国・世界の「上位 ◯%」は pos_calc（a=pos と共通、人数が MQ_RANK_MIN 未満は目安）の p。Texas・Ontario・BC のページは地域を選ばなくてもその州
- 英語漬け.com（2026-11-27）：ひとりで解いた結果の下に都道府県を選ぶ欄（mq.js の soloRk、mq:area に保存、次から a=solo に rg）。ランキングページ /mq/ranking.html は MQR_CONF.subjects に { k, n（表示名）, s（フォルダ：shakai・exam/koten など）, only（国でくらべない教科は "jp"：比較タブと国の選択を出さない） } と scope: "rg"。mq.js の jpOnly()：/sansu/・/sugaku/・/rika/ 以外は「せかい」の行を出さない。mq.php の k_filter は eigo-duke では sub をフォルダの LIKE '/x/%' にする
- 地域の順位（2026-11-27）：mq.php の rg_rank が国の中の地域の順位 [順位, 数, 仮か, ‰, 1つ上の地域, ‰] を pos_calc の rr に入れる（人数が足りない地域は仮データ＝せかい・国の正答率＋area_off）。表示は mq.js の .mq-rr（rrA・rrUp・rrTop）と ws.js の .sn-rr（core.php の soloRR・soloRRUp・soloRRTop）
- apu2 のひとりで解いた結果：送信と「国で上位 ◯%／◯位」（2〜9 人は順位、速すぎて数えないときは soloFast）は ws.js（mq.php の a=solo が返す c・w を使う）。見出しの Ranking ボタン（.sn-rk、スマホではタイトルの右）は ranking/?cc=…&k=ページ&src=b。mq.js の watchSolo・見出しの .sn-rkb・a=pos の「あなたの位置」は eigo-duke だけ（if (!APU)）

## アプリ（Expo の science アプリ。文法と同じ bunpo 画面で解く）

- 単元の番号：`tools/app_ids.json`（正本、500001 から。足すだけで変えない・使い回さない。アプリは bunpoCategory{番号} に問題と成績を保存する）。
  **単元を足したら `python3 tools/build_app_ids.py`** を実行して、tools/app_ids.json と site/worksheets/inc/app-ids.json をコミットする（check.py が番号のない単元をエラーにする）
- 問題の API：`site/worksheets/api/app.php`（読むだけ、gzip＋ETag）。a=countries（国と教科）・a=list&c=&s=（学年と単元）・a=unit&p=国/教科/学年/単元（100問。answer[0] が正解、図は blocks の fig（SVG、ダブルクォート・px）、表は tbl）・a=ui&lang=（アプリの文言）。
  a=countries の cur は国の教育課程の正式名称を入れた一文（アプリのトップの説明。新しい国は app.php の $cur に足す。なければ ws_country.standard）。
  HTML は文字に直す（分数 3/4、帯分数 2 3/4、上付き ², 循環小数・ベクトルは結合文字、行列は [a b; c d]）。変換後に同じになる選択肢がある問題は送らない
- アプリが呼ぶのは eigo-duke.com の `/common/php/ws_app.php`・`ws_mq_app.php`（写しは `tools/eigo_common/`。手で置く。同じサーバーの api/app.php・api/mq-app.php を require するだけ。HTTP_HOST を www.apu2.com にして、成績を apu2.com の行として記録する）
- 成績とランキング：`site/worksheets/api/mq-app.php`（POST の a=solo（page は /worksheets/…/ でアプリの番号がある単元、set は s1〜s5 か app、qs・ans は受け付けない。rg は地域）、GET の a=rank（src=b、k はアプリの単元）・a=pos（地域を選んだあと）は api/mq.php へ。GET の a=geo は /common/js/mq-geo.js の国と地域の名前を1つの言語で返す。どれも読むだけ）。ウェブと同じ qz_ の表に入る
- アプリの文言（a=ui）：q はクイズ（core.php の js_text から。solo・soloRR など、レベルの tier・rankOf・toGo・levelUp など）。レベルはアプリの端末に wsSum{番号}（正解の合計）と wsLv_{国/教科/学年}（goal・got）。ランクと計算はウェブの ws.js Rank と同じ、rk はランキングと戻るボタン（app.php の app_rank_text、18 言語）

## 日本語辞書（/japanese/{言語}/word/{単語}.html）— PHP + DB

- 単語ページは `site/japanese/_dict/word.php` が DB の **jd_word**（1語1行、13言語の訳を JSON）から作る。ルーティングは `site/japanese/.htaccess`
- 言語: en vi zh tw ko id es pt fr de ru th ar（13言語。単語ページは PHP なのでファイルは増えない）
- 正本は `jdict/words/*.json`（公開済みの全語・13言語）。外のフォルダには頼らない（作業環境が消えても作り直せる）
- 語を増やす: `jdict/todo/BATCH.json`（40語の一覧）→ キュー `jdict/queue.txt`（`tools/jdict_next.sh` で1つ取り出す）→
  書き手が `jdict/BRIEF.md` のとおり `jdict/batches/BATCH/`（base.json＋8言語）を作る → `python3 tools/jdict_check.py BATCH` でエラー0 →
  `python3 tools/build_jdict.py`（そろったバッチを取り込み、words・一覧ページ・index.json・サイトマップ・lastmod を作る。tw は zh から OpenCC）→ コミット・push
- `build_jdict.py` は新しい語がないとき公開済みのファイルを1文字も変えない（変わったら不具合）
- 反映: push で Actions が `site/japanese/` の変わったファイルだけを `/aplus/japanese/` へ put（mirror は使わない。単語の .html が多いため）、`tools/sync_jd.py` → `worksheets/api/jd_sync.php` が jd_word へ書く
- 公開済みの語の URL（slug）は build_jdict.py が jdict/words から読んで固定する。作成途中のバッチがあっても、いつでも公開してよい
- jd_word は追加・上書きだけ（INSERT … ON DUPLICATE KEY UPDATE）。DELETE・DROP・ALTER は書かない
- 移行中: サーバーに単語の .html が残っている間はそちらが優先。削除し終えたら `.htaccess` の `RewriteCond %{REQUEST_FILENAME} !-f` を消す

## 検索に出さない教科（noindex、2026-12-28）

- `site/worksheets/inc/noindex.json` の countries・subjects（「国/教科」）は、教科・学年・トピック・単元・印刷を noindex にし、サイトマップと hreflang（build_hreflang.py）からも外す。ページはそのまま使える
- 入れたもの（6,158 単元）：本文がほかの試験とほぼ同じもの。州テストは CA・TX・FL・NY だけ残して 48 教科、au の QCE・WACE（HSC・VCE は残す）、DTZ・Goethe B1 の同じ言語の写し（英語は uk・us、スペイン語は es、フランス語は fr、オランダ語は nl を残す）
- 検索に戻すとき：その試験だけの解説を書いてから、ファイルの1行を消して push
- 新しい試験・国を足すとき、本文がほかとほぼ同じなら、ここに入れる。学校の教科は入れない（guide で国ごとに書き分ける）

## 辞書の検索除外（noindex、2026-12-28）

- `/japanese/{言語}/word/` と `/english/{言語}/word/` 以下は全言語 noindex（X-Robots-Tag）。robots.txt では止めない（noindex が読まれなくなるため）。サイトマップにも載せない（site/top/sitemap.php の `$excludeDictLangs`、2026-12-28）
- 日本語辞書：一覧は `site/japanese/{言語}/word/.htaccess`、単語は `_dict/word.php` の `$JD_NOINDEX`。英語辞書：`site/english/{言語}/word/.htaccess`（送るのはこれだけ。tools/put_english_htaccess.py。別の .htaccess があれば上書きしない）
- 戻すとき：その言語の .htaccess の中身を `# 検索に出す（noindex なし）` の1行にし、`$JD_NOINDEX` と sitemap.php の `$excludeDictLangs` から言語を消して push（ファイルを消すだけではサーバーに残る）

## apu2.com のトップ・About・プライバシーポリシー・会社紹介（site/top/。push で /aplus/ へ）

- `site/top/` は apu2.com のルート（/aplus/）と同じ並び（site/top/index.html → /aplus/index.html、site/top/de/about.html → /aplus/de/about.html、site/top/ja/company/index.html → /aplus/ja/company/index.html）
- push すると Actions が site/top/ の変わった .html だけを put（上書きのみ・削除なし。mirror は使わない）。全部送り直すときは workflow_dispatch の top_all
- 2026-11-28 にユーザーのサーバーの版（/, ja, de, fr, it, es, id, pt, tr, ko, tw, vi, au, ca, sg, uk, us の index・about、ja・id・ko・tw・vi・zh の company。zh の index・about も）を入れた。ほかの国・言語はユーザーが送ってきたら同じ場所に足す
- 直すときは site/top/ のファイルを直す（下の build_top.py で作り直したら out/ から site/top/ へ写す）

- 英語（/）と de・fr・it・es・pt・tr（/de/ など）の index.html・about.html は `tools/apu2_top/build_top.py`、privacypolicy.html（13言語のタブ）は `build_pp.py` で作る（出力は tools/apu2_top/out/）。文言と算数の国の一覧は `top_data.py`（MATH・CC・T・A）。en_*.html は元にした英語ページ
- トップ・About は 14 言語（en ja vi id zh tw ko de fr it es pt tr sv）すべて build_top.py で作る（2026-11-26 から ja〜ko のトップも。T[L] の order で節の順、j_c・e_c でその言語の講座、e_more で追加のリンク）。us・uk・au・ca・sg のトップと About だけは手で作った別のファイル。言語を足したら `python3 patch_en.py 元のファイル…` で言語メニュー・hreflang・フッターをそろえる（元のファイルはユーザーにもらう）
- 新しい国の算数を足したら MATH（並びの位置に insert）・CC（全言語の国名）・OWN・SHORT に足して作り直す。「{nk} の教育課程・{nc} の国と地域」は MATH から自動で数える（{nk1}・{nk2} は「ほか N」）
- 各言語フォルダ（/de/ /vi/ など）のトップ・About は、その言語の内容だけ（ほかの国の算数・「13言語すべて」のリンクは出さない）。算数はその国の学年の一覧（cards.py が content/ から学年と単元数を数える）。ja は 英語漬け.com の教科の一覧（top_data.JA_SUBJ）
- 英語圏の国別トップ・About（/us/ /uk/ /au/ /ca/ /sg/）は `build_cc.py`（もとのページ cc_src/ の head・header・footer を使い、その国の算数・理科の全学年を一覧にする。ほかの国へのリンクは出さない）。学年・単元を足したら build_top.py と build_cc.py を実行して out/ から site/top/ へ写す
- トップの国カードの小さな文（学年の範囲 · 教科）とリンク先（/worksheets/{国}/、英語圏は /us/ /uk/ /au/ /sg/ /ca/）は build_top.py が catalog から自動で作る（MATH_DESC。範囲が変なときは SPAN_FIX）。教科の文言（title・desc・FAQ・学習帳の名前）は top_data.py の末尾の SCHOOL。新しい教科の slug は cards.kind と home_text.php の subject_kind に足す（国語は本のアイコン）
- 英語圏の国別ページ（build_cc.py）と About は catalog の全教科を並べる。新しい教科を足したら build_top.py・build_cc.py を実行して out/ を site/top/ へ写す
- 新しい言語は LANGS・NEW・HREFLANG・SEL・LOCALE・CC・T・A と build_pp.py の P・ORDER に足す（top_data.py の末尾の sv を参照）
- スペイン語の国別トップ（/es-es/ /es-mx/ /es-ar/、英語の /us/ /uk/ と同じ）は top_data.py の末尾の VAR（中身は T["es"] に title・desc・h1 を上書き、その国の教科だけ）。build_top.py が out/es-xx/index.html を作る（About は /es/about.html）。言語メニューと hreflang（トップだけ）に入り、英語のトップはブラウザが es-ES・es-MX・es-AR なら そのページへ。英語の国別ページは build_cc.py のあと `python3 patch_en.py out/{us,uk,au,ca,sg}/{index,about}.html` で言語メニューを直す
- 試験の教科（SAT・Matura など）は cards.kind と home_text.php の subject_kind で exam（クリップボードのアイコン、赤茶）。新しい試験を足したら cards.kind の正規表現（is_exam_subject と同じ）に足して build_top.py・build_cc.py を実行し、out/ を site/top/ へ写す
- 2026-12-09 に nb・da（ノルウェー語・デンマーク語のトップ・About・プライバシーポリシー、/nb/ /da/）。top_data.py の末尾（OWN・CC・T・A）、build_pp.py の P
- 2026-11-30 に nl・pl・th（トップ・About・プライバシーポリシー）と、算数の vn・nl・be-vl・be-fr・pl・ar・th を足した（top_data.py の末尾。31 の教育課程・28 の国）。vi・fr・es のページにもその国（vn、be-fr、ar）が出る。th は日本語辞書の検索あり（DICT_J）。ポーランド語の単元数は cards.tl で 1 temat・2–4 tematy・5+ tematów。us・uk・au・ca・sg は patch_en.py で言語メニューだけ更新

## サイトマップ（Search Console には https://www.apu2.com/sitemap.php だけを登録）

- `site/top/sitemap.php` → /aplus/sitemap.php（push で put）。ルート直下の .html・各フォルダを集め、6 時間ごとに裏で作り直す（cache/sitemap/）。?refresh= のキーはサーバーの sitemap-key.php にだけ置く（リポジトリは公開なので書かない）
- /worksheets/ はたどらない。`/worksheets/sitemap.xml`（views/sitemap.php）はインデックスで、sitemap-pages.xml（ホーム・ランキング 17 言語を hreflang でつなぐ）と国ごとの sitemap-{国}.xml（国・教科・トピック・学年・単元、画像つき、lastmod は中の単元の最新日）。ルートの sitemap.php が子サイトマップを展開して自分のインデックスに入れる
- 日本語辞書は /japanese/sitemap-{言語}.xml。jp（noindex）は載せない
- 言語版がある PHP のページは page_head の alternates（hreflang => パス）で hreflang を出す

## 詳しい解説（guide）を1単元ずつ手厚くする（2026-12-23 から。最優先の作業）

- ページの形は変えない：最初に10問クイズ → 要点 → 今のレッスン → **詳しい解説（guide）** → 100問。今の文・問題は消さず、下に足す
- 書く場所は `content/{国}/{教科}/{学年}/{単元}.guide.md`（JSON とは別なので、問題を作り直しても消えない）。sync_db.py が反映のときに body_html の後ろに足す（1行目が `!replace` なら入れ替え）。書き方は tools/guide.py の先頭（見出し・表・例題 :::・分数 {3/4}・図 !array !line !bars、関数のグラフは !fn、式のかけ算の表は !mul、自由な図形は !geo。足りない図は FIG に足す）。目次は自動
- 更新日：反映のたびに `tools/build_guide_dates.py` が git の履歴から guide を直した日を作り（inc/guide-dates/、コミットしない）、サイトマップの lastmod・ページの更新日・dateModified が JSON の updated との新しい方になる（core.php の unit_updated()）。JSON の updated を guide のために直さなくてよい
- 「解説を進めて」と言われたら：`python3 tools/guide.py next us/math 5` で次の単元 → 今のレッスン・FAQ・問題を読む → 1つずつ手で書く → `python3 tools/guide.py check`（計算の間違い・短すぎ・ほかの解説やレッスンとの重複を調べる）→ `python3 tools/check.py` → main に push
- 中身：学習者がつまずく所を先に。別の解き方・見直しの方法・文章題の読み方・間違いの理由・家での練習。その単元にしか書けない例と数字で。600〜900語（低学年はもっと短い文・図を多く）。水増し・同じ型の使い回し・機械的な量産はしない
- 国違いの同じ単元には同じ guide を写さない。その国の教え方・用語・お金・場面で書き直す
- 順番：学校の教科（US 算数 Grade 3 → 4・5・2・6… → 表示回数の多い国と教科）→ 州テスト（州ごとの試験の形・配点・レベルの説明を足す。検索に出している州だけ。下の「検索に出さない教科」）
- 基準（standard_text）に derive・prove・explain why とあるときは、結果だけでなく導出・証明を必ず guide に書く（2026-12-23 に US 算数を見直して足した）。数字版と文字版の例題の箱を並べると分かりやすい。表に長い式を入れるとスマホで折れるので使わない
- 済み：US / Science 全学年（Kindergarten〜Grade 8、Biology・Chemistry・Physics・Earth and Space Science。比較用の 2 単元は除く）
- 済み：US / ELA 全学年（Kindergarten〜Grades 11–12。比較用の grade-3/sequence は除く）。K〜2 は短い文・絵（!pics）・親子で読む形で
- ELA の書き方は tools/guide_ela.py：`!mark The fluffy=adjective cat=noun | 説明`（文の下にラベル）、`!steps glance ; look ; stare | 説明`（だんだん強く）、`> # 題`／`> 本文`（読む文章。`==黄==`・`~~緑~~` は色の線で、取り消し線ではない）、詩は行末に ` /`。語の途中は `*斜体*` でなく `**太字**`、`c_t` のような `_` は下付きになるので書かない
- 理科の図は tools/guide_sci.py（!pics・!flow・!cycle・!draw。書き方はファイルの先頭）。`!graph` は小数も可。`コード` は 1 行のコード表示、P_in のような下付きは小文字 2 文字以上も可
- 書いたあと、図の文字の重なり・はみ出しと、シミュレーションの表の数（実際に計算する）を確かめる
- 済み：US / Social Studies 全学年（Grade 3〜8、U.S. History・U.S. Government・World History・World Geography・Economics の 87 単元）
- 済み：US / Computer Science 124 単元（書き方は tools/guide_cs.py の先頭。書いたあと `python3 tools/guide_cs.py verify` でコードの出力を実際に動かして確かめる）
- 済み：US / Spanish 57・French 58・German 58 単元（外国語は全部できた）。US の学校の教科は全部できた。次は UK のほかの教科 → ほかの国
- 済み：UK / Maths 全学年（Year 1〜13）。UK の教室の図は tools/guide_uk.py（!ukcoins・!pw（part–whole）・!gattegno・!beads・!balance・!col・!bus など、書き方はファイルの先頭）。済み：UK / Science 全学年（Year 1〜13）・UK / English 全学年（Year 1〜11）。済み：UK / Computing 全学年（Year 1〜13）。済み：UK / History 全学年（Year 3〜9）。済み：UK / Geography 全学年（Year 3〜9）・UK / French・Spanish・German 全学年（Year 7〜11）。UK の学校の教科は全部できた（試験はまだ）。次はほかの国の学校の教科
- 済み：AU / English 全学年（Foundation〜Year 12、119 単元。UK・US と違う場面・比喩・活動で書いた）
- 済み：CA-ON 全教科（Math・Science・Language Grade 1〜8・English Grade 9〜12・Computer Science）。比較用の 2 単元（computer-science の grade-11/compression・grade-10/network-security）は除く。情報の図の pack は sets/ca-on-computer-science.txt、絵は sets/pics_cs_ca.py、ことばは n/en-ca-cs.txt。英国の full stop でなく period、詩の空行は `>` だけの行。lists-and-file-handling の verify は rink.txt を作るので消す。次は NZ → IE → SG → IN → ZA → PH。オンタリオの教室の図は tools/guide_ca.py（!cacoins・!rack（rekenrek）・!rods（relational rods）・!pan（pan balance）・!cal、書き方はファイルの先頭）。州の expectations（学年ごとの一覧は educationperfect.com の「Grade-3…」「Grades-4-5…」「Grades-6-8-of-Ontario-Mathematics-_-EP-Curriculum-Map.pdf」を WebFetch。2020 年の B〜F strand。Financial Literacy・Coding・Mathematical Modelling）を確かめて書き、最後に「For grown-ups in Ontario」。ca-* の国の数は 4536・45 307
- 済み：AU / Science 全学年（Foundation〜Year 12。比較用の special-relativity は除く）。済み：AU / Maths 全学年：Foundation（12単元）・Year 1（13単元）・Year 2（16単元）・Year 3（14単元）・Year 4（20単元）・Year 5（17単元）・Year 6（20単元）・Year 7（21単元）・Year 8（18単元）・Year 9（13単元）・Year 10（14単元）・Year 11（14単元）・Year 12（10単元）。オーストラリアの教室の図は tools/guide_au.py（!aucoins・!mab・!empty（空の数直線）・!gmap（格子の地図）・!spin・!bag・!scale（chance の目盛り）・!tally・!picto・!trend（折れ線）・!prot（分度器）・!cnet（正方形の展開図）・!ptree（2段の確率の樹形図）、書き方はファイルの先頭）。数は 4536・45 307（カンマ不可）。済み：AU / Digital Technologies 全学年（Foundation〜Year 10、79単元。比較用の2単元の guide は tools/guide_hold/ に置いてある。比較が終わったら content/ へ移す）。AU の学校の教科は全部できた（試験はまだ）。次はほかの国の学校の教科。情報の guide は `python3 tools/guide_cs.py verify au/digital-technologies` のように国/教科を渡してコードを確かめる（なにも渡さないと US だけ）
- 済み：NZ / Maths 全学年（Year 1〜13。比較用の year-9/properties-of-quadrilaterals は除く）。NZ の教室の図は tools/guide_nz.py（!houses・!nzcoins・!sticks・!slav・!tuku、書き方はファイルの先頭）。2025年10月の NZ カリキュラム（Phase 1〜4）と NCEA Level 1〜3 の achievement standard を確かめて書き、最後に「For families」。NZ の GST は 15%（nz_common の gst_item・gst_text が AU の 10% を直す）、数は 4536・45 307、現金は 10c 単位。次は NZ の English・Digital Technologies → IE → SG → IN → ZA → PH
- 済み：NZ / Science 全学年（Year 1〜13、113 単元。図と guide）。Year 1〜10 は 2026 年版 NZ カリキュラム、Year 11〜13 は NCEA Level 1〜3 の achievement standard（番号は確かなものだけ書く）。図の pack は sets/nz-science.txt、絵は sets/pics_sci_nz.py（NZ の生き物の絵は tools/nz_pics.py）、ことばは n/en-nz-sci.txt。問題の NZ 化は nz_port のあとに `tools/nz_sci_own.py`（データは nz_sci_data・nz_webs・nz_sci_std）。
- content の JSON の語を置き換えたら（綴り・地名でも）、push の前に `python3 tools/apply_distractors.py`（約 1 分半）を実行して差分も commit する。やらないと check.py が「without the longer distractors」で止まり、全部の反映が止まる（2026-12-25 に 2 回）
- 済み：NZ / English 全学年（Year 1〜13、119 単元）。Year 1〜10 は 2026 年版 NZ カリキュラム、Year 11〜13 は NCEA Level 1〜3。問題の NZ 化は nz_port.py build english のあとに `python3 tools/nz_eng_own.py`（英国・米国の学校・お金・動物の語。Year 12〜13 は SENIOR の表）→ apply_distractors.py
- 済み：IE / Science 全学年（Senior Infants〜Sixth Year、168 単元。図と guide）。Primary STEM 2025・Junior Cycle Science・Leaving Certificate Biology/Chemistry/Physics（2025-09 から）に合わせた。問題の直しは tools/ie_sci_local.py、教室の図は tools/guide_ie.py（!euro・!branch・!board・!sum・!iecal、絵は !pic ie-…）、図の pack は sets/ie-science.txt。IE / Maths 全学年（Senior Infants〜Sixth Year、図と guide）も済み（Fifth・Sixth Year は LC の課程にない所を guide に正直に書いた）。IE / English 全学年（Senior Infants〜Fifth Year）も済み（比較用の fourth-class/verbs-with-suffixes は除く。Primary Language Curriculum・Junior Cycle English・Leaving Cert）。IE / Computer Science（computing）全学年（First・Second・Third・Fifth・Sixth Year、61 単元）も済み（Junior Cycle Coding 2025 年版、LC Computer Science 2023 年版。仕様にない内容は guide に正直に書いた。図の pack は sets/ie-computing.txt、絵は sets/pics_cs_ie.py、ことばは n/en-ie-cs.txt）。IE の学校の教科は全部できた。次は SG
- 済み：SG / Maths 全学年（Primary 1〜6・Secondary 1〜4・JC 1〜2、157 単元。図と guide）。シンガポールの教室の図は tools/guide_sg.py（!sgd・!nb・!discs・!model・!pie・!fcirc・!long、書き方はファイルの先頭）、図の pack は sets/sg-maths.txt・sets/pics_mth_sg.py・n/en-sg-mth.txt、num は units_num の sg。H2 9758（2024 年版）にない単元の注は tools/sg_jc.py の NOTE（polar form は 9649）。
- 済み：SG / Science 全学年（Primary 3〜6・Secondary 1〜4、94 単元。図と guide）。図の pack は sets/sg-science.txt、絵は sets/pics_sci_sg.py。Secondary 3・4 は SEAB の公式シラバス（2027 年から O-Level は SEC G3：Physics K323・Chemistry K324・Biology K325・English K300・Computing K349・Maths K310）の学習目標に合わせ、範囲外の内容（抵抗率の式・結合エネルギーの計算・転写と翻訳など）は guide に正直に書いた。済み：SG / English 全学年（Primary 1〜6・Secondary 1〜4・JC 1〜2、108 単元。guide）。問題の SG 化は sg_eng.py・sg_gp.py のあとに `python3 tools/sg_eng_own.py` → apply_distractors.py。Secondary は SEC G3 K300、JC は H1 General Paper 8881（Paper 1 essay・Paper 2 の summary／application）の形に合わせた。済み：SG / Computing 全学年（G3 Computing K349。図の pack は sets/sg-computer-science.txt、絵は sets/pics_cs_sg.py、ことばは n/en-sg-cs.txt。K349 にない内容は guide に正直に書いた）。SG の学校の教科は全部できた。次は IN → ZA → PH
- 済み：IN / Maths 全学年（Class 1〜12、図と guide）。図は 167 単元ぜんぶ（num は units_num の in・en-in.txt、pack は sets/in-maths.txt・pics_mth_in.py・en-in-mth.txt、お金は fig-num.js の inr、数は O.lakh で 1,23,456）。guide の図（インドの教室の図は tools/guide_in.py：!rupees・!mala・!tilli・!cheez・!thali・!toran・!kolam・!lakh・!dice・!sau・!chitra、書き方はファイルの先頭）。Class 3〜5 の問題は Maths Mela の章の内容に合わせて作り直した（自前の問題は tools/in_c3_own.py〜in_c8_own.py。Class 6・7 は Ganita Prakash）。済み：IN / Science 全学年（Class 3〜12、図と guide）。図の pack は sets/in-science.txt、絵は sets/pics_sci_in.py、ことばは n/en-in-sci.txt。Class 11・12 は CBSE 2026-27 の配点と、除外・formative のみ・qualitative の内容を guide に正直に書いた。済み：IN / English 全学年（Class 1〜12。guide。問題のインド化は in_eng.py・in_core.py のあとに `python3 tools/in_eng_own.py` → apply_distractors.py）。済み：IN / Computer Science 全学年（Class 9〜12。図の pack は sets/in-computer-science.txt、絵は sets/pics_cs_in.py、ことばは n/en-in-cs.txt。問題の直しは in_cs.py・in_cs9.py のあとに `python3 tools/in_cs_own.py` → apply_distractors.py、情報の単元を作り直したら `python3 tools/fix_code_commas.py`）。IN の学校の教科は全部できた。次は ZA → PH
- 済み：ZA / Maths の図と guide（全学年。Grade R〜12）。図の pack は sets/za-maths.txt、絵は sets/pics_mth_za.py、ことばは n/en-za.txt・en-za-mth.txt。教室の図は tools/guide_za.py（!rand・!flard・!io・!kraal・!pict・!barg など、書き方はファイルの先頭）。学年の範囲は CAPS と DBE の ATP（Grade 4・5・8・9 は 2026 年版、ほかは 2023/24 年版が有効。Grade 10〜12 は CAPS FET と 2023/24 の ATP、試験の配点も本文に書いた）で確かめ、削られた内容は guide に正直に書く。guide の数は 1 000・2,5・R12,50・35%・(3; 4)。問題の南ア化は gen_za_maths_* と more_build のあとに `python3 tools/za_maths_own.py`（語・Gautrain・小数のコンマ・座標）→ apply_distractors.py。済み：ZA / Science 全学年（Grade R〜12、図と guide）。図の pack は sets/za-science.txt、絵は sets/pics_sci_za.py、ことばは n/en-za-sci.txt。問題の南ア化は gen_za_science_* のあとに `python3 tools/za_sci_own.py` → apply_distractors.py。Grade 10〜12 は CAPS と DBE の ATP・試験の配点に合わせ、ATP にない単元（optics・wavefronts・lithosphere・fertilisers など）は guide に正直に書いた。**pack の tree・line は fig-cs を読む情報・算数だけ**（理科・社会で使うと packs.py がエラー）。済み：ZA / English 全学年（Grade R〜12。guide。問題の南ア化は za_eng.py のあとに `python3 tools/za_eng_own.py` → apply_distractors.py。CAPS Home Language と DBE の ATP の課題・配点に合わせた）。済み：ZA / Computer Applications Technology・Coding and Robotics 全学年（図の pack は sets/za-computer-science.txt・za-coding-and-robotics.txt、絵は sets/pics_cs_za.py、ことばは n/en-za-cs.txt。問題の直しは za_cs.py・za_cr.py のあとに `python3 tools/za_cs_own.py` → apply_distractors.py。CAT の ATP にない内容は guide に正直に書いた）。ZA の学校の教科は全部できた。次は PH
- 済み：PH / Math 全学年（Grade 1・4・7、図と guide）。MATATAG Mathematics CG の四半期の内容に合わせた。図の pack は sets/ph-math.txt、絵は sets/pics_mth_ph.py、ことばは n/en-ph.txt・en-ph-mth.txt。教室の図は tools/guide_ph.py（!piso・!hanay・!bilao・!jeep・!banig・!sungka・!tala・!larawan）。問題のフィリピン化は gen_ph_math_* のあとに `python3 tools/ph_maths_own.py` → apply_distractors.py。guide の中の集合のかっこは &#123; &#125;。済み：PH / Science 全学年（Grade 3〜12、図と guide）。図の pack は sets/ph-science.txt、絵は sets/pics_sci_ph.py、ことばは n/en-ph-sci.txt。問題のフィリピン化は gen_ph_science_* のあとに `python3 tools/ph_sci_own.py` → apply_distractors.py。済み：PH / English 全学年（Grade 2〜11。guide。問題のフィリピン化は ph_ela.py のあとに `python3 tools/ph_eng_own.py` → apply_distractors.py。MATATAG の学年ごとの text focus（G7 expository・news、G8 persuasive・journalistic、G9 argumentative・one-act play・letter of complaint、G10 world literature）と第一言語とのちがいに合わせた）。済み：PH / ICT 全学年（Grade 11 Computer Programming (Java)・Grade 12 Computer Systems Servicing。図の pack は sets/ph-computer-science.txt、絵は sets/pics_cs_ph.py、ことばは n/en-ph-cs.txt。DepEd の SSHS の四半期の内容に合わせ、問題にない Quarter 3 の継承・例外・Collections なども guide で触れた）。PH の学校の教科は全部できた。これで英語圏の国の学校の教科は全部できた。次は英語圏以外の国の学校の教科（表示回数の多い国から）→ 州テスト
- ドイツ（de）：学校の教科は全部できた（Mathe・Deutsch・Naturwissenschaften・Englisch・Informatik、2026-12-27）。LehrplanPLUS（Bayern）・Kernlehrplan NRW・KMK/GI-Bildungsstandards で範囲を確かめ、学年の配分が州で違うことは正直に書いた。図の pack は sets/de-science.txt・de-informatik.txt、絵は pics_sci_de*.py・pics_cs_de.py、ことばは n/de-sci.txt・de-cs.txt。情報の図の変数名・関数名・ゲート名は packs.py の o.vn・o.fn・o.gw で替える（ドイツは namen・SUMME・UND）。次は フランス → スペイン → ブラジル（学校の教科だけ）
- スペイン（es）：Matemáticas（220）は図・guide とも全学年完了（2026-12-27、Primaria RD 157/2022・ESO RD 217/2022・Bachillerato RD 243/2022）。Ciencias（119）も図・guide とも全学年完了（pack は sets/es-science.txt、絵は pics_sci_es.py、ことばは n/es-sci.txt）。guide の行頭に「1905. 」のような年を書くと番号リストになるので「En 1905, …」と書く。Tecnología y Digitalización（36）も図・guide とも完了（pack は sets/es-tecnologia-y-digitalizacion.txt、絵は pics_cs_es.py、ことばは n/es-cs.txt）。Lengua Castellana y Literatura（97、guide）も全学年完了。Inglés（109、guide。1-eso/time-and-daily-routine は比較用なので除く）も全学年完了。スペインの学校の教科は全部できた。次は ブラジル。教室の図は tools/guide_es.py、図の pack は sets/es-*.txt・pics_mth_es.py。行頭が `|x|`（絶対値）の行は本文、`| a | b |`（棒のあとに空白）だけが表
- guide のヨーロッパの国の共通メモ：`<!--wrong-->` は行末、`!time` の左と `!steps` は空白のまま、`!flow` の区切りは ` ; `（2〜4箱）、文中の { } は &#123; &#125;（コードの中はそのまま）、「1 + 1 = 10」「110,1 = 6,5」のような式は計算の検査で止まる。プログラムの出力の見出し・はい／いいえ・AND/OR は guide_eu.py の OUT・WORD で国のことばに。ブロックの語（wiederhole・falls・setze…）は guide_cs.kind と blocks に足す
- ドイツの教室の図は tools/guide_eu.py（!zwanzig・!tafel・!mauer・!haus・!karo・!zerlege・!stellen・!feld・!reihe・!strich・!rects、書き方はファイルの先頭）。図に英語が残ったら WORD["de"] に足す。国語の図は !mark・!steps（guide_ela.py）と `>` の読む文章。負の指数は `10^−5`（⁻⁵ は計算の検査で誤検出）
- ブラジル（br）：Matemática（230）は図・guide とも全学年完了（2026-12-27。BNCC。図の pack は sets/br-matematica.txt・pics_mth_br.py・n/pt-mth.txt、教室の図は tools/guide_br.py）。guide の数は 4.536・2,5・R$ 3,50。Ciências（95）も図・guide とも全学年完了（pack は sets/br-science.txt、絵は pics_sci_br.py、ことばは n/pt-sci.txt）。Computação（74。比較用の 6-ano/armazenamento-e-compressao-de-dados は除く）も図・guide とも全学年完了（pack は sets/br-computacao.txt、絵は pics_cs_br.py（guide の !pic でも使える）、ことばは n/pt-cs.txt）。Português（88、guide）も全学年完了。English（108、guide。6-ano/town-and-transport は比較用なので除く）も全学年完了。ブラジルの学校の教科は全部できた
- イタリア（it）：Matematica・Scienze・Informatica は図・guide とも、Italiano（86）は guide が全学年完了（2026-12-28）。Inglese（109、guide）も全学年完了。イタリアの学校の教科は全部できた。次はメキシコ → アルゼンチン → 韓国。`!draw` の色は 1 文字（G O K R B S など）。教室の図は tools/guide_it.py（!colonna・!divisione・!abaco・!scala・!regoli・!linea・!tabella・!barre・!confronta・!mese・!piatti）、図の pack は sets/it-matematica.txt・it-science.txt・it-informatica.txt、絵は pics_mth_it.py・pics_sci_it.py・pics_cs_it.py、ことばは n/it-mth.txt・it-sci.txt・it-cs.txt。Italiano の図は !mark・!steps・!time・!flow（ラベルのない語に = を付けない、!steps の _ は表示される）。著作権のある現代詩は引用しない。pack の fm の変数に k・f・h・e・x は使えない
- メキシコ（mx）：Matemáticas・Ciencias は図・guide とも全学年完了（2026-12-28。SEP の NEM Fase 2〜6 と MCCEMS の progresiones）。教室の図は tools/guide_mx.py、図の pack は sets/mx-matematicas.txt・mx-science.txt、絵は pics_mth_mx.py・pics_sci_mx.py、ことばは n/es-mx-sci.txt。理科の問題のメキシコ化は mx_sci.py のあとに `python3 tools/mx_sci_own.py` → apply_distractors.py。Cultura Digital も図・guide とも完了（pack は sets/mx-cultura-digital.txt、絵は pics_cs_mx.py（キー mxd-…）、ことばは n/es-mx-cs.txt。問題の語の直しは mx_inf.py のあとに tools/mx_inf_own.py）。Español も guide が全学年完了（問題の語の直しは mx_len.py のあとに tools/mx_len_own.py → apply_distractors.py。llana でなく grave）。Inglés（109、guide）も全学年完了（2026-12-28）。メキシコの学校の教科は全部できた。次はアルゼンチン → 韓国
- アルゼンチン（ar）：Matemática（193）は図・guide とも全学年完了（2026-12-28。NAP と IPAP（Res. CFE 342/18）。2-ano/sistemas-de-ecuaciones は比較用なので除く）。教室の図は tools/guide_ar.py（!casita・!billetes・!truco・!rayuela・!guarda・!bandejas、書き方はファイルの先頭）。問題とレッスンの語の直しは ar_run.py mat・more_build のあとに `python3 tools/ar_maths_own.py`（voseo・dividir por・paralelogramo・bolitas・reposición。DUP が出たら直す）→ apply_distractors.py。guide の座標は (3; 4)、$ は $2.500、ほかの4けたは 2500。Ciencias（science、118）も図・guide とも全学年完了（図の pack は sets/ar-science.txt、絵は pics_sci_ar.py、ことばは n/es-ar-sci.txt。問題の語の直しは ar_run.py sci のあとに `python3 tools/ar_sci_own.py` → apply_distractors.py）。Educación Digital（36）も図・guide とも全学年完了（図の pack は sets/ar-educacion-digital.txt、絵は pics_cs_ar.py（キー ard-…）、ことばは n/es-ar-cs.txt。語の直しは ar_inf.py のあとに tools/ar_inf_own.py → apply_distractors.py）。Lengua（82、guide）も全学年完了（用語はアルゼンチン式：grave・objeto directo/indirecto・copete・vos。語の直しは ar_len.py のあとに tools/ar_len_own.py → apply_distractors.py）。guide の !fn の小数は 0.577 のような3けたにしない（千の区切りと読まれる。0.5774 と書く） Inglés（109、guide）も全学年完了（問題の語の直しは en_run.py ar のあとに tools/ar_eng_own.py → apply_distractors.py。冪等）。アルゼンチンの学校の教科は全部できた（2026-12-28）。次は 韓国
- 韓国（kr）：Math・Science は図・guide とも全学年完了（2026-12-28。NCIC の 2022 개정）。informatics も図・guide とも全学年完了（pack は sets/kr-informatics.txt・pics_cs_kr.py・n/ko-cs.txt、ブロックの色と入れ子は guide_cs.py が語尾で判定）。korean（44、guide）も全学年完了。english（109、guide）も全学年完了。韓国の学校の教科は全部できた（2026-12-28）。次はインドネシア（id）。図のことばは n/ko.txt・ko-mth.txt・ko-sci.txt、pack は sets/kr-math.txt・kr-science.txt、絵は pics_mth_kr.py・pics_sci_kr.py。pack の中の助詞は `[은/는]` `[이/가]` `[을/를]` `[과/와]` `[으로/로]` と書くと自動で合う。教室の図は tools/guide_kr.py。guide の最低字数は幼・小1〜2 が 560、小3〜6 が 740、ほか 900
- インドネシア（id）：学校の教科は全部できた（2026-12-29。Matematika・IPA・Informatika は図と guide、Bahasa Indonesia・Bahasa Inggris は guide）。CP 2025（BSKAP 046/H/KR/2025）の Fase に合わせた。教室の図は tools/guide_id.py（!rupiah・!susun・!porogapit・!congklak・!batik・!nilai・!banding・!timbang・!gambar など、書き方はファイルの先頭）、図の pack は sets/id-matematika.txt・id-science.txt・id-informatika.txt、絵は pics_mth_id.py・pics_sci_id.py・pics_cs_id.py、ことばは n/id-mth.txt・id-sci.txt・id-cs.txt。比較用の 5 単元（solved-trial.json）は除く。!steps は空白のまま書く（_ は表示される）。
- ベトナム（vn）：学校の教科は全部できた（2026-12-29。Toán・Khoa học・Tin học は図と guide、Tiếng Việt – Ngữ văn・Tiếng Anh は guide）。有効なのは Chương trình GDPT 2018（Thông tư 32/2018）。2026-12 の改訂草案は未決定なので書かない。教室の図は tools/guide_vn.py（!tien・!dattinh・!chia・!sodo・!oanquan・!lich・!luoi・!bando など、書き方はファイルの先頭）、図の pack は sets/vn-*.txt、絵は pics_*_vn.py。guide の `!draw` で時刻を `6.30` と書くと「6,30」になるので `6:30` と書く。矢印 `>` に太さを書かない。トルコも済み（下）
- タイ（th）：学校の教科は全部できた（2026-12-29。คณิตศาสตร์・วิทยาศาสตร์・วิทยาการคำนวณ は図と guide、ภาษาไทย・ภาษาอังกฤษ は guide）。หลักสูตรแกนกลางฯ 2551（ปรับปรุง 2560）に合わせた。教室の図は tools/guide_th.py（!baht・!tang・!han・!lai・!luk・!lak・!tum・!yaek、声調の線 !tone、韻律の図 !klon など、書き方はファイルの先頭）、図の pack は sets/th-*.txt、絵は pics_*_th.py。guide の最低字数は ป. 900・ม. 930。比較用の 3 単元（solved-trial.json）は除く。`!steps` は空白のまま、`!tree` の葉に「,」を書かない
- トルコ（tr）：学校の教科は全部できた（2026-12-29。Matematik・Fen Bilimleri・Bilişim は図と guide、Türkçe・İngilizce は guide）。Maarif Modeli の öğretim programı に合わせた。教室の図は tools/guide_tr.py（!tl・!alta・!bolme・!basamak・!okey・!kilim・!takvim など、書き方はファイルの先頭）、図の pack は sets/tr-*.txt、絵は pics_*_tr.py。`!tree` の葉に空白は使えない（消える）、2 語になるときは表にする。変数の数・語の直後に接尾辞を付けない。次は オランダ（nl）→ ポーランド（pl）→ スウェーデン（se）など残りの国
- オランダ（nl）：学校の教科は全部できた（2026-12-30。Rekenen-wiskunde・Natuur en techniek・Informatica は図と guide、Nederlands・Engels は guide）。Besluit kerndoelen 2026（Nederlands と rekenen en wiskunde は 2026-08-01 施行、ほかは 2027-08-01 施行予定）と havo/vwo の examenprogramma に合わせた。教室の図は tools/guide_nl.py（!rek・!lijn・!huis・!splits・!kolom・!cijfer・!staart・!hap・!vtab・!geld・!maand・!lijnbus・!strook・!turf など、書き方はファイルの先頭）、図の pack は sets/nl-*.txt、絵は pics_*_nl.py。`!flow` の時刻は `14:40`（点だとコンマになる）、!pics の mouse はパソコンのマウス。比較用の 1 単元（science/klas-3/energie-en-vermogen）は除く。次は ポーランド（pl）
- ポーランド（pl）：学校の教科は全部できた（2026-12-30。Matematyka・Przyroda・Informatyka は図と guide、Język polski・angielski は guide）。podstawa programowa に合わせた：新しい Dz.U. 2026 poz. 378 は 2026/27 に klasa I・IV から（liceum は 2027/28 から）、ほかの学年は旧い Dz.U. 2017 poz. 356・2018 poz. 467。2026-01-01 からの正書法改正（住民名の大文字、czy by、nie の続け書きなど。CKE は 2030 年まで新旧とも可）に問題も合わせた。教室の図は tools/guide_pl.py（!liczydlo・!skoki・!domek・!pisemnie・!podziel・!graf・!zlote・!kartka・!pasek・!szalka・!plan など、書き方はファイルの先頭）、図の pack は sets/pl-*.txt、絵は pics_*_pl.py。!cells の noidx は `|` の前、!time のラベル側に `_` を書かない。比較用の 1 単元（informatyka/klasa-8/drzewa-i-grafy）は除く。次は 下のスウェーデン → no・dk・ch・at・be-fr・be-vl・cn・tw・us-tx・ca-bc・ca-ab・my
- スウェーデン（se）：学校の教科は全部できた（2026-12-30。Matematik・NO・Programmering は図と guide、Svenska・Engelska は guide）。Lgr22（förskoleklass・årskurs 1–9）と Gy25 の ämnesplaner（gymnasiet）に合わせた。2028 年秋からの 10 年制 grundskola と新しい kursplaner は案なので中身は書かない。教室の図は tools/guide_se.py（!hopp・!talhus・!talsplit・!uppst・!kortdiv・!kronor・!almanacka・!tiobas・!stickor・!enhet・!staplar・!tallrikar・!avprick・!balansvag・!proptabell など、書き方はファイルの先頭）、図の pack は sets/se-*.txt、絵は pics_*_se.py（情報は sed-…）、ことばは n/sv*.txt。guide の数は 4 536・2,5、åk 7 からかけ算は ·。`!steps`・`!time` は空白のまま書く（_ は表示される。!time は縦の年表）。次は dk・ch・at・be-fr・be-vl・cn・tw・us-tx・ca-bc・ca-ab・my
- ノルウェー（no）：学校の教科は全部できた（2026-12-31。Matematikk・Naturfag・Programmering は図と guide、Norsk・Engelsk は guide）。LK20 の今の版（MAT01-06・NAT01-05・NOR01-08・ENG01-06 は 2026-08-01 から、PRG01-02・PRM01-02・ENG04-02）に合わせた。教室の図は tools/guide_no.py（!tallhopp・!tallvenn・!splitt・!oppstill・!deling・!kroner・!kalenderark・!tier・!bunter・!forholdstabell・!tellestrek・!pikto・!turkart・!tallruter など、書き方はファイルの先頭）、図の pack は sets/no-*.txt、絵は pics_*_no.py（情報は nod-…、曲線の絵は guide の !pic に使えない）、ことばは n/nb*.txt。訳の直しは `tools/nordic_fix.py` の NO_ALL（nordic_port・nordic_en の後に必ず通す）、理科を作り直したら `python3 tools/no_g.py`（g = 9,81）。guide の数は 4 536・2,5、かけ算は ·、わり算は :、時刻は 8.30。guide の最低字数は 1〜3 trinn 1000・ほか 1200。`!steps`・`!time` は空白のまま書く。次は dk・ch・at・be-fr・be-vl・cn・tw・us-tx・ca-bc・ca-ab・my
- デンマーク（dk）：学校の教科は全部できた（2026-12-31。Matematik・Naturfag・Programmering は図と guide、Dansk・Engelsk は guide）。小中は uvm.dk の新しい fagplaner（2026 年 6 月の第 2 草案、2027/28 から施行予定。草案と正直に書く）、stx は今の læreplaner。ノルウェーからの訳は tools/nordic_no_da.py（語の表は tools/nordic_da_src/）。訳の直しは、matematik・science・programmering が `python3 tools/dk_own.py`（表は tools/dk_fix.txt）、english が tools/nordic_en_dk_fix.py と en_run.py dk のあとの `python3 tools/dk_eng_own.py` → apply_distractors.py（どれも作り直したら必ず通す）。教室の図は tools/guide_dk.py（!trappe・!talhop・!klodser・!kontanter・!maaned・!termo・!bjaelke・!prot など、書き方はファイルの先頭）、図の pack は sets/dk-*.txt、絵は pics_*_dk.py。guide の数は 4.536・2,5・3,50 kr.・8.15、表計算の関数名は Excel デンマーク語版。guide の最低字数は 0〜3 klasse 1000・ほか 1200（英語の多い文は語数の検査で 350 語が目安）。次は下のスイスのあとに書いた国
- スイス（ch、ドイツ語圏）：学校の教科は全部できた（2026-12-31。Mathematik・Naturwissenschaften・Informatik は図と guide、Deutsch・Englisch は guide）。Lehrplan 21（Kindergarten〜9. Klasse）と RLP Gymnasiale Maturitätsschulen（EDK 2024）に合わせ、州で配分が違うことは正直に書いた。教室の図は tools/guide_ch.py（書き方はファイルの先頭、絵は `!pic chs-…`）、図の pack は sets/ch-*.txt、絵は sets/pics_mth_ch.py。数は 1’640（4けたから ’、年は区切らない）・2.5・3.50 Fr.・45 Rp.、ß は使わず ss、引用符は «…»、帯分数は `2{3/4}`。問題のスイス化は ch_run・ch_sci・ch_inf・dach_deu・en_run ch（と more_build）のあとに `python3 tools/ch_own.py [mathematik science informatik deutsch english]`（deutsch・english は引数で指定したときだけ）→ apply_distractors.py。guide の最低字数は Kindergarten・1〜2 Klasse 1000、ほか 1200。`!pics` の mouse はパソコンのマウスの絵、`!steps` の _ は表示される、`!draw` の `>` に太さを書かない、英語の guide では図の語（hour など）が訳されることがあるので図を必ず見る。比較用の 1 単元（informatik/klasse-5/dateien-und-ordner）は除く。次は下のオーストリアのあとに書いた国：be-fr・be-vl・cn・tw・us-tx・ca-bc・ca-ab・my
- オーストリア（at）：学校の教科は全部できた（2026-12-31。Mathematik・Naturwissenschaften・Informatik は図と guide、Deutsch・Englisch は guide）。1.–8. Schulstufe は 2023 年の新しい Lehrpläne、AHS-Oberstufe は今の Lehrplan（BGBl. II Nr. 323/2026 の新しい Lehrplan は 2027/28 から 5. Klasse 順。guide に正直に書いた）と SRDP（Deutsch 300 分・7 Textsorten、Englisch 270 分＝Lesen 60・Hören 45 まで・Sprachverwendung 45・Schreiben 120、辞書なし、Sprachmittlung は試験にない）に合わせた。教室の図は tools/guide_at.py（書き方はファイルの先頭）、図の pack は sets/at-*.txt。語はオーストリア式（Jänner・Jause・Hausübung・Schularbeit・Matura・Sessel・Stiege・Schutzweg）。問題の直しは at_math・at_sci・at_inf・dach_deu at・en_run at（と more_build）のあとに `python3 tools/at_own.py` → apply_distractors.py。guide の最低字数は 1〜2 Schulstufe 1050・ほか 1260、語数 320 以上（英語の多い guide は会話・例文も入れて語数を満たす）
- フランス（fr）：学校の教科は全部できた（2026-12-27）。Maths（242）・Sciences（112）・Informatique（61）は図・guide とも全学年完了（情報の pack は sets/fr-informatique.txt、絵は pics_cs_fr.py、ことばは n/fr-cs.txt）。Français（78、guide）も完了。Anglais（102、guide）も完了。Anglais は école（BO 2026 n° 12）と collège・lycée（BO 2025 n° 22）の軸（5e 英国・4e アイルランド・3e 米国・seconde Commonwealth・première 英語圏アメリカ・terminale 英国の諸国）に合わせた。順番は Maths → Sciences → Informatique（図と guide）、Français・Anglais（guide）。公式プログラムは cycle 2 が BO n° 41 du 31-10-2024、cycle 3 が BO n° 16 du 17-4-2025、cycle 4 が BO 2026 n° 10、lycée が BO 2026 n° 14。Maths の図は 242 単元ぜんぶ：num は units_num の fr・n/fr.txt（O.br＝フランスの角かっこ ] [、W.hh＝「7 h 30」、conv・shift の cL・dL・dm・t）、図のない単元は pack（sets/fr-maths.txt・pics_mth_fr.py・n/fr-mth.txt。fm の式は Math.pow・Math.max と書く、< > はそのまま書く）。教室の図は tools/guide_fr.py（!posee（筆算、くり上がりは丸）・!potence・!barres（schéma en barres）・!compar・!file・!graine・!tableau、書き方はファイルの先頭）、絵は !pic fr_…（短い名前は pics_mth_fr.SHORT）。guide は「1 000」「2,5」「« … »」「: ; ? ! の前に空白」で書く（NBSP は自動）。`<` `>` は表の中でもそのまま書く 理科の図の pack は sets/fr-science.txt、絵は sets/pics_sci_fr.py、ことばは n/fr-sci.txt（型 da は昼と夜の図なので放射性・年代には使わない）。guide の図の追加：`!cases`・`!cent`・`!doseur`・`!compar …x5`・小数の `!posee`・`!fn xmin xmax ymin ymax xstep ystep 式 式2@0:4 .A,x,y | 説明`（式の区切りは空白、範囲は @、点は図の端に置かない）、`§AB` は矢印つきのベクトル、`!cells` は空白区切り、`!draw` の `>` に太さを書かない・アイコンは `sun x y 倍率`（.8 くらい）。fr_sci.py を作り直したら apply_distractors。
- 済み：NZ / Digital Technologies 全学年（Year 2〜11。比較用の year-11/functions-and-random-numbers は除く）。図の pack は sets/nz-digital-technologies.txt、絵は sets/pics_cs_nz.py、ことばは n/en-nz-cs.txt。NZ の学校の教科は全部できた。次は IE → SG → IN → ZA → PH（学校の教科から）
- 国語の JSON を国の語に直す道具は tools/ela_local.py（`use("ca")`・`use("ph")`）、NZ 理科の誤答は tools/distractors/nz_science.json
- `tools/nz_catalog.py` は catalog.json 全体の形を変えるので、NZ の学年・教科を足すとき以外は動かさない
- guide の表は見出し行の下に `|---|` を書かない。`!draw` の `-`・`~` は点を3つ以上並べると折れ線。`!trend` は「最小 目盛り 最大 名前:値 …」で、横は等間隔
- guide の書き方の追加：式入りの分数は `{a + b//c}`、累乗の式は `x^(2t)`（`^{…}` は不可）、列ベクトル `[[4; −3]]`、集合のかっこは `&#123;`・`&#125;`、`!flow` は 4 箱まで、丸めた値には「=」でなく「about」を使う（計算の検査で止まる）
- 外国語の guide：レッスンの表を写さず、つまずき・覚え方・例題・短い読み物（`>`）と問い・最後に自分で話す／書くゲーム。単元ごとに場面を変える。ドイツ語の引用は „…“（閉じを " にしない）。データで始まる表には空の見出し行 `| | |` を付ける。JSON を一括置換で直すときは、わざとの誤答（「Est-ce que il」など）まで変えないこと。置換のあとは push の前に必ず `python3 tools/check.py`（1 つのエラーで全部の反映が止まる）
- 社会の図は tools/guide_map.py：`!usa TX,OK=O=Southwest ; CO=B=West | 説明`（州を塗る）、`!map 西,南,東,北 borders ; Egypt,Sudan=O=Label ; r 経度,緯度 …（川） ; - / ~ / > 色 …（線・矢印） ; o 経度,緯度 "City" R|L|T|B ; t … | 説明`（国名は tools/map_data/world.json のキー、空白は _）、`!time 1607=Jamestown ; 1620=… | 説明`（年表）。グラフ（需要と供給など）は !draw で描く
- 済み：US / Math / Grade 3（16単元）・Grade 4（18単元）・Grade 5（17単元）・Grade 2（16単元）・Grade 6（20単元）・Grade 1（16単元）・Kindergarten（15単元）・Grade 7（19単元）・Grade 8（17単元）・Algebra 1（20単元）・Geometry（23単元）・Algebra 2（16単元）・Precalculus（16単元）。US の算数は全学年できた。わざと見せる間違いの行には `<!--wrong-->`（画面には出ない）

## 本文に出す10問（インデックス対策、2026-12-23）

- クイズの問題は script（data-quiz-for）のデータだけで、本文のHTMLには出ていない。inc/solved.php がセット1〜10から1問ずつ（図のない問題を優先）選び、答えと解説つきで本文に出す（クイズの後・FAQの前）
- 学校の教科の全単元に出す（試験と jp は出さない）。`inc/solved-trial.json` の off の20単元は比較用なので出さず、結果が出るまで（2027年1月末ごろ）on・off の40単元には guide も書かない

## 国別の同じ単元を hreflang でつなぐ（2026-12-17）

- ほかの国の単元から作った単元（UK→IE・AU・NZ・MY、DE→AT・CH、ES→MX・AR、FR→BE-FR、NL→BE-VL、US→US-TX・CA・PH、CN→TW など）は Google に重複と見られるので、単元ページの head とサイトマップ（xhtml:link）で hreflang を付ける
- `python3 tools/build_hreflang.py` が `site/worksheets/inc/hreflang/{国}.json`（subject/grade/slug → {hreflang: パス}）を作る。同じ言語（zh-cn と zh-tw は同じ扱い、OpenCC で簡体字にして比べる）・同じ slug で、本文・要点・FAQ の 3 語の並びの重なりが 0.5 以上なら同じページ。1 つのまとまりに hreflang コードは 1 ページだけ（us と us-tx、ca-on と ca-bc は us・ca-on が優先）
- Actions が FTP の前に毎回実行する（deploy.yml）。手元でもコミットしておく。core.php の unit_alternates() を unit.php と sitemap.php が使う

## 検索の入口（2026-12-17）

- トピック×学年のページ `/{国}/{教科}/topics/{topic}/{grade}/`（views/topic_grade.php）：英語の国と、`inc/tg_text.php` に文がある言語（de fr it es es-MX es-AR pt-BR nl pl sv tr id vi th ko zh-CN zh-TW。ja・nb・da はなし。新しい言語は tg_texts() に足す）、その学年にトピックの単元が TOPIC_GRADE_MIN（2）以上あるとき。各単元の要点と例題 1 問（図のない問題）と答え、FAQ（FAQPage）。トピックページの学年見出しと学年ページのトピックのチップからリンク、サイトマップに入る（topics.php の topic_grade_path・topic_grade_groups）
- 学年ページ（英語の国）：h1 の下に短い説明、FAQ（FAQPage）。試験（is_exam_subject）は「SAT Math Practice Questions: 19,000 Free Questions with Answers」の形の title・h1、問題数は 1,000
- gs() に ACT・GCSE・NAPLAN・JEE Main・NEET・CBSE・WAEC・JAMB（「GCSE Mathematics」）。英語の gws() は gs() が特別な名前のとき「GCSE Mathematics Quizzes & Worksheets」

## 図形を動かす3問（単元ページのいちばん上のタブ、2026-12-24 から全部の国の図形の単元。jp は除く）

- 図形の単元は、上のタブ「図形を動かす」（先に表示）と「10問クイズ」。図形は3問だけで、終わったら10問クイズへ。`inc/fig.php`（unit.php から）・`assets/fig.js`・`fig.css`
- fig.js は全部の国で共通、文字は入れない。2D の SVG だけ（展開図の折りたたみも自前。three.js は使わない）。ことばは `inc/fig/t/{言語}.json`、対象の単元は `inc/fig/{国}.json`（u: 教科/学年/単元 → 型のリスト、labs: 自由に動かすユニット。3問は並びの順に出て、「もう3問」で続きから）。**JSON は直接なおさず** `tools/fig/t/{言語}.txt` と `tools/fig/units.py` を直して `python3 tools/fig/build.py`
- 型：angle(make・est・type) pairs(supp・comp・vert) para(corr・alt・same) rect(area・side・square・peri・both・most) tri(tri・right・par・trap) line mirror move(trans・refl・rot) net(yn・opp・box) circle(diam・area・circ・times) roll vol(box・side・cube・pri・cyl・cone) pyth(sq・leg・dist) sim(scale・area・par・mid) insc(insc・cen・dia・quad) coord(pt・sym・slope)、日本語だけ sides・quad・circle:rad
- クイズの下の「自由に動かすユニット」：`assets/fig-lab.js`（L.名前 = {動かし方: {s 初期値, c スライダーなど, d 図, h つまみ, o 数字の行}}）。ことばは t/{言語}.txt の [all] [rect3] …（all は共通、m_ 動かし方の名前、i_ お題、c_ または 動かし方_キー がスライダーの名前）。rect3 rect4 angle sym poly net pairs circle para move vol pyth sim insc coord。units.py の書き方は `lab`・`lab:最初の動かし方`・`lab=この,動かし方,だけ`。GA4 は fig_lab_start・fig_lab_mode
- 新しい図形の単元：units.py が slug で型を決める（`RULES` に合うか確かめ、build.py を実行）。新しい言語：en.txt と同じキーで {言語}.txt を作る（1 行目 `@es` のように書くと、その言語とちがう行だけでよい）。[t] の設定：dec 小数点、mul かけ算、div わり算、pt 座標の区切り（最後の空白も要る）、sq マス目の説明、col|1 フランス語の : ; ? ! の前の空白。文は × ÷ 3.14 (x, y) で書けば自動で変わる。[all] の sA・sP・sC は公式の文字、su・un は単位
- 型を足す：T.xxx が {q, s, ans, ok, no, ex, h, draw} を返す。JS・CSS を変えたら FIG_VER を上げる
- 英語漬け.com（/sansu/・/sugaku/ の図形30ページ）も同じ fig.js・fig-lab.js：ことばは t/ja.txt・ja-chu.txt（中学、π）・ja-kid.txt（小学）、ページの一覧とふりがなは `tools/fig/ja.py`。`python3 tools/fig/ja.py 出力フォルダ` で common/js/fig.js・fig-main.js を作り、ユーザーに送る（common.js に1行足すだけで、HTML と sansu-quiz.js は直さない）
- 途中の10問クイズ（wsr:）がある人と ?mq= で来た人には、クイズのタブを先に出す
- **10問クイズの中の図の問題（US・UK・AU の算数、2026-12-24。guide を書く国には必ず先にこれを入れる）**：単位の換算・数直線・時計・分数・グラフなどを動かして答える問題が、10問に3つ入る（3問で1、5問で2、20問以上で6）。点数・ランキング・続きからに入り、復習の記録（wsm:）には残さない（毎回ちがう数）。`assets/fig-num.js`（型 T.*、FIGQ、クイズの下の lab は FIGLX で fig-lab.js に足す）、ws.js の withFigs・figHit、`inc/fig.php` の num_unit・num_open。図形の単元は fig.js の型（net のほか）がそのままクイズにも入る
  - 出す数は必要な分だけ（型1つにつき2問まで、同じ問題は1回だけ、10問中 最大6問）。正解なら「Correct!」のあと自動で次へ、まちがいのときだけ説明と Next（ws.js の withFigs・figHit）
  - **理科・社会・情報の図**：`tools/fig/packs.py`（build_num.py が最後に呼ぶ。書き方は先頭の docstring）。内容は `tools/fig/sets/{国}-{教科}.txt` に1単元ずつ書く（pick 選ぶ・sort 分ける・order 順番・ud 増減・spot 図の部分・zone 帯・cv グラフ・fm 計算・web 食物網、＋動かす図 lab）→ `inc/fig/p/`。図は `assets/fig-set.js`（全教科共通）・`fig-sci.js`（理科）、絵は sets/pics_sci.py、ことばは n/{言語}-sci.txt。
    国ごとに、その国の教育課程の順・用語・地名・生き物で書く（ほかの国のファイルを写さない）。済み：US 理科（192単元）・UK 理科（171単元）・AU 理科（114単元）・CA-ON 理科（109単元。絵は sets/pics_sci_ca.py（五大湖・Canadarm・浄水場・自転車など）、ことばは en-ca-sci.txt。fm の q・k・e では {2*a} や {a>1?"x":"y"} のような式も使える）・US 社会（87単元）・UK 歴史（36単元）・UK 地理（28単元）・US 情報（124単元）・UK 情報（111単元）・AU 情報（79単元）
  - 情報の図：`assets/fig-cs.js`（2進数 bin・ロボット rob・論理ゲート gt・真理値表 tt・並べ替え srt・探索 bs・添字 ix・暗号 cz・プログラムを追う cd・表計算 sh・表 db・ネットワーク nw・並列 pa など。型の一覧はファイルの先頭）、絵は sets/pics_cs.py、ことばは n/en-cs.txt。sets では tree（はい・いいえの木）と line（コードの正しい行・まちがいの行をタップ）も使える。コードは国の試験の書き方（US は blk・py・csp・java、UK GCSE は erl）。A level 用に スタックとキュー stk・二分木 bt・グラフ gr・状態機械 fsm・ハッシュ hash・LMC lmc・ビットマスク mask・∧∨¬ の真理値表 tt:sym、lab は stack・bst・graph・machine・lmc。UK の絵は pics_cs_gb.py（*_gb）、ことばは en-gb-cs.txt（@en-cs の差分）。AU の絵は pics_cs_au.py（*_au：気象観測装置・牧場の衛星インターネット・改札・Python のクラスなど）、ことばは en-au-cs.txt（decimal・Python）。sets で先頭の 0 を残す数は '0.1000 のように ' を付ける
  - 社会の図：`assets/fig-soc.js`（地図 map・mapg、年表 tl、需要と供給 sd、緯度経度 ll、雨温図 cg、方位・縮尺・地図のマス・人口ピラミッド）、地図は sets/pics_soc_maps.py（world.json と usa から）、絵とグラフは pics_soc_draw.py、ことばは n/en-soc.txt（英国は en-gb-soc.txt）。英国は地図が sets/pics_uk.py（map_data/uk.json の細かい輪郭、base の uk=1）、絵とグラフが pics_uk_draw.py（理科の絵を社会のことばで使うときは REWORD）。年表の出来事は 40 字まで・目盛りは 8 つまで。lab が parts の単元には spot・map・tl・cv のどれかが要る（なければ build がエラー）
  - NZ の算数：num（units_num.UNITS["nz"]、en-nz.txt、お金は nzd＝10c から）＋図のない単元は pack（sets/nz-maths.txt・pics_mth_nz.py・en-nz-mth.txt）。算数で pack にない単元は num にもどる（inc/fig.php の num_unit）。くり返しもようの型は pat:2・pat:3・pat:4
  - 確率の nl:likely は :3（袋のビー玉、impossible・possible・certain）と :w（5つのことば）もある。第1象限の座標は q1:pt・q1:slide（lab q1）
  - 単元と型の表は `tools/fig/units_num.py`、ことばは `tools/fig/n/{言語}.txt`（en-gb は1行目 @en でちがう行だけ）→ `python3 tools/fig/build_num.py`（inc/fig/num-{国}.json・n/{言語}.json）。ほかの国は、ことばのファイルと units_num.py の表を足す。国の設定は units_num.CC の o：cur（usd・gbp・aud・cad。硬貨と札は fig-num.js の CUR）・sep（この数から桁を区切る。AU は 10000）・th（区切りの文字）・tsep（時刻）。図には今の値の枠・Hint（hi_型_種類）・矢印ボタン（c.nud）を付ける。JS を変えたら FIG_VER、ws.js は ASSET_VER。GA4 は quiz_figure（fig_type・fig_ok）
- 効果は GA4 の fig_start・fig_answer・fig_complete・fig_to_quiz・fig_tab（fig_unit つき）と quiz_start・quiz_complete でくらべる。2027年1月上旬に見る

## 角度を3Dで動かすページ（2026-12-24）

- `/worksheets/{国}/{算数}/angles-3d/`（独は `de/mathe/winkel-3d/`）。いまは us・uk・de・fr・kr・in。英語漬け.com の /sansu/kakudo-3d.html の海外版だが、**翻訳やコピーはしない**：扱う場面・順番・ことば・本文・FAQ をその国の教育課程で作り直す
- 3D は `assets/angle3d.js`（全部の国で共通、文字は入れない。three.js r128 は CDN）と `angle3d.css`。ことばと国の設定は `inc/angle3d/{国}.json`（**直接なおさず** `tools/angle3d/{国}.py` を直して `python3 tools/angle3d/build.py`）。英語の共通の文は en.py、国で違う所だけ us.py・uk.py の S
- 国の設定 opt：prot（double＝2段目盛りの分度器、geo＝Geodreieck）、ra（直角の印。sq＝四角、dot＝弧に点）、dec（小数点）、real（身のまわりの物）、pairs
- build.py は、足りない文・無い単元へのリンク・国どうしの本文の重なり（3語の並び 15% 以上）で止まる
- リンクは自動：算数トップ（学年の上）・学年・角度の単元のページに `angle3d_card()`（国の .py の grades・units）。`#3d-場面` でその場面が開く。サイトマップにも入る
- 国を足す：近い国の .py をコピー → 場面・本文・FAQ を書き直す → COUNTRIES に足す → build.py → 絵（assets/a3/{国}-{場面}.webp と {国}-og.jpg）。angle3d.js・css を変えたら inc/angle3d.php の ANGLE3D_VER を上げる

## スマホ幅のはみ出し（2026-12-26 に全部のページを 360px で測って直した）

- 表は `sn-table` に min-width を付けない（600px 以下では表だけが横にスクロールする）。長い単語は枠の中で折る（ws.css の overflow-wrap・hyphenate-limit-chars）。grid の列は `minmax(0,1fr)`
- 問題に計算機の生の数字（21.333333333333332149…）が残ったら check.py がエラーにする → `python3 tools/fix_floats.py`
- 文字の欄（domain など）に辞書やリストが入っても check.py がエラーにする

## 触ってはいけないもの

- `site/worksheets/inc/secret.php`（サーバーにだけある鍵。リポジトリに入れない）
- DB は ws_ で始まるテーブルと jd_word 以外を変更しない（`api/sync.php` は ws_country・ws_subject・ws_grade・ws_unit、`api/jd_sync.php` は jd_word、`api/me.php` は成績の ws_user・ws_device・ws_score・ws_day・ws_day_sub だけを書く。成績の表は INSERT と UPDATE だけで、DELETE・DROP・ALTER は書かない）
- `/aplus/` の他のフォルダ（sitemap.php は site/top/ で管理する）

## 国語（英語圏の Language Arts）

US / ELA（Common Core State Standards for English Language Arts & Literacy）— country `us`、subject `ela`（name「English Language Arts」、sort 2。science は 3、computer-science は 4 にずらした）、grade `grade-N`、Letter。問題・文・読解文はすべてこのサイトのために書いたもの（既存の本や問題集の文を写さない）。
生成は `python3 tools/ela_run.py grade-3 [slug|番号…]`（seed は 610000 + 1000 × 学年 + sort）。単元は `tools/ela_g3a.py`（文法 L.3.1）・`ela_g3b.py`（書き方 L.3.2・語彙 L.3.4–5）・`ela_g3c.py`（読解 RI・RL）の UNITS = [(slug, sort, 関数)]、関数は (U, P) を受け取って dict(code, std, title, short, meta, kb, ks, body, faq, sets) を返す。ela_run.FILES に学年のファイルを並べる。
共通部品は `tools/ela_common.py`（sci_common の Unit・item・lesson、item_cs（大文字小文字だけ違う選択肢を許す：大文字の問題用）、make（seo「Plural nouns Worksheets – Grade 3 ELA (Common Core)」、domain は RL/RI/RF/L/W/SL から、standard_url は thecorestandards.org/ELA-Literacy/L/3/、US_BAD でイギリス式の綴りを止める）、q（例文を斜体）・u（下線））と語の表 `tools/ela_words.py`（複数形と間違いやすい形、不規則動詞、past・ing・third、比較級、ORDERS（実際の大小の順）、接頭辞・接尾辞と意味、IDIOMS と LITERAL、LADDERS）。
**Unit の重複判定は単元全体（問題文＋答え）**なので、セットの配分は scratchpad の pool.py（`python3 pool.py ela_g3b capitalization`）で各 maker の問題数を数えてから書く。文の組み合わせが不自然にならないよう（毎日 open the presents、the dogs have a red bike など）、主語と動詞・形容詞と名詞は組で持つ。
トピックは topics.php の `topic_defs_ela()`（grammar・capitalization-and-punctuation・spelling・vocabulary・reading-informational-text・reading-literature）。fields.php の subject_group には入れていない（ランキングの分野はまだなし）。home_text.php の subject_kind で ela は本のアイコン
Grade 3: 1. parts-of-speech 2. plural-nouns 3. abstract-nouns 4. irregular-verbs 5. verb-tenses 6. subject-verb-agreement 7. comparative-and-superlative 8. conjunctions 9. capitalization 10. commas-and-quotation-marks 11. possessive-nouns 12. spelling-with-suffixes
13. prefixes-and-suffixes 14. root-words 15. context-clues 16. literal-and-nonliteral-language 17. shades-of-meaning 18. main-idea-and-details 19. character-traits-and-feelings 20. text-features 21. cause-and-effect 22. sequence 23. point-of-view ✓
Grade 4（`tools/ela_g4a.py`〜`ela_g4c.py`）: 1. relative-pronouns-and-adverbs 2. progressive-verb-tenses 3. modal-auxiliaries 4. order-of-adjectives 5. prepositional-phrases 6. fragments-and-run-ons 7. commonly-confused-words 8. capitalization 9. commas-and-quotation-marks 10. greek-and-latin-roots 11. similes-and-metaphors 12. idioms-adages-and-proverbs 13. synonyms-and-antonyms 14. theme 15. text-structure 16. firsthand-and-secondhand-accounts 17. poems-drama-and-prose 18. reasons-and-evidence ✓
Grade 5（`tools/ela_g5a.py`・`ela_g5b.py`）: 1. conjunctions-prepositions-and-interjections 2. perfect-verb-tenses 3. verb-tense-shifts 4. correlative-conjunctions 5. commas-in-a-series-and-after-introductions 6. commas-with-yes-no-tag-questions-and-names 7. punctuating-titles 8. greek-and-latin-roots 9. figurative-language 10. homographs 11. making-inferences 12. summarizing ✓
トピック：titles→capitalization-and-punctuation、homograph→vocabulary、inferenc・summar→reading の 2 つ
Grade 2（`tools/ela_g2a.py`（L.2.1・L.2.2）・`ela_g2b.py`（L.2.4・L.2.5・RI.2.2・RL.2.2）。K–2 なので title・kb ≤ 40、ks ≤ 90）: 1. collective-nouns 2. irregular-plural-nouns 3. reflexive-pronouns 4. irregular-past-tense-verbs 5. adjectives-and-adverbs 6. compound-sentences 7. capitalization 8. commas-in-letters 9. contractions-and-possessives 10. compound-words 11. prefixes-and-root-words 12. context-clues 13. shades-of-meaning 14. main-topic 15. fables-and-lessons ✓
トピック：compound-word→vocabulary、main-topic→reading-informational-text
Grade 1（`tools/ela_g1a.py`（L.1.1・L.1.2。前置詞はボールと机・箱の SVG）・`ela_g1b.py`（RF.1.3・L.1.4・L.1.5・RL.1.3・RI.1.5））: 1. common-and-proper-nouns 2. singular-and-plural-nouns 3. pronouns 4. verb-tenses 5. adjectives 6. conjunctions 7. prepositions 8. articles-and-determiners 9. kinds-of-sentences 10. capital-letters-and-commas 11. short-and-long-vowels 12. consonant-digraphs 13. word-endings 14. word-categories 15. characters-setting-and-events 16. text-features ✓
トピック：determiner→grammar、categor・word-ending→vocabulary
Kindergarten（`tools/ela_gka.py`（RF.K：文字・音・韻・音節・短母音・sight words。絵は sci_kids.card・row）・`ela_gkb.py`（L.K・RL.K。位置は ela_g1a.pos_svg、数の絵は k_pics.row_svg））: 1. capital-and-small-letters 2. first-and-last-sounds 3. rhyming-words 4. syllables 5. short-vowel-sounds 6. sight-words 7. plural-nouns 8. question-words 9. position-words 10. capitals-and-periods 11. opposites 12. sorting-into-groups 13. characters-and-setting ✓
トピック：small-letters・first-and-last-sounds・sight-word→spelling、capitals→capitalization-and-punctuation、opposite・sorting→vocabulary、position-word・question-word→grammar
Grade 6（`tools/ela_g6a.py`（L.6.1・L.6.2・L.6.4・L.6.5）・`ela_g6b.py`（L.6.3a・RI.6.2・RI.6.8・RL.6.6。文の結合は ela_g6a.NONR を使う））: 1. pronoun-case 2. intensive-pronouns 3. pronoun-shifts-and-vague-pronouns 4. commas-parentheses-and-dashes 5. greek-and-latin-affixes 6. personification-and-figurative-language 7. word-relationships-and-analogies 8. connotation-and-denotation 9. combining-sentences 10. central-idea 11. claims-and-evidence 12. narrators-point-of-view ✓
Grade 7（`tools/ela_g7a.py`（L.7.1–L.7.5：句と節（[語|ラベル] の印で下線）、文の4種類（ST の組から simple〜compound-complex を作る）、修飾語の位置（MOD：正しい文・短くした文・誤り 2 つ）、coordinate adjectives（COORD・CUMUL）、つづり（SP、mutate で 3 つ目の誤り）、簡潔な言葉（WORDY・REDUND・PREC）、語根（ROOTS7）、allusion（ALLU、比喩の文は ela_g5b.FIG5））・`ela_g7b.py`（RL.7.2 theme（STORY 14、文を 1 つ落として変化）、RI.7.6 筆者の立場（PV）、RI.7.8 議論の評価（ARG・FALL）、RL.7.4 詩の音（LINES・STANZA。alliteration と assonance は互いを誤答にしない）））: 1. phrases-and-clauses 2. simple-compound-and-complex-sentences 3. misplaced-and-dangling-modifiers 4. coordinate-adjectives 5. commonly-misspelled-words 6. concise-language 7. greek-and-latin-roots 8. allusions 9. theme 10. authors-point-of-view 11. evaluating-arguments 12. sound-devices-in-poetry ✓
トピック：coordinate-adjective→capitalization-and-punctuation（grammar の out）、misspell→spelling、allusion・concise→vocabulary、reading-literature の out に authors-point-of-view
Grade 8（`tools/ela_g8a.py`（L.8.1–L.8.5：verbals の [句|g/p/i|n/a/v] の印、AV（受け身の組。pas()・act()）、MOODS と SUBJ（仮定法の穴うめ）、SH（shift の文・正しい文・別の誤り・種類）、PURP・DASH・OMIT・CUT（ダッシュと省略符）、ROOTS8、IRONY・PUNS・FIG8、CON（肯定・中立・否定の語））・`ela_g8b.py`（RL.8.6 DRAMA（読者が知っていること・人物の思い込み・suspense/humor）と SIT、RL.8.3 DLG（台詞と性格）・INC（出来事と決断）、RI.8.8 CLAIM（関連する／しない根拠）、RI.8.9 CONF（2 つの文章。Text 1・2 の順を入れかえるので、pick() で 1 つの問題関数が同じ組を 2 回使わない）））: 1. verbals 2. active-and-passive-voice 3. verb-moods 4. shifts-in-voice-and-mood 5. ellipses-and-dashes 6. greek-and-latin-roots 7. verbal-irony-and-puns 8. shades-of-connotation 9. dialogue-and-character 10. dramatic-irony 11. relevant-and-irrelevant-evidence 12. conflicting-information ✓
トピック：verbal・(^|-)voice・mood→grammar（out に irony）、verbal-irony・puns→vocabulary（pun だと punctuating に当たる）、conflicting→reading-informational-text、dramatic→reading-literature
Grades 9–10（grade `grades-9-10`、name「Grades 9–10」、sort 9。`tools/ela_g9a.py`（L.9-10.1・2・4b・5：PAR（並列の正しい文と誤り 2 つ）・PFILL、PH（句：prep/part/ger/inf/appos/abs）・CL（節：noun/rel/adv）を mk_parse で、SEMI と CONJ（接続副詞）、COLL（コロンの前の完全文・動詞だけの前置き・項目）・CPS・CS、WF（verb/noun/adj/adv の語族と例文）、EUPH・OXY・NOT_OXY、NU（似た語の差））・`ela_g9b.py`（RL.9-10.5 STRUCT（flashback・foreshadowing・in medias res・cliffhanger）、RL/RI.9-10.4 TONE（8 つの語調、NEAR で紛らわしい組を誤答にしない）、RI.9-10.6 APPEAL（ethos・pathos・logos）と DEVICE、RI.9-10.8 FALL9（Grade 7 にない 6 種の誤謬）））: 1. parallel-structure 2. types-of-phrases 3. noun-relative-and-adverbial-clauses 4. semicolons-and-conjunctive-adverbs 5. colons 6. word-forms-and-suffixes 7. euphemism-and-oxymoron 8. nuances-in-word-meaning 9. story-structure 10. tone-and-word-choice 11. rhetorical-appeals 12. logical-fallacies ✓
トピック：parallel→grammar（out に semicolon・colons）、euphemism・oxymoron・nuance→vocabulary、fallac・rhetoric→reading-informational-text、tone-and→RI と RL の両方
Grades 11–12（grade `grades-11-12`、sort 10。`tools/ela_g11a.py`（L.11-12：ハイフン（CM・LY・UNITS_N・PREF・SUSP、HY_RULE）、usage（FILL の行、USAGE は rule／myth／contested、CHANGE）、混同語（CONF：2 つの空欄の文で 4 通りの組み合わせ）、文の形（SV：loose・periodic・balanced・inverted、CUM から loose・periodic・medial・split を作る）、HYPER・PARADOX・UNDER、外来語（FOR と FOR_KIND：空欄の誤答は品詞の違う語）、ACAD（誤答は品詞の違う語））・`ela_g11b.py`（RL.11-12.6 SAT（文字どおり・本当の意味・標的）・SARC・SITU・PARODY、RI.11-12.6 RD（chiasmus・asyndeton・polysyndeton・epistrophe・hypophora）と PURP、視点は SCENE からテンプレートで 5 種、UNREL（手がかりの文は 1 つだけにする）、W.11-12.8 TOPIC・WEAK（歴史の話題には「古い」を使わない：HIST）・TYPE・PLAG、W.11-12.1 ARG（claim・evidence・reasoning・counterclaim・rebuttal）・CLAIMQ））: 1. hyphenation 2. contested-usage 3. commonly-confused-words 4. sentence-variety-and-syntax 5. hyperbole-paradox-and-understatement 6. latin-and-foreign-phrases 7. academic-vocabulary 8. satire-and-irony 9. advanced-rhetorical-devices 10. narrative-point-of-view-and-unreliable-narrators 11. evaluating-sources 12. argument-structure ✓
トピック：usage→grammar（out に foreign）、hyperbole・academic→vocabulary、sources→reading-informational-text、satire→reading-literature
Grade 3 に 24. fables-folktales-and-central-message（RL.3.2、`tools/ela_g3d.py`。ST の 26 話（fable・folktale・myth、各国の昔話ふうの自作）：中心のメッセージ、それを示す key detail（ほかの文が答えにならないように書く）、順に retell、最初と最後の出来事、種類の判別（INFO の説明文も））✓
US ELA は Kindergarten〜Grades 11–12 まで完了

UK / English（National Curriculum in England: English programmes of study、English Appendix 1（spelling）・Appendix 2（vocabulary, grammar and punctuation）。KS2 の SPaG test に合わせる）— country `uk`、subject `english`（name「English」、sort 4）、grade `year-N`、A4。イギリス英語（full stop・inverted commas・semi-colon・fronted adverbial・Standard English）。問題・文はすべて自作。
生成は `python3 tools/uk_eng.py year-6 [slug|番号]`（seed は 620000 + 1000 × 学年 + sort、学年のファイルは uk_eng.FILES）。単元の関数は fn(U) で dict(area, std, title, short, meta, kb, ks, body, faq, sets) を返す。area は G Grammar／P Punctuation／S Spelling／V Vocabulary／R Reading comprehension（domain）、standard_code は「Year 6: Vocabulary, grammar and punctuation」「Year 6: Spelling (Appendix 1)」、standard_url は GOV.UK の English programmes of study、seo「Year 6 English: Relative clauses Worksheets (SPaG)」。UK_BAD で米国式の綴り・語（color・math・semicolon・quotation marks・cookie など）を止める（誤答の綴りにも使えない）。
プールの数は scratchpad の pool2.py（`python3 pool2.py uk_eng_y6a word-classes`、tot が各 maker の合計）。セットの配分を書くときに `(x, 0) if False else …` のような式を書かない（必ず 5 セット × 20 を素直に書く）。
トピックは topics.php の `topic_defs_english_uk()`（grammar・punctuation・spelling-and-vocabulary）、core.php の subject_standard() に uk/english
Year 6（`tools/uk_eng_y6a.py`：WC の [語|品詞] 印、SAME（品詞が変わる語）、SO、AP（能動・受動を作る）、SUBJ・FORMAL・FORMAL_S・FORM_SENT、REL、SUB、VERBS × SUBJS（完了・進行形）、MOD_BASE（天気は It）、STD・STD_FULL／`uk_eng_y6b.py`：SEMI・COLON_EX・LISTS・SEMI_LIST、PAREN・FRONT・AMBIG、所有のアポストロフィは持ち主 × 物で生成、CONTR・ITS・WHOSE、SPEECH、HYPH・COMP・PREF_H・ELLIP・BULLETS、SYN・ANT・LINKS・COH、SUF（誤答は手書き、END_SET）、HOMO（2 つの空欄）・MEAN・TRICKY（Year 5–6 statutory word list））: 1. word-classes 2. subject-and-object 3. active-and-passive-voice 4. the-subjunctive-and-formal-language 5. relative-clauses 6. main-and-subordinate-clauses 7. perfect-and-progressive-tenses 8. modal-verbs-and-adverbs-of-possibility 9. standard-english 10. colons-semi-colons-and-dashes 11. parenthesis-and-commas 12. apostrophes 13. inverted-commas 14. hyphens-ellipsis-and-bullet-points 15. synonyms-antonyms-and-cohesion 16. suffixes 17. homophones-and-tricky-spellings ✓
Year 5（`tools/uk_eng_y5a.py`：VSUF（-ate/-ise/-ify/-en）・VPRE（dis/de/mis/over/re）・REL5・OMIT（関係代名詞の省略）・M5_BASE・ADV5・FA（fronted adverbial）・PAREN5／`uk_eng_y5b.py`：SIL（silent letters）・EI と OUGH（音ごと）・WL（Year 5–6 word list のうち Year 6 の TRICKY にない 42 語、例文つき）・CLISTS・ADDR・AMB5（commas）。Year 6 と同じデータは使わない。US 式の綴りは誤答にも書けないので recognize などは避ける）: 1. verbs-with-suffixes 2. verb-prefixes 3. relative-clauses 4. modal-verbs-and-possibility 5. fronted-adverbials 6. brackets-dashes-and-commas 7. silent-letters 8. ie-ei-and-ough 9. statutory-spelling-words 10. commas-to-clarify-meaning ✓
トピック：silent-letter・ie-ei→spelling-and-vocabulary
Year 4（`tools/uk_eng_y4a.py`：DET（決定詞が 1 つだけでない文もあるので問いは「Which of these words is a determiner?」）・A_WORDS/AN_WORDS・POSS・DP（determiner か pronoun か）・REPL、NP（det, adj, 名詞の修飾語, 主名詞, 前置詞句。修飾語は本当の名詞だけ）、FA4、STD4（現在形でも通じる文には yesterday などを付けて誤答が正しくならないように）、OWN4（複数の持ち主のときは物も複数 tpl）、SP4（!/. はどちらも通るので end の誤答に入れない）／`uk_eng_y4b.py`：COH・REF（代名詞の指すもの）、NEG・OTH（prefix）、SHUN・LY・OUS・ATION、HOM（Year 6 と重ならない組）、PAT（ch・gue・que・sc・y・ou・ey）、WL4（Year 3 and 4 word list のうち 62 語））: 1. determiners-and-pronouns 2. expanded-noun-phrases 3. fronted-adverbials-and-commas 4. standard-english-verb-forms 5. plural-and-possessive-s 6. direct-speech 7. pronouns-and-nouns-for-cohesion 8. prefixes 9. suffixes 10. homophones 11. spelling-patterns 12. year-3-and-4-word-list ✓
トピック：direct-speech・possessive→punctuation、word-list→spelling-and-vocabulary
Year 3（`tools/uk_eng_y3a.py`：AN3・FAM・CJ・AP3/APF/APM・PV/PS（present perfect）・SP3（直接話法と reported の組）／`uk_eng_y3b.py`：TXT（8 つの文章 × 4 つの小見出し × 3 文）、P3（prefix。REALW＝ほかの接頭辞でも本当にある語。m_which は SAFE だけ）、SX（強勢で子音を重ねるか）、ST（-sure・-ture）、WL3（Year 4 で使わなかった list の語。REAL＝つづりの誤答に入れた本物の語は「間違い」にしない））: 1. a-or-an 2. word-families 3. conjunctions-for-time-place-and-cause 4. adverbs-and-prepositions-for-time-and-cause 5. present-perfect 6. inverted-commas 7. paragraphs-headings-and-subheadings 8. prefixes-un-dis-mis-and-re 9. adding-suffixes-to-longer-words 10. sure-and-ture-endings 11. year-3-spelling-words ✓
トピック：a-or-an・preposition・paragraph・present-perfect→grammar、ture-endings→spelling-and-vocabulary
Year 1（`tools/uk_eng_y1.py`。大文字・小文字だけ違う選択肢は ela_common.item_cs。CN は ^n: など印つきの文（名前・場所・曜日・I）、ST1（4 文の話 20 本））: 1. capital-letters-and-full-stops 2. question-marks-and-exclamation-marks 3. capital-letters-for-names-and-i 4. joining-with-and 5. putting-sentences-in-order 6. plurals-s-and-es 7. adding-ing-ed-and-er 8. prefix-un 9. ff-ll-ss-zz-and-ck 10. days-of-the-week-and-the-alphabet 11. tricky-words ✓
Year 2（`tools/uk_eng_y2.py`）: 1. making-nouns 2. ful-less-and-ly 3. er-and-est 4. joining-words 5. statements-questions-exclamations-and-commands 6. noun-phrases 7. past-and-present-tense 8. commas-in-lists 9. apostrophes 10. homophones 11. spelling-patterns 12. adding-endings ✓
トピック：punctuation の out に statements（commands の comma に当たる）。UK English は Year 1〜6 まで完了
UK / English / KS3（Year 7–9、English programmes of study: key stage 3。standard_code は「KS3: Reading」「KS3: Writing」「KS3: Grammar and vocabulary」、seo の末尾は (KS3)、uk_eng の area に W Writing を足した）— 単元は `tools/uk_eng_y7.py`〜`uk_eng_y9.py`、共通部品は `tools/uk_ks3e.py`：
cu(area, std, title, short, meta, kb, ks, body, faq, EX, DEFS, Q, quote=True) は分類の単元（EX = [(例, ラベル)]、DEFS = {ラベル: 定義}、Q の id・find・odd・def・mean に {L}・{D}、plain で下線を外す、expl で解説の形を変える。find・odd・mean の「a <b>abstract」は _an が an に）、bu(…, BANK, names) は穴うめの単元（BANK = [(___ の文, 答え, [誤答], 解説)] を 45 行ほど）。
ラベルが重なる分類（relative clause と subordinate clause、prepositional phrase と adverbial phrase）は作らない（adverbial clause・-ly の adverbial phrase にした）。Shakespeare の def・mean は答えが見えないよう DEFS を古い語の一覧に
Year 7: simple-compound-and-complex-sentences figurative-language narrative-perspective formal-and-informal-language types-of-noun poetic-forms purpose-and-text-types discourse-markers greek-and-latin-roots ✓
Year 8: persuasive-techniques tone-and-mood structural-devices characterisation sentence-functions sentence-openers drama-terms shakespeares-language commonly-confused-words ✓
Year 9: rhetorical-devices poetic-devices advanced-literary-devices genre-conventions argument-structure punctuation-for-effect phrases-and-clauses commonly-misused-words ✓
トピックに reading-and-analysis（Reading and analysis）と writing（Writing）を足した。UK English は Year 1〜9 まで完了
UK / English / KS4（Year 10–11、GCSE English Language subject content and assessment objectives（DfE）。standard_code は「GCSE English Language: Reading」「… Writing」「… Writing (vocabulary, grammar and accuracy)」「… Spoken language」（area L を足した）、standard_url は STD_URL_GCSE、seo の末尾は (GCSE)）— 単元は `tools/uk_eng_y10.py`・`uk_eng_y11.py`（uk_ks3e の cu・bu）。
bank の誤答が実は正しくなる文（Between the two sources、the most critical of the two）は入れない
Year 10: assessment-objectives narrative-structure forms-of-non-fiction-writing sensory-description connotations spelling-for-gcse ✓
Year 11: nineteenth-century-vocabulary writers-attitude-and-tone structural-shifts spoken-language-features comparing-writers proofreading-and-accuracy ✓
UK English は Year 1〜11 まで完了
AU / English（Australian Curriculum v9.0 English F–10）— country `au`、subject `english`（name「English」、sort 4）、grade `foundation`・`year-1`〜`year-10`、A4。
`python3 tools/au_eng.py [学年 [slug|番号 …]]`（seed は 630000 + 1000 × AU の学年 + sort）。AU の Year N は UK の Year N+1 の単元（Foundation ← UK Year 1、Year 10 ← UK Year 11）を新しい seed で作り、au() で直す：
PH（KS2・SATs・SPaG・GCSE・AO・statutory list・National Curriculum の文、英国の地名と川・山（Thames → Murray、Ben Nevis → Mount Kosciuszko、London → Sydney…）、hedgehog → echidna（本文の事実も直す）、badger → wombat）→ Year N を Year N−1（Year 1 → Foundation）→ WORDS（inverted commas → quotation marks、Standard English → Standard Australian English、pupils → students、lorry → truck）。
DROP（England の statutory word list と GCSE の assessment objectives）、RENAME（inverted-commas → quotation-marks、spelling-for-gcse → commonly-misspelt-words、standard-english → standard-australian-english）。LEAKS が残ると止まる（BADS に全部ためてから止める）。
standard_code は「Year 5: Language」（G・P・V は Language、S・W・L は Literacy、R は Literature）、standard_text の末尾に v9 の strand と sub-strand、seo は「Year 5 English: … Worksheets (Australian Curriculum)」。トピックは topic_defs_english_uk を共用。UK English の生成スクリプトを直したら au_eng.py も実行する
AU / English は Foundation〜Year 10（107 単元）まで完了
CA / English（Ontario: subject `language`（name「Language」、sort 4、Grade 1–8、The Ontario Curriculum, Grades 1–8: Language 2023）と `english`（name「English」、sort 5、Grade 9–12、ENG1W・ENG2D・ENG3U・ENG4U）。BC: subject `english-language-arts`（sort 4、Kindergarten–Grade 9））—
`python3 tools/ca_ela.py on|bc [grade [slug|番号 …]]`（seed は Ontario 640000・BC 650000 + 1000 × 学年 + sort、問題が足りないときは +7 ずつ）。US ELA の同じ学年の単元（Ontario Grade 9・10 は US Grades 9–10 の前半・後半、11・12 は Grades 11–12 の前半・後半、BC Grade 9 は Grades 9–10 の全部）を新しい seed で作り、
ca() で直す：「(Common Core …)」を消す → PH（米国の地名・州 → カナダの州と都市、Statue of Liberty → CN Tower、独立宣言の年表 → Confederation、Fahrenheit → Celsius、マイル・フィート・ポンド・ガロンの文、U.S. Geological Survey → Natural Resources Canada、Presidents’ Day → Family Day）→ UNIT（数＋pound・feet・inch → kilogram・metre・centimetre）→ SP（colour・favourite・neighbour・humour・centre・theatre・grey・metre・litre・defence・cancelled・travelled・labelled。-ize と analyze はそのまま）。LEAKS が残ると止まる。
standard_code は Ontario 1–8 が「Grade 3: B3 Language Conventions for Reading and Writing」（L.x.1–3 → B3、L.x.4–6・RF → B2、RL・RI → C1、W → D1）、9–12 が「ENG3U: Writing (Applying Knowledge of Conventions)」、BC が「Grade 4: Language features, structures, and conventions」（RL → Story/text、RI・RF → Strategies and processes）。
トピックは topic_defs_ela を共用、home_text の subject_kind で language・english-language-arts は本のアイコン。US ELA の生成スクリプトを直したら ca_ela.py も実行する
CA / English は Ontario Grade 1–12（Language・English）と BC Kindergarten–Grade 9（ELA）の 291 単元まで完了
SG / English（MOE English Language Syllabus 2020、Primary 1–6・Secondary 1–4）— country `sg`、subject `english`（name「English」、sort 4）、A4。
`python3 tools/sg_eng.py [学年 [slug|番号 …]]`（seed は 660000 + 1000 × 段階（P1–P6 = 1–6、Sec 1–4 = 7–10）+ sort）。同じ年齢の UK English の単元（Primary N ← UK Year N+1、Secondary N ← UK Year N+7）を作り、au_eng.PH（英国の地名・試験の文を外す）→ SG2（オーストラリアの語をシンガポールに：Bukit Timah Hill、Kallang River、Marina Bay Sands、echidna → pangolin（本文の事実も）、NAPLAN → PSLE）→ Year N を Primary／Secondary に → inverted commas → quotation marks。
イギリス式の綴り・Standard English・lorry・British はそのまま（シンガポールも同じ）。standard_code は「Primary 4: Grammar」（G・P → Grammar、V → Vocabulary、S・W → Writing and Representing、R → Reading and Viewing、L → Speaking and Representing）、standard_url は MOE の primary syllabus ページと 2020 G2/G3 EL Syllabus PDF。
トピックは topic_defs_english_uk を共用。UK English・au_eng.PH を直したら sg_eng.py も実行する
SG / English は Primary 1〜Secondary 4（96 単元）まで完了
IN / English（Class 1–8 は NCERT English の learning outcomes（NCF-SE 2023）、Class 9–10 は CBSE English Language and Literature (184) 2025-26）— country `in`、subject `english`（name「English」、sort 4）、grade `class-N`、A4。
`python3 tools/in_eng.py [class-N [slug|番号 …]]`（seed は 670000 + 1000 × Class + sort）。sg_eng と同じ作り方：Class N ← UK Year N+1、au_eng.PH → IN2（Kangchenjunga、Ganga、New Delhi、Taj Mahal、pangolin、mongoose、Mumbai など。名前も Mia → Ananya などに（小文字の形も））→ Year N を Class N に → £ → ₹、pence → paise。
standard_code は Class 1–8「Class 4: Grammar」（Grammar／Vocabulary／Literature／Writing）、Class 9–10「Class 9: Writing Skills and Grammar」「Class 9: Literature」、standard_url は NCERT の教科書ページと CBSE の English_LL_2025-26.pdf。
au_eng.PH に Manchester・Devon・Stonehenge を足した（au・sg・in の 3 つとも作り直した）。トピックは topic_defs_english_uk を共用。UK English・au_eng.PH を直したら in_eng.py も実行する
IN / English / Class 11–12（CBSE English Core (301) 2025-26）— `python3 tools/in_core.py [class-11|class-12 [slug|番号 …]]`（seed は 680000 + 1000 × Class + sort）。単元の並びは in_core.UNITS。
自前の単元は `tools/in_core_own.py` の OWN（uk_ks3e の bu で tenses・modals-and-determiners・active-and-passive-voice・editing-and-error-correction、cu で classified ads / posters / speeches / debates、note-making の略語、notices and invitations、letters / articles / reports）。
残りは US ELA Grades 9–10・11–12 の単元を新しい seed で作り、ca_ela.ca（米国の地名・単位をなくす）→ IN3（カナダ → インドの地名・機関：Geological Survey of India、National Center for Seismology、ICMR、ISRO、Census of India、Parliament、Chief Minister、district、rupees、cricket、cyclone、the Revolt of 1857）→ -ise に。
standard_code は「Class 11: Grammar」「Class 12: Language and Usage」「… Creative Writing Skills」「… Reading Skills」「… Literature」「… Vocabulary」、standard_url は CBSE の English_core_SrSec_2025-26.pdf。US ELA を直したら in_core.py も実行する
IN / English は Class 1〜12（119 単元）まで完了
PH / English（DepEd MATATAG English Curriculum, Grades 2–10。English は Grade 2 から。Key Stage 1（G2–3）・2（G4–6）・3（G7–10））— country `ph`、subject `english`（name「English」、sort 3）、grade `grade-2`〜`grade-10`、Letter。米国式の綴り（color・meter）。
`python3 tools/ph_ela.py [grade [slug|番号 …]]`（`--dry` で書かずに漏れを調べる。seed は 690000 + 1000 × 学年 + sort、足りないときは +7）。US ELA の同じ学年の単元（Grade 9・10 は US Grades 9–10 の前半・後半）を作り、ca_ela.PH（米国 → カナダ）→ ca_ela._UNIT（メートル法）→ PH2（カナダ → フィリピン：Mayon Volcano、Pagsanjan Falls、Cagayan River、Emilio Aguinaldo、PHIVOLCS、Philippine Statistics Authority、National Heroes Day、Cebu City・Iloilo・Davao・Baguio、typhoon、peso）→ metre → meter → $ は ×50 の ₱（100 万以上は ₱2 million）。
standard_code は「Grade 4: Listening and Reading」（MATATAG の subdomain：KS1 は Grammar Awareness and Grammatical Structures／Phonics and Word Study／Vocabulary and Word Knowledge／Comprehending and Analyzing Texts／Creating and Composing Texts、KS2 は Language／Listening and Reading／Speaking and Writing、KS3 は Language／Literary Texts／Informational Texts／Academic Texts）、standard_url は MATATAG English CG の PDF。トピックは topic_defs_ela、US ELA を直したら ph_ela.py も実行する
PH / English は Grade 2〜10（117 単元）まで完了
ZA / English（CAPS English Home Language, Grades R–12）— country `za`、subject `english`（name「English」、sort 3）、grade `grade-r`・`grade-1`〜`grade-12`、A4。イギリス式の綴り、learners、rand。
`python3 tools/za_eng.py [grade [slug|番号 …]]`（`--dry` で漏れだけ調べる。seed は 710000 + 1000 × 学年（R は 0）+ sort、US の単元は足りないとき +7）。Grade R〜10 は同じ年齢の UK English（Grade N ← UK Year N+1、Grade R ← Year 1）を au_eng.PH → ZA2（Mafadi・Drakensberg・Orange River・Pretoria・Table Mountain・pangolin・meerkat・南アの名前）→ Year N を Grade に → WORDS（pupils・students → learners、university student はそのまま、two pounds → twenty rand、miles → kilometres）→ £ → R。Grade 11・12 は US ELA Grades 11–12 の前半・後半を ca_ela.ca → ZA3（Stats SA・Council for Geoscience・Premier・Pietermaritzburg など）→ -ise。
standard_code は「Grade 4: Language Structures and Conventions」（CAPS の 4 skills：Listening and Speaking／Reading and Viewing／Writing and Presenting／Language Structures and Conventions）、standard_text の末尾に Phase、standard_url は DBE の CAPS ページ、seo は「Grade 4 English: … Worksheets (CAPS)」。トピックは topic_defs_english_uk を共用。UK English・US ELA を直したら za_eng.py も実行する
ZA / English は Grade R〜12（119 単元）まで完了
NG / English（NERDC English Studies（Primary 1〜JSS 3）と Senior Secondary English Language（WAEC・NECO））— country `ng`、subject `english`（name「English」、sort 3）、grade `primary-1`〜`sss-3`、A4。イギリス式、primary は pupils・secondary は students、₦・kobo。
`python3 tools/ng_eng.py [grade [slug|番号 …]]`（`--dry`、seed は 720000 + 1000 × 段階（primary-1 = 1 … sss-3 = 12）+ sort）。za_eng.py と同じ作り：Primary N ← UK Year N、JSS N ← Year 6+N、SSS 1・2 ← Year 10・11（au_eng.PH → NG2（Chappal Waddi・River Niger・Abuja・Zuma Rock・pangolin・ナイジェリアの名前）→ Year N を学年名に → secondary は pupils → students）、SSS 3 ← US ELA Grades 11–12 の全部（ca_ela.ca → NG3（National Bureau of Statistics・NCDC・National Assembly・Lake Chad・州）→ -mile → -kilometre → -ise）。
standard_code は「Primary 4: Grammar」（Grammar／Vocabulary Development／Reading Comprehension and Literature／Writing (Composition)／Speech Work and Oral English）、seo の末尾は (NERDC)、SSS は (WAEC/NECO)。トピックは topic_defs_english_uk を共用
NG / English / Kindergarten（Nursery 2・KG、sort 0。seed は 720000 + sort）— ng_eng.py の kindergarten は US ELA Kindergarten の単元を ca_ela.ca → NG3 → k_fix（Mom → Mum、period → full stop、capitals-and-periods → capital-letters-and-full-stops）で作り、名前は ws_common.GIRLS・BOYS をナイジェリアの短い名前に替える。domain は RF → Phonics and Reading Readiness
NG / English は Kindergarten〜SSS 3（132 単元）まで完了
US-TX / ELAR（Texas Essential Knowledge and Skills for English Language Arts and Reading, 19 TAC Chapter 110, 2017）— country `us-tx`、subject `ela`（name「English Language Arts and Reading」、sort 4）、grade `kindergarten`・`grade-1`〜`grade-8`・`english-1`〜`english-4`（name「English I」…、sort 9〜12、unit.php で 14〜18 歳、core.php の gs() は English I〜IV をそのまま）、Letter。
`python3 tools/tx_ela.py [grade [slug|番号 …]]`（`--dry`、seed は 740000 + 1000 × 段階 + sort）。US ELA の同じ学年の単元（English I・II = Grades 9–10 の前半・後半、III・IV = Grades 11–12 の前半・後半）を新しい seed と Texas の名前（tx_common）で作り、Common Core の文を TEKS に。
standard_code は「TEKS §110.5: Composition」（§110.2〜110.7・110.22〜110.24・110.36〜110.39、strand は Developing and sustaining foundational language skills／Comprehension skills／Multiple genres／Author’s purpose and craft／Composition）、standard_url は TEA の ch110a・b・c.pdf、seo は「Grade 3 ELAR: … Worksheets (TEKS)」。トピックは topic_defs_ela。US ELA を直したら tx_ela.py も実行する
US-TX / ELAR は Kindergarten〜English IV（158 単元）まで完了
AU / English / Year 11–12（Australian Curriculum: Senior Secondary English、Year 11 = Units 1–2、Year 12 = Units 3–4）— `python3 tools/au_sr_eng.py [year-11|year-12 [slug|番号 …]]`（`--dry`、seed は 750000 + 1000 × 学年 + sort）。US ELA Grades 11–12 の前半・後半を ca_ela.ca → AU3（Geoscience Australia・ABS・National Archives of Australia・First World War・Parliament・Premier・cricket・cyclone・州と都市）→ pro-Canadian → pro-Australian、-mile → -kilometre → -ise。standard_code は「Senior Secondary English: Language／Literature／Literacy」、core.php の grade_standard() に au english year-11/12。US ELA を直したら au_sr_eng.py も実行する
AU / English は Foundation〜Year 12（119 単元）まで完了
CA-BC / English Language Arts / Grade 10–12（BC の ELA 10–12 courses と English Studies 12）— `python3 tools/cabc_ela_hs.py [grade-10|grade-11|grade-12 [slug|番号 …]]`（`--dry`、seed は 655000 + 1000 × 学年 + sort）。Grade 10 は UK Year 11 の単元を au_eng.au → BC1（Australian → Canadian、Sydney → Vancouver）→ ca_cs.FIX の -ize と criticize・analyze・practice、Grade 11・12 は US ELA Grades 11–12 の前半・後半を ca_ela.ca → BC2（Ontario → British Columbia）。standard_code は「Grade 11: Language features, structures, and conventions」、standard_url は curriculum.gov.bc.ca/curriculum/english-language-arts/N/courses
CA-BC / English Language Arts は Kindergarten〜Grade 12（136 単元）まで完了
PH / English / Grade 11（DepEd Strengthened Senior High School Curriculum の Grade 11 core subject Effective Communication。Grade 12 には core subject がない）— `python3 tools/ph_ela.py grade-11`（GRADES に US ELA Grades 11–12 の全部、seed は 690000 + 1000 × 11 + sort）。standard_code は「Grade 11: Effective Communication (Writing and Argument)」、standard_url は DepEd の EFFECTIVE-COMMUNICATION.pdf。ph() は -dollar → -peso、-mile → -kilometer、Yukon glaciers → Philippine coral reefs も直す
ela_g11a.py の hyphenation で「a ten ten-dollar bill」「a eight-year-old」になっていた不具合を直し、これを使う 8 つの hyphenation 単元（us・ca-on・ca-bc・za・ng・us-tx・au・ph）を作り直した
SG / English / JC 1–2（Singapore-Cambridge GCE A-Level H1 General Paper 8881）— `python3 tools/sg_gp.py [jc-1|jc-2 [slug|番号 …]]`（`--dry`、seed は 760000 + 1000 × JC + sort）。US ELA Grades 11–12 の前半・後半を ca_ela.ca → SG3（Department of Statistics Singapore・Ministry of Health・National Archives of Singapore・Parliament・minister・地名）→ -ise。standard_code は「H1 General Paper (8881): Paper 1: Essay／Paper 2: Comprehension／Use of English」、seo「JC 1 General Paper: … Worksheets (H1 GP 8881)」、core.php の grade_standard() に sg english jc-
SG / English は Primary 1〜JC 2（108 単元）まで完了
次: NZ などほかの英語圏の English

NO / Matematikk・Naturfag・Engelsk・Programmering（Norge, LK20）— country `no`（name「Norge」、lang `nb`、hreflang nb-no、standard「LK20」）、subject `matematikk`・`science`（name「Naturfag」）・`english`（name「Engelsk」）・`programmering`、grade `N-trinn`（1–10）・`vg1`〜`vg3`、A4。UI 文言は core.php の 'nb'（T・J・share）、home_text・mix_text・subj_text・app.php にも nb。topic_defs は no で空（トピックページなし）。
スウェーデンの単元（content/se）を Apertium（apt-get install apertium-swe-nor）で訳して作る：`python3 tools/nordic_port.py no [matematik|science|programmering]`（svensk årskurs N → (N+1). trinn、förskoleklass → 1. trinn、matematik 1c → Vg1（1T）、2c・3c → Vg2（R1）、4・5 → Vg3（R2）、biologi・fysik・kemi 1 → Vg2、2 → Vg3、programmering åk 7–9 → 8.–10. trinn（valgfag）、programmering 1 → Vg2）。設定は `tools/nordic_cfg_no.py`、訳の部品は `tools/nordic.py`（数・コード・{}・aria-label の数を Zq…q で守る。結果は /tmp/claude-0/ie_sb/nordic_swe-nob.json にためる）。
**Apertium は学校の言葉をよくまちがえる**（tal→snakk、area→innhold、hörn→nov、vikt→kastet、lika→så、vilket→som）ので、`tools/nordic_nob.py` の GLOSS（スウェーデン語 → ブークモール、大文字の形も自動）・PHRASE（訳す前に守る。callable 可：årskurs N → (N+1). trinn、nivå 3c → R1、スウェーデン語の数詞 → ノルウェー語の数詞）・POST（訳したあと）・WORDS（Apertium が知らない語）に足す。PHRASE を変えたら、その正規表現に合うキャッシュを消してから作り直す（全部消しても 4 分）。PHRASE は「守る文字列の長さ」の長い順に当てる。
選択肢が重なる問題（DUPS）があるとその教科は書かれない。残ったスウェーデン語（ä・ö の語）は /tmp/claude-0/left_no.json。
英語：`python3 tools/nordic_en.py no` が en_sv.py → en_nb.py、en_se_<grade>.py → en_no_<N>_trinn.py・en_no_vgN.py を訳し（英語の部分は wordfreq で守る、辞書のキー・slug は訳さない）、最後に `tools/en_nb_data.py`（手で書いたノルウェー語の語彙 NB、THEME、falske venner、phrasal verbs、T の直し TFIX・TSET、時計）で上書きする。`python3 tools/en_run.py no 7-trinn`（slug は訳した short_title から）。
catalog は `python3 tools/no_catalog.py`。en_sv・en_se_*・content/se を直したら nordic_en・nordic_port も実行する。公開した slug は `tools/nordic_slugs_no.json` で固定（DB の古い行は消せないので、訳を直しても slug は変えない。新しい単元だけ short_title から作る）

DK / Matematik・Naturfag・Engelsk・Programmering（Danmark：folkeskolens fagplaner（juni 2026、uvm.dk）と stx-læreplaner）— country `dk`（name「Danmark」、lang `da`、hreflang da-dk、standard「Fagplaner」）、subject `matematik`・`science`（Naturfag）・`english`（Engelsk）・`programmering`、grade `N-klasse`（0–9。0. klasse = børnehaveklassen）・`1g`〜`3g`（「1.g」）、A4。UI 文言は core.php の 'da'（T・J・share）、home_text・mix_text・subj_text・app.php にも da。topic_defs は dk で空。
ノルウェーの単元（content/no）を Apertium nob-dan で訳して作る（swe-dan より nob-dan のほうがずっと良い）：`python3 tools/nordic_port.py dk`（norsk N. trinn → (N−1). klasse、Vg1 → 1.g（Matematik B）、Vg2・Vg3 → 2.g・3.g（Matematik A）、naturfag の Vg2・Vg3 は Biologi・Fysik・Kemi B・A（domain が科目名、cfg の DOM_FN と CUR）、programmering 8.–10. trinn → 7.–9. klasse（teknologiforståelse valgfag）、Vg2 → 2.g（Informatik C））。設定は `tools/nordic_cfg_dk.py`、訳の直しは `tools/nordic_dan.py`（GLOSS・WORDS・POST：setning → sætning（Apertium は afsæt にする）、fylle → fylde（befolke にする）、Hvordan + 形容詞 → Hvor、命令形、数詞は da_words）。
**nordic.py の SEP は `<p>zzsep</p>`**（`<hr>` だと nob-dan が区切りをまたいで語を動かし、先頭の語が前の文に移る）。数式の語（x²、2ab）は _MATH で守る。
英語：`python3 tools/nordic_en.py dk` が en_nb.py → en_da.py、en_no_<N>_trinn.py → en_dk_<N−1>_klasse.py、en_no_vgN → en_dk_Ng を訳し、直した後の norsk T を訳して en_da_tda.py を作る。en_da_data.py（手で書いた dansk の語彙、falske venner、phrasal verbs、TSET（kvart i）、FIX）が上書きする。1 語だけの文字列は訳されないので nordic_en.SINGLE に足す。`python3 tools/en_run.py dk 7-klasse`
catalog は `python3 tools/dk_catalog.py`。slug は `tools/nordic_slugs_dk.json` で固定（nordic_port と en_dk_units が自動で足す）。ノルウェーの生成スクリプト・content/no を直したら、nordic_port dk・nordic_en dk・en_run dk も実行する

US / GED・ASVAB（大人向けの試験、1 単元 1000 問）と Citizenship Test・CompTIA（1 単元 100 問の普通の教科）— country `us`。
GED（subject `ged`、sort 8、grade math・reasoning-through-language-arts・science・social-studies）と ASVAB（`asvab`、sort 9、8 つの subtest）は `python3 tools/us_adult.py ged|asvab <area> [slug|n …] [--dry]`（seed は 2200000・2300000 + 1000 × area + sort）。
us_ap の pool（sandbox /tmp/claude-0/us_ap_sb で US の生成スクリプトを seed をずらして集める、cap= で同じ形の上限）を使う。単元は `tools/us_ged_units.py`・`us_asvab_units.py`、自前の問題は `tools/us_adult_own.py`（修正条項・最高裁判例・年表・文書・権限・データ）、`us_civics.py`（市民権テストの事実 FACTS と原則の場面）、`us_asvab_own.py`（AR の文章題、電子（オームの法則・色の帯）、自動車・工具、てこ・流体と本文 TEXT）。
Citizenship Test（`citizenship-test`、grade civics、7 単元）は `python3 tools/us_citizen.py`（seed 2400000 + sort、FACTS を先に、残りは pool）。
CompTIA（`comptia`、sort 11、grade a-plus-core-1・a-plus-core-2・network-plus・security-plus、18 単元）は `python3 tools/us_comptia.py [grade [slug|n]] [--dry]`（seed 2500000 + 1000 × grade + sort）。問題は `tools/us_comptia_own.py`（ポート・サブネット計算・アドレス・RAID・chmod・リスク計算・トラブルの症状と原因・攻撃）と `us_comptia_terms.py`（用語の表、両方向）と us_comptia.py の backup（復元に要るバックアップ）。足りないセットは単元の全部の問題関数で埋める
US / DMV Permit Test（州の運転免許の筆記試験（knowledge test）の練習。どの州の driver handbook にも共通の内容。1 単元 1000 問）— country `us`、subject `dmv`（name「DMV Permit Test」、sort 12）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・gs()（DMV Permit Test: Road Signs）・grade_standard・subject_standard、home_text・cards の LOOK（car）、build_cc の ADULT に dmv。
生成は `python3 tools/us_dmv.py road-signs [slug|番号] [--dry]`（seed は 9400000 + 10000 × grade + sort、uk_11p.Gen）。単元は `tools/us_dmv_d1.py`（標識・信号・路面表示）・`us_dmv_d2.py`（優先・右左折・速度と車間・追い越しと駐車）・`us_dmv_d3.py`（共有・飲酒と注意散漫・夜と天候と緊急・免許と保険と事故）の U(...)。
us_dmv.py の汎用の maker：Q&A の行（m_qa）、事実の文 "a stop sign has [eight|six|five|four] sides"（最初が正解）から穴うめ（m_cloze）・下線の誤り直し（m_fix）・正しい／誤りの文（m_true・m_false）・I/II/III（m_roman）・いくつ正しい（m_count）。単元ごとの自前の問題（場面・計算）は own。標識の絵は `tools/us_dmv_signs.py`（100×100 の SVG、board で A〜D）、標識の問題は `us_dmv_signs_q.py`。
長い正解の誤答は tools/distractors/us_dmv.json。Q&A・事実を足したら long_answers.py us/dmv で確かめて足す。州によって違う数（駐車の距離・BAC・学校区域の速度など）は「in most states」「in many states」と書く。catalog は `python3 tools/us_dmv_catalog.py`
UK / Driving Theory Test（Great Britain の車の theory test の練習。The Highway Code に沿った選択式。hazard perception はなし。1 単元 1000 問）— country `uk`、subject `theory-test`（name「Driving Theory Test」、sort 12）、grade `road-and-traffic-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に theory-test。
生成は `python3 tools/drv.py uk <grade> [slug|番号] [--dry]`（drv.py が米国以外の運転試験の共通エンジン：CONF[国]（country・subject・seed・bad（その国で使わない綴り・語）・seo・code・tail・grades）、U(...) と makers は us_dmv.makers_for の qa・tf を使い、自前の場面の問題は own。seed は 9500000 + 10000 × grade + sort。report が問題の型と「Read these…／How many…」の割合（combos、36% 以下を目安）を出す）。
単元は `tools/uk_drv_d1.py`（標識・路面表示・信号）・`uk_drv_d2.py`（交差点とラウンドアバウト（first exit は左、時計の位置で出口）・速度と停止距離（Highway Code の表）・motorway・追い越しと駐車）・`uk_drv_d3.py`（アルコール（England/Wales 80 mg・35 µg、Scotland 50・22）・危険の予測・車両・書類と事故（DR ABC、CPR 100–120 回）)。標識の絵は `tools/uk_drv_signs.py`（左側通行、信号の順は red, red and amber, green, amber）、標識の問題は `uk_drv_q.py`。町の名前は架空（Millbrook など）。
長い正解の誤答は tools/distractors/uk_theory.json。catalog は `python3 tools/uk_theory_catalog.py`。
CA / G1 Knowledge Test・ICBC Knowledge Test（Ontario の G1 筆記試験（Official MTO Driver’s Handbook）と B.C. の ICBC knowledge test（Learn to Drive Smart）の練習。1 単元 1000 問）— country `ca-on` の subject `g1-test`（name「G1 Knowledge Test」、sort 7）、`ca-bc` の `knowledge-test`（name「ICBC Knowledge Test」、sort 8）、grade は両方 `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。
生成は `python3 tools/drv.py ca-on|ca-bc <grade> [slug|番号] [--dry]`（drv.CONF の ca-on・ca-bc、seed は 9600000・9700000 + 10000 × grade + sort。CA_WORDS で米国・英国の綴りと語を止める：colour・metre・kilometre・licence（名詞）・tire・curb・railway）。
単元は `tools/ca_drv_d1.py`（標識・信号・路面表示）・`ca_drv_d2.py`（優先・速度と車間・追い越しと高速とスクールバス・右左折と駐車）・`ca_drv_d3.py`（段階免許と点数・飲酒と注意散漫・冬と夜・共有と緊急）の units(cc)（州で文と答えが違う：rows(cc, ("both", …), ("on", …), ("bc", …))）。州の数値は `tools/ca_drv_p.py` の P（消火栓 3 m／5 m、ヘッドライトの時間、flashing green、自転車との間隔、段階免許）。標識の絵は `tools/ca_drv_signs.py`（71 枚、prov で州だけの標識）、絵と場面の問題は `ca_drv_q.py`。
長い正解の誤答は tools/distractors/ca_drv.json。catalog は `python3 tools/ca_drv_catalog.py`。州の規則が変わったら ca_drv_p.py と d3 の LIC・IMP の文を直す
AU / Driver Knowledge Test（NSW の DKT（learner licence）の練習。NSW Road User Handbook と Australian Road Rules。州で違う細かい点は「in NSW」と書く。1 単元 1000 問）— country `au`、subject `dkt`（name「Driver Knowledge Test」、sort 10）、grade `road-signs`・`road-rules`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に dkt。
生成は `python3 tools/drv.py au <grade> [slug|番号] [--dry]`（drv.CONF["au"]、seed は 9800000 + 10000 × grade + sort。AU_WORDS で米国・カナダの語（color・meter・license・curb・tire・yield・sidewalk・province など）を止める）。
単元は `tools/au_drv_d1.py`（標識・信号・路面表示、school zone の時刻）・`au_drv_d2.py`（優先とラウンドアバウト・速度と車間・追い越しと共有・駐車）・`au_drv_d3.py`（L/P1/P2 と点数・log book・アルコールと疲労とスマホ・危険と天候・シートベルトと子ども・事故）。標識の絵は `tools/au_drv_signs.py`（77 枚、カンガルー・ウォンバットなど）、絵と場面の問題は `au_drv_q.py`（左折は赤で不可（標識があるときだけ）、信号が消えていたら右優先）。
長い正解の誤答は tools/distractors/au_dkt.json。catalog は `python3 tools/au_dkt_catalog.py`
IN / LL Test（India の learner’s licence の筆記試験の練習。Motor Vehicles Act, 1988（2019 改正）の First Schedule の標識と Motor Vehicles (Driving) Regulations, 2017。州で違う速度・罰金は「in most states」と書く。1 単元 1000 問）— country `in`、subject `ll-test`（name「LL Test」、sort 9）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に ll-test。
生成は `python3 tools/drv.py in <grade> [slug|番号] [--dry]`（drv.CONF["in"]、seed は 9900000 + 10000 × grade + sort。IN_WORDS で米国式の綴りと語（color・meter・license・curb・tire・yield・sidewalk・mph・mile）と豪州の語を止める。drv.make が in のとき a auto-rickshaw → an を直す）。
単元は `tools/in_drv_d1.py`（mandatory・cautionary・informatory 標識と番号札・マイルストーン、信号・路面表示・手信号）・`in_drv_d2.py`（左側通行と追い越し、交差点と優先（下り坂は上りに譲る、無人踏切は止まって確かめる Section 131）、速度と車間、駐車・クラクション・ライト）・`in_drv_d3.py`（LL は 6 か月有効・30 日後に試験、16 歳で 50 cc 以下のギアなし、2019 年の罰金、血中 30 mg/100 ml（Section 185）、二輪のヘルメットと 4 歳未満の子ども（40 km/h）、事故の報告は 24 時間以内、112・108・101・100・1033）。標識の絵は `tools/in_drv_signs.py`（mand・comp・caut・info の 4 グループ、番号札 PLATES、マイルストーン STONES、中央線 CENTRE）、絵と場面の問題は `in_drv_q.py`（FREE LEFT だけが赤で左折可、黄色の点滅は注意して進む、赤の点滅は止まってから進む）。
長い正解の誤答は tools/distractors/in_ll.json。catalog は `python3 tools/in_ll_catalog.py`
PH / LTO Exam（フィリピンの LTO の筆記試験の練習。RA 4136（Land Transportation and Traffic Code）、DPWH の標識、RA 8750・10054・10586・10913・10666・11229・10930。1 単元 1000 問）— country `ph`、subject `lto-exam`（name「LTO Exam」、sort 5）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に lto-exam。
生成は `python3 tools/drv.py ph <grade> [slug|番号] [--dry]`（drv.CONF["ph"]、seed は 9950000 + 10000 × grade + sort。PH_WORDS で英国式の綴り（colour・centre・metre・tyre・licence）と mile・mph・DMV などを止める。米国式の綴り・メートル法・₱）。
単元は `tools/ph_drv_d1.py`（regulatory・warning・guide 標識とナンバープレート（白黒＝自家用、黄黒＝営業用、白赤＝政府）・信号と路面表示と手信号（Sec 44））・`ph_drv_d2.py`（右優先（Sec 42）・速度（Sec 35 と高速道路 100/60）と車間・追い越しと車線と高速道路・右左折と駐車（消火栓 4 m、交差点 6 m））・`ph_drv_d3.py`（student permit 16 歳と TDC 15 時間、non-pro 17 歳と PDC 8 時間、5/10 年、OR/CR と CTPL、罰金、BAC 0.05 %／0.00 %、distracted driving、シートベルト・ヘルメット・子ども（12 歳以下・150 cm）、EWD 4 m、911）。PLACES・you() で場面を変える。標識の絵は `tools/ph_drv_signs.py`（58 枚）、絵と場面の問題は `ph_drv_q.py`（赤の右折は止まってから可、標識・赤矢印で禁止）。
長い正解の誤答は tools/distractors/ph_lto.json。catalog は `python3 tools/ph_lto_catalog.py`
NZ / Road Code Test（New Zealand の car learner licence theory test（35 問中 32 問で合格）の練習。公式の New Zealand Road Code。2027-01-25 からの graduated licence の変更（under 25 は learner・restricted とも 12 か月、25 以上は 6 か月、restricted の demerit で 6 か月延長、full licence test なし）を入れた。1 単元 1000 問）— country `nz`、subject `road-code-test`（name「Road Code Test」、sort 5）、grade `road-signs`・`road-rules`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に road-code-test。
生成は `python3 tools/drv.py nz <grade> [slug|番号] [--dry]`（drv.CONF["nz"]、seed は 9960000 + 10000 × grade + sort。NZ_WORDS で米国式の綴り・mph・豪州の語・000・lorry・roadwork を止める）。
単元は `tools/nz_drv_d1.py`（regulatory・warning（kiwi、one-lane bridge、flooding）・road works（orange、STOP/GO paddle）と guide（red state highway shield）・信号と路面表示（黄色の no-passing line、flush median は 50 m まで、bus・T2 lane は 50 m））・`nz_drv_d2.py`（give way rules（turning gives way to not turning、right-turner gives way to oncoming left-turner、uncontrolled は右優先）・速度と 2/4 秒・追い越しと共有・駐車（交差点・横断歩道 6 m、消火栓 50 cm、P5〜P180、CLEARWAY））・`nz_drv_d3.py`（learner 16 歳と supervisor（full licence 2 年）、restricted 5 am〜10 pm、demerit（100 点で 3 か月停止、速度超過 10/20/35 点）、アルコール（20 歳以上 250 mcg/L・50 mg/100 mL、20 歳未満 zero）、hand-held phone 20 点、headlights は日没 30 分後〜日の出 30 分前、high beam は 200 m で dip、child restraint は 7 歳まで（8 歳まで available なら）、15 歳未満は driver の責任、111、injury crash は 24 時間以内に報告、tread 1.5 mm、WoF）。標識の絵は `tools/nz_drv_signs.py`、絵と場面の問題は `nz_drv_q.py`。
長い正解の誤答は tools/distractors/nz_road_code.json。catalog は `python3 tools/nz_road_code_catalog.py`
IE / Driver Theory Test（Ireland の car（BW）Driver Theory Test（40 問中 35 問、45 分）の練習。RSA の Rules of the Road、2025-02-07 からの速度（motorway 120、national 100、regional 80、rural local 60。urban の既定は書かない）、2026-11-01 からの learner permit の変更（3・4 枚目は 2 年以内の driving test、7 年まで）を入れた。1 単元 1000 問）— country `ie`、subject `driver-theory-test`（name「Driver Theory Test」、sort 5）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に driver-theory-test。
生成は `python3 tools/drv.py ie <grade> [slug|番号] [--dry]`（drv.CONF["ie"]、seed は 9970000 + 10000 × grade + sort。IE_WORDS で米国・NZ・豪州の語（color・license・give way・P-plates・lorry・911 など）を止める：誤答にも書けないので「GIVE WAY」「P-plates」は使わない）。
単元は `tools/ie_drv_d1.py`（regulatory（青い円の mandatory、rural speed limit sign、bus lane の時間）・warning（黄色の菱形、low bridge、deer）・roadworks と information（M 青・N 緑・R/L 白・茶色）・信号と路面表示（red+amber なし、green filter arrow、pelican の flashing amber、yellow box、single yellow line））・`ie_drv_d2.py`（右優先・terminating road・offside to offside・ラウンドアバウトの車線と合図、速度と 2/4 秒、自転車との間隔 1 m／1.5 m・motorway・hard shoulder、駐車（交差点 5 m、横断歩道・信号の手前 15 m・後 5 m））・`ie_drv_d3.py`（learner permit・accompanying driver（2 年超）・EDT 12・six-month rule・N-plates 2 年・7/12 点・NCT、50/20 mg・standard drink 10 g・stop-sip-sleep・phone、dipped/full beam・fog lights・ice は 10 倍・農村の歩行者、seatbelt（17 歳未満は driver の責任）・150 cm／36 kg の child restraint・112/999・Gardaí・1.6 mm）。標識の絵は `tools/ie_drv_signs.py`（YIELD / GÉILL SLÍ）、絵と場面の問題は `ie_drv_q.py`。
長い正解の誤答は tools/distractors/ie_theory.json。catalog は `python3 tools/ie_theory_catalog.py`
ZA / Learner’s Licence Test（South Africa の K53 learner’s licence test（Code B の light motor vehicle、よく Code 8 と呼ばれる）の練習。National Road Traffic Act, 1996 と Regulations、SADC Road Traffic Signs Manual。1 単元 1000 問）— country `za`、subject `learners-licence-test`（name「Learner’s Licence Test」、sort 5）、grade `road-signs`・`rules-of-the-road`・`vehicle-controls-and-safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に learners-licence-test。
生成は `python3 tools/drv.py za <grade> [slug|番号] [--dry]`（drv.CONF["za"]、seed は 9980000 + 10000 × grade + sort。ZA_WORDS で米国式の綴りと語・give way・motorway・911/999 などを止める（112 は南アでも使うので可）。英国式の綴り、robot（信号）・hooter・bakkie・freeway・kerb・sidewalk）。
単元は `tools/za_drv_d1.py`（regulatory（control・command・prohibition・reservation、4-way stop の順番）・warning・temporary（黄色）と guidance（N/R/M、青・緑・白・茶）・robots と路面表示（赤の線＝停車禁止、黄の線＝駐車禁止、横断歩道 9 m））・`za_drv_d2.py`（右優先と traffic circle・60/100/120 と 2 秒・追い越しと freeway・駐車（交差点 5 m、消火栓 1.5 m、トンネル・橋 6 m、牽引 3.5 m、三角板 45 m））・`za_drv_d3.py`（vehicle controls（足・操作の順・燃料）、learner’s licence 17 歳・Code B 18 歳・24 か月・カードは 5 年・disc は毎年・タイヤの傷 25 mm、アルコール 0.05 g／0.24 mg（プロは 0.02／0.10）、10111・10177・112、視界 150 m でヘッドライト）。ctx(f, GEN) で場面を足して問題文を増やす。標識の絵は `tools/za_drv_signs.py`、絵と場面の問題は `za_drv_q.py`。
長い正解の誤答は tools/distractors/za_k53.json（同じ答えの ie・nz・au・in の単元にも当たる）。catalog は `python3 tools/za_k53_catalog.py`
SG / BTT（Singapore の Basic Theory Test（Class 3・3A の車の免許、50 問中 45 問で合格）の練習。The Highway Code と Traffic Police の BTT handbook。2027-01-01 からの DIPS の変更（probation は 12 点で取り消し、ほかは 24 か月で 18 点で停止）を入れた。1 単元 1000 問）— country `sg`、subject `btt`（name「BTT (Basic Theory Test)」、sort 7）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に btt。
生成は `python3 tools/drv.py sg <grade> [slug|番号] [--dry]`（drv.CONF["sg"]、seed は 9990000 + 10000 × grade + sort。SG_WORDS で米国式の綴り・yield・freeway・motorway・robot・Garda などを止める。parking lot（駐車枠）・lorry・footpath はシンガポールの語なので可）。
単元は `tools/sg_drv_d1.py`（regulatory（速度は km/h、一般道 50、speeding の点 6/8/12/18/24）・warning（場面の hazard）・information（緑＝expressway、青＝ほかの道、ERP、school zone・silver zone 40、normal bus lane 7.30–9.30 am・5–8 pm 平日、full-day bus lane 7.30 am–11 pm 月〜土）・信号と路面表示（green→amber→red、黄線 7 am–7 pm（日祝は除く）、二重黄線、yellow zigzag、yellow box））・`sg_drv_d2.py`（右優先・U-turn は標識のある所だけ・right-turn arrow・Left Turn On Red・Mandatory Give-Way to Buses、2 秒ルールと停止距離、keep left・road hogging・expressway と EMAS・tunnel、駐車（消火栓 3 m・交差点 6 m・バス停 9 m））・`sg_drv_d3.py`（BTT→PDL→FTT→practical→probation 1 年の P plate、点数、35 µg/80 mg、phone 12 点、seat belt と 1.35 m の child restraint、headlights 7 pm–7 am、995・999）。
標識の絵は `tools/sg_drv_signs.py`（uk_drv_signs の絵を使い、km/h の速度・ERP・school zone・silver zone・bus lane・expressway（緑）を足した）、絵と信号の問題は `sg_drv_q.py`。時刻の場面は GENT（night のない文脈）、licence の問題は GENL を ctx に使う。長い正解の誤答は tools/distractors/sg_btt.json。catalog は `python3 tools/sg_btt_catalog.py`
DE / Führerschein（Germany のテオリー試験 Klasse B の練習。StVO・FeV と Bußgeldkatalog に沿った自前の問題（amtliche Prüfungsfragen ではない）。1 単元 1000 問）— country `de`、subject `fuehrerschein`（name「Führerschein」、sort 6）、grade `verkehrszeichen`・`verkehrsregeln`・`sicheres-fahren`（各 4 単元）。is_exam_subject・gs()（Führerschein: Verkehrszeichen）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py de <grade> [slug|番号] [--dry]`（drv.CONF["de"] に lang "de"、seed は 9930000 + 10000 × grade + sort。DE_WORDS で英語と ss のスイス式綴りを止める）。drv.py と us_dmv.py の TF の文型（穴うめ・下線・正誤・I/II/III・いくつ）は us_dmv.TPL の "de" でドイツ語に、本文の見出しは drv.HEAD。
単元は `tools/de_drv_d1.py`（Gefahrzeichen・Vorschriftzeichen（Bußgeld・Punkte・Fahrverbot の表）・Richt- und Zusatzzeichen・Ampeln, Polizei und Markierungen）・`de_drv_d2.py`（Vorfahrt und Bahnübergang・Anhalteweg の Faustformeln・Überholen（Rettungsgasse、Reißverschluss、1,5/2 m）・Halten und Parken）・`de_drv_d3.py`（Probezeit・Punkte（Stufen 1–3/4–5/6–7/8）・Klasse B/B96/BE、Alkohol（Widmark、0,5 ‰、Wiederholung 500/1000/1500 €）・Handy、Kindersitz（12 Jahre/150 cm）・Ladung（1,5 m/3 m、Fahne ab 1 m）・Fahrradstraße、Licht・Reifen・Warndreieck・Unfall）。標識の絵は `tools/de_drv_signs.py`、絵の問題は `de_drv_q.py`。
長い正解の誤答は tools/distractors/de_fuehrerschein.json。catalog は `python3 tools/de_fuehrerschein_catalog.py`。Bußgeldkatalog が変わったら d1 の INNER/OUTER と d3 の OFF・REPEAT・PHONE を直す
FR / Code de la route（France の ETG（épreuve théorique générale）permis B の練習。Code de la route と arrêté sur la signalisation routière に沿った自前の問題（questions officielles ではない）。1 単元 1000 問）— country `fr`、subject `code-de-la-route`（name「Code de la route」、sort 7）、grade `signalisation`・`regles-de-circulation`・`conducteur-et-securite`（各 4 単元）。is_exam_subject・gs()（Code de la route : Signalisation）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py fr <grade> [slug|番号] [--dry]`（drv.CONF["fr"] に lang "fr"、seed は 9940000 + 10000 × grade + sort。FR_WORDS で英語・ドイツ語を止める。fr は make が fp()（: ; ? ! の前に NBSP）と「1 points」→「1 point」などの単数化をかけ、まっすぐなアポストロフィを止める）。us_dmv.TPL と drv.HEAD に "fr"。
単元は `tools/fr_drv_d1.py`（danger・prescription et priorité・indication et direction・feux, agents et marquages。速度超過の amende と points は fine()）・`fr_drv_d2.py`（priorités et passages à niveau・vitesses et distance d’arrêt（DR = dizaines × 3、DF = dizaines²）・dépassement et autoroute（1 m／1,5 m）・arrêt et stationnement）・`fr_drv_d3.py`（permis probatoire 6 points（+2/an、AAC +3/an）・alcool 0,5／0,2 g/L（0,25 g/L par verre, −0,15 g/L par heure）・téléphone・enfants et usagers vulnérables・feux, pluie, triangle 30 m, 15/17/18/112/114）。標識の絵は `tools/fr_drv_signs.py`、絵の問題は `fr_drv_q.py`。
長い正解の誤答は tools/distractors/fr_code_de_la_route.json。catalog は `python3 tools/fr_code_de_la_route_catalog.py`
IT / Quiz patente（Italia の esame di teoria della patente B の練習。Codice della strada（D.Lgs. 285/1992、legge 177/2024 の改正を含む）と Regolamento に沿った自前の問題（quiz ministeriali ではない。実際の試験は 30 問の vero/falso）。1 単元 1000 問）— country `it`、subject `quiz-patente`（name「Quiz patente」、sort 7）、grade `segnaletica`・`norme-di-comportamento`・`conducente-e-sicurezza`（各 4 単元）。is_exam_subject・gs()（Quiz patente B: Segnaletica）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py it <grade> [slug|番号] [--dry]`（drv.CONF["it"]、lang "it"、seed は 9920000 + 10000 × grade + sort。IT_WORDS で英語・ドイツ語・フランス語を止める。itfix が「su i → sui」などと「1 punti → 1 punto」を直し、まっすぐなアポストロフィを止める）。us_dmv.TPL と drv.HEAD に "it"。
単元は `tools/it_drv_d1.py`（pericolo・precedenza/divieto/obbligo・indicazione e limiti（50/90/110/130、pioggia 90/110、neopatentati 90/100）・semafori, agenti e segnaletica orizzontale（strisce blu/bianche/gialle/rosa））・`it_drv_d2.py`（precedenza e passaggi a livello・velocità e distanze・sorpasso（ciclisti 1,5 m）e autostrada・fermata e sosta（5 m dall’incrocio、disco orario））・`it_drv_d3.py`（patente a punti 20/30、bonus 2 ogni 2 anni、neopatentati 3 anni e punti doppi、max 15 punti insieme、validità 10/5/3/2 anni；alcol 0,5 g/l e tasso zero、543–2.170 € e 10 punti；telefono 250–1.000 € e 5 punti；seggiolino 1,50 m、antiabbandono sotto 4 anni、monopattini 14 anni e casco；anabbaglianti fuori dai centri abitati、retronebbia sotto 50 m、triangolo 50 m/100 m、112、gomme 1,6 mm、revisione 4 + 2 anni）。標識の絵は `tools/it_drv_signs.py`、絵の問題は `it_drv_q.py`。
長い正解の誤答は tools/distractors/it_quiz_patente.json。catalog は `python3 tools/it_quiz_patente_catalog.py`
ES / Test DGT（España の examen teórico del permiso B の練習。Reglamento General de Circulación・Catálogo oficial de señales・Ley sobre Tráfico（Ley 18/2021 の改正を含む）に沿った自前の問題（test oficiales ではない。実際の試験は 30 問・3 択）。1 単元 1000 問）— country `es`、subject `test-dgt`（name「Test DGT」、sort 7）、grade `senales`・`normas-de-circulacion`・`conductor-y-seguridad`（各 4 単元）。is_exam_subject・gs()（Test DGT permiso B: Señales）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py es <grade> [slug|番号] [--dry]`（drv.CONF["es"]、lang "es"、seed は 9910000 + 10000 × grade + sort。ES_WORDS で英独仏伊語と中南米の語（carné・aparcar・celular・manejar）を止める。esfix が「a el → al」「de el → del」と「1 puntos → 1 punto」を直す）。us_dmv.TPL と drv.HEAD に "es"。
単元は `tools/es_drv_d1.py`（peligro・prioridad y prohibición（速度超過の表 100〜600 € と 0〜6 puntos、delito は +60/+80）・obligación e indicación（120/90/50、青＝autopista・autovía、黄＝provisional）・semáforos, agentes y marcas viales（prevalencia の順））・`es_drv_d2.py`（prioridad（上り坂優先、踏切）・velocidad y distancias・adelantamiento（ciclistas 1,5 m）・autopistas y autovías（baliza V-16）・parada y estacionamiento（zona azul））・`es_drv_d3.py`（permiso por puntos 8/12/15、curso de recuperación、vigencia 10/5 años；alcohol 0,5 g/l・0,25 mg/l、noveles y profesionales 0,3/0,15、500 €・1.000 €；móvil 6 puntos；sillita 135 cm；V-16 desde 2026、112、neumáticos 1,6 mm、ITV）。標識の絵は `tools/es_drv_signs.py`、絵の問題は `es_drv_q.py`。
長い正解の誤答は tools/distractors/es_test_dgt.json。catalog は `python3 tools/es_test_dgt_catalog.py`
BR / Simulado Detran（Brasil の prova teórica do Detran（categoria B）の練習。Código de Trânsito Brasileiro（Lei 14.071/2020 の改正を含む）、CONTRAN の resoluções、Manual Brasileiro de Sinalização de Trânsito に沿った自前の問題（questões oficiais ではない。実際の試験は 30 問中 21 問で合格）。1 単元 1000 問）— country `br`、subject `simulado-detran`（name「Simulado Detran」、sort 7）、grade `sinalizacao`・`legislacao-de-transito`・`direcao-defensiva-e-cidadania`（各 4 単元）。is_exam_subject・gs()（Simulado Detran: Sinalização）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py br <grade> [slug|番号] [--dry]`（drv.CONF["br"]、lang "pt"、seed は 10100000 + 10000 × grade + sort。BR_WORDS で英語・スペイン語・ポルトガルのポルトガル語（telemóvel・passadeira・rotunda・peão）を止める。ptfix が「de o → do」「1 pontos → 1 ponto」を直す）。us_dmv.TPL と drv.HEAD に "pt"。
単元は `tools/br_drv_d1.py`（regulamentação（白丸・赤縁、タルジャで禁止）・advertência（黄色の菱形）・indicação とcores・semáforos と agente の gestos・silvos（1 短 siga／2 短 pare／1 長 diminua）と marcas（amarelas は反対方向）、速度超過は art. 218 の 20%・50%）・`br_drv_d2.py`（art. 29 のpreferência（rotatória・rodovia・direita）とplaca、ambulância、pedestre、conversões、art. 61 の 80/60/40/30・110/100/90・60 と mínima = metade、2 秒、ultrapassagem（art. 32 の禁止場所、ciclista 1,5 m、acostamento）、art. 181 の estacionamento）・`br_drv_d3.py`（PPD 1 年、categorias、CNH 10/5/3 年、pontos 3/4/5/7、multas 88,38/130,16/195,23/293,47、suspensão 20/30/40 pontos、Lei Seca（qualquer quantidade、×10、0,3 mg/L で crime）、celular、cadeirinha（Res. 819/2021）、condições adversas、primeiros socorros（192/193/190/191、passos = km/h）、meio ambiente・buzina 22h〜6h、etanol 70%）。標識は `tools/br_drv_signs.py`（UK・US の絵を使う）、絵の問題は `br_drv_q.py`。
長い正解の誤答は tools/distractors/br_simulado_detran.json。catalog は `python3 tools/br_simulado_detran_catalog.py`。CTB の金額・点数が変わったら br_drv_d1.NAT と d3 の文を直す
PL / Testy na prawo jazdy（Polska の egzamin teoretyczny kategorii B の練習。Prawo o ruchu drogowym・rozporządzenie w sprawie znaków i sygnałów drogowych・taryfikator mandatów（2026）に沿った自前の問題（oficjalna baza pytań ではない。実際の試験は 32 問・74 点中 68 点で合格）。1 単元 1000 問）— country `pl`、subject `prawo-jazdy`（name「Prawo jazdy」、sort 7）、grade `znaki-i-sygnaly`・`przepisy-ruchu-drogowego`・`kierowca-i-bezpieczenstwo`（各 4 単元）。is_exam_subject・gs()（Prawo jazdy: Znaki i sygnały drogowe）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py pl <grade> [slug|番号] [--dry]`（drv.CONF["pl"]、lang "pl"、seed は 10200000 + 10000 × grade + sort。PL_WORDS で英独仏伊西語を止める）。us_dmv.TPL と drv.HEAD に "pl"（正誤の文の topic は前置格「o prędkości」）。
単元は `tools/pl_drv_d1.py`（ostrzegawcze（黄色の地、słupki 3/3・2/3・1/3）・zakazu i nakazu（B-35 postój／B-36 zatrzymanie、C-12 と A-7、taryfikator の速度超過）・informacyjne i tabliczki（D-42/43、strefa zamieszkania 20、tabliczki の時間）・sygnały świetlne, policjant i linie（P-1〜P-4、zielona strzałka、żółte migające、黄色の臨時の線））・`pl_drv_d2.py`（右手の原則と skrzyżowania・速度（50/90/100/120/140、nowy kierowca 50/80/100）と odstęp（autostrada は速度の半分の m）・wyprzedzanie（rowerzysta 1 m）・korytarz życia・suwak・zatrzymanie（10 m／15 m、trójkąt 30–50 m／100 m））・`pl_drv_d3.py`（okres próbny 2 年・zielony liść 8 か月・punkty 24/20・1 年で消える、alkohol 0,2/0,5 ‰（0,1/0,25 mg）、telefon 500 zł・12 pkt、fotelik 150 cm、112/999/998/997、RKO 30:2、przeciwmgłowe tylne < 50 m、bieżnik 1,6 mm、holowanie 4–6 m・30/60 km/h）。VEH は男性名詞の車だけ（który の一致）。標識の絵は `tools/pl_drv_signs.py`（uk・de の絵を使い、警告標識は黄色）、絵の問題は `pl_drv_q.py`。
長い正解の誤答は tools/distractors/pl_prawo_jazdy.json。catalog は `python3 tools/pl_prawo_jazdy_catalog.py`。taryfikator が変わったら pl_drv_d1.SPEED と d3 の文を直す
NL / Theorie-examen auto（Nederland の CBR theorie-examen auto（rijbewijs B）の練習。RVV 1990・BABW に沿った自前の問題（officiële CBR-vragen ではない。実際は 65 問：gevaarherkenning 25・verkeerskennis 12・verkeersinzicht 28）。1 単元 1000 問）— country `nl`、subject `theorie-examen`（name「Theorie-examen auto」、sort 8）、grade `verkeersborden`・`verkeersregels`・`bestuurder-en-veiligheid`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py nl <grade> [slug|nummer] [--dry]`（drv.CONF["nl"]、lang "nl"、seed は 10300000 + 10000 × grade + sort。NL_WORDS で英語・他言語とベルギーの語（gsm・kasticket）を止める）。us_dmv.TPL と drv.HEAD に "nl"。
単元は `tools/nl_drv_d1.py`（waarschuwingsborden・verbods- en gebodsborden（3 km/h meetcorrectie、50 km/h 超で rijbewijs ingevorderd）・voorrangsborden en zones（30/60、autosnelweg 100 km/h 6–19 uur）・verkeerslichten, verkeersregelaar, strepen en matrixborden）・`nl_drv_d2.py`（voorrang（rechts gaat voor、erf、tram）・snelheid en afstand（stopafstand = reactie + (v/10)²/2）・inhalen en invoegen（rits）・stilstaan en parkeren（blauwe zone の parkeerschijf は次の半時・正時））・`nl_drv_d3.py`（2toDrive（coach 27 歳以上・5 年）・beginnersperiode 5 年・theorie 18 か月・APK 4/2/1 年、alcohol 0,5/0,2 ‰・220/88 µg/l、telefoon、vermoeidheid、gevaarherkenning（Remmen／Gas loslaten／Niets）、mistachterlicht < 50 m、profiel 1,6 mm、gevarendriehoek 30 m）。標識の絵は `tools/nl_drv_signs.py`、絵の問題は `nl_drv_q.py`。
長い正解の誤答は tools/distractors/nl_theorie.json。catalog は `python3 tools/nl_theorie_examen_catalog.py`
SE / Körkortsteori（Sverige の kunskapsprov för körkort B の練習。trafikförordningen (1998:1276)・vägmärkesförordningen (2007:90) に沿った自前の問題（Trafikverket の provfrågor ではない。実際は 70 問中 65 問が採点、52 問で合格）。1 単元 1000 問）— country `se`、subject `korkortsteori`（name「Körkortsteori」、sort 8）、grade `vagmarken-och-signaler`・`trafikregler`・`foraren-och-sakerhet`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py se <grade> [slug|nummer] [--dry]`（drv.CONF["se"]、lang "sv"、seed は 10400000 + 10000 × grade + sort。SE_WORDS で他言語を止める）。us_dmv.TPL と drv.HEAD に "sv"。
単元は `tools/se_drv_d1.py`（varningsmärken（黄色の三角）・förbuds- och påbudsmärken（黄色の地に赤い輪）・väjningsplikt, huvudled och områden・trafiksignaler（rött och gult は青になる前）・polisen・vägmarkeringar（spärrlinje、gul kantlinje））・`se_drv_d2.py`（högerregeln・cirkulationsplats・50/70/120 km/h と 3 秒・omkörning och motorväg・stanna och parkera（10 m、24 時間、tilläggstavlan の時刻の色））・`se_drv_d3.py`（handledare 24 歳・5/10 年、övningskörning 16 歳、prövotid 2 年、0,2 ‰／1,0 ‰、mobil 1 500 kr、vinterdäck 1 dec–31 mars・3 mm、dubbdäck、besiktning 36/24/14 か月、barn 135/140 cm、L-ABC と 30:2、112）。標識の絵は `tools/se_drv_signs.py`、絵の問題は `se_drv_q.py`。
長い正解の誤答は tools/distractors/se_korkort.json。catalog は `python3 tools/se_korkortsteori_catalog.py`
KR / 운전면허 학과시험（대한민국의 운전면허 학과시험（필기）제1종·제2종 보통의 연습. 도로교통법・시행령・시행규칙과 안전표지에 沿った自前の問題（도로교통공단의 문제은행ではない。実際は 40 問、1種 70 点・2種 60 点で合格）。1 単元 1000 問）— country `kr`、subject `driving-test`（name「운전면허 학과시험」、sort 9）、grade `road-signs`（안전표지와 신호）・`traffic-laws`（교통법규）・`safe-driving`（안전운전과 운전자）（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py kr <grade> [slug|番号] [--dry]`（drv.CONF["kr"]、lang "ko"、seed は 10500000 + 10000 × grade + sort。KO_WORDS で英語・他言語・かな・漢字を止める。make は ko のとき kofix（kr_sci.fix_josa → kr_common.tidy）を問題・選択肢・解説・本文にかける）。us_dmv.TPL と drv.HEAD に "ko"。
**TF の文の「[正解|誤答…]」の直後に助詞を書くときは、全部の選択肢の받침がそろっているか確かめる**（そろわないときは助詞を各選択肢の中に入れる）。
単元は `tools/kr_drv_d1.py`（주의표지・규제표지・지시표지・신호와 노면표시。速度超過の範칙금と벌점、ctx・pick3・won・GEN・WX）・`kr_drv_d2.py`（속도와 안전거리（20%/50% 감속、정지거리）・교차로와 양보・앞지르기와 고속도로（갓길、고장 때 안전삼각대・500m 섬광신호）・정차와 주차（5m/10m））・`kr_drv_d3.py`（면허 종류와 연습면허 1 年・초보운전자 2 年・벌점 40 点 정지・121/201/271 点 취소・갱신 10/5/3 年、혈중알코올농도 0.03%/0.08%・측정 거부・휴대전화 6 万원 15 点、수막현상・베이퍼 록・페이드・스탠딩 웨이브・타이어 1.6mm・정기검사 4 年＋2 年、전 좌석 안전띠・6 세 미만 카시트・어린이통학버스・사고 조치・CPR 30:2 と 100〜120 회 5cm・12 대 중과실）。標識の絵は `tools/kr_drv_signs.py`（62 枚、横型 4 灯の信号 LIGHTS、黄色の中央線 CENTRE）、絵の問題は `kr_drv_q.py`。
長い正解の誤答は tools/distractors/kr_driving.json。catalog は `python3 tools/kr_driving_test_catalog.py`。法令・범칙금が変わったら d1 の SPEED_FINE と d3 の文を直す
ID / Ujian Teori SIM（Indonesia の ujian teori SIM A の練習。UU No. 22 Tahun 2009（LLAJ）・PM 13/2014（rambu）・PM 111/2015（batas kecepatan）に沿った自前の問題（Korlantas Polri の公式問題ではない）。1 単元 1000 問）— country `id`、subject `ujian-sim`（name「Ujian Teori SIM」、sort 7）、grade `rambu-dan-marka`・`aturan-berlalu-lintas`・`keselamatan-dan-pengemudi`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py id <grade> [slug|番号] [--dry]`（drv.CONF["id"]、lang "id"、seed は 10600000 + 10000 × grade + sort。ID_WORDS で英語・マレー語などを止める）。us_dmv.TPL と drv.HEAD に "id"、body() は id_common.example。
単元は `tools/id_drv_d1.py`（rambu peringatan（黄色の菱形）・larangan（STOP、beri jalan、P／S の斜線、batas kecepatan、tinggi 3,5 m）・perintah dan petunjuk（bundaran は searah jarum jam、tol 60–100 km/jam）・lampu dan marka（belok kiri langsung は禁止（Pasal 112 ayat 3）、petugas > APILL > rambu > marka、kotak kuning））・`id_drv_d2.py`（kecepatan（tol 100・antarkota 80・perkotaan 50・permukiman 30）と jarak 3 detik・hak utama（Pasal 113：同じ大きさの十字路は kiri 優先、Pasal 134 の順、Pasal 59 の lampu isyarat）・mendahului lewat kanan（Pasal 109）と tol・berhenti dan parkir（坂道の車輪とギア））・`id_drv_d3.py`（SIM A/C/D 17・B I 20・B II 21 歳、5 年、Pasal 281/288 の denda、pelat の色、Pasal 57 の perlengkapan；Pasal 106(1)・283 Rp750.000、Pasal 90 の 4 時間で 30 分；Pasal 107・293 の lampu、ban 1,6 mm；Pasal 106(6)・289 sabuk、Pasal 231・312、112/110/113/118・119、RJP 30:2）。denda は「paling banyak」で書く。左側通行なので mobil biru は左車線（centre_svg）。
標識の絵は `tools/id_drv_signs.py`（AU・KR の絵を使い、警告は黄色の菱形、sepeda motor の絵 moto()）、絵の問題は `id_drv_q.py`。長い正解の誤答は tools/distractors/id_sim.json。catalog は `python3 tools/id_ujian_sim_catalog.py`
TR / Ehliyet Sınavı（Türkiye の B sınıfı ehliyet e-sınavı（50 問・45 分・70 点で合格）の練習。2918 sayılı Karayolları Trafik Kanunu・Karayolları Trafik Yönetmeliği に沿った自前の問題（MEB の公式問題ではない）。1 単元 1000 問）— country `tr`、subject `ehliyet-sinavi`（name「Ehliyet Sınavı」、sort 7）、grade `trafik-isaretleri`・`trafik-ve-cevre-bilgisi`・`ilk-yardim-motor-ve-trafik-adabi`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py tr <grade> [slug|番号] [--dry]`（drv.CONF["tr"]、lang "tr"、seed は 10700000 + 10000 × grade + sort。TR_WORDS で他言語と点なしの大文字 I の誤り（Işaret など）を止める。make が trfix で文字間のまっすぐなアポストロフィを ’ に）。us_dmv.TPL と drv.HEAD に "tr"。
単元は `tools/tr_drv_d1.py`（tehlike uyarı（150–250 m 前）・trafik tanzim（50/90/110/120）・bilgi ve park（duraklama と park、5 m／15 m）・ışıklı işaretler ve yer işaretlemeleri）・`tr_drv_d2.py`（takip mesafesi＝hızın yarısı、kavşak と geçiş hakkı、geçme・şerit・otoyol、gece・hava・çevre）・`tr_drv_d3.py`（KBK・112・CPR 30:2・dokuzlar kuralı、motor と muayene（3 年後 2 年ごと）・diş derinliği 1,6 mm、sürücü belgesi（aday 2 yıl・75 puan、100 ceza puanı）、promil 0,50／0,20）。**変数の数・‘{k}’ の直後に接尾辞を付けない**。標識の絵は `tools/tr_drv_signs.py`（右側通行、CENTRE の pat[0] が車の側）、絵の問題は `tr_drv_q.py`（cap・dot は i → İ）。
長い正解の誤答は tools/distractors/tr_ehliyet.json。catalog は `python3 tools/tr_ehliyet_sinavi_catalog.py`
id_drv_signs.CENTRE の putus-utuh・utuh-putus の絵が逆だったのを直した（2026-12-21、lampu-lalu-lintas-dan-marka・mendahului-dan-jalan-tol を作り直し）
MX / Examen de manejo（México の licencia de automovilista の examen teórico の練習。Ley General de Movilidad y Seguridad Vial と NOM-034-SCT2-2011 に沿った自前の問題（州の公式問題ではない。州の reglamento で違う点は「en muchos estados」）。1 単元 1000 問）— country `mx`、subject `examen-de-manejo`（name「Examen de manejo」、sort 6）、grade `senales-de-transito`・`reglas-de-transito`・`manejo-seguro`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py mx <grade> [slug|番号] [--dry]`（drv.CONF["mx"]、lang "es"、seed は 10800000 + 10000 × grade + sort。MX_WORDS で España の語（carné・aparcar・coche・móvil）と英語を止める）。単元は `tools/mx_drv_d1.py`〜`d3.py`、標識は `mx_drv_signs.py`（preventivas は黄色の菱形、restrictivas、informativas、de obra は橙）、絵の問題は `mx_drv_q.py`。長い正解の誤答は tools/distractors/mx_manejo.json。catalog は `python3 tools/mx_examen_de_manejo_catalog.py`
VN / Thi lý thuyết lái xe（Việt Nam の sát hạch lý thuyết GPLX hạng B の練習。Luật Trật tự, an toàn giao thông đường bộ 2024、QCVN 41:2024/BGTVT（báo hiệu）、Nghị định 168/2024/NĐ-CP（xử phạt・trừ điểm）に沿った自前の問題（bộ 600 câu の公式問題ではない）。1 単元 1000 問）— country `vn`、subject `thi-lai-xe`（name「Thi lý thuyết lái xe」、sort 5）、grade `bien-bao-hieu`・`quy-tac-giao-thong`・`lai-xe-an-toan`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py vn <grade> [slug|番号] [--dry]`（drv.CONF["vn"]、lang "vi"、seed は 10900000 + 10000 × grade + sort。VN_WORDS で英語・かな・漢字・ハングルを止める）。us_dmv.TPL と drv.HEAD に "vi"、body() は vn_common.example。
単元は `tools/vn_drv_d1.py`（biển cấm（P.123a 禁止右左折は quay đầu を禁止しない、P.124a は rẽ trái を禁止しない）・nguy hiểm・hiệu lệnh và chỉ dẫn・đèn と vạch（đèn vàng：vạch の手前なら止まる、過ぎていれば進む）。ctx・pick3・dec・GEN・WX）・`vn_drv_d2.py`（速度（2024 年の上限）と安全距離 35/55/70/100 m・nhường đường（右優先、vòng xuyến は左から来る車に譲る）・vượt xe と cao tốc（hầm・người đi bộ でも vượt 禁止、đô thị 22h–5h は đèn だけ）・dừng đỗ・quay đầu・lùi xe）・`vn_drv_d3.py`（GPLX hạng B：18 歳・10 年・8 chỗ／3.500 kg、12 điểm（12 か月で回復、0 点は 6 か月後に試験）、kiểm định 36/24/12/6 か月；nồng độ cồn は全面禁止と 3 段階（6–8 triệu −4 điểm、18–20 triệu −10 điểm、30–40 triệu で 22–24 か月 tước）、運転は連続 4 時間・1 日 10 時間；dây an toàn と 1/1/2026 からの trẻ dưới 10 tuổi và cao dưới 1,35 m、mũ bảo hiểm、xe máy は 1 人（例外 2 人）；đèn は 18h–6h、còi は 22h–5h 禁止、113/114/115、CPR 30:2）。標識の絵は `tools/vn_drv_signs.py`（66 枚、横型 4 灯の信号、黄色の中央線）、絵の問題は `vn_drv_q.py`。
長い正解の誤答は tools/distractors/vn_thi_lai_xe.json。catalog は `python3 tools/vn_thi_lai_xe_catalog.py`。罰金や規則が変わったら d3 の LEVELS と文を直す
TW / 汽車駕照筆試（臺灣の普通小型車の筆試の練習。道路交通管理處罰條例・道路交通安全規則・道路交通標誌標線號誌設置規則に沿った自前の問題（公路局の題庫ではない。2026-06-30 から 50 題の選択題と危險感知影片題）。1 単元 1000 問）— country `tw`、subject `driving-test`（name「汽車駕照筆試」、sort 5）、grade `road-signs`（標誌、標線與號誌）・`traffic-rules`（行車規則）・`safe-driving`（安全駕駛與駕駛人責任）（各 4 単元）。gs()（汽車駕照筆試：…）・grade_standard・subject_standard、$J['zh-TW'] に tierExam・ex_*、exam_set_title に zh-TW。is_exam_subject・home_text・cards は kr と同じ driving-test。
生成は `python3 tools/drv.py tw <grade> [slug|番号] [--dry]`（drv.CONF["tw"]、lang "zh"、seed は 11000000 + 10000 × grade + sort。TW_WORDS（_TWBad）で英語・かな・ハングル・大陸の語（司機・視頻・出租車・摩托車・斑馬線・駕駛證（學習駕駛證は可））と OpenCC s2tw で変わる簡体字を止める）。us_dmv.TPL と drv.HEAD に "zh"、us_dmv.dot は CJK を含む文に「。」。
単元は `tools/tw_drv_d1.py`（警告・禁制・指示標誌、號誌と標線）・`tw_drv_d2.py`（路權（轉彎讓直行、左方讓右方、支線讓幹線、圓環）・速度（無標誌 50／慢車道 40／無車道線 30）と高速公路の安全距離（小型車は時速の半分、大型車は時速 − 20）・超車（二單響、半公尺）・停車（路口と公車站 10 m、消防栓 5 m）と迴車（禁止左轉の路段も不可））・`tw_drv_d3.py`（記點 12 點で吊扣 2 か月・6 點で講習 −2、當場舉發だけ記點、18 歳・70 歳まで、定期檢驗 5/10 年；酒精 0.15／0.25 mg/L、拒測 18 萬、初犯 3〜12 萬；兒童座椅（2 歳以下後向、4 歳 18 kg 以下、12 歳以下後座）；故障標誌 5〜30／30〜100／100 m 以上、110・119、胎紋 1.6 mm）。GEN から「教練」を除いた文脈を d2・d3 で使う（練習中は高速公路を走れないため）。
標識の絵は `tools/tw_drv_signs.py`（61 枚、警告標誌は白地に赤枠）、絵の問題は `tw_drv_q.py`。長い正解の誤答は tools/distractors/tw_driving_test.json。catalog は `python3 tools/tw_driving_test_catalog.py`。単元を足したら `python3 tools/build_cjk_font.py`
CH / Theorieprüfung（Schweiz の Basistheorieprüfung Kategorie B の練習。SVG・VRV・SSV と Ordnungsbussenverordnung に沿った自前の問題（asa の公式問題ではない）。1 単元 1000 問）— country `ch`、subject `theoriepruefung`（name「Theorieprüfung」、sort 5）、grade `signale-und-markierungen`・`verkehrsregeln`・`sicher-fahren`（各 4 単元）。is_exam_subject・gs()（Theorieprüfung: …）・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py ch <grade> [slug|番号] [--dry]`（drv.CONF["ch"]、lang "de"、seed は 11100000 + 10000 × grade + sort。CH_WORDS で ß・€・ドイツの語（Vorfahrt・Bußgeld・Ampel・Führerschein・Gehweg・Zebrastreifen）と英語を止める。スイス式：ss、小数点 0.5、Franken、parkieren、Trottoir、Velo、Lichtsignal、Vortritt）。
単元は `tools/ch_drv_d1.py`（Gefahrensignale（ausserorts 150–250 m、innerorts bis 50 m）・Vorschrift- und Vortrittssignale（Ordnungsbussen と leicht/mittelschwer/schwer の超過）・Hinweissignale と blaue Zone（次の半時＋1 時間、11.30–13.30 は 14.30 まで、18–8 時は 9.00 まで）・Lichtsignale, Polizei, gelbe Markierungen）・`ch_drv_d2.py`（Rechtsvortritt・Tram・Bergstrassen（bergauf・Postauto）・Bahnübergang、50/80/100/120 と 2 秒、Rettungsgasse・Reissverschluss・Rechtsvorbeifahren、Halten und Parkieren）・`ch_drv_d3.py`（Lernfahrausweis 17 歳・24 か月・unter 20 は 12 か月、Begleitperson 23 歳・3 年、Probezeit 3 年・WAB・Verfall、MFK 4/3/2 年、75 歳から 2 年ごと；0.1/0.5/0.8 Promille、Handy 100 Fr.；Kindersitz 12 歳・150 cm、Velo の子どもは 12 歳まで Trottoir；Licht am Tag、Nebelschlusslicht < 50 m、1.6 mm、Pannendreieck 50/100 m、117/118/144/1414/112）。
標識の絵は `tools/ch_drv_signs.py`（de・uk の絵を使い、Autobahn は緑、Hauptstrasse の Ortstafel は青）、絵の問題は `ch_drv_q.py`。長い正解の誤答は tools/distractors/ch_theorie.json。catalog は `python3 tools/ch_theoriepruefung_catalog.py`
AT / Führerscheintest（Österreich のテオリー試験 Klasse B の練習。StVO 1960・KFG 1967・FSG に沿った自前の問題（amtliche Prüfungsfragen ではない）。1 単元 1000 問）— country `at`、subject `fuehrerscheintest`（name「Führerscheintest」、sort 6）、grade `verkehrszeichen`・`verkehrsregeln`・`sicheres-fahren`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py at <grade> [slug|番号] [--dry]`（drv.CONF["at"]、lang "de"、seed は 11200000 + 10000 × grade + sort。AT_WORDS でドイツ（Vorfahrt・Bußgeld・Fahrerlaubnis・Zebrastreifen）とスイス（Trottoir・Velo・parkieren・Vortritt・Ordnungsbusse）の語、英語を止める。オーストリア式：Vorrang、Schutzweg、Gehsteig、Ortsgebiet/Freiland、Organmandat、Pickerl、Vormerksystem）。
単元は `tools/at_drv_d1.py`（Gefahrenzeichen・Vorschriftszeichen と Geschwindigkeit（50/100/130、Entzug ab +40/+50 km/h、+60/+70 は 3 か月、+80/+90 は 6 か月）・Vorrang- und Hinweiszeichen（Wohnstraße・Begegnungszone・Kurzparkzone）・Ampeln（Grün blinkt 4-mal）, Polizei, Bodenmarkierungen）・`at_drv_d2.py`（Rechtsregel・Eisenbahnkreuzung、Anhalteweg、Überholen（Radfahrer 1,5/2 m）・Rettungsgasse・Reißverschluss、Halten（bis 10 Minuten）und Parken（5 m vor Schutzweg und Kreuzung））・`at_drv_d3.py`（L17（Begleiter 7 Jahre B）、Probezeit 3 Jahre・0,1 ‰、Mehrphasenausbildung、Vormerksystem、Alkohol 0,5/0,8/1,2/1,6 ‰、Kindersitz unter 14 und 135 cm、Winterausrüstung 1.11.–15.4.、122/133/144/140/112）。標識の絵は `tools/at_drv_signs.py`、絵の問題は `at_drv_q.py`。
長い正解の誤答は tools/distractors/at_fuehrerschein.json。catalog は `python3 tools/at_fuehrerscheintest_catalog.py`（at_catalog.py は自分の教科だけを作り直すように直した）
BE / Theorie-examen rijbewijs B・Examen théorique permis B（België・Belgique の theorie-examen rijbewijs B（50 問、41/50 で合格、ふつうのまちがい −1・重いまちがい −5）の練習。wegcode（KB 1 december 1975）と wegverkeerswet に沿った自前の問題。1 単元 1000 問）— country `be-vl` の subject `rijbewijs`（name「Theorie-examen rijbewijs B」、sort 5、grade verkeersborden・verkeersregels・bestuurder-en-veiligheid）と `be-fr` の `permis-de-conduire`（name「Examen théorique permis B」、sort 5、grade signalisation・regles-de-circulation・conducteur-et-securite）、各 4 単元。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py be-vl|be-fr <grade> [slug|番号] [--dry]`（drv.CONF["be-vl"] は lang nl・seed 11300000、["be-fr"] は lang fr・seed 11400000、+ 10000 × grade + sort。BEVL_WORDS・BEFR_WORDS でオランダ（CBR・APK・RVV）・フランス（probatoire）の語を止める）。2 言語で同じ単元のファイル：`tools/be_drv_d1.py`〜`d3.py` の units(cc)（S.set_lang(cc) のあと L(nl, fr) で文を選ぶ。表は 8 要素の qa・tf の組、場面の問題は be_drv_c.scen（行ごとに自分の誤答を持つ。ほかの行の答えを誤答にしない：正解にもなることがあるため））。標識の絵は `tools/be_drv_signs.py`（uk・de・nl の絵を使う）、絵の問題は `be_drv_q.py`。
ベルギーの数値：bebouwde kom 50（Brussel 30）、buiten de kom Vlaanderen 70・Wallonië/Brussel 90、autosnelweg 120（最低 70）、woonerf 20、fietsstraat 30、fietser の横 1 m／1,5 m、ritsen・reddingsstrook、5 m（kruispunt・zebrapad）・15 m（bushalte）、blauwe zone は次の半時、0,5 ‰（0,22 mg/l、beroeps 0,2）、rijverbod 3 h／6 h、alcoholslot 1,8 ‰、overtredingen 4 graden（64・128・191 euro、2026-07-01 から）、begeleider 8 jaar・L-teken、kinderzitje 1,35 m、mistachterlicht < 100 m、banden 1,6 mm、keuring 4 jaar、driehoek 30 m／100 m、112・101。
長い正解の誤答は tools/distractors/be_drv.json。catalog は `python3 tools/bevl_rijbewijs_catalog.py`・`python3 tools/befr_permis_de_conduire_catalog.py`。罰金が変わったら be_drv_d3.DEG と本文を直す
TH / ข้อสอบใบขับขี่（タイの運転免許の筆記試験（50 問中 45 問で合格）の練習。พ.ร.บ.จราจรทางบก พ.ศ. 2522・พ.ร.บ.รถยนต์ พ.ศ. 2522 に沿った自前の問題（กรมการขนส่งทางบก の公式問題ではない）。1 単元 1000 問）— country `th`、subject `driving-test`（name「ข้อสอบใบขับขี่」、sort 5）、grade `road-signs`（ป้ายจราจรและสัญญาณ）・`traffic-rules`（กฎจราจร）・`safe-driving`（การขับขี่อย่างปลอดภัยและผู้ขับขี่）（各 4 単元）。gs()・grade_standard・subject_standard、$J['th'] に tierExam・ex_*、exam_set_title に th。
生成は `python3 tools/drv.py th <grade> [slug|番号] [--dry]`（drv.CONF["th"]、lang "th"、seed は 11500000 + 10000 × grade + sort。TH_WORDS で英語・かな・ハングル・漢字を止める。us_dmv.dot はタイ文字の文の「.」を消す（タイ語は文末に句点なし））。us_dmv.TPL と drv.HEAD に "th"、body() は th_common.example。
単元は `tools/th_drv_d1.py`（ป้ายบังคับ・ป้ายเตือน・ป้ายแนะนำとป้ายบังคับทิศทาง・สัญญาณไฟとเส้นจราจร（ขอบทาง の色））・`th_drv_d2.py`（ทางแยกは左の車が優先・ทางเอก・รถฉุกเฉิน・ทางรถไฟ 5 m、在城 80／郊外 90／ทางหลวง 120（右車線の最低 100）と 2 秒、右から追い越し・30 m・視界 60 m、駐車の距離（交差点 10・横断歩道 3・消火栓 3・鉄道 15・バス停の前 15 後 3、縁石 25 cm））・`th_drv_d3.py`（ใบขับขี่ชั่วคราว 18 歳・2 年→5 年、คะแนน 12 点・0 点で 90 日停止・1 年で回復、ตรอ. 7 年、แอลกอฮอล์ 50／20 มก.%、โทรศัพท์ 400–1,000 บาท、เข็มขัดทุกที่นั่ง・คาร์ซีท 6 歳／135 ซม.、ไฟ 150 m、ดอกยาง 1.6 มม.、1669・191・199・1193、CPR 30:2）。標識の絵は `tools/th_drv_signs.py`（id_drv_signs の絵を使い、駐車禁止は青い円と赤い輪）、絵の問題は `th_drv_q.py`。
運転以外の場面の問題（点数・CPR など）は GEN ではなく NEU の前置きを使う。長い正解の誤答は tools/distractors/th_driving.json。catalog は `python3 tools/th_driving_test_catalog.py`
AR / Examen de manejo（Argentina の Licencia Nacional de Conducir clase B の examen teórico の練習。Ley Nacional de Tránsito 24.449・Decreto 779/95（Sistema de Señalización Vial Uniforme）・Ley 27.714（alcohol cero）に沿った自前の問題。1 単元 1000 問）— country `ar`、subject `examen-de-manejo`（name「Examen de manejo」、sort 6）、grade `senales-de-transito`・`reglas-de-transito`・`manejo-seguro`（各 4 単元）。gs() は mx と共用、grade_standard（ar）・subject_standard、$J['es-AR'] に tierExam・ex_how（voseo）。
生成は `python3 tools/drv.py ar <grade> [slug|番号] [--dry]`（drv.CONF["ar"]、lang "es"、seed は 11600000 + 10000 × grade + sort。AR_WORDS でメキシコ・スペインの語（camellón・banqueta・rebasar・glorieta・llanta・tope・placas 以外の INE・tenencia・refacción・cajuela・federal・neblina・uno y uno・pirámide de movilidad）と tú の形を止める）。
単元は mx_drv_* を写して voseo・アルゼンチンの語（PARE、bocina、lomo de burro、banquina、cantero central、vereda、cordón、neumático、ruta、balizas、patentes）に直した `tools/ar_drv_d1.py`〜`d3.py`・`ar_drv_q.py`・`ar_drv_signs.py`。小数はコンマ（dec）。
内容：右から来る車が優先（art. 41、PARE・tren・緊急車・senda の歩行者は例外、坂は下る側が後退）、速度（calles 40・avenidas 60・cruces sin semáforo 30・escuelas と paso a nivel 20・zona rural 110・semiautopista 120・autopista 130、最低は半分）、赤で右折しない、licencia B は 17 歳・20 puntos（0 で 60 días）、matafuego と balizas portátiles、alcohol cero（拒否は陽性）、menores de 10 は後部座席、ruta では luces bajas を常時、911・107・100、dibujo 1,6 mm。
長い正解の誤答は tools/distractors/ar_manejo.json（mx と共通の答えもあるので voseo の誤答を入れない）。catalog は `python3 tools/ar_examen_de_manejo_catalog.py`
MY / KPP Theory Test（Malaysia の KPP（Kurikulum Pendidikan Pemandu）のコンピュータ式学科試験（Bahagian 1、車は 50 問中 42 問で合格）の練習。Road Transport Act 1987 と JPJ の規則に沿った自前の問題。1 単元 1000 問）— country `my`、subject `kpp-theory-test`（name「KPP Theory Test (JPJ)」、sort 5）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、build_cc の ADULT に kpp-theory-test。
生成は `python3 tools/drv.py my <grade> [slug|番号] [--dry]`（drv.CONF["my"]、seed は 11700000 + 10000 × grade + sort。MY_WORDS で米国式の綴りとシンガポールの語（ERP・EMAS・LTA・silver zone・BTT・995・SG の高速道路名）を止める）。単元は sg_drv_* を写して直した `tools/my_drv_d1.py`（regulatory（BERHENTI・BERI LALUAN）・warning は黄色の菱形（AU の絵）・information と toll（Touch 'n Go の残高 tng、所要時間 eta、標識の色）・信号（緑→黄→赤、赤黄の段階なし）と黄線・中央線（line_rule））・`my_drv_d2.py`（右優先・時計回りのラウンドアバウト・U-turn・national speed limits 110/90/60・2 秒・追い越しと高速道路（R&R、patrol hotline）・駐車）・`my_drv_d3.py`（KPP01 → 学科試験 → LDL → Bahagian 2・3 → PDL 2 年（P plate）→ CDL、17 歳、KEJARA（PDL は 20 点で取り消し、CDL は 20 点で停止）、アルコール 22 µg/100 ml 呼気・50 mg/100 ml 血中（2020 年改正）、CRS は 135 cm 未満、999（携帯は 112）、事故は 24 時間以内に警察へ報告）。標識の絵は `tools/my_drv_signs.py`、絵の問題は `my_drv_q.py`。
長い正解の誤答は tools/distractors/my_kpp.json。catalog は `python3 tools/my_kpp_catalog.py`（my_catalog.py も最後にこれを呼ぶ）
NO / Teoriprøven klasse B（Norge のteoriprøve for førerkort klasse B（45 問、7 問まで間違えてよい）の練習。vegtrafikkloven・trafikkreglene・skiltforskriften に沿った自前の問題。1 単元 1000 問）— country `no`、subject `teoriprove`（name「Teoriprøven klasse B」、sort 5）、grade `trafikkskilt-og-oppmerking`・`trafikkregler`・`foreren-og-sikkerhet`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car、$J の sv・nb・da に tierExam・ex_*、exam_set_title に sv・nb・da。
生成は `python3 tools/drv.py no <grade> [slug|番号] [--dry]`（drv.CONF["no"]、lang "nb"、seed は 11800000 + 10000 × grade + sort。NO_WORDS で英語・スウェーデン語（ä・ö）・デンマーク語を止める）。us_dmv.TPL と drv.HEAD に "nb"、body() は se_common.example。
単元は `tools/no_drv_d1.py`（fareskilt（elg・rådyr、planovergang）・forbuds- og påbudsskilt・vikeplikt, forkjørsvei og opplysningsskilt（50/80/110、gatetun）・trafikklys, politi og oppmerking（rødt og gult、gule sperrelinjer、varsellinje））・`no_drv_d2.py`（høyreregelen・fart og avstand（tilhenger 80/60）・forbikjøring og motorvei（glidelås）・stans og parkering（5 m、svart/(parentes)/rødt の時刻、parkeringsskive））・`no_drv_d3.py`（øvelseskjøring 16 år、ledsager 25 år og 5 år、teoriprøven 45/7・3 år、prøvetid 2 år、8 prikker på 3 år、EU-kontroll 4 + 2 år；0,2/0,5/1,2 promille、mobil 3 prikker；mønster 3 mm/1,6 mm、piggdekk 1. november–første søndag etter 2. påskedag、viltpåkjørsel meldes til politiet；barn under 135 cm、kollisjonspute 140 cm、113/112/110、HLR 30:2）。標識は `tools/no_drv_signs.py`（黄色の地の警告標識）、絵の問題は `no_drv_q.py`。
長い正解の誤答は tools/distractors/no_teoriprove.json。catalog は `python3 tools/no_teoriprove_catalog.py`（no_catalog.py も最後にこれを呼ぶ）
DK / Teoriprøve kategori B（Danmark の teoriprøve til kørekort kategori B（25 billeder、5 fejl まで）の練習。færdselsloven・bekendtgørelsen om vejafmærkning に沿った自前の問題。1 単元 1000 問）— country `dk`、subject `teoriproeve`（name「Teoriprøve kategori B」、sort 5）、grade `faerdselstavler-og-afmaerkning`・`faerdselsregler`・`foereren-og-sikkerhed`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py dk <grade> [slug|番号] [--dry]`（drv.CONF["dk"]、lang "da"、seed は 11900000 + 10000 × grade + sort。DK_WORDS で英独とスウェーデン語・ノルウェー語の語（førerkort・vegen・skilt・elg）を止める）。us_dmv.TPL と drv.HEAD に "da"。
単元は `tools/dk_drv_d1.py`（advarselstavler（150–250 m 前）・forbuds- og påbudstavler（速度超過 30 % で klip、60 % で betinget frakendelse）・vigepligt, hovedvej og oplysningstavler（50/80/130）・lyskurver, politi og afmærkning（hajtænder、spærrelinje、varsellinje））・`dk_drv_d2.py`（vigepligt og kryds・hastighed og afstand（2 秒）・overhaling og motorvej（lynlåsprincippet）・standsning og parkering（10 m／5 m／30 m、P-skive は次の kvarter））・`dk_drv_d3.py`（17 歳は 5–20 時に一人で、ledsager 24 歳・5 年・5 年間 frakendelse なし、国内だけ；klip（新人は 2 klip で kørselsforbud、ほかは 3 klip）、syn 4 年＋2 年、kørekort 15 年；0,5／新人 0,2 promille、1,2・2,0 の段階、mobil 1.500 kr＋klip；mønster 1,6 mm、vinterdæk は任意、pigdæk 1. november–15. april、hjortevildt は 114；135 cm、bagudvendt autostol と airbag、112、førstehjælp の 4 hovedpunkter）。標識は `tools/dk_drv_signs.py`、絵の問題は `dk_drv_q.py`。
長い正解の誤答は tools/distractors/dk_teoriproeve.json。catalog は `python3 tools/dk_teoriproeve_catalog.py`（dk_catalog.py も最後にこれを呼ぶ）
NG / FRSC Driving Test（Nigeria の FRSC の computer-based driving test（Class B、35 問 30 分、21 問で合格）の練習。Nigeria Highway Code と National Road Traffic Regulations に沿った自前の問題。1 単元 1000 問）— country `ng`、subject `frsc-driving-test`（name「FRSC Driving Test」、sort 7）、grade `road-signs`・`rules-of-the-road`・`safe-driving`（各 4 単元）。is_exam_subject・grade_standard・subject_standard、home_text・cards の car。
生成は `python3 tools/drv.py ng <grade> [slug|番号] [--dry]`（drv.CONF["ng"]、seed は 12000000 + 10000 × grade + sort。NG_WORDS で米国式の綴り・robot・hooter・K53・911/999・motorway などを止める）。単元は `tools/ng_drv_d1.py`（warning・regulatory/mandatory・give way と速度（private car 50/80/100、motorcycle 50、bus 90、tanker・trailer 60）・lights と warden（腕を上げたら停止）とマーキング）・`ng_drv_d2.py`（右側通行・左から追い越し・反時計回りのラウンドアバウト・2 秒・expressway（learner は不可）・駐車）・`ng_drv_d3.py`（L sign・18 歳・3/5 年・書類 4 つ・装備（fire extinguisher・C-caution sign）・0.05 g/100 ml・harmattan haze・tread 1.6 mm と DOT code・112／FRSC 122・CPR 30:2）。標識は `tools/ng_drv_signs.py`（dk_drv_signs の絵）、絵の問題は `ng_drv_q.py`。
長い正解の誤答は tools/distractors/ng_frsc.json。catalog は `python3 tools/ng_frsc_catalog.py`
CN / 科目一（机动车驾驶人科目一（小型汽车）の練習。道路交通安全法・実施条例・機動車駕駛證申領和使用規定・記分管理办法・GB 5768 に沿った自前の問題（官方题库ではない。実際は 100 题・90 分及格）。1 単元 1000 問）— country `cn`、subject `driving-test`（name「科目一」、sort 5）、grade `road-signs`・`traffic-rules`・`safe-driving`（各 4 単元）。gs()（科目一：…）・grade_standard・subject_standard、$J['zh-CN'] に tierExam・ex_*、exam_set_title に zh-CN。
生成は `python3 tools/drv.py cn <grade> [slug|番号] [--dry]`（drv.CONF["cn"]、lang "zhs"、seed は 12100000 + 10000 × grade + sort。CN_WORDS で英語・かな・ハングル・台湾の語（监理・记点・罚锾・机车・公尺・驾照・号志…）と t2s で変わる繁体字を止める）。us_dmv.TPL と drv.HEAD に "zhs"、body() は cn_common.example。
単元は `tools/cn_drv_d1.py`（警告（黄底黑边）・禁令・指示と指路・信号灯と标线（红灯で右転は可、黄灯は停止线を越えた車は通行可、路缘の黄色实线/虚线））・`cn_drv_d2.py`（右方道路优先・转弯让直行・右转让左转、无标志の 30/40/50/70、高速 120/60 と车距 100 m/50 m、超车と会车、停车 50 m/30 m、软牵引 4–10 m・30 km/h）・`cn_drv_d3.py`（科目一 100 题 90 分、实习期 12 个月と高速の陪同 3 年、驾驶证 6/10/长期・90 日前に换证、记分 12 个月・12 分（饮酒 12・闯红灯 6・手持电话 3）、饮酒 20／醉酒 80 mg/100 mL、连续驾驶 4 小时・20 分钟、会车 150 m、警告标志 50–100 m／高速 150 m、高速の低能见度 200/100/50 m、122・120・119・110、1.6 mm）。標識は `tools/cn_drv_signs.py`、絵の問題は `cn_drv_q.py`。
長い正解の誤答は tools/distractors/cn_driving.json。catalog は `python3 tools/cn_driving_test_catalog.py`。単元を足したら `python3 tools/build_cjk_font.py`
UK / Life in the UK Test（イギリスの定住・国籍取得のための Life in the UK test の練習。公式ハンドブック Life in the United Kingdom: A Guide for New Residents の章立てに沿った自前の問題（本物の試験問題ではない。本番は 24 問・45 分・18 問で合格）。ハンドブックの刊行後に変わった事実（国王は Charles III など）は今の事実で書く。1 単元 1000 問）— country `uk`、subject `life-in-the-uk-test`（name「Life in the UK Test」、sort 13）、grade `british-history`・`society-and-culture`・`government-and-law`（各 4 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の capitol、build_cc の ADULT。
生成は `python3 tools/drv.py uk-life <grade> [slug|番号] [--dry]`（drv.CONF["uk-life"]、seed は 12200000 + 10000 × grade + sort。US_WORDS で米国式の綴りを止める）。単元は `tools/uk_life_d1.py`（歴史 4：EVENTS の年表から first_of・when・between・order3、PEOPLE の人物）・`uk_life_d2.py`（価値観と国・宗教と行事・スポーツと名所・芸術：pairs・people・one_of・odd_out）・`uk_life_d3.py`（議会・選挙と自治・法律と裁判・暮らしと国際：役職・グループ・刑事か民事か・誰に連絡するか）。
共通の問題関数は `tools/uk_life_c.py`（first_of・when・between・order3・people・pairs・one_of・odd_out。balanced() で正解だけが長い問題を作らない。odd_out は「not」を含むグループ名では問わない（二重否定）。one_of・odd_out・first_of は選択肢の組を key にする）。
長い正解の誤答は tools/distractors/uk_life.json。catalog は `python3 tools/uk_life_catalog.py`。Senedd・北アイルランド議会の議員数など変わった数は出さない
CA / Canadian Citizenship Test・AU / Australian Citizenship Test（国籍取得テストの練習。公式の学習資料 Discover Canada と Australian Citizenship: Our Common Bond の内容に沿った自前の問題。1 単元 1000 問）— country `ca-on` の subject `canadian-citizenship-test`（name「Canadian Citizenship Test」、sort 8、grade canadas-history・government-and-rights・canada-today）と `au` の `australian-citizenship-test`（sort 11、grade australia-and-its-people・democracy-rights-and-values・government-and-the-law）、各 4 単元。us の citizenship-test（100 問の教科）と slug を分けた（is_exam_subject は slug だけで決まるため）。
生成は `python3 drv.py ca-cit|au-cit <grade> [slug|番号] [--dry]`（drv.CONF["ca-cit"] は seed 12300000・CA_CIT_WORDS（CA_WORDS から railroad を外す：Underground Railroad）、["au-cit"] は seed 12400000・AU_WORDS）。単元は `tools/ca_cit_d1.py`〜`d3.py`・`au_cit_d1.py`〜`d3.py`、共通の問題関数は uk_life_c（match：3 つの組の対応、limit(mk, n)：1 つの問題関数の問題数の上限）。
事実が変わったら直す：下院 343 議席（2025）、上院 105、豪州下院 150・上院 76。長い正解の誤答は tools/distractors/citizenship.json。catalog は `python3 tools/cit_catalog.py`
DE / Einbürgerungstest（Test „Leben in Deutschland“ と Einbürgerungstest の練習。Rahmencurriculum für den Orientierungskurs の 4 つの領域に沿った自前の問題（BAMF の公式の質問集ではない。本番は 33 問・60 分（一般 30＋州 3）、17 問で合格）。1 単元 1000 問）— country `de`、subject `einbuergerungstest`（name「Einbürgerungstest」、sort 7）、grade `leben-in-der-demokratie`・`geschichte-und-verantwortung`・`mensch-und-gesellschaft`（各 4 単元）・`bundeslaender`（3 単元）。is_exam_subject・gs()・grade_standard・subject_standard、home_text・cards の capitol。
生成は `python3 tools/drv.py de-cit <grade> [slug|番号] [--dry]`（drv.CONF["de-cit"]、lang "de"、seed は 12500000 + 10000 × grade + sort。DE_CIT_WORDS で英語とスイス式の ss を止める）。単元は `tools/de_cit_d1.py`（Grundgesetz・Wahlen（Bundestag 最大 630 議席）・Staatsorgane・Rechtsstaat）・`de_cit_d2.py`（年表 EV と人物 PEOPLE）・`de_cit_d3.py`（宗教・家族・教育と労働（Mindestlohn 13,90 €、2026）・日常と記号と帰化（Mehrstaatigkeit 2024 から））・`de_cit_d4.py`（16 州：首都・議会・首相・Bundesrat の票・隣国・紋章、zuord で州と首都の対応）、共通の問題関数は `tools/de_cit_c.py`（uk_life_c のドイツ語版：first_of・order3・when・between・people・one_of・odd_out（否定のラベルは問わない）・pr・scen）。
長い正解の誤答は tools/distractors/de_einbuergerung.json。catalog は `python3 tools/de_cit_catalog.py`。Bundestag の議席・最低賃金・州の首相が変わったら直す
NL / KNM（inburgeringsexamen の Kennis van de Nederlandse Maatschappij の練習。DUO の公式問題ではない自前の問題。1 単元 1000 問）— country `nl`、subject `knm`（name「KNM (inburgering)」、sort 9）、grade `staat-en-samenleving`・`geschiedenis-en-geografie`・`werk-inkomen-en-wonen`・`gezondheid-onderwijs-en-omgangsvormen`（各 3 単元）。
生成は `python3 tools/drv.py nl-knm <grade> [slug|番号] [--dry]`（drv.CONF["nl-knm"]、lang nl、seed 12600000 + 10000 × grade + sort）。単元は `tools/nl_knm_d1.py`〜`d4.py`、共通の問題関数は `tools/nl_cit_c.py`（de_cit_c のオランダ語版。odd_out は niet・geen のラベルで問わない）。プールの大きい自前の問題（休暇日数と vakantiegeld、huisarts／huisartsenpost／112 の場面、eigen risico、leerplicht の開始日、Koningsdag・Moederdag・Prinsjesdag の日付、afspraak の時刻）で combos を抑える。長い正解の誤答は tools/distractors/nl_knm.json。catalog は `python3 tools/nl_knm_catalog.py`
AT / Staatsbürgerschaftstest（Österreich のStaatsbürgerschaftsprüfung の練習。自前の問題。1 単元 1000 問）— country `at`、subject `staatsbuergerschaftstest`（sort 7）、grade `demokratie-und-rechtsstaat`（4 単元）・`geschichte-oesterreichs`（3）・`bundeslaender`（3）。
生成は `python3 tools/drv.py at-cit <grade> [slug|番号] [--dry]`（drv.CONF["at-cit"]、lang de、seed 12700000 + 10000 × grade + sort。AT_CIT_WORDS で Januar・ss の綴り・英語を止める（Jänner を使う））。単元は `tools/at_cit_d1.py`〜`d3.py`（de_cit_c の問題関数、de_cit_d4.zuord）。数値：Nationalrat 183・5 年・4 %、wählen ab 16、Bundespräsident 6 年・35 歳、Stichwahl、Volksbegehren 100.000。長い正解の誤答は tools/distractors/at_staatsbuergerschaft.json。catalog は `python3 tools/at_cit_catalog.py`
FR / Examen civique（carte de résident・naturalisation の examen civique の練習。自前の問題。1 単元 1000 問）— country `fr`、subject `examen-civique`（name「Examen civique」、sort 8）、grade `principes-et-valeurs-de-la-republique`（2 単元）・`systeme-institutionnel-et-politique`（3）・`droits-et-devoirs`（2）・`histoire-geographie-et-culture`（4）・`vivre-dans-la-societe-francaise`（2）。
生成は `python3 tools/drv.py fr-civ <grade> [slug|番号] [--dry]`（drv.CONF["fr-civ"]、lang fr、seed 12800000 + 10000 × grade + sort）。単元は `tools/fr_civ_d1.py`〜`d5.py`、共通の問題関数は `tools/fr_cit_c.py`（nl_cit_c のフランス語版。il の文の名前は BOYS）。長い正解の誤答は tools/distractors/fr_examen_civique.json。catalog は `python3 tools/fr_civ_catalog.py`
ES / Prueba CCSE（Instituto Cervantes の conocimientos constitucionales y socioculturales de España の練習。5 つの tarea に沿った自前の問題。1 単元 1000 問）— country `es`、subject `ccse`（name「Prueba CCSE」、sort 8）、grade `gobierno-legislacion-y-participacion`（3 単元）・`derechos-y-deberes`（2）・`organizacion-territorial-y-geografia`（2）・`cultura-e-historia`（3）・`sociedad-espanola`（3）。
生成は `python3 tools/drv.py es-ccse <grade> [slug|番号] [--dry]`（drv.CONF["es-ccse"]、lang es、seed 12900000 + 10000 × grade + sort。tú、男性代名詞の文は CHICOS）。単元は `tools/es_ccse_d1.py`〜`d5.py`、共通は `tools/es_cit_c.py`。長い正解の誤答は tools/distractors/es_ccse.json。catalog は `python3 tools/es_ccse_catalog.py`。SMI・IVA などの数が変わったら d5 を直す
次は英語圏以外の運転免許（drv.py の CONF に足す）

## 外国語（英語話者向け、subject `spanish`・`french`・`german`）

説明と問題文は英語（US は米国式、UK は英国式）、学ぶ言語は必ず <b>…</b>・<i>…</i>・<span lang='es'>…</span> の中か、選択肢そのもの。1 単元 100 問（5 × 20）。
エンジンは `tools/fl_core.py`：item(q, ans, wrongs, e, en=False)（en=True は選択肢が英語＝UK で英国式に直す）、near（正解と同じくらいの長さの誤答を選ぶ）、bank_maker・pairs_maker、build_sets（単元全体で問題文＋正解の重複を落とす）、to_uk（米国式 → 英国式。<b>/<i>/<span lang> の中は変えない。color → colour、soccer → football、apartment → flat、cell phone → mobile phone など US2UK）、localize（残った綴りを US_BAD・UK_BAD で止める）、tidy（「..」「?</b>?」を直す）、finish（balance して write_unit）。
同じ型の問題がかたよらないように fl_run が build_sets の前に `tools/fl_vary.py` の vary をかける（穴うめを、正しい文・まちがい探し・仲間はずれ・動詞の形・意味などの型に分ける）。
動詞の活用表は `tools/fl_data/es_verbs.json`・`fr_verbs.json`（`python3 tools/fl_dump_verbs.py es|fr` で verbecc から作った。pip install verbecc --break-system-packages。直しは FIXES）。
生成は `python3 tools/fl_run.py es us|uk [grade [slug|番号 …]] [--dry]`（seed は 3000000 + 100000 × 言語 + 10000 × 国 + 1000 × 学年 + sort。--dry で FLDUMP=フォルダ に JSON）。学年と単元の並びは fl_run.COURSES、standard_code は US「World-Readiness Standards · Spanish 1 · Grammar」（ACTFL）、UK は Year 7–9「KS3 languages · Spanish · …」、Year 10–11「GCSE Spanish (DfE subject content) · …」。
US / Spanish（grade spanish-1〜3、Latin American Spanish、vosotros なし）と UK / Spanish（grade year-7〜year-11、Spain Spanish、vosotros あり）。fl_es.setup("la"|"es")。語彙は `tools/fl_es_vocab.py`（"Spain|LatAm" の形、13 テーマ）、問題関数は `fl_es.py`（活用 conj_maker・tense_id・person_id・冠詞・性・複数・形容詞の一致・語彙）、`fl_es2.py`（あいさつ・数・曜日・月・日付・時刻・ser/estar・gustar・tener・ir a・疑問詞・所有・指示）、`fl_es3.py`（再帰動詞・現在分詞・過去分詞・目的格代名詞・比較・点過去と線過去・命令・por/para・saber/conocer・接続法・si 節・false friends・翻訳・読解）、単元は `fl_es_units.py`（53 単元を共有）。
Spanish 1: greetings numbers-0-to-100 days-months-and-dates telling-the-time nouns-gender-and-articles plurals-and-adjective-agreement subject-pronouns-and-ser regular-ar/er-ir verbs tener ser-and-estar gustar question-words ir-a family school food weather free-time ✓／Spanish 2（23）・Spanish 3（15）✓、UK Year 7（11）・8（12）・9（10）・10（12）・11（11）✓
トピックは topics.php の topic_defs_foreign_lang()（present-tense・past-tenses・future-conditional-and-subjunctive・grammar・vocabulary）。core.php の gs()（Spanish 1 はそのまま）・grade_standard・subject_standard、home_text の subject_kind・cards.kind は english（吹き出し）のアイコン。ランキングの分野には入れていない
French（fl_run の fr）: US（grade french-1〜3）と UK（year-7〜11）は同じ 58 単元（`tools/fl_fr_units.py`）を学年に割り当てる（fl_run.COURSES）。動詞は fr_verbs.json（121 語、imper あり。語を足したら fl_dump_verbs.py の一覧に足して `python3 tools/fl_dump_verbs.py fr`）。
問題関数は `tools/fl_fr.py`（el() でエリジオン（je → j’、le → l’。H_ASP は有音の h）、"Je" は答えの中に入れる（J’aime）、form() で複合時制と être の一致、conj_maker・tense_id・person_id・冠詞・性・複数・形容詞の一致と位置・語彙）、`fl_fr2.py`（あいさつ・数・値段・日付・時刻・être/avoir と etre_subject_maker・avoir の表現・aller à・近接未来・venir de・depuis・疑問詞 qword・qmatch・est-ce que と倒置・否定・所有・指示・部分冠詞・国の前置詞・好み）、`fl_fr3.py`（再帰動詞・過去分詞・助動詞・一致・PC と半過去・大過去・si 節・条件法・命令・接続法・目的格代名詞 pronoun_maker（cod/coi/y/en、肯定・否定の文で答える）と pron_pc_maker・比較・最上級・savoir/connaître・関係代名詞 relative_maker(only)・relative_why_maker・false friends・翻訳・読解・modal・未来の語幹・faire の表現・年）、語彙は `tools/fl_fr_vocab.py`（13 テーマ、FEM_L）。
フランス語の数は fr_common.lettres、英語の説明で大きな数はカンマ。US 3 学年・UK 5 学年（116 単元）✓
German（fl_run の de）: US（grade german-1〜3）と UK（year-7〜11）は同じ 58 単元（`tools/fl_de_units.py`）を学年に割り当てる。活用は自前の `tools/fl_de.py`（VL の約 90 動詞：不定詞・du/er の母音変化・過去形・過去分詞・haben/sein・分離前つづり、TAB に sein・haben・werden・wissen・話法の助動詞。form(v, t, p) は pres・prat・perf・plus・fut・k2、joined は「stehe … auf」、sub_form は動詞が最後。名詞 NOUNS と格の表 DEF・INDEF・KEIN・poss・noun_case（属格は 1 音節なら -es）・adj_end、conj_maker・tense_id_maker・person_id_maker。du の過去形が -est（saßest／saßt）になる問題は作らない）、`fl_de2.py`（あいさつ・数・日付・時刻・sein と haben・疑問詞 QW・語順 v2・nicht/kein・doch・副文 sub_clause・gern/mögen・格と前置詞 prep_maker・two_way・wo/wohin・所有冠詞・人称代名詞・比較・国名）、`fl_de3.py`（分離動詞・話法の助動詞・再帰動詞・命令 IMP_V・過去分詞・haben/sein・過去形・過去完了・未来・接続法 II・関係代名詞 REL と rel_case・受動態 PASS と passive_id・zu/um … zu と umzu_join・wenn/als/wann・前置詞つき動詞 VP と vp_case・vp_meaning・da-/wo-・属格・形容詞の語尾・false friends・翻訳・読解）、語彙は `fl_de_vocab.py`（13 テーマ、PLURAL）。文のデータを足すときは問題文＋正解の重複なしの数を数えてから配分を書く（scratchpad の cnt.py のように 3000 回呼ぶ）。fl_core.US2UK に movie → film、the movies → the cinema、résumé, CV → CV を足した（es・fr の UK も作り直し）

## 試験（1単元 = 1000問）

正解の位置：uk_11p.Gen・in_exam.EGen の問題関数は正解を c[0] に置くので、書き出す前に必ず ws_common.balance（uk_11p・uk_sats・us_sat・us_act・au_naplan・in_exam・br_enem は write_unit の直前に `_bal(unit["sets"], _rnd.Random("pos:" + slug))`、id・kr・tr は build の中）。新しい試験の生成スクリプトも同じにする（印刷は選択肢を並べかえないので、しないと答えがすべて A になる）

UK / 11+（グラマースクール入試）— country `uk`、subject `11-plus`（name「11+」、sort 6）、grade は試験の分野：`verbal-reasoning`（sort 1）・`non-verbal-reasoning`・`maths`・`english`。gs() は「11+ Verbal Reasoning」。
1 単元 = 1 つの問題形式で **1000 問（50 セット × 20 問、やさしい → 試験レベル）**。check.py はセットが 5 か 50 を受け付ける。unit.php は 10 セットを超えると（100 セット × 10 問）、セット番号を折りたたみ（.mx-big）にして、問題は 1 つの箱（data-player）で解く（ws.js の bindPlayer が #setN で入れかえる）。10問チャレンジは 100 セットから均等に出す。
生成は `python3 tools/uk_11p.py verbal-reasoning [slug|番号]`（seed は 700000 + 10000 × 分野 + sort）。共通部品は `tools/uk_11p.py`（Gen.sets([(重み, maker(R, lv))])：lv は 0〜1（セット 1〜50）、問題文＋正解で重複を落とす、rude() でランダムな文字列・暗号が失礼な語にならないようにする。セット名は Starter・Core・Stretch・Challenge・Exam level）。
domain は問題のまとまり（DOM：Sequences・Codes・Letter patterns・Number logic）、standard_code は「11+ Verbal Reasoning: Letter Series」、standard_url はなし。
Verbal Reasoning（`tools/uk_11p_vr.py`）: letter-series number-series letter-codes number-codes letter-analogies number-connections letters-for-numbers complete-the-sum alphabet-positions ✓
語の形式（`tools/uk_11p_vr2.py`、sort 10〜19）: hidden-words missing-letter move-a-letter compound-words synonyms antonyms odd-two-out word-analogies missing-three-letters word-ladders ✓
語のデータ：`tools/uk_11p_lex.py`（VALID＝hunspell en_US の語幹＋wordfreq zipf ≥ 2.5（人名は除く）で「答えが1つだけ」かを調べる、common(n, z) は答えに使える語、BAD・JUNK・american() で子どもに不向きな語・略語・米国式を落とす、badspan() はランダムな文字列用）、`tools/uk_11p_vr2data.py`（手で作った SYN・ANT・CAT（同じ語を2つのグループに入れない）・REL（類推）・COMP（複合語））。答えは uk_11p_vr2.KID（子どもの語）から
Non-verbal Reasoning（`tools/uk_11p_nvr.py`：series odd-one-out analogies similarities complete-the-grid、`uk_11p_nvr2.py`：reflections rotations codes cube-nets fold-and-punch）✓
図の部品は `tools/uk_11p_nvrg.py`（100 × 100 のセルに図形を部品（P 多角形・C 円・L 線・D 点線）で置き、turn・flip で正確に回す・裏返す。same() は許容誤差つきで「同じ絵か」を調べる（対称な図形の誤答の重なりを防ぐ）。board() は行ごとのセルとラベルを1つの SVG（class='nv'、data-pf='xl'、qfig の中。ws.css で最大 600px）にする。座標は整数、多角形は短い path で、1単元 1.4〜2.5MB）。
図の問題は Gen の重複判定に it["key"]（絵の中身）を使う（uk_11p.Gen が pop する）。選択肢 A〜D は画面でも印刷でも順番どおり（print.php の label_order）。
odd-one-out・similarities は「3 対 1 に分かれる性質」がほかにないか odd_candidates で確かめる。cube-nets は 35 の hexomino を折って 11 の展開図を見つけ、面の記号は回しても同じもの（立体の向きは cross(前, 右) = 上 で判定）
Maths（`tools/uk_11p_ma.py`：arithmetic place-value-and-rounding number-properties fractions decimals-and-percentages ratio-and-proportion、`uk_11p_ma2.py`：algebra sequences word-problems measures-and-time area-perimeter-and-volume angles-and-shapes data-and-probability）✓
数は ma.f（1,000 区切り、負は −）、お金は ma.gb（£12・£12.50、1 ポンド未満は 45p）、分数は ma.fr。誤答はよくある間違い（BIDMAS を左から、分母どうしを足す、1 時間を 100 分など）。単数・複数（1 minute、1 day）に注意（check.py が見る）
English（`tools/uk_11p_en.py`：spelling punctuation grammar word-classes、`uk_11p_en2.py`：homophones prefixes-and-suffixes figurative-language、`uk_11p_en3.py`：comprehension-fiction comprehension-non-fiction）✓
spelling の誤答は mis()（二重子音・ie/ei・語尾・最初の母音より後の母音・本当の黙字）で作り、uk_11p_lex.valid で本物の語を落とす。選択肢が大文字小文字だけ違う問題（capital letters・it's）は mcq(…, cs=True)。読解は短い文章を部品から組み立て（lost_story・contest_story・pet_story、notice・leaflet・letter・instructions）、1 問ずつ文章を q に入れる（.pas）。気持ちの問題の誤答は紛らわしい語（proud と thrilled など）を入れない
UK 11+ は Verbal Reasoning・Non-verbal Reasoning・Maths・English の 4 分野（51 単元）で完了

UK / KS2 SATs（Year 6 の national curriculum tests。STA の test framework に合わせた練習）— country `uk`、subject `ks2-sats`（name「KS2 SATs」、sort 7）、grade は試験：`arithmetic`（Paper 1、sort 1）・`maths-reasoning`（Papers 2・3）・`reading`・`grammar-punctuation-and-spelling`。gs() は「KS2 SATs Arithmetic」、is_exam_subject に ks2-sats（1000 問・試験までの段階）。
1 単元 = 1 つの問題形式で 1000 問（uk_11p.Gen：50 セット × 20 問）。生成は `python3 tools/uk_sats.py arithmetic [slug|番号]`（seed は 780000 + 10000 × paper + sort）、単元は uk_sats_ar（Arithmetic）・uk_sats_mr・uk_sats_mr2（Reasoning）・uk_sats_rd（Reading）・uk_sats_gps・uk_sats_gps2（GPS）の UNITS = [(slug, sort, fn, domain)]。standard_code は「KS2 SATs Arithmetic: Long Division」、standard_url は GOV.UK の KS2 test framework。
Arithmetic の誤答は筆算のよくある間違い（繰り上がりの書き忘れ smul・no_carry_add、小さい数から大きい数を引く abs_sub、商の 0 の書き忘れ、分母どうしを足す、左から計算する）。ds() は正確な小数（1,000 区切り）、dp() は小数の桁数（割り切れないと 99）。Reasoning は新しい SATs 形式の問題と 11+ の問題関数（grab(unit_fn, keep=, avoid=) で KS2 の範囲だけ）を混ぜる
Arithmetic: addition-and-subtraction multiplying-and-dividing-by-10-100-and-1000 short-multiplication long-multiplication short-division long-division order-of-operations-squares-and-cubes adding-and-subtracting-fractions multiplying-and-dividing-fractions fractions-and-percentages-of-amounts decimal-calculations ✓
Maths Reasoning（uk_sats_mr：1–6、uk_sats_mr2：7–12。図は uk_sats_mr2 の rect_svg（L 字）・tri_svg・grid_svg（4 象限）・line_svg、sci_common の bar_chart・pie、時刻表と二元表は sn-table。図だけ違う問題は it["key"] にデータを入れる）: place-value-rounding-and-negative-numbers factors-multiples-and-primes fractions-decimals-and-percentages ratio-and-proportion algebra problem-solving measures-and-conversions perimeter-area-and-volume angles properties-of-shapes position-and-direction statistics ✓
Reading（uk_sats_rd、content domain 2a〜2h に 1 単元ずつ。文章は部品から組み立てる：explore_story（場所の tag b/a/o/c で合う語・比喩・結末だけを使う WHERE、結末は物の種類 INSIDE/ALL）・event_story・info_text（イギリスの動物 8 種の正しい事実）・diary・poem（自作の 4 編）。maker(dom) は名前を N にした問題文ごとに 160 問まで（予測は答えも含めて））: word-meanings-in-context retrieving-information summarising-main-ideas making-inferences predicting-what-happens-next structure-and-presentation language-for-effect comparing-within-a-text ✓
Grammar, Punctuation and Spelling（uk_sats_gps：1–11、uk_sats_gps2：12–15。`tools/uk_sats_harvest.py` の harvest(mod, fn) で UK English Year 1–6 の単元の問題関数を（その単元の R を Gen の R に差し替えて）使い、gmakers(11+ の単元) で 11+ English の問題関数を名前で取り出す。H(mod, fn, 重み, lo=, hi=) は学年の低い単元を前半のセットだけに。新しい問題（st_new・cl_new・ph_new・form_new・col_new・ic_new・ap_new・vocab_new）は選択肢が問題文にないので、選択肢の組を it["key"] に入れて重複判定する）: word-classes sentence-types clauses-and-conjunctions phrases-adverbials-subject-and-object verb-tenses passive-voice-and-modal-verbs standard-english-and-formality capital-letters-full-stops-and-commas apostrophes inverted-commas colons-semi-colons-dashes-and-hyphens prefixes-suffixes-and-word-families synonyms-and-antonyms spelling homophones-and-confused-words ✓
UK / KS2 SATs は Arithmetic・Maths Reasoning・Reading・GPS の 4 試験（46 単元）で完了

US / SAT（Digital SAT、College Board。練習問題はすべて自作）— country `us`、subject `sat`（name「SAT」、sort 5）、grade は試験のセクション：`math`（sort 1）・`reading-and-writing`（sort 2）。gs() は「SAT Math」、is_exam_subject に sat（1000 問・試験までの段階）。
1 単元 = College Board の 1 skill で 1000 問（uk_11p.Gen：50 セット × 20 問）。生成は `python3 tools/us_sat.py math [slug|番号]`（seed は 790000 + 10000 × section + sort）、共通部品は `tools/us_sat_h.py`（N（整数・分数・負は −）・D（正確な小数）・E（多項式の項）・poly・lin・money・QN（数の答え、近い数で誤答を補う）・grid_plot・tbl）。
standard_code は「SAT Math: Linear functions」（College Board の skill 名）、domain は Algebra／Advanced Math／Problem-Solving and Data Analysis／Geometry and Trigonometry、standard_url は satsuite の What's on the Test。アメリカ式の綴り（GB で colour・metre などを止める）
Math（us_sat_alg：1–8、us_sat_ps：9–15、us_sat_geo：16–19）: linear-equations-in-one-variable linear-functions linear-equations-in-two-variables systems-of-two-linear-equations linear-inequalities equivalent-expressions nonlinear-equations-and-systems nonlinear-functions ratios-rates-proportions-and-units percentages one-variable-data two-variable-data-and-scatterplots probability-and-conditional-probability inference-from-sample-statistics evaluating-statistical-claims area-and-volume lines-angles-and-triangles right-triangles-and-trigonometry circles ✓
Reading and Writing（us_sat_rw：1–4・6–8、us_sat_rw2：5・9–11。研究の短い文章は `tools/us_sat_rw_bank.py` の REC（24 件。架空の研究者で、bg・hyp・meth・find・impl・sup・weak・contra・old・main・over・inf・infw から問題を組み立てる）、文法・つなぎ言葉・語彙は us_sat_rw2 の PAIRS・LISTS・APPOS・AGREE・DANGLE・TPAIRS（100）・WIC（100）。空欄は「______」）: central-ideas-and-details command-of-evidence-textual command-of-evidence-quantitative inferences words-in-context text-structure-and-purpose cross-text-connections rhetorical-synthesis transitions boundaries form-structure-and-sense ✓
US / SAT は Math 19・Reading and Writing 11 の 30 単元で完了。研究の文章は REC 100 件（us_sat_rw_bank.py に bank2 の REC2・bank3 の REC3 を足した。同じ話題を 2 つ作らない：他の記録の文が誤答になるため）、TPAIRS 約 200・WIC 約 200（TPAIRS2・WIC2）。さらに増やすと同じ文章のくり返しが減る。REC の文で研究者と取り違える代名詞（she・her）を使わない（人名を書く）

US / ACT（enhanced ACT、2025 年から。English 50 問・Math 45 問・Reading 36 問・Science 40 問（任意）、選択肢は 4 つ）— country `us`、subject `act`（name「ACT」、sort 6）、grade は試験：`english`（sort 1）・`math`・`reading`・`science`。is_exam_subject に act。
1 単元 = 1000 問（uk_11p.Gen）。生成は `python3 tools/us_act.py math [slug|番号]`（seed は 800000 + 10000 × section + sort）、単元は us_act_en（English）・us_act_ma・us_act_ma2（Math）・us_act_rd（Reading）・us_act_sci（Science）の UNITS = [(slug, sort, fn, domain, skill)]。
SAT の問題関数（us_sat_alg・ps・geo・rw・rw2、us_sat_rw_bank の REC）を混ぜて使う。make は GB（英国式）と SAT・College Board の語が残ると止まる。standard_code は「ACT Math: Trigonometry」、domain は ACT の reporting category。
English は ACT と同じ形（下線と NO CHANGE）：act(q, ans, wrongs, e, R) が SAT 形式（______）の問題を下線つきにし、3 割は正しい語を下線に出して答えを NO CHANGE にする（nc(maker) で SAT の問題関数を包む）。bank_maker の行は (___ の文, 答え, [誤答], 解説)、{n}・{p}・{h} は名前と代名詞。
Reading は REC から 6 文の文章（bg・old・hyp・meth・find・impl、`<span class='pas'>`）を作る。Science は CTX（16 の実験：変数・単位・値・傾き）から式でそろった表とグラフを作り、比較は Sample A・B（実在の物質の性質を作らない）。VIEWS は 2 つの説明の対立（12 話題）
English: punctuation usage sentence-structure transitions concision-and-word-choice organization-and-development ✓／Math: number-and-quantity complex-numbers-and-matrices linear-equations-and-inequalities systems-and-expressions quadratics-and-polynomials functions exponentials-and-logarithms sequences-and-series plane-geometry coordinate-geometry trigonometry statistics-and-probability ratios-percentages-and-rates ✓／Reading: key-ideas-and-details inferences-and-authors-view craft-and-structure integration-of-knowledge-and-ideas ✓／Science: interpretation-of-data scientific-investigation conflicting-viewpoints predictions-and-experimental-results ✓（27 単元）
AU / NAPLAN（Years 3・5・7・9 の全国テスト。Writing は記述なので入れない）— country `au`、subject `naplan`（name「NAPLAN」、sort 5）、grade は試験：`numeracy`（sort 1）・`reading`・`conventions-of-language`。is_exam_subject に naplan。
生成は `python3 tools/au_naplan.py numeracy [slug|番号] [--dry]`（seed は 820000 + 10000 × test + sort）。KS2 SATs の単元（uk_sats_ar・mr・mr2・rd・gps・gps2）をそのまま使い、NGen（uk_11p.Gen を包む）が問題を作った時点でオーストラリア式に直す（conv：$・c、4536・12 345、mL・L、9:30 am、quotation marks、Standard Australian English、eraser・chips・footpath・truck、miles → kilometres（数のないとき））。
ヤードポンド法・1p/2p・VAT・英国の語（LEAK）が残る問題は捨てて作り直す。単元の文に残ると書かない（BAD に出る：FIX（元の slug ごとの正規表現）で直す）。Reading は au_naplan_rd.patch() で情報文をオーストラリアの動物 8 種（echidna・koala・platypus・kookaburra・wombat・little penguin・flying-fox・green turtle、事実は正確に）、日記の行き先を AU に。
NAPLAN だけの単元は `tools/au_naplan_nu.py`（chance・money-and-financial-maths（5c 単位の現金の丸め、GST 10 %、単利）・time-and-timetables（12/24 時間、時刻表、日付、時差）・equations-indices-and-expressions（Year 7–9））。RENAME：inverted-commas → quotation-marks、standard-english-and-formality → standard-australian-english-and-formality。uk_sats_* を直したら au_naplan.py も実行する
Numeracy 27・Reading 8・Conventions of Language 15（50 単元）✓
IN / JEE Main・NEET (UG)（NTA の全国入試。JEE Main は Physics・Chemistry・Mathematics、NEET は Physics・Chemistry・Biology）— country `in`、subject `jee-main`（name「JEE Main」、sort 5）・`neet`（name「NEET」、sort 6）、grade は科目：`physics`（sort 1）・`chemistry`（2）・`mathematics`／`biology`（3）。is_exam_subject に jee-main・neet。
1 単元 = NTA シラバスの 1 unit で 1000 問。生成は `python3 tools/in_exam.py jee-main physics [slug|番号] [--dry]`（seed は 840000（JEE）・870000（NEET）+ 10000 × 科目 + sort。NEET の物理・化学は JEE と同じ単元を別の seed で）。単元は `tools/in_exam_units.py` の physics()・chemistry()・mathematics()・biology()（X(slug, dom, title, short, kb, ks, std, src, extra=, tw=)。レッスン・例題・よくある間違い・FAQ は src の NCERT の章から組み立てる）。
問題の元：Class 11–12 の数学（gen_in_maths_c11_*・c12_* を in_sr.U を横取りして spec を取り出す。tidy・mid_ok・in_common.make と同じ直し）と理科（in_s11p/c/b・in_s12p/c/b の UNITS の sets。in_sci.build と同じ直し）。章の 5 セットはやさしい → 難しいなので、試験のセットの段階に近い章のセットを多く出す（level_w）。
表（pairs の rows・OD の groups を maker の closure から取り出す）から試験形式の問題を作る：Match List I with List II、Which pair is (not) correctly matched、How many of the following are …（全体の約 30%、生物は 45%。tw で変える）。章の問題が少ない単元は自前の maker：`tools/in_exam_phys.py`（仕事とエネルギー・回転・重力・熱力学・気体分子運動論・振動と波・原子と原子核・論理回路と整流）、`in_exam_chem.py`（電子配置・量子数・光子・周期表の傾向・VSEPR と MO の結合次数・酸化数・当量・炭化水素・錯体）、`in_exam_math.py`（二項定理・数え上げ）。数は広く散らす（1 つの maker が数百問作れるように）。
EGen は maker ごとに分け前の約 2 倍まで（表の問題は合わせて share + 8% まで）しか出さない（行き詰まったら外す）。名前と代名詞を除いた問題文＋正解で重複を落とす。p-block 元素・実験の単元はまだない（NCERT 2023 で p-block が外れたため元がない）
IN / CBSE Class 10・12 board exam（CBSE 2025-26 の sample paper の形の練習）— country `in`、subject `cbse-class-10`（name「CBSE Class 10」、sort 7、grade mathematics・science・english）、`cbse-class-12`（予定：physics・chemistry・mathematics・biology）。is_exam_subject・cards.kind・grade_standard・subject_standard に足した。
生成は `python3 tools/cbse_exam.py cbse-class-10 science [slug|番号] [--dry]`（seed は 1800000（Class 10）・1850000（Class 12）+ 10000 × 科目 + sort、in_exam.EGen。--dry で種類ごとの数、CBDUMP=フォルダで JSON）。単元は `tools/cbse_units.py`（maths10 は gen_in_maths_c10_* の問題関数（m10）、science10 は in_sci10 の単元（s10）、english10 は cbse_en10.UNITS（("fn", [(重み, maker)])））。
CBSE 形式の問題：Assertion–Reason（4 つの決まった選択肢）、(i)〜(iv) の statement（正しいものの組・数・1 つだけ正しい／誤り、長さをそろえる）、Match List I with List II、Which pair is (not) correctly matched（長さをそろえた pair_maker）、How many of the following、case-based passage。章ごとのデータは `tools/cbse_m10.py`・`cbse_s10.py`（AR・TF・ROWS・GROUPS・BANK・OWN の計算問題）。
English は `tools/cbse_e10.py`（時制のエンジン tense_fill・tense_name・tense_error、主述の一致 sva、modals、reported speech、determiners、editing・omission・jumbled、読解：survey・notice・narrative・vocab）と en_core＋英語の言語パック `tools/en_en.py`（en_core の名前・町はインドのものに差し替える。efix で西洋の名前・£ を直す）
Class 10: Mathematics 14・Science 13・English 8（35 単元）✓
Class 12（`python3 tools/cbse_exam.py cbse-class-12 physics`。cbse_units の sci12（in_s12p/c/b の単元、in_exam.sci_makers）・maths12（gen_in_maths_c12_*、in_exam.maths_makers））。データは `tools/cbse_d12.py`（物理・化学・生物の AR・TF・OWN、bohr・em_wave・magnet・nucleus・semi など）、`tools/cbse_org.py`（化学：IUPAC 名と構造式・モル質量・d ブロックの電子配置と磁気モーメント・錯体の酸化数と配位数、生物：DNA の相補鎖・Chargaff・遺伝の比・生態の 10% 則など）、`tools/cbse_m12.py`（数学の AR・TF、関係の数え上げ rel・面積 area）。数学は SHARE 0.12（ST を減らす）
Class 12: Physics 14・Chemistry 10・Mathematics 13・Biology 13（50 単元）✓

NG / WAEC・JAMB（WAEC WASSCE の objective papers と JAMB UTME の練習。分野ごとの選択式）— country `ng`、subject `waec`（name「WAEC」、sort 5、grade mathematics・english-language・biology・chemistry・physics）と `jamb`（name「JAMB」、sort 6、grade use-of-english・mathematics・physics・chemistry・biology）。is_exam_subject・grade_standard・subject_standard・cards.kind に足した。
生成は `python3 tools/ng_exam.py waec mathematics [slug|番号] [--dry]`（seed は 1900000（waec）・1950000（jamb）+ 1000 × 科目 + sort。--dry で NGDUMP=フォルダ）。数学・理科は NG の SSS（と JSS）の単元を sandbox（/tmp/claude-0/ng_sb、tools は symlink）で random の seed をずらして何十回も動かし（run_shift.py、OFF は "ng<k>"、WAEC と JAMB は k が 100 ずれる）、出た問題を名前を隠した問題文＋正解で重複なしに集める（pool。変種は VAR にためる）。arrange が 50 セットのやさしい → 難しいに元の単元の 5 セットの段階を合わせて並べる。
単元は `tools/ng_exam_units.py`（U(slug, dom, title, kb, ks, std, src)、src は m(学年, sort…)（数学 ng_sN.py）・s(学年, slug…)（gen_ng_science_<sssN|jssN>_*）。数学・理科の本文と FAQ は最初の元の単元から）。英語は `tools/ng_exam_en.py`（fn makers を fshare 1.0 で：11+ English・verbal reasoning の単元の makers（cap() で取り出す。「Find two words」は 25% に）、CBSE の文法エンジン cbse_e10（ナイジェリアの名前・町・₦ に差し替え）、en_core、WordNet から作った WAEC 形式の同義語・反意語 lex_syn・lex_ant（`tools/ng_lex.json`、作り直しは `python3 tools/build_ng_lex.py`。nltk と wordnet が要る：NLTK_ALLOW_PROXIED_URLOPEN=1 で nltk.download。例文つきは下線、接頭辞の反意語は誤答も同じ接頭辞））。
問題の少ない元の単元は 1 単元に 3〜4 つの元を入れる（coordination-and-homeostasis は JSS の organ systems と human reproduction も）
WAEC: Mathematics 15・English Language 9・Biology 6・Chemistry 6・Physics 6、JAMB: Use of English 9・Mathematics 14・Physics 6・Chemistry 6・Biology 6（83 単元）✓

VN / Thi tốt nghiệp THPT・Thi vào lớp 10（Bộ GD&ĐT の THPT 卒業試験（Chương trình GDPT 2018 の 2025 年からの形：Phần I 4 択・Phần II Đúng/Sai）と lớp 10 の入試の分野ごとの選択式）— country `vn`、subject `thpt`（name「Thi tốt nghiệp THPT」、sort 6、grade toan・tieng-anh・vat-li・hoa-hoc・sinh-hoc・tin-hoc）と `vao-lop-10`（name「Thi vào lớp 10」、sort 7、grade toan・tieng-anh）。is_exam_subject・grade_standard・subject_standard・cards.kind、core.php の $J['vi'] に tierExam・ex_*、exam_set_title に vi。
生成は `python3 tools/vn_exam.py thpt vat-li [slug|番号 …] [--dry]`（seed は 1100000（thpt）・1150000（vao-lop-10）+ 1000 × 科目 + sort、in_exam.EGen。2 つ以上の単元は 1 つずつ別のプロセスで動かす（元の生成スクリプトの状態が残るため）。--dry で VNDUMP=フォルダ）。単元は `tools/vn_exam_units.py` の U(slug, dom, title, short, kb, ks, std, what, src)、src は m(lớp, slug…)（vn_lN の単元、vn_common.R を EGen の R に）・s(lớp, slug…)（vn_sci）・i(lớp, slug…)（vn_inf）・e(lớp, slug…)（en_vi_lop_N）・x(重み, 名前…)（自前）。
理科・tin học は元の単元の問題が少ないので、下の学年の単元と自前の計算 `tools/vn_exam_calc.py`（p_* 物理（g = 10）、c_* 化学（Vm = 24,79 L/mol）、b_* 生物（DNA・細胞分裂・交配の比・生態）、t_* 数学（組合せ・三角方程式・ピタゴラス・指数対数・空間図形））を足す。TF の表から THPT Phần II 形式の「Đ/S の組を選ぶ」「正しい文はいくつ」を作り（share 0.07 で 150 問まで）、「Cặp nào sau đây đúng/sai?」は 150 問まで。和集合のような長い集合の答えは _near_sets が近い集合の誤答に替える。title ≤ 60、ks ≤ 150、本文に lớp N・SGK・Kết nối tri thức が残ると BAD
THPT Toán 15・Tiếng Anh 7・Vật lí 7・Hóa học 7・Sinh học 4・Tin học 5、Vào lớp 10 Toán 7・Tiếng Anh 5（57 単元）✓
UK / GCSE（England の GCSE の練習。DfE の subject content に沿った分野ごとの選択式。実際は記述式もある）— country `uk`、subject `gcse`（name「GCSE」、sort 5）、grade は科目：`mathematics`・`biology`・`chemistry`・`physics`・`english-language`・`computer-science`。is_exam_subject・grade_standard・subject_standard・cards.kind に gcse。
生成は `python3 tools/uk_gcse_exam.py mathematics [slug|番号 …] [--dry]`（seed は 2000000 + 1000 × 科目 + sort。--dry で GCDUMP=フォルダ）。ng_exam と同じ作り：UK の Year 7–12 の単元（gen_uk_maths_y*、gen_uk_science_y*、uk_eng.py、uk_cs.py）を sandbox（/tmp/claude-0/uk_gcse_sb）で seed をずらして何十回も動かし、名前を隠した問題文＋正解で重複なしに集め、50 セットに元の段階で並べる。
単元は `tools/uk_gcse_exam_units.py`（U(slug, dom, title, kb, ks, std, src, own=)、src は M・C・E・P(学年, slug…)）。元の単元が少ないところは `tools/uk_gcse_own.py` の自前の問題（own="organic"：有機の式・名前・Mr・クラッキング・燃焼・鎖の長さ・エステル・高分子、own="architecture:450"：容量・転送時間・クロック・CPU の部品・記憶装置）。
LEAK（Year N・KS・A level・SATs・11+）の問題は落とし、本文は BODY_FIX で GCSE に。SING で「1 minutes」を直す。誤答は tools/distractors/uk_gcse.json（同じ答えの他国の単元にも当たる）。元の生成スクリプトを直したら /tmp/claude-0/uk_gcse_sb/var/<教科>/<学年>/<slug> を消して作り直す
Mathematics 18・Biology 7・Chemistry 8・Physics 8・English Language 7・Computer Science 7（55 単元）✓
SG / PSLE（Primary School Leaving Examination の練習。MOE の primary syllabus に沿った分野ごとの選択式）— country `sg`、subject `psle`（name「PSLE」、sort 5）、grade は paper：`mathematics`・`science`・`english-language`。is_exam_subject・gs()（PSLE Mathematics）・grade_standard・subject_standard・cards.kind に psle と o-level（予定）。
生成は `python3 tools/sg_exam.py psle mathematics [slug|番号] [--dry]`（seed は 2600000（psle）・2700000（o-level）+ 1000 × paper + sort。--dry で SGDUMP=フォルダ）。uk_gcse_exam の sandbox（/tmp/claude-0/sg_exam_sb）で SG の単元を seed をずらして集める。run_shift は random.seed（モジュールの関数）も差し替える（SG 小学の生成スクリプトはそれで seed を固定していた）。それでも SG 小学の算数の多くは固定の問題（1 単元 100 問）なので、
AU NAPLAN の単元（source ("naplan", test, slug, keep)。keep は残す問題の正規表現、「!…」は落とす）を sgify（9:30 am → 9.30 am、14:30 → 1430、mL → ml、L → ℓ、45c → 45¢、column graph → bar graph。オーストラリアの地名・GST・季節の問題は落とす）して足し、`tools/sg_exam_own.py` の自前の問題（circles・algebra・volume・fractions（分数の文章題：残りの何分の何、before-after））を own="circles:1150" のように足す。単元は `tools/sg_exam_units.py`、catalog は `python3 tools/sg_exam_catalog.py`、長い正解の誤答は tools/distractors/sg_exam.json（選択肢を問題文に並べる問題は置き換わらない）
Mathematics 16・Science 12・English Language 7（35 単元）✓
SG / O-Level（Singapore-Cambridge GCE O-Level の練習。subject `o-level`（name「O-Level」、sort 6）、grade は paper：mathematics（4052）・additional-mathematics（4049）・physics（6091）・chemistry（6092）・biology（6093）・english-language（1184）・computing（7155））— `python3 tools/sg_exam.py o-level physics [slug|番号] [--dry]`（seed は 2700000 + 1000 × paper + sort）。
元は SG Secondary 1–4・JC の単元（SM・SC・SE・CS・JC）。足りない分は UK の単元（UKAL(slug)＝gen_uk_maths_y12_*、UKS(year, slug)＝uk science、UKC(year, slug)＝uk computing。ukconv で £・UK の語の問題を落とし、英国の名前を SG の名前に、a/an を直す）。ソースの 4 つ目に正規表現を書くとその問題だけ使う。Additional Mathematics の binomial は自前（sg_exam_own の bi_*、own="binomial:400"）
Mathematics 17・Additional Mathematics 10・Physics 8・Chemistry 9・Biology 9・English Language 6・Computing 8（67 単元）✓
UK / A level（England の A level の練習。DfE の GCE AS and A level subject content に沿った分野ごとの選択式。実際は記述式もある）— country `uk`、subject `a-level`（name「A level」、sort 8）、grade は科目：`mathematics`・`biology`・`chemistry`・`physics`・`computer-science`。is_exam_subject・gs()（A level Mathematics）・grade_standard・subject_standard・cards.kind に a-level。
生成は `python3 tools/uk_alevel_exam.py mathematics [slug|番号 …] [--dry]`（seed は 2800000 + 1000 × 科目 + sort。--dry で ALDUMP=フォルダ）。uk_gcse_exam のエンジン（sandbox /tmp/claude-0/uk_gcse_sb）を使い、変種の番号を +500 して GCSE と別の問題にする。単元は `tools/uk_alevel_exam_units.py`（M・C・P は UK Year 10–13、A(year)＝gen_au_science_y11/12、I(class)＝gen_in_science_c11/12、AM＝au_senior.py、SJ＝sg_jc.py、IM＝gen_in_maths_c11）。
UK の Year 12–13 の単元は銀行の問題が多く seed をずらしても増えないので、AU senior・IN Class 11–12・SG JC の単元を足す。ok_item が外国の名前を英国の名前に、mol/L・mL・L を mol dm⁻³・cm³・dm³ に直し、Australia・India・₹・$・Singapore（FOREIGN）と NCERT だけの人名反応・Kjeldahl（NOT_AL）の問題を落とす（bare の mL は Q = mL があるので直さない）。
自前の問題は `tools/uk_alevel_exam_own.py`（uk_gcse_own.MAKERS に足す。inorganic：ハロゲンの置換・ハロゲン化銀・Group 2/7 の傾向・Group 2 と水、tm：錯イオンの色・NaOH の沈殿・KMnO₄ 滴定・形と配位数、organic2：NMR・官能基の検査・光学異性体。in_exam_chem・cbse_org の問題関数も）。**tools/uk_alevel_own.py は A level の単元の自前の問題（別物）なので上書きしない**。catalog は `python3 tools/uk_alevel_exam_catalog.py`
Mathematics 24・Biology 8・Chemistry 9・Physics 9・Computer Science 8（58 単元）✓

AU / HSC（NSW Higher School Certificate の練習。NESA Stage 6 syllabus の topic・module ごとの選択式。実際は記述式もある）— country `au`、subject `hsc`（name「HSC」、sort 6）、grade は course：`mathematics-standard-2`・`mathematics-advanced`・`mathematics-extension-1`・`mathematics-extension-2`・`biology`・`chemistry`・`physics`・`earth-and-environmental-science`。is_exam_subject・gs()（HSC Mathematics Advanced）・grade_standard・subject_standard・cards.kind に hsc。
生成は `python3 tools/au_hsc_exam.py mathematics-advanced [slug|番号 …] [--dry]`（seed は 2900000 + 1000 × course + sort、変種は k + 800 で GCSE・A level と別。--dry で HSCDUMP=フォルダ）。uk_gcse_exam のエンジン（sandbox /tmp/claude-0/uk_gcse_sb）。単元は `tools/au_hsc_exam_units.py`（AU senior・AU Year 7–10・UK Year 8–13・IN Class 11–12・SG JC・US Precalculus/Algebra 2・BC・ZA・PH の単元。("gen", "script.py 引数", "国/教科/学年/slug") で任意の生成スクリプトを足せる）。
ok_item が名前を AU に、£→$、mol dm⁻³→mol L⁻¹、dm³→L、化学・生物は cm³→mL、ml→mL、5 けた以上は 12 345、数学は pupils→students・Quadrant II→the second quadrant・csc→cosec、タグの外だけ center→centre・counterclockwise→anticlockwise。他国の地名・制度・ヤードポンド法・RTP/STP・NCERT の人名反応・仮説検定・integrating factor（HSC にない）・物理の capacitor／Young modulus の問題は落とす。
自前の問題は `tools/au_hsc_exam_own.py`（finance：単利・複利・現在価値・減価償却・年金・ローン・クレジットカード・配当利回り・インフレ・等差等比の給料、networks：次数・Euler・Dijkstra・Kruskal・critical path（SVG のネットワーク図と活動表）、trigid：2 倍角・複合角の厳密値・R sin(x + α)・一般解・t-formula・三角方程式）。networks の単元は元の単元がないので本文と FAQ は units の NET_TEXT。catalog は `python3 tools/au_hsc_exam_catalog.py`
Mathematics Standard 2 11・Advanced 13・Extension 1 10・Extension 2 6・Biology 8・Chemistry 8・Physics 8・Earth and Environmental Science 8（72 単元）✓
AU / VCE（Victorian Certificate of Education の練習。VCAA の study design の area of study ごとの選択式。実際は記述式もある）— country `au`、subject `vce`（name「VCE」、sort 7）、grade は study：`general-mathematics`・`mathematical-methods`・`specialist-mathematics`・`biology`・`chemistry`・`physics`。is_exam_subject・gs()（VCE Mathematical Methods）・grade_standard・subject_standard・cards.kind に vce。
生成は `python3 tools/au_vce_exam.py mathematical-methods [slug|番号 …] [--dry]`（seed は 3100000 + 1000 × study + sort、変種は k + 1100 で HSC と別。--dry で VCEDUMP=フォルダ）。au_hsc_exam を import して同じエンジン・同じオーストラリア式の直し（fix・ok_item）を使う。単元は `tools/au_vce_exam_units.py`（HSC の U と源の部品を使う）、自前の問題は `tools/au_vce_exam_own.py`（recursion：漸化式・減価償却・ローン・年金・実効金利、timeseries：移動平均・季節指数・トレンド、matrices：次数・積・行列式と逆行列・推移行列・通信行列、regression：残差・傾きと切片・r²・外挿、proportion：p̂・標準誤差・95% 信頼区間。vfinance・vnetworks・vtrigid・vorganic・vorganic2・vinorganic は HSC の問題関数を別の seed で）。time-series・networks の単元は元の単元がないので本文と FAQ は units の TS_TEXT・NET_TEXT。Specialist の statistical-inference だけ仮説検定の問題を残す（NOT_INF）。
au_hsc_exam.fix：4 けたのカンマを外す（1,251 → 1251）、Quadrants III and IV → the third and fourth quadrants、文頭は The、数学（study 名に mathematics を含む）は cosec。数学以外は learner と小数のコンマ（南アの問題）を落とす。catalog は `python3 tools/au_vce_exam_catalog.py`
General Mathematics 7・Mathematical Methods 11・Specialist Mathematics 9・Biology 9・Chemistry 9・Physics 9（54 単元）✓

AU / QCE・WACE（Queensland Certificate of Education と Western Australian Certificate of Education（ATAR）の練習。QCAA の syllabus・SCSA の ATAR course の Unit・Topic ごとの選択式）— country `au`、subject `qce`（name「QCE」、sort 8）・`wace`（name「WACE」、sort 9）。grade は QCE が general-mathematics・mathematical-methods・specialist-mathematics・biology・chemistry・physics・earth-and-environmental-science、WACE が mathematics-applications・mathematics-methods・mathematics-specialist と同じ理科 4 科目。is_exam_subject・gs()・grade_standard・subject_standard・cards.kind に qce・wace。
生成は `python3 tools/au_state_exam.py qce|wace mathematical-methods [slug|番号 …] [--dry]`（seed は 3200000（QCE）・3300000（WACE）+ 1000 × course + sort、変種は k + 1400・k + 1700。au_vce_exam と同じ作りで、自前の問題は q_・w_ の名前で別の seed）。単元は `tools/au_state_exam_units.py`（X(where "v"|"h", course, slug, 新しい slug, Unit 名, title, std, kb=, ks=, add=, own=) で VCE・HSC の単元の源を使い、State の Unit に並べ直す。EES は HSC の 8 単元）。Earth geometry（緯度経度・大円と小円の距離・時差）は au_vce_exam_own の earthgeo。
uk_gcse_exam.pool は同じ源が 2 回書かれていても 1 回にする（並列で同じ変種を作ると空のファイルができるため）。catalog は `python3 tools/au_state_exam_catalog.py`
QCE: General Mathematics 12・Mathematical Methods 12・Specialist Mathematics 11・Biology 9・Chemistry 10・Physics 10・Earth and Environmental Science 8（72 単元）✓
WACE: Mathematics Applications 11・Mathematics Methods 11・Mathematics Specialist 12・Biology 11・Chemistry 10・Physics 10・Earth and Environmental Science 8（73 単元）✓

CA-ON / EQAO（Ontario の州テスト EQAO の練習。Grade 3・6 の Reading・Writing・Mathematics、Grade 9 Assessment of Mathematics、OSSLT（Grade 10 Literacy Test）の分野ごとの選択式）— country `ca-on`、subject `eqao`（name「EQAO」、sort 6）、grade は assessment：`grade-3-reading`・`grade-3-writing`・`grade-3-mathematics`・`grade-6-reading`・`grade-6-writing`・`grade-6-mathematics`・`grade-9-mathematics`・`osslt`。is_exam_subject・gs()（EQAO Grade 3 Reading）・grade_standard・subject_standard・cards.kind に eqao。
生成は `python3 tools/ca_eqao.py grade-6-mathematics [slug|番号 …] [--dry]`（seed は 3400000 + 1000 × assessment + sort、変種は k + 2000。--dry で EQDUMP=フォルダ）。uk_gcse_exam のエンジン。単元は `tools/ca_eqao_units.py`（M・B・US・A は Ontario・BC・US・AU の算数の単元：X(path, slug) がサイトの単元そのもの（100 問＋"more"）と生成スクリプト（gen_file が slug の入ったファイルを探す）の変種を足す。H は Grade 9（caon_hsm.py）、L は Ontario の Language・English（ca_eqao.py の ca_ela.py on grade-N slug）。
Ontario の算数の生成スクリプトの多くは手書きの 100 問なので、BC・US・AU の単元を足して 1000 問にする。ok_item が US・AU の綴りを Canadian に（ca_ela._SP）、数を 4536・12 345 に、45c → 45¢、$10 note → $10 bill。算数ではヤードポンド法・penny・sales tax・GST・豪州の地名の問題を落とす。
seed をずらすと止まらない生成スクリプト（gen_us_math_g3_mass_volume、gen_cabc_math_g6_volume）は使わない（G.TIMEOUT = 120 秒で打ち切り）。catalog は `python3 tools/ca_eqao_catalog.py`
Grade 3 Reading 5・Writing 4・Mathematics 9、Grade 6 Reading 6・Writing 5・Mathematics 11、Grade 9 Mathematics 9、OSSLT 6（55 単元）✓

CA-BC / FSA・Graduation Assessments（BC の州テスト。FSA（Foundation Skills Assessment）は Grade 4・7 の Reading・Writing・Numeracy、卒業要件の Graduation Numeracy Assessment（Grade 10）と Graduation Literacy Assessment 10・12）— country `ca-bc`、subject `fsa`（name「FSA」、sort 6、grade grade-4-reading・grade-4-writing・grade-4-numeracy・grade-7-reading・grade-7-writing・grade-7-numeracy）と `graduation-assessments`（name「Graduation Assessments」、sort 7、grade numeracy-10・literacy-10・literacy-12）。is_exam_subject・gs()（FSA Grade 4 Reading、BC Graduation Numeracy Assessment）・grade_standard・subject_standard・cards.kind。
生成は `python3 tools/ca_bc_exam.py grade-7-numeracy [slug|番号 …] [--dry]`（seed は 3500000 + 1000 × assessment + sort）。ca_eqao.py のエンジン（CONF で units・country・seed・tag を切り替え。units モジュールに SECT・ORDER・label()・subject()・units()）。単元は `tools/ca_bc_exam_units.py`（B・BH（cabc_hsm.py の高校の科目）・O・OH・US・A は算数、L は BC の English Language Arts（ca_ela.py bc grade-N、Grade 10–12 は cabc_ela_hs.py））。BC なので GST・PST は残し、HST・Ontario・EQAO の問題を落とす。catalog は `python3 tools/ca_bc_exam_catalog.py`
FSA: Grade 4 Reading 5・Writing 4・Numeracy 9、Grade 7 Reading 6・Writing 4・Numeracy 9、Graduation: Numeracy 6・Literacy 10 5・Literacy 12 4（52 単元）✓

US / AP（College Board の AP 科目の Course and Exam Description の unit ごとの選択式。実際は記述式もある）— country `us`、subject `ap`（name「AP」、sort 7）、grade は科目：`biology`・`chemistry`・`physics-1`・`environmental-science`・`calculus-ab`・`precalculus`・`statistics`。is_exam_subject・grade_standard・subject_standard・cards.kind に ap。
生成は `python3 tools/us_ap.py biology [slug|番号] [--dry]`（seed は 2100000 + 1000 × 科目 + sort。--dry で APDUMP=フォルダ）。uk_gcse_exam と同じ作り：US・UK・IN・CA・AU の高校の単元を sandbox（/tmp/claude-0/us_ap_sb）で seed をずらして集め（形ごとに上限 cap = 28）、50 セットに並べる。fx で米国式（M、mL、slope、torque、/ の単位、7 桁以上のカンマ）、LEAK（Year・GCSE・NCERT・£・₹・mol dm など）の問題は落とす、単元の drop で範囲外（limits の微分、differential equations の媒介変数）を落とす。
単元は `tools/us_ap_units.py`（U(slug, n, dom, title, kb, ks, std, src, own=[(数, maker)], text=, drop=)）、元が足りないところは `tools/us_ap_own.py` の自前の問題（回転・単振動・流体・大気と水の汚染・極限・関連変化率・微分方程式（diffeq・diffeq2）・積分の応用・統計の 9 単元）、本文は TEXT
Biology 8・Chemistry 9・Physics 1 8・Environmental Science 9・Calculus AB 8・Precalculus 8・Statistics 9（59 単元）✓
追加（2026-12-17）：Physics 2 7・Calculus BC 6（BC だけの内容：部分積分・部分分数・広義積分、Euler 法・ロジスティック、媒介変数・ベクトル、極座標、級数の収束判定、Taylor 級数）・Macroeconomics 6・Microeconomics 6 ✓（84 単元）。
自前の問題は `tools/us_ap_own2.py`（Calc BC の improper・by_parts・partial・euler・logistic・parametric・polar・series・taylor、Physics 2 の circuits2・optics2）と `tools/us_ap_econ.py`（経済の maker と TEXT。国・銀行・品物の文脈で問題文の形を増やす）。us_ap.own_items は us_ap_own → us_ap_own2 → us_ap_econ の MAKERS を探す。ok_item が数字の前のハイフンを − に直す。長い正解の誤答は tools/distractors/us_ap2.json。
Psychology 5 ✓（2024 CED の 5 unit。用語・例・研究者は `tools/us_ap_psych_data.py`、問題と本文は `us_ap_psych.py`（psy_terms{u}：定義・例・組み合わせ・仲間はずれ（REL で近いグループは外す）、psy_res{u}、psy_meth{u}：研究法、psy_stats{u}：記述統計）。単元を増やすときは用語の行を足す）。U.S. Government and Politics 5 ✓（2023 CED。用語・必修の文書と判例・抜粋は `tools/us_ap_gov_data.py`、問題は `us_ap_gov.py`（gov_terms{u}（us_ap_psych.term_maker を rows・gn・rel で使う）・gov_docs{u}・gov_scen{u}（判例の場面）・gov_quotes・gov_powers・gov_poll・gov_turnout・gov_ec・gov_budget）と us_adult_own の ss_*、US Social Studies の単元（src は "us/social-studies/us-government/slug@us_ss.py us-government"：script() は @ の後ろを空白で分けて slug を足す））。Human Geography 7 ✓（2019 CED。用語は `tools/us_ap_hug_data.py`、問題は `us_ap_hug.py`（hug_terms{u}、データの問題：scale・density・rates・dependency・ranksize・vonthunen・weber・sectors・hdi・farmtype・hearth・yield・jobs）と US Social Studies の world-geography・economics の単元、Unit 7 に us_ap_econ の opp_cost。human-geography のときだけ us_ap.LEAK から India・Australia を外す。英国式の語（tonnes など）は ph_sci_bad で落ちるので metric tons にする。地図の縮尺 1:62,500 は check.py が時刻（9:60）と誤認するので使わない）。U.S. History 9 ✓（CED の 9 period。データは `tools/us_ap_ush_data1.py`〜`data3.py`（T 用語・E 出来事と年・C 原因と結果（年つき）・P 人物・Q 抜粋（著作権の切れた文書と大統領演説だけ））、問題は `us_ap_ush.py`（ush_terms{p}：us_ap_psych.term_maker、ush_events{p}：前後・間・年代・同じ年代・並べかえ（誤答は時期が近く長さの近い出来事）、ush_cause{p}：結果と原因（誤答は年の上でありえないもの）、ush_people{p}、ush_period{p}、ush_quotes{p}）と US Social Studies の us-history の単元。出来事は「Event: …」の形にして年を問題文に書かない（4 けたの年にカンマが付くため）。us-history のときも LEAK から India・Indian を外す（Indian Removal Act など））。World History: Modern 9 ✓（CED の 9 unit。データは `tools/us_ap_wh_data1.py`〜`data3.py`（同じ形）、問題は `us_ap_wh.py`（us_ap_ush.py を別の名前で読みこみ、T・E・C・PP・Q・SPAN・label・WHOSE を差し替えて wh_terms{p} などを作る）と US Social Studies の world-history の単元。us_ap.HIST（us-history・world-history）のとき 1000〜1499 の数のカンマを外す（ph_sci.us が年に 1,337 のようなカンマを付けるため））。US / AP は 16 科目 119 単元
BR / ENEM（INEP の Matrizes de Referência。Matemática・Ciências da Natureza・Linguagens。Redação・Ciências Humanas はなし）— country `br`、subject `enem`（name「ENEM」、sort 6）、grade は área：`matematica`（sort 1）・`ciencias-da-natureza`（2）・`linguagens`（3）。is_exam_subject に enem、core.php の $J['pt-BR'] に tierExam・ex_*。
生成は `python3 tools/br_enem.py matematica [slug|番号] [--dry]`（seed は 880000 + 10000 × área + sort、エンジンは in_exam.EGen）。単元は `tools/br_enem_units.py` の U(slug, dom, title, short, kb, ks, std, src)、src は BR の単元（数学は gen_br_matematica_* を mix・unit を横取りして maker を取り出す、理科は br_sci の単元の sets、Linguagens は br_por の単元）。本文は最初の元の単元、FAQ は元の単元から BNCC・コード・学年の行を除いて集める。standard_code は「ENEM Matemática: Funções」
Matemática 16・Ciências da Natureza 11・Linguagens 6（33 単元）✓
KR / 수능（대학수학능력시험。2028학년도 수능부터 2022 개정 교육과정：국어・수학（대수・미적분Ⅰ・확률과 통계）・영어は選択なし、탐구は통합과학。한국사・통합사회はなし）— country `kr`、subject `suneung`（name「수능」、sort 5）、grade は영역：`korean`（sort 1）・`math`・`english`・`integrated-science`。is_exam_subject に suneung、gs() は「수능 수학」、core.php の $J['ko'] に tierExam・ex_*。
生成は `python3 tools/kr_suneung.py math [slug|番号] [--dry]`（seed は 890000 + 10000 × 영역 + sort、エンジンは in_exam.EGen）。単元は `tools/kr_suneung_units.py` の U(slug, dom, title, short, kb, ks, std, what, src)。src は 수학 [(kr_h3/h4/h5/h1, build のキー)]（module.unit を横取りして spec、module.R を差し替え）、통합과학 [(grade, slug)]（kr_sci、物理学・化学・생명과학・지구과학・중학교の単元も足して 13 前後）、국어 [(grade, slug)]（kr_kor、초등 4〜중3）、영어 [(grade, slug)]（en_ko_grade_9〜12）。
「다음 중 짝 지은 것이 옳은/옳지 않은 것은?」は単元で 150 問まで（足りなければ 220・300…と上げる）。in_exam.NAMES を韓国の名前に替えて重複を判定
국어 5・수학 14・영어 7・통합과학 4（30 単元）✓
TR / LGS・YKS（LGS は MEB ODSGM の 8. sınıf 入試、YKS は ÖSYM の大学入試：TYT・AYT・YDT）— country `tr`、subject `lgs`（name「LGS」、sort 5）・`yks`（name「YKS」、sort 6）。grade は alan：lgs は `turkce`・`matematik`・`fen-bilimleri`・`ingilizce`、yks は `turkce`（TYT）・`temel-matematik`（TYT）・`matematik`（AYT）・`fizik`・`kimya`・`biyoloji`（TYT ve AYT）・`ingilizce`（YDT）。is_exam_subject に lgs・yks、gs() は「LGS Matematik」、core.php の $J['tr'] に tierExam・ex_*。
生成は `python3 tools/tr_exam.py lgs matematik [slug|番号] [--dry]`（seed は 900000（lgs）・950000（yks）+ 10000 × alan + sort、エンジンは in_exam.EGen）。単元は `tools/tr_exam_units.py` の U(slug, sec, dom, title, short, kb, ks, std, what, src)、src は [(種類, 学年, slug)]：m = 算数（tr_run の単元関数を tr_g・tr_sNa… を EGen の R で setup して呼ぶ）、s = 理科（tr_sci）、t = Türkçe（tr_tur）、e = 英語（en_tr_N_sinif）。
「Aşağıdaki eşleştirmelerden hangisi …」は単元で 150 問まで（足りなければ 220・300…）。理科は元の単元の問題が少ないので、1 単元に 10 前後の元を入れる（LGS Fen は 5〜8. sınıf、YKS Kimya・Biyoloji は 2 単元）。title ≤ 50
LGS Türkçe 3・Matematik 8・Fen Bilimleri 3・İngilizce 5、YKS Türkçe 3・Temel Matematik 12・Matematik 11・Fizik 3・Kimya 2・Biyoloji 2・İngilizce 7（59 単元）✓
ID / UTBK-SNBT・TKA（UTBK は SNPMB の TPS（Pengetahuan Kuantitatif・Pemahaman Bacaan dan Menulis）と Literasi（Penalaran Matematika・Literasi dalam Bahasa Indonesia・Bahasa Inggris）、TKA は Pusmendik の TKA SMA/MA（wajib：Matematika・Bahasa Indonesia・Bahasa Inggris、pilihan：Matematika Tingkat Lanjut・Fisika・Kimia・Biologi））— country `id`、subject `utbk`（name「UTBK-SNBT」、sort 5）・`tka`（name「TKA」、sort 6）。is_exam_subject に utbk・tka、gs() は「UTBK-SNBT Penalaran Matematika」、core.php の $J['id'] に tierExam・ex_*。
生成は `python3 tools/id_exam.py utbk penalaran-matematika [slug|番号] [--dry]`（seed は 960000（utbk）・980000（tka）+ 1000 × area + sort、エンジンは in_exam.EGen）。単元は `tools/id_exam_units.py` の U(slug, sec, dom, title, short, kb, ks, std, what, src)、src は [(種類, 学年, slug)]：m = 算数（id_smp の id_smp7〜id_sma12、id_smp.R を EGen の R に）、s = IPA（id_sci）、b = Bahasa Indonesia（id_bin）、e = 英語（en_id_kelas_N）。
「Manakah pasangan yang benar/salah?」は単元で 150 問まで（足りなければ 220・300…）。理科は 1 単元に 9〜12 の元。Bahasa Indonesia の元は kelas 4〜9 だけ（SMA の単元はまだない）。title ≤ 55
UTBK Pengetahuan Kuantitatif 6・Penalaran Matematika 7・Pemahaman Bacaan dan Menulis 2・Literasi Bahasa Indonesia 4・Literasi Bahasa Inggris 4・Penalaran Umum 3・Pengetahuan dan Pemahaman Umum 2、TKA Matematika 7・Bahasa Indonesia 4・Bahasa Inggris 5・Matematika Tingkat Lanjut 6・Fisika 3・Kimia 2・Biologi 3・Bahasa Indonesia Tingkat Lanjut 4・Bahasa Inggris Tingkat Lanjut 4（66 単元）✓
強化（2026-12-15）：src に b(10〜12) の SMA の単元、自前の問題 `tools/id_exam_own.py`（種類 "x"：x(重み, 名前…)。silogisme・implikasi・pola_bilangan・pola_huruf・analogi・pq・urutan（名前は N に置き換えて重複判定されるので文字 K・L・M…）・sinonim・antonim・konteks・hubungan・genetika・golongan_darah・hardy・kromosom・piramida）と本文（種類 "t"：t("deduktif"|"induktif"|"kuantitatif"|"kosakata") が TEXTS の考え方・例題・間違い・FAQ を使う）
DE / Abitur（KMK-Bildungsstandards für die Allgemeine Hochschulreife に沿った練習。実際の Abitur は記述式なので、IQB の Aufgabenpool の分野ごとの選択式）— country `de`、subject `abitur`（name「Abitur」、sort 5）、grade は Prüfungsfach：`mathematik`・`deutsch`・`englisch`・`biologie`・`chemie`・`physik`。is_exam_subject に abitur、gs() は「Abitur Mathematik」、core.php の $J['de'] に tierExam・ex_*。
生成は `python3 tools/de_abitur.py mathematik [slug|番号] [--dry]`（seed は 1100000 + 10000 × Fach + sort、エンジンは in_exam.EGen(seed, 0.3)）。単元は `tools/de_abitur_units.py` の U(slug, dom, title, short, kb, ks, std, what, src)、src は [(種類, 学年, slug)]：m = gen_de_mathe_k9/k10（mix と make_unit を横取りして問題関数を取り出す）、o = de_ober（Oberstufe の spec）、s = de_sci、d = de_deu、e = en_de_kN。
理科と Deutsch は元の単元の問題が少ないので、元の単元の表（in_exam.tables）から自前の試験形式を作る：zuordnung（Liste I の A–D と Liste II の 1–4 を対応させる）・wie_viele（„Wie viele der folgenden passen zu …?“）。.table を付けて EGen の share で数を抑える。Richtig-oder-falsch の (誤った文, 訂正) の表は使わない。それでも 1 単元 1000 問に 7 つ前後の元の単元が要る（理科は 3〜4 単元にまとめた）。「Welches Paar passt」は 150 問まで
自前の問題は `tools/de_abitur_own.py`（種類 x：x(重み, 名前…)。物理の計算 p_*（放物運動・円運動・人工衛星・振り子・波と干渉・コンデンサー・ローレンツ力と誘導・光電効果と水素原子・半減期・力学）、化学 c_*（物質量・pH と緩衝液と滴定・電池の電圧と電気分解・平衡定数と反応速度・有機化合物の分子式とモル質量）、生物 b_*（DNA と翻訳・突然変異・メンデル・ハーディー・ワインベルグと個体数・神経の伝導速度と平衡電位・酵素と顕微鏡）、Deutsch d_*（作品と作者と時代・押韻の形・間接話法の接続法 I・従属節とコンマ））。数は有効数字 3 桁に丸めてから誤答に使う。
表から作る問題（zuordnung・wie_viele）は makers_of で重みを全体の TABLE_SHARE（22%）にそろえる（元の問題が尽きると増える。今は単元によって 22〜44%）
neurobiologie-hormone-und-immunsystem・sprache-und-sprachreflexion は `tools/de_abitur_own2.py`（b_nerv・b_synapse・b_hormon・b_regel・b_immun・b_blut・b_ablauf、d_varietaet・d_wandel・d_erwerb・d_komm・d_komm2・d_sprachaussage：用語の両方向・正誤の文・順序・場面・血液型と遺伝）を足し、de_abitur.LOW_TABLE で表の問題を 12%（EGen の上限 14%）にした（約 22〜24%）
Mathematik 12・Deutsch 4・Englisch 6・Biologie 4・Chemie 3・Physik 3（32 単元）✓
FR / Brevet・Bac（DNB と baccalauréat général の練習。実際は記述式なので分野ごとの選択式）— country `fr`、subject `brevet`（name「Brevet」、sort 5、grade mathematiques・francais・sciences）と `bac`（name「Bac」、sort 6、grade mathematiques（spécialité）・epreuve-anticipee-de-mathematiques（première の全員）・physique-chimie・svt・francais（épreuve anticipée）・anglais）。is_exam_subject に brevet・bac、gs() は「Brevet : Mathématiques」、core.php の $J['fr'] に tierExam・ex_*（Prêt pour l’examen）。
生成は `python3 tools/fr_exam.py brevet mathematiques [slug|番号] [--dry]`（seed は 1200000 + 10000 × épreuve + sort、エンジンは in_exam.EGen）。単元は `tools/fr_exam_units.py` の U(slug, dom, title, short, kb, ks, std, what, src, tab)、src は m = gen_fr_maths_<classe>（mix と unit を横取り）、t = fr_term、s = fr_sci、f = fr_fra、e = en_fr_<classe>（ref は en_fr_units._de_sets）、x = 自前。
理科と français は元の単元の表から「Associe chaque élément de la liste I…」「Combien des éléments suivants font partie…」を作るが、多くなりすぎるので `tools/fr_exam_own.py`（b_*：brevet の計算と知識、p_*：bac physique-chimie の計算、s_*：bac SVT（ADN・遺伝・地層の順序・酵素・気候）、f_*：作品と作者・修辞・同音異義語・過去分詞の一致・疑問と否定・文の機能）を fr_exam_units.EXTRA で足し、tab=(0.12, 0.14) で表の問題を減らした（約 20〜29%。知識の単元は fr_exam_units.HEAVY で自前の問題の重みを 45 に）
Brevet : Mathématiques 8・Français 4・Sciences 6、Bac : Mathématiques 9・Épreuve anticipée de mathématiques 5・Physique-chimie 5・SVT 4・Français 4・Anglais 5（50 単元）✓
IT / INVALSI・Maturità（INVALSI は terza media（grado 8）のプローヴァ、Maturità は liceo scientifico の esame di Stato（prima prova italiano、seconda prova matematica・fisica）。実際は記述式もあるので分野ごとの選択式）— country `it`、subject `invalsi`（name「INVALSI」、sort 5、grade italiano・matematica・inglese）と `maturita`（name「Maturità」、sort 6、grade italiano・matematica・fisica）。is_exam_subject に invalsi・maturita、gs() は「INVALSI Matematica」、core.php の $J['it'] に tierExam・ex_*。
生成は `python3 tools/it_exam.py invalsi matematica [slug|番号] [--dry]`（seed は 1300000 + 10000 × prova + sort、エンジンは in_exam.EGen、pair cap は 100 から）。単元は `tools/it_exam_units.py` の U(slug, dom, title, short, kb, ks, std, what, src, tab)、src は m = gen_it_matematica_<m1〜l5>（mix と unit を横取り）、s = it_sci、i = it_ita、e = en_it_<classe>、x = 自前。
表の問題は「Collega ogni elemento della colonna A…」「Quanti dei seguenti elementi appartengono a…」。理科と italiano は `tools/it_exam_own.py`（p_*：力学・流体・熱・気体・熱力学・波と光学・電気・磁気・現代物理の計算と p_teoria、l_*：作品と作者と世紀（OPERE・NATO・CORRENTE）、年代順、Divina Commedia（INF・PERS・CORNICI）、metrica、g_*：it_ita_gen の活用・分析の問題）を it_exam_units.EXTRA で足し、tab=(0.12, 0.14)・HEAVY 60 で「Collega／Quanti／Quale coppia」を約 22〜30% に。dry で「table N%」を出す
試験の単元のセット名（Starter・Core・Stretch・Challenge・Exam level）は unit.php が core.php の exam_set_title() でページの言語に直す（de・fr・it・pt-BR・ko・tr・id・es）
INVALSI Italiano 5・Matematica 9・Inglese 6、Maturità Italiano 6・Matematica 10・Fisica 7（43 単元）✓
ES / PAU（Prueba de Acceso a la Universidad、2.º de Bachillerato の saberes básicos（RD 243/2022）に沿った練習。実際は記述式なので分野ごとの選択式）— country `es`、subject `pau`（name「PAU」、sort 6）、grade は materia：`matematicas-ii`・`matematicas-aplicadas-ii`・`lengua`・`ingles`・`fisica`・`quimica`・`biologia`。is_exam_subject に pau、gs() は「PAU Matemáticas II」、core.php の $J['es'] に tierExam・ex_*。
生成は `python3 tools/es_exam.py pau fisica [slug|番号] [--dry]`（seed は 1400000 + 10000 × materia + sort、エンジンは in_exam.EGen）。単元は `tools/es_exam_units.py` の U(slug, dom, title, short, kb, ks, std, what, src, tab)、src は m = gen_es_matematicas_<curso>（mix・unit・make_unit を横取り。use_ で入れ子に import される生成スクリプトもあるので、呼び出し元のモジュール名と LV ごとに LOG にためる。build(lv) の生成スクリプトは ENTRY か学年の数字で build を呼ぶ）、s = es_sci、l = es_len、e = en_es_<grade>、x = 自前。
表の問題は「Relaciona cada elemento…」「¿Cuántos de los siguientes…?」と「¿Qué pareja es correcta/incorrecta?」（PAIR、100 から）。理科・Lengua の元の単元は問題が少ないので、`tools/es_exam_own.py` の自前の問題を足し、tab=(0.12, 0.14) で表の問題を減らした（13〜31%）：f_*（重力場・電場・磁場と誘導・単振動・波・光学・相対論・量子・原子核の計算と正誤）、q_*（電子配置・量子数・周期的性質・TRPECV・熱化学・速度式・Kc・Kp・Ks・pH・標準電位・ファラデー・有機の命名）、b_*（Chargaff・染色体数・ATP・転写と翻訳（小さな遺伝暗号表を問題に入れる）・メンデル・PCR・免疫）、l_*（se と que の値、20 世紀とイスパノアメリカ文学の作品・作者・運動、es_len_gen のアクセント）。
grouper(名前, {グループ: [項目]}, …) は「¿Cuál de estos (no) pertenece a …: a, b, c, d?」（項目を問題文に並べる。文の項目は <ol>）。1 つの辞書の中のグループは互いに排他的にする（重なると誤答が正解になる）。生成スクリプトは決定的（2 回動かして md5 が同じ）
Matemáticas II 10・Matemáticas Aplicadas a las CC. SS. II 9・Lengua Castellana y Literatura II 8・Inglés 8・Física 6・Química 7・Biología 7（55 単元）✓
MX / EXANI-II（Ceneval の学士課程入試。Pensamiento matemático・Comprensión lectora・Redacción indirecta・Inglés（diagnóstico）と módulos：Cálculo・Física・Química・Biología の分野ごとの選択式）— country `mx`、subject `exani-ii`（name「EXANI-II」、sort 5）、grade は área：`pensamiento-matematico`・`comprension-lectora`・`redaccion-indirecta`・`ingles`・`calculo`・`fisica`・`quimica`・`biologia`。is_exam_subject に exani-ii、gs() は「EXANI-II Física」、core.php の $J['es-MX'] に tierExam・ex_how、exam_set_title は es-* を es に。
生成は `python3 tools/mx_exam.py exani-ii fisica [slug|番号] [--dry]`（seed は 1500000 + 10000 × área + sort。es_exam の EGen・relaciona・cuantos・make_sets を使い、KINDS を差し替える。--dry で MXDUMP=フォルダ を付けると JSON を書き出す）。単元は `tools/mx_exam_units.py`（U・s・l・e・x は es_exam_units と同じ）：
m = gen_mx_matematicas_<1s|2s|3s|pm1|pm2|pm3|ts1|ts2>_<slug>（mx_common.unit を横取りして spec・lesson・faq を取る。maker の閉包をたどって R を持つモジュールを見つけ、問題ごとに R・LV・K.R を EGen の R に。mx_s1・mx_s2・mx_pm1〜3・mx_tsm の R も。nums_mx で 1 000 区切り）、s = es_sci（mx_sci._p → mx_item）、l = es_len と x の l_*（mx_len.item）、x のほかは mx_sci、e = en_mx_<grade>（en_mx_units._de_sets・_swap。España の en_es と同じ slug）。本文・FAQ は mx_sci.mtx／mx_len.mtx、FAQ は mx_sci.leaks・mx_len.bad で落とす。
自前の問題：アクセント（`tools/mx_exam_words.py` の 4 620 語（言語・理科の単元に小文字で 3 回以上出る語を wordfreq で選び、tilde の付け外しで別の語になるものは除いた）から l_acc_clase（aguda・grave (llana)・esdrújula）・l_acc_tilde・l_acc_silabas・l_acc_tonica）、人体（g_cuerpo・b_cuerpo・b_cuerpo_tf）。
gen_es_matematicas_1bach_limites の s_indet で分子と分母が同じになる不具合（c == b）と「x − −1」を直し、ES・PAU・MX・AR の限界の単元を作り直した
Pensamiento matemático 11・Comprensión lectora 4・Redacción indirecta 5・Inglés 7・Cálculo 5・Física 6・Química 7・Biología 7（52 単元）✓
NL / Eindexamen（havo/vwo の centraal examen（CvTE、examenblad.nl）の分野ごとの選択式）— country `nl`、subject `eindexamen`（name「Eindexamen」、sort 5）、grade は vak：`nederlands`・`engels`・`wiskunde-a`・`wiskunde-b`・`biologie`・`natuurkunde`・`scheikunde`。is_exam_subject に eindexamen、gs() は「Eindexamen biologie」、core.php の $J['nl'] に tierExam・ex_*、exam_set_title に nl。
生成は `python3 tools/nl_exam.py eindexamen biologie [slug|nummer] [--dry]`（seed は 1600000 + 10000 × vak + sort。in_exam.EGen、表の問題は「Combineer elk begrip uit kolom A …」「Hoeveel van de volgende begrippen …」「Welk paar hoort (NIET) bij elkaar?」（100 から上げる）。--dry で NLDUMP=フォルダ）。単元は `tools/nl_exam_units.py`：
m = nl_run の単元（wiskunde-a・wiskunde-b・klas-3 など。問題ごとに nl_run.MODS の R・K.R を EGen の R に）、s = nl_sci、l = nl_ned、e = en_nl_<grade>（ref の DE の sets を en_nl.P で、_swap）、x = `tools/nl_exam_own.py`（n_*：beweging・kracht・energie・cirkel・elek・golf・straling・warmte（g = 9,81）、c_*：atoom・mol（BINAS の原子量）・ph・ox・organisch・rend、b_*：dna・kruising・populatie（Hardy-Weinberg・10% のピラミッド・倍加・顕微鏡）、l_ww（’t kofschip）、グループ g_*（項目を問題に並べる）と waar/onwaar の *_tf）。
理科と Nederlands は tab=(0.12, 0.14) で表の問題を 30% 前後に
Nederlands 5・Engels 7・wiskunde A 8・wiskunde B 10・biologie 4・natuurkunde 4・scheikunde 4（42 単元）✓
PL / Egzamin ósmoklasisty・Matura（CKE の試験の分野ごとの選択式。実際は記述式もある）— country `pl`、subject `egzamin-osmoklasisty`（name「Egzamin ósmoklasisty」、sort 5、grade jezyk-polski・matematyka・jezyk-angielski）と `matura`（name「Matura」、sort 6、grade jezyk-polski・matematyka・jezyk-angielski・biologia・chemia・fizyka・geografia）。is_exam_subject に両方、gs() は「Matura: biologia」、core.php の $J['pl'] に tierExam・ex_*、exam_set_title に pl。
生成は `python3 tools/pl_exam.py matura biologia [slug|nr] [--dry]`（seed は 1700000 + 10000 × area + sort、in_exam.EGen、表の問題は「Połącz każde pojęcie z kolumny A …」「Ile z podanych pojęć należy do grupy …」「Która para (NIE) pasuje …」。--dry で PLDUMP=フォルダ）。単元は `tools/pl_exam_units.py`：m = pl_run の単元（MODS の R を EGen の R に）、s = pl_sci、l = pl_pol、e = en_pl_<grade>、x = `tools/pl_exam_own.py`（f_* 物理（g = 9,81）、c_* 化学（CKE の原子量、22,4 dm³/mol）、b_* 生物、g_* 地理（緯度経度・時差・太陽高度・人口）、p_* 文学（MATURA 41 作品・SZKOLA 20 作品・epoki・środki・gatunki・retoryka）、e_* 正書法（pl_exam_words の 2445 語で ó/u・rz/ż・ch/h、nie の分かち書き、大文字、コンマ））。
理科と język polski は tab=(0.12, 0.14) で表の問題を 18〜31%。matura の język polski は LESSONS で本文を書く
Egzamin ósmoklasisty: Język polski 7・Matematyka 10・Język angielski 7、Matura: Język polski 5・Matematyka 12・Język angielski 5・Biologia 4・Chemia 4・Fizyka 4・Geografia 4（62 単元）✓

## 学習ツールと検索バー（2026-12-17）

国のトップ・言語のトップの **いちばん上に検索バー、JLPT（無い国は単元一覧）のすぐ下・FAQ の上に学習ツール** を置いた（学習が先、ツールは後）。

| 場所 | 中身 |
|---|---|
| `/worksheets/tools/{言語}/` `/worksheets/tools/{言語}/{ツール}/` | 18言語 × 29ツール。PHP の動的ページ（`views/tools.php` `views/tool.php`）。静的HTMLは増やさない |
| `/worksheets/{国}/grade-calculator/` | 国別の成績計算 35か国（GPA・UCAS・CAO・PSLE・NCEA・Meritvärde・Notendurchschnitt など）。us-tx は us へ、ca-bc は ca-on へ 301 |
| `inc/tools.php` | 言語の対応表・アイコン・`tools_section()`（ツールのボタン）・`finder_box()`（検索バー） |
| `inc/tools/*.json` | 文章と国別の計算ルール。**直接なおさず** `tools/study_tools/`（`text_a.txt` `text_b.txt` `text_c.txt` `text_d.txt` `text_e.txt` `grades.txt` `build.py`）を直して `python3 tools/study_tools/build.py` |
| `assets/tools.js` `tools.css` | ツール本体（1ツール1関数）。入力はブラウザの中だけで使い、送信しない |
| `assets/qr.js` | QRコードの部品（MITライセンス、QRのページだけで読む） |
| `assets/find.js` `find.css` `api/find.php` | 検索バー。ページ内のリンクはすぐ、単元名は使いはじめたときに `api/find.php?c=国` から読む（読むだけ） |

- **公開の範囲は `inc/tools.php` の `TOOLS_LIVE_LANG` `TOOLS_LIVE_CC`**。いまは `''`＝全部の国（2026-12-17）。しぼるときはコードをカンマで書き（例 `da,de`）、`patch_tools.py` を流す。
- **静的トップ（`site/top/**/index.html`）を作り直したら、必ず最後に `python3 tools/apu2_top/patch_tools.py`**。`<!-- ap-css -->` `<!-- ap-find -->` `<!-- ap-tools -->` の中だけを入れかえるので、何度流してもよい。流し忘れると検索バーとツールが消える。
- find.css / find.js / tools.css / tools.js を変えたら `inc/tools.php` の `TOOLS_VER` を上げ、`patch_tools.py` も流す（静的トップの `?v=` がそろう）。
- ツールを足す手順：`text_e.txt` の全18言語に1行ずつ（新しいボタンの言葉は `x|` の行と `build.py` の `X`） → `build.py` → `inc/tools.php` の `tool_icon()` にアイコン → `assets/tools.js` に `G["slug"]` → `patch_tools.py` → `TOOLS_UPDATED` の日付。sitemap には自動で入る。
- 日本語（/ja/・jp）にはツールのページを作らない。英語漬け.com の `/teach/toolindex.html` へ案内する（同じ内容を2サイトに置かない）。
- **検索バーの動き**（英語漬け.com のトップと同じ）：タップすると教科ごとの一覧が開き、打つと絞りこむ。右の「All」で開き、開いている間は「Close」になる。下の Close・暗い所・Esc でも閉じる。高さは `fit()` がキーボードの上に収まるように決める。一覧はページ内のリンクから自動で作るので、教科や学年を足しても直す所は無い。学習ツールのボタン（`.apf-t`、静的トップだけ）は最初の教科グループの下に置き、`#tools` へ移動する。
- 名前・単語などのリスト入力は、最初の例を3〜4個にし、下に Clear と Save（`ed()`／`fe()`、この端末に保存）を付ける。
- **国をまたいで出さないもの**：英検・内申点・評定平均・原稿用紙・敬語・和暦・都道府県・漢字の筆順・はがきの宛名など、日本の制度や日本語だけのツール。海外版は「その国の制度」で作り直す（例：内申点 → Meritvärde・PSLE）。

- Learning games (text_f.txt, label line `y|`): world-map-quiz (data assets/world.json, built from npm world-atlas 110m + world-countries with d3-geo NaturalEarth1, 1000x520, rows [cca2, region, area, path, bbox]; credit line on the page), periodic-table (data inside tools.js, English names only on en), sudoku (own generator, unique solution), 24-game, 2048-game, graphing-calculator and scientific-calculator (shared parser PX in tools.js). patch_tools.py icon regex allows digits in slugs.
- Learning games: GAMES in tools/study_tools/build.py lists the tools shown as their own section (#games, heading gbtn from the z| line of text_g.txt) above the study tools on country, home and tool list pages and on the static tops (patch_tools.py adds the games button before the tools button). New games in text_g.txt: math-sprint, memory-game, tower-of-hanoi, sliding-puzzle, number-guess; in text_h.txt (label line q|): fraction-compare, number-line-game, coordinate-game, angle-estimate, pattern-memory, code-breaker. Do not use the class "big" on small round buttons (.at button.big has wide padding).
- Ranking of the learning games (2026-12-18): `site/worksheets/api/game.php` (no name. The device key is in localStorage gm:k and the server keeps only its SHA-256. One best per device, game and mode in gm_best; the number of devices per best in gm_hist, where cc '' is the world). The allowed games, modes and score ranges are in $GM ($MIN is the least possible score). Tables are created on the first request: INSERT/UPDATE only. In tools.js, rkBox(game) builds the box under the result and box.go(mode, score) sends the score at the end of a game. "Top %" is shown from 10 players, the rank always. The country is gm:cc, else mq:area, else navigator.language, and it can be changed in the box. Text: RK in build.py (rk_*). Next: play together (a host room like Quiz together).
- Play together (2026-12-18): `site/worksheets/api/room.php` (gm_room, gm_player; INSERT/UPDATE only, rooms are kept for one day). The pages ask for the state every 1.5 to 2 seconds. Games in $RM: math-sprint, fraction-compare, coordinate-game, world-map-quiz (60 seconds, same questions: tools.js SR = mulb(seed) makes rnd() seeded). In tools.js, BTL(game, {mode, setMode, begin(report, endTime), end}) adds the "Play together" button to the game header. A player who opens another game's page with ?room= is sent to the right game and joins automatically (sessionStorage gm:join). Text: BT in build.py (bt_*).
- Feeling good (2026-12-18): FX in tools.js (same motion as the quizzes in ws.js). FX.hit(el, streak) gives a small pop on each right answer and a word at streaks of 5, 10 and 20. FX.judge(score, previous best, dir, again, label) shows the end card: "best" for a new best (confetti and fireworks), "good" (within 80%), "retry" (asks for one more try). The game header (gameHead) has Play together, then the real QR code of the page (small, a tap makes it big) and Ranking (gold, the last result of gm:last:{game}) on the right. Text: FX in build.py (fx_*, hd_*).
- Ranking page of a game (2026-12-18): `/worksheets/tools/{lang}/{game}/ranking/` (views/game_rank.php, route in index.php, noindex, no DB in the view). It is NOT a contest between countries: it shows where you stand, first in your area when one is chosen (mq:area, shared with the quizzes), else in your country; the wider places (country, world) follow smaller, with players / average best / best of the first place. Drawn by the script at the end from gm:last:{game} and api/game.php (a=b). Country and area are chosen on the page (gm:cc, mq:area; a=s with nop:1 moves the device without counting a play). Areas: api/game.php takes rg and keeps them in two tables of their own, gm_rbest (the area of a device) and gm_rhist (counts per area), made on the first request with an area; gm_best / gm_hist are unchanged. Answers are [rank, players, average best, best] for w, c and r. The ranking box (rkBox in tools.js: header popup and under the result) shows area, country, world in this order and links to the page with rk_see (SEE in build.py, same words as mixRank). The list of ranked games is inc/games.php (gm_games).
- More games (2026-12-18, text_i.txt, label line p| with more_g・more_t・less): nonogram, minesweeper, lights-out, make-ten (battle too), time-sense, equation-sprint (battle too). All are in inc/games.php (ranking).
- Popular first (2026-12-18): `site/worksheets/api/pop.php` counts how often each tool page is opened (gm_pop: game, day, n; tools.js pings ?a=o once per visit). find.js reads ?a=p (last 30 days) and sorts the lists `.apt-s[data-more]` (the grade calculator stays first; ties keep the order of GAMES / the tools). It shows 2 rows (5 columns or more) or 3 rows, and the rest opens with "More games ▼" / "More tools ▼" (data-more, data-less from the JSON more_g, more_t, less). Hidden cards stay in the page, so the search still finds them.
- 日本語（ja）の学習ツール・ゲーム：tools/study_tools/text_ja.txt（@ja の全部の行を 1 ファイルに）。/worksheets/tools/ja/、apu2.com/ja/ のトップに学習ゲーム・学習ツール（patch_tools.py。ja のトップは教科ボタンがないので検索の下にボタン）。tools.js の言語ごとのデータ（NAMES・科目・単語さがし・タイピング）に ja。build.py は en と同じツールがそろっていれば順番を en に合わせる
- お金の勉強（日本語だけ）：tools/study_tools/text_money.txt（@ja、m 行は見出し・もっと見る・ボタンの説明）。ja.json の money に並ぶ（en にないツールは build.py が money にする）。tools.js の「money」の部分（JP() が会社員の税・社会保険の目安：令和8年分の所得税（基礎控除 104万・67万・62万、給与所得控除の最低 74万）、令和9年度分の住民税、協会けんぽ全国平均 9.9%・介護 1.62%・子ども・子育て支援金 0.23%・厚生年金 18.3%・雇用保険 0.5%（労働者はその半分、雇用は 0.5%））。税制や料率が変わったら JP() と各ツールの注を直す。セクション #money はツールの下（money_section、patch_tools）
- お金の勉強の国別版：text_money.txt の @言語 ごとに m 行（見出し|もっと見る|説明|表示する国 money_cc）、mu 行（共通ツールの言葉 m_* の JSON）、ツール行。共通ツール（compound-interest・savings-plan・loan-calculator・inflation-calculator・revolving-payment＝credit-card-payoff）は u.m_* と cx/cb/ca（円・$）で全言語共通。国ごとの税は JP()（日本）・US()（米国：2026年の標準控除 16,100/32,200、税率表、SS 上限 184,500、401(k) 24,500）。money_section と patch_tools は money_cc の国のページ（ja トップ＝jp、us）だけに出す。米国：paycheck-calculator・retirement-savings・sales-tax・tip-calculator・credit-card-payoff
- お金の勉強は国ごとのグループ：text_money.txt の mg 行（国|通貨|ボタンの説明|ツール）。en は us（usd）と uk（gbp）。最初のグループ以外へのリンクは ?c=gbp（tool.php が money_group で通貨と「もっと見る」を決め、AT.cur で tools.js の cx/cb/ca・入力欄の £）。通貨ごとの注は mu の m_xxx_gbp。英国：uk-take-home-pay（2026/27：PA 12,570・20/40/45%・NI 8%/2%・学生ローン Plan1 26,900/Plan2 29,385/Plan5 25,000/PG 21,000）、isa-pension-calculator、student-loan-repayment、stamp-duty-calculator（2025年4月からの SDLT）、vat-calculator
- お金の勉強（豪・加）：mg に au（aud）と ca-on,ca-bc,ca-ab（cad）。豪 2026-27：au-take-home-pay（0/15/30/37/45%、LITO、Medicare 2%（$28,011 から）、HELP、super 12%）、super-calculator、help-repayment（$69,528・15%・$129,717 から 17%・$186,051 から総額の10%）、gst-calculator。加 2026：ca-take-home-pay（連邦 14/20.5/26/29/33%、BPA 16,452、CPP 5.95%（YMPE 74,600）・CPP2 4%（85,000）、EI 1.63%（68,900）、州は CAP（ON・BC・AB の税率表と BPA、ON は surtax と health premium））、tfsa-rrsp-calculator、gst-hst-calculator。patch_tools はトップの ca を ca-on として扱う
- お金の勉強（ドイツ）：text_money.txt の @de（m・mg de/eur・mu のドイツ語・ツール行）。brutto-netto-rechner（2026：§32a EStG の式、Grundfreibetrag 12.348 €、Soli は税額 20.350 € から、RV 9,3 %・AV 1,3 %・KV 7,3 %+1,45 %・PV 1,8 %（+0,6 % kinderlos）、BBG 8.450 €／5.812,50 €、Steuerklasse I の目安）、etf-sparplan-rechner（Teilfreistellung 30 %・Sparerpauschbetrag 1.000 €・26,375 %）、mehrwertsteuer-rechner。共通ツールは eur（de-DE の表示、軸は「Tsd. €」）
- お金の勉強（フランス）：@fr（mg fr/eur）。salaire-brut-net（社会保険料 22 %（non-cadre）/25 %（cadre）の目安、abattement 10 %、2026年の barème（11 600 / 29 579 / 84 577 / 181 917 €）、quotient familial の plafond 1 807 €／demi-part、décote 905 €/1 496 €）、impot-sur-le-revenu、calcul-tva（20/10/5,5/2,1 %）。ユーロの表示はページの言語（fr は「130 825 €」、軸は k €）
- お金の勉強（イタリア）：@it（mg it/eur）。stipendio-netto（2026：IRPEF 23/33/43 %（28.000/50.000 €）、detrazioni lavoro dipendente、taglio del cuneo（bonus 7,1/5,3/4,8 % と 20.000〜40.000 € の 1.000 €）、trattamento integrativo 1.200 €、INPS 9,19 %、addizionali は入力（目安 2 %）、12/13/14 mensilità）、calcolo-iva（22/10/5/4 %）
- お金の勉強（スペイン）：@es（mg es/eur。patch_tools はトップの es-es を es、es・es-mx・es-ar には出さない）。sueldo-neto（2026：SS 6,50 %（base máxima 5.101,20 €/mes）、IRPF 19/24/30/37/45/47 %（estatal + autonómica media）、mínimo personal 5.550 €、descendientes、reducción por rendimientos del trabajo、12/14 pagas）、calculadora-iva（21/10/4 %）。通貨の表示は useGrouping "always"（1.651,71 €）
- お金の勉強（ブラジル）：@pt（mg br/brl。patch_tools はトップの pt を br）。salario-liquido（2026：INSS 7,5/9/12/14 %（1.621 / 2.902,84 / 4.354,27 / 8.475,55）、IRRF の表、dependente 189,59 か desconto simplificado 607,20 の大きい方、Lei 15.270/2025 の redução（5.000 まで 0、7.350 まで 978,62 − 0,133145 × renda））。共通ツール＋credit-card-payoff（brl の初期値は年 150 %）
- お金の勉強（メキシコ・オランダ・ポーランド・トルコ）：@es に mg mx/mxn（?c=mxn、sueldo-neto-mx：ISR 月額表（Anexo 8 RMF 2026）・subsidio $536.22（$11,492.66 まで）・IMSS 約 2.375 %、calculadora-iva-mexico 16/8 %、credit-card-payoff）。@nl（netto-salaris：35,75/37,56/49,50 %、AHK 3.115、arbeidskorting 5.712（区切りは推定）、vakantiegeld 8 %；btw-calculator 21/9 %）。@pl（wynagrodzenie-netto：ZUS 13,71 %（emerytalna+rentowa は 282 600 zł まで）、zdrowotna 9 %、KUP 3 000 zł、PIT 12/32 %・kwota zmniejszająca 3 600、ulga dla młodych 85 528；kalkulator-vat 23/8/5 %）。@tr（net-maas-hesaplama：ücret tarifesi 190.000/400.000/1.500.000/5.300.000、SGK %15、damga %0,759、asgari ücret istisnası（brüt 33.030 TL）は年額で計算；kdv-hesaplama 20/10/1 %）。軸の金額は mxn・pln・try で Intl の compact

### お金ツール：アジア6か国（2026-12）
- 韓国 @ko（kr/krw）salary-calculator-kr・vat-calculator-kr：4大保険（年金4.75%上限月637万、健保3.595%、長期療養=健保×13.14%、雇用0.9%）、所得税6〜45%＋地方税10%、勤労所得控除・税額控除、人的控除150万、標準税額控除13万。
- 台湾 @zh-tw（tw/twd）salary-calculator-tw・vat-calculator-tw：115年度 免稅額10.1萬・標準扣除13.6萬・薪資特別扣除22.7萬、5/12/20/30/40%、勞保就保2.5%（上限45,800）、健保1.551%。営業税5%。TWDは「NT$」に置換。
- 中国 @zh-cn（cn/cny）salary-calculator-cn・vat-calculator-cn：年度税率表3〜45%、基本減除6万、社保公積金は入力（既定22.5%）、専項附加扣除入力。増値税13/9/6%。
- インドネシア @id（id/idr）kalkulator-gaji-bersih・kalkulator-ppn：PTKP 54jt（+4.5jt）、biaya jabatan 5%（上限6jt）、PPh21 5/15/25/30/35%、BPJS JHT2%・JP1%・Kes1%。PPN実効11%。
- ベトナム @vi（vn/vnd）tinh-luong-net・tinh-thue-gtgt：2026年5段階 5/10/20/30/35%（10/30/60/100百万）、控除15.5百万・扶養6.2百万、保険10.5%（上限46.8百万）。VAT 10/8/5%。
- タイ @th（th/thb）salary-calculator-th・vat-calculator-th：0〜35%8段階、経費50%（上限10万）、本人控除6万、社会保険5%（賃金上限17,500）。VAT 7%。
- 共通ツールの既定値は通貨ごとに KX 倍（krw1000, twd30, cny5, idr10000, vnd20000, thb30）。
DE / DTZ・Goethe-Zertifikat B1（Deutsch-Test für Zuwanderer（A2–B1）と Goethe-Zertifikat B1 の練習。聞き取りはなし、Lesen・Sprachbausteine・Grammatik・Wortschatz・Redemittel（Schreiben・Sprechen）の選択式。自前の問題。1 単元 1000 問）— country `de`、subject `dtz`（name「DTZ (Deutsch-Test für Zuwanderer)」、sort 8、grade lesen・sprachbausteine-grammatik-und-wortschatz・schreiben-und-sprechen）と `goethe-zertifikat-b1`（sort 9、grade lesen・grammatik・wortschatz・schreiben-und-sprechen）。is_exam_subject・gs()（DTZ Lesen）・grade_standard・subject_standard、cards.kind に exam。
生成は `python3 tools/drv.py de-dtz|de-b1 <grade> [slug|番号] [--dry]`（drv.CONF、seed は 13000000・13100000 + 10000 × grade + sort）。単元は `tools/de_b1_units.py`（dtz_lesen・dtz_sb・dtz_ss・b1_lesen・b1_gram・b1_wort・b1_ss。de_dtz_d1〜d3・de_gb1_d1〜d4 は units を import するだけ）、部品は de_b1_c（mc・名前・日付・text）、読解 de_b1_weg（Wegweiser）・de_b1_anz（Anzeigen）・de_b1_txt（DTZ の Aushänge と Briefe）・de_b1_txt2（Blog・Artikel・Regeln）・de_b1_mein（Meinungen）、文法 de_b1_gram（26 の maker）、Sprachbausteine de_b1_sb（[[正解|誤1|誤2|誤3|解説]] の手紙 14 通。ほかの語も正しくなる誤答を入れない）、語彙 de_b1_wort、Redemittel de_b1_redem（SITU は状況と合う文と機能の組）。
長い正解の誤答は tools/distractors/de_b1.json。catalog は `python3 tools/de_b1_catalog.py`
UK / DTZ German Test・Goethe-Zertifikat B1（英語話者向けの DTZ と Goethe B1 の練習。問題文・テキスト・選択肢はドイツ語のまま、指示・解説・レッスンは英語）— country `uk`、subject `dtz`（name「DTZ German Test (Deutsch-Test für Zuwanderer)」、sort 14、grade reading・language-elements-grammar-and-vocabulary・writing-and-speaking）と `goethe-zertifikat-b1`（name「Goethe-Zertifikat B1 (German)」、sort 15、grade reading・grammar・vocabulary・writing-and-speaking）。
生成は `python3 tools/drv.py en-dtz|en-b1 <grade> [slug|番号] [--dry]`（drv.CONF、seed は 14000000・14100000 + 10000 × grade + sort）。単元は de_b1_units のまま：_set(cc) で言語を決め、_u() が de_b1_<lang>.T（単元の英語の文・slug）・TF（文法の正誤の文）・TOPIC を使い、own の問題関数を de_b1_xl.xl で包む。
de_b1_xl.py が訳のエンジン（„…“・本文・表を隠して文ごとに言語パックの規則を当てる。問題文・選択肢にあるドイツ語の文は解説で自動で引用。訳せない解説の問題は落とす）、言語パックは `tools/de_b1_xl_<lang>.py`（RE・RQ・NOTES・PRE・PRE_RE・ALLOW・QLEFT・choice）。R() の Q・W は単独の文字だけが置き換わる。
ドイツ語版の問題関数（de_b1_*）を直したら、英語版も作り直す。英語圏の国（us・au・ca-on・ie・nz・sg・in・za・ng・ph・my・us-tx・ca-bc・ca-ab）にも同じ英語版がある：drv.CONF の en-dtz-<国>・en-b1-<国>（EN_B1_CC。seed は国ごとにずらす、us・ph・us-tx は米国式（favor・apologize）、ca-on・ca-bc・ca-ab は -ize、respell）。作り直しは `python3 tools/drv.py en-dtz-us reading` など、catalog は en_b1_catalog.py（CCS）。catalog は `python3 tools/en_b1_catalog.py`。次はほかの言語（トルコ語・ポーランド語…）：de_b1_<lang>.py と de_b1_xl_<lang>.py を作り、drv.CONF に <lang>-dtz・<lang>-b1 を足す
TR / DTZ・Goethe-Zertifikat B1（トルコ語の説明）— country `tr`、subject `dtz`（grade okuma・dil-yapilari-dil-bilgisi-ve-kelime・yazma-ve-konusma）と `goethe-zertifikat-b1`（grade okuma・dil-bilgisi・kelime・yazma-ve-konusma）。`python3 tools/drv.py tr-dtz|tr-b1 <grade> [slug|番号] [--dry]`（seed 14600000・14700000、bad は TR_B1_WORDS（ドイツ語は通す））。言語パックは `tools/de_b1_tr.py`（単元の文・TF・TOPIC）と `tools/de_b1_xl_tr.py`（説明の訳の規則）。ドイツ語の語や引用のすぐ後ろにトルコ語の接尾辞を付けない（「„weil“ bağlacından sonra」のように名詞をはさむ）。catalog は `python3 tools/tr_b1_catalog.py`。次はポーランド語・スペイン語…（de_b1_<lang>.py と de_b1_xl_<lang>.py、drv.CONF の <lang>-dtz・<lang>-b1）
PL / DTZ・Goethe-Zertifikat B1（ポーランド語の説明）— country `pl`、subject `dtz`（grade czytanie・sprachbausteine-gramatyka-i-slownictwo・pisanie-i-mowienie）と `goethe-zertifikat-b1`（grade czytanie・gramatyka・slownictwo・pisanie-i-mowienie）。`python3 tools/drv.py pl-dtz|pl-b1 <grade> [slug|番号] [--dry]`（seed 14800000・14900000、bad は PL_B1_WORDS）。言語パックは `tools/de_b1_pl.py`・`tools/de_b1_xl_pl.py`。ドイツ語の語は格変化させず、前にポーランド語の名詞を置く（czasownik „helfen“）。ポーランド語の説明に ich・im・wie・mit を書かない（de_b1_xl のドイツ語の検査に当たる）。catalog は `python3 tools/pl_b1_catalog.py`
ES / DTZ・Goethe-Zertifikat B1（スペイン語の説明）— country `es`、subject `dtz`（grade lectura・sprachbausteine-gramatica-y-vocabulario・expresion-escrita-y-oral）と `goethe-zertifikat-b1`（grade lectura・gramatica・vocabulario・expresion-escrita-y-oral）。`python3 tools/drv.py es-dtz|es-b1 <grade> [slug|番号] [--dry]`（seed 15000000・15100000、bad は ES_B1_WORDS（スペイン語の ve は止めない））。言語パックは `tools/de_b1_es.py`・`tools/de_b1_xl_es.py`（ALLOW に es を足した：スペイン語の es が de_b1_xl のドイツ語の検査に当たるため。das と ü の語は書かない）。ドイツ語の語の前にスペイン語の名詞（el verbo „helfen“）。catalog は `python3 tools/es_b1_catalog.py`
FR / DTZ・Goethe-Zertifikat B1（フランス語の説明）— country `fr`、subject `dtz`（grade lecture・sprachbausteine-grammaire-et-vocabulaire・expression-ecrite-et-orale）と `goethe-zertifikat-b1`（grade lecture・grammaire・vocabulaire・expression-ecrite-et-orale）。`python3 tools/drv.py fr-dtz|fr-b1 <grade> [slug|番号] [--dry]`（seed 15200000・15300000、bad は FR_B1_WORDS）。言語パックは `tools/de_b1_fr.py`・`tools/de_b1_xl_fr.py`（ALLOW に des・es）。フランス語は ’ を使い、? : ; ! の前は普通の空白で書く（drv.make の fp がノーブレークスペースにする。ドイツ語の文は ? の前に空白がないので変わらない）。catalog は `python3 tools/fr_b1_catalog.py`。全言語のパックの RQ に「Welches Wort hat (fast) die gleiche Bedeutung wie …?」、RE の „Nur dieser … findet … statt“ は複数語に直した（QLEFT に gleiche Bedeutung）
IT / DTZ・Goethe-Zertifikat B1（イタリア語の説明）— country `it`、subject `dtz`（grade lettura・sprachbausteine-grammatica-e-lessico・produzione-scritta-e-orale）と `goethe-zertifikat-b1`（grade lettura・grammatica・lessico・produzione-scritta-e-orale）。`python3 tools/drv.py it-dtz|it-b1 <grade> [slug|番号] [--dry]`（seed 15400000・15500000、bad は IT_B1_WORDS）。言語パックは `tools/de_b1_it.py`・`tools/de_b1_xl_it.py`。イタリア語の説明に「Uhr」などドイツ語の検査に当たる語を書かない（「alle 10」）。catalog は `python3 tools/it_b1_catalog.py`。全言語のパックの最後に「„X“ → Perfekt: …」の規則（RE[:0]、一般の「Q → …」より先）を足した
BR / DTZ・Goethe-Zertifikat B1（ポルトガル語（ブラジル）の説明）— country `br`、subject `dtz`（grade leitura・sprachbausteine-gramatica-e-vocabulario・producao-escrita-e-oral）と `goethe-zertifikat-b1`（grade leitura・gramatica・vocabulario・producao-escrita-e-oral）。`python3 tools/drv.py pt-dtz|pt-b1 <grade> [slug|番号] [--dry]`（seed 15600000・15700000、bad は PT_B1_WORDS（lacuna・frase はポルトガル語なので止めない））。言語パックは `tools/de_b1_pt.py`・`tools/de_b1_xl_pt.py`（você で話しかける。ALLOW に das。曜日は DAYN（na segunda-feira・no sábado）、時刻は「às 18h」で Uhr を書かない）。catalog は `python3 tools/pt_b1_catalog.py`
NL / DTZ・Goethe-Zertifikat B1（オランダ語の説明）— country `nl`、subject `dtz`（grade lezen・sprachbausteine-grammatica-en-woordenschat・schrijven-en-spreken）と `goethe-zertifikat-b1`（grade lezen・grammatica・woordenschat・schrijven-en-spreken）。`python3 tools/drv.py nl-dtz|nl-b1 <grade> [slug|番号] [--dry]`（seed 15800000・15900000、bad は NL_B1_WORDS）。言語パックは `tools/de_b1_nl.py`・`tools/de_b1_xl_nl.py`（je で話しかける。ALLOW にオランダ語とドイツ語で同じ形の die・er・als・wie・hier・man。時刻は「om 18.00」で Uhr を書かない、アポストロフィは ’（’s avonds・programma’s））。title ≤ 70。catalog は `python3 tools/nl_b1_catalog.py`
ID / DTZ・Goethe-Zertifikat B1（インドネシア語の説明）— country `id`、subject `dtz`（grade membaca・sprachbausteine-tata-bahasa-dan-kosakata・menulis-dan-berbicara）と `goethe-zertifikat-b1`（grade membaca・tata-bahasa・kosakata・menulis-dan-berbicara）。`python3 tools/drv.py id-dtz|id-b1 <grade> [slug|番号] [--dry]`（seed 16000000・16100000、bad は ID_B1_WORDS）。言語パックは `tools/de_b1_id.py`・`tools/de_b1_xl_id.py`（kamu で話しかける）。catalog は `python3 tools/id_b1_catalog.py`
VN / DTZ・Goethe-Zertifikat B1（ベトナム語の説明）— country `vn`、subject `dtz`（grade doc・sprachbausteine-ngu-phap-va-tu-vung・viet-va-noi）と `goethe-zertifikat-b1`（grade doc・ngu-phap・tu-vung・viet-va-noi）。`python3 tools/drv.py vi-dtz|vi-b1 <grade> [slug|番号] [--dry]`（seed 16200000・16300000、bad は VI_B1_WORDS（ãõç は止めない））。言語パックは `tools/de_b1_vi.py`・`tools/de_b1_xl_vi.py`（bạn で話しかける、ドイツ語の語の前にベトナム語の名詞）。catalog は `python3 tools/vn_b1_catalog.py`
KR / DTZ・Goethe-Zertifikat B1（韓国語の説明）— country `kr`、subject `dtz`（grade reading・sprachbausteine-grammar-and-vocabulary・writing-and-speaking）と `goethe-zertifikat-b1`（grade reading・grammar・vocabulary・writing-and-speaking。slug は英語）。`python3 tools/drv.py ko-dtz|ko-b1 <grade> [slug|番号] [--dry]`（seed 16400000・16500000、bad は KO_B1_WORDS）。言語パックは `tools/de_b1_ko.py`・`tools/de_b1_xl_ko.py`。**„…“・ドイツ語の語・[選択肢] の直後に助詞を書かない**（後ろに名詞（„helfen“ 動詞）か「:」を置く。kofix は韓国語の語と数の後の助詞しか直さない）。人名は「\1 씨는」。単元を足したら `python3 tools/build_cjk_font.py`。catalog は `python3 tools/kr_b1_catalog.py`
SE / DTZ・Goethe-Zertifikat B1（スウェーデン語の説明）— country `se`、subject `dtz`（grade lasa・sprachbausteine-grammatik-och-ordforrad・skriva-och-tala）と `goethe-zertifikat-b1`（grade lasa・grammatik・ordforrad・skriva-och-tala）。`python3 tools/drv.py sv-dtz|sv-b1 <grade> [slug|番号] [--dry]`（seed 16600000・16700000、bad は SV_B1_WORDS）。言語パックは `tools/de_b1_sv.py`・`tools/de_b1_xl_sv.py`（du で話しかける、時刻は「kl. 18.00」で Uhr を書かない）。スウェーデン語は ä・ö を使うので、パックに自前の GERMAN（ü・ß とドイツ語の語。den・dem・man・er は外す）を置き、de_b1_xl.residue がそれを使う（ほかの言語はこれまでどおり）。catalog は `python3 tools/se_b1_catalog.py`
NO / DTZ・Goethe-Zertifikat B1（ノルウェー語（ブークモール）の説明）— country `no`、subject `dtz`（grade lese・sprachbausteine-grammatikk-og-ordforrad・skrive-og-snakke）と `goethe-zertifikat-b1`（grade lese・grammatikk・ordforrad・skrive-og-snakke）。`python3 tools/drv.py nb-dtz|nb-b1 <grade> [slug|番号] [--dry]`（seed 16800000・16900000、bad は NB_B1_WORDS（ノルウェー語でもある meningen・hvilket・ikke は止めない））。言語パックは `tools/de_b1_nb.py`・`tools/de_b1_xl_nb.py`（スウェーデン語版を Apertium swe-nob で訳し、手で直した。GERMAN はスウェーデン語版と同じ自前のもの。用語は leddsetning・helsetning・perfektum partisipp・hankjønn/hunkjønn/intetkjønn・entall/flertall・offentlige etater）。catalog は `python3 tools/no_b1_catalog.py`（no_catalog.py も最後に呼ぶ）
同じ言語の国（2026-12-22）：スペイン語版を mx・ar、フランス語版を be-fr、オランダ語版を be-vl にも（drv.L_B1_CC。CONF["es-dtz-mx"] など、seed は元 + 30000 × 番号、region で語を直す：mx・ar は piso → departamento・fianza → depósito・tique → ticket、ar は voseo（drv._VOS、„…“ と本文の外だけ。小文字の命令形は 3 人称と同じ形なので変えない）、vl は bonnetje → kasticket）。`python3 tools/drv.py es-b1-ar <grade>`、catalog は `python3 tools/l_b1_catalog.py`。de_b1_es・fr・nl を直したら、これらも作り直す
各国の反映：deploy.yml は前回成功した反映のコミット（gh run list の success）から差分を取る（キューで取り消された実行の単元も落ちない）。workflow_dispatch の since に任意のコミットを渡すと、そこからの差分を送る

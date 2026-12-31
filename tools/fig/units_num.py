"""Which unit gets which number figures (assets/fig-num.js). One line for each unit:  slug | question types | lab
Question types: fig-num.js T.* with arguments (nl:add:20). Lab: "name", "name:first mode" or "name=only,these,modes". Either part may be empty.
Units in inc/fig/{country}.json (geometry: fig.js) and the 40 units of inc/solved-trial.json are left out."""
import json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CC = {"us": {"lang": "en", "subject": "math", "o": {}}, "uk": {"lang": "en-gb", "subject": "maths", "o": {"cur": "gbp"}},
      "au": {"lang": "en-au", "subject": "maths", "o": {"cur": "aud", "sep": 10000, "th": "\u00a0"}},
      "ca-on": {"lang": "en-ca", "subject": "math", "o": {"cur": "cad", "sep": 10000, "th": "\u00a0"}},
      "ie": {"lang": "en-ie", "subject": "maths", "o": {"cur": "eur"}},
      "nz": {"lang": "en-nz", "subject": "maths", "o": {"cur": "nzd", "sep": 10000, "th": "\u00a0"}},
      "sg": {"lang": "en-sg", "subject": "maths", "o": {"cur": "sgd", "sep": 10000, "th": "\u00a0", "tsep": ".", "t24": ""}},
      "in": {"lang": "en-in", "subject": "maths", "o": {"cur": "inr", "lakh": 1}},
      "za": {"lang": "en-za", "subject": "maths", "o": {"cur": "zar", "sep": 1000, "th": "\u00a0", "dec": ","}},
      "ph": {"lang": "en-ph", "subject": "math", "o": {"cur": "php", "sep": 1000}},
      "de": {"lang": "de", "subject": "mathe", "o": {"cur": "eur", "csuf": "ct", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ","}},
      "fr": {"lang": "fr", "subject": "maths", "o": {"cur": "eur", "csuf": "c", "x10": 1, "sep": 1000, "th": "\u00a0", "dec": ",", "br": 1}},
      "es": {"lang": "es", "subject": "matematicas", "o": {"cur": "eur", "csuf": "c", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ",", "ov": 1}},
      "it": {"lang": "it", "subject": "matematica", "o": {"cur": "eur", "csuf": "c", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ",", "ov": 1}},
      "kr": {"lang": "ko", "subject": "math", "o": {"x10": 9, "sep": 10000, "cset": 1, "mr": 1}},
      "mx": {"lang": "es-mx", "subject": "matematicas", "o": {"cur": "mxn", "sep": 1000, "th": "\u00a0", "ov": 1}},
      "ar": {"lang": "es-ar", "subject": "matematica", "o": {"sep": 10000, "th": ".\u2060", "dec": ",", "ov": 1}},
      "id": {"lang": "id", "subject": "matematika", "o": {"cur": "idr", "x10": 1, "sep": 1000, "th": ".\u2060", "dec": ","}},
      "vn": {"lang": "vi", "subject": "toan", "o": {"cur": "vnd", "x10": 1, "mr": 1, "ov": 1, "sep": 10000, "th": "\u00a0", "dec": ","}},
      "tr": {"lang": "tr", "subject": "matematik", "o": {"cur": "try", "csuf": "kuruş", "x10": 1, "sep": 1000, "th": ".\u2060", "dec": ",", "tsep": ".\u2060", "h24": 1}},
      "th": {"lang": "th", "subject": "math", "o": {"cur": "thb", "sep": 1000, "tsep": ".", "h24": 1}},
      "nl": {"lang": "nl", "subject": "rekenen", "o": {"cur": "eur", "csuf": "c", "epre": 1, "x10": 1, "sep": 10000, "th": ".\u2060", "dec": ",", "tsep": ".\u2060", "h24": 1}},
      "pl": {"lang": "pl", "subject": "matematyka", "o": {"cur": "pln", "csuf": "gr", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ",", "h24": 1}},
      "se": {"lang": "sv", "subject": "matematik", "o": {"cur": "sek", "csuf": "öre", "x10": 1, "mil": 1, "sep": 1000, "th": "\u00a0", "dec": ",", "tsep": ".\u2060", "h24": 1}},
      "at": {"lang": "de-at", "subject": "mathematik", "o": {"cur": "eur", "csuf": "c", "x10": 1, "sep": 10000, "th": "\u00a0", "dec": ","}},
      "ch": {"lang": "de-ch", "subject": "mathematik", "o": {"cur": "chf", "csuf": "Rp.", "x10": 1, "sep": 1000, "th": "’"}},
      "dk": {"lang": "da", "subject": "matematik", "o": {"cur": "dkk", "csuf": "øre", "x10": 1, "sep": 1000, "th": ".\u2060", "dec": ",", "tsep": ".\u2060", "h24": 1}},
      "no": {"lang": "nb", "subject": "matematikk", "o": {"cur": "nok", "csuf": "øre", "x10": 1, "mil": 1, "sep": 1000, "th": "\u00a0", "dec": ",", "tsep": ".\u2060", "h24": 1}},
      "br": {"lang": "pt", "subject": "matematica", "o": {"cur": "brl", "sep": 1000, "th": ".\u2060", "dec": ","}}}      # 1.000: the word joiner keeps loc() from reading the dot as a decimal point
UNITS = {}
UNITS["us"] = """
[kindergarten]
counting-to-20|frame:show:20|ten=fr10
counting-to-100|nl:hop:10|line=hop
writing-numbers-0-to-20|frame:show:20|ten=fr10
comparing-numbers|nl:cmp:10 frame:show|ten=fr10
addition-within-10|frame:add:10|ten=fr10
subtraction-within-10|frame:sub:10|ten=fr10
make-10|frame:make10|ten=fr10
decompose-numbers-to-10|frame:make10 frame:add:10|ten=fr10
add-and-subtract-within-5|frame:add:5 frame:sub:5|ten=fr10
teen-numbers-tens-and-ones|ten:teen frame:show:20|ten
sort-and-count|data:tally|
[grade-1]
addition-subtraction-within-20|frame:add:20 nl:add:20 frame:sub:20|ten=fr10
word-problems-within-20|nl:add:20 frame:add:20|line=add20
add-three-numbers|frame:make10 frame:add:20|ten=fr10
place-value-tens-ones|ten:2 ten:ex ten:teen|ten=b10
count-to-120|nl:more:1 nl:hop:10 nl:more:10|line=hop
compare-two-digit-numbers|nl:cmp:100 nl:near:100 ten:2|ten=b10
add-within-100|nl:add:100:p ten:2|line=add100
ten-more-ten-less|nl:more:10 ten:2|ten=b10
subtract-multiples-of-10|nl:more:10 nl:add:100:m|line=add100
telling-time-hour-half-hour|clock:h clock:half|clock=read
measuring-length|conv:mm:w|
equal-sign-missing-numbers|bal:eq|line=add20
addition-subtraction-strategies|frame:add:20 frame:make10 nl:add:20|ten=fr10
organize-data|data:tally|
halves-and-fourths|shade:part:lo|frac=one
[grade-2]
addition-subtraction-facts|nl:add:20 frame:add:20 frame:sub:20|ten=fr10
add-subtract-within-100|nl:add:100 nl:more:10|line=add100
word-problems-within-100|nl:add:100|line=add100
place-value|ten:3 ten:2 nl:int:1000|ten=b10
counting-money|money:mid money:small|
telling-time-5-minutes|clock:five clock:q|clock=read
add-subtract-within-1000|nl:more:100 nl:add:1000|ten=b10
compare-three-digit-numbers|nl:cmp:1000 nl:near:1000|ten=b10
skip-counting|nl:hop:lo nl:hop:10|line=hop
arrays-repeated-addition|arr:add|array=mul
measuring-length|conv:mm+ft:w|units=ft,yd
length-word-problems|nl:add:100|line=add100
graphs-and-line-plots|data:bar:1 data:pic data:bar:2|
halves-thirds-fourths|shade:part:mid|frac=one
[grade-3]
multiplication-facts|arr:mul nl:hop|array=mul
division-facts|arr:div|array=mul
rounding|nl:round:10 nl:round:100|line=round
fractions|nl:frac shade:part shade:eq|frac=one,cmp
telling-time|clock:one clock:el clock:five|clock
add-subtract-within-1000|nl:add:1000 nl:more:100|ten=b10
two-step-word-problems|nl:add:100 arr:mul|line=add100
picture-and-bar-graphs|data:bar data:pic|
line-plots-measurement|nl:mixed conv:mm:w|frac=one
mass-and-volume|conv:kg+L:r|units=kg,L
multiply-by-multiples-of-10|shift:mul10:w arr:mul|slide
properties-of-multiplication|arr:mul arr:fac|array=mul
partition-shapes|shade:part|frac=one
[grade-4]
multi-digit-multiplication|shift:mul:w arr:mul|array=big
long-division|arr:div|array=mul
equivalent-fractions|shade:eq nl:frac|frac=one,cmp
compare-fractions|shade:eq nl:frac|frac=cmp
add-subtract-fractions|shade:add shade:sub nl:mixed|frac=add
multiply-fractions-by-whole-numbers|shade:mulw nl:ofn|frac=one
decimals-tenths-hundredths|nl:dec nl:dec:2 pct:d+f|pct=grid
place-value-rounding|nl:round:1000 shift:mul:w nl:round:100|line=round
add-subtract-multi-digit|nl:add:1000 nl:more:100|ten=b10
factors-multiples-prime|arr:fac nl:hop|array=mul
multiplicative-comparison-word-problems|arr:mul arr:div|array=mul
measurement-conversions|conv:km+cm+mm+kg+L shift:convS:us conv:ft+lb+yd+gal+h|units=km,cm,mm,kg,L,ft,yd,lb,gal,qt,h
number-shape-patterns|nl:seq nl:hop:any|line=hop
line-plots-fractions|nl:mixed shade:add|frac=add
[grade-5]
add-subtract-fractions-unlike|shade:addu shade:subu|frac=add
multiply-fractions|fxf nl:ofn shade:mulw|frac=mul
divide-fractions|shade:divu shade:share|frac=one
add-subtract-decimals|nl:dec nl:dec:2|pct=grid
coordinate-plane|q1:pt q1:slide|q1
multiply-divide-decimals|shift:mul+div|slide
numerical-expressions|bal:eq|
multi-digit-multiplication|shift:mul:w arr:mul|array=big
long-division-two-digit-divisors|shift:div:w arr:div|slide
decimal-place-value-rounding|nl:roundd:1 nl:roundd:01 shift:mul+div nl:roundd:001|slide
fractions-as-division|shade:share nl:mixed|frac=one
multiplication-as-scaling|nl:ofn fxf|frac=mul
measurement-conversions|conv:km+cm+mm+kg+L shift:convS+convB:us conv:ft+lb+yd+gal+qt+h|units=km,cm,mm,kg,L,ft,yd,lb,gal,qt,h
patterns-and-relationships|nl:seq rate:prop|ratio=line
line-plots-fractions|nl:mixed shade:add|frac=add
[grade-6]
ratios|ratio:rec|ratio
unit-rates|ratio:rate rate:dt+pay|ratio=line
ratio-tables|ratio:rec|ratio
percents|ratio:pct pct:p+d ratio:whole|pct=grid,of
divide-fractions-by-fractions|shade:divu|frac=mul
gcf-and-lcm|nl:lcm arr:fac|line=hop
negative-numbers|nl:neg nl:temp nl:opp|line=neg
one-step-equations|bal:one|bal
writing-evaluating-expressions|nl:nth|
absolute-value-and-ordering|nl:abs nl:neg nl:nfrac|line=neg
inequalities|ineq|
mean-median-mode-range|data:mean data:median|data=mean,dots
decimal-operations|shift:mul+div nl:dec:2|slide
converting-units-with-ratios|conv:km+cm+kg+L shift:convS+convB:us conv:ft+lb+yd+gal+qt+h+mi|units
[grade-7]
adding-and-subtracting-integers|nl:add:neg nl:subn nl:temp|line=neg
multiplying-and-dividing-integers|nl:mulneg|line=neg
two-step-equations|bal:two|bal
proportional-relationships|ratio:rec rate:prop+pay+dt|ratio
percent-problems|ratio:pct ratio:whole pct:p|pct=of,chg
simplifying-expressions|tiles:exp|tiles=exp
probability|nl:likely shade:prob shade:prob:pct|chance
two-step-inequalities|ineq:solve|
unit-rates-with-fractions|ratio:rate|ratio=line
rational-number-word-problems|nl:add:neg nl:nfrac nl:temp|line=neg
converting-fractions-to-decimals|nl:fdp pct:f+d|pct=grid
scale-drawings|ratio:scale conv:map|ratio=line
compound-probability|shade:prob|chance
random-sampling||chance
comparing-data-distributions|data:median data:q1 data:q3|data=dots,mean
[grade-8]
linear-equations|bal:both bal:two|bal
systems-of-equations|sys:show sys|graph=sys
slope|line:si rate:prop|graph=line
functions|rate:dt+water nl:nth|graph=line
linear-functions|line:si line:st|graph=line
scientific-notation|shift:sci|slide
square-and-cube-roots|nl:root|
rational-and-irrational-numbers|nl:root nl:irr|
scatter-plots|data:fit|data=fit
[algebra-1]
multi-step-equations|bal:both bal:two|bal
multi-step-and-compound-inequalities|ineq:solve ineq|
absolute-value-equations-and-inequalities|nl:abs shiftg:abs|graph=shift
function-notation|nl:nth line:si|graph=line
domain-and-range|shiftg:root+abs+sq|graph=shift
forms-of-linear-equations|line:si line:st line:par|graph=line
systems-of-linear-equations|sys:show sys|graph=sys
systems-of-linear-inequalities|line:st line:si|graph=sys
simplifying-radicals|nl:root nl:irr|
exponential-growth-and-decay|expo|graph=exp
arithmetic-and-geometric-sequences|nl:seq nl:seq:geo nl:nth|line=hop
polynomial-operations|tiles:exp|tiles=exp
factoring-polynomials|tiles:fac|tiles=exp
solving-quadratics-by-factoring|tiles:fac|tiles=exp
quadratic-formula-and-completing-the-square|tiles:sq shiftg:sq|tiles=sq
graphing-quadratic-functions|shiftg:sq|graph=par
box-plots-and-standard-deviation|data:median data:q1 data:q3|data=dots
correlation-and-residuals|data:fit|data=fit
[geometry]
equations-of-circles|circ:o circ|graph=circ
slopes-of-parallel-and-perpendicular-lines|line:par line:si|graph=line
conditional-probability|venn shade:prob|
[algebra-2]
complex-numbers|vec:cpx|
polynomial-functions-and-zeros|shiftg:cub+sq|graph=shift
polynomial-identities-and-factoring|tiles:fac|tiles=exp
transformations-of-functions|shiftg:abs+sq+cub+root|graph=shift
exponential-functions-and-e|expo shiftg:exp|graph=exp
logarithms-and-their-properties|nl:log shiftg:log|
exponential-and-logarithmic-equations|nl:log expo|graph=exp
sequences-and-series|nl:seq:geo nl:seq nl:nth|line=hop
unit-circle-and-radians|uc:rad uc:deg uc:val|uc
graphs-of-sine-and-cosine|sine|graph=sine
normal-distribution|data:norm|data=norm
statistical-studies-and-margin-of-error|data:norm|data=norm
[precalculus]
rational-functions-and-asymptotes|shiftg:rec|graph=shift
six-trigonometric-functions|uc:val uc:rad|uc
inverse-trigonometric-functions|uc:val|uc
solving-trigonometric-equations|uc:val|uc
sum-and-difference-formulas|uc:rad|uc
complex-numbers-in-polar-form|vec:cpx uc:rad|uc
vectors|vec:tip vec:add+sub|vec
vector-operations|vec:add+sub+scal+neg|vec
conic-sections|circ|graph=circ,par
expected-value|shade:prob|chance
polar-coordinates|uc:rad uc:deg|uc
"""
UNITS["uk"] = """
[year-1]
counting-to-100|nl:more:1 ten:2 nl:hop:10|ten=b10
number-bonds-to-10-and-20|frame:make10 frame:add:10 frame:add:20|ten=fr10
addition-and-subtraction-within-20|frame:add:20 frame:sub:20 nl:add:20|line=add20
counting-in-2s-5s-and-10s|nl:hop:lo|line=hop
halves-and-quarters|shade:part:lo|frac=one
length-height-mass-and-capacity|conv:mm+kg+L:w|
money|money:small|
time|clock:h clock:half|clock=read
[year-2]
place-value-to-100|ten:2 ten:ex nl:int:100|ten=b10
counting-in-2s-3s-5s-and-10s|nl:hop:ks|line=hop
number-bonds-to-20-and-100|frame:make10 frame:add:20 bal:eq|ten=fr10
adding-and-subtracting-2-digit-numbers|nl:add:100 nl:more:10|line=add100
2-5-and-10-times-tables|nl:hop:lo arr:add|array=mul
multiplication-and-division|arr:mul:lo arr:div:lo|array=mul
fractions|shade:part:mid|frac=one
money|money:mid money:small|
telling-the-time-to-5-minutes|clock:five clock:q|clock=read
measuring|conv:mm+kg+L:w|units=cm
pictograms-and-tally-charts|data:pic data:tally|
[year-3]
place-value|ten:3 nl:int:1000 nl:more:100|ten=b10
mental-addition-and-subtraction|nl:more:100 nl:more:10 nl:add:1000|line=add100
column-addition-and-subtraction|nl:add:1000 ten:3|ten=b10
3-4-and-8-times-tables|arr:mul nl:hop|array=mul
multiplication-and-division|arr:mul arr:div|array=mul
fractions|shade:part shade:eq nl:frac|frac=one,cmp
tenths-and-adding-fractions|nl:dec shade:add shade:sub|frac=add
measuring-length-mass-and-capacity|conv:cm+mm+kg+L:r conv:cm+mm+kg+L:e|units=cm,mm,kg,L
money|money:big money:change|
telling-the-time|clock:one clock:five:w clock:24 clock:el|clock
bar-charts-and-pictograms|data:bar data:pic|
[year-4]
coordinates|q1:pt q1:slide|q1
times-tables|arr:mul nl:hop|array=mul
place-value|shift:mul+div:w nl:neg nl:int:1000|slide
rounding|nl:round:10 nl:round:100 nl:round:1000 nl:roundd:1|line=round
column-addition-and-subtraction|nl:add:1000 nl:more:100|ten=b10
mental-multiplication-and-division|arr:mul arr:div shift:mul:w|array=mul
short-multiplication|arr:mul|array=big
fractions|shade:eq shade:add nl:ofn shade:sub|frac=one,cmp,add
decimals|nl:dec nl:dec:2 pct:d+f shift:div|pct=grid
money|money:big money:change|
converting-units|conv:km+cm+mm+kg+L shift:convS conv:h+km+kg|units=km,cm,mm,kg,L,h
time-12-and-24-hour-clock|clock:24 clock:el clock:one|clock
bar-charts-and-time-graphs|data:bar data:pic|
[year-5]
place-value-to-a-million|shift:mul+div:w nl:neg nl:temp|slide
rounding|nl:round:1000 nl:roundd:1 nl:roundd:01|line=round
column-addition-and-subtraction|nl:add:1000|ten=b10
factors-multiples-and-primes|arr:fac nl:hop:any|array=mul
multiplication|arr:mul|array=big
multiply-and-divide-by-10-100-1000|shift:mul+div|slide
short-division|arr:div|array=mul
equivalent-fractions-and-mixed-numbers|shade:eq nl:mixed nl:frac:up|frac=one,cmp
adding-and-subtracting-fractions|shade:add shade:sub|frac=add
multiplying-fractions|shade:mulw nl:ofn|frac=one
decimals-and-percentages|pct:p+d+f nl:fdp:p|pct=grid
converting-units|conv:km+cm+mm+kg+L shift:convS+convB conv:h+km+kg+mi|units=km,cm,mm,kg,L,h,mi
[year-6]
place-value-and-rounding|nl:round:1000 nl:neg nl:roundd:01|line=round,neg
long-multiplication|shift:mul:w arr:mul|array=big
long-division|arr:div shift:div:w|slide
order-of-operations|bal:eq|
factors-multiples-and-primes|arr:fac nl:lcm|array=mul
simplifying-and-comparing-fractions|shade:eq nl:mixed nl:frac|frac=cmp,one
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
multiplying-and-dividing-fractions|fxf shade:share nl:ofn|frac=mul
fractions-decimals-and-percentages|pct:p+d+f nl:fdp|pct=grid
decimal-calculations|shift:mul+div nl:dec:2|slide
percentages-of-amounts|ratio:pct pct:p|pct=of
ratio-and-proportion|ratio:rec ratio:scale|ratio
algebra|bal:one bal:two nl:nth|bal
converting-units|conv:km+cm+mm+kg+L shift:convS+convB conv:h+mi|units=km,cm,mm,kg,L,h,mi
pie-charts-and-line-graphs|data:pie|
mean|data:mean|data=mean
[year-7]
place-value-and-ordering|nl:dec:2 shift:mul+div nl:roundd:01|slide
negative-numbers|nl:add:neg nl:neg nl:subn nl:temp|line=neg
order-of-operations|bal:eq|
factors-multiples-and-primes|nl:lcm arr:fac|line=hop
powers-and-roots|nl:root|
rounding-and-estimation|nl:roundd:01 nl:round:100 nl:roundd:1|line=round
fractions-decimals-and-percentages|pct:p+d+f nl:fdp|pct=grid
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
multiplying-and-dividing-fractions|fxf shade:divu|frac=mul
percentages-of-amounts|ratio:pct ratio:whole|pct=of,chg
algebraic-notation-and-substitution|nl:nth|
simplifying-expressions|tiles:exp|tiles=exp
solving-equations|bal:one bal:two|bal
sequences|nl:seq nl:nth|line=hop
ratio-and-proportion|ratio:rec ratio:scale|ratio
coordinates-and-straight-line-graphs|line:si|graph=line
averages-and-range|data:mean data:median|data=mean,dots
probability|nl:likely shade:prob venn:lo|chance
[year-8]
standard-form|shift:sci|slide
expanding-and-factorising|tiles:exp tiles:fac|tiles=exp
equations-with-unknowns-on-both-sides|bal:both|bal
inequalities|ineq ineq:solve|
linear-graphs|line:si line:par|graph=line
percentage-change-and-interest|ratio:pct|pct=chg,of
direct-and-inverse-proportion|ratio:rec rate:prop|ratio
speed-distance-and-time|rate:dt ratio:rate|ratio=line
probability-of-combined-events|shade:prob venn|chance
frequency-tables-and-charts|data:pie data:bar|
units-and-scale-drawings|conv:km+cm+mm+kg+L ratio:scale shift:convS+convB conv:map|units=km,cm,mm,kg,L,mi
[year-9]
arithmetic-and-geometric-sequences|nl:seq nl:seq:geo nl:nth|line=hop
compound-interest-and-growth|expo|graph=exp
expanding-and-factorising-quadratics|tiles:fac tiles:exp|tiles=exp
quadratic-graphs|shiftg:sq|graph=par
ratio-problems-and-best-buys|ratio:rec ratio:rate|ratio
real-life-graphs|rate:dt+water+pay|graph=line
rounding-and-error-intervals|nl:err nl:roundd:01|line=round
scatter-graphs-and-correlation|data:fit|data=fit
simultaneous-equations|sys:show sys|graph=sys
[year-10]
coordinate-geometry|line:si line:par line:st|graph=line
cubic-reciprocal-and-exponential-graphs|shiftg:cub+rec+exp|graph=shift
direct-and-inverse-proportion|rate:prop ratio:rec|ratio
inequalities|ineq:solve ineq|
probability-tree-diagrams|shade:prob|chance
quadratic-graphs-and-turning-points|shiftg:sq|graph=par
solving-quadratic-equations|tiles:fac tiles:sq|tiles
standard-form|shift:sci|slide
surds|nl:root nl:irr|
[year-11]
cumulative-frequency-and-box-plots|data:median data:q1 data:q3|data=dots
equation-of-a-circle|circ:o|graph=circ
exponential-growth-and-decay|expo|graph=exp
sequences|nl:nth nl:seq nl:seq:geo|line=hop
transformations-of-graphs|shiftg:abs+sq+cub|graph=shift
vectors|vec:add+sub+scal+neg|vec
vector-proof|vec:add+sub+scal|vec
velocity-time-graphs|rate:vt|
venn-diagrams-and-set-notation|venn|
[year-12]
differentiation|tan|calc=tan
equations-and-inequalities|ineq:solve sys|graph=sys
exponentials-and-logarithms|nl:log expo shiftg:exp|graph=exp
graphs-and-transformations|shiftg:abs+sq+cub+rec|graph=shift
indices-and-surds|nl:irr nl:root|
integration|integ|calc=area
kinematics|rate:vt|
polynomials-and-the-factor-theorem|shiftg:cub|graph=shift
probability|venn|chance
quadratics|shiftg:sq tiles:sq|graph=par
statistical-sampling-and-data|data:median data:q1 data:q3|data=dots,fit
straight-lines-and-circles|circ line:st line:par|graph=circ,line
trigonometry|sine:lo:deg uc:val|graph=sine
vectors|vec:add+sub+scal+neg vec:tip|vec
[year-13]
conditional-probability|venn|
differentiation-techniques|tan|calc=tan
functions-and-modulus|shiftg:abs|graph=shift
hypothesis-testing-normal-and-correlation|data:norm data:fit|data=norm,fit
integration-techniques|integ|calc=area
moments-and-friction|moment|seesaw
normal-distribution|data:norm|data=norm
numerical-methods||calc=area
product-and-quotient-rules|tan|calc=tan
radians-arcs-and-sectors|uc:rad uc:deg|uc
sequences-and-series|nl:seq:geo nl:nth|line=hop
trigonometric-functions-and-formulae|uc:val sine|uc
"""
UNITS["au"] = """
[foundation]
repeating-patterns|pat:2 pat:3|
numbers-to-20|frame:show:20|ten=fr10
subitising-to-5|frame:show:5 frame:add:5|ten=fr10
counting-and-comparing-collections|nl:cmp:10 frame:show|ten=fr10
part-part-whole-to-10|frame:make10 frame:add:10|ten=fr10
adding-and-taking-away|frame:add:10 frame:sub:10|ten=fr10
sorting-and-data|data:tally|
[year-1]
repeating-patterns|pat:3 pat:2|
numbers-to-120|nl:more:1 nl:hop:10 nl:more:10|line=hop
tens-and-ones|ten:2 ten:ex ten:teen|ten=b10
addition-and-subtraction-within-20|frame:add:20 nl:add:20 frame:sub:20|ten=fr10
skip-counting-by-2s-5s-and-10s|nl:hop:lo nl:hop:10|line=hop
word-problems-and-money|nl:add:20 money:small|line=add20
sharing-and-grouping|arr:add|array=mul
data-and-tally-marks|data:tally|
[year-2]
place-value-to-1000|ten:3 ten:2 nl:int:1000|ten=b10
addition-and-subtraction-facts-to-20|nl:add:20 frame:add:20 frame:sub:20|ten=fr10
adding-and-subtracting-2-digit-numbers|nl:add:100 nl:more:10|line=add100
word-problems-and-number-sentences|nl:add:100 bal:eq|line=add100
twos-doubling-and-halving|nl:hop:lo arr:add|array=mul
multiplying-and-dividing-with-groups|arr:mul:lo arr:div:lo|array=mul
money|money:mid money:small|
halves-quarters-and-eighths|shade:part:lo|frac=one
number-patterns|nl:hop:lo nl:hop:10|line=hop
telling-the-time-to-the-quarter-hour|clock:q clock:half clock:h|clock=read
data-tables-and-graphs|data:bar:1 data:pic data:tally|
[year-3]
place-value-to-10000|ten:3 shift:mul10:w nl:near:1000|ten=b10
adding-and-subtracting|nl:add:1000 nl:more:100|ten=b10
mental-strategies-and-number-sentences|nl:add:100 bal:eq nl:more:100|line=add100
multiplication-facts-3-4-5-and-10|arr:mul nl:hop|array=mul
multiplying-and-dividing|arr:div arr:mul|array=mul
fractions|shade:part nl:frac shade:eq|frac=one,cmp
money|money:big money:change|
measuring-length-mass-and-capacity|conv:cm+mm+kg+L:r conv:cm+mm+kg+L:e|units=cm,mm,kg,L
telling-the-time|clock:one clock:five:w clock:el|clock
data-and-graphs|data:bar data:pic|
[year-4]
multiplication-facts-to-10-x-10|arr:mul nl:hop|array=mul
decimals-tenths-and-hundredths|nl:dec nl:dec:2 pct:d+f|pct=grid
equivalent-fractions|shade:eq nl:frac|frac=one,cmp
multiplication-and-division-strategies|arr:mul arr:div|array=big
adding-and-subtracting-large-numbers|nl:add:1000 nl:more:100|ten=b10
multiplying-and-dividing-by-10-and-100|shift:mul+div:w|slide
counting-by-fractions-and-mixed-numerals|nl:mixed nl:frac:up|frac=one
rounding-and-estimation|nl:round:10 nl:round:100 nl:round:1000|line=round
money-and-financial-problems|money:big money:change|
number-sentences-addition-and-subtraction|bal:eq nl:add:100|line=add100
reading-scales-and-temperature|conv:cm+mm+kg+L:r nl:temp conv:cm+mm+kg+L:e|units=cm,mm,kg,L
time-am-pm-and-duration|clock:el clock:one clock:five:w|clock
data-and-graphs|data:bar data:pic|
chance|nl:likely shade:prob|chance
[year-5]
decimals|nl:dec:2 nl:roundd:1 shift:div|slide
factors-and-multiples|arr:fac nl:hop:any|array=mul
comparing-fractions|nl:mixed shade:eq nl:frac:up|frac=cmp,one
percentages|pct:p+d+f ratio:pct|pct=grid,of
adding-and-subtracting-fractions|shade:add shade:sub|frac=add
multiplication|arr:mul shift:mul:w|array=big
division|arr:div shift:div:w|array=mul
estimation-and-money-problems|nl:round:1000 money:change nl:round:100|line=round
number-sentences-multiplication-and-division|bal:one arr:div|bal
metric-units|conv:km+cm+mm+kg+L shift:convS+convB conv:cm+mm+kg+L:e|units=km,cm,mm,kg,L
12-and-24-hour-time|clock:24 clock:el clock:one|clock
line-graphs-and-data|rate:dt data:bar|
chance|shade:prob nl:likely|chance
[year-6]
integers-and-negative-numbers|nl:neg nl:temp nl:opp|line=neg
prime-composite-and-square-numbers|arr:fac nl:hop:any|array=mul
comparing-and-ordering-fractions|nl:mixed shade:eq nl:nfrac|frac=cmp
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
adding-and-subtracting-decimals|nl:dec:2 nl:roundd:1 nl:dec|pct=grid
multiplying-and-dividing-decimals-by-powers-of-10|shift:mul+div|slide
percentages-of-quantities|ratio:pct pct:p nl:ofn|pct=of,grid
estimation-and-financial-problems|nl:round:1000 money:change nl:roundd:1|line=round
multiplying-and-dividing-larger-numbers|shift:mul:w shift:div:w arr:div|array=big
number-patterns|nl:seq nl:nth|line=hop
order-of-operations-and-equations|bal:eq bal:one|bal
converting-metric-units|conv:km+cm+mm+kg+L shift:convS+convB|units=km,cm,mm,kg,L
timetables-and-itineraries|clock:24 clock:el|clock
interpreting-data|data:bar data:pie|
probability|nl:likely shade:prob:pct shade:prob|chance
[year-7]
square-numbers-and-square-roots|nl:root|
prime-factorisation-and-index-notation|arr:fac nl:lcm|array=mul
fractions-decimals-and-percentages|pct:p+d+f nl:fdp|pct=grid
rounding-and-estimation|nl:roundd:01 nl:roundd:1 nl:round:1000|line=round
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
multiplying-and-dividing-fractions|fxf shade:divu|frac=mul
percentages-and-discounts|ratio:pct ratio:whole pct:p|pct=of,chg
adding-and-subtracting-integers|nl:add:neg nl:subn nl:temp|line=neg
ratios|ratio:rec ratio:scale|ratio
formulas-and-substitution|nl:nth rate:prop|
algebraic-expressions|tiles:exp nl:nth|tiles=exp
solving-linear-equations|bal:one bal:two|bal
mean-median-mode-and-range|data:mean data:median|data=mean,dots
stem-and-leaf-plots|data:median|data=dots
probability|shade:prob:pct nl:likely shade:prob|chance
[year-8]
irrational-numbers-and-recurring-decimals|nl:irr nl:root|
integers-and-rational-numbers|nl:add:neg nl:mulneg nl:nfrac nl:subn|line=neg
percentages-profit-and-loss|ratio:pct ratio:whole|pct=chg,of
expanding-and-factorising|tiles:exp tiles:fac|tiles=exp
linear-equations|bal:both bal:two|bal
linear-inequalities|ineq ineq:solve|
time-zones-and-duration|clock:el clock:24|clock
rates|ratio:rate rate:dt+water+pay|ratio=line
sampling-and-data|data:median data:mean|data=dots,mean
probability-of-two-events|venn:lo venn shade:prob|chance
[year-9]
real-numbers-and-surds|nl:irr nl:root|
expanding-and-factorising-quadratics|tiles:fac tiles:exp|tiles=exp
quadratic-graphs|shiftg:sq|graph=par
real-life-graphs|rate:dt+water+pay|graph=line
scientific-notation|shift:sci|slide
ratio-rates-and-best-buys|ratio:rec ratio:rate|ratio
comparing-data-sets|data:mean data:median|data=dots,mean
compound-events-and-tree-diagrams|shade:prob venn|chance
[year-10]
simultaneous-equations|sys:show sys|graph=sys
inequalities|ineq:solve ineq|
exponential-and-other-non-linear-graphs|expo shiftg:exp circ:o|graph=exp,circ
growth-and-decay|expo|graph=exp
box-plots|data:median data:q1 data:q3|data=dots
scatterplots-and-correlation|data:fit|data=fit
venn-diagrams-and-conditional-probability|venn|
solving-quadratic-equations|tiles:fac tiles:sq|tiles
[year-11]
quadratics|shiftg:sq tiles:sq|graph=par
equations-and-inequalities|ineq:solve sys|graph=sys
polynomials-and-the-factor-theorem|shiftg:cub|graph=shift
graphs-and-transformations|shiftg:abs+sq+cub+rec|graph=shift
straight-lines-and-circles|circ line:st line:par|graph=circ,line
probability|venn|chance
trigonometry|sine:lo:deg uc:val|graph=sine
radians-arcs-and-sectors|uc:rad uc:deg|uc
exponentials-and-logarithms|nl:log expo shiftg:exp|graph=exp
sequences-and-series|nl:seq nl:seq:geo nl:nth|line=hop
differentiation|tan|calc=tan
vectors|vec:tip vec:add+sub+scal|vec
[year-12]
differentiation-techniques|tan|calc=tan
integration|integ|calc=area
conditional-probability|venn|
normal-distribution|data:norm|data=norm
functions-and-modulus|shiftg:abs|graph=shift
trigonometric-functions-and-formulae|uc:val sine|uc
integration-techniques|integ|calc=area
kinematics|rate:vt|calc=area
"""
UNITS["ca-on"] = """
[grade-1]
numbers-to-50|ten:2 ten:ex nl:near:20|ten=b10
counting-and-estimating-to-50|nl:hop:lo nl:more:1 frame:show:20|line=hop
addition-and-subtraction-facts-to-10|frame:add:10 frame:sub:10 frame:make10|ten=fr10
adding-and-subtracting-to-20|frame:add:20 nl:add:20 frame:sub:20|ten=fr10
word-problems-to-50|nl:add:20 frame:add:20|line=add20
equal-groups-and-fair-shares|arr:add arr:div:lo|array=mul
patterns|pat:2+3 nl:hop:lo|line=hop
equal-and-not-equal|bal:eq|line=add20
sorting-and-graphs|data:tally|
probability|nl:likely:3|
money|money:small|
[grade-2]
numbers-to-200|ten:3 ten:2 nl:near:100|ten=b10
counting-to-200|nl:hop:10 nl:hop:lo nl:more:10|line=hop
addition-and-subtraction-facts-to-20|frame:add:20 nl:add:20 frame:sub:20|ten=fr10
adding-and-subtracting-to-100|nl:add:100 nl:more:10|line=add100
equal-groups-and-sharing|arr:mul:lo arr:div:lo arr:add|array=mul
fractions-and-fair-shares|shade:part:mid shade:share|frac=one
patterns|nl:hop:lo nl:seq|line=hop
equality-and-missing-numbers|bal:eq nl:add:100|line=add100
data-and-graphs|data:tally data:bar:1|
probability|nl:likely:3|
measuring-length|conv:cm+mm:w|units=cm
time|clock:h clock:half conv:h|clock
money|money:mid money:small|
[grade-3]
multiplication-facts-for-2-5-and-10|nl:hop:lo arr:mul:lo|array=mul
numbers-to-1000|ten:3 nl:near:1000 nl:int:1000|ten=b10
adding-and-subtracting-to-1000|nl:add:1000 nl:more:100|ten=b10
multiplication-and-division|arr:div arr:mul|array=mul
fractions-and-fair-shares|shade:share shade:part shade:eq|frac=one,cmp
rounding-and-estimating|nl:round:10 nl:round:100|line=round
patterns|nl:seq nl:hop:any|line=hop
equations-and-equivalence|bal:eq nl:add:100|line=add100
money-and-making-change|money:change money:big|
telling-time|clock:one clock:five clock:q|clock=read
mass-and-capacity|conv:kg+L:r conv:kg+L:e|units=kg,L
data-and-graphs|data:bar data:pic|
probability|nl:likely:w|chance
[grade-4]
multiplication-facts-to-10-x-10|arr:mul nl:hop|array=mul
numbers-to-10000|ten:3 shift:mul10:w nl:near:1000|ten=b10
rounding-and-estimating|nl:round:100 nl:round:1000 nl:round:10|line=round
adding-and-subtracting-to-10000|nl:add:1000 nl:more:100|ten=b10
multiplying-by-one-digit-numbers|arr:mul shift:mul10:w|array=big
dividing-by-one-digit-numbers|arr:div|array=mul
fractions|nl:frac shade:eq shade:part|frac=one,cmp
decimal-tenths|nl:dec nl:roundd:1 pct:d|pct=grid
patterns|nl:seq nl:hop:any|line=hop
equations-and-inequalities|bal:one bal:eq|bal
data-and-graphs|data:bar data:mean data:median|data=mean
probability|nl:likely:w|chance
coordinates-and-transformations|q1:pt q1:slide|q1
mass-capacity-and-metric-units|conv:kg+L:r conv:kg+L conv:kg+L:e|units=kg,L
elapsed-time|clock:el clock:one|clock
money-and-financial-literacy|money:change money:big|
[grade-5]
multiplication-facts-to-12-x-12|arr:mul arr:fac|array=mul
numbers-to-100000|nl:round:1000 shift:mul10:w nl:near:1000|slide
adding-and-subtracting-whole-numbers-and-decimals|nl:dec:2 nl:add:1000 nl:dec|pct=grid
multiplying-two-digit-numbers|shift:mul:w arr:mul|array=big
dividing-by-two-digit-numbers|arr:div shift:div:w|slide
equivalent-fractions-and-mixed-numbers|nl:mixed shade:eq|frac=cmp,one
decimals-to-hundredths|nl:dec:2 pct:d+f nl:roundd:1|pct=grid
fractions-decimals-and-percents|pct:p+d+f nl:fdp|pct=grid
multiplying-and-dividing-with-unit-fractions|shade:divu shade:mulw nl:ofn|frac=mul
ratios-and-rates|ratio:rec ratio:rate|ratio
patterns|nl:seq nl:nth|line=hop
expressions-equations-and-inequalities|bal:one ineq|bal
data-and-graphs|data:mean data:median data:bar|data=mean
probability|shade:prob nl:likely|chance
coordinates-and-transformations|q1:slide q1:pt|q1
metric-conversions|conv:km+cm+mm+kg+L shift:convS conv:cm+mm+kg+L:e|units=km,cm,mm,kg,L
financial-literacy|ratio:pct money:change|pct=of
[grade-6]
fractions-decimals-and-percents|pct:p+d+f nl:fdp ratio:pct|pct=grid,of
integers|nl:neg nl:temp nl:opp|line=neg
large-numbers-and-decimals|nl:roundd:01 nl:round:1000 nl:roundd:001|line=round
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
adding-and-subtracting-decimals|nl:dec:2 nl:dec nl:roundd:1|pct=grid
multiplying-and-dividing-decimals|shift:mul+div|slide
multiplying-and-dividing-with-fractions|fxf shade:divu nl:ofn|frac=mul
factors-primes-and-divisibility|arr:fac nl:hop:any|array=mul
ratios-rates-and-percents|ratio:rec ratio:pct ratio:rate|ratio
patterns-and-expressions|nl:nth nl:seq|line=hop
equations-and-inequalities|bal:one bal:two ineq|bal
metric-units-and-time|conv:km+cm+mm+kg+L shift:convS+convB clock:el|units=km,cm,mm,kg,L,h
data-and-graphs|data:mean data:median data:bar|data=mean,dots
probability|shade:prob shade:prob:pct nl:likely|chance
financial-literacy|ratio:pct money:change|pct=of,chg
[grade-7]
powers-and-large-numbers|shift:mul nl:round:1000|slide
perfect-squares-and-square-roots|nl:root|
comparing-fractions-and-decimals|nl:nfrac nl:fdp nl:mixed|frac=cmp
fractions-decimals-and-percents|ratio:pct pct:p+d+f ratio:whole|pct=grid,of
adding-and-subtracting-integers|nl:add:neg nl:subn nl:temp|line=neg
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
gcf-and-lcm|nl:lcm arr:fac|line=hop
multiplying-and-dividing-fractions|fxf shade:divu|frac=mul
multiplying-and-dividing-decimals|shift:mul+div|slide
proportional-reasoning|ratio:rec ratio:rate rate:prop|ratio
order-of-operations|bal:eq|
linear-growing-patterns|nl:nth nl:seq|line=hop
algebraic-expressions|nl:nth tiles:exp|tiles=exp
equations-and-inequalities|bal:two ineq:solve ineq|bal
circle-graphs-and-data|data:pie data:median|data=mean,dots
probability-of-independent-and-dependent-events|shade:prob shade:prob:pct nl:likely|chance
exchange-rates-and-interest|ratio:rate ratio:pct|pct=of,chg
[grade-8]
scientific-notation|shift:sci|slide
square-roots-and-real-numbers|nl:root nl:irr|
percents|ratio:pct ratio:whole|pct=chg,of
adding-and-subtracting-integers|nl:add:neg nl:subn|line=neg
multiplying-and-dividing-integers|nl:mulneg|line=neg
operations-with-fractions|fxf shade:addu shade:divu|frac=add,mul
linear-relations|rate:prop+water+pay nl:nth|graph=line
expressions-and-binomials|tiles:exp|tiles=exp
equations-and-inequalities|bal:both bal:two ineq:solve|bal
scatter-plots-and-data|data:fit|data=fit
probability-venn-and-tree-diagrams|venn:lo shade:prob|chance
scale-drawings|ratio:scale conv:map|ratio=line
interest-and-credit|ratio:pct ratio:whole|pct=chg,of
[grade-9]
exponent-laws|shift:sci|slide
simplifying-algebraic-expressions|tiles:exp|tiles=exp
solving-linear-equations|bal:both bal:two|bal
scatter-plots-and-lines-of-best-fit|data:fit line:si|data=fit
simple-and-compound-interest|expo ratio:pct|graph=exp
[grade-10]
solving-linear-systems|sys:show sys|graph=sys
equations-of-circles|circ:o|graph=circ
multiplying-polynomials|tiles:exp|tiles=exp
factoring-polynomials|tiles:fac|tiles=exp
solving-quadratic-equations-by-factoring|tiles:fac|tiles=exp
quadratic-formula-and-completing-the-square|tiles:sq shiftg:sq|tiles=sq
graphing-quadratic-relations|shiftg:sq|graph=par
[grade-11]
functions-and-function-notation|nl:nth line:si|graph=line
domain-and-range|shiftg:root+abs+sq|graph=shift
transformations-of-functions|shiftg:abs+sq+root+rec|graph=shift
exponential-functions|expo shiftg:exp|graph=exp
sequences-and-series|nl:seq nl:seq:geo nl:nth|line=hop
[grade-12]
polynomial-functions|shiftg:cub|graph=shift
rational-functions|shiftg:rec|graph=shift
logarithms|nl:log|
exponential-and-logarithmic-equations|nl:log expo|graph=exp
radian-measure-and-the-unit-circle|uc:rad uc:deg uc:val|uc
graphs-of-sinusoidal-functions|sine|graph=sine
solving-trigonometric-equations|uc:val|uc
introduction-to-vectors|vec:tip vec:add|vec
vector-operations|vec:add+sub+scal|vec
the-normal-distribution|data:norm|data=norm
rates-of-change-and-limits|tan|calc=tan
the-derivative-and-the-power-rule|tan|calc=tan
product-quotient-and-chain-rules|tan|calc=tan
curve-sketching-and-optimization|tan shiftg:cub|calc=tan
"""
# Ireland: Primary Mathematics Curriculum 2023 (stages 1-4), Junior Cycle Mathematics 2018, Leaving Certificate Mathematics
UNITS["ie"] = """
[senior-infants]
counting-to-100|frame:show:20 nl:more:1 ten:teen|ten=fr10
number-bonds-to-10-and-20|frame:make10 frame:add:10|ten=fr10
addition-and-subtraction-within-20|frame:add:10 frame:sub:10 frame:add:20|ten=fr10
counting-in-2s-5s-and-10s|nl:hop:lo nl:hop:10|line=hop
halves-and-quarters|shade:part:lo arr:div:lo|frac=one
length-height-mass-and-capacity|conv:mm+kg+L:w|
money|money:small|
time|clock:h clock:half|clock=read
[first-class]
place-value-to-100|ten:2 ten:ex nl:near:100|ten=b10
counting-in-2s-3s-5s-and-10s|nl:hop:lo nl:hop:ks|line=hop
number-bonds-to-20-and-100|frame:add:20 bal:eq frame:sub:20|ten=fr10
adding-and-subtracting-2-digit-numbers|nl:add:100 ten:ex|line=add100
2-5-and-10-times-tables|arr:add nl:hop:lo|array=mul
multiplication-and-division|arr:div:lo arr:mul:lo|array=mul
fractions|shade:part:lo shade:part:mid|frac=one
money|money:small money:mid|
telling-the-time-to-5-minutes|clock:q clock:five|clock=read
measuring|conv:mm+kg+L:w|units=cm
pictograms-and-tally-charts|data:tally data:pic|
[second-class]
place-value|ten:3 ten:ex nl:near:1000|ten=b10
mental-addition-and-subtraction|nl:add:100 nl:more:10 nl:more:100|line=add100
column-addition-and-subtraction|ten:3 nl:add:1000|ten=b10
3-4-and-8-times-tables|nl:hop:ks arr:mul|array=mul
multiplication-and-division|arr:div arr:mul|array=mul
fractions|shade:part nl:frac shade:eq|frac=one,cmp
tenths-and-adding-fractions|shade:add nl:dec shade:sub|frac=add
measuring-length-mass-and-capacity|conv:cm+kg+L:r conv:cm+mm+kg+L:e|units=cm,mm,kg,L
money|money:change money:big|
telling-the-time|clock:five:w clock:one clock:el|clock
bar-charts-and-pictograms|data:pic data:bar|
[third-class]
times-tables|arr:mul nl:hop arr:fac|array=mul
place-value|shift:mul+div:w nl:near:1000 ten:3|slide
rounding|nl:round:10 nl:round:100 nl:roundd:1|line=round
column-addition-and-subtraction|nl:add:1000 nl:more:100|ten=b10
mental-multiplication-and-division|arr:div arr:mul shift:mul:w|array=mul
short-multiplication|arr:mul|array=big
fractions|shade:eq nl:ofn shade:add shade:sub|frac=one,cmp,add
decimals|nl:dec pct:d+f nl:dec:2 shift:div|pct=grid
money|money:change money:big|
converting-units|conv:km+cm+mm+kg+L conv:h+km+kg shift:convS|units=km,cm,mm,kg,L,h
time-12-and-24-hour-clock|clock:el clock:24 clock:one|clock
coordinates|q1:slide q1:pt|q1
bar-charts-and-time-graphs|data:bar data:pic|
[fourth-class]
place-value-to-a-million|shift:mul+div:w nl:round:1000 nl:temp|slide
rounding|nl:round:1000 nl:roundd:01 nl:roundd:1|line=round
column-addition-and-subtraction|nl:add:1000|ten=b10
factors-multiples-and-primes|arr:fac nl:hop:any nl:lcm|array=mul
multiplication|arr:mul|array=big
multiply-and-divide-by-10-100-1000|shift:mul+div|slide
short-division|arr:div nl:ofn|array=mul
equivalent-fractions-and-mixed-numbers|nl:mixed shade:eq nl:frac:up|frac=one,cmp
adding-and-subtracting-fractions|shade:add shade:sub nl:mixed|frac=add
multiplying-fractions|nl:ofn shade:mulw|frac=one
decimals-and-percentages|pct:p+d+f nl:fdp:p|pct=grid
[fifth-class]
place-value-and-rounding|nl:roundd:01 nl:round:1000 nl:neg|line=round,neg
long-multiplication|arr:mul shift:mul:w|array=big
long-division|arr:div shift:div:w|slide
order-of-operations|bal:eq|
factors-multiples-and-primes|nl:lcm arr:fac|array=mul
simplifying-and-comparing-fractions|nl:frac shade:eq nl:mixed|frac=cmp,one
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
multiplying-and-dividing-fractions|shade:share fxf nl:ofn|frac=mul
fractions-decimals-and-percentages|nl:fdp pct:p+d+f|pct=grid
decimal-calculations|shift:mul+div nl:dec:2|slide
percentages-of-amounts|ratio:pct pct:p|pct=of,chg
ratio-and-proportion|ratio:rec ratio:scale|ratio
algebra|bal:one nl:nth bal:two|bal
mean|data:mean|data=mean
[sixth-class]
place-value-and-ordering|nl:roundd:01 nl:dec:2 shift:mul+div|slide
negative-numbers|nl:temp nl:neg nl:add:neg nl:subn|line=neg
order-of-operations|bal:eq|
factors-multiples-and-primes|arr:fac nl:lcm|line=hop
powers-and-roots|nl:root arr:fac|
rounding-and-estimation|nl:round:100 nl:roundd:1 nl:roundd:01|line=round
fractions-decimals-and-percentages|nl:fdp pct:p+d+f|pct=grid
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
multiplying-and-dividing-fractions|shade:divu fxf|frac=mul
percentages-of-amounts|ratio:pct ratio:whole|pct=chg,of
algebraic-notation-and-substitution|nl:nth bal:eq|
simplifying-expressions|tiles:exp|tiles=exp
solving-equations|bal:one bal:two|bal
sequences|nl:nth nl:seq|line=hop
ratio-and-proportion|ratio:scale ratio:rec|ratio
averages-and-range|data:median data:mean|data=mean,dots
probability|shade:prob nl:likely venn:lo|chance
[first-year]
standard-form|shift:sci|slide
expanding-and-factorising|tiles:fac tiles:exp|tiles=exp
equations-with-unknowns-on-both-sides|bal:both bal:two|bal
inequalities|ineq:solve ineq|
percentage-change-and-interest|ratio:pct ratio:whole|pct=chg,of
direct-and-inverse-proportion|rate:prop ratio:rec|ratio
speed-distance-and-time|rate:dt ratio:rate|ratio=line
probability-of-combined-events|venn shade:prob|chance
frequency-tables-and-charts|data:bar data:pie|
[second-year]
expanding-and-factorising-quadratics|tiles:exp tiles:fac|tiles=exp
simultaneous-equations|sys sys:show|graph=sys
quadratic-graphs|shiftg:sq|graph=par
arithmetic-and-geometric-sequences|nl:seq nl:nth nl:seq:geo|line=hop
compound-interest-and-growth|expo ratio:pct|graph=exp
scatter-graphs-and-correlation|data:fit|data=fit
real-life-graphs|rate:water+dt+pay|graph=line
rounding-and-error-intervals|nl:roundd:01 nl:err|line=round
ratio-problems-and-best-buys|ratio:rate ratio:rec|ratio
[third-year]
standard-form|shift:sci|slide
surds|nl:irr nl:root|
solving-quadratic-equations|tiles:sq tiles:fac|tiles
inequalities|ineq ineq:solve|
coordinate-geometry|line:st line:si line:par|graph=line
quadratic-graphs-and-turning-points|shiftg:sq|graph=par
cubic-reciprocal-and-exponential-graphs|shiftg:exp+cub+rec|graph=shift
direct-and-inverse-proportion|ratio:rec rate:prop|ratio
probability-tree-diagrams|shade:prob|chance
[fifth-year]
sequences|nl:seq nl:nth nl:seq:geo|line=hop
transformations-of-graphs|shiftg:sq+abs+cub|graph=shift
exponential-growth-and-decay|expo|graph=exp
equation-of-a-circle|circ:o circ|graph=circ
vectors|vec:scal+add+sub+neg|vec
vector-proof|vec:scal+sub+add|vec
venn-diagrams-and-set-notation|venn|
cumulative-frequency-and-box-plots|data:q1 data:median data:q3|data=dots
velocity-time-graphs|rate:vt|
[sixth-year]
indices-and-surds|nl:root nl:irr|
quadratics|tiles:sq shiftg:sq|graph=par
equations-and-inequalities|sys ineq:solve|graph=sys
polynomials-and-the-factor-theorem|shiftg:cub|graph=shift
graphs-and-transformations|shiftg:abs+sq+cub+rec|graph=shift
straight-lines-and-circles|line:st circ line:par|graph=line,circ
trigonometry|uc:val sine:lo:deg uc:deg|graph=sine
exponentials-and-logarithms|expo nl:log shiftg:exp|graph=exp
differentiation|tan|calc=tan
integration|integ|calc=area
vectors|vec:tip vec:add+sub+scal+neg|vec
statistical-sampling-and-data|data:norm data:median data:q1 data:q3|data=dots,norm,fit
probability|venn shade:prob|chance
"""
UNITS["nz"] = """
[year-1]
repeating-patterns|pat:2 pat:3|
sharing-and-grouping|arr:add arr:div:lo|array=mul
numbers-to-20|frame:show:20 ten:teen|ten=fr10
subitising-to-5|frame:show:5 frame:add:5|ten=fr10
counting-and-comparing-collections|nl:cmp:10 frame:show|ten=fr10
part-part-whole-to-10|frame:make10 frame:add:10|ten=fr10
adding-and-taking-away|frame:add:10 frame:sub:10|ten=fr10
sorting-and-data|data:tally|
[year-2]
repeating-patterns|pat:3 pat:4|
chance|nl:likely:3|
numbers-to-120|nl:more:1 nl:hop:10 nl:more:10|line=hop
tens-and-ones|ten:2 ten:ex ten:teen|ten=b10
addition-and-subtraction-within-20|frame:add:20 nl:add:20 frame:sub:20|ten=fr10
skip-counting-by-2s-5s-and-10s|nl:hop:lo nl:hop:10|line=hop
sharing-and-grouping|arr:add|array=mul
data-and-tally-marks|data:tally|
[year-3]
place-value-to-1000|ten:3 ten:2 nl:int:1000|ten=b10
addition-and-subtraction-facts-to-20|nl:add:20 frame:add:20 frame:sub:20|ten=fr10
adding-and-subtracting-2-digit-numbers|nl:add:100 nl:more:10|line=add100
word-problems-and-number-sentences|nl:add:100 bal:eq|line=add100
twos-doubling-and-halving|nl:hop:lo arr:add|array=mul
multiplying-and-dividing-with-groups|arr:mul:lo arr:div:lo|array=mul
halves-quarters-and-eighths|shade:part:lo|frac=one
number-patterns|nl:hop:lo nl:hop:10|line=hop
telling-the-time-to-the-quarter-hour|clock:q clock:half clock:h|clock=read
data-tables-and-graphs|data:bar:1 data:pic data:tally|
[year-4]
chance|nl:likely:5 nl:likely:3|chance
place-value-to-10000|ten:3 shift:mul10:w nl:near:1000|ten=b10
adding-and-subtracting|nl:add:1000 nl:more:100|ten=b10
mental-strategies-and-number-sentences|nl:add:100 bal:eq nl:more:100|line=add100
multiplication-facts-3-4-5-and-10|arr:mul nl:hop|array=mul
multiplying-and-dividing|arr:div arr:mul|array=mul
fractions|shade:part nl:frac shade:eq|frac=one,cmp
measuring-length-mass-and-capacity|conv:cm+mm+kg+L:r conv:cm+mm+kg+L:e|units=cm,mm,kg,L
telling-the-time|clock:one clock:five:w clock:el|clock
data-and-graphs|data:bar data:pic|
[year-5]
multiplication-facts-to-10-x-10|arr:mul nl:hop|array=mul
equivalent-fractions|shade:eq nl:frac|frac=one,cmp
multiplication-and-division-strategies|arr:mul arr:div|array=big
adding-and-subtracting-large-numbers|nl:add:1000 nl:more:100|ten=b10
multiplying-and-dividing-by-10-and-100|shift:mul+div:w|slide
counting-by-fractions-and-mixed-numerals|nl:mixed nl:frac:up|frac=one
rounding-and-estimation|nl:round:10 nl:round:100 nl:round:1000|line=round
number-sentences-addition-and-subtraction|bal:eq nl:add:100|line=add100
reading-scales-and-temperature|conv:cm+mm+kg+L:r nl:temp conv:cm+mm+kg+L:e|units=cm,mm,kg,L
time-am-pm-and-duration|clock:el clock:one clock:five:w|clock
data-and-graphs|data:bar data:pic|
chance|nl:likely shade:prob|chance
[year-6]
decimals|nl:dec:2 nl:roundd:1 shift:div|slide
factors-and-multiples|arr:fac nl:hop:any|array=mul
comparing-fractions|nl:mixed shade:eq nl:frac:up|frac=cmp,one
percentages|pct:p+d+f ratio:pct|pct=grid,of
adding-and-subtracting-fractions|shade:add shade:sub|frac=add
multiplication|arr:mul shift:mul:w|array=big
division|arr:div shift:div:w|array=mul
estimation-and-money-problems|nl:round:1000 money:change nl:round:100|line=round
number-sentences-multiplication-and-division|bal:one arr:div|bal
metric-units|conv:km+cm+mm+kg+L shift:convS+convB conv:cm+mm+kg+L:e|units=km,cm,mm,kg,L
12-and-24-hour-time|clock:24 clock:el clock:one|clock
[year-7]
integers-and-negative-numbers|nl:neg nl:temp nl:opp|line=neg
prime-composite-and-square-numbers|arr:fac nl:hop:any|array=mul
comparing-and-ordering-fractions|nl:mixed shade:eq nl:nfrac|frac=cmp
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
adding-and-subtracting-decimals|nl:dec:2 nl:roundd:1 nl:dec|pct=grid
multiplying-and-dividing-decimals-by-powers-of-10|shift:mul+div|slide
percentages-of-quantities|ratio:pct pct:p nl:ofn|pct=of,grid
estimation-and-financial-problems|nl:round:1000 money:change nl:roundd:1|line=round
multiplying-and-dividing-larger-numbers|shift:mul:w shift:div:w arr:div|array=big
number-patterns|nl:seq nl:nth|line=hop
order-of-operations-and-equations|bal:eq bal:one|bal
converting-metric-units|conv:km+cm+mm+kg+L shift:convS+convB|units=km,cm,mm,kg,L
[year-8]
square-numbers-and-square-roots|nl:root|
prime-factorisation-and-index-notation|arr:fac nl:lcm|array=mul
fractions-decimals-and-percentages|pct:p+d+f nl:fdp|pct=grid
rounding-and-estimation|nl:roundd:01 nl:roundd:1 nl:round:1000|line=round
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
multiplying-and-dividing-fractions|fxf shade:divu|frac=mul
percentages-and-discounts|ratio:pct ratio:whole pct:p|pct=of,chg
adding-and-subtracting-integers|nl:add:neg nl:subn nl:temp|line=neg
ratios|ratio:rec ratio:scale|ratio
formulas-and-substitution|nl:nth rate:prop|
algebraic-expressions|tiles:exp nl:nth|tiles=exp
solving-linear-equations|bal:one bal:two|bal
mean-median-mode-and-range|data:mean data:median|data=mean,dots
stem-and-leaf-plots|data:median|data=dots
probability|shade:prob:pct nl:likely shade:prob|chance
[year-9]
irrational-numbers-and-recurring-decimals|nl:irr nl:root|
integers-and-rational-numbers|nl:add:neg nl:mulneg nl:nfrac nl:subn|line=neg
percentages-profit-and-loss|ratio:pct ratio:whole|pct=chg,of
expanding-and-factorising|tiles:exp tiles:fac|tiles=exp
linear-equations|bal:both bal:two|bal
linear-inequalities|ineq ineq:solve|
rates|ratio:rate rate:dt+water+pay|ratio=line
sampling-and-data|data:median data:mean|data=dots,mean
probability-of-two-events|venn:lo venn shade:prob|chance
[year-10]
real-numbers-and-surds|nl:irr nl:root|
expanding-and-factorising-quadratics|tiles:fac tiles:exp|tiles=exp
quadratic-graphs|shiftg:sq|graph=par
scientific-notation|shift:sci|slide
ratio-rates-and-best-buys|ratio:rec ratio:rate|ratio
comparing-data-sets|data:mean data:median|data=dots,mean
compound-events-and-tree-diagrams|shade:prob venn|chance
[year-11]
simultaneous-equations|sys:show sys|graph=sys
inequalities|ineq:solve ineq|
exponential-and-other-non-linear-graphs|expo shiftg:exp circ:o|graph=exp,circ
growth-and-decay|expo|graph=exp
box-plots|data:median data:q1 data:q3|data=dots
scatterplots-and-correlation|data:fit|data=fit
venn-diagrams-and-conditional-probability|venn|
solving-quadratic-equations|tiles:fac tiles:sq|tiles
[year-12]
quadratics|shiftg:sq tiles:sq|graph=par
equations-and-inequalities|ineq:solve sys|graph=sys
polynomials-and-the-factor-theorem|shiftg:cub|graph=shift
graphs-and-transformations|shiftg:abs+sq+cub+rec|graph=shift
straight-lines-and-circles|circ line:st line:par|graph=circ,line
probability|venn|chance
trigonometry|sine:lo:deg uc:val|graph=sine
radians-arcs-and-sectors|uc:rad uc:deg|uc
exponentials-and-logarithms|nl:log expo shiftg:exp|graph=exp
sequences-and-series|nl:seq nl:seq:geo nl:nth|line=hop
differentiation|tan|calc=tan
vectors|vec:tip vec:add+sub+scal|vec
[year-13]
differentiation-techniques|tan|calc=tan
integration|integ|calc=area
conditional-probability|venn|
normal-distribution|data:norm|data=norm
functions-and-modulus|shiftg:abs|graph=shift
trigonometric-functions-and-formulae|uc:val sine|uc
integration-techniques|integ|calc=area
kinematics|rate:vt|calc=area
"""

UNITS["sg"] = """
[primary-1]
numbers-to-100|ten:2 nl:near:100 nl:more:10|ten=b10
number-bonds|bond:10 bond:20 frame:make10|bond
addition-and-subtraction-within-20|frame:add:20 bond:20 frame:sub:20|ten=fr10
addition-and-subtraction-within-100|nl:add:100 disc:3 bar:rest:100|line=add100
multiplication-and-division|arr:add arr:div:lo nl:hop:lo|array=mul
money|money:small money:mid|
length|conv:mm:w conv:mm:r|units=cm
time|clock:h clock:half clock:five|clock=read
picture-graphs|data:tally|
[primary-2]
numbers-to-1000|disc:3 disc:3:ren nl:near:1000|disc=three
addition-and-subtraction|bar:more:1000 bar:fewer:1000 disc:3:ren|bar=cmp
multiplication-tables-2-3-4-5-and-10|nl:hop:ks arr:mul:lo|array=mul
multiplication-and-division|arr:div:lo arr:mul:lo bal:eq|array=mul
fractions|shade:part:mid nl:frac:lo shade:part|frac=one
adding-and-subtracting-fractions|shade:add shade:sub|frac=add
money|money:mid money:big|
length-mass-and-volume|conv:cm+kg+L:r conv:kg+L:w|units=cm,kg,L
time|clock:one clock:five clock:el|clock
picture-graphs|data:pic|
[primary-3]
numbers-to-10000|disc:4 disc:4:ren nl:near:1000|disc=four
addition-and-subtraction|bar:rest:1000 bar:more:1000 bar:fewer:1000|bar=cmp
multiplication-tables-6-7-8-and-9|arr:mul nl:hop|array=mul
multiplication-and-division|bar:times arr:div|bar=unit
equivalent-fractions|shade:eq nl:frac|frac=one,cmp
adding-and-subtracting-fractions|shade:addu shade:subu|frac=add
money|money:change money:big|
length-mass-and-volume|conv:km+cm+kg+L conv:km+cm+kg+L:e|units=km,cm,kg,L
time|clock:el clock:24 clock:one|clock
bar-graphs|data:bar|
[primary-4]
numbers-to-100000|disc:5 disc:5:ren nl:round:1000|disc=four
rounding-and-estimation|nl:round:10 nl:round:100 nl:round:1000|line=round
factors-and-multiples|arr:fac nl:hop:any nl:lcm|array=mul
multiplication|arr:mul bar:times|array=big
division|bar:times arr:div|bar=unit
mixed-numbers-and-improper-fractions|nl:mixed nl:frac:up|frac=one
fraction-of-a-set|bar:frac:whole bar:frac:part nl:ofn|bar=frac
adding-and-subtracting-fractions|shade:addu nl:mixed shade:subu|frac=add
decimals|disc:dec nl:dec:2 nl:roundd:1|disc=dec
adding-and-subtracting-decimals|disc:dec:ren nl:dec|disc=dec
multiplying-and-dividing-decimals|disc:dec:ren shift:mul+div|disc=dec
tables-line-graphs-and-pie-charts|data:pie data:bar|
[primary-5]
numbers-to-10-million|shift:mul nl:round:1000 disc:5|slide
multiplying-and-dividing-by-10-100-1000|shift:mul+div|slide
order-of-operations|bal:eq|
fractions-and-division|shade:share nl:mixed|frac=one
adding-and-subtracting-mixed-numbers|shade:addu nl:mixed shade:subu|frac=add
multiplying-fractions|fxf bar:frac:whole|frac=mul
decimals-and-measurement|conv:km+cm+kg+L shift:convS shift:convB|units=km,cm,kg,L
percentage|pct:p+d+f ratio:pct|pct=grid,of
discount-gst-and-interest|ratio:pct ratio:whole|pct=chg,of
rate|ratio:rate ratio:rec|ratio
[primary-6]
dividing-fractions|shade:divu shade:share|frac=one
fraction-word-problems|bar:frac:part bar:frac:whole|bar=frac
percentage|ratio:whole ratio:pct|pct=chg,of
ratio|bar:ratio ratio:rec|bar=unit
ratio-word-problems|bar:ratio bar:times|bar=unit
algebra|bal:one bal:two|bal
average|data:mean|data=mean
[secondary-1]
primes-hcf-and-lcm|arr:fac nl:lcm|array=mul
integers-and-the-number-line|nl:temp nl:add:neg nl:subn nl:neg|line=neg
approximation-and-estimation|nl:roundd:1 nl:roundd:01 nl:root|line=round
ratio|bar:ratio ratio:rec|bar=unit
percentage|ratio:whole ratio:pct|pct=chg,of
rate-and-speed|rate:dt ratio:rate|graph=line
algebraic-expressions-and-substitution|nl:nth bal:eq|
simplifying-linear-expressions|tiles:exp|tiles=exp
number-patterns|nl:nth nl:seq|line=hop
linear-equations|bal:both bal:two bal:one|bal
[secondary-2]
expansion-and-factorisation|tiles:exp tiles:fac|tiles=exp
linear-inequalities|ineq:solve ineq|
simultaneous-equations|sys sys:show|graph=sys
quadratic-equations|tiles:fac tiles:sq|tiles
quadratic-graphs|shiftg:sq|graph=par
direct-and-inverse-proportion|rate:prop ratio:rec|ratio
map-scales|ratio:scale conv:map|ratio=line
mean-median-and-mode|data:mean data:median|data=mean,dots
probability|shade:prob nl:likely|chance
[secondary-3]
standard-form|shift:sci|slide
quadratic-formula-and-completing-the-square|tiles:sq shiftg:sq|graph=par
simultaneous-linear-inequalities|ineq:solve ineq|
sketching-quadratic-graphs|shiftg:sq|graph=par
power-and-exponential-graphs|shiftg:exp+cub+rec|graph=shift
coordinate-geometry|line:st line:par|graph=line
arc-length-sector-area-and-radians|uc:deg|
[secondary-4]
sets-and-venn-diagrams|venn|
vectors|vec:tip vec:add+sub+scal|vec
cumulative-frequency-and-box-plots|data:q1 data:median data:q3|data=dots
probability-of-combined-events|venn shade:prob|chance
[jc-1]
graphs-and-transformations|shiftg:abs+sq+cub+rec|graph=shift
equations-and-inequalities|ineq:solve sys|graph=sys
sequences-and-series|nl:seq nl:nth nl:seq:geo|line=hop
trigonometric-functions-and-formulae|uc:val sine:lo:deg uc:deg|graph=sine
differentiation|tan|calc=tan
probability|venn shade:prob|chance
[jc-2]
integration|integ|calc=area
normal-distribution|data:norm|data=norm
statistical-sampling-and-data|data:median data:q1 data:q3|data=dots,fit
complex-numbers|vec:cpx|
"""
UNITS["in"] = """
[class-1]
mango-treat|frame:show nl:cmp:10 nl:more:1|ten=fr10
making-10|frame:make10 ten:teen frame:show:20|ten=fr10
how-many|frame:add:10 frame:sub:10|ten=fr10
vegetable-farm|frame:add:20 nl:add:20 frame:sub:20|ten=fr10
fun-with-numbers|ten:2 nl:cmp:100 nl:more:10|ten=b10
utsav|pat:2 pat:3 nl:hop:lo|line=hop
how-many-times|arr:add nl:hop:lo|array=mul
how-much-can-we-spend|money:small money:mid|
so-many-toys|data:tally data:pic|
[class-2]
a-day-at-the-beach|nl:hop:lo arr:add nl:hop:10|line=hop
fun-with-numbers|ten:2 ten:ex nl:near:100|ten=b10
decoration-for-festival|nl:add:100 ten:2 nl:more:10|line=add100
ranis-gift|conv:mm:w nl:add:100|units=cm
grouping-and-sharing|arr:add arr:div:lo arr:mul:lo|array=mul
fun-at-the-fair|money:mid money:change money:big|
data-handling|data:tally data:pic|
[class-3]
whats-in-a-name|data:tally data:pic|
double-century|ten:3 ten:ex nl:more:10|ten=b10
vacation-with-my-nani-maa|nl:add:100 bal:eq nl:more:10|line=add100
house-of-hundreds-1|ten:3 nl:near:1000 nl:more:100|ten=b10
raksha-bandhan|arr:mul:lo nl:hop:ks arr:add|array=mul
fair-share|shade:part:mid nl:frac:lo shade:part|frac=one
house-of-hundreds-2|nl:add:1000 ten:3 nl:more:100|ten=b10
fun-at-class-party|conv:mm:w nl:add:100|units=cm
filling-and-lifting|conv:kg+L:r conv:kg+L:w|units=kg,L
give-and-take|bar:more:1000 nl:add:1000 bar:fewer:1000|bar=cmp
time-goes-on|clock:five clock:one clock:el|clock
[class-4]
pattern-around-us|pat:4 nl:seq pat:3|line=hop
thousands-around-us|disc:4 nl:near:1000 disc:4:ren|disc=four
sharing-and-measuring|shade:eq nl:frac shade:part|frac=one,cmp
measuring-length|conv:km+cm conv:mm:r|units=km,cm
the-cleanest-village|bar:rest:1000 bar:more:1000 nl:add:1000|bar=cmp
weigh-it-pour-it|conv:kg+L conv:kg+L:r|units=kg,L
equal-groups|arr:mul shift:mul10:w arr:fac|array=mul
elephants-tigers-and-leopards|nl:round:100 nl:round:1000 bar:fewer:1000|line=round
ticking-clocks-and-turning-calendar|clock:el clock:one|clock
the-transport-museum|arr:div bar:times arr:mul|array=big
data-handling|data:bar data:pic data:tally|
[class-5]
we-the-travellers-1|disc:5 disc:5:ren nl:near:1000|disc=four
fractions|shade:eq nl:frac nl:mixed|frac=one,cmp
we-the-travellers-2|nl:round:1000 bar:more:1000 bar:rest:1000|bar=cmp
far-and-near|conv:km+cm+mm conv:km+cm:e|units=km,cm,mm
the-dairy-farm|arr:mul bar:times shift:mul:w|array=big
weight-and-capacity|conv:kg+L conv:kg+L:e|units=kg,L
coconut-farm|arr:div bar:times|bar=unit
animal-jumps|nl:hop:any nl:lcm arr:fac|line=hop
data-through-pictures|data:pic data:bar data:bar:2|
[class-6]
patterns-in-mathematics|nl:seq nl:nth pat:4|line=hop
data-handling-and-presentation|data:bar data:tally data:pic|
prime-time|arr:fac nl:lcm|array=mul
fractions|shade:addu shade:eq nl:mixed|frac=add
the-other-side-of-zero|nl:neg nl:add:neg nl:temp|line=neg
[class-7]
arithmetic-expressions|bal:eq|bal
a-peek-beyond-the-point|disc:dec nl:dec:2 nl:roundd:1|disc=dec
expressions-using-letter-numbers|nl:nth bal:eq|
working-with-fractions|fxf shade:divu shade:share|frac=mul
operations-with-integers|nl:add:neg nl:subn nl:neg|line=neg
finding-common-ground|nl:lcm arr:fac|array=mul
another-peek-beyond-the-point|shift:mul+div disc:dec:ren|slide
connecting-the-dots|data:mean data:median data:bar|data=mean,dots
finding-the-unknown|bal:one bal:two|bal
[class-8]
power-play|expo shift:sci|slide
we-distribute-yet-things-multiply|tiles:exp|tiles=exp
proportional-reasoning-1|ratio:rec bar:ratio ratio:scale|bar=unit
fractions-in-disguise|pct:p+d+f ratio:whole ratio:pct|pct=grid,chg
proportional-reasoning-2|rate:prop data:pie ratio:scale|ratio
tales-by-dots-and-lines|data:mean data:median data:bar|data=mean,dots
algebra-play|bal:both bal:two|bal
[class-9]
introduction-to-linear-polynomials|line:st nl:nth rate:dt|graph=line
polynomials|tiles:fac shiftg:sq|graph=par
number-systems|nl:root nl:roundd:01|line=round
exploring-algebraic-identities|tiles:exp tiles:sq tiles:fac|tiles
introduction-to-probability|shade:prob nl:likely|chance
sequences-and-progressions|nl:nth nl:seq nl:seq:geo|line=hop
understanding-data|data:median data:mean data:bar|data=mean,dots
linear-equations-in-two-variables|line:st sys:show|graph=line
[class-10]
real-numbers|nl:lcm arr:fac|array=mul
polynomials|shiftg:sq tiles:fac|graph=par
pair-of-linear-equations-in-two-variables|sys sys:show|graph=sys
quadratic-equations|tiles:fac tiles:sq|tiles
arithmetic-progressions|nl:seq nl:nth|line=hop
statistics|data:median data:mean|data=mean,dots
probability|shade:prob nl:likely|chance
[class-11]
sets|venn|venn
trigonometric-functions|uc:val uc:deg sine|graph=sine
complex-numbers-and-quadratic-equations|vec:cpx|
linear-inequalities|ineq:solve ineq|
sequences-and-series|nl:seq:geo nl:nth nl:seq|line=hop
straight-lines|line:st line:par|graph=line
limits-and-derivatives|tan|calc=tan
[class-12]
application-of-derivatives|tan|calc=tan
integrals|integ|calc=area
vector-algebra|vec:tip vec:add+sub+scal|vec
"""
UNITS["ph"] = """
[grade-1]
counting-to-100|nl:more:1 nl:hop:10 nl:near:100|line=hop
reading-and-writing-numbers-to-100|ten:2 nl:near:100|ten=b10
comparing-and-ordering-numbers-to-20|nl:cmp:20 nl:near:20 frame:show:20|ten=fr10
composing-and-decomposing-numbers-to-10|bond:10 frame:make10|bond
addition-within-20|frame:add:20 nl:add:20|line=add20
addition-word-problems-within-20|bond:20 frame:add:20 nl:add:20|bond
ordering-numbers-to-100|nl:near:100 nl:cmp:100 ten:2|line=hop
skip-counting-by-2s-5s-and-10s|nl:hop:lo nl:hop:10|line=hop
tens-and-ones|ten:2 ten:ex ten:teen|ten=b10
adding-within-100-without-regrouping|nl:add:100:p ten:2|line=add100
pictographs|data:tally|
subtraction-within-20|frame:sub:20 nl:add:20|ten=fr10
missing-numbers-and-equivalent-expressions|bal:eq bond:20|bond
subtracting-within-100-without-regrouping|nl:add:100:m ten:2|line=add100
repeating-patterns|pat:2 pat:3|
halves-and-quarters|shade:part:lo|frac=one
philippine-money|money:mid money:small|
telling-time|clock:h clock:half clock:q|clock=read
[grade-4]
numbers-up-to-1000000|disc:5 disc:5:ren|disc=four
rounding-and-estimating|nl:round:1000 nl:round:100|line=round
adding-and-subtracting-to-1000000|bar:rest:1000 bar:more:1000 bar:fewer:1000|bar=cmp
multiplying-whole-numbers|shift:mul10:w arr:mul bar:times|array=big
dividing-whole-numbers|arr:div bar:times|bar=unit
multi-step-word-problems-and-money|money:change bar:more:1000 bar:rest:1000|bar=cmp
order-of-operations-mdas|bal:eq|bal
proper-improper-fractions-and-mixed-numbers|nl:mixed nl:frac shade:part|frac=one
adding-and-subtracting-similar-fractions|shade:add shade:sub nl:mixed|frac=add
converting-units-of-length-mass-and-capacity|conv:km+cm+kg+L conv:km+cm+kg+L:e|units=km,cm,kg,L
converting-time-and-elapsed-time|clock:el clock:one|clock
comparing-and-ordering-dissimilar-fractions|nl:frac shade:eq|frac=cmp
equivalent-fractions-and-simplest-form|shade:eq|frac=one,cmp
factors-and-multiples|arr:fac nl:hop:any|array=mul
adding-and-subtracting-dissimilar-fractions|shade:addu shade:subu|frac=add
decimal-numbers-to-hundredths|disc:dec pct:f+d nl:dec|disc=dec
comparing-ordering-and-rounding-decimals|nl:dec nl:roundd:1 disc:dec|disc=dec
patterns|nl:seq nl:hop:any pat:4|line=hop
number-sentences-properties-and-equivalent-facts|bal:eq bal:one|bal
[grade-7]
percentage-increase-and-decrease|ratio:pct ratio:whole|pct=chg,of
discount-commission-vat-and-simple-interest|ratio:pct ratio:whole|pct=of,chg
rates-and-speed|rate:dt+water ratio:rate ratio:rec|ratio=line
fractions-decimals-and-percentages|pct:p+d+f nl:fdp|pct=grid
ordering-rational-numbers-on-a-number-line|nl:nfrac nl:fdp nl:dec:2|line=neg
operations-on-rational-numbers|nl:add:neg shade:addu shade:subu|frac=add
square-roots-and-cube-roots|nl:root|
irrational-numbers-on-the-number-line|nl:root nl:irr|
converting-units-of-measure|conv:km+cm+kg+L conv:ft+lb+yd shift:convS|units
integers-and-absolute-value|nl:neg nl:abs nl:opp|line=neg
adding-and-subtracting-integers|nl:add:neg nl:subn nl:temp|line=neg
multiplying-and-dividing-integers|nl:mulneg|line=neg
order-of-operations-gemdas|bal:eq|bal
algebraic-expressions|nl:nth tiles:exp|tiles=exp
properties-of-equality-and-solving-equations|bal:one bal:two|bal
scientific-notation|shift:sci|slide
probability-experiments-and-outcomes|shade:prob nl:likely shade:prob:pct|chance
statistical-graphs|data:pie data:bar|
"""
UNITS["za"] = """
[grade-r]
counting-to-10|frame:show nl:more:1|ten=fr10
number-symbols-and-names-to-10|frame:show nl:int:10|ten=fr10
comparing-and-ordering-to-10|nl:cmp:10 nl:near:10|line=hop
adding-and-taking-away-to-10|frame:add:10 frame:sub:10|ten=fr10
story-sums-to-10|frame:add:10 frame:make10 frame:sub:10|ten=fr10
patterns|pat:2|
sorting-and-data|data:tally|
[grade-1]
counting-to-100|nl:hop:10 nl:hop:lo nl:near:100|line=hop
numbers-to-20|frame:show:20 nl:cmp:20 nl:more:1|ten=fr10
tens-and-ones|ten:teen ten:ex|ten=b10
number-bonds-to-10|bond:10 frame:make10|bond
addition-and-subtraction-to-20|nl:add:20 frame:add:20 frame:sub:20|line=add20
problem-solving-to-20|bond:20 frame:add:20 nl:add:20|bond
grouping-and-sharing|arr:add arr:div:lo|array=mul
money|money:small money:mid|
patterns|pat:2 pat:3 nl:hop:lo|line=hop
data-handling|data:tally data:pic|
[grade-2]
numbers-to-200|nl:near:100 nl:hop:10 nl:more:10|line=hop
place-value|ten:2 ten:ex|ten=b10
odd-and-even-numbers|nl:hop:lo nl:near:20|line=hop
addition-and-subtraction-facts-to-20|bond:20 frame:add:20 nl:add:20|bond
adding-and-subtracting-to-99|nl:add:100 ten:2 bond:50|line=add100
problem-solving-to-99|bond:50 nl:add:100|line=add100
multiplication-by-2-5-and-10|nl:hop:lo arr:mul:lo arr:add|array=mul
sharing-and-grouping|arr:div:lo arr:add|array=mul
fractions|shade:part:mid shade:part:lo|frac=one
money|money:mid money:big|
patterns|pat:3 nl:hop:lo pat:4|line=hop
data-handling|data:pic data:tally|
[grade-3]
numbers-to-1000|nl:near:1000 nl:cmp:1000 nl:more:100|ten=b10
place-value|ten:3 ten:ex|ten=b10
adding-and-subtracting-to-999|nl:add:1000 ten:3 nl:more:100|ten=b10
mental-mathematics|nl:round:10 nl:more:10 nl:add:100|line=round
problem-solving-to-999|bar:rest:1000 bar:more:1000 bar:fewer:1000|bar=cmp
times-tables-2-3-4-5-and-10|arr:mul:lo nl:hop:ks|array=mul
multiplication-and-division|arr:div:lo arr:mul:lo|array=mul
fractions|shade:part shade:part:mid nl:frac:lo|frac=one
money|money:big money:change|
patterns|nl:hop:ks pat:4 nl:seq|line=hop
time|clock:q clock:five clock:one|clock=read
length|conv:mm:w conv:mm:r|units=cm
mass-and-capacity|conv:kg+L:r conv:kg+L:w|units=kg,L
data-handling|data:bar:1 data:pic data:tally|
[grade-4]
whole-numbers-to-10000|disc:4 nl:near:1000 disc:4:ren|disc=four
rounding-off-to-10-100-and-1000|nl:round:10 nl:round:100 nl:round:1000|line=round
addition-and-subtraction|bar:rest:1000 bar:more:1000 bar:fewer:1000|bar=cmp
calculation-techniques|nl:add:1000 nl:round:100 disc:4:ren|line=round
multiplication-tables-to-10-x-10|arr:mul nl:hop|array=mul
multiplication|arr:mul shift:mul10:w bar:times|array=big
division|arr:div bar:times|bar=unit
multiples-and-factors|nl:hop:any arr:fac|array=mul
properties-of-operations|bal:eq arr:mul|array=big
common-fractions|shade:eq nl:frac shade:add|frac=one,cmp
money-rate-and-ratio-problems|money:change ratio:rec bar:times|bar=unit
numeric-patterns|nl:seq nl:hop:any|line=hop
geometric-patterns|pat:4 nl:seq pat:3|line=hop
number-sentences|bal:eq bal:one|bal
length|conv:km+cm+mm conv:km+cm+mm:e|units=km,cm,mm
mass|conv:kg conv:kg:r|units=kg
capacity-and-volume|conv:L conv:L:r|units=L
time|clock:24 clock:el clock:one|clock
collecting-and-organising-data|data:tally data:bar:2|
pictographs-bar-graphs-and-pie-charts|data:bar data:pic|
[grade-5]
whole-numbers-to-6-digits|disc:5 disc:5:ren nl:near:1000|disc=four
rounding-off-to-5-10-100-and-1000|nl:round:10 nl:round:1000 nl:round:100|line=round
addition-and-subtraction|bar:more:1000 bar:rest:1000|bar=cmp
calculation-techniques|nl:add:1000 nl:round:1000 bal:eq|line=round
multiplication|arr:mul shift:mul:w bar:times|array=big
division|bar:times arr:div shift:div:w|bar=unit
multiples-and-factors|arr:fac nl:lcm nl:hop:any|array=mul
properties-of-operations|bal:eq arr:mul|array=big
common-fractions|shade:eq nl:frac nl:mixed|frac=one,cmp
adding-and-subtracting-fractions|shade:add shade:sub nl:mixed|frac=add
money-rate-and-ratio-problems|ratio:rec ratio:rate bar:ratio|ratio
numeric-patterns|nl:seq nl:seq:geo nl:nth|line=hop
geometric-patterns|nl:nth nl:seq pat:4|line=hop
number-sentences|bal:one bal:eq|bal
length|conv:km+cm+mm conv:km+cm:e|units=km,cm,mm
mass|conv:kg conv:kg:e|units=kg
capacity-and-volume|conv:L conv:L:e|units=L
time|clock:24 clock:el|clock
collecting-and-organising-data|data:tally data:bar:2 data:median|
pictographs-bar-graphs-and-pie-charts|data:pic data:bar data:pie|
probability|nl:likely:w nl:likely:3|chance
[grade-6]
whole-numbers-to-9-digits|shift:mul:w nl:round:1000 disc:5|slide
rounding-off|nl:round:1000 nl:round:100 nl:round:10|line=round
addition-and-subtraction|bar:rest:1000 bar:more:1000 bar:fewer:1000|bar=cmp
calculation-techniques|bal:eq nl:round:1000 shift:mul:w|line=round
multiplication|shift:mul:w arr:mul bar:times|array=big
division|arr:div bar:times shift:div:w|bar=unit
multiples-factors-and-prime-numbers|arr:fac nl:lcm|array=mul
properties-and-order-of-operations|bal:eq|bal
common-fractions|shade:eq nl:frac nl:mixed|frac=one,cmp
adding-and-subtracting-fractions|shade:addu shade:subu nl:mixed|frac=add
fractions-of-whole-numbers|nl:ofn bar:frac:whole bar:frac:part|bar=frac
decimal-fractions|disc:dec nl:dec:2 nl:roundd:1|disc=dec
adding-and-subtracting-decimals|disc:dec:ren nl:dec|disc=dec
multiplying-and-dividing-decimals|shift:mul+div|slide
percentages|pct:p+d+f nl:fdp|pct=grid,of
money-rate-and-ratio-problems|bar:ratio ratio:rec ratio:rate|ratio
numeric-patterns|nl:nth nl:seq:geo nl:seq|line=hop
geometric-patterns|nl:seq nl:nth|line=hop
number-sentences|bal:one bal:two bal:eq|bal
length|conv:km+cm+mm shift:convS|units=km,cm,mm
mass|conv:kg shift:convS|units=kg
time|clock:24 clock:el|clock
collecting-and-organising-data|data:median data:tally|data=dots
pictographs-bar-graphs-and-pie-charts|data:pie data:bar data:pic|
probability|shade:prob nl:likely nl:likely:w|chance
[grade-7]
whole-numbers|shift:mul+div nl:round:1000|slide
multiples-factors-and-prime-factorisation|arr:fac nl:lcm|array=mul
calculating-with-whole-numbers|bal:eq nl:round:1000 bar:times|line=round
ratio-and-rate|bar:ratio ratio:rec ratio:rate|bar=unit
financial-maths|ratio:pct ratio:whole|pct=chg,of
exponents|nl:root|line=round
integers|nl:add:neg nl:subn nl:temp|line=neg
common-fractions|shade:addu nl:mixed shade:subu|frac=add
multiplying-fractions|fxf bar:frac:part|frac=mul
percentages|pct:p+d+f ratio:pct ratio:whole|pct=grid,chg
decimal-fractions|disc:dec nl:dec:2 nl:roundd:01|disc=dec
calculating-with-decimals|shift:mul+div disc:dec:ren|slide
numeric-and-geometric-patterns|nl:nth nl:seq nl:seq:geo|line=hop
functions-and-relationships|nl:nth bal:eq|
algebraic-expressions|nl:nth|
algebraic-equations|bal:one bal:two|bal
graphs|rate:dt q1:pt|graph=line
collecting-and-summarising-data|data:mean data:median|data=mean,dots
bar-graphs-histograms-and-pie-charts|data:pie data:bar|
probability|shade:prob nl:likely|chance
[grade-8]
whole-numbers|nl:lcm bar:ratio arr:fac|array=mul
financial-maths|ratio:whole ratio:pct|pct=chg,of
integers|nl:add:neg nl:subn nl:mulneg|line=neg
exponents|nl:root expo|line=round
scientific-notation|shift:sci|slide
common-fractions|fxf shade:divu shade:addu|frac=mul
decimal-fractions|shift:mul+div nl:roundd:01 disc:dec|slide
numeric-and-geometric-patterns|nl:nth nl:seq|line=hop
functions-and-relationships|nl:nth rate:prop|
algebraic-expressions|tiles:exp nl:nth|tiles=exp
algebraic-equations|bal:two bal:both|bal
graphs|line:st rate:dt+water|graph=line
collecting-and-summarising-data|data:median data:mean|data=mean,dots
histograms-pie-charts-and-line-graphs|data:pie data:bar|
probability|shade:prob nl:likely|chance
[grade-9]
real-numbers|nl:irr nl:root nl:nfrac|line=round
financial-maths|ratio:pct ratio:whole ratio:rec|pct=chg,of
exponents|shift:sci|slide
scientific-notation|shift:sci shift:mul+div|slide
numeric-and-geometric-patterns|nl:nth nl:seq|line=hop
functions-and-relationships|rate:prop nl:nth|
algebraic-expressions|tiles:exp tiles:sq|tiles=exp
factorisation|tiles:fac tiles:sq|tiles
algebraic-equations|bal:both tiles:fac|bal
linear-graphs|line:st line:par|graph=line
collecting-and-summarising-data|data:median data:mean data:q1|data=mean,dots
scatter-plots-histograms-and-pie-charts|data:pie data:bar|data=fit
probability|shade:prob|chance
[grade-10]
number-system-and-surds|nl:irr nl:root|line=round
products-and-factorisation|tiles:fac tiles:exp|tiles
exponents-and-exponential-equations|expo|slide
number-patterns|nl:nth nl:seq|line=hop
quadratic-equations|tiles:fac|tiles
simultaneous-equations|sys sys:show|graph=sys
linear-inequalities|ineq:solve ineq|
trigonometric-functions|sine:lo:deg uc:deg|graph=sine
linear-and-quadratic-functions|line:st shiftg:sq|graph=par
hyperbolic-and-exponential-functions|expo|graph=shift
analytical-geometry|line:st line:par|graph=line
finance-and-growth|ratio:pct ratio:whole|pct=chg
statistics|data:q1 data:median data:q3|data=dots
probability|venn shade:prob|chance
[grade-11]
completing-the-square-and-quadratic-formula|tiles:sq shiftg:sq|graph=par
quadratic-inequalities|ineq:solve|
analytical-geometry|line:st line:par|graph=line
quadratic-functions|shiftg:sq|graph=par
hyperbolic-and-exponential-functions|shiftg:exp+rec|graph=shift
trigonometric-functions|sine:lo:deg uc:deg|graph=sine
finance-growth-and-decay|ratio:pct ratio:whole|pct=chg
probability|venn|
statistics|data:q1 data:q3 data:median|data=dots
[grade-12]
arithmetic-and-geometric-sequences-and-series|nl:seq nl:nth nl:seq:geo|line=hop
logarithms|nl:log|
limits-and-first-principles|tan|calc=tan
equations-of-tangents|tan|calc=tan
cubic-functions|shiftg:cub|graph=shift
analytical-geometry-circles|circ|graph=circ
regression-and-correlation|data:mean|data=fit
counting-principle-and-probability|venn|
"""
# Germany (KMK-Bildungsstandards; Klasse 1/2 and 3/4 as in LehrplanPLUS): "halb vier", 3,50 €, · and :
UNITS["de"] = """
[klasse-1]
zahlen-bis-10|frame:show:10 nl:int:10 nl:cmp:10|ten=fr10
zahlen-bis-20|frame:show:20 ten:teen nl:int:20|ten=fr10
zahlen-vergleichen|nl:cmp:20 nl:near:20|line=add20
zerlegen-und-ergaenzen|bond frame:make10|bond
plus-bis-10|frame:add:10 bond|ten=fr10
minus-bis-10|frame:sub:10 bond|ten=fr10
plus-und-minus-bis-20|nl:add:20 frame:show:20|line=add20
plus-und-minus-ueber-die-10|frame:over:20 frame:back:20 nl:add:20|ten=fr10
verdoppeln-und-halbieren|frame:dbl:20 frame:half:20|ten=fr10
rechengeschichten-und-sachaufgaben|bar:more:20 bar:fewer:20 nl:add:20|bar=cmp
geld|money:k1 money:e|
laengen-vergleichen-und-messen|conv:mm:w|
uhrzeit-und-tagesablauf|clock:h clock:half|clock=read
muster-und-zahlenfolgen|pat:2 pat:3 nl:hop:lo|line=hop
strichlisten-und-tabellen|data:tally data:bar:1|
[klasse-2]
zahlen-bis-100|ten:2 ten:ex nl:int:100|ten=b10
zahlen-vergleichen-und-ordnen|nl:cmp:100 nl:near:100 nl:int:100|line=add100
plus-und-minus-bis-20|frame:over:20 frame:back:20 frame:dbl:20 frame:half:20|ten=fr10
plus-bis-100|nl:add:100:p ten:2 nl:more:10|line=add100
minus-bis-100|nl:add:100:m nl:more:10|line=add100
ergaenzen-bis-100|bar:rest bal:eq|bar=cmp
multiplizieren-verstehen|arr:add arr:mul:lo|array=mul
einmaleins-mit-2-5-und-10|nl:hop:lo arr:add|line=hop
kleines-einmaleins|arr:mul nl:hop|array=mul
geteilt-aufteilen-und-verteilen|arr:div:lo arr:div|array=mul
sachaufgaben|bar:more bar:fewer bar:rest|bar=cmp
geld|money:mid money:big money:change|
laengen|conv:mm:r conv:cm:w|units=cm
uhrzeit|clock:half clock:q clock:five|clock=read
zahlenmauern-und-muster|bond nl:seq|bond
strichlisten-und-diagramme|data:tally data:bar:1 data:pic|
[klasse-3]
zahlen-bis-1000|ten:3 nl:int:1000 disc:3|ten=b10
zahlen-vergleichen-und-ordnen|nl:cmp:1000 nl:near:1000|line=round
runden-und-ueberschlagen|nl:round:10s nl:round:100s|line=round
plus-und-minus-bis-1000|nl:add:1000 nl:more:100|disc=three
schriftliche-addition|disc:3:ren disc:3|disc=three
schriftliche-subtraktion|bar:fewer:1000 disc:3:ren|disc=three
einmaleins|arr:mul arr:div nl:hop|array=mul
multiplizieren-und-dividieren|arr:mul arr:div|array=big
dividieren-mit-rest|nl:hop arr:fac|array=mul
sachaufgaben|bar:times bar:rest:1000 bar:more:1000|bar
geld|money:big money:change|
laengen|conv:km+cm+mm:e conv:cm+mm:r|units=km,cm,mm
gewichte|conv:kg conv:kg:r|units=kg
uhrzeit-und-zeitspannen|clock:five clock:24 clock:el|clock
zahlenfolgen-und-muster|nl:seq nl:hop:any bond|line=hop
diagramme-und-tabellen|data:tally data:bar:1 data:bar:2|
wahrscheinlichkeit|nl:likely:3 nl:likely:w|chance
[klasse-4]
zahlen-bis-1-million|disc:4 nl:int:1000 shift:mul:w|disc=four
runden-und-ueberschlagen|nl:round:1000 nl:round:10000 nl:round:100|line=round
schriftlich-addieren-und-subtrahieren|disc:4:ren bar:fewer:1000|disc=four
schriftliche-multiplikation|shift:mul:w arr:mul|array=big
schriftliche-division|arr:div nl:hop|array=mul
brueche-im-alltag|shade:part:mid shade:part nl:ofn|frac=one
sachaufgaben|bar:times bar:rest:1000 clock:el|bar
laengen-mit-komma|conv:km+cm+mm shift:convS+convB:len|units=km,cm,mm
gewichte-und-tonnen|conv:kg shift:convS+convB:kg|units=kg
rauminhalte|conv:L shift:convS+convB:L|units=L
rechnen-mit-geld|money:change money:big|
zeit-und-kalender|clock:el clock:24 conv:h|clock=dur
massstab|ratio:scale conv:map|ratio=line
daten-und-diagramme|data:bar:2 data:bar|
kombinatorik-und-wahrscheinlichkeit|nl:likely:w shade:prob|chance
[klasse-5]
natuerliche-zahlen-und-stellenwerte|disc:5 shift:mul:w nl:cmp:1000|disc=four
runden-und-schaetzen|nl:round:1000 nl:round:100 nl:round:10000|line=round
negative-zahlen|nl:neg nl:temp nl:opp|line=neg
addieren-und-subtrahieren|nl:add:1000 bar:rest:1000 bar:fewer:1000|bar=cmp
multiplizieren-und-dividieren|arr:mul arr:div shift:mul+div:w|array=big
potenzen-und-quadratzahlen|arr:sq nl:seq:geo|array=mul
teiler-vielfache-und-primzahlen|arr:fac nl:lcm nl:hop|array=mul
brueche-und-anteile|shade:part shade:eq nl:ofn|frac=one,cmp
laengen-massen-und-zeit|conv:km+cm+mm+kg shift:convS+convB conv:h|units=km,cm,mm,kg,h
koordinatensystem|q1:pt q1:slide|q1
haeufigkeiten-und-diagramme|data:mean data:median data:bar|data=mean
muster-terme-und-variablen|nl:nth nl:seq|line=hop
[klasse-6]
brueche-erweitern-und-kuerzen|shade:eq shade:part|frac=cmp
brueche-vergleichen-und-ordnen|nl:frac shade:eq|frac=cmp
gemischte-zahlen|nl:mixed shade:mulw|frac=one
brueche-addieren-und-subtrahieren|shade:add shade:sub shade:addu shade:subu|frac=add
brueche-multiplizieren|fxf shade:mulw nl:ofn|frac=mul
brueche-dividieren|shade:divu shade:share|frac=one
dezimalzahlen-und-stellenwerte|nl:dec nl:dec:2 nl:roundd:1 nl:roundd:01|disc=dec
brueche-und-dezimalzahlen|nl:fdp pct:f+d|pct=grid
dezimalzahlen-addieren-und-subtrahieren|disc:dec nl:dec:2|disc=dec
dezimalzahlen-multiplizieren-und-dividieren|shift:mul+div|slide
prozente|pct:p+d+f ratio:pct|pct=grid,of
rechnen-mit-negativen-zahlen|nl:add:neg nl:subn nl:mulneg nl:opp|line=neg
zuordnungen-und-dreisatz|ratio:rec ratio:rate|ratio
terme-und-gleichungen|bal:one bal:two|bal
kreise-und-kreisdiagramme|data:pie|
daten-und-wahrscheinlichkeit|data:mean data:median shade:prob|chance
sachaufgaben-mit-bruechen-und-dezimalzahlen|bar:frac shade:share|bar=frac
[klasse-7]
rationale-zahlen|nl:nfrac nl:abs nl:opp|line=neg
rechnen-mit-rationalen-zahlen|nl:add:neg nl:subn nl:mulneg|line=neg
prozentrechnung|ratio:pct ratio:whole|pct=of
prozentuale-veraenderung|ratio:pct ratio:whole|pct=chg
zinsrechnung|ratio:pct expo|pct=of,chg
proportionale-und-antiproportionale-zuordnungen|rate:prop+dt ratio:rate|ratio=line
terme-umformen|tiles:exp tiles:fac|tiles=exp
lineare-gleichungen|bal:both bal:two|bal
gleichungen-in-sachaufgaben|bal:two bar:times bar:ratio|bar=unit
boxplots-und-kennwerte|data:median data:q1 data:q3|data=dots
wahrscheinlichkeit|shade:prob shade:prob:pct|chance
[klasse-8]
potenzen-und-zehnerpotenzen|shift:sci|slide
quadratwurzeln-und-reelle-zahlen|nl:root nl:irr|
ausmultiplizieren-und-ausklammern|tiles:exp tiles:fac|tiles=exp
binomische-formeln|tiles:sq tiles:exp|tiles=sq,exp
geradengleichungen-aufstellen|line:si line:par|graph=line
lineare-gleichungssysteme-grafisch-loesen|sys:show sys|graph=sys
lineare-gleichungssysteme-rechnerisch-loesen|sys|graph=sys
gleichungssysteme-in-sachaufgaben|bar:ratio bar:times|graph=sys
mehrstufige-zufallsexperimente|shade:prob venn:lo|chance
[klasse-9]
potenzgesetze|shift:sci nl:log|slide
rechnen-mit-wurzeln|nl:root nl:irr|
quadratische-funktionen|shiftg:sq|graph=par
scheitelpunktform-und-normalform|tiles:sq shiftg:sq|graph=par
quadratische-gleichungen|tiles:fac tiles:sq|tiles
vierfeldertafeln|venn|
[klasse-10]
exponentialfunktionen|expo shiftg:exp|graph=exp
exponentielles-wachstum-und-zerfall|expo|graph=exp
logarithmus|nl:log|
potenzfunktionen|shiftg:sq+cub+rec|graph=shift
polynomfunktionen|shiftg:cub+sq|graph=shift
bogenmass-und-kreisausschnitt|uc:rad uc:deg|uc
trigonometrie-am-einheitskreis|uc:val uc:deg|uc
sinus-und-kosinusfunktion|sine uc:val|graph=sine
erwartungswert|shade:prob|chance
[klasse-11]
arithmetische-und-geometrische-folgen|nl:seq nl:seq:geo nl:nth|line=hop
gebrochenrationale-funktionen-und-asymptoten|shiftg:rec|graph=shift
ableitung-und-tangente|tan|calc=tan
[klasse-12]
kurvendiskussion|shiftg:cub tan|calc=tan
bestimmtes-integral-und-flaechen|integ|calc=area
vektoren|vec:tip vec:add+sub|vec
skalarprodukt-und-winkel|vec:add+sub+scal+neg|vec
[klasse-13]
bedingte-wahrscheinlichkeit|venn|
statistische-kennzahlen|data:median data:q1 data:q3|data=dots,norm
"""
UNITS["fr"] = """
[cp]
nombres-jusqu-a-100|ten:2 ten:ex nl:int:100|ten=b10
comparer-et-ranger-les-nombres|nl:cmp:100 nl:near:100 nl:cmp:20|line=add100
compter-et-suites|nl:hop:10 nl:more:1 pat:2 pat:3|line=hop
tables-d-addition|frame:add:20 frame:over:20 bond|ten=fr10
calcul-mental|nl:more:10 frame:make10 nl:more:1|line=add20
addition-posee|ten:2 nl:add:100:p|ten=b10
sens-de-la-soustraction|frame:sub:20 frame:back:20 bond|ten=fr10
doubles-et-moities|frame:dbl:20 frame:half:20|ten=fr10
problemes|bar:rest:20 bond nl:add:20|bar=cmp
longueurs|conv:mm:w|
monnaie|money:e|
lire-l-heure|clock:h|clock=read
tableaux-et-diagrammes|data:tally data:bar:1|
[ce1]
nombres-jusqu-a-1000|ten:3 disc:3 nl:int:1000|disc=three
comparer-et-ranger-les-nombres|nl:cmp:1000 nl:near:1000|line=add100
compter-pair-et-impair|nl:hop:lo nl:more:10|line=hop
complements-a-la-dizaine-et-a-100|frame:make10 bar:rest bal:eq|bar=cmp
calcul-mental|nl:more:10 nl:more:100 nl:add:100|line=add100
addition-posee|disc:3:ren disc:3|disc=three
soustraction-posee|bar:fewer disc:3:ren|disc=three
doubles-et-moities|frame:dbl:20 frame:half:20|ten=fr10
problemes|bar:rest bar:more bar:fewer|bar=cmp
longueurs-et-perimetres|conv:cm+km:e conv:mm:w conv:cm:w|units=cm,km
masses-et-contenances|conv:kg:e conv:kg:r|units=kg
monnaie|money:mid money:big money:change|
heures-et-durees|clock:h clock:half clock:q|clock=read,dur
tableaux-et-diagrammes|data:bar:1 data:tally|
sens-de-la-multiplication|arr:add arr:mul:lo|array=mul
tables-de-multiplication|arr:mul nl:hop|array=mul
fractions|shade:part:mid shade:part|frac=one
[ce2]
nombres-jusqu-a-10-000|disc:4 nl:int:1000|disc=four
comparer-et-ranger-les-nombres|nl:cmp:1000 nl:near:1000|line=round
calcul-mental|nl:add:1000 nl:more:100 shift:mul:w|slide
addition-posee|disc:4:ren disc:4|disc=four
soustraction-posee|bar:fewer:1000 disc:4:ren|disc=four
tables-de-multiplication|arr:mul nl:hop|array=mul
multiplication-posee|shift:mul:w arr:mul|array=big
division-et-partages|arr:div nl:hop|array=mul
fractions|nl:frac shade:eq shade:part|frac=cmp
additionner-et-soustraire-des-fractions|shade:add shade:sub|frac=one
problemes|bar:times bar:more:1000 bar:rest:1000|bar=cmp,unit
masses-et-contenances|conv:kg+t+cL+dL:c conv:kg+cL:r|units=kg,t,cL,dL
heures-et-durees|clock:five clock:el clock:24|clock
monnaie|money:big money:change|
tableaux-et-diagrammes|data:bar:2 data:pic|
[cm1]
nombres-jusqu-a-999-999|disc:5 shift:mul:w|disc=four
comparer-encadrer-et-ranger-les-nombres|nl:round:1000 nl:round:10000 nl:round:100 nl:near:1000|line=round
multiples-et-diviseurs|arr:fac nl:hop|array=mul
calcul-mental|shift:mul:w nl:add:1000|slide
addition-et-soustraction-posees|disc:4:ren bar:fewer:1000|disc=four
multiplication-posee|arr:mul shift:mul:w|array=big
division-euclidienne|nl:hop arr:div|array=mul
fractions|nl:mixed nl:frac shade:part|frac=one
comparer-additionner-et-soustraire-des-fractions|shade:eq shade:add shade:sub|frac=cmp
fraction-d-une-quantite|nl:ofn bar:frac|bar=frac
fractions-decimales|disc:dec nl:dec|disc=dec
nombres-decimaux|nl:dec nl:dec:2 disc:dec|disc=dec
egalites-a-trous-et-programmes-de-calcul|bal:eq bal:one|bar=cmp
problemes|bar:times bar:rest:1000|bar=unit,cmp
proportionnalite|ratio:rec ratio:rate|ratio=line
masses-et-contenances|conv:kg+t+cL+dL:c shift:convS+convB:cl:w shift:convS+convB:t:w|units=kg,t,L,cL,dL
heures-et-durees|clock:el clock:24 conv:h|clock=dur
tableaux-et-graphiques|data:bar:2 data:bar|
probabilites|nl:likely:3 nl:likely:w|chance
[cm2]
nombres-jusqu-a-999-999-999|disc:5 shift:mul+div:w|slide
comparer-encadrer-et-ranger-les-nombres|nl:round:10000 nl:round:1000|line=round
multiples-et-diviseurs|nl:lcm arr:fac|line=hop
calcul-mental|shift:mul+div nl:add:1000|slide
addition-et-soustraction-posees|disc:dec disc:4:ren|disc=dec
multiplication-posee|shift:mul:w arr:mul|array=big
division-decimale|shift:div arr:div|slide
fractions|nl:mixed nl:frac|frac=one
comparer-additionner-et-soustraire-des-fractions|shade:addu shade:eq shade:subu|frac=cmp,add
fraction-d-une-quantite-et-multiplication|shade:mulw nl:ofn bar:frac|bar=frac
fractions-decimales|pct:f+d nl:fdp|pct=grid
nombres-decimaux|nl:roundd:1 nl:dec:2 disc:dec|disc=dec
egalites-a-trous-et-programmes-de-calcul|bal:one bal:eq|
problemes|bar:times bar:frac|bar=unit,frac
proportionnalite|ratio:rec ratio:pct ratio:scale|ratio=line
masses-et-contenances|shift:convS+convB:cl shift:convS+convB:t conv:kg+t+cL|units=t,kg,cL,L
heures-et-durees|clock:el conv:h|clock=dur
tableaux-et-graphiques|data:pie data:bar|
probabilites|shade:prob nl:likely:w|chance
[6e]
nombres-entiers-et-decimaux|nl:dec:2 shift:mul+div disc:dec3|slide
comparer-ranger-et-arrondir|nl:roundd:01 nl:roundd:1 nl:dec:2|line=round
addition-et-soustraction-de-decimaux|disc:dec:ren nl:dec:2|disc=dec
multiplication-de-decimaux|shift:mul+div|slide
division|shift:div arr:div nl:hop|array=mul
multiples-diviseurs-et-criteres|arr:fac nl:lcm|array=mul
fractions-et-nombres-mixtes|nl:mixed nl:frac shade:eq|frac=one,cmp
calculer-avec-des-fractions|shade:addu shade:subu shade:mulw nl:ofn|frac=add
proportionnalite-et-pourcentages|ratio:pct ratio:rec ratio:rate|pct=of
schemas-en-barres-et-balances|bar:times bar:frac bal:two|bar=unit,frac
durees|clock:el conv:h|clock=dur
donnees-et-diagrammes|data:pie data:bar|
probabilites|shade:prob nl:likely|chance
[5e]
nombres-relatifs|nl:neg nl:opp nl:temp|line=neg
additionner-et-soustraire-des-relatifs|nl:add:neg nl:subn|line=neg
comparer-additionner-et-soustraire-des-fractions|shade:addu shade:subu shade:eq|frac=add
carres-et-cubes|arr:sq|array=mul
calcul-litteral|nl:nth|
premieres-equations|bal:one bal:two|bal
proportionnalite|ratio:rec ratio:rate rate:prop|ratio=line
pourcentages-et-proportions|ratio:pct pct:p+d+f|pct=grid,of
fonctions-tableaux-et-graphiques|rate:dt+water+pay|graph=line
statistiques|data:mean data:pie data:bar|data=mean
probabilites|shade:prob shade:prob:pct|chance
[4e]
multiplier-et-diviser-des-relatifs|nl:mulneg nl:add:neg nl:subn|line=neg
operations-sur-les-fractions|fxf shade:divu shade:addu|frac=mul
puissances|shift:sci|slide
racine-carree|nl:root nl:irr|
equations|bal:both bal:two|bal
proportionnalite-et-ratios|bar:ratio ratio:rec rate:prop|bar=unit
pourcentages-et-coefficients-multiplicateurs|ratio:pct ratio:whole|pct=chg
fonctions-et-representations-graphiques|rate:dt+vt+water|graph=line
statistiques|data:median data:mean|data=mean
probabilites|shade:prob shade:prob:pct|chance
[3e]
fractions-irreductibles-et-diviseurs|arr:fac nl:lcm shade:eq|frac=cmp
puissances-et-notation-scientifique|shift:sci|slide
racines-carrees-et-equation-x2-a|nl:root nl:irr|
developper-et-factoriser|tiles:exp|tiles=exp
identites-remarquables|tiles:sq tiles:exp|tiles=exp
equations-produit-nul-et-inequations|ineq ineq:solve bal:both|bal
pourcentages-ratios-et-echelles|ratio:pct ratio:scale bar:ratio|pct=chg
vecteurs-et-translations|vec:tip vec:add|vec
statistiques|data:median data:mean|data=mean
probabilites|shade:prob nl:likely|chance
[seconde]
arithmetique|arr:fac nl:lcm|array=mul
nombres-reels-et-intervalles|nl:irr ineq nl:root|
valeur-absolue-et-encadrements|nl:abs nl:err ineq:solve|line=neg
puissances-et-racines-carrees|shift:sci nl:root|slide
calcul-litteral|tiles:sq tiles:exp|tiles=exp
equations-et-inequations|ineq:solve bal:both|bal
variations-et-extremums|shiftg:sq|graph=par
fonctions-affines|line:si line:par|graph=line
vecteurs|vec:add+sub+scal|vec
coordonnees-et-colinearite|vec:tip vec:scal+neg|vec
equations-de-droites|line:par line:si|graph=line
systemes-lineaires|sys:show sys|graph=sys
pourcentages-et-evolutions|ratio:pct ratio:whole|pct=chg
statistiques|data:mean data:median|data=mean
probabilites|venn shade:prob|chance
echantillonnage|shade:prob:pct|chance
[premiere]
ensembles-et-logique|venn|
suites-numeriques|nl:nth nl:seq|line=hop
suites-arithmetiques|nl:seq nl:nth|line=hop
suites-geometriques|nl:seq:geo expo|graph=exp
forme-canonique-et-sommet|shiftg:sq tiles:sq|graph=par
equations-du-second-degre|tiles:fac shiftg:sq|graph=par
nombre-derive-et-tangente|tan|calc=tan
fonctions-derivees|tan|calc=tan
fonction-exponentielle|expo shiftg:exp|graph=exp
croissance-et-decroissance-exponentielles|expo ratio:pct|graph=exp
cercle-trigonometrique-et-radian|uc:rad uc:deg|uc
fonctions-cosinus-et-sinus|uc:val sine|graph=sine
produit-scalaire|vec:add+sub+scal|vec
vecteur-normal-et-equations-de-droites|line:par vec:tip|graph=line
equations-de-cercles-et-paraboles|circ shiftg:sq|graph=circ,par
probabilites-conditionnelles|venn|
independance-et-probabilites-totales|venn shade:prob|chance
variables-aleatoires-et-esperance|shade:prob|chance
variance-et-ecart-type|data:mean data:norm|data=mean,norm
[terminale]
limites-de-fonctions|shiftg:rec+exp|graph=shift
derivation-et-convexite|tan shiftg:cub|calc=tan
fonctions-trigonometriques|sine uc:val|graph=sine
calcul-integral|integ|calc=area
sommes-de-variables-aleatoires-et-concentration|data:norm|chance
"""
UNITS["es"] = """
[1-primaria]
numeros-hasta-99|ten:2 ten:ex nl:int:100|ten=b10
comparar-y-ordenar-numeros|nl:cmp:100 nl:cmp:20 nl:near:100|line=add100
sumas-y-restas-hasta-20|frame:add:20 frame:sub:20 bond|ten=fr10
sumas-y-restas-hasta-99|nl:more:10 ten:2 nl:more:1|line=add100
problemas|bond nl:add:20 bar:rest:20|bond
dobles-y-mitades|frame:dbl:20 frame:half:20|ten=fr10
patrones-y-series|pat:2 pat:3 nl:hop:10|line=hop
medir-y-comparar|conv:mm:w|
el-reloj|clock:h clock:half|clock=read
monedas-y-billetes|money:e|
recuento-y-graficos|data:tally data:bar:1|
[2-primaria]
numeros-hasta-999|ten:3 disc:3 nl:int:1000|disc=three
comparar-y-ordenar-numeros|nl:cmp:1000 nl:near:1000|line=add100
suma-y-resta-con-llevadas|disc:3:ren nl:add:100 frame:over:20|disc=three
calculo-mental|frame:make10 nl:more:10 nl:more:100|line=add100
la-multiplicacion|arr:add arr:mul:lo nl:hop:lo|array=mul
repartos|arr:div:lo|array=mul
problemas|bar:rest bar:more bar:fewer|bar=cmp
mitad-tercio-y-cuarto|shade:part:lo shade:part|frac=one
patrones-y-series|pat:3 pat:4 nl:seq|line=hop
longitud-masa-y-capacidad|conv:cm:w conv:kg:e conv:mm:w|units=cm,kg
el-reloj-y-el-calendario|clock:half clock:q|clock=read
el-dinero|money:mid money:big|
graficos-y-tablas|data:pic data:bar:1 data:bar:2|
seguro-posible-o-imposible|nl:likely:3|chance
[3-primaria]
numeros-hasta-9999|disc:4 nl:int:1000|disc=four
comparar-ordenar-y-redondear|nl:round:10 nl:round:100 nl:near:1000|line=round
suma-y-resta|disc:4:ren bar:fewer:1000 disc:4|disc=four
calculo-mental|nl:add:1000 nl:more:100 bal:eq|line=add100
tablas-de-multiplicar|arr:mul nl:hop|array=mul
multiplicacion|arr:mul shift:mul:w|array=big
division|arr:div nl:hop|array=mul
problemas|bar:more:1000 bar:rest:1000 bar:times|bar=cmp,unit
fracciones|shade:part nl:frac shade:part:mid|frac=one
patrones-e-igualdades|bal:eq nl:seq pat:4|line=hop
medidas-de-longitud|conv:km+cm:e conv:mm:w conv:cm:r|units=km,cm,mm
masa-y-capacidad|conv:kg+cL:r conv:kg:e|units=kg,L
el-reloj-y-el-calendario|clock:five clock:q clock:el|clock
el-dinero|money:big money:change|
graficos-y-tablas|data:bar:2 data:pic|
probabilidad|nl:likely:3 nl:likely:w|chance
[4-primaria]
numeros-de-hasta-seis-cifras|disc:5 shift:mul:w|disc=four
comparar-y-redondear-numeros|nl:round:1000 nl:round:10000 nl:round:100|line=round
suma-y-resta|bar:fewer:1000 disc:4:ren bar:more:1000|disc=four
calculo-mental-y-estimacion|shift:mul:w nl:add:1000 nl:round:100|slide
multiplicacion|arr:mul shift:mul:w|array=big
division|arr:div nl:hop|array=mul
multiplos-y-divisores|arr:fac nl:hop|array=mul
problemas-de-dos-operaciones|bar:times bar:rest:1000 bar:more:1000|bar=unit,cmp
fracciones|shade:part nl:frac nl:ofn|frac=one
fracciones-equivalentes|shade:eq|frac=cmp
numeros-decimales|nl:dec disc:dec nl:dec:2|disc=dec
suma-y-resta-de-decimales|disc:dec:ren nl:dec:2|disc=dec
medidas-de-longitud|conv:km+cm+mm:c shift:convS+convB:cm:w|units=km,cm,mm
masa-y-capacidad|conv:kg+t+cL+dL:c conv:kg+cL:r|units=kg,t,cL,dL
el-tiempo-y-el-reloj|clock:el clock:24 clock:five|clock
el-dinero|money:change money:big|
patrones-e-igualdades|nl:seq bal:eq|bar=cmp
graficos-y-tablas|data:bar:2 data:pic data:bar|
probabilidad|nl:likely:w nl:likely:3|chance
[5-primaria]
numeros-grandes|disc:5 shift:mul+div:w nl:round:10000|slide
numeros-enteros|nl:temp nl:neg|line=neg
potencias|arr:sq|array=mul
multiplos-divisores-y-primos|arr:fac nl:hop nl:lcm|array=mul
fracciones|shade:eq nl:mixed nl:frac|frac=one,cmp
operaciones-con-fracciones|shade:add shade:sub shade:mulw nl:ofn|frac=add
numeros-decimales|nl:roundd:1 nl:dec:2 disc:dec|disc=dec
operaciones-con-decimales|shift:mul+div disc:dec:ren|slide
porcentajes|pct:p ratio:pct pct:f|pct=grid,of
proporcionalidad|ratio:rec ratio:rate bar:times|ratio=line
expresiones-y-ecuaciones|bal:one bal:eq|bal
medidas-de-longitud-masa-y-capacidad|shift:convS+convB:cl:w shift:convS+convB:t:w conv:kg+t+cL+dL:c|units=km,kg,t,cL,dL
estadistica|data:mean data:bar|data=mean
probabilidad|shade:prob nl:likely:w|chance
medida-del-tiempo|clock:el clock:24 conv:h|clock=dur
[6-primaria]
numeros-grandes|shift:mul+div disc:5|slide
numeros-enteros|nl:neg nl:opp nl:temp|line=neg
potencias-y-raiz-cuadrada|arr:sq nl:root|array=mul
multiplos-divisores-mcm-y-mcd|nl:lcm arr:fac|line=hop
fracciones|shade:eq nl:mixed nl:frac|frac=cmp
operaciones-con-fracciones|shade:addu shade:subu fxf shade:divu|frac=add,mul
numeros-decimales|disc:dec3 nl:roundd:01 nl:fdp|disc=dec
operaciones-con-decimales|shift:mul+div nl:roundd:1|slide
porcentajes|ratio:pct pct:p+d+f ratio:whole|pct
proporcionalidad|ratio:rec ratio:scale ratio:rate|ratio=line
expresiones-y-ecuaciones|bal:two bal:one|bal
medidas-de-longitud-masa-y-capacidad|shift:convS+convB:cl shift:convS+convB:t conv:kg+t+cL|units=t,kg,cL,L
estadistica|data:mean data:median data:pie|data=mean
probabilidad|shade:prob nl:likely shade:prob:pct|chance
[1-eso]
divisibilidad|arr:fac nl:lcm|array=mul
numeros-enteros|nl:add:neg nl:opp nl:mulneg nl:abs|line=neg
potencias-y-raices|arr:sq nl:root|array=mul
fracciones|shade:addu shade:subu fxf shade:divu nl:nfrac|frac=add,mul
numeros-decimales|nl:roundd:01 shift:mul+div nl:fdp|slide
proporcionalidad-y-porcentajes|ratio:rec ratio:pct ratio:whole|pct=of,chg
lenguaje-algebraico|nl:nth tiles:exp|tiles=exp
ecuaciones-de-primer-grado|bal:both bal:two|bal
estadistica|data:mean data:median data:pie|data=mean
probabilidad|shade:prob shade:prob:pct|chance
[2-eso]
fracciones-y-decimales|nl:fdp shade:addu fxf|frac=add,mul
potencias-y-notacion-cientifica|shift:sci|slide
proporcionalidad-directa-e-inversa|rate:prop+dt+water ratio:rate|graph=line
porcentajes|ratio:pct ratio:whole pct:p+d+f|pct=chg
polinomios-e-identidades-notables|tiles:sq tiles:exp|tiles=exp
ecuaciones-de-primer-y-segundo-grado|bal:both tiles:fac|bal
sistemas-de-ecuaciones|sys:show sys|graph=sys
estadistica|data:median data:mean data:pie|data=mean
probabilidad|shade:prob nl:likely|chance
[3-eso]
numeros-racionales-e-irracionales|nl:irr nl:fdp nl:err|
potencias-y-radicales|shift:sci nl:root|slide
sucesiones-y-progresiones|nl:nth nl:seq nl:seq:geo|line=hop
polinomios-y-ruffini|tiles:exp tiles:sq|tiles=exp
ecuaciones-de-segundo-grado|tiles:fac tiles:sq|tiles=sq
sistemas-de-ecuaciones|sys|graph=sys
funciones-y-sus-propiedades|rate:dt+vt+water line:si|graph=line
funciones-lineales-y-cuadraticas|line:si line:par shiftg:sq|graph=line,par
estadistica|data:median data:q1 data:mean|data=dots
probabilidad|venn shade:prob|chance
[4-eso]
numeros-reales-e-intervalos|ineq nl:irr nl:abs|
radicales-y-logaritmos|nl:log nl:root|
polinomios-y-fracciones-algebraicas|tiles:fac tiles:sq|tiles=exp
ecuaciones-y-sistemas|sys tiles:fac|graph=sys
inecuaciones|ineq:solve ineq|bal
trigonometria|uc:val uc:deg|uc
geometria-analitica|vec:tip line:par vec:add|vec
funciones-elementales|shiftg:rec+exp expo shiftg:sq|graph=shift,exp
porcentajes-e-interes-compuesto|expo ratio:pct|pct=chg
estadistica-bidimensional|data:fit|data=fit
probabilidad|venn shade:prob|chance
[1-bachillerato]
numeros-reales-y-logaritmos|nl:log ineq nl:irr|
numeros-complejos|vec:cpx|vec
ecuaciones-e-inecuaciones|ineq:solve tiles:fac|bal
trigonometria|uc:rad uc:val sine|uc
vectores-en-el-plano|vec:add+sub+scal vec:tip|vec
geometria-analitica|line:par line:si|graph=line
lugares-geometricos-y-conicas|circ shiftg:sq|graph=circ
funciones|shiftg:sq+rec+exp expo|graph=shift
limites-y-continuidad|shiftg:rec|graph=shift
derivadas|tan|calc=tan
aplicaciones-de-las-derivadas|tan shiftg:cub|calc=tan
estadistica-bidimensional|data:fit|data=fit
[2-bachillerato]
limites-y-continuidad|shiftg:rec+exp|graph=shift
derivadas|tan|calc=tan
aplicaciones-de-las-derivadas|tan|calc=tan
integrales-definidas-y-areas|integ|calc=area
probabilidad|venn|chance
distribucion-binomial|shade:prob|chance
distribucion-normal|data:norm|data=norm
[1-bachillerato-ccss]
aritmetica-mercantil|ratio:pct expo ratio:whole|pct=chg
numeros-reales-y-logaritmos|nl:log ineq|
ecuaciones-e-inecuaciones|ineq:solve tiles:fac|bal
sistemas-de-ecuaciones|sys|graph=sys
funciones|line:si shiftg:sq expo|graph=line,par,exp
limites-y-continuidad|shiftg:rec|graph=shift
derivadas|tan|calc=tan
estadistica-bidimensional|data:fit|data=fit
probabilidad|venn shade:prob|chance
distribuciones-binomial-y-normal|data:norm|data=norm
[2-bachillerato-ccss]
sistemas-de-ecuaciones-lineales|sys:show|graph=sys
limites-y-continuidad|shiftg:rec|graph=shift
derivadas-y-aplicaciones|tan|calc=tan
integrales|integ|calc=area
probabilidad|venn|chance
muestreo-y-distribucion-de-medias|data:norm|data=norm
intervalos-de-confianza|data:norm|data=norm
"""
UNITS["br"] = """
[1-ano]
numeros-ate-100|ten:2 ten:ex nl:int:100|ten=b10
numeros-ordinais|frame:show:10 nl:more:1|ten=fr10
contar-e-estimar-quantidades|frame:show:20 frame:make10 data:tally|ten=fr10
comparar-e-ordenar-numeros|nl:cmp:20 nl:near:100 nl:cmp:100|line=add20
dezenas-e-unidades|ten:teen ten:2 ten:ex|ten=b10
fatos-basicos-da-adicao|frame:add:10 bond frame:make10|ten=fr10
adicao-e-subtracao-ate-20|frame:add:20 frame:sub:20 nl:add:20|line=add20
problemas-de-adicao-e-subtracao|bar:rest:20 frame:add:20 frame:sub:20|bond
sequencias-e-padroes|pat:2 pat:3 nl:hop:10|line=hop
comprimento-massa-e-capacidade|conv:mm:w|
sistema-monetario|money:e|
probabilidade|nl:likely:3|chance
tabelas-e-graficos|data:bar:1 data:tally|
pesquisa|data:tally data:bar:1|
[2-ano]
numeros-ate-1000|ten:3 nl:int:1000 disc:3|disc=three
comparar-e-ordenar-numeros|nl:near:1000 nl:cmp:1000|line=add100
compor-e-decompor-numeros|disc:3 ten:3 bond|disc=three
estimar-e-comparar-quantidades|frame:show:20 bar:more:20|ten=fr10
fatos-basicos-de-adicao-e-subtracao|frame:over:20 frame:make10 frame:sub:20|ten=fr10
adicao-e-subtracao|disc:3:ren nl:add:100 nl:more:10|disc=three
problemas-de-adicao-e-subtracao|bar:more bar:fewer bar:rest|bar=cmp
multiplicacao-por-2-3-4-e-5|arr:add nl:hop:lo arr:mul:lo|array=mul
dobro-metade-triplo-e-terca-parte|frame:dbl:20 frame:half:20 arr:mul:lo|ten=fr10
sequencias-numericas|nl:seq nl:hop:10 nl:more:100|line=hop
padroes-e-sequencias-repetitivas|pat:3 pat:4|line=hop
medidas-de-comprimento|conv:mm:w conv:cm:w|units=cm,mm
massa-e-capacidade|conv:kg:e|units=kg,L
horas-e-intervalos-de-tempo|clock:h clock:half clock:q|clock=read
sistema-monetario|money:mid money:e|
probabilidade|nl:likely:3 nl:likely:w|chance
tabelas-e-graficos|data:bar:1 data:bar:2|
pesquisa-e-organizacao-de-dados|data:tally data:pic|
[3-ano]
numeros-ate-9999|disc:4 nl:int:1000|disc=four
comparar-e-ordenar-numeros|nl:near:1000 nl:round:100 nl:round:10|line=round
calculo-mental|nl:more:10 nl:add:100 nl:more:100|line=add100
adicao|disc:4:ren disc:3:ren nl:add:1000|disc=four
subtracao|bar:fewer:1000 nl:add:100:m disc:4|disc=four
problemas-de-adicao-e-subtracao|bar:rest:1000 bar:more:1000 bar:fewer:1000|bar=cmp
tabuada|arr:mul arr:add nl:hop|array=mul
multiplicacao|arr:mul nl:hop bar:times|array=mul,big
divisao|arr:div arr:div:lo nl:hop|array=mul
metade-terca-e-quarta-parte|shade:part:lo nl:ofn shade:part|frac=one
sequencias-numericas|nl:seq nl:hop|line=hop
igualdade|bal:eq bond:20|bond
medidas-de-comprimento|conv:cm:r conv:mm:w conv:cm:e|units=cm,mm
massa-e-capacidade|conv:kg:e conv:kg:r|units=kg,L
horas-e-intervalos-de-tempo|clock:five clock:el clock:q|clock
sistema-monetario|money:big money:change|
tabelas-e-graficos|data:bar:2 data:pic|
probabilidade|nl:likely:w nl:likely:3|chance
[4-ano]
numeros-ate-dezenas-de-milhar|disc:5 nl:round:1000|disc=four
adicao-e-subtracao|disc:4:ren bar:fewer:1000 nl:add:1000|disc=four
relacoes-entre-as-operacoes|bond:100 arr:div bar:rest:1000|bond
propriedades-e-calculo-mental|arr:mul shift:mul:w nl:add:1000|array=big
multiplicacao|arr:mul bar:times arr:add|array=big
divisao|arr:div bar:times|array=mul
fracoes-unitarias|shade:part nl:frac nl:ofn|frac=one
decimos-e-centesimos|disc:dec nl:dec pct:f|disc=dec
sequencias-e-multiplos|nl:hop nl:seq arr:fac|line=hop
igualdade|bal:eq bal:one|bal
medidas-de-comprimento-massa-e-capacidade|conv:km+cm+mm:c conv:kg:c shift:convS+convB:cm:w|units=km,cm,mm,kg,L
horas-e-intervalos-de-tempo|clock:el clock:24 clock:five|clock
temperatura|nl:temp|line=neg
sistema-monetario|money:change money:big|
probabilidade|nl:likely:w shade:prob|chance
tabelas-e-graficos|data:bar:2 data:pic data:bar|
[5-ano]
numeros-ate-centenas-de-milhar|nl:round:10000 disc:5 shift:mul+div:w|slide
numeros-decimais|disc:dec3 nl:dec:2 nl:roundd:1|disc=dec
fracoes|nl:frac nl:mixed shade:part:mid|frac=one
fracoes-equivalentes|shade:eq nl:frac|frac=cmp
comparar-e-ordenar-fracoes-e-decimais|nl:fdp nl:dec:2 shade:eq|frac=cmp
porcentagem|pct:p ratio:pct pct:f|pct=grid,of
adicao-e-subtracao|disc:dec:ren shade:add shade:sub|disc=dec
multiplicacao|arr:mul bar:times shift:mul:w|array=big
divisao|arr:div nl:ofn|array=mul
multiplicacao-e-divisao-com-decimais|shift:mul+div|slide
igualdade-e-termo-desconhecido|bal:one bal:eq|bal
proporcionalidade-e-partilha|ratio:rec ratio:rate bar:times|ratio=line
plano-cartesiano|q1:pt q1:slide|q1
medidas-e-transformacoes|shift:convS+convB:cm:w conv:kg:c conv:h|units=km,cm,kg,L,h
probabilidade|shade:prob nl:likely|chance
tabelas-e-graficos|data:mean data:bar data:pie|data=mean
[6-ano]
numeros-naturais-e-sistema-de-numeracao|disc:5 nl:round:10000|slide
operacoes-com-numeros-naturais|bar:times bar:rest:1000 arr:sq|array=big
multiplos-divisores-e-numeros-primos|arr:fac nl:hop|array=mul
mmc-e-mdc|nl:lcm arr:fac|line=hop
fracoes|shade:eq nl:ofn nl:mixed|frac=one,cmp
operacoes-com-fracoes|shade:addu shade:subu shade:add|frac=add
numeros-decimais|nl:fdp disc:dec3 nl:dec:2|disc=dec
operacoes-com-decimais|disc:dec:ren shift:mul+div|slide
arredondamento-e-estimativa|nl:round:1000 nl:roundd:1 nl:round:100|line=round
porcentagem|ratio:pct pct:p+d+f|pct
igualdade-e-partilha|bal:one bar:times bar:ratio|bal
plano-cartesiano|q1:pt q1:slide|q1
grandezas-e-medidas|conv:kg+t:c shift:convS+convB:cm conv:h|units=km,cm,kg,t,L,h
probabilidade|shade:prob shade:prob:pct|chance
tabelas-e-graficos|data:pie data:bar|data=mean
[7-ano]
multiplos-divisores-mmc-e-mdc|nl:lcm arr:fac|line=hop
numeros-inteiros|nl:neg nl:opp nl:abs nl:temp|line=neg
operacoes-com-numeros-inteiros|nl:add:neg nl:mulneg nl:subn|line=neg
fracoes-e-seus-significados|nl:ofn shade:share fxf|frac=mul
numeros-racionais|nl:nfrac nl:fdp nl:mixed|line=neg
porcentagem-acrescimos-e-descontos|ratio:pct ratio:whole|pct=chg,of
linguagem-algebrica-e-expressoes|tiles:exp nl:nth|tiles=exp
sequencias|nl:nth nl:seq|line=hop
equacoes-do-1-grau|bal:two bal:both|bal
proporcionalidade-direta-e-inversa|ratio:rec rate:prop+water moment|ratio=line
probabilidade-e-frequencia|shade:prob shade:prob:pct|chance
media-e-amplitude|data:mean|data=mean
graficos-de-setores-e-pesquisa|data:pie|data=mean
[8-ano]
potencias-e-notacao-cientifica|shift:sci|slide
radiciacao|nl:root arr:sq|
porcentagens|ratio:whole ratio:pct|pct=chg
expressoes-algebricas-e-polinomios|tiles:exp tiles:sq|tiles=exp
equacoes-com-duas-incognitas|line:si line:par|graph=line
sistemas-de-equacoes|sys:show sys|graph=sys
sequencias-recursivas-e-nao-recursivas|nl:nth nl:seq:geo nl:seq|line=hop
grandezas-proporcionais|rate:prop+dt+water ratio:scale moment|graph=line
probabilidade|shade:prob venn|chance
medidas-de-tendencia-central|data:median data:mean|data=mean
[9-ano]
numeros-reais|nl:irr nl:root|
potencias-e-radicais|nl:root shift:sci|
notacao-cientifica|shift:sci|slide
porcentagens-e-juros-compostos|expo ratio:pct|pct=chg
funcoes|line:si rate:dt+vt|graph=line
razoes-entre-grandezas|rate:dt+vt+water ratio:rate|graph=line
grandezas-proporcionais|ratio:rec moment rate:prop|ratio=line
produtos-notaveis-e-fatoracao|tiles:sq tiles:fac|tiles=exp
equacoes-do-2-grau|tiles:fac tiles:sq|tiles=sq
probabilidade|venn shade:prob|chance
graficos-e-estatistica|data:bar data:pie data:median|data=mean
[1-serie]
notacao-cientifica-e-medidas|shift:sci nl:err|slide
grandezas-compostas|rate:dt+water ratio:rate|graph=line
funcoes-e-taxa-de-variacao|rate:vt+dt line:si|calc=tan
funcao-quadratica|shiftg:sq|graph=par
maximo-e-minimo-da-funcao-quadratica|shiftg:sq|graph=par
progressao-aritmetica|nl:nth nl:seq|line=hop
progressao-geometrica|nl:seq:geo expo|graph=exp
funcao-exponencial|expo shiftg:exp|graph=exp,shift
logaritmos|nl:log|
sistemas-lineares|sys sys:show|graph=sys
tabelas-e-graficos-estatisticos|data:pie data:bar|data=mean
medidas-de-tendencia-central-e-dispersao|data:median data:mean data:norm|data=mean,norm
[2-serie]
ciclo-trigonometrico-e-radianos|uc:rad uc:deg uc:val|uc
funcoes-seno-e-cosseno|sine|graph=sine
probabilidade-e-espaco-amostral|venn shade:prob|chance
probabilidade-condicional-e-eventos-sucessivos|venn|chance
[3-serie]
juros-simples-e-compostos|expo ratio:pct|graph=exp
taxas-e-indices|ratio:pct ratio:whole|pct=chg
modelos-com-funcoes|line:si expo shiftg:sq|graph=line,exp,par
pesquisa-amostral-e-relatorio|data:norm|data=norm
correlacao-e-reta-de-ajuste|data:fit|data=fit
"""
UNITS["it"] = """
[classe-prima]
numeri-fino-a-10|frame:show:10 nl:cmp:10 frame:make10|ten=fr10
numeri-fino-a-20|frame:show:20 ten:teen nl:int:20|ten=fr10
confrontare-i-numeri|nl:cmp:20 nl:cmp:10 nl:near:20|line=add20
amici-del-10|frame:make10 bond|ten=fr10
addizioni-entro-10|frame:add:10 bond|bond
sottrazioni-entro-10|frame:sub:10 bond|ten=fr10
addizioni-e-sottrazioni-entro-20|nl:add:20 frame:over:20 frame:sub:20|line=add20
problemi|bond bar:rest:20 nl:add:20|bond
euro|money:e|
misure|conv:mm:w|
il-tempo|clock:h clock:half|clock=read
ritmi-classificazioni-e-dati|pat:2 pat:3 data:tally|
[classe-seconda]
numeri-fino-a-100|ten:2 ten:ex nl:int:100|ten=b10
confrontare-e-ordinare-i-numeri|nl:cmp:100 nl:near:100 ten:2|line=add100
pari-e-dispari|frame:dbl:20 frame:half:20 nl:hop:lo|ten=fr10
addizioni-entro-100|nl:add:100:p nl:more:10 frame:over:20|line=add100
sottrazioni-entro-100|nl:add:100:m nl:more:10|line=add100
addizioni-e-sottrazioni-in-colonna|disc:3:ren ten:2 disc:3|disc=three
la-moltiplicazione|arr:add arr:mul:lo nl:hop:lo|array=mul
tabelline|arr:mul nl:hop arr:mul:lo|array=mul
la-divisione|arr:div:lo nl:hop:lo|array=mul
doppio-e-meta|frame:dbl:20 frame:half:20 shade:part:lo|ten=fr10
problemi|bar:rest bar:more bar:fewer|bar=cmp
euro|money:mid money:small|
orologio-e-calendario|clock:half clock:q clock:h|clock=read
misure|conv:mm:w conv:cm:w|units=cm
classificazioni-e-dati|data:tally data:bar:1 venn:lo|
[classe-terza]
numeri-fino-a-1000|ten:3 disc:3 nl:int:1000|disc=three
confrontare-e-ordinare-i-numeri|nl:cmp:1000 nl:near:1000 nl:round:100|line=round
calcolo-mentale|nl:add:100 nl:more:100 bal:eq|line=add100
addizioni-in-colonna|disc:3:ren bar:more:1000 disc:3|disc=three
sottrazioni-in-colonna|disc:3 bar:fewer:1000 nl:add:1000|disc=three
tabelline|arr:mul nl:hop arr:fac|array=mul
moltiplicazioni-in-colonna|arr:mul shift:mul:w|array=big
divisioni|arr:div nl:hop|array=mul
moltiplicare-e-dividere-per-10-100-1000|shift:mul:w shift:mul+div:w|slide
frazioni|shade:part shade:part:mid nl:frac|frac=one
numeri-decimali|nl:dec disc:dec|disc=dec
problemi|bar:more:1000 bar:rest:1000 bar:times|bar=cmp,unit
misure-di-lunghezza|conv:km+cm:e conv:mm:w conv:dm:w|units=km,cm,dm,mm
peso-e-capacita|conv:kg:e conv:kg+cL:r|units=kg,L,cL,dL
euro|money:big money:change|
orologio-e-tempo|clock:five clock:q clock:el|clock
dati-e-probabilita|data:bar:2 data:pic nl:likely:3|chance
[classe-quarta]
numeri-entro-il-milione|disc:5 nl:round:10000 nl:round:1000|disc=four
addizioni-e-sottrazioni|disc:4:ren bar:fewer:1000 bar:more:1000|disc=four
moltiplicazioni|arr:mul shift:mul:w|array=big
divisioni|arr:div nl:hop shift:mul+div:w|array=mul
multipli-e-divisori|arr:fac nl:hop|array=mul
frazioni|shade:eq shade:part nl:frac shade:add|frac=one,cmp
frazione-di-un-numero|nl:ofn bar:frac|bar=frac
numeri-decimali|nl:dec:2 disc:dec nl:dec|disc=dec
operazioni-con-i-decimali|disc:dec:ren shift:mul+div|disc=dec
problemi|bar:times bar:rest:1000 bar:more:1000|bar=unit,cmp
misure|conv:kg+t+cL+dL:c shift:convS+convB:cm:w conv:km+cm+mm:c|units=km,cm,kg,t,cL,dL
compravendita|money:change bar:rest:1000|
misure-di-tempo|clock:el clock:24 conv:h|clock=dur
statistica-e-probabilita|data:mean data:bar:2 nl:likely:w|data=mean
[classe-quinta]
grandi-numeri|disc:5 shift:mul+div:w nl:round:10000|slide
numeri-relativi|nl:temp nl:neg nl:opp|line=neg
numeri-decimali|disc:dec3 nl:dec:2 nl:roundd:1|disc=dec
addizioni-e-sottrazioni-con-i-decimali|disc:dec:ren nl:dec:2|disc=dec
moltiplicazioni-e-divisioni-con-i-decimali|shift:mul+div|slide
divisioni-con-due-cifre-al-divisore|arr:div nl:hop shift:mul+div:w|array=big
multipli-divisori-e-numeri-primi|arr:fac nl:lcm nl:hop|array=mul
potenze|arr:sq shift:mul:w|array=mul
espressioni|bal:eq bal:one|bal
frazioni|shade:eq nl:mixed nl:frac|frac=one,cmp
operazioni-con-le-frazioni|shade:add shade:sub shade:mulw nl:ofn|frac=add
percentuali|pct:p ratio:pct pct:f|pct=grid,of
compravendita|money:change ratio:pct bar:fewer:1000|pct=chg
problemi|ratio:rate ratio:rec bar:times|ratio=line
misure-ed-equivalenze|shift:convS+convB:cl:w shift:convS+convB:t:w conv:kg+t+cL+dL:c|units=km,kg,t,cL,dL
statistica-e-probabilita|data:mean data:median shade:prob data:pie|data=mean
[prima-media]
insiemi|venn:lo venn|
numeri-naturali-e-operazioni|disc:5 nl:round:1000 bal:eq|line=round
potenze|arr:sq shift:sci|array=mul
divisibilita-e-numeri-primi|arr:fac nl:hop|array=mul
mcd-e-mcm|nl:lcm arr:fac|line=hop
frazioni|shade:eq nl:mixed nl:frac bar:frac|frac=cmp
operazioni-con-le-frazioni|shade:addu shade:subu fxf shade:divu|frac=add,mul
statistica|data:mean data:median data:pie|data=mean
[seconda-media]
numeri-decimali-e-frazioni|nl:fdp nl:roundd:01 pct:p+d+f|pct=grid
radice-quadrata|nl:root arr:sq|array=mul
rapporti-e-proporzioni|ratio:rec ratio:scale bar:ratio|ratio
proporzionalita-diretta-e-inversa|rate:prop+dt+water ratio:rate|graph=line
percentuali|ratio:pct ratio:whole pct:p+d+f|pct=of,chg
piano-cartesiano-e-grafici|q1:pt q1:slide rate:dt|q1
probabilita|shade:prob shade:prob:pct nl:likely|chance
[terza-media]
numeri-relativi|nl:neg nl:opp nl:abs nl:nfrac|line=neg
operazioni-con-i-numeri-relativi|nl:add:neg nl:mulneg|line=neg
calcolo-letterale-monomi|nl:nth bal:eq|
polinomi-e-prodotti-notevoli|tiles:sq tiles:exp|tiles=exp
equazioni-di-primo-grado|bal:both bal:two bal:one|bal
problemi-con-le-equazioni|bar:times bar:ratio bal:two|bar=unit
statistica-e-indici-di-posizione|data:median data:mean data:pie|data=mean
probabilita-di-eventi-composti|venn shade:prob|chance
[prima-liceo]
insiemi-e-logica|venn|
numeri-naturali-interi-e-razionali|nl:add:neg nl:nfrac nl:lcm|line=neg
monomi-e-polinomi|tiles:exp|tiles=exp
prodotti-notevoli|tiles:sq tiles:exp|tiles
scomposizione-in-fattori|tiles:fac tiles:sq|tiles=exp
equazioni-lineari|bal:both bal:two|bal
disequazioni-lineari|ineq:solve ineq|bal
funzioni|line:si rate:prop+dt+water shiftg:sq|graph=line,par
statistica|data:mean data:median data:q1|data=dots
[seconda-liceo]
frazioni-algebriche|tiles:fac|tiles=exp
sistemi-lineari|sys sys:show|graph=sys
radicali|nl:root nl:irr|
equazioni-di-secondo-grado|tiles:fac tiles:sq|tiles=sq
disequazioni-di-secondo-grado|ineq shiftg:sq|graph=par
probabilita|venn shade:prob|chance
[terza-liceo]
equazioni-e-disequazioni-con-valore-assoluto-e-irrazionali|nl:abs ineq|graph=shift
funzioni-e-loro-proprieta|shiftg:sq+rec+exp line:si|graph=shift
successioni-e-progressioni|nl:nth nl:seq nl:seq:geo|line=hop
retta-e-fasci-di-rette|line:par line:si|graph=line,sys
parabola|shiftg:sq|graph=par
circonferenza-nel-piano-cartesiano|circ|graph=circ
statistica-bivariata|data:fit|data=fit
[quarta-liceo]
funzione-esponenziale|expo shiftg:exp|graph=exp
logaritmi|nl:log|
equazioni-esponenziali-e-logaritmiche|nl:log expo|graph=exp
goniometria|uc:rad uc:val sine|uc
formule-goniometriche|uc:val uc:deg|uc
equazioni-goniometriche|uc:val|uc
numeri-complessi|vec:cpx|vec
probabilita-condizionata-e-bayes|venn shade:prob|chance
[quinta-liceo]
dominio-e-segno-di-una-funzione|ineq shiftg:rec+exp|graph=shift
limiti|shiftg:rec+exp|graph=shift
continuita-e-asintoti|shiftg:rec|graph=shift
derivate|tan|calc=tan
teoremi-del-calcolo-differenziale|tan|calc=tan
massimi-minimi-e-flessi|tan shiftg:cub|calc=tan
studio-di-funzione|shiftg:cub+rec tan|graph=shift
integrali-definiti-e-aree|integ|calc=area
distribuzioni-di-probabilita|data:norm|data=norm
"""
def for_country(cc):
    sub = CC[cc]["subject"]; out = {}; g = None
    P = os.path.join(ROOT, "site/worksheets/inc")
    fig = json.load(open("%s/fig/%s.json" % (P, cc)))["u"]; tr = json.load(open(P + "/solved-trial.json")); tr = set(tr["on"]) | set(tr["off"])
    for ln in UNITS[cc].strip().split("\n"):
        if ln[0] == "[": g = ln[1:-1]; continue
        slug, q, lab = ln.split("|"); k = "%s/%s/%s" % (sub, g, slug)
        if not os.path.isfile("%s/content/%s/%s.json" % (ROOT, cc, k)): sys.exit("no unit " + cc + "/" + k)
        if k in out: sys.exit("twice " + k)
        if k in fig: print("in fig.js already:", cc, k); continue
        if cc + "/" + k in tr: print("trial unit:", cc, k); continue
        out[k] = {"q": q.split(), "lab": lab}
    return out
UNITS["mx"] = """
[preescolar]
contar-hasta-10|frame:show:20 data:tally|ten=fr10
numeros-hasta-el-20|frame:show:20 ten:teen|ten=fr10
comparar-colecciones|nl:cmp:10 frame:show|ten=fr10
agregar-y-quitar|frame:add:10 frame:sub:10|ten=fr10
separar-y-repartir|frame:half:20 frame:make10|bond
monedas-y-billetes|money:small|
patrones|pat:2 pat:3|line=hop
clasificar-y-registrar-datos|data:tally data:bar:1|
[1-primaria]
numeros-hasta-100|ten:2 ten:ex nl:hop:10|ten=b10
comparar-y-ordenar-numeros|nl:cmp:100 nl:near:100 nl:int:100|line=add100
sucesiones-y-patrones|pat:3 nl:hop:10 pat:2|line=hop
sumas-y-restas-hasta-20|frame:add:20 bond frame:sub:20|ten=fr10
calculo-mental|frame:make10 nl:more:10 frame:over:20|line=add20
problemas-de-suma-y-resta|bond nl:add:20 bar:rest:20|bond
sumas-iguales-y-multiplicacion|arr:add nl:hop:lo|array=mul
tablas-y-pictogramas|data:tally data:bar:1|
[2-primaria]
numeros-hasta-1000|ten:3 disc:3 nl:int:1000|disc=three
comparar-y-ordenar-numeros|nl:near:1000 nl:cmp:1000 disc:3|line=add100
sucesiones-y-patrones|nl:seq pat:4 pat:3|line=hop
suma-y-resta|nl:add:100 disc:3:ren frame:over:20|disc=three
calculo-mental|nl:more:100 nl:more:10 frame:dbl:20|line=add100
problemas-de-suma-y-resta|bar:more bar:rest bar:fewer|bar=cmp
multiplicacion|arr:mul:lo arr:add nl:hop:lo|array=mul
reparto-y-division|arr:div:lo|array=mul
dobles-y-mitades|frame:dbl:20 frame:half:20 bar:times|ten=fr10
tablas-y-pictogramas|data:pic data:bar:1|
[3-primaria]
numeros-hasta-9999|disc:4 nl:int:1000|disc=four
comparar-y-ordenar-numeros|nl:near:1000 nl:cmp:1000 nl:round:100|line=round
suma-y-resta|disc:4:ren bar:more:1000 nl:add:1000|disc=four
calculo-mental|nl:more:100 bal:eq nl:add:1000|line=add100
tablas-de-multiplicar|arr:mul nl:hop arr:fac|array=mul
multiplicacion|arr:mul shift:mul:w bar:times|array=big
division|arr:div nl:hop|array=mul
problemas|bar:rest:1000 bar:times bar:fewer:1000|bar=cmp,unit
fracciones|shade:part nl:frac shade:part:mid|frac=one
medidas-de-longitud|conv:mm:w conv:cm:r conv:km+cm:e|units=km,cm,mm
masa-y-capacidad|conv:kg:e conv:kg+L:r|units=kg,L
el-reloj-y-el-tiempo|clock:q clock:five clock:el|clock
el-dinero|money:mid money:big money:change|
tablas-y-graficas|data:bar:2 data:pic|
sucesiones-y-patrones|nl:seq pat:4 bal:eq|line=hop
[4-primaria]
numeros-hasta-99999|disc:5 shift:mul:w|disc=four
comparar-y-redondear-numeros|nl:round:1000 nl:round:100 nl:near:1000|line=round
suma-y-resta|bar:more:1000 disc:4:ren bar:rest:1000|disc=four
multiplicacion|shift:mul:w arr:mul|array=big
division|arr:div nl:hop|array=mul
dobles-triples-y-mitades|bar:times arr:mul:lo|bar=unit
problemas|bar:times bar:rest:1000 money:change|bar=unit,cmp
fracciones|nl:frac shade:part nl:mixed|frac=one
fracciones-equivalentes|shade:eq nl:frac|frac=cmp
numeros-decimales|disc:dec nl:dec nl:dec:2|disc=dec
suma-y-resta-de-decimales|disc:dec:ren money:change nl:dec:2|disc=dec
suma-y-resta-de-fracciones|shade:add shade:sub|frac=add
longitud-masa-y-capacidad|conv:km+cm+mm:c conv:kg+L:r shift:convS+convB:cm:w|units=km,cm,mm,kg,L
el-tiempo|clock:el clock:five clock:24|clock
tablas-y-graficas|data:bar:2 data:pic data:mode|
[5-primaria]
numeros-hasta-cientos-de-millones|disc:5 nl:round:10000 shift:mul+div:w|slide
multiplicacion-y-division|arr:mul bar:times shift:mul:w|array=big
numeros-decimales|disc:dec3 nl:dec:2 nl:roundd:1|disc=dec
operaciones-con-decimales|disc:dec:ren shift:mul+div|slide
fracciones|nl:mixed shade:eq nl:frac|frac=one,cmp
suma-y-resta-de-fracciones|shade:addu shade:subu shade:add|frac=add
multiplicacion-de-fracciones-por-un-natural|shade:mulw nl:ofn|frac=one
proporcionalidad|ratio:rec ratio:rate bar:times|ratio=line
porcentajes|pct:p ratio:pct pct:f|pct=grid,of
longitud-masa-y-capacidad|shift:convS+convB:cl:w conv:kg+t+L:c shift:convS+convB:t:w|units=km,kg,t,L
tablas-y-graficas|data:bar data:pic data:mode|
probabilidad|nl:likely:w shade:prob nl:likely:3|chance
[6-primaria]
fracciones-y-decimales|nl:fdp shade:eq nl:mixed|frac=cmp
suma-y-resta-de-fracciones|shade:addu shade:subu|frac=add
operaciones-con-decimales|shift:mul+div nl:roundd:1 disc:dec:ren|slide
division-de-fracciones-entre-naturales|shade:share fxf shade:divu|frac=mul
proporcionalidad|ratio:rate ratio:rec ratio:scale|ratio=line
porcentajes|ratio:pct pct:p+d+f ratio:whole|pct
graficas-circulares|data:pie pct:p|pct=grid
media-moda-y-rango|data:mean data:mode|data=mean
probabilidad|shade:prob nl:likely shade:prob:pct|chance
[1-secundaria]
numeros-con-signo|nl:neg nl:temp nl:abs nl:opp|line=neg
operaciones-con-numeros-con-signo|nl:add:neg nl:mulneg|line=neg
fracciones-y-decimales|nl:fdp nl:nfrac nl:dec:2|frac=cmp
operaciones-con-fracciones-y-decimales|shade:addu fxf shift:mul+div shade:divu|frac=add,mul
mcd-y-mcm|nl:lcm arr:fac|line=hop
sucesiones-aritmeticas|nl:nth nl:seq|line=hop
lenguaje-algebraico|bal:one nl:nth tiles:exp|tiles=exp
ecuaciones-lineales|bal:two bal:both|bal
problemas-con-ecuaciones|bar:ratio bal:two bar:times|bal
porcentajes|ratio:pct ratio:whole pct:p+d+f|pct=of,chg
proporcionalidad|ratio:rate ratio:rec rate:prop+dt|ratio=line
conversion-de-unidades|shift:convS+convB:t shift:convS+convB:cl conv:mi|units=km,kg,t,L
tablas-y-graficas|data:pie data:bar data:pic|
frecuencias-y-medidas-de-tendencia-central|data:mean data:median data:mode|data=mean
probabilidad|shade:prob shade:prob:pct nl:likely|chance
[2-secundaria]
numeros-con-signo-en-la-recta|nl:nfrac nl:abs nl:opp nl:neg|line=neg
propiedades-de-las-operaciones|bal:eq arr:mul nl:add:neg|array=big
potencias-y-raiz-cuadrada|arr:sq nl:root|array=mul
notacion-cientifica|shift:sci|slide
expresiones-algebraicas-de-perimetros-y-areas|tiles:exp tiles:fac|tiles=exp
operaciones-con-polinomios|tiles:exp tiles:sq|tiles=exp
desigualdades|ineq ineq:solve|bal
sistemas-de-ecuaciones|sys:show sys|graph=sys
proporcionalidad-directa-e-inversa|rate:prop+dt+water ratio:rate|graph=line
histogramas-y-graficas-de-linea|data:bar data:fit|
media-mediana-moda-y-rango|data:median data:mean data:mode|data=mean
probabilidad-de-eventos|venn shade:prob nl:likely|chance
[3-secundaria]
jerarquia-de-operaciones|arr:sq bal:eq shift:sci|array=mul
sucesiones-cuadraticas|nl:nth nl:seq arr:sq|line=hop
productos-notables-y-factorizacion|tiles:sq tiles:fac tiles:exp|tiles=exp
ecuaciones-cuadraticas|tiles:fac tiles:sq shiftg:sq|tiles=sq
variacion-lineal-cuadratica-e-inversa|rate:prop+dt+vt shiftg:sq+rec|graph=line,par
reparto-proporcional|bar:ratio ratio:rec|bar=unit
razones-trigonometricas|uc:val uc:deg|uc
interpretacion-de-graficas|data:pie data:bar rate:dt+water|graph=line
medidas-de-dispersion|data:q1 data:median data:mean|data=dots
eventos-independientes-y-juegos-justos|shade:prob fxf shade:prob:pct|chance
[pensamiento-matematico-1]
probabilidad-frecuencial|shade:prob:pct nl:likely shade:prob|chance
probabilidad-teorica|shade:prob venn nl:likely|chance
probabilidad-condicional-y-teorema-de-bayes|venn shade:prob|chance
graficas-estadisticas|data:pie data:bar data:q1|data=dots
correlacion-y-recta-de-ajuste|data:fit line:si|data=fit
medidas-de-tendencia-central-y-dispersion|data:mean data:median data:q1|data=mean
distribucion-normal|data:norm|data=norm
prueba-de-hipotesis|data:norm|data=norm
[pensamiento-matematico-2]
lenguaje-algebraico-y-productos-notables|tiles:sq tiles:exp tiles:fac|tiles=exp
modelacion-algebraica|bal:both bar:ratio rate:pay+dt|bal
divisibilidad-y-numeros-primos|arr:fac nl:hop|array=mul
mcd-y-mcm|nl:lcm arr:fac|line=hop
numeros-reales|nl:irr nl:abs ineq nl:fdp|line=neg
proporcionalidad-y-porcentajes|ratio:pct ratio:rate ratio:whole|pct=of,chg
matematica-financiera|expo ratio:pct ratio:whole|pct=chg
geometria-analitica|line:par line:si circ|graph=line
funciones-lineales-cuadraticas-y-polinomiales|line:si shiftg:sq shiftg:cub|graph=line,par
sistemas-de-ecuaciones-lineales|sys sys:show|graph=sys
[pensamiento-matematico-3]
recta-tangente|tan line:si|calc=tan
modelacion-con-funciones|rate:vt+water+pay expo line:si|graph=line,exp
analisis-grafico-de-funciones|shiftg:sq+rec+exp|graph=shift
limites|shiftg:rec nl:near:100|graph=shift
continuidad|shiftg:rec+sq|graph=shift
la-derivada|tan|calc=tan
reglas-de-derivacion|tan|calc=tan
razon-de-cambio-instantanea|tan rate:vt|calc=tan
analisis-de-funciones-con-derivadas|tan shiftg:cub|calc=tan
funciones-exponenciales-y-logaritmicas|expo nl:log shiftg:exp|graph=exp
funciones-trigonometricas|uc:rad uc:val sine|uc
teorema-fundamental-del-calculo|integ|calc=area
[temas-selectos-1]
geometria-y-razones-trigonometricas|uc:val uc:deg|uc
rectas-y-sistemas-de-ecuaciones|line:par sys line:si|graph=line
parabola|shiftg:sq|graph=par
circunferencia|circ|graph=circ
[temas-selectos-2]
composicion-y-sistemas-dinamicos|expo nl:seq:geo|graph=exp
sucesiones-y-series|nl:seq:geo nl:nth nl:seq|line=hop
sumas-de-riemann|integ|calc=area
integral-definida-y-teorema-fundamental|integ|calc=area
"""
UNITS["ar"] = """
[1-grado]
numeros-hasta-99|ten:ex nl:int:100 ten:2|ten=b10
comparar-y-ordenar-numeros|nl:cmp:100 nl:cmp:20 nl:near:100|line=add100
sumas-y-restas-hasta-20|frame:sub:20 bond frame:add:20|ten=fr10
sumas-y-restas-hasta-99|nl:more:10 ten:2 nl:more:1|line=add100
problemas|nl:add:20 bar:rest:20 bond|bond
dobles-y-mitades|frame:dbl:20 frame:half:20|ten=fr10
patrones-y-series|pat:3 nl:hop:10 pat:2|line=hop
medir-y-comparar|conv:mm:w|
el-reloj|clock:half clock:h|clock=read
recuento-y-graficos|data:tally data:bar:1|
[2-grado]
numeros-hasta-999|ten:3 disc:3 nl:int:1000|disc=three
comparar-y-ordenar-numeros|nl:near:1000 nl:cmp:1000|line=add100
suma-y-resta-con-llevadas|disc:3:ren nl:add:100 frame:over:20|disc=three
calculo-mental|nl:more:10 nl:more:100 frame:make10|line=add100
la-multiplicacion|arr:add arr:mul:lo nl:hop:lo|array=mul
repartos|arr:div:lo|array=mul
problemas|bar:rest bar:more bar:fewer|bar=cmp
mitad-tercio-y-cuarto|shade:part shade:part:lo|frac=one
patrones-y-series|pat:3 pat:4 nl:seq|line=hop
longitud-masa-y-capacidad|conv:kg:e conv:mm:w conv:cm:w|units=cm,kg
el-reloj-y-el-calendario|clock:half clock:q|clock=read
graficos-y-tablas|data:bar:1 data:bar:2 data:pic|
seguro-posible-o-imposible|nl:likely:3|chance
[3-grado]
numeros-hasta-9999|disc:4 nl:int:1000|disc=four
comparar-ordenar-y-redondear|nl:round:100 nl:near:1000 nl:round:10|line=round
suma-y-resta|disc:4:ren bar:fewer:1000 disc:4|disc=four
calculo-mental|nl:more:100 bal:eq nl:add:1000|line=add100
tablas-de-multiplicar|arr:mul nl:hop|array=mul
multiplicacion|shift:mul:w arr:mul|array=big
division|arr:div nl:hop|array=mul
problemas|bar:rest:1000 bar:times bar:more:1000|bar=cmp,unit
fracciones|shade:part nl:frac shade:part:mid|frac=one
patrones-e-igualdades|nl:seq pat:4 bal:eq|line=hop
medidas-de-longitud|conv:km+cm:e conv:mm:w conv:cm:r|units=km,cm,mm
masa-y-capacidad|conv:kg:e conv:kg+cL:r|units=kg,L
el-reloj-y-el-calendario|clock:five clock:q clock:el|clock
graficos-y-tablas|data:pic data:bar:2|
probabilidad|nl:likely:3 nl:likely:w|chance
[4-grado]
numeros-de-hasta-seis-cifras|disc:5 shift:mul:w|disc=four
comparar-y-redondear-numeros|nl:round:10000 nl:round:100 nl:round:1000|line=round
suma-y-resta|bar:fewer:1000 disc:4:ren bar:more:1000|disc=four
calculo-mental-y-estimacion|nl:add:1000 nl:round:100 shift:mul:w|slide
multiplicacion|arr:mul shift:mul:w|array=big
division|nl:hop arr:div|array=mul
multiplos-y-divisores|arr:fac nl:hop|array=mul
problemas-de-dos-operaciones|bar:rest:1000 bar:more:1000 bar:times|bar=unit,cmp
fracciones|shade:part nl:frac nl:ofn|frac=one
fracciones-equivalentes|shade:eq|frac=cmp
numeros-decimales|nl:dec disc:dec nl:dec:2|disc=dec
suma-y-resta-de-decimales|nl:dec:2 disc:dec:ren|disc=dec
medidas-de-longitud|conv:km+cm+mm:c shift:convS+convB:cm:w|units=km,cm,mm
masa-y-capacidad|conv:kg+cL:r conv:kg+t+cL+dL:c|units=kg,t,cL,dL
el-tiempo-y-el-reloj|clock:el clock:24 clock:five|clock
patrones-e-igualdades|bal:eq nl:seq|bar=cmp
graficos-y-tablas|data:bar:2 data:pic data:bar|
probabilidad|nl:likely:3 nl:likely:w|chance
[5-grado]
numeros-grandes|shift:mul+div:w nl:round:10000 disc:5|slide
numeros-enteros|nl:temp nl:neg|line=neg
potencias|arr:sq|array=mul
multiplos-divisores-y-primos|arr:fac nl:hop nl:lcm|array=mul
fracciones|nl:mixed nl:frac shade:eq|frac=one,cmp
operaciones-con-fracciones|shade:add shade:sub shade:mulw nl:ofn|frac=add
numeros-decimales|nl:dec:2 disc:dec nl:roundd:1|disc=dec
operaciones-con-decimales|shift:mul+div disc:dec:ren|slide
porcentajes|ratio:pct pct:f pct:p|pct=grid,of
proporcionalidad|ratio:rec ratio:rate bar:times|ratio=line
expresiones-y-ecuaciones|bal:eq bal:one|bal
medidas-de-longitud-masa-y-capacidad|shift:convS+convB:cl:w shift:convS+convB:t:w conv:kg+t+cL+dL:c|units=km,kg,t,cL,dL
estadistica|data:bar data:mean|data=mean
probabilidad|shade:prob nl:likely:w|chance
medida-del-tiempo|clock:24 conv:h clock:el|clock=dur
[6-grado]
numeros-grandes|disc:5 shift:mul+div|slide
numeros-enteros|nl:neg nl:opp nl:temp|line=neg
potencias-y-raiz-cuadrada|nl:root arr:sq|array=mul
multiplos-divisores-mcm-y-mcd|nl:lcm arr:fac|line=hop
fracciones|nl:mixed nl:frac shade:eq|frac=cmp
operaciones-con-fracciones|shade:addu shade:subu fxf shade:divu|frac=add,mul
numeros-decimales|nl:roundd:01 nl:fdp disc:dec3|disc=dec
operaciones-con-decimales|shift:mul+div nl:roundd:1|slide
porcentajes|pct:p+d+f ratio:whole ratio:pct|pct
proporcionalidad|ratio:rec ratio:scale ratio:rate|ratio=line
expresiones-y-ecuaciones|bal:one bal:two|bal
medidas-de-longitud-masa-y-capacidad|shift:convS+convB:cl shift:convS+convB:t conv:kg+t+cL|units=t,kg,cL,L
estadistica|data:median data:pie data:mean|data=mean
probabilidad|shade:prob nl:likely shade:prob:pct|chance
[1-ano]
divisibilidad|arr:fac nl:lcm|array=mul
numeros-enteros|nl:opp nl:mulneg nl:abs nl:add:neg|line=neg
potencias-y-raices|arr:sq nl:root|array=mul
fracciones|shade:subu fxf shade:divu nl:nfrac shade:addu|frac=add,mul
numeros-decimales|nl:roundd:01 shift:mul+div nl:fdp|slide
proporcionalidad-y-porcentajes|ratio:pct ratio:whole ratio:rec|pct=of,chg
lenguaje-algebraico|nl:nth tiles:exp|tiles=exp
ecuaciones-de-primer-grado|bal:two bal:both|bal
estadistica|data:mean data:median data:pie|data=mean
probabilidad|shade:prob:pct shade:prob|chance
[2-ano]
fracciones-y-decimales|shade:addu fxf nl:fdp|frac=add,mul
potencias-y-notacion-cientifica|shift:sci|slide
proporcionalidad-directa-e-inversa|ratio:rate rate:prop+dt+water|graph=line
porcentajes|ratio:pct ratio:whole pct:p+d+f|pct=chg
polinomios-e-identidades-notables|tiles:exp tiles:sq|tiles=exp
ecuaciones-de-primer-y-segundo-grado|bal:both tiles:fac|bal
sistemas-de-ecuaciones|sys sys:show|graph=sys
estadistica|data:median data:mean data:pie|data=mean
probabilidad|nl:likely shade:prob|chance
[3-ano]
numeros-racionales-e-irracionales|nl:fdp nl:err nl:irr|
potencias-y-radicales|shift:sci nl:root|slide
sucesiones-y-progresiones|nl:seq nl:seq:geo nl:nth|line=hop
polinomios-y-ruffini|tiles:exp tiles:sq|tiles=exp
ecuaciones-de-segundo-grado|tiles:sq tiles:fac|tiles=sq
sistemas-de-ecuaciones|sys|graph=sys
funciones-y-sus-propiedades|line:si rate:dt+vt+water|graph=line
funciones-lineales-y-cuadraticas|line:si line:par shiftg:sq|graph=line,par
estadistica|data:q1 data:mean data:median|data=dots
probabilidad|venn shade:prob|chance
[4-ano]
numeros-reales-e-intervalos|ineq nl:irr nl:abs|
radicales-y-logaritmos|nl:root nl:log|
polinomios-y-fracciones-algebraicas|tiles:fac tiles:sq|tiles=exp
ecuaciones-y-sistemas|tiles:fac sys|graph=sys
inecuaciones|ineq:solve ineq|bal
trigonometria|uc:deg uc:val|uc
geometria-analitica|vec:tip line:par vec:add|vec
funciones-elementales|expo shiftg:sq shiftg:rec+exp|graph=shift,exp
porcentajes-e-interes-compuesto|expo ratio:pct|pct=chg
estadistica-bidimensional|data:fit|data=fit
probabilidad|venn shade:prob|chance
[5-ano]
numeros-reales-y-logaritmos|nl:log ineq nl:irr|
numeros-complejos|vec:cpx|vec
ecuaciones-e-inecuaciones|ineq:solve tiles:fac|bal
trigonometria|uc:val sine uc:rad|uc
vectores-en-el-plano|vec:add+sub+scal vec:tip|vec
geometria-analitica|line:si line:par|graph=line
lugares-geometricos-y-conicas|circ shiftg:sq|graph=circ
funciones|expo shiftg:sq+rec+exp|graph=shift
limites-y-continuidad|shiftg:rec|graph=shift
derivadas|tan|calc=tan
aplicaciones-de-las-derivadas|tan shiftg:cub|calc=tan
estadistica-bidimensional|data:fit|data=fit
[6-ano]
limites-y-continuidad|shiftg:rec+exp|graph=shift
derivadas|tan|calc=tan
aplicaciones-de-las-derivadas|tan|calc=tan
integrales-definidas-y-areas|integ|calc=area
probabilidad|venn|chance
distribucion-binomial|shade:prob|chance
distribucion-normal|data:norm|data=norm
"""
UNITS["vn"] = """
[lop-1]
cac-so-tu-0-den-10|frame:show:10 nl:int:10 pat:2|ten=fr10
nhieu-hon-it-hon-bang-nhau|frame:show:10 nl:cmp:10 data:tally|ten=fr10
so-sanh-so|nl:cmp:10 nl:more:1 frame:show:10|ten=fr10
may-va-may|bond:10 frame:make10|bond
phep-cong-trong-pham-vi-10|frame:add:10 bond:10 frame:make10|ten=fr10
phep-tru-trong-pham-vi-10|frame:sub:10 bond:10 frame:sub:5|ten=fr10
luyen-tap-cong-tru-trong-pham-vi-10|frame:add:10 frame:sub:10 bond:10|ten=fr10
cac-so-co-hai-chu-so|ten:2 nl:int:100 nl:more:10|ten=b10
so-sanh-so-co-hai-chu-so|nl:cmp:100 nl:near:100 ten:2|ten=b10
phep-cong-phep-tru-khong-nho-trong-pham-vi-100|ten:2 nl:more:10 nl:more:1|line=add100
xem-gio-dung-va-cac-ngay-trong-tuan|clock:h:w|clock=read
[lop-2]
so-hang-tong-so-bi-tru-so-tru-hieu|bond:20 nl:add:20|bond
bai-toan-ve-nhieu-hon-it-hon|bar:more:20 bar:fewer:20 bar:more:100|bar=cmp
phep-cong-qua-10-trong-pham-vi-20|frame:over:20 frame:make10 nl:add:20:p|ten=fr10
phep-tru-qua-10-trong-pham-vi-20|frame:back:20 frame:sub:20 bond:20|ten=fr10
phep-cong-co-nho-trong-pham-vi-100|nl:add:100:p ten:ex bar:more:100|line=add100
phep-tru-co-nho-trong-pham-vi-100|nl:add:100:m bar:fewer:100 bond:100|line=add100
ngay-gio-gio-phut-ngay-thang|clock:q:w clock:half:w clock:h:w|clock=read
phep-nhan-bang-nhan-2-bang-nhan-5|arr:mul:lo arr:add nl:hop:lo|array=mul
phep-chia-bang-chia-2-bang-chia-5|arr:div:lo frame:half:20 nl:hop:lo|array=mul
cac-so-trong-pham-vi-1000|ten:3 disc:3 nl:near:1000|ten=b10
phep-cong-phep-tru-trong-pham-vi-1000|nl:add:1000 disc:3 bar:more:1000|disc=three
bieu-do-tranh-va-kha-nang-xay-ra|data:pic data:tally nl:likely:3|
tien-viet-nam|money:small|
[lop-3]
tim-thanh-phan-trong-phep-cong-phep-tru|bar:rest:100 bal:eq bond:100|bar=cmp
bang-nhan-3-4-bang-chia-3-4|arr:mul arr:add arr:div:lo|array=mul
bang-nhan-6-7-8-9-bang-chia-6-7-8-9|arr:mul arr:div nl:hop|array=mul
tim-thanh-phan-trong-phep-nhan-phep-chia|arr:div arr:mul bar:times|array=mul
mot-phan-may|shade:part:lo nl:frac:lo|frac=one
nhan-so-co-hai-chu-so-voi-so-co-mot-chu-so|arr:mul bar:times nl:hop|array=big
gap-len-giam-di-mot-so-lan|bar:times arr:mul nl:hop|bar=unit
phep-chia-het-phep-chia-co-du|arr:div arr:div:lo nl:hop|array=mul
bai-toan-giai-bang-hai-buoc-tinh|bar:more:100 bar:fewer:100 bar:times|bar=cmp,unit
mi-li-met-gam-mi-li-lit-nhiet-do|conv:mm+kg+L:w conv:cm+mm+kg+L:e|units=mm,kg,L
nhan-chia-so-co-ba-chu-so-voi-so-co-mot-chu-so|bar:times disc:3:ren arr:div|disc=three
bieu-thuc-so|bal:eq arr:mul bar:rest:100|
so-sanh-so-lon-gap-may-lan-so-be|bar:times arr:div|bar=unit
cac-so-den-10-000|disc:4 nl:near:10000 nl:round:100|disc=four
cong-tru-nhan-chia-trong-pham-vi-10-000|disc:4:ren bar:rest:1000 disc:4|disc=four
cac-so-den-100-000|disc:5 nl:round:1000|disc=four
cong-tru-trong-pham-vi-100-000|disc:5:ren disc:5 bar:rest:1000|disc=four
xem-dong-ho-thang-nam|clock:one clock:five:w clock:el|clock
tien-viet-nam-den-100-000-dong|money:mid money:big money:change|
nhan-chia-trong-pham-vi-100-000|disc:5:ren bar:times disc:5|disc=four
bang-so-lieu-kha-nang-xay-ra|data:tally data:pic nl:likely:3|
[lop-4]
so-co-nhieu-chu-so-hang-va-lop|disc:5 shift:mul:w nl:near:10000|slide
so-sanh-va-lam-tron-so-co-nhieu-chu-so|nl:round:10000 nl:round:1000 nl:near:10000|line=round
yen-ta-tan|conv:t:w conv:kg+t:e|units=t,kg
giay-the-ki|conv:h:c clock:el|clock=dur
tinh-chat-phep-cong-phep-nhan-tinh-thuan-tien|arr:mul bal:eq bond:100|array=mul,big
tim-hai-so-khi-biet-tong-va-hieu|bar:fewer:100 bar:more:100 bar:rest:100|bar=cmp
nhan-voi-so-co-mot-chu-so-va-nhan-voi-10-100-1000|shift:mul:w bar:times disc:4:ren|slide
nhan-voi-so-co-hai-chu-so|arr:mul shift:mul:w bar:times|array=big
chia-cho-so-co-mot-chu-so-va-hai-chu-so|arr:div shift:div:w bar:times|array=big
so-trung-binh-cong|data:mean bar:rest:100|data=mean
day-so-lieu-bieu-do-cot|data:bar:2 data:bar:1 data:tally|
phan-so-tinh-chat-co-ban-rut-gon|shade:part shade:eq nl:frac|frac=one,cmp
quy-dong-mau-so-so-sanh-phan-so|shade:eq nl:frac shade:part|frac=cmp
phep-cong-phep-tru-phan-so|shade:add shade:addu shade:subu|frac=add
phep-nhan-phep-chia-phan-so|fxf shade:mulw shade:divu nl:ofn|frac=mul
[lop-5]
phan-so-thap-phan-hon-so|nl:mixed pct:f nl:frac|frac=one
so-thap-phan|nl:dec disc:dec pct:d|disc=dec
so-sanh-lam-tron-so-thap-phan|nl:roundd:1 nl:dec disc:dec3|disc=dec
viet-so-do-duoi-dang-so-thap-phan-hec-ta|conv:km+cm+kg:r shift:convS+convB conv:cm:c|units=km,cm,kg
cong-tru-so-thap-phan|disc:dec:ren disc:dec nl:dec|disc=dec
nhan-so-thap-phan|shift:mul pct:d|slide
chia-so-thap-phan|shift:div shift:mul+div|slide
ti-so-ti-le-ban-do|conv:map ratio:scale bar:ratio|ratio=line
tim-hai-so-biet-tong-hieu-va-ti-so|bar:ratio bar:times|bar=unit
ti-so-phan-tram|pct:p ratio:pct ratio:whole|pct=grid,of
so-do-thoi-gian-cong-tru-nhan-chia|conv:h:c clock:el clock:24|clock=dur
van-toc-quang-duong-thoi-gian|rate:dt ratio:rate conv:h:c|graph=line
bieu-do-hinh-quat-tron-ti-so-xuat-hien|data:pie shade:prob data:tally|chance
[lop-6]
phep-tinh-voi-so-tu-nhien-luy-thua|arr:sq nl:seq:geo shift:mul:w|slide
so-nguyen-to-uoc-va-boi|arr:fac nl:hop|array=mul
uoc-chung-lon-nhat-boi-chung-nho-nhat|nl:lcm arr:fac|line=hop
so-nguyen|nl:neg nl:opp nl:temp|line=neg
phep-tinh-voi-so-nguyen|nl:add:neg nl:subn nl:mulneg|line=neg
phan-so|nl:nfrac shade:eq nl:mixed|frac=cmp
phep-tinh-voi-phan-so|shade:addu fxf shade:divu nl:ofn|frac=add,mul
so-thap-phan-ti-so-phan-tram|nl:fdp ratio:pct ratio:whole|pct=of,grid
du-lieu-va-bieu-do|data:bar:2 data:pic data:tally|
xac-suat-thuc-nghiem|shade:prob data:tally|chance
[lop-7]
so-huu-ti|nl:nfrac nl:fdp nl:opp|line=neg
phep-tinh-voi-so-huu-ti|nl:add:neg shade:addu nl:subn|frac=add
so-thuc-can-bac-hai|nl:root nl:irr nl:abs|
bieu-do-hinh-quat-va-bieu-do-doan-thang|data:pie data:bar:2|pct=of
ti-le-thuc-day-ti-so-bang-nhau|ratio:rec bar:ratio ratio:scale|ratio
dai-luong-ti-le-thuan-ti-le-nghich|rate:prop ratio:rate rate:water|graph=line
bieu-thuc-dai-so-da-thuc-mot-bien|nl:nth tiles:exp|tiles=exp
phep-tinh-voi-da-thuc-mot-bien|tiles:exp tiles:fac|tiles=exp
bien-co-va-xac-suat-cua-bien-co|nl:likely:w nl:likely shade:prob|chance
[lop-8]
don-thuc-va-da-thuc-nhieu-bien|nl:nth nl:seq|
hang-dang-thuc-dang-nho|tiles:sq tiles:exp|tiles=sq
phan-tich-da-thuc-thanh-nhan-tu|tiles:fac tiles:sq|tiles=exp
du-lieu-va-bieu-do|data:pie data:bar:2 data:pic|pct=of
phuong-trinh-bac-nhat-mot-an|bal:both bal:two bal:one|bal
xac-suat-cua-bien-co|shade:prob nl:likely shade:prob:pct|chance
[lop-9]
he-hai-phuong-trinh-bac-nhat-hai-an|sys sys:show line:si|graph=sys
bat-phuong-trinh-bac-nhat-mot-an|ineq:solve ineq|
can-bac-hai-va-can-bac-ba|nl:root arr:sq|
phuong-trinh-bac-hai-dinh-li-viete|tiles:fac tiles:sq|tiles
tan-so-va-tan-so-tuong-doi|data:tally data:pie pct:f|pct=of
xac-suat-cua-bien-co-trong-mot-so-mo-hinh|shade:prob|chance
[lop-10]
tap-hop-va-cac-phep-toan-tren-tap-hop|venn ineq|venn
bat-phuong-trinh-bac-nhat-hai-an|line:si q1:pt|graph=line
vecto-tong-hieu-tich-voi-mot-so|vec:add+sub+scal|vec
tich-vo-huong-cua-hai-vecto|vec:tip vec:add|vec
cac-so-dac-trung-cua-mau-so-lieu|data:median data:q1 data:q3 data:mean|data=dots,mean
ham-so-bac-hai-va-do-thi|shiftg:sq|graph=par
dau-tam-thuc-bac-hai-bat-phuong-trinh-bac-hai|tiles:fac shiftg:sq|graph=par
toa-do-va-phuong-trinh-duong-thang|vec:tip line:si line:par|graph=line
duong-tron-va-ba-duong-conic|circ circ:o|graph=circ
[lop-11]
goc-luong-giac-va-gia-tri-luong-giac|uc:rad uc:deg uc:val|uc
ham-so-luong-giac-va-phuong-trinh-luong-giac|sine uc:val|graph=sine
day-so-cap-so-cong|nl:nth nl:seq|line=hop
cap-so-nhan|nl:seq:geo expo|graph=exp
ham-so-lien-tuc|shiftg:abs+sq+cub|graph=shift
luy-thua-va-logarit|nl:log shift:sci|
ham-so-mu-ham-so-logarit-phuong-trinh-mu|expo nl:log shiftg:exp|graph=exp
quy-tac-cong-va-quy-tac-nhan-xac-suat|venn shade:prob|chance
dao-ham|tan|calc=tan
[lop-12]
tinh-don-dieu-va-cuc-tri-cua-ham-so|shiftg:cub tan|calc=tan
gia-tri-lon-nhat-gia-tri-nho-nhat-cua-ham-so|tan shiftg:sq|calc=tan
duong-tiem-can-cua-do-thi-ham-so|shiftg:rec|graph=shift
khao-sat-su-bien-thien-va-ve-do-thi-ham-so|shiftg:cub+rec|graph=shift
khoang-bien-thien-khoang-tu-phan-vi-do-lech-chuan|data:q1 data:q3 data:median|data=dots
tich-phan|integ|calc=area
ung-dung-hinh-hoc-cua-tich-phan|integ|calc=area
xac-suat-co-dieu-kien|venn shade:prob|chance
"""
UNITS["id"] = """
[tk]
membilang-sampai-10|frame:show:10 data:tally|ten=fr10
bilangan-sampai-20|frame:show:20 ten:teen|ten=fr10
membandingkan-banyak-benda|nl:cmp:10 frame:show:10|ten=fr10
urutan-bilangan|nl:more:1 nl:int:10|line=add20
menambah-benda|frame:add:10 frame:make10|ten=fr10
mengurangi-benda|frame:sub:10 frame:sub:5|ten=fr10
membagi-sama-banyak|frame:half:20 frame:dbl:20|bond
pola|pat:2 pat:3|line=hop
mengelompokkan-dan-data|data:tally|
[kelas-1]
bilangan-sampai-10|frame:show:10 nl:more:1 bond:10|ten=fr10
penjumlahan-sampai-10|frame:add:10 bond:10 frame:make10|bond
pengurangan-sampai-10|frame:sub:10 bond:10|bond
bilangan-11-sampai-20|frame:show:20 ten:teen ten:ex|ten=b10
membandingkan-dan-mengurutkan-bilangan|nl:cmp:10 nl:near:100 nl:more:1|ten=fr10
penjumlahan-dan-pengurangan-sampai-20|frame:over:20 frame:back:20 nl:add:20|ten=fr10
soal-cerita|nl:add:20 bond:20 frame:add:20|line=add20
pola-gambar-dan-bilangan|pat:2 pat:3|line=hop
turus-dan-piktogram|data:tally data:bar:1|
[kelas-2]
bilangan-sampai-100|ten:2 nl:more:1 nl:int:100|ten=b10
puluhan-dan-satuan|ten:2 ten:ex disc:2|ten=b10
membandingkan-dan-mengurutkan-bilangan|nl:cmp:100 nl:near:100 ten:2|ten=b10
lompat-hitung-dan-bilangan-genap-ganjil|nl:hop:lo nl:hop:10 frame:half:20|line=hop
penjumlahan-dan-pengurangan-sampai-20|frame:over:20 frame:back:20 nl:add:20|ten=fr10
kesamaan-dan-tanda-sama-dengan|bal:eq bond:20|line=add20
soal-cerita|nl:add:20 bond:20|line=add20
setengah-dan-seperempat|shade:part:lo frame:half:20|frac=one
pola|pat:3 pat:4 nl:hop:lo|line=hop
turus-dan-piktogram|data:tally data:pic data:bar:1|
[kelas-3]
membandingkan-dan-mengurutkan-bilangan|nl:cmp:1000 nl:near:1000 disc:3|disc=three
penjumlahan|nl:add:1000 disc:3:ren bar:more:1000|disc=three
pengurangan|nl:add:1000 bar:fewer:1000 bar:rest:1000|line=add100
perkalian|arr:mul arr:add nl:hop|array=mul
pembagian|arr:div nl:hop arr:div:lo|array=mul
pecahan|shade:part nl:frac shade:part:mid|frac=one,cmp
uang|money:small money:mid money:change|
pola-bilangan-dan-gambar|nl:seq nl:hop pat:4|line=hop
kalimat-matematika|bal:eq bar:rest:100 bond|bond
pengukuran-panjang-dan-berat|conv:cm:c conv:cm:w conv:kg:r|units=cm,kg
piktogram-dan-diagram-batang|data:pic data:bar:1 data:bar:2|
[kelas-4]
bilangan-cacah-sampai-10000|disc:4 nl:int:10000|disc=four
membandingkan-dan-mengurutkan-bilangan|disc:4 nl:near:10000|disc=four
menyusun-dan-menguraikan-bilangan|disc:4 disc:3:ren|disc=four
penjumlahan-dan-pengurangan|disc:3:ren nl:add:1000 bar:rest:1000|disc=three
perkalian-dan-pembagian|arr:mul arr:div bar:times|array=mul
faktor-dan-kelipatan|arr:fac nl:hop nl:lcm|array=mul
soal-cerita|money:big money:change bar:times|bar=unit
pecahan|shade:part nl:frac shade:add|frac=cmp
pecahan-senilai|shade:eq nl:frac|frac=cmp
desimal-dan-persen|pct:p+d+f nl:dec disc:dec|pct=grid
kalimat-matematika|bal:eq bar:rest:100 bar:more:100|bar=cmp
pola-gambar-dan-pola-bilangan|nl:seq pat:4 nl:hop|line=hop
pengukuran-panjang-dan-berat|conv:kg:c conv:cm:c conv:kg:r|units=cm,kg
piktogram-dan-diagram-batang|data:bar:1 data:pic data:bar:2|
[kelas-5]
bilangan-cacah-sampai-1000000|disc:5 shift:mul:w nl:round:10000|slide
penjumlahan-dan-pengurangan|disc:4:ren bar:rest:1000 nl:round:1000|disc=four
perkalian|shift:mul:w arr:mul bar:times|array=big
pembagian|arr:div shift:mul+div:w bar:times|slide
kpk-dan-fpb|nl:lcm arr:fac|line=hop
pecahan-campuran|nl:mixed shade:eq shade:mulw|frac=cmp
penjumlahan-dan-pengurangan-pecahan|shade:addu shade:subu shade:add|frac=add
perkalian-dan-pembagian-pecahan|shade:mulw shade:share nl:ofn|frac=mul
desimal|nl:dec nl:fdp disc:dec|disc=dec
soal-cerita-uang|money:big money:change ratio:rate|
kalimat-matematika|bal:eq bal:one bar:times|bar=unit
pola-bilangan|nl:seq:geo nl:seq nl:hop|line=hop
rasio-dan-proporsi|ratio:rec ratio:rate ratio:scale|ratio
durasi-waktu|clock:el conv:h:c clock:24|clock=dur
peta-berpetak|q1:pt q1:slide|q1
tabel-frekuensi-dan-diagram|data:tally data:bar:2 data:pic|
peluang|nl:likely:3 nl:likely:w|chance
[kelas-6]
operasi-hitung-campuran|bal:eq arr:mul bar:times|
pembulatan-dan-taksiran|nl:round:100 nl:round:1000 nl:roundd:1|line=round
kpk-dan-fpb-dalam-soal-cerita|nl:lcm arr:fac|line=hop
pecahan-desimal-dan-persen|pct:p+d+f nl:fdp nl:mixed|pct
operasi-hitung-pecahan|shade:addu shade:mulw shade:share|frac=add
operasi-hitung-desimal|disc:dec:ren shift:mul+div conv:km:r|slide
persen|ratio:pct pct:p ratio:whole|pct=of
soal-cerita-pecahan|bar:frac:part bar:frac:whole nl:ofn|bar=frac
perbandingan-dan-skala|conv:map ratio:scale bar:ratio|ratio=line
pola-bilangan-dan-pola-titik|nl:nth nl:seq arr:sq|line=hop
persamaan-sederhana|bal:one bal:eq bar:rest:100|bar=cmp
lokasi-dan-arah-mata-angin|q1:slide q1:pt|q1
waktu-jadwal-dan-kalender|clock:el clock:24 conv:h:c|clock=dur
modus-dan-penyajian-data|data:bar:2 data:tally data:pic|
peluang|nl:likely:5 shade:prob nl:likely:w|chance
[kelas-7]
bilangan-bulat|nl:neg nl:abs nl:opp nl:temp|line=neg
operasi-bilangan-bulat|nl:add:neg nl:subn nl:mulneg|line=neg
bilangan-rasional|nl:nfrac nl:fdp nl:mixed|pct=grid
operasi-bilangan-rasional|shade:addu fxf shade:divu nl:add:neg|frac=mul
rasio-dan-proporsi|ratio:rec ratio:rate bar:ratio|ratio
bentuk-aljabar|nl:nth bal:eq tiles:exp|tiles=exp
persamaan-linear-satu-variabel|bal:two bal:both bal:one|bal
pertidaksamaan-linear-satu-variabel|ineq:solve ineq|
aritmetika-sosial|ratio:pct ratio:whole pct:p|pct=of,chg
penyajian-data|data:pie data:bar:2 rate:dt|pct=of
peluang|shade:prob nl:likely|chance
[kelas-8]
bilangan-berpangkat|arr:sq nl:seq:geo|graph=exp
notasi-ilmiah|shift:sci|
relasi-dan-fungsi|line:si nl:nth rate:prop|graph=line
sistem-persamaan-linear-dua-variabel|sys sys:show bar:times|graph=sys
faktorisasi-bentuk-aljabar|tiles:fac tiles:exp tiles:sq|tiles
statistika|data:mean data:median|data=mean
peluang-empirik-dan-teoretik|shade:prob shade:prob:pct nl:likely|chance
[kelas-9]
bentuk-akar|nl:root nl:irr arr:sq|
persamaan-kuadrat|tiles:fac tiles:sq|tiles
fungsi-kuadrat|shiftg:sq|graph=par
ukuran-penyebaran-data|data:q1 data:q3 data:median|data=dots
peluang-kejadian-majemuk|shade:prob venn:lo|chance
pola-bilangan-dan-barisan|nl:nth nl:seq nl:seq:geo|line=hop
[kelas-10]
eksponen|expo shift:sci|graph=exp
logaritma|nl:log|graph=exp
barisan-dan-deret|nl:nth nl:seq nl:seq:geo|line=hop
bunga-majemuk-pertumbuhan-dan-peluruhan|expo ratio:pct|graph=exp
vektor|vec:add+sub+scal vec:tip|vec
perbandingan-trigonometri|uc:val uc:deg|uc
sistem-pertidaksamaan-linear-dua-variabel|line:si sys|graph=sys
persamaan-dan-fungsi-kuadrat|shiftg:sq tiles:sq|graph=par
peluang-kejadian-saling-lepas-dan-saling-bebas|venn shade:prob|chance
[kelas-11]
komposisi-fungsi-dan-fungsi-invers|line:si shiftg:sq|graph=shift
persamaan-lingkaran|circ circ:o|graph=circ
korelasi-dan-regresi-linear|data:fit|data=fit
peluang-bersyarat|venn shade:prob|chance
polinomial|tiles:exp shiftg:cub|tiles=exp
fungsi-trigonometri|sine uc:rad|graph=sine
bilangan-kompleks|vec:cpx|
ragam-dan-simpangan-baku|data:mean data:norm|data=norm
[kelas-12]
limit-fungsi-aljabar|shiftg:rec|graph=shift
turunan-fungsi-aljabar|tan|calc=tan
aplikasi-turunan|tan shiftg:cub|calc=tan
integral-tentu-dan-luas-daerah|integ|calc=area
"""
UNITS["kr"] = """
[kindergarten]
counting-to-10|frame:show:10 data:tally|ten=fr10
numbers-to-20|frame:show:20 ten:teen|ten=fr10
comparing-quantities|nl:cmp:10 frame:show:10|ten=fr10
putting-together-and-taking-apart|bond:10 frame:make10|bond
adding-and-taking-away|frame:add:10 frame:sub:10|ten=fr10
sharing-and-grouping|frame:half:20 frame:dbl:20|bond
patterns|pat:2 pat:3|line=hop
sorting-and-classifying|data:tally|
[grade-1]
numbers-to-9|frame:show:10 nl:more:1 nl:int:10|ten=fr10
addition-and-subtraction-within-9|bond:10 frame:add:10 frame:sub:10|bond
numbers-to-50|ten:2 ten:teen ten:ex|ten=b10
numbers-to-100|ten:2 nl:cmp:100 nl:near:100 nl:more:1|ten=b10
two-digit-addition-and-subtraction|nl:add:100 nl:more:10 ten:2|line=add100
adding-three-numbers-and-making-10|frame:make10 bond:10 frame:over:20|ten=fr10
addition-and-subtraction-within-20|frame:over:20 frame:back:20 nl:add:20|ten=fr10
telling-time-hours-and-half-hours|clock:h clock:half|clock=read
patterns|pat:3 pat:2 nl:hop:lo nl:hop:10|line=hop
[grade-2]
three-digit-numbers|ten:3 disc:3 nl:int:1000|disc=three
adding-two-digit-numbers|nl:add:100:p disc:3:ren bar:more|line=add100
subtracting-two-digit-numbers|nl:add:100:m bar:fewer nl:more:10|line=add100
adding-and-subtracting-three-numbers|frame:over:20 nl:add:100 frame:back:20|line=add100
addition-subtraction-relationship-and-missing-numbers|bond bar:rest bal:eq|bond
measuring-length-in-cm|conv:mm:w|
sorting|data:tally data:bar:1|
meaning-of-multiplication|arr:add nl:hop:lo arr:mul:lo|array=mul
four-digit-numbers|disc:4 nl:round:1000 disc:3|disc=four
multiplication-tables|arr:mul nl:hop arr:add|array=mul
length-in-meters-and-centimeters|conv:cm:c conv:cm:w|units=cm
telling-time-to-the-minute|clock:five clock:one clock:el|clock
tables-and-graphs|data:tally data:bar:1 data:bar:2|
patterns|nl:hop pat:4 pat:3 nl:seq|line=hop
[grade-3]
add-and-subtract-three-digit-numbers|nl:add:1000 disc:3:ren bar:rest:1000|disc=three
meaning-of-division|arr:div nl:hop:lo arr:div:lo|array=mul
multiply-two-digit-by-one-digit|arr:mul nl:hop:10 bar:times|array=big
length-mm-and-km|conv:km+mm:c conv:mm:r|units=km,mm
time-in-seconds|clock:el clock:one conv:h:c|clock=dur
fractions|shade:part nl:frac shade:part:mid|frac=one,cmp
decimals|nl:dec disc:dec pct:d|disc=dec
multiply-three-digit-by-one-digit|shift:mul10:w arr:mul bar:times|array=big
multiply-two-digit-by-two-digit|shift:mul:w arr:mul|array=big
division-with-remainders|arr:div nl:hop|array=mul
divide-three-digit-by-one-digit|arr:div shift:mul+div:w bar:times|array=mul
fraction-of-a-number|nl:ofn bar:frac:part bar:frac:whole|bar=frac
proper-improper-and-mixed-fractions|nl:mixed shade:mulw nl:frac|frac=one
comparing-fractions|nl:frac shade:part nl:mixed|frac=cmp
capacity-liters-and-milliliters|conv:L:c conv:L:e conv:L:r|units=L
weight-kilograms-and-grams|conv:kg:r conv:kg+t:c conv:kg:c|units=kg,t
picture-graphs|data:pic data:bar:2|
estimation|nl:round:100 nl:round:10 nl:near:1000|line=round
[grade-4]
large-numbers|disc:5 shift:mul:w nl:round:10000|disc=four
comparing-large-numbers|disc:5 nl:near:1000 nl:round:10000|disc=four
multiply-three-digit-by-two-digit|shift:mul:w arr:mul|array=big
divide-by-two-digit-numbers|shift:mul+div:w bar:times arr:div|slide
position-and-direction|q1:slide|q1
bar-graphs|data:bar data:bar:2|
number-patterns|nl:seq nl:seq:geo nl:hop pat:4|line=hop
equal-sign-and-equations|bal:eq bar:rest:100|line=add100
adding-and-subtracting-fractions|shade:add shade:sub nl:mixed|frac=add
decimals-hundredths-and-thousandths|nl:dec:2 disc:dec3 shift:mul+div|disc=dec
adding-and-subtracting-decimals|disc:dec:ren nl:dec:2|disc=dec
line-graphs|nl:temp rate:dt data:bar:2|
[grade-5]
order-of-operations|bal:eq arr:mul|
factors-and-multiples|arr:fac nl:hop|array=mul
gcf-and-lcm|nl:lcm arr:fac|line=hop
rules-and-correspondence|nl:nth nl:seq rate:prop|line=hop
simplifying-and-common-denominators|shade:eq nl:frac|frac=cmp
comparing-fractions-and-decimals|nl:fdp nl:dec:2 shade:eq|frac=cmp
adding-and-subtracting-fractions|shade:addu shade:subu nl:mixed|frac=add
range-of-numbers|ineq|
rounding-up-down-and-off|nl:round:100 nl:roundd:1 nl:round:1000|line=round
multiplying-fractions|fxf shade:mulw nl:ofn|frac=mul
multiplying-decimals|shift:mul+div disc:dec|slide
averages|data:mean|data=mean
likelihood|nl:likely:5 shade:prob nl:likely|chance
[grade-6]
dividing-fractions-by-whole-numbers|shade:share shade:part|frac=mul
dividing-decimals-by-whole-numbers|shift:mul+div disc:dec|slide
ratios-and-rates|ratio:rec ratio:rate shade:prob|ratio
percentages|pct:p+d+f ratio:pct ratio:whole|pct
strip-and-circle-graphs|data:pie ratio:pct pct:p|pct=of
dividing-fractions|shade:divu shade:mulw|frac=mul
dividing-decimals|shift:mul+div nl:dec:2|slide
ratios-and-proportions|ratio:rec ratio:scale bar:ratio|ratio=line
proportional-distribution|bar:ratio ratio:rec|bar=unit
[grade-7]
prime-factorization|arr:fac arr:sq nl:lcm|array=mul
integers-and-rational-numbers|nl:neg nl:abs nl:nfrac nl:opp|line=neg
adding-and-subtracting-integers-and-rational-numbers|nl:add:neg nl:subn nl:temp|line=neg
multiplying-and-dividing-integers-and-rational-numbers|nl:mulneg nl:add:neg|line=neg
algebraic-expressions|nl:nth bal:eq|
linear-equations|bal:two bal:both bal:one|bal
linear-equation-word-problems|bar:times bar:ratio bal:two|bar=unit
direct-and-inverse-proportion|rate:prop+dt+water ratio:rate|graph=line
representative-values|data:mean data:median|data=mean
frequency-distributions-and-histograms|data:bar:2 data:tally|
relative-frequency|pct:p+d+f shade:prob|pct=grid
[grade-8]
repeating-decimals|nl:fdp nl:roundd:01|pct=grid
exponent-laws-and-monomials|arr:sq shift:sci|
polynomial-operations|tiles:exp|tiles=exp
linear-inequalities|ineq:solve ineq|bal
systems-of-linear-equations|sys sys:show|graph=sys
systems-of-equations-word-problems|bar:times bar:ratio sys|bar=unit
linear-functions-and-equations|line:par sys line:si|graph=line,sys
counting|arr:mul|chance
probability|shade:prob nl:likely shade:prob:pct|chance
[grade-9]
square-roots|nl:root arr:sq|array=mul
irrational-and-real-numbers|nl:irr nl:root|
operations-with-radicals|nl:irr nl:root|
multiplying-polynomials|tiles:exp tiles:sq|tiles=exp
factoring|tiles:fac tiles:sq|tiles
quadratic-equations|tiles:fac tiles:sq|tiles=sq
quadratic-functions|shiftg:sq|graph=par
graphs-of-quadratic-functions|shiftg:sq|graph=par,shift
variance-and-standard-deviation|data:mean|data=mean
box-plots|data:q1 data:q3 data:median|data=dots
scatter-plots-and-correlation|data:fit|data=fit
[common-math-1]
polynomial-operations|tiles:exp|tiles=exp
factoring|tiles:fac tiles:sq|tiles
complex-numbers|vec:cpx|
discriminant|shiftg:sq|graph=par
roots-and-coefficients|tiles:fac|tiles=exp
quadratic-equations-and-functions|shiftg:sq|graph=par
maximum-and-minimum-of-quadratic-functions|shiftg:sq|graph=par
linear-inequalities-and-absolute-values|ineq:solve nl:abs ineq|
quadratic-inequalities|ineq shiftg:sq|graph=par
[common-math-2]
equations-of-lines|line:par line:si|graph=line,sys
equations-of-circles|circ circ:o|graph=circ
sets|venn:lo|
set-operations|venn|
propositions-and-conditions|ineq venn:lo|
functions|line:si shiftg:sq|graph=shift
rational-functions|shiftg:rec|graph=shift
irrational-functions|shiftg:root|graph=shift
[algebra]
radicals-and-roots|nl:root nl:irr|
exponents|shift:sci expo|graph=exp
logarithms|nl:log|
common-logarithms|nl:log shift:sci|
exponential-and-logarithmic-functions|expo shiftg:exp nl:log|graph=exp
exponential-and-logarithmic-equations|nl:log expo|graph=exp
radians-and-general-angles|uc:rad uc:deg|uc
trigonometric-functions|uc:val uc:rad|uc
graphs-of-trigonometric-functions|sine|graph=sine
arithmetic-sequences|nl:nth nl:seq|line=hop
geometric-sequences|nl:seq:geo|graph=exp
recursive-sequences-and-induction|nl:seq nl:seq:geo|
[calculus-1]
limits-of-functions|shiftg:rec|graph=shift
derivatives|tan|calc=tan
rules-of-differentiation|tan|calc=tan
tangent-lines-and-mean-value-theorem|tan|calc=tan
increasing-decreasing-and-extrema|shiftg:cub tan|calc=tan
graphs-and-maximum-minimum|shiftg:cub tan|graph=shift
definite-integrals|integ|calc=area
area-between-curves|integ|calc=area
velocity-and-distance|rate:vt+dt integ|calc=area
[probability-and-statistics]
probability-and-addition-rule|venn shade:prob|chance
conditional-probability|venn shade:prob|chance
independence-and-multiplication-rule|shade:prob venn|chance
discrete-random-variables|shade:prob data:mean|chance
normal-distribution|data:norm|data=norm
sampling-and-estimation|data:norm data:mean|data=norm
[calculus-2]
limits-of-sequences|nl:seq:geo nl:nth|graph=exp
derivatives-of-exponential-and-logarithmic-functions|expo nl:log|graph=exp
derivatives-of-trigonometric-functions|uc:val sine|uc
applications-of-derivatives|tan shiftg:cub|calc=tan
applications-of-integrals|integ|calc=area
[geometry]
parabolas|shiftg:sq|graph=par
vector-operations|vec:add+sub+scal|vec
dot-product|vec:tip vec:add+sub|vec
vector-equations-of-lines-and-circles|circ vec:tip|graph=circ
"""
UNITS["tr"] = """
[okul-oncesi]
ritmik-sayma|nl:hop:lo frame:show:10 nl:int:10|line=hop
nesne-sayma|frame:show:10 nl:int:10 nl:cmp:10|ten=fr10
bir-bakista-sayma|frame:show:10 frame:make10 nl:cmp:10|ten=fr10
butun-ve-parca|bond:10 frame:make10 frame:show:10|bond
oruntuler|pat:2 pat:3 nl:hop:lo|line=hop
karsilastirma-ve-siralama|nl:cmp:10 nl:near:10 frame:show:10|ten=fr10
artma-ve-azalma|frame:add:10 frame:sub:10 bond:10|bond
paylastirma|arr:div:lo frame:half:20 arr:add|array=mul
veri-toplama-ve-grafik|data:tally nl:cmp:10 frame:show:10|
[1-sinif]
20ye-kadar-sayilar|ten:teen frame:show:20 nl:int:20|ten=b10
sayilari-karsilastirma|nl:cmp:20 nl:near:20 frame:show:20|ten=b10
ritmik-sayma|nl:hop:lo nl:hop:10 nl:more:10|line=hop
oruntuler|pat:2 pat:3 nl:hop:lo|line=hop
nesne-sayisini-tahmin-etme|nl:near:20 frame:show:20 nl:cmp:20|ten=fr10
paralarimiz|money:small|
toplama-islemi|frame:add:10 nl:add:20:p bond:10|ten=fr10
cikarma-islemi|frame:sub:10 nl:add:20:m bond:20|line=add20
toplama-ve-cikarma-problemleri|bond:20 frame:sub:10 frame:add:10|bond
esitlik-ve-islemler-arasi-iliski|bal:eq bond:20|bond
veri-toplama-ve-nesne-grafigi|data:tally data:pic nl:cmp:20|
[2-sinif]
100e-kadar-sayilar|ten:2 nl:cmp:100 nl:near:100|ten=b10
iki-basamakli-sayilar|ten:2 ten:ex disc:2|ten=b10
sayilari-karsilastirma-ve-siralama|nl:cmp:100 nl:near:100 ten:2|ten=b10
ritmik-sayma|nl:hop:lo nl:hop nl:more:10|line=hop
oruntuler|pat:3 pat:2 nl:hop|line=hop
nesne-sayisini-tahmin-etme|nl:near:100 nl:round:10 nl:cmp:100|line=round
butun-yarim-ve-ceyrek|shade:part:lo frame:half:20 shade:share|frac=one
paralarimiz|money:small money:mid|
zaman-olcme|clock:h clock:half clock:five|clock
uzunluk-ve-kutle-olcme|conv:cm:e conv:kg:w nl:cmp:100|units=cm,kg
toplama-islemi|nl:add:100:p ten:ex disc:3|line=add100
cikarma-islemi|nl:add:100:m frame:back:20 bar:fewer:100|line=add100
toplama-ve-cikarma-problemleri|bar:more:100 bar:fewer:100 bar:rest:100|bar=cmp
carpma-islemi|arr:add arr:mul:lo nl:hop:lo|array=mul
bolme-islemi|arr:div:lo shade:share nl:hop:lo|array=mul
esitlik|bal:eq bond:20|bond
sivi-olcme|conv:L:w nl:cmp:20|
veri-toplama-ve-grafikler|data:pic data:tally data:bar:1|
[3-sinif]
1000e-kadar-sayilar|ten:3 disc:3 nl:near:1000|ten=b10
sayilari-siralama-ve-yuvarlama|nl:round:10 nl:round:100 nl:cmp:1000|line=round
ritmik-sayma|nl:hop nl:more:100 nl:seq|line=hop
tek-ve-cift-sayilar|arr:fac nl:hop:lo frame:dbl|array=mul
oruntuler|nl:hop pat:3 nl:seq|line=hop
kesirler|shade:part nl:frac:lo shade:part:lo|frac=one
saat-okuma|clock:five clock:24 clock:half|clock=read
zaman-olcu-birimleri|clock:el conv:h:c clock:el|clock=dur
uzunluk-ve-kutle-olcme|conv:cm:w conv:km+cm+mm:e conv:kg+t:e|units=cm,mm,km,kg,t
paralarimiz|money:mid money:change money:small|
toplama-islemi|disc:3:ren nl:add:1000 bar:rest:1000|disc=three
cikarma-islemi|bar:fewer:1000 nl:add:1000 disc:3|disc=three
carpma-islemi|arr:mul bar:times nl:hop|array
bolme-islemi|arr:div nl:hop:lo bar:times|array=mul
dort-islem-problemleri|bar:times bar:rest:1000 bar:more:1000|bar
esitlik|bal:eq arr:add|
sivi-olcme|conv:L:w conv:L:c|units=L
veri-toplama-ve-nokta-grafigi|data:tally data:pic data:bar:1|
[4-sinif]
alti-basamakli-sayilar|disc:5 nl:near:10000 disc:4|disc=four
basamak-ve-boluk|disc:5 disc:5:ren shift:mul:w|disc=four
siralama-ve-yuvarlama|nl:round:10 nl:round:100 nl:near:10000|line=round
ritmik-sayma|nl:more:1000 nl:seq nl:hop|line=hop
oruntuler|nl:seq nl:hop nl:seq:geo|line=hop
kesir-cesitleri|nl:mixed shade:part nl:frac|frac=one
denk-kesirler|shade:eq nl:frac|frac=cmp
kesirleri-karsilastirma|nl:frac shade:eq shade:part|frac=cmp
bir-coklugun-kesri|nl:ofn bar:frac:whole bar:frac:part|bar=frac
kesirlerle-toplama-ve-cikarma|shade:add shade:mulw nl:mixed|frac=add
uzunluk-ve-kutle-donusumleri|conv:km+cm+mm:c conv:kg+t:c shift:convS+convB|units=km,cm,mm,kg,t
zihinden-toplama-ve-cikarma|nl:add:1000 nl:more:100 bar:rest:1000|line=add100
dort-basamakli-toplama-ve-cikarma|disc:4:ren bar:rest:1000 bar:fewer:1000|disc=four
carpma-ve-bolmede-tahmin|nl:round:10 nl:round:100 shift:mul:w|line=round
zihinden-carpma-ve-bolme|shift:mul:w shift:div:w arr:mul|slide
carpma-ve-bolme|arr:mul arr:div bar:times|array=big
dort-islem-problemleri|bar:times bar:rest:1000 bar:frac:whole|bar
esitlik-ve-esit-degildir|bal:eq arr:mul|
imkansiz-olabilir-kesin|nl:likely:3 shade:prob nl:likely:w|chance
veri-toplama-ve-grafikler|data:bar:2 data:pic data:tally|
[5-sinif]
buyuk-sayilar|disc:5 shift:mul:w nl:round:1000|slide
dogal-sayilarla-problemler|bar:times bar:rest:1000 bar:more:1000|bar
kesirler|shade:eq nl:mixed nl:frac|frac=one,cmp
ondalik-gosterim|disc:dec nl:dec disc:dec3|disc=dec
yuzdeler|pct:p ratio:pct pct:f|pct=grid,of
farkli-gosterimleri-karsilastirma|pct:f pct:d nl:fdp|pct=grid
veri-ve-grafikler|data:bar:2 data:pie data:bar:1|
esitlik-ve-islem-ozellikleri|bal:eq bal:one arr:mul|array=mul
islem-onceligi|arr:sq bal:eq bar:times|array=mul
oruntuler|nl:seq nl:nth nl:seq:geo|line=hop
olasilik|shade:prob nl:likely:w nl:likely|chance
[6-sinif]
carpanlar-ve-katlar|arr:fac nl:hop nl:lcm|array=mul
bolunebilme-kurallari|nl:hop arr:fac arr:div|line=hop
asal-sayilar-ve-asal-carpanlar|arr:fac nl:hop arr:sq|array=mul
ortak-bolenler-ve-ortak-katlar|nl:lcm arr:fac nl:hop|line=hop
ondalik-gosterimde-basamak-degeri|disc:dec3 nl:roundd:1 nl:roundd:01|disc=dec
kesir-ve-bolme-iliskisi|shade:share nl:mixed nl:fdp|frac=one
kesirlerle-islemler|fxf shade:addu shade:divu|frac=mul,add
ondalik-gosterimlerle-islemler|shift:mul+div nl:dec disc:dec:ren|slide
yuzde-problemleri|ratio:pct ratio:whole pct:p|pct=of,chg
uzunluk-olcme|conv:km+cm+mm:c shift:convS+convB conv:km+cm+kg:r|units=km,cm,mm
cebirsel-ifadeler|bal:one nl:nth bar:times|bar=unit
oruntuler-ve-cebirsel-ifadeler|nl:nth nl:seq|line=hop
veri-analizi|data:mean data:median data:bar:2|data=mean
deneysel-olasilik|shade:prob nl:likely shade:prob:pct|chance
[7-sinif]
tam-sayilar-ve-rasyonel-sayilar|nl:neg nl:nfrac nl:abs|line=neg
rasyonel-sayilarin-ondalik-gosterimi|nl:fdp pct:d nl:nfrac|pct=grid
rasyonel-sayilari-karsilastirma-ve-siralama|nl:nfrac nl:opp nl:frac|line=neg
rasyonel-sayilarla-toplama-ve-cikarma|nl:add:neg nl:subn shade:addu|line=neg
rasyonel-sayilarla-carpma-ve-bolme|nl:mulneg fxf shade:divu|frac=mul
rasyonel-sayi-problemleri|nl:temp nl:ofn nl:add:neg|bar=frac
oran|ratio:rec bar:ratio ratio:rate|ratio
oranti|ratio:rec ratio:scale ratio:whole|ratio
dogru-oranti-problemleri|ratio:rec ratio:pct rate:dt+prop|ratio
cebirsel-ifadelerle-islemler|tiles:exp nl:nth|tiles=exp
birinci-dereceden-bir-bilinmeyenli-denklemler|bal:two bal:both bal:one|bal
birinci-dereceden-bir-bilinmeyenli-esitsizlikler|ineq ineq:solve|
denklem-ve-esitsizlik-problemleri|bal:two bar:times ineq:solve|bal
veri-analizi-ve-ortalama-mutlak-sapma|data:mean data:median|data=mean
teorik-olasilik-ve-tumleyen-olay|shade:prob nl:likely shade:prob:pct|chance
ayrik-ve-ayrik-olmayan-olaylar|venn:lo shade:prob|venn
[8-sinif]
uslu-ifadeler|arr:sq nl:seq:geo shift:mul|slide
uslu-ifadelerle-islemler|nl:seq:geo arr:sq shift:sci|slide
bilimsel-gosterim|shift:sci shift:mul+div|slide
karekoklu-ifadeler|nl:root arr:sq nl:irr|
rasyonel-ve-irrasyonel-sayilar|nl:irr nl:root nl:fdp|
gercek-sayilar-ve-sayi-araliklari|ineq nl:irr nl:nfrac|
dogrusal-iliskiler-ve-fonksiyonlar|rate:prop+dt nl:nth line:si|graph=line
iki-dogrusal-fonksiyonun-durumu|line:par sys line:si|graph=sys
dogrusal-fonksiyon-problemleri-ve-algoritma|rate:dt+prop sys line:si|graph=sys,line
veri-analizi-ve-yorumlama|data:median data:q1 data:mean|data=dots,mean
olasilik-yaklasimlari|shade:prob nl:likely shade:prob:pct|chance
[9-sinif]
uslu-ifadeler|nl:seq:geo arr:sq shift:sci|slide
koklu-ifadeler|nl:root nl:irr arr:sq|
gercek-sayi-araliklari|ineq ineq:solve nl:abs|
sayi-kumeleri|venn:lo venn|venn
dogrusal-fonksiyonlar|line:si line:par rate:prop|graph=line
mutlak-deger-fonksiyonu|shiftg:abs nl:abs|graph=shift
dogrusal-denklem-ve-esitsizlik-problemleri|ineq:solve bal:both sys|bal
tek-nicel-degiskenli-veri|data:median data:q1 data:q3 data:mean|data=dots,mean
deneysel-ve-teorik-olasilik|shade:prob nl:likely shade:prob:pct|chance
[10-sinif]
asal-carpanlar-ve-bolenler|arr:fac nl:seq:geo arr:sq|array=mul
ebob-ve-ekok|nl:lcm arr:fac|line=hop
bolunebilme-ve-kalan|nl:hop arr:div|line=hop
karesel-fonksiyon|shiftg:sq|graph=par
karekok-ve-rasyonel-fonksiyonlar|shiftg:root nl:root|graph=shift
fonksiyonlarla-denklem-ve-esitsizlik-problemleri|tiles:fac shiftg:sq sys|graph=par
dogrunun-analitik-incelenmesi|line:si line:par sys|graph=line
kosullu-olasilik|venn shade:prob|venn
[11-sinif]
iki-nicel-degiskenli-veri|data:fit|data=fit
trigonometrik-fonksiyonlar|uc:val uc:rad|uc
trigonometrik-fonksiyonlarin-grafikleri|sine uc:val|graph=sine
trigonometrik-denklemler|uc:val sine|uc
ustel-fonksiyon|expo nl:seq:geo shiftg:exp|graph=exp
logaritma|nl:log nl:seq:geo|graph=exp
logaritmik-fonksiyon|nl:log expo|graph=exp
ustel-ve-logaritmik-denklemler|nl:log expo|graph=exp
fonksiyonlarda-dort-islem|line:si shiftg:sq|graph=line,par
[12-sinif]
aritmetik-diziler|nl:nth nl:seq|line=hop
geometrik-diziler|nl:seq:geo nl:log|graph=exp
diziler-ve-fonksiyonlar|nl:nth nl:seq:geo rate:prop|line=hop
polinomlar|tiles:exp nl:nth|tiles=exp
polinom-ve-rasyonel-denklemler|tiles:fac tiles:sq|graph=par
turevin-tanimi|tan|calc=tan
turev-kurallari|tan|calc=tan
turevin-geometrik-yorumu|tan line:si|calc=tan
turevin-uygulamalari|tan shiftg:sq|calc=tan
hazir-veriler-uzerinde-calisma|data:bar:2 data:pie data:mean|data=mean
"""
UNITS["th"] = """
[prathom-1]
numbers-to-10|frame:show:10 nl:int:10 nl:cmp:10|ten=fr10
addition-and-subtraction-within-10|frame:add:10 frame:sub:10 bond:10|bond
numbers-11-to-20|ten:teen frame:show:20 nl:cmp:20|ten=b10
addition-and-subtraction-within-20|frame:over:20 frame:back:20 nl:add:20|ten=fr10
pictographs|data:tally data:pic nl:cmp:20|
numbers-to-100|ten:2 nl:cmp:100 nl:more:10|ten=b10
addition-and-subtraction-within-100|nl:add:100:p ten:ex nl:add:100:m|line=add100
patterns|pat:2 pat:3 nl:hop:lo|line=hop
[prathom-2]
numbers-to-1000|ten:3 disc:3 nl:near:1000|ten=b10
addition-and-subtraction|disc:3:ren nl:add:1000 bar:rest:100|disc=three
time|clock:five clock:half clock:el|clock
measuring-length|conv:cm:e conv:cm:w nl:cmp:100|units=cm
multiplication|arr:mul arr:add nl:hop:lo|array=mul
division|arr:div:lo arr:div nl:hop:lo|array=mul
money|money:small money:mid money:change|
pictographs|data:pic data:tally nl:hop:lo|
[prathom-3]
numbers-to-100000|disc:5 disc:4 nl:near:10000|disc=four
addition-and-subtraction|disc:5:ren disc:4:ren bar:rest:1000|disc=four
pictographs-and-tables|data:pic data:tally data:bar:2|
multiplication|bar:times arr:mul disc:4:ren|array=big
division|arr:div bar:times nl:hop|array=mul
time|clock:one clock:24 clock:el|clock
money|money:mid money:big money:change|
fractions|shade:part nl:frac:lo shade:add|frac=one,add
length|conv:km+cm+mm:e conv:km+cm+mm:w conv:cm:c|units=km,cm,mm
weight|conv:kg:w conv:kg+t:e conv:kg:e|units=kg,t
volume-and-capacity|conv:L:w conv:L:e conv:L:r|units=L
[prathom-4]
numbers-greater-than-100000|disc:5 shift:mul:w nl:near:10000|slide
comparing-and-rounding|nl:round:10 nl:round:100 nl:round:1000|line=round
addition-and-subtraction|disc:5:ren bar:rest:1000 bar:more:100|disc=four
multiplication|arr:mul shift:mul:w bar:times|array=big
division|arr:div shift:div:w bar:times|array=big
bar-charts-and-tables|data:bar:2 data:bar:1 data:pic|
fractions|nl:mixed shade:eq nl:frac|frac=one,cmp
adding-and-subtracting-fractions|shade:add shade:addu shade:subu|frac=add
time|conv:h:c clock:el clock:24|clock=dur
decimals|disc:dec nl:dec disc:dec3|disc=dec
adding-and-subtracting-decimals|disc:dec:ren disc:dec nl:dec|disc=dec
[prathom-5]
fractions|shade:eq nl:mixed nl:frac|frac=cmp
adding-and-subtracting-fractions|shade:addu shade:subu shade:add|frac=add
multiplying-and-dividing-fractions|fxf shade:mulw shade:divu nl:ofn|frac=mul
decimals|nl:roundd:1 disc:dec3 pct:d|disc=dec
multiplying-decimals|shift:mul pct:d disc:dec:ren|slide
dividing-decimals|shift:div shift:mul+div nl:dec|slide
percentages|pct:p ratio:pct pct:f|pct=grid,of
length-and-weight|conv:km+cm+kg:r shift:convS+convB conv:kg:c|units=km,cm,kg
[prathom-6]
gcf-and-lcm|nl:lcm arr:fac nl:hop|line=hop
fraction-operations|fxf shade:divu shade:addu|frac=mul,add
decimal-operations|shift:mul+div nl:roundd:1 nl:dec|slide
ratios|ratio:rec ratio:scale bar:ratio|ratio
percentages-profit-and-discount|ratio:pct ratio:whole pct:p|pct=chg,of
pie-charts|data:pie pct:f ratio:pct|pct=of
patterns|nl:seq nl:nth nl:seq:geo|line=hop
[matthayom-1]
integers|nl:add:neg nl:subn nl:mulneg nl:opp|line=neg
exponents|shift:sci arr:sq nl:seq:geo|slide
decimals-and-fractions|nl:nfrac nl:fdp shade:addu|frac=add
linear-equations|bal:two bal:both bal:one|bal
ratio-proportion-and-percentage|ratio:rec ratio:whole ratio:pct|ratio
statistics|data:bar:2 data:pie data:mean data:median|data=mean
[matthayom-2]
real-numbers|nl:root nl:irr nl:fdp|
exponent-laws|shift:sci nl:seq:geo nl:log|slide
polynomials|tiles:exp nl:nth|tiles=exp
factoring-quadratics|tiles:fac tiles:sq|tiles
statistics|data:median data:mean data:tally|data=dots,mean
[matthayom-3]
linear-inequalities|ineq:solve ineq|
quadratic-equations|tiles:fac tiles:sq nl:root|tiles=sq
quadratic-functions|shiftg:sq|graph=par
box-plots|data:q1 data:median data:q3|data=dots
systems-of-linear-equations|sys sys:show|graph=sys
probability|shade:prob nl:likely:w nl:likely|chance
[matthayom-4]
sets|venn|venn
real-numbers-and-absolute-value|ineq nl:abs ineq:solve|
linear-and-quadratic-functions|line:si shiftg:sq|graph=line,par
exponential-functions|expo shiftg:exp|graph=exp
[matthayom-5]
logarithms|nl:log expo|graph=exp
trigonometric-functions|uc:rad uc:val sine|uc
vectors|vec:add+sub+scal vec:tip|vec
complex-numbers|vec:cpx|vec
sequences-and-series|nl:nth nl:seq nl:seq:geo|line=hop
[matthayom-6]
probability|venn shade:prob|chance
statistics-measures|data:mean data:median data:q1 data:q3|data=mean,dots
normal-distribution|data:norm|data=norm
derivatives|tan|calc=tan
integrals|integ|calc=area
"""
UNITS["nl"] = """
[groep-1-2]
tellen-tot-10|frame:show:10 nl:int:10 nl:cmp:10|ten=fr10
getallen-tot-20|ten:teen frame:show:20 nl:cmp:20|ten=b10
meer-minder-evenveel|nl:cmp:10 bal:eq frame:show:10|ten=fr10
splitsen-tot-10|bond:10 frame:make10 frame:add:10|bond
erbij-en-eraf|frame:add:10 frame:sub:10 nl:add:20|line=add20
eerlijk-verdelen|arr:div:lo frame:half:20 frame:dbl|array=mul
patronen|pat:2 pat:3 nl:hop:lo|line=hop
sorteren-en-tellen|data:tally frame:show:10 nl:cmp:10|
[groep-3]
getallen-tot-100|ten:2 nl:near:100 nl:more:10|ten=b10
optellen-en-aftrekken-tot-100|frame:over:20 frame:back:20 nl:add:100|line=add20,add100
geld|money:small money:e|
klokkijken|clock:h clock:half clock:five|clock=read
meten|conv:cm:e conv:kg:w conv:L:w|units=cm,kg,L
[groep-4]
getallen-tot-1000|ten:3 disc:3 nl:near:1000|ten=b10
optellen-en-aftrekken-tot-1000|nl:add:1000 bar:more:100 bar:fewer:100 disc:3:ren|line=add100
tafels|arr:mul:lo arr:add nl:hop:lo|array=mul
delen|arr:div:lo arr:div shade:share|array=mul
geld|money:mid money:change money:e|
klokkijken|clock:five clock:el clock:half|clock
meten|conv:cm:w conv:kg:w conv:L:r|units=cm,mm,kg,L
tabellen-en-grafieken|data:bar:1 data:pic data:tally|
[groep-5]
getallen-tot-10000|disc:4 nl:near:10000 nl:round:100|disc=four
cijferend-optellen-en-aftrekken|disc:4:ren disc:3:ren bar:rest:1000|disc=four
tafels|arr:mul arr:add bar:times|array=mul
vermenigvuldigen|bar:times shift:mul:w arr:mul|array=big
delen|arr:div bar:times nl:hop|array=mul
breuken|shade:part nl:frac:lo shade:eq nl:ofn|frac=one,cmp
geld|money:big money:change|
tijd|clock:24 clock:el conv:h:c|clock
maten-omrekenen|conv:km+cm+mm:c conv:kg:w conv:L:r|units=km,cm,mm,kg,L
tabellen-en-grafieken|data:bar:2 data:pic data:bar:1|
schatten-en-afronden|nl:round:10 nl:round:100 nl:near:1000|line=round
[groep-6]
getallen-tot-100000|disc:5 nl:near:10000 nl:round:1000|disc=four
optellen-en-aftrekken-tot-100000|disc:5:ren bar:rest:1000 bar:fewer:1000|disc=four
vermenigvuldigen|shift:mul:w bar:times arr:mul|array=big
delen|shift:div:w arr:div bar:times|array=big
breuken|shade:eq shade:add shade:sub nl:frac|frac=cmp,add
kommagetallen|disc:dec nl:dec shift:mul+div|disc=dec
verhoudingen|ratio:rec ratio:rate ratio:scale|ratio
geld|money:change money:big|
tijd|clock:el clock:24 conv:h:c|clock=dur,read
maten-omrekenen|shift:convS+convB conv:km+cm+mm:c conv:kg+t:c|units=km,cm,mm,kg,t,L
tabellen-en-grafieken|data:mean data:bar:2 data:bar:1|data=mean
schatten-en-afronden|nl:round:1000 nl:round:100 nl:roundd:1|line=round
[groep-7]
getallen-tot-een-miljoen|disc:5 shift:mul:w nl:round:1000|slide
vermenigvuldigen|bar:times shift:mul:w arr:mul|array=big
staartdelen|arr:div bar:times shift:div:w|array=big
breuken|nl:mixed shade:addu shade:subu|frac=add
kommagetallen|disc:dec3 nl:roundd:1 shift:mul+div|disc=dec
procenten|pct:p ratio:pct pct:f|pct=grid,of
verhoudingen|ratio:rec ratio:scale bar:ratio|ratio
maten-omrekenen|shift:convS+convB conv:km+cm+kg:r conv:L:c|units=km,cm,mm,kg,L
tabellen-en-grafieken|data:mean data:pie data:bar:2|data=mean
schatten-en-afronden|nl:round:100 nl:roundd:1 nl:roundd:01|line=round
[groep-8]
grote-getallen|shift:sci shift:mul:w disc:5|slide
vermenigvuldigen|bar:times shift:mul:w nl:round:1000|array=big
breuken|fxf bar:frac:whole shade:addu nl:fdp|frac=mul,add
kommagetallen|shift:mul+div disc:dec3 nl:roundd:01|slide
procenten|ratio:pct ratio:whole pct:p|pct=chg,of
verhoudingen|bar:ratio ratio:scale ratio:whole|ratio
maten-omrekenen|shift:convS+convB conv:kg+t:c conv:km+cm+mm:c|units=km,cm,mm,kg,t,L
tabellen-en-grafieken|data:pie data:mean data:bar:2|data=mean
negatieve-getallen|nl:neg nl:temp nl:add:neg|line=neg
[klas-1]
rekenen-met-negatieve-getallen|nl:add:neg nl:subn nl:mulneg nl:temp|line=neg
rekenen-met-breuken|shade:addu fxf shade:divu nl:ofn|frac=add,mul
procenten|ratio:pct ratio:whole pct:p|pct=chg,of
verhoudingen-en-schaal|ratio:rec ratio:scale bar:ratio rate:dt|ratio
formules-en-grafieken|nl:nth rate:prop+dt nl:seq|graph=line
gemiddelde-mediaan-en-modus|data:mean data:median data:tally|data=mean,dots
[klas-2]
machten-en-wortels|arr:sq nl:root nl:seq:geo|
letterrekenen|tiles:exp nl:nth bal:one|tiles=exp
lineaire-vergelijkingen|bal:two bal:both bal:one|bal
kansen|shade:prob nl:likely shade:prob:pct|chance
procentuele-verandering|ratio:whole ratio:pct expo|pct=chg
evenredigheid|ratio:rec rate:prop+dt ratio:rate|graph=line
[klas-3]
wetenschappelijke-notatie|shift:sci shift:mul+div|slide
merkwaardige-producten|tiles:exp tiles:sq|tiles
ontbinden-in-factoren|tiles:fac arr:fac tiles:sq|tiles=exp
kwadratische-vergelijkingen|tiles:fac nl:root tiles:sq|tiles=sq
parabolen|shiftg:sq|graph=par
stelsels-van-vergelijkingen|sys line:si sys:show|graph=sys
ongelijkheden|ineq:solve ineq|
exponentiele-groei|expo nl:seq:geo|graph=exp
kwartielen-en-boxplots|data:q1 data:median data:q3|data=dots
[wiskunde-a]
formules-herleiden|nl:nth rate:prop+dt bal:two|graph=line
lineaire-en-exponentiele-verbanden|expo line:si nl:seq:geo|graph=line,exp
machtsverbanden-en-logaritmen|nl:log nl:seq:geo expo|graph=exp
veranderingen-en-afgeleide|tan rate:dt+prop|calc=tan
centrum-en-spreiding|data:mean data:median data:q1 data:q3|data=mean,dots
kansrekening|venn shade:prob nl:likely|chance
normale-verdeling|data:norm|data=norm
[wiskunde-b]
functies-en-transformaties|shiftg:sq shiftg:root shiftg:abs|graph=shift
vergelijkingen-en-ongelijkheden|tiles:fac ineq:solve tiles:sq|graph=par
exponentiele-functies-en-logaritmen|expo nl:log shiftg:exp|graph=exp
differentieren|tan|calc=tan
raaklijnen-en-extremen|tan shiftg:sq|calc=tan
integreren-en-oppervlakte|integ|calc=area
goniometrische-functies|uc:rad uc:val sine|graph=sine
goniometrische-vergelijkingen|uc:val sine|uc
vectoren-en-hoeken|vec:add+sub+scal vec:tip|vec
lijnen-en-cirkels|circ circ:o line:par|graph=circ
"""
UNITS["se"] = """
[forskoleklass]
rakna-till-20|frame:show:10 frame:show:20 nl:int:10|ten=fr10
talraden|nl:hop:lo nl:near:100 nl:cmp:20|line=hop
jamfora-antal|nl:cmp:10 bal:eq data:tally|ten=fr10
talkamrater-till-10|bond:10 frame:make10|bond
lagga-till|frame:add:10 nl:add:20|ten=fr10
ta-bort|frame:sub:10|ten=fr10
dubbelt-och-dela-lika|frame:dbl arr:div:lo frame:half:20|array=mul
monster|pat:2 pat:3 pat:3|
langd-och-vikt|conv:cm:e conv:kg:w conv:mm:w|units=cm,kg
pengar|money:small|
klockan-och-tid|clock:h|clock=read
sortera-och-rakna|data:tally frame:show:10|
[arskurs-1]
tal-till-20|ten:teen frame:show:20 nl:cmp:20|ten=b10,fr10
talraden-till-100|nl:hop:10 nl:near:100 nl:more:10|line=hop
jamfora-tal|nl:cmp:20 bal:eq nl:near:100|ten=b10
talkamrater|bond:10 frame:make10 bond:20|bond
addition-till-10|frame:add:10 bond:10 nl:add:20|ten=fr10
subtraktion-till-10|frame:sub:10 bond:10|ten=fr10
addition-och-subtraktion-till-20|frame:over:20 frame:back:20 nl:add:20|line=add20
problemlosning|bar:more:20 bar:fewer:20 frame:add:20|bar=cmp
dubbelt-och-halften|frame:dbl frame:half:20|array=mul
monster|pat:3 pat:2 pat:4|
pengar|money:small|
klockan|clock:h clock:half|clock=read
langd-och-vikt|conv:mm:w conv:kg:w conv:cm:e|units=cm,mm,kg
tabeller-och-diagram|data:tally data:bar:1|
[arskurs-2]
tal-till-100|ten:2 nl:near:100 nl:more:10|ten=b10
tiotal-och-ental|ten:2 ten:ex disc:3:ren|ten=b10
jamfora-och-ordna-tal|nl:cmp:100 nl:near:100 ten:2|ten=b10
udda-och-jamna-tal|frame:half:20 nl:hop:lo arr:div:lo|array=mul
huvudrakning|frame:over:20 nl:more:10 nl:add:100|line=add20,add100
addition-och-subtraktion-till-100|nl:add:100 ten:ex bar:fewer:100|line=add100
problemlosning|bar:more:100 bar:rest:100 bar:fewer:100|bar=cmp
multiplikation|arr:add arr:mul:lo nl:hop:lo|array=mul
delning|arr:div:lo arr:div|array=mul
halvor-och-fjardedelar|shade:part:lo shade:share|frac=one
monster|pat:4 nl:hop:lo pat:3|line=hop
pengar|money:mid money:small|
klockan|clock:half clock:q clock:five|clock=read
langd|conv:cm:r conv:mm:w conv:cm:w|units=cm,mm,dm
tabeller-och-diagram|data:bar:1 data:pic data:tally|
slump-och-chans|nl:likely:3 shade:prob|chance
[arskurs-3]
tal-till-1000|ten:3 disc:3 nl:near:1000|ten=b10
jamfora-och-ordna-tal|nl:near:1000 disc:3 ten:3|disc=three
overslagsrakning-och-rimlighet|nl:round:10 nl:round:100 nl:near:1000|line=round
huvudrakning|nl:add:100 nl:more:10 nl:add:1000|line=add100
addition-med-uppstallning|disc:3:ren bar:more:1000 nl:add:1000|disc=three
subtraktion-med-uppstallning|bar:fewer:1000 disc:3:ren bar:rest:1000|disc=three
multiplikation-och-tabellerna|arr:mul arr:add nl:hop|array=mul
division|arr:div bar:times|array=mul
problemlosning|bar:times bar:rest:1000 bar:more:100|bar=cmp,unit
enkla-brak|shade:part nl:frac:lo shade:share|frac=one,cmp
likheter-och-likhetstecknet|bal:eq bal:one bar:rest:100|bond
monster-och-talfoljder|nl:seq nl:hop pat:4|line=hop
dubbelt-och-halften|bar:times arr:div:lo frame:dbl|bar=unit
pengar|money:change money:mid|
klockan-och-tid|clock:five clock:el clock:24|clock
langd|conv:cm+mm:c conv:dm:r conv:km:r|units=km,cm,dm,mm
massa-och-volym|conv:hg:r conv:dL:r conv:kg:w|units=kg,hg,L,dL
tabeller-och-diagram|data:bar:2 data:pic data:bar:1|
slump-och-sannolikhet|nl:likely:w shade:prob|chance
[arskurs-4]
tal-och-positionssystemet|disc:4 disc:5 nl:near:10000|disc=four
avrundning-och-overslag|nl:round:100 nl:round:1000 nl:round:10|line=round
addition-och-subtraktion|disc:4:ren bar:rest:1000 bar:fewer:1000|disc=four
multiplikation|shift:mul:w bar:times arr:mul|array=big
division|bar:times arr:div shift:div:w|array=mul
problemlosning|bar:rest:1000 bar:times bar:frac|bar=cmp,unit
brak|nl:frac shade:eq nl:ofn|frac=one,cmp
decimaltal|disc:dec nl:dec|disc=dec
ekvationer-och-uttryck|bal:one bal:eq|bal
monster-och-talfoljder|nl:seq arr:fac nl:hop|line=hop
langd-massa-och-volym|conv:mil:r conv:hg:r conv:dL:r|units=mil,km,hg,dL,cL
tid|clock:el clock:24 conv:h:c|clock=dur,read
koordinatsystem|q1:pt q1:slide|q1
tabeller-och-diagram|data:bar:2 data:pic data:mean|data=mean
sannolikhet|nl:likely shade:prob|chance
[arskurs-5]
tal-och-positionssystemet|disc:5 shift:mul:w nl:near:10000|slide
avrundning-och-overslag|nl:round:1000 nl:roundd:1 nl:round:100|line=round
addition-och-subtraktion|disc:5:ren bar:fewer:1000 nl:dec|disc=dec
multiplikation|shift:mul bar:times arr:mul|array=big
division|shift:div bar:times arr:div|array=big
negativa-tal|nl:temp nl:neg nl:opp|line=neg
problemlosning|bar:times bar:frac:whole bar:rest:1000|bar=unit,frac
brak|shade:addu shade:subu nl:mixed|frac=cmp,add
decimaltal|disc:dec3 nl:roundd:1 shift:mul+div|disc=dec
procent|pct:p pct:f nl:fdp|pct=grid,of
ekvationer-och-uttryck|bal:two bal:one|bal
monster-och-talfoljder|nl:nth nl:seq arr:sq|line=hop
proportionalitet|ratio:rec ratio:rate|ratio
langd-massa-och-volym|shift:convS+convB conv:mil:r conv:dL:c|units=mil,km,cm,kg,hg,L,dL
tid|clock:el clock:24 conv:h:c|clock=dur,read
koordinatsystem|q1:slide q1:pt|q1
tabeller-och-diagram|data:pie data:bar:2 data:mean|data=mean
medelvarde-typvarde-och-median|data:mean data:median data:tally|data=mean,dots
sannolikhet|shade:prob nl:likely shade:prob:pct|chance
kombinatorik|arr:mul|array=mul
[arskurs-6]
tal-och-positionssystemet|shift:mul+div disc:5 disc:dec3|slide
avrundning-och-overslag|nl:roundd:01 nl:round:1000 nl:roundd:1|line=round
addition-och-subtraktion|nl:dec bar:rest:1000 disc:dec|disc=dec
multiplikation|shift:mul fxf arr:mul|array=big
division|shift:div shade:divu bar:times|slide
negativa-tal|nl:add:neg nl:temp nl:neg|line=neg
problemlosning|bar:ratio bar:frac:whole bar:times|bar=unit,frac
brak|shade:addu fxf shade:mulw|frac=add,mul
decimaltal|shift:mul+div nl:roundd:1 disc:dec3|slide
procent|ratio:pct pct:f ratio:whole|pct=of,chg
ekvationer-och-uttryck|bal:two bal:both|bal
monster-och-talfoljder|nl:nth nl:seq rate:prop|line=hop
proportionalitet|ratio:rec rate:prop+dt+water ratio:scale|graph=line
langd-massa-och-volym|shift:convS+convB conv:mil:c conv:t:r|units=mil,km,t,kg,hg,L,dL,cL
skala|ratio:scale conv:map|ratio
koordinatsystem|q1:pt rate:prop q1:slide|q1
tabeller-och-diagram|data:pie data:mean data:bar:2|data=mean
medelvarde-typvarde-och-median|data:median data:mean data:tally|data=mean,dots
sannolikhet|shade:prob:pct nl:likely shade:prob|chance
kombinatorik|arr:mul arr:fac|array=mul
[arskurs-7]
negativa-tal|nl:add:neg nl:subn nl:mulneg|line=neg
delbarhet-och-primtal|arr:fac nl:lcm|array=mul
brak|shade:addu shade:subu fxf|frac=add,mul
decimaltal|shift:mul+div nl:roundd:01 nl:fdp|slide
potenser-och-kvadratrotter|arr:sq nl:root nl:seq:geo|
procent|ratio:pct ratio:whole pct:p|pct=of,grid
algebraiska-uttryck|tiles:exp nl:nth bal:one|tiles=exp
ekvationer|bal:two bal:both|bal
monster-och-formler|nl:nth nl:seq rate:prop|graph=line
proportionalitet|rate:prop+dt+pay ratio:rec ratio:rate|graph=line
enheter|shift:convS+convB conv:mil+dL+hg:r conv:h:c|units=mil,km,kg,hg,L,dL,cL,h
lagesmatt|data:mean data:median data:tally|data=mean,dots
sannolikhet|nl:likely shade:prob:pct shade:prob|chance
problemlosning|bar:ratio bar:frac:whole ratio:whole|bar
[arskurs-8]
potenser|nl:seq:geo shift:sci arr:sq|
grundpotensform-och-prefix|shift:sci shift:mul+div|slide
parenteser-och-faktorisering|tiles:exp tiles:fac|tiles=exp
ekvationer|bal:both bal:two|bal
formler|rate:dt+water nl:nth bal:two|graph=line
olikheter|ineq:solve ineq|
procent-och-forandringsfaktor|ratio:whole expo ratio:pct|pct=chg
funktioner-och-grafer|line line:si rate:prop+dt|graph=line
proportionalitet|rate:prop+dt+pay ratio:rec ratio:rate|graph=line
skala|ratio:scale conv:map|ratio
tabeller-och-diagram|data:pie data:mean data:fit|data=mean,fit
kombinatorik|arr:mul|array=mul
sannolikhet|shade:prob:pct venn nl:likely|chance
problemlosning|bar:ratio bal:both ratio:whole|bar
[arskurs-9]
reella-tal|nl:irr nl:root ineq|
kvadreringsreglerna|tiles:exp tiles:sq|tiles
ekvationssystem|sys sys:show|graph=sys
ekvationer-med-x2|nl:root tiles:fac arr:sq|tiles=exp
rata-linjens-ekvation|line line:si line:par|graph=line
tolka-grafer|rate:dt+vt+water line|graph=line
ranta-och-lan|expo ratio:pct ratio:whole|pct=chg
exponentiell-forandring|expo nl:seq:geo|graph=exp
spridningsmatt|data:median data:q1 data:q3|data=dots
sannolikhet|shade:prob:pct venn|chance
problemlosning|sys:show bar:ratio bal:both|bar
[matematik-1c]
potenser-och-rotter|shift:sci nl:root nl:seq:geo|slide
algebra-och-faktorisering|tiles:exp tiles:fac|tiles=exp
ekvationer-och-formler|bal:both bal:two nl:nth|bal
funktioner|rate:prop+dt+water line|graph=line
linjara-olikheter|ineq:solve ineq|
exponentialfunktioner|expo nl:seq:geo|graph=exp
potensekvationer|nl:root nl:seq:geo arr:sq|
forandringsfaktor|expo ratio:whole ratio:pct|pct=chg
trigonometri|uc:val|uc
vektorer|vec:add+sub+scal vec:tip|vec
sannolikhet|venn shade:prob:pct|chance
statistik-och-kallkritik|data:mean data:median data:pie|data=mean,dots
ranta-och-amortering|expo ratio:pct ratio:whole|pct=chg
[matematik-2c]
ekvationssystem|sys sys:show line:si|graph=sys
kvadreringsreglerna-och-konjugatregeln|tiles:exp tiles:sq|tiles
andragradsekvationer|tiles:fac tiles:sq nl:root|tiles=sq
andragradsfunktioner|shiftg:sq|graph=par
logaritmer|nl:log nl:seq:geo|graph=exp
exponentialekvationer|expo nl:log|graph=exp
rotekvationer|nl:root shiftg:root|graph=shift
standardavvikelse-och-percentiler|data:q1 data:q3 data:norm|data=dots,norm
normalfordelning|data:norm|data=norm
regression-och-korrelation|data:fit line:si|data=fit
[matematik-3c]
absolutbelopp-och-rationella-uttryck|nl:abs shiftg:abs|graph=shift
polynom|tiles:exp tiles:fac shiftg:sq|graph=par
derivatans-definition|tan rate:dt+vt|calc=tan
deriveringsregler|tan|calc=tan
tangenter|tan line:si|calc=tan
talet-e-och-ln|expo nl:log|graph=exp
extrempunkter-och-andraderivata|shiftg:sq tan|calc=tan
primitiva-funktioner|integ|calc=area
integraler|integ|calc=area
[matematik-4]
komplexa-tal-i-rektangular-form|vec:cpx|vec
komplexa-tal-i-polar-form|vec:cpx uc:rad|uc
enhetscirkeln-och-radianer|uc:rad uc:val|uc
trigonometriska-formler|uc:val|uc
trigonometriska-ekvationer|uc:val sine|uc
trigonometriska-grafer|sine|graph=sine
kedjeregeln|tan|calc=tan
integraler-och-volymer|integ|calc=area
[matematik-5]
mangdlara|venn|
kombinatorik|arr:mul|array=mul
rekursiva-talfoljder|nl:seq:geo nl:seq expo|graph=exp
"""
UNITS["pl"] = """
[klasa-1]
liczby-do-20|ten:teen frame:show:20 nl:cmp:20|ten=b10,fr10
dodawanie-i-odejmowanie-do-10|frame:add:10 frame:sub:10 bond:10|bond
dodawanie-i-odejmowanie-do-20|frame:over:20 frame:back:20 nl:add:20|line=add20
pieniadze|money:e money:small|
zegar-i-kalendarz|clock:h clock:h pat:3|clock=read
mierzenie|conv:cm:e conv:kg:w conv:L:w|units=cm,kg,L
[klasa-2]
liczby-do-100|ten:2 nl:near:100 nl:more:10|ten=b10
dodawanie-i-odejmowanie-do-100|nl:add:100 bar:rest:100 nl:more:10|line=add100
mnozenie-i-dzielenie|arr:mul:lo arr:add arr:div:lo|array=mul
zadania-tekstowe|bar:more:100 bar:fewer:100 bar:rest:100|bar=cmp
pieniadze|money:mid money:e money:change|
zegar-i-kalendarz|clock:half clock:five clock:el|clock
mierzenie|conv:cm:w conv:L:w conv:kg:w|units=cm,mm,kg,L
[klasa-3]
liczby-do-1000|disc:3 nl:near:1000 ten:3|disc=three
dodawanie-i-odejmowanie-do-1000|disc:3:ren nl:add:1000 bar:rest:1000|disc=three
tabliczka-mnozenia|arr:mul nl:hop bar:times|array=mul
dzielenie|arr:div nl:hop arr:fac|array=mul
zadania-tekstowe|bar:times bar:more:100 bar:rest:1000|bar=cmp,unit
pieniadze|money:big money:change money:zl|
zegar-i-kalendarz|clock:five clock:el clock:24|clock
mierzenie|nl:temp conv:kg:r conv:km+cm+mm:w|units=km,cm,mm,kg,L
[klasa-4]
liczby-naturalne|disc:5 nl:round:1000 nl:near:10000|disc=four
dzialania-pisemne|disc:4:ren disc:3:ren shift:mul:w|array=big
ulamki-zwykle|nl:mixed shade:add nl:ofn shade:eq|frac=one,cmp,add
ulamki-dziesietne|disc:dec nl:dec shift:mul+div|disc=dec
jednostki-dlugosci-i-masy|shift:convS+convB conv:km+cm+mm:c conv:kg+t:c|units=km,cm,mm,kg
kalendarz-i-czas|clock:24 clock:el conv:h:c|clock=dur,read
[klasa-5]
dzielniki-i-wielokrotnosci|arr:fac nl:lcm nl:hop|array=mul
dzialania-na-ulamkach-zwyklych|shade:addu shade:subu fxf|frac=add,mul
ulamki-dziesietne|shift:mul+div disc:dec3 nl:roundd:1|slide
liczby-calkowite|nl:neg nl:temp nl:add:neg|line=neg
skala-i-plan|ratio:scale conv:map ratio:rec|ratio=line
diagramy-i-srednia|data:mean data:bar:2 data:bar:1|data=mean
[klasa-6]
dzielenie-ulamkow|shade:divu shade:share nl:ofn|frac=mul
ulamki-zwykle-i-dziesietne|nl:fdp pct:f nl:frac|pct=grid
dzialania-na-liczbach-calkowitych|nl:subn nl:mulneg nl:add:neg nl:temp|line=neg
wyrazenia-algebraiczne|nl:nth tiles:exp bal:one|tiles=exp
rownania|bal:one bal:two bal:eq|bal
predkosc-droga-i-czas|rate:dt ratio:rate conv:h:c|ratio=line
procenty|pct:p ratio:pct pct:f data:pie|pct=grid,of
[klasa-7]
potegi|arr:sq nl:seq:geo expo|
pierwiastki|nl:root arr:sq nl:irr|
notacja-wykladnicza|shift:sci shift:mul+div|slide
procenty|ratio:pct ratio:whole pct:p|pct=chg,of
wyrazenia-algebraiczne|tiles:exp nl:nth tiles:exp|tiles=exp
rownania|bal:both bal:two bal:one|bal
proporcjonalnosc|rate:prop+dt ratio:rec bar:ratio|graph=line
liczby-wymierne-i-rozwiniecia-dziesietne|nl:nfrac nl:fdp nl:roundd:01|line=neg,round
rownania-w-zadaniach|bar:times bar:ratio bal:two|bar=unit
[klasa-8]
prawdopodobienstwo|shade:prob nl:likely shade:prob:pct|chance
statystyka|data:mean data:median data:pie|data=mean,dots
procenty-w-praktyce|ratio:whole ratio:pct expo|pct=chg
przeksztalcanie-wzorow|bal:two rate:dt mom|seesaw
[liceum-1]
liczby-rzeczywiste|nl:irr nl:root nl:nfrac|
logarytmy|nl:log nl:seq:geo expo|graph=exp
przedzialy-i-wartosc-bezwzgledna|ineq nl:abs ineq:solve nl:opp|line=neg
wzory-skroconego-mnozenia|tiles:sq tiles:exp|tiles=sq,exp
rownania-i-nierownosci-liniowe|bal:both ineq:solve ineq|bal
uklady-rownan|sys sys:show line:si|graph=sys
wlasnosci-funkcji|shiftg:abs shiftg:root line:si|graph=shift
[liceum-2]
przeksztalcenia-wykresow-funkcji|shiftg:abs shiftg:sq shiftg:root|graph=shift
funkcja-kwadratowa|shiftg:sq tiles:sq|graph=par
rownania-i-nierownosci-kwadratowe|tiles:fac tiles:sq nl:root|tiles
wyrazenia-i-rownania-wymierne|shiftg:rec rate:prop|graph=shift
[liceum-3]
ciagi-liczbowe|nl:seq nl:nth nl:seq:geo|line=hop
ciag-arytmetyczny|nl:seq nl:nth line:si|line=hop
ciag-geometryczny|nl:seq:geo expo ratio:pct|graph=exp
funkcja-wykladnicza|expo shiftg:exp nl:log|graph=exp
trygonometria-katy-do-180|uc:val uc:val sine|uc
[liceum-4]
statystyka-opisowa|data:mean data:median data:norm|data=mean,dots
rachunek-prawdopodobienstwa|venn shade:prob nl:likely|chance
"""
UNITS["no"] = """
[1-trinn]
regn-ut-til-20|frame:show:20 frame:show:10 nl:hop:lo|ten=fr10
tallrekka|nl:hop:lo nl:near:100 nl:cmp:20|line=hop
jevnfore-antall|nl:cmp:10 bal:eq data:tally|ten=fr10
tallvenner-til-10|bond:10 frame:make10|bond
legge-til|frame:add:10 frame:make10 nl:add:20|ten=fr10
ta-bort|frame:sub:10|ten=fr10
dobbelt-og-dele-likt|frame:dbl arr:div:lo frame:half:20|array=mul
monster|pat:2 pat:3 pat:3|
lengde-og-vekt|conv:cm:e conv:kg:w conv:mm:w|units=cm,kg
penger|money:small|
klokken-og-tid|clock:h pat:3|clock=read
sorter-og-regne|data:tally pat:2 frame:show:10|
[2-trinn]
tall-til-20|ten:teen nl:cmp:20 frame:half:20|ten=b10,fr10
tallrekka-til-100|nl:hop:lo nl:more:10 nl:near:100|line=hop
jevnfore-tall|nl:cmp:20 bal:eq nl:near:100|ten=b10
tallvenner|bond:10 frame:make10 bond:20|bond
addisjon-til-10|frame:add:10 bond:10 nl:add:20|ten=fr10
subtraksjon-til-10|frame:sub:10 bond:10|ten=fr10
addisjon-og-subtraksjon-til-20|frame:over:20 frame:back:20 nl:add:20|line=add20
problemlosning|bar:more:20 bar:fewer:20 frame:add:20|bar=cmp
dobbelt-og-halvparten|frame:dbl frame:half:20|array=mul
monster|pat:3 pat:2 pat:4|
penger|money:small|
klokken|clock:h clock:half clock:h|clock=read
lengde-og-vekt|conv:cm:e conv:mm:w conv:kg:w|units=cm,kg
tabeller-og-diagram|data:tally data:bar:1|
[3-trinn]
tall-til-100|ten:2 nl:near:100 nl:more:10|ten=b10
tiere-og-enere|ten:2 ten:ex disc:3:ren|ten=b10
jevnfore-og-arrangere-tall|nl:cmp:100 nl:near:100 ten:2|ten=b10
oddetall-og-partall|frame:half:20 nl:hop:lo arr:div:lo|array=mul
hoderegning|frame:over:20 nl:add:100 frame:back:20|line=add20,add100
addisjon-og-subtraksjon-til-100|nl:add:100 ten:ex bar:fewer:100|line=add100
problemlosning|bar:rest:100 bar:more:100 bal:eq|bar=cmp
multiplikasjon|arr:add nl:hop:lo arr:mul:lo|array=mul
deling|arr:div:lo shade:share arr:div|array=mul
halvdeler-og-kvarter|frame:half:20 shade:part:lo shade:share|frac=one
monster|pat:4 nl:hop:lo pat:3|line=hop
penger|money:mid money:small|
klokken|clock:half clock:q clock:five|clock=read
lengde|conv:cm:r conv:mm:w conv:cm:w|units=cm,mm,dm
tabeller-og-diagram|data:bar:1 data:pic data:tally|
tilfeldighet-og-sjanse|nl:likely:3 shade:prob|chance
[4-trinn]
tall-til-1-000|ten:3 disc:3 nl:near:1000|ten=b10
jevnfore-og-arrangere-tall|nl:near:1000 disc:3 ten:3|disc=three
overslagsregning|nl:near:1000 nl:round:10 nl:round:100|line=round
hoderegning|nl:add:100 nl:more:10 nl:add:1000|line=add100
addisjon-med-oppstilling|disc:3:ren bar:more:1000 nl:add:1000|disc=three
subtraksjon-med-oppstilling|bar:fewer:1000 disc:3:ren bar:rest:1000|disc=three
multiplikasjon|arr:mul arr:add nl:hop|array=mul
divisjon|arr:div bar:times arr:div:lo|array=mul
problemlosning|bar:times bar:rest:1000 bar:more:100|bar=cmp,unit
enkle-broker|shade:part nl:frac:lo shade:share|frac=one,cmp
likheter|bal:one bal:eq bar:rest:100|bal
monster-og-tallfolger|nl:seq nl:hop pat:4|line=hop
dobbelt-og-halvparten|bar:times arr:div:lo frame:dbl|bar=unit
penger|money:change money:mid|
klokken-og-tid|clock:five clock:el clock:24|clock
lengde|conv:cm+mm:c conv:dm:r conv:km:r|units=km,cm,dm,mm
masse-og-volum|conv:dL:r conv:hg:r conv:kg:w|units=hg,kg,dL,L
tabeller-og-diagram|data:bar:2 data:pic data:bar:1|
tilfeldighet-og-sannsynlighet|nl:likely:w shade:prob|chance
[5-trinn]
tall-og-posisjonssystemet|disc:4 disc:5 nl:near:10000|disc=four
avrunding-og-overslag|nl:round:100 nl:round:1000 nl:round:10|line=round
addisjon-og-subtraksjon|disc:4:ren bar:rest:1000 bar:fewer:1000|disc=four
multiplikasjon|shift:mul:w bar:times arr:mul|array=big
divisjon|bar:times arr:div shift:div:w|array=mul
problemlosning|bar:rest:1000 bar:times bar:frac|bar=cmp,unit
brok|shade:share nl:frac shade:eq nl:ofn|frac=one,cmp,add
desimaltall|disc:dec nl:dec nl:fdp|disc=dec
ligninger-og-uttrykk|bal:eq bal:one bar:times|bal
monster-og-tallfolger|nl:seq arr:fac nl:hop|line=hop
lengde-masse-og-volum|conv:mil:r conv:hg:r conv:dL:r|units=mil,km,hg,dL,cL
tid|clock:24 clock:el conv:h:c|clock=dur,read
koordinatsystem|q1:pt q1:slide|q1
tabeller-og-diagram|data:bar:2 data:pic data:mean|data=mean
sannsynlighet|shade:prob nl:likely nl:likely:3|chance
[6-trinn]
tall-og-posisjonssystemet|disc:5 shift:mul:w nl:near:10000|slide
avrunding-og-overslag|nl:round:1000 nl:roundd:1 nl:round:100|line=round
addisjon-og-subtraksjon|disc:5:ren bar:fewer:1000 nl:dec|disc=dec
multiplikasjon|shift:mul bar:times arr:mul|array=big
divisjon|shift:div bar:times arr:div|array=big
negative-tall|nl:temp nl:neg nl:opp|line=neg
problemlosning|bar:times bar:frac:whole bar:rest:1000|bar=unit,frac
brok|nl:mixed shade:addu shade:eq nl:ofn|frac=cmp,add
desimaltall|nl:dec shift:mul+div disc:dec3 nl:roundd:1|slide
prosent|pct:f nl:fdp pct:p|pct=grid,of
ligninger-og-uttrykk|bal:one bal:two bar:frac:whole|bal
monster-og-tallfolger|nl:nth nl:seq arr:sq|line=hop
proporsjonalitet|ratio:rec ratio:rate|ratio
lengde-masse-og-volum|shift:convS+convB conv:mil:r conv:dL:c|units=mil,km,cm,kg,hg,L,dL
tid|clock:el clock:24 conv:h:c|clock=dur,read
koordinatsystem|q1:slide q1:pt|q1
tabeller-og-diagram|data:pie data:bar:2 data:mean|data=mean
gjennomsnitt-og-median|data:mean data:median data:tally|data=mean,dots
sannsynlighet|shade:prob nl:likely shade:prob:pct|chance
kombinatorikk|arr:mul|array=mul
[7-trinn]
tall-og-posisjonssystemet|shift:mul+div disc:5 disc:dec3|slide
avrunding-og-overslag|nl:roundd:01 nl:round:1000 nl:roundd:1|line=round
addisjon-og-subtraksjon|nl:dec bar:rest:1000 disc:dec|disc=dec
multiplikasjon|shift:mul fxf arr:mul|array=big
divisjon|shift:div shade:divu bar:times|slide
negative-tall|nl:temp nl:neg nl:add:neg nl:opp|line=neg
problemlosning|bar:ratio bar:frac:whole bar:times|bar=unit,frac
brok|shade:addu fxf shade:mulw|frac=add,mul
desimaltall|shift:mul+div nl:roundd:1 disc:dec3|slide
prosent|pct:p ratio:pct nl:fdp ratio:whole|pct=of,chg
ligninger-og-uttrykk|bal:two ineq bal:both|bal
monster-og-tallfolger|nl:nth nl:seq rate:prop|line=hop
proporsjonalitet|ratio:rec rate:prop+dt+water ratio:scale|graph=line
lengde-masse-og-volum|shift:convS+convB conv:mil:c conv:t:r|units=mil,km,t,kg,hg,L,dL,cL
malestokk|ratio:scale conv:map|ratio
koordinatsystem|q1:pt rate:prop q1:slide|q1
tabeller-og-diagram|data:pie data:mean data:bar:2|data=mean
gjennomsnitt-og-median|data:mean data:median data:tally|data=mean,dots
sannsynlighet|shade:prob:pct nl:likely shade:prob|chance
kombinatorikk|arr:mul arr:fac|array=mul
[8-trinn]
negative-tall|nl:add:neg nl:subn nl:mulneg|line=neg
delbarhet-og-primtall|nl:lcm arr:fac|array=mul
brok|shade:addu shade:subu fxf|frac=add,mul
desimaltall|shift:mul+div nl:roundd:01 nl:fdp|slide
potenser-og-kvadratrotter|nl:root arr:sq nl:seq:geo|
prosent|ratio:pct ratio:whole pct:p|pct=of,grid
algebraiske-uttrykk|nl:nth tiles:exp bal:one|tiles=exp
ligninger|bal:both bal:two ineq:solve|bal
monster-og-formler|nl:nth nl:seq rate:prop|graph=line
proporsjonalitet|rate:prop+dt+pay ratio:rec ratio:rate|graph=line
enheter|shift:convS+convB conv:mil+dL+hg:r conv:h:c|units=mil,km,kg,hg,L,dL,cL,h
sentralmal|data:mean data:median data:tally|data=mean,dots
sannsynlighet|nl:likely shade:prob:pct shade:prob|chance
problemlosning|bar:ratio bar:frac:whole ratio:whole|bar
[9-trinn]
potenser|nl:seq:geo shift:sci arr:sq|
standardform-og-prefiks|shift:sci shift:mul+div|slide
parenteser-og-faktorisering|tiles:exp tiles:fac|tiles=exp
ligninger|bal:both bal:two|bal
formler|rate:dt+water nl:nth bal:two|graph=line
ulikheter|ineq:solve ineq|
prosent-og-vekstfaktor|ratio:whole expo ratio:pct|pct=chg
funksjoner-og-grafer|line line:si rate:prop+dt|graph=line
proporsjonalitet|rate:prop+dt+pay ratio:rec ratio:rate|graph=line
malestokk|ratio:scale conv:map|ratio
tabeller-og-diagram|data:mean data:fit data:pie|data=mean,fit
kombinatorikk|arr:mul|array=mul
sannsynlighet|venn shade:prob:pct nl:likely|chance
problemlosning|bar:ratio bal:both ratio:whole|bar
[10-trinn]
reelle-tall|nl:irr nl:root ineq|
kvadrering-kvadreringsreglene|tiles:exp tiles:sq|tiles
ligningssystem|sys sys:show|graph=sys
ligninger-med-x-2|nl:root tiles:fac arr:sq|tiles=exp
rette-linjens-ligning|line line:si line:par|graph=line
tolk-grafer|rate:dt+vt+water line|graph=line
rente-og-lan|expo ratio:whole ratio:pct|pct=chg
eksponentiell-endring|expo shiftg:exp nl:seq:geo|graph=exp
spredningsmal|data:median data:q1 data:q3|data=dots
sannsynlighet|shade:prob:pct venn|chance
problemlosning|sys:show ratio:whole bar:ratio|bar
[vg1]
potenser-og-rot|shift:sci nl:root nl:seq:geo|slide
algebra-og-faktorisering|tiles:exp tiles:fac|tiles=exp
ligninger-og-formler|bal:both bal:two nl:nth|bal
funksjoner|line rate:prop+dt+water line:si|graph=line
lineaere-ulikheter|ineq:solve ineq|
eksponentialfunksjoner|expo nl:seq:geo|graph=exp
potensligninger|nl:root nl:seq:geo arr:sq|
vekstfaktor|expo ratio:whole ratio:pct|pct=chg
trigonometri|uc:val|uc
vektorer|vec:add+sub+scal vec:tip|vec
sannsynlighet|venn shade:prob:pct|chance
statistikk-og-kildekritikk|data:mean data:median data:pie|data=mean,dots
rente-og-amortering|expo ratio:pct ratio:whole|pct=chg
lineaere-funksjoner|line line:si line:par|graph=line
[vg2]
ligningssystem|sys line:si sys:show|graph=sys
kvadrering-kvadrerings-og-konjugatsetningen|tiles:exp tiles:sq|tiles
andregradslikninger|tiles:fac tiles:sq nl:root|tiles=sq
andragradsfunksjoner|shiftg:sq|graph=par
logaritmer|nl:log nl:seq:geo|graph=exp
exponentialekvationer|expo nl:log|graph=exp
rotligninger|nl:root shiftg:root|graph=shift
standardavvik-og-persentiler|data:q1 data:q3 data:norm|data=dots,norm
normalfordeling|data:norm|data=norm
regresjon-og-korrelasjon|data:fit line:si|data=fit
rasjonelle-uttrykk|nl:abs shiftg:abs|graph=shift
polynom|tiles:exp tiles:fac shiftg:sq|graph=par
den-derivertes-definisjon|tan rate:dt+vt|calc=tan
derivasjonsregler|tan|calc=tan
tangenter|tan line:si|calc=tan
tallet-e-og-ln|expo nl:log|graph=exp
ekstrempunkt|shiftg:sq tan|calc=tan
primitive-funksjoner|integ|calc=area
integral|integ|calc=area
[vg3]
komplekse-tall|vec:cpx|vec
komplekse-tall-i-polar-form|vec:cpx uc:rad|uc
enhetssirkelen-og-radianer|uc:rad uc:val|uc
trigonometriske-formler|uc:val|uc
trigonometriske-ligninger|uc:val sine|uc
trigonometriske-grafer|sine|graph=sine
kjederegelen|tan|calc=tan
integral-og-volum|integ|calc=area
mengdelaere|venn|
kombinatorikk|arr:mul|array=mul
tallfolger|nl:seq nl:seq:geo expo|graph=exp
"""
UNITS["dk"] = """
[0-klasse]
udregn-til-20|frame:show:20 frame:show:10 nl:hop:lo|ten=fr10
talraekken|nl:hop:lo nl:near:100 nl:cmp:20|line=hop
sammenligne-antal|nl:cmp:10 bal:eq data:tally|ten=fr10
talvenner-til-10|bond:10 frame:make10|bond
laegge-til|frame:add:10 frame:make10 nl:add:20|ten=fr10
tag-vaek|frame:sub:10|ten=fr10
dobbelt-og-dele-ligeligt|frame:dbl arr:div:lo frame:half:20|array=mul
monster|pat:2 pat:3 pat:3|
laengde-og-vaegt|conv:cm:e conv:kg:w conv:mm:w|units=cm,kg
penge|money:small|
uret-og-tid|clock:h pat:3|clock=read
sortere-og-taelle|data:tally pat:2 frame:show:10|
[1-klasse]
tal-til-20|ten:teen nl:cmp:20 frame:half:20|ten=b10,fr10
talraekken-til-100|nl:hop:lo nl:more:10 nl:near:100|line=hop
sammenligne-tal|nl:cmp:20 bal:eq nl:near:100|ten=b10
talvenner|bond:10 frame:make10 bond:20|bond
addition-til-10|frame:add:10 bond:10 nl:add:20|ten=fr10
subtraktion-til-10|frame:sub:10 bond:10|ten=fr10
addition-og-subtraktion-til-20|frame:over:20 frame:back:20 nl:add:20|line=add20
problemlosning|bar:more:20 bar:fewer:20 frame:add:20|bar=cmp
dobbelt-og-halvdelen|frame:dbl frame:half:20|array=mul
monster|pat:3 pat:2 pat:4|
penge|money:small|
uret|clock:h clock:half clock:h|clock=read
laengde-og-vaegt|conv:cm:e conv:mm:w conv:kg:w|units=cm,kg
tabeller-og-diagrammer|data:tally data:bar:1|
[2-klasse]
tal-til-100|ten:2 nl:near:100 nl:more:10|ten=b10
tiere-og-enere|ten:2 ten:ex disc:3:ren|ten=b10
sammenligne-og-arrangere-tal|nl:cmp:100 nl:near:100 ten:2|ten=b10
ulige-tal-og-lige-tal|frame:half:20 nl:hop:lo arr:div:lo|array=mul
hovedregning|frame:over:20 nl:add:100 frame:back:20|line=add20,add100
addition-og-subtraktion-til-100|nl:add:100 ten:ex bar:fewer:100|line=add100
problemlosning|bar:rest:100 bar:more:100 bal:eq|bar=cmp
multiplikation|arr:add nl:hop:lo arr:mul:lo|array=mul
deling|arr:div:lo shade:share arr:div|array=mul
halvdele-og-fjerdedele|frame:half:20 shade:part:lo shade:share|frac=one
monster|pat:4 nl:hop:lo pat:3|line=hop
penge|money:mid money:small|
uret|clock:half clock:q clock:five|clock=read
laengde|conv:cm:r conv:mm:w conv:cm:w|units=cm,mm,dm
tabeller-og-diagrammer|data:bar:1 data:pic data:tally|
tilfaeldighed-og-chance|nl:likely:3 shade:prob|chance
[3-klasse]
tal-til-1-000|ten:3 disc:3 nl:near:1000|ten=b10
sammenligne-og-arrangere-tal|nl:near:1000 disc:3 ten:3|disc=three
overslagsregning|nl:near:1000 nl:round:10 nl:round:100|line=round
hovedregning|nl:add:100 nl:more:10 nl:add:1000|line=add100
addition-med-opstilling|disc:3:ren bar:more:1000 nl:add:1000|disc=three
subtraktion-med-opstilling|bar:fewer:1000 disc:3:ren bar:rest:1000|disc=three
multiplikation|arr:mul arr:add nl:hop|array=mul
division|arr:div bar:times arr:div:lo|array=mul
problemlosning|bar:times bar:rest:1000 bar:more:100|bar=cmp,unit
enkle-broker|shade:part nl:frac:lo shade:share|frac=one,cmp
ligheder|bal:one bal:eq bar:rest:100|bal
monster-og-talfolger|nl:seq nl:hop pat:4|line=hop
dobbelt-og-halvdelen|bar:times arr:div:lo frame:dbl|bar=unit
penge|money:change money:mid|
uret-og-tid|clock:five clock:el clock:24|clock
laengde|conv:cm+mm:c conv:dm:r conv:km:r|units=km,cm,dm,mm
masse-og-volumen|conv:dL:r conv:cL:r conv:kg:w|units=kg,dL,L
tabeller-og-diagrammer|data:bar:2 data:pic data:bar:1|
tilfaeldighed-og-sandsynlighed|nl:likely:w shade:prob|chance
[4-klasse]
tal-og-positionssystemet|disc:4 disc:5 nl:near:10000|disc=four
afrunding-og-overslag|nl:round:100 nl:round:1000 nl:round:10|line=round
addition-og-subtraktion|disc:4:ren bar:rest:1000 bar:fewer:1000|disc=four
multiplikation|shift:mul:w bar:times arr:mul|array=big
division|bar:times arr:div shift:div:w|array=mul
problemlosning|bar:rest:1000 bar:times bar:frac|bar=cmp,unit
brok|shade:share nl:frac shade:eq nl:ofn|frac=one,cmp,add
decimaltal|disc:dec nl:dec nl:fdp|disc=dec
ligninger-og-udtryk|bal:eq bal:one bar:times|bal
monster-og-talfolger|nl:seq arr:fac nl:hop|line=hop
laengde-masse-og-volumen|conv:km:r conv:cL:r conv:dL:r|units=km,dL,cL
tid|clock:24 clock:el conv:h:c|clock=dur,read
koordinatsystem|q1:pt q1:slide|q1
tabeller-og-diagrammer|data:bar:2 data:pic data:mean|data=mean
sandsynlighed|shade:prob nl:likely nl:likely:3|chance
[5-klasse]
tal-og-positionssystemet|disc:5 shift:mul:w nl:near:10000|slide
afrunding-og-overslag|nl:round:1000 nl:roundd:1 nl:round:100|line=round
addition-og-subtraktion|disc:5:ren bar:fewer:1000 nl:dec|disc=dec
multiplikation|shift:mul bar:times arr:mul|array=big
division|shift:div bar:times arr:div|array=big
negative-tal|nl:temp nl:neg nl:opp|line=neg
problemlosning|bar:times bar:frac:whole bar:rest:1000|bar=unit,frac
brok|nl:mixed shade:addu shade:eq nl:ofn|frac=cmp,add
decimaltal|nl:dec shift:mul+div disc:dec3 nl:roundd:1|slide
procent|pct:f nl:fdp pct:p|pct=grid,of
ligninger-og-udtryk|bal:one bal:two bar:frac:whole|bal
monster-og-talfolger|nl:nth nl:seq arr:sq|line=hop
proportionalitet|ratio:rec ratio:rate|ratio
laengde-masse-og-volumen|shift:convS+convB conv:km:r conv:dL:c|units=km,cm,kg,L,dL
tid|clock:el clock:24 conv:h:c|clock=dur,read
koordinatsystem|q1:slide q1:pt|q1
tabeller-og-diagrammer|data:pie data:bar:2 data:mean|data=mean
gennemsnit-og-median|data:mean data:median data:tally|data=mean,dots
sandsynlighed|shade:prob nl:likely shade:prob:pct|chance
kombinatorik|arr:mul|array=mul
[6-klasse]
tal-og-positionssystemet|shift:mul+div disc:5 disc:dec3|slide
afrunding-og-overslag|nl:roundd:01 nl:round:1000 nl:roundd:1|line=round
addition-og-subtraktion|nl:dec bar:rest:1000 disc:dec|disc=dec
multiplikation|shift:mul fxf arr:mul|array=big
division|shift:div shade:divu bar:times|slide
negative-tal|nl:temp nl:neg nl:add:neg nl:opp|line=neg
problemlosning|bar:ratio bar:frac:whole bar:times|bar=unit,frac
brok|shade:addu fxf shade:mulw|frac=add,mul
decimaltal|shift:mul+div nl:roundd:1 disc:dec3|slide
procent|pct:p ratio:pct nl:fdp ratio:whole|pct=of,chg
ligninger-og-udtryk|bal:two ineq bal:both|bal
monster-og-talfolger|nl:nth nl:seq rate:prop|line=hop
proportionalitet|ratio:rec rate:prop+dt+water ratio:scale|graph=line
laengde-masse-og-volumen|shift:convS+convB conv:km:c conv:t:r|units=km,t,kg,L,dL,cL
malestok|ratio:scale conv:map|ratio
koordinatsystem|q1:pt rate:prop q1:slide|q1
tabeller-og-diagrammer|data:pie data:mean data:bar:2|data=mean
gennemsnit-og-median|data:mean data:median data:tally|data=mean,dots
sandsynlighed|shade:prob:pct nl:likely shade:prob|chance
kombinatorik|arr:mul arr:fac|array=mul
[7-klasse]
negative-tal|nl:add:neg nl:subn nl:mulneg|line=neg
delbarhed-og-primtal|nl:lcm arr:fac|array=mul
brok|shade:addu shade:subu fxf|frac=add,mul
decimaltal|shift:mul+div nl:roundd:01 nl:fdp|slide
potenser-og-kvadratrodder|nl:root arr:sq nl:seq:geo|
procent|ratio:pct ratio:whole pct:p|pct=of,grid
algebraiske-udtryk|nl:nth tiles:exp bal:one|tiles=exp
ligninger|bal:both bal:two ineq:solve|bal
monster-og-formler|nl:nth nl:seq rate:prop|graph=line
proportionalitet|rate:prop+dt+pay ratio:rec ratio:rate|graph=line
enheder|shift:convS+convB conv:dL+cL+t:r conv:h:c|units=km,kg,L,dL,cL,h
deskriptorer|data:mean data:median data:tally|data=mean,dots
sandsynlighed|nl:likely shade:prob:pct shade:prob|chance
problemlosning|bar:ratio bar:frac:whole ratio:whole|bar
[8-klasse]
potenser|nl:seq:geo shift:sci arr:sq|
videnskabelig-notation-og-praefiks|shift:sci shift:mul+div|slide
parenteser-og-faktorisering|tiles:exp tiles:fac|tiles=exp
ligninger|bal:both bal:two|bal
formler|rate:dt+water nl:nth bal:two|graph=line
uligheder|ineq:solve ineq|
procent-og-fremskrivningsfaktor|ratio:whole expo ratio:pct|pct=chg
funktioner-og-grafer|line line:si rate:prop+dt|graph=line
proportionalitet|rate:prop+dt+pay ratio:rec ratio:rate|graph=line
malestok|ratio:scale conv:map|ratio
tabeller-og-diagrammer|data:mean data:fit data:pie|data=mean,fit
kombinatorik|arr:mul|array=mul
sandsynlighed|venn shade:prob:pct nl:likely|chance
problemlosning|bar:ratio bal:both ratio:whole|bar
[9-klasse]
reelle-tal|nl:irr nl:root ineq|
kvadratsaetningerne|tiles:exp tiles:sq|tiles
ligningssystem|sys sys:show|graph=sys
ligninger-med-x2|nl:root tiles:fac arr:sq|tiles=exp
rette-linjens-ligning|line line:si line:par|graph=line
tolk-grafer|rate:dt+vt+water line|graph=line
rente-og-laenge|expo ratio:whole ratio:pct|pct=chg
eksponentiel-aendring|expo shiftg:exp nl:seq:geo|graph=exp
spredningsmal|data:median data:q1 data:q3|data=dots
sandsynlighed|shade:prob:pct venn|chance
problemlosning|sys:show ratio:whole bar:ratio|bar
[1g]
potenser-og-rod|shift:sci nl:root nl:seq:geo|slide
algebra-og-faktorisering|tiles:exp tiles:fac|tiles=exp
ligninger-og-formler|bal:both bal:two nl:nth|bal
funktioner|line rate:prop+dt+water line:si|graph=line
lineaere-uligheder|ineq:solve ineq|
eksponentialfunktioner|expo nl:seq:geo|graph=exp
potensligninger|nl:root nl:seq:geo arr:sq|
fremskrivningsfaktor|expo ratio:whole ratio:pct|pct=chg
trigonometri|uc:val|uc
vektorer|vec:add+sub+scal vec:tip|vec
sandsynlighed|venn shade:prob:pct|chance
statistik-og-kildekritik|data:mean data:median data:pie|data=mean,dots
rente-og-afdrag|expo ratio:pct ratio:whole|pct=chg
lineaere-funktioner|line line:si line:par|graph=line
[2g]
ligningssystem|sys line:si sys:show|graph=sys
kvadratsaetningerne-og-konjugatreglen|tiles:exp tiles:sq|tiles
andengradsligninger|tiles:fac tiles:sq nl:root|tiles=sq
andengradsfunktioner|shiftg:sq|graph=par
logaritmer|nl:log nl:seq:geo|graph=exp
eksponentialligninger|expo nl:log|graph=exp
rodligninger|nl:root shiftg:root|graph=shift
standardafvigelser-og-percentiler|data:q1 data:q3 data:norm|data=dots,norm
normalfordeling|data:norm|data=norm
regression-og-korrelation|data:fit line:si|data=fit
rationelle-udtryk|nl:abs shiftg:abs|graph=shift
polynomium|tiles:exp tiles:fac shiftg:sq|graph=par
den-aflededes-definition|tan rate:dt+vt|calc=tan
differentiationsregler|tan|calc=tan
tangenter|tan line:si|calc=tan
tallet-e-og-ln|expo nl:log|graph=exp
ekstrempunkt|shiftg:sq tan|calc=tan
primitive-funktioner|integ|calc=area
integral|integ|calc=area
[3g]
komplekse-tal|vec:cpx|vec
komplekse-tal-i-polar-form|vec:cpx uc:rad|uc
enhedscirklen-og-radianer|uc:rad uc:val|uc
trigonometriske-formler|uc:val|uc
trigonometriske-ligninger|uc:val sine|uc
trigonometriske-grafer|sine|graph=sine
kaedereglen|tan|calc=tan
integral-og-volumen|integ|calc=area
maengdelaere|venn|
kombinatorik|arr:mul|array=mul
talfolger|nl:seq nl:seq:geo expo|graph=exp
"""
UNITS["at"] = """
[schulstufe-1]
zahlen-bis-10|frame:show:10 nl:int:10 nl:cmp:10|ten=fr10
zahlen-bis-20|frame:show:20 ten:teen nl:int:20|ten=fr10
zahlen-vergleichen|nl:cmp:20 nl:near:20|line=add20
zerlegen-und-ergaenzen|bond frame:make10|bond
plus-bis-10|frame:add:10 bond|ten=fr10
minus-bis-10|frame:sub:10 bond|ten=fr10
plus-und-minus-bis-20|nl:add:20 frame:show:20|line=add20
plus-und-minus-ueber-die-10|frame:over:20 frame:back:20 nl:add:20|ten=fr10
verdoppeln-und-halbieren|frame:dbl:20 frame:half:20|ten=fr10
rechengeschichten-und-sachaufgaben|bar:more:20 bar:fewer:20 nl:add:20|bar=cmp
geld|money:e money:k1|
laengen-vergleichen-und-messen|conv:mm:w|
uhrzeit-und-tagesablauf|clock:h clock:half|clock=read
muster-und-zahlenfolgen|pat:2 pat:3 nl:hop:lo|line=hop
strichlisten-und-tabellen|data:tally data:bar:1|
[schulstufe-2]
zahlen-bis-100|ten:2 nl:int:100 ten:ex|ten=b10
zahlen-vergleichen-und-ordnen|nl:cmp:100 nl:near:100 nl:int:100|line=add100
plus-und-minus-bis-20|frame:over:20 frame:back:20 frame:dbl:20 frame:half:20|ten=fr10
plus-bis-100|nl:add:100:p ten:2 nl:more:10|line=add100
minus-bis-100|nl:add:100:m nl:more:10|line=add100
ergaenzen-bis-100|bar:rest bal:eq|bar=cmp
multiplizieren-verstehen|arr:add arr:mul:lo|array=mul
einmaleins-mit-2-5-und-10|nl:hop:lo arr:add|line=hop
kleines-einmaleins|arr:mul nl:hop|array=mul
geteilt-aufteilen-und-verteilen|arr:div:lo arr:div|array=mul
sachaufgaben|bar:more bar:fewer bar:rest|bar=cmp
geld|money:mid money:big money:change|
laengen|conv:mm:r conv:cm:w|units=cm
uhrzeit|clock:half clock:q clock:h|clock=read
zahlenmauern-und-muster|bond nl:seq|bond
strichlisten-und-diagramme|data:tally data:bar:1 data:pic|
[schulstufe-3]
zahlen-bis-1000|ten:3 nl:int:1000 disc:3|ten=b10
zahlen-vergleichen-und-ordnen|nl:cmp:1000 nl:near:1000|line=round
runden-und-ueberschlagen|nl:round:10s nl:round:100s|line=round
plus-und-minus-bis-1000|nl:add:1000 nl:more:100|disc=three
schriftliche-addition|disc:3:ren disc:3|disc=three
schriftliche-subtraktion|bar:fewer:1000 nl:add:1000 disc:3:ren|disc=three
einmaleins|arr:mul arr:div nl:hop|array=mul
multiplizieren-und-dividieren|arr:mul arr:div|array=big
dividieren-mit-rest|nl:hop arr:fac|array=mul
sachaufgaben|bar:times bar:rest:1000 bar:more:1000|bar
geld|money:big money:change|
laengen|conv:km+cm+mm:e conv:cm+mm:r|units=km,cm,mm
gewichte|conv:kg conv:kg:r|units=kg
uhrzeit-und-zeitspannen|clock:five clock:24 clock:el|clock
zahlenfolgen-und-muster|nl:seq nl:hop:any bond|line=hop
diagramme-und-tabellen|data:tally data:bar:1 data:bar:2|
wahrscheinlichkeit|nl:likely:3 nl:likely:w|chance
[schulstufe-4]
zahlen-bis-1-million|disc:4 nl:int:1000 shift:mul:w|disc=four
runden-und-ueberschlagen|nl:round:1000 nl:round:10000 nl:round:100|line=round
schriftlich-addieren-und-subtrahieren|disc:4:ren bar:fewer:1000|disc=four
schriftliche-multiplikation|shift:mul:w arr:mul|array=big
schriftliche-division|arr:div nl:hop arr:fac|array=big
brueche-im-alltag|shade:part:lo shade:part:mid nl:ofn|frac=one
sachaufgaben|bar:times bar:rest:1000 clock:el|bar
laengen-mit-komma|shift:convS+convB:len conv:km+cm+mm|units=km,cm,mm
gewichte-und-tonnen|conv:kg shift:convS+convB:kg|units=kg
rauminhalte|conv:L shift:convS+convB:L|units=L
rechnen-mit-geld|money:change money:big|
zeit-und-kalender|clock:el clock:24 conv:h|clock=dur
massstab|ratio:scale conv:map|ratio=line
daten-und-diagramme|data:bar:2 data:bar|
kombinatorik-und-wahrscheinlichkeit|nl:likely:w shade:prob|chance
[schulstufe-5]
natuerliche-zahlen-und-stellenwerte|disc:5 shift:mul:w nl:cmp:1000|disc=four
runden-und-schaetzen|nl:round:1000 nl:round:100 nl:round:10000|line=round
negative-zahlen|nl:neg nl:temp nl:opp|line=neg
addieren-und-subtrahieren|nl:add:1000 bar:rest:1000 bar:fewer:1000|bar=cmp
multiplizieren-und-dividieren|arr:mul arr:div shift:mul+div:w|array=big
potenzen-und-quadratzahlen|arr:sq nl:seq:geo|array=mul
teiler-vielfache-und-primzahlen|arr:fac nl:lcm nl:hop|array=mul
brueche-und-anteile|shade:part shade:eq nl:ofn|frac=one,cmp
laengen-massen-und-zeit|conv:km+cm+mm+kg shift:convS+convB conv:h|units=km,cm,mm,kg,h
koordinatensystem|q1:pt q1:slide|q1
haeufigkeiten-und-diagramme|data:mean data:median data:bar|data=mean
muster-terme-und-variablen|nl:nth nl:seq|line=hop
[schulstufe-6]
brueche-erweitern-und-kuerzen|shade:eq shade:part|frac=cmp
brueche-vergleichen-und-ordnen|nl:frac shade:eq|frac=cmp
gemischte-zahlen|nl:mixed shade:mulw|frac=one
brueche-addieren-und-subtrahieren|shade:add shade:sub shade:addu shade:subu|frac=add
brueche-multiplizieren|fxf shade:mulw nl:ofn|frac=mul
brueche-dividieren|shade:divu shade:share|frac=one
dezimalzahlen-und-stellenwerte|nl:dec nl:dec:2 nl:roundd:1 nl:roundd:01|disc=dec
brueche-und-dezimalzahlen|nl:fdp pct:f+d|pct=grid
dezimalzahlen-addieren-und-subtrahieren|disc:dec nl:dec:2|disc=dec
dezimalzahlen-multiplizieren-und-dividieren|shift:mul+div|slide
prozente|pct:p+d+f ratio:pct|pct=grid,of
rechnen-mit-negativen-zahlen|nl:add:neg nl:subn nl:mulneg nl:opp|line=neg
zuordnungen-und-dreisatz|ratio:rate ratio:rec|ratio
terme-und-gleichungen|bal:one bal:two|bal
kreise-und-kreisdiagramme|data:pie|
daten-und-wahrscheinlichkeit|data:mean data:median shade:prob|chance
sachaufgaben-mit-bruechen-und-dezimalzahlen|bar:frac shade:share|bar=frac
[schulstufe-7]
rationale-zahlen|nl:nfrac nl:abs nl:opp|line=neg
rechnen-mit-rationalen-zahlen|nl:add:neg nl:subn nl:mulneg|line=neg
prozentrechnung|ratio:pct ratio:whole pct:p|pct=of
prozentuale-veraenderung|ratio:pct ratio:whole|pct=chg
zinsrechnung|ratio:pct expo|pct=of,chg
proportionale-und-antiproportionale-zuordnungen|rate:prop+dt ratio:rate|ratio=line
terme-umformen|tiles:exp tiles:fac|tiles=exp
lineare-gleichungen|bal:both bal:two|bal
gleichungen-in-sachaufgaben|bal:two bar:times bar:ratio|bar=unit
boxplots-und-kennwerte|data:median data:q1 data:q3|data=dots
wahrscheinlichkeit|shade:prob shade:prob:pct|chance
[schulstufe-8]
potenzen-und-zehnerpotenzen|shift:sci|slide
quadratwurzeln-und-reelle-zahlen|nl:root nl:irr|
ausmultiplizieren-und-ausklammern|tiles:exp tiles:fac|tiles=exp
binomische-formeln|tiles:sq tiles:exp|tiles=sq,exp
geradengleichungen-aufstellen|line:si line:par|graph=line
lineare-gleichungssysteme-grafisch-loesen|sys:show sys|graph=sys
lineare-gleichungssysteme-rechnerisch-loesen|sys|graph=sys
gleichungssysteme-in-sachaufgaben|bar:ratio bar:times|graph=sys
mehrstufige-zufallsexperimente|shade:prob venn:lo|chance
[schulstufe-9]
potenzgesetze|shift:sci nl:log|slide
rechnen-mit-wurzeln|nl:root nl:irr|
quadratische-funktionen|shiftg:sq|graph=par
scheitelpunktform-und-normalform|tiles:sq shiftg:sq|graph=par
quadratische-gleichungen|tiles:fac tiles:sq|tiles
vierfeldertafeln|venn|
[schulstufe-10]
exponentialfunktionen|expo shiftg:exp|graph=exp
exponentielles-wachstum-und-zerfall|expo|graph=exp
logarithmus|nl:log|
potenzfunktionen|shiftg:sq+cub+rec|graph=shift
polynomfunktionen|shiftg:cub+sq|graph=shift
bogenmass-und-kreisausschnitt|uc:rad uc:deg|uc
trigonometrie-am-einheitskreis|uc:val uc:deg|uc
sinus-und-kosinusfunktion|sine uc:val|graph=sine
erwartungswert|shade:prob|chance
arithmetische-und-geometrische-folgen|nl:seq nl:seq:geo nl:nth|line=hop
[schulstufe-11]
gebrochenrationale-funktionen-und-asymptoten|shiftg:rec|graph=shift
ableitung-und-tangente|tan|calc=tan
kurvendiskussion|shiftg:cub tan|calc=tan
vektoren|vec:tip vec:add+sub|vec
skalarprodukt-und-winkel|vec:add+sub+scal+neg|vec
[schulstufe-12]
bestimmtes-integral-und-flaechen|integ|calc=area
bedingte-wahrscheinlichkeit|venn|
statistische-kennzahlen|data:median data:q1 data:q3|data=dots,norm
"""
UNITS["ch"] = """
[kindergarten]
zahlen-bis-10|frame:show:10 nl:int:10|ten=fr10
zaehlen-bis-20|frame:show:20 nl:int:20|ten=fr10
mengen-vergleichen|nl:cmp:10 bar:more:20|line=add20
zahlen-zerlegen|bond frame:make10|bond
dazuzaehlen-bis-10|frame:add:10 nl:add:20|ten=fr10
wegnehmen-bis-10|frame:sub:10 nl:cmp:10|ten=fr10
muster|pat:2 pat:3|
tagesablauf-und-uhr|clock:h|clock=read
sortieren-und-zaehlen|data:tally|
[klasse-1]
zahlen-bis-10|frame:show:10 nl:int:10 nl:cmp:10|ten=fr10
zahlen-bis-20|frame:show:20 ten:teen nl:int:20|ten=fr10
zahlen-vergleichen|nl:cmp:20 nl:near:20|line=add20
zerlegen-und-ergaenzen|bond frame:make10|bond
plus-bis-10|frame:add:10 bond|ten=fr10
minus-bis-10|frame:sub:10 bond|ten=fr10
plus-und-minus-bis-20|nl:add:20 frame:show:20|line=add20
plus-und-minus-ueber-die-10|frame:over:20 frame:back:20 nl:add:20|ten=fr10
verdoppeln-und-halbieren|frame:dbl:20 frame:half:20|ten=fr10
rechengeschichten-und-sachaufgaben|bar:more:20 bar:fewer:20 nl:add:20|bar=cmp
geld|money:k1 money:e|
laengen-vergleichen-und-messen|conv:mm:w|
uhrzeit-und-tagesablauf|clock:h clock:half|clock=read
muster-und-zahlenfolgen|pat:2 pat:3 nl:hop:lo|line=hop
strichlisten-und-tabellen|data:tally data:bar:1|
[klasse-2]
zahlen-bis-100|ten:2 ten:ex nl:int:100|ten=b10
zahlen-vergleichen-und-ordnen|nl:cmp:100 nl:near:100 nl:int:100|line=add100
plus-und-minus-bis-20|frame:over:20 frame:back:20 frame:dbl:20 frame:half:20|ten=fr10
plus-bis-100|nl:add:100:p ten:2 nl:more:10|line=add100
minus-bis-100|nl:add:100:m nl:more:10|line=add100
ergaenzen-bis-100|bar:rest bal:eq|bar=cmp
multiplizieren-verstehen|arr:add arr:mul:lo|array=mul
einmaleins-mit-2-5-und-10|nl:hop:lo arr:add|line=hop
kleines-einmaleins|arr:mul nl:hop|array=mul
geteilt-aufteilen-und-verteilen|arr:div:lo arr:div|array=mul
sachaufgaben|bar:more bar:fewer bar:rest|bar=cmp
geld|money:mid money:big money:change|
laengen|conv:mm:r conv:cm:w|units=cm
uhrzeit|clock:half clock:q clock:five|clock=read
zahlenmauern-und-muster|bond nl:seq|bond
strichlisten-und-diagramme|data:tally data:bar:1 data:pic|
[klasse-3]
zahlen-bis-1000|ten:3 nl:int:1000 disc:3|ten=b10
zahlen-vergleichen-und-ordnen|nl:cmp:1000 nl:near:1000|line=round
runden-und-ueberschlagen|nl:round:10s nl:round:100s|line=round
plus-und-minus-bis-1000|nl:add:1000 nl:more:100|disc=three
schriftliche-addition|disc:3:ren disc:3|disc=three
schriftliche-subtraktion|bar:fewer:1000 disc:3:ren|disc=three
einmaleins|arr:mul arr:div nl:hop|array=mul
multiplizieren-und-dividieren|arr:mul arr:div|array=big
dividieren-mit-rest|nl:hop arr:fac|array=mul
sachaufgaben|bar:times bar:rest:1000 bar:more:1000|bar
geld|money:big money:change|
laengen|conv:km+cm+mm:e conv:cm+mm:r|units=km,cm,mm
gewichte|conv:kg conv:kg:r|units=kg
uhrzeit-und-zeitspannen|clock:five clock:24 clock:el|clock
zahlenfolgen-und-muster|nl:seq nl:hop:any bond|line=hop
diagramme-und-tabellen|data:tally data:bar:1 data:bar:2|
wahrscheinlichkeit|nl:likely:3 nl:likely:w|chance
[klasse-4]
zahlen-bis-1-million|disc:4 nl:int:1000 shift:mul:w|disc=four
runden-und-ueberschlagen|nl:round:1000 nl:round:10000 nl:round:100|line=round
schriftlich-addieren-und-subtrahieren|disc:4:ren bar:fewer:1000|disc=four
schriftliche-multiplikation|shift:mul:w arr:mul|array=big
schriftliche-division|arr:div nl:hop|array=mul
brueche-im-alltag|shade:part:mid shade:part nl:ofn|frac=one
sachaufgaben|bar:times bar:rest:1000 clock:el|bar
laengen-in-dezimalschreibweise|conv:km+cm+mm shift:convS+convB:len|units=km,cm,mm
gewichte-und-tonnen|conv:kg shift:convS+convB:kg|units=kg
rauminhalte|conv:L shift:convS+convB:L|units=L
rechnen-mit-geld|money:change money:big|
zeit-und-kalender|clock:el clock:24 conv:h|clock=dur
massstab|ratio:scale conv:map|ratio=line
daten-und-diagramme|data:bar:2 data:bar|
kombinatorik-und-wahrscheinlichkeit|nl:likely:w shade:prob|chance
[klasse-5]
natuerliche-zahlen-und-stellenwerte|disc:5 shift:mul:w nl:cmp:1000|disc=four
runden-und-schaetzen|nl:round:1000 nl:round:100 nl:round:10000|line=round
addieren-und-subtrahieren|nl:add:1000 bar:rest:1000 bar:fewer:1000|bar=cmp
multiplizieren-und-dividieren|arr:mul arr:div shift:mul+div:w|array=big
teiler-vielfache-und-primzahlen|arr:fac nl:lcm nl:hop|array=mul
brueche-und-anteile|shade:part shade:eq nl:ofn|frac=one,cmp
muster-terme-und-variablen|nl:nth nl:seq|line=hop
laengen-massen-und-zeit|conv:km+cm+mm+kg shift:convS+convB conv:h|units=km,cm,mm,kg,h
koordinatensystem|q1:pt q1:slide|q1
haeufigkeiten-und-diagramme|data:mean data:median data:bar|data=mean
[klasse-6]
brueche-erweitern-und-kuerzen|shade:eq shade:part|frac=cmp
brueche-vergleichen-und-ordnen|nl:frac shade:eq|frac=cmp
gemischte-zahlen|nl:mixed shade:mulw|frac=one
brueche-addieren-und-subtrahieren|shade:add shade:sub shade:addu shade:subu|frac=add
dezimalzahlen-und-stellenwerte|nl:dec nl:dec:2 nl:roundd:1 nl:roundd:01|disc=dec
brueche-und-dezimalzahlen|nl:fdp pct:f+d|pct=grid
dezimalzahlen-addieren-und-subtrahieren|disc:dec nl:dec:2|disc=dec
dezimalzahlen-multiplizieren-und-dividieren|shift:mul+div|slide
prozente|pct:p+d+f ratio:pct|pct=grid,of
zuordnungen-und-dreisatz|ratio:rec ratio:rate|ratio
sachaufgaben-mit-bruechen-und-dezimalzahlen|bar:frac shade:share|bar=frac
daten-und-wahrscheinlichkeit|data:mean data:median shade:prob|chance
[klasse-7]
negative-zahlen|nl:neg nl:temp nl:opp|line=neg
rechnen-mit-negativen-zahlen|nl:add:neg nl:subn nl:mulneg nl:opp|line=neg
potenzen-und-quadratzahlen|arr:sq nl:seq:geo|array=mul
brueche-multiplizieren|fxf shade:mulw nl:ofn|frac=mul
brueche-dividieren|shade:divu shade:share|frac=one
terme-und-gleichungen|bal:one bal:two|bal
terme-umformen|tiles:exp tiles:fac|tiles=exp
lineare-gleichungen|bal:both bal:two|bal
gleichungen-in-sachaufgaben|bal:two bar:times bar:ratio|bar=unit
prozentrechnung|ratio:pct ratio:whole|pct=of
proportionale-und-antiproportionale-zuordnungen|rate:prop+dt ratio:rate|ratio=line
wahrscheinlichkeit|shade:prob shade:prob:pct|chance
[klasse-8]
rationale-zahlen|nl:nfrac nl:abs nl:opp|line=neg
rechnen-mit-rationalen-zahlen|nl:add:neg nl:subn nl:mulneg|line=neg
potenzen-und-zehnerpotenzen|shift:sci|slide
quadratwurzeln-und-reelle-zahlen|nl:root nl:irr|
ausmultiplizieren-und-ausklammern|tiles:exp tiles:fac|tiles=exp
binomische-formeln|tiles:sq tiles:exp|tiles=sq,exp
prozentuale-veraenderung|ratio:pct ratio:whole|pct=chg
zinsrechnung|ratio:pct expo|pct=of,chg
geradengleichungen-aufstellen|line:si line:par|graph=line
boxplots-und-kennwerte|data:median data:q1 data:q3|data=dots
mehrstufige-zufallsexperimente|shade:prob venn:lo|chance
[klasse-9]
lineare-gleichungssysteme-grafisch-loesen|sys:show sys|graph=sys
lineare-gleichungssysteme-rechnerisch-loesen|sys|graph=sys
gleichungssysteme-in-sachaufgaben|bar:ratio bar:times|graph=sys
potenzgesetze|shift:sci nl:log|slide
rechnen-mit-wurzeln|nl:root nl:irr|
quadratische-funktionen|shiftg:sq|graph=par
quadratische-gleichungen|tiles:fac tiles:sq|tiles
vierfeldertafeln|venn|
[gymnasium-1]
potenzfunktionen|shiftg:sq+cub+rec|graph=shift
polynomfunktionen|shiftg:cub+sq|graph=shift
exponentialfunktionen|expo shiftg:exp|graph=exp
exponentielles-wachstum-und-zerfall|expo|graph=exp
logarithmus|nl:log|
[gymnasium-2]
bogenmass-und-kreisausschnitt|uc:rad uc:deg|uc
trigonometrie-am-einheitskreis|uc:val uc:deg|uc
sinus-und-kosinusfunktion|sine uc:val|graph=sine
arithmetische-und-geometrische-folgen|nl:seq nl:seq:geo nl:nth|line=hop
gebrochenrationale-funktionen-und-asymptoten|shiftg:rec|graph=shift
[gymnasium-3]
vektoren|vec:tip vec:add+sub|vec
skalarprodukt-und-winkel|vec:add+sub+scal+neg|vec
bedingte-wahrscheinlichkeit|venn|
erwartungswert|shade:prob|chance
[gymnasium-4]
ableitung-und-tangente|tan|calc=tan
kurvendiskussion|shiftg:cub tan|calc=tan
bestimmtes-integral-und-flaechen|integ|calc=area
statistische-kennzahlen|data:median data:q1 data:q3|data=dots,norm
"""


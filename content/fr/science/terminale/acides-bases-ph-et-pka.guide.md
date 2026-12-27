## Pourquoi l’aspirine se dissout mieux… dans l’intestin
Dans l’estomac (pH 1,5), l’aspirine existe sous sa forme acide, peu soluble dans l’eau. Dans l’intestin (pH 7), elle devient un ion, très soluble. Le même médicament change de visage selon le **pH**. Pour le prévoir, il suffit de comparer deux nombres : **pH** et **pKa**.

## Brønsted : un proton change de main
- **Acide** : donneur de H⁺.
- **Base** : accepteur de H⁺.
- **Couple** AH/A⁻ : AH = A⁻ + H⁺.

L’eau joue les deux rôles (couples H₃O⁺/H₂O et H₂O/HO⁻) : elle est **amphotère**. L’ion hydrogénocarbonate HCO₃⁻ aussi.

## Le pH, un logarithme
**pH = −log([H₃O⁺] ÷ c°)** et **[H₃O⁺] = c° × 10^(−pH)**, avec c° = 1 mol/L.

::: Deux pluies
? Une pluie normale a un pH de 5,6 ; une pluie acide, 4,3. Combien de fois plus de H₃O⁺ ?
Écart de pH : 5,6 − 4,3 = 1,3
10^(1,3) ≈ 20
= 20 fois plus
:::

Le **produit ionique** de l’eau à 25 °C : Ke = [H₃O⁺] × [HO⁻] = 1,0 × 10⁻¹⁴.

## Fort ou faible ? Rien à voir avec concentré
| | Fort | Faible |
| réaction avec l’eau | totale | **équilibre** |
| exemples | HCl, HNO₃, NaOH | acide éthanoïque, NH₃ |
| pH d’un acide à c | −log c | plus grand que −log c |

::: Test de force
? Une solution d’acide méthanoïque à 0,010 mol/L a un pH de 2,9. Fort ou faible ? Taux d’avancement ?
S’il était fort : pH = 2,0.
[H₃O⁺] = 10⁻²·⁹ ≈ 1,3 × 10⁻³
0,0013 ÷ 0,010 = 0,13
= Faible : 13 % des molécules seulement ont réagi
:::

## Constante d’acidité et diagramme
Ka = [A⁻] × [H₃O⁺] ÷ ([AH] × c°), pKa = −log Ka. D’où : **pH = pKa + log([A⁻] ÷ [AH])**.

!draw 360 120 ; r 14 40 166 30 #f29b8f+K ; r 180 40 166 30 #a9c4ee+K ; t 97 56 "AH prédomine" 14 K ; t 263 56 "A⁻ prédomine" 14 K ; - 180,30 180,80 K 3 ; t 180 20 "pH = pKa" 14 R ; t 180 96 "[AH] = [A⁻]" 14 K ; > 300,96 344,96 K ; t 276 96 "pH" 14 K | Une frontière, deux territoires.

::: Une unité d’écart
? Aspirine : pKa = 3,5. Rapport [A⁻] ÷ [AH] à pH 1,5 puis à pH 7,5 ?
À pH 1,5 : écart de −2, donc un rapport de 0,01.
À pH 7,5 : écart de +4, donc un rapport de 10 000.
= 1 % d’ions dans l’estomac, 10 000 fois plus d’ions que d’acide dans l’intestin
:::

Une **solution tampon** contient AH et A⁻ en quantités voisines : son pH varie peu. Ton sang utilise CO₂/HCO₃⁻.

## Titrage pH-métrique
!trend 0 2 14 0:2.9 5:4.2 10:4.8 15:5.3 19:6.1 20:8.8 21:11.3 25:12.0 30:12.2 | Acide éthanoïque titré par la soude : pH selon le volume versé (mL).

- L’**équivalence** est au milieu du saut : 20 mL ici, avec pH plus grand que 7 (la base formée).
- À la **demi-équivalence** (10 mL) : **pH = pKa** = 4,8.
- Un **indicateur coloré** convient si sa zone de virage contient le pH équivalent : ici la phénolphtaléine.

::: Un vinaigre à 8° ?
? On dilue 20 fois un vinaigre, on titre 10,0 mL par NaOH à 0,10 mol/L : V(éq) = 6,7 mL. Concentration du vinaigre, puis masse par litre (M = 60 g/mol) ?
0,10 × 6,7 ÷ 10,0 = 0,067
0,067 × 20 = 1,34 mol/L
1,34 × 60 ≈ 80
= 80 g/L, soit environ 8 % : conforme
:::

En **conductimétrie**, on suit la conductivité σ : la courbe est faite de deux droites, l’équivalence est leur intersection.

## Pertes de points classiques
- pH donné avec quatre décimales : deux suffisent, l’appareil ne fait pas mieux.
- « pKa grand = acide fort » : c’est l’inverse.
- Oublier le facteur de dilution à la fin.
- Écrire = pour une réaction totale, → pour un équilibre.

## Exercice sans calculatrice
Une solution a un pH de 9,2 et contient le couple NH₄⁺/NH₃ (pKa = 9,2). On ajoute quelques gouttes d’acide. Dans quel sens bougent les deux concentrations ? Le pH s’effondre-t-il ? Rédige trois phrases en utilisant le mot *tampon*.

# Proč dron letí: vztlak, hybnost a skutečná hustota vzduchu

Popis notebooku k laboratoři [Proč dron letí](https://openskylab.space/edu_viz_why_drones_fly.html). [Otevřít v Google Colab](https://colab.research.google.com/github/OpenSkyLab-space/notebooks/blob/main/why_drones_fly_hluboka_cs.ipynb) · verze 1.0 · asi 45 min · pět úkolů

## O čem notebook je

Laboratoř vysvětluje vztlak profilu, pádový úhel, teorii hybnosti rotoru a nebezpečné režimy klesání. Tady teorii hybnosti použijete na skutečné drony (DJI Mavic 3 Enterprise a Matrice 350 RTK) a na skutečnou hustotu vzduchu, kterou spočítáte z měřeného a modelovaného počasí na horách i v nížině.

## Cíl

Spočítat vztlak tenkého profilu a jeho mez, indukovanou rychlost a výkon při visení, ukázat, jak hustota vzduchu mění výdrž, a odhadnout rychlost klesání, při které hrozí vírový prstenec.

## Data

Hodinová teplota, tlak a vlhkost za posledních 92 dní z Open-Meteo pro České Budějovice, Plechý a Großglockner; hmotnost, průměr vrtulí, baterie a výdrž dronů z technických listů DJI.

Všechna data jsou otevřená a stahují se přímo v notebooku při spuštění, bez registrace a bez klíčů. Notebook je uložený bez výstupů; čísla a grafy vzniknou až při spuštění a u průběžně aktualizovaných dat se mohou mezi běhy lišit.

## Postup krok za krokem

### 1. Příprava

Načte knihovny a stáhne data.

### 2. Vztlak profilu a pád

Podle teorie tenkého profilu roste součinitel vztlaku lineárně s úhlem náběhu $\alpha$ (v radiánech):

$$
c_L = 2\pi\,(\alpha - \alpha_0), \qquad \alpha_0 \approx -2\,\frac{\text{prohnutí}}{\text{hloubka}},
$$

kde $\alpha_0$ je úhel nulového vztlaku (záporný pro prohnutý profil). Skutečný profil se ale při úhlu kolem 12–16° odtrhne a vztlak spadne. Vztlak je $L = \tfrac{1}{2}\rho v^2 S\, c_L$ (N) pro hustotu vzduchu $\rho$ (kg·m⁻³), rychlost $v$ (m/s) a plochu křídla $S$ (m²).

Parametry, které student mění:

- `camber = z_viz("camber", 0.04)`: prohnutí profilu (podíl hloubky; 0 = souměrný, 0,04 = 4 %)
- `alpha_stall = 14`: pádový úhel (°), z měření skutečných profilů zhruba 12–16°

**Úkol 1.** Proč prohnutý profil nese i při úhlu náběhu 0° a souměrný ne? Nastavte `camber = 0`. Při jakém úhlu by křídlo uneslo 2,5 kg? Proč teorie tenkého profilu nad pádovým úhlem neplatí a co se v tu chvíli děje s prouděním na horní straně? (Průběh za pádem je v grafu jen schematický.)

### 3. Dva pohledy na jednu sílu

Rotor při visení vrhá vzduch dolů. Podle teorie hybnosti je tah

$$
T = \dot m\, w, \qquad w = 2 v_i, \qquad \dot m = \rho A v_i
\quad\Rightarrow\quad v_i = \sqrt{\frac{T}{2 \rho A}},
$$

kde $v_i$ je indukovaná rychlost v disku rotoru, $w$ rychlost vzduchu daleko pod rotorem, $\dot m$ hmotnostní tok diskem a $A$ plocha disku. Tentýž tah je i rozdíl tlaků nad a pod diskem: $\Delta p = T / A$.

**Úkol 2.** Ověřte, že sloupec ṁ · 2 v_i dává stejné číslo jako tah rotoru. Proč jsou rozdíl tlaků a hybnost vrženého vzduchu dva popisy téže síly, ne dvě síly, které se sčítají? Proč má Matrice 350 větší zatížení disku a vyšší indukovanou rychlost, i když má mnohem větší vrtule?

### 4. Skutečná hustota vzduchu: nížina, hory, teplo a chlad

Ideální výkon při visení je $P = T^{3/2} / \sqrt{2 \rho A}$, tedy roste s $1/\sqrt{\rho}$. Hustotu spočítáme z tlaku, teploty a vlhkosti za posledních 92 dní. Vypsaná nadmořská výška je výška bodu modelu Open-Meteo; u štítů je nižší než skutečný vrchol (Großglockner má 3798 m n. m.).

Parametry, které student mění:

- `FM, eta = 0.60, 0.80`: účinnost rotoru (figure of merit) a účinnost motoru s regulátorem

**Úkol 3.** O kolik procent je vzduch na Großglockneru řidší než v Českých Budějovicích a o kolik procent víc výkonu potřebuje dron k visení? Ověřte, že poměr výkonů je √(ρ_České Budějovice / ρ_vrchol). Jaké FM a η by musely platit, aby odhad doby visení odpovídal údaji výrobce? Proč výrobce udává výdrž za ideálních podmínek?

**Úkol 4.** Proč velké pomalé vrtule potřebují k visení méně výkonu než malé rychlé? Vysvětlete to z P = T · v_i: kterou ze dvou veličin větší disk mění? Proč přesto nemá malý dron obří vrtule?

### 5. Klesání a vírový prstenec

Když dron klesá svisle rychlostí srovnatelnou s indukovanou rychlostí při visení v_h, vzduch, který rotor tlačí dolů, se mu vrací shora skrz disk. Podle Leishmana (2006) je oblast vírového prstence zhruba mezi 0,5 v_h a 1,5 v_h (přesná mez závisí na měření).

Parametry, které student mění:

- `site = "Plechý"`: místo (hustota = medián za 92 dní)

**Úkol 5.** Při jaké svislé rychlosti klesání hrozí vírový prstenec u Mavicu a u Matrice? Leží maximální svislá rychlost klesání od výrobce v této oblasti? Proč je bezpečnější klesat šikmo nebo s dopřednou rychlostí a proč je nebezpečné rychlé svislé klesání těsně nad zemí, kdy už není prostor na vybrání?

**Rozšíření (nepovinné).** Spolužáci mohou mít notebook pro jiná místa (Praha, Sněžka a Lomnický štít; Brno, Praděd a Gerlachovský štít; České Budějovice, Plechý a Großglockner). Porovnejte nejřidší vzduch a dobu visení Mavicu na nejvyšším místě. Proč se výška bodu modelu liší od skutečné výšky vrcholu a jak to ovlivní výsledek?

## Co je potřeba

Google účet a prohlížeč; notebook běží v Google Colab a nic se neinstaluje do počítače. Buňky se spouštějí popořadě shora dolů, odpovědi se píšou do buněk *Tvoje odpověď* pod úkoly.

## Zdroje dat a literatura

- Počasí: Open-Meteo.com (CC BY 4.0), https://open-meteo.com
- DJI Mavic 3 Enterprise (3E): vzletová hmotnost 915 g, vrtule 9453F (9,4″), baterie 77 Wh, max. doba visení 38 min, max. rychlost klesání 6 m/s; DJI Matrice 350 RTK: hmotnost s bateriemi TB65 6,47 kg, max. vzletová 9,2 kg, vrtule 21″, 2 × 263 Wh, max. rychlost klesání 5 m/s svisle a 7 m/s šikmo (technické listy DJI).
- Leishman, J. G. (2006). *Principles of Helicopter Aerodynamics*, 2. vyd. Cambridge University Press (teorie hybnosti, účinnost FM, vírový prstenec).
- Anderson, J. D. (2017). *Fundamentals of Aerodynamics*, 6. vyd. McGraw-Hill (teorie tenkého profilu).
- Hustota vlhkého vzduchu přes virtuální teplotu; tlak nasycených par Magnusovým vzorcem (WMO-No. 8, 2018).

---

Text a kód: OpenSkyLab, licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data mají licence svých poskytovatelů (viz výše).

*Materiál připravil tým OpenSkyLab s pomocí generativní AI Claude (Anthropic), která pomáhala s návrhem kódu a textu. Za obsah odpovídají autoři.*

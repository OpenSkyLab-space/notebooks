"""Popisy buněk kódu: pro každý zdroj src/<stem>.py seznam (cs, en), jeden na každou buňku kódu v pořadí.
Nástroj tools/build.py vloží popis jako buňku Markdown nad každou buňku kódu."""

NOTES = {}

PIP_RASTERIO = ("Doinstaluje knihovnu rasterio, která čte rastrová data (GeoTIFF) přímo z internetu. Ostatní knihovny už v Colabu jsou.",
                "Installs the rasterio library, which reads raster data (GeoTIFF) directly from the internet. The other libraries are already in Colab.")

SETUP_RASTERIO = ("Doinstaluje knihovnu rasterio, která čte rastrová data (GeoTIFF) přímo z internetu, a načte knihovny a fyzikální konstanty.",
                  "Installs the rasterio library, which reads raster data (GeoTIFF) directly from the internet, and loads the libraries and physical constants.")

NOTES["blackbody_radiation"] = [
    SETUP_RASTERIO,
    None,  # planck: vysvětleno vzorcem v buňce Markdown nad kódem
    None,  # planck_inv: dtto
    ("Pro každou teplotu ze seznamu `T_list` vykreslí Planckovu křivku od 0,1 do 100 µm a vypíše vlnovou délku maxima (Wienův zákon), celkový tok spočítaný integrací křivky spolu s kontrolou σT⁴ a zář na 10,9 µm. Šedě je vyznačené termální okno 8–14 µm.",
     "For each temperature in `T_list` it plots the Planck curve from 0.1 to 100 µm and prints the wavelength of the maximum (Wien's law), the total flux from integrating the curve together with the σT⁴ check, and the radiance at 10.9 µm. The thermal window 8–14 µm is shaded."),
    ("Stáhne metadata (soubor MTL) skutečné scény Landsatu 8 a z termálního pásma B10 načte jen výřez kolem zvoleného středu. Digitální čísla převede podle koeficientů z MTL na zář a pak na jasovou teplotu a vypíše jejich rozsah. Nakonec výsledek porovná s vlastní funkcí `planck_inv`.",
     "Downloads the metadata (MTL file) of a real Landsat 8 scene and reads only a window around the chosen centre from the thermal band B10. It converts the digital numbers to radiance and then to brightness temperature with the MTL coefficients and prints their ranges. Finally it checks the result against our own `planck_inv`."),
    ("Vykreslí mapu jasové teploty z předchozí buňky ve stupních Celsia. Nic nepočítá.",
     "Plots the brightness temperature map from the previous cell in degrees Celsius. It computes nothing."),
    ("Ze stejné scény načte červené a blízké infračervené pásmo, spočítá odrazivost a NDVI a z NDVI odhadne emisivitu každého pixelu (prahy Sobrina a kol.). Pak spočítá teplotu povrchu LST a vypíše, o kolik se liší od jasové teploty. Vykreslí mapy NDVI a této opravy.",
     "Reads the red and near-infrared bands of the same scene, computes reflectance and NDVI, and estimates the emissivity of each pixel from NDVI (Sobrino et al. thresholds). It then computes the land surface temperature LST and prints how much it differs from the brightness temperature. It plots maps of NDVI and of this correction."),
    ("Pro povrch o známé teplotě `T_true` spočítá, jakou jasovou teplotu by naměřil senzor při emisivitě 0,98 až 0,85, a vypíše chybu v kelvinech. Odraz okolí zde zanedbává.",
     "For a surface of known temperature `T_true` it computes the brightness temperature a sensor would measure at emissivities from 0.98 to 0.85 and prints the error in kelvin. Reflection from the surroundings is ignored here."),
    ("Pro čtyři materiály s různou emisivitou spočítá jasovou teplotu, kterou uvidí termokamera, když povrch odráží oblohu o −40, −10, +10 a +27 °C. Teplotu povrchu nastavuje parametr `T_surf` v buňce níže (může ji převzít z nastavení laboratoře).",
     "For four materials with different emissivity it computes the brightness temperature a thermal camera sees when the surface reflects a sky at −40, −10, +10 and +27 °C. The surface temperature is set by the parameter `T_surf` in the cell below (it can be taken from the lab settings)."),
    ("Modeluje pixel, ve kterém hoří jen malý podíl plochy: zář je vážený průměr požáru o teplotě `T_fire` a pozadí (medián skutečné jasové teploty výřezu). Vykreslí, o kolik se pixel ohřeje ve 3,9 a 10,9 µm, a vypíše, při jak malém podílu je pixel teplejší o 10 K.",
     "Models a pixel in which only a small fraction is burning: the radiance is a weighted mean of a fire at `T_fire` and the background (median of the real brightness temperature of the window). It plots how much the pixel warms at 3.9 and 10.9 µm and prints at how small a fraction the pixel becomes 10 K warmer."),
]

NOTES["blackbody_radiation_pro"] = [
    PIP_RASTERIO,
    ("Načte knihovny.", "Loads the libraries."),  # sloučeno do sbalené přípravy
    None,  # planck a planck_inv: vysvětleno vzorci v buňce Markdown nad kódem
    ("Pro dvě scény Landsatu 8 stáhne metadata a výřez pásem 4, 5, 10 a masky kvality QA. Spočítá NDVI, zář a jasovou teplotu B10 a podle QA označí pixely bez mraků. Na stejnou mřížku převzorkuje mapu krajinného pokryvu ESA WorldCover a vypíše čas snímku, výšku Slunce a podíl jasných pixelů.",
     "For two Landsat 8 scenes it downloads the metadata and a window of bands 4, 5, 10 and the QA quality mask. It computes NDVI, radiance and B10 brightness temperature and marks cloud-free pixels from QA. It resamples the ESA WorldCover land cover map onto the same grid and prints the acquisition time, sun elevation and share of clear pixels."),
    ("Odhadne emisivitu z NDVI (vodu podle WorldCoveru) a řeší rovnici přenosu záření pro teplotu povrchu, jednou jen s emisivitou a jednou i s atmosférou (parametry `TAU`, `L_UP`, `L_DOWN`). Vypíše, jak medián teploty závisí na propustnosti τ, a ukáže tabulku mediánů pro třídy pokryvu.",
     "Estimates emissivity from NDVI (water from WorldCover) and solves the radiative transfer equation for surface temperature, once with emissivity only and once with the atmosphere as well (parameters `TAU`, `L_UP`, `L_DOWN`). It prints how the median temperature depends on the transmittance τ and shows a table of medians per land cover class."),
    ("Vykreslí mapy teploty povrchu pro obě scény a spočítá mediány pro les, louky, pole, zástavbu a vodu. Z nich spočítá povrchový tepelný ostrov jako rozdíl zástavby a polí a zástavby a lesa.",
     "Plots surface temperature maps for both scenes and computes medians for forest, meadow, cropland, built-up area and water. From them it computes the surface heat island as the difference between built-up area and cropland and between built-up area and forest."),
    ("Pro louky a pole vykreslí teplotu povrchu proti NDVI. V každé z `NBINS` tříd NDVI najde nejteplejší pixely, proloží jimi suchou hranu a mokrou hranu vezme jako 1. percentil teploty. Z obou hran spočítá index sucha TVDI, vykreslí jeho mapy a ukáže mediány pro louky a pole. Do grafu teploty proti NDVI kreslí jen náhodný vzorek nejvýše 20 000 pixelů bez opakování (semínko 0); hrany i TVDI počítá ze všech pixelů.",
     "For meadows and cropland it plots surface temperature against NDVI. In each of `NBINS` NDVI classes it finds the warmest pixels, fits the dry edge through them and takes the wet edge as the 1st percentile of temperature. From both edges it computes the TVDI dryness index, plots its maps and shows the medians for meadows and cropland. The temperature–NDVI plot shows only a random sample of at most 20,000 pixels drawn without replacement (seed 0); the edges and TVDI use all pixels."),
]

NOTES["dn_to_reflectance"] = [
    PIP_RASTERIO,
    ("Pro letní a zimní scénu Landsatu 8 stáhne metadata (MTL) a ze všech sedmi optických pásem a masky kvality načte jen čtvercový výřez. Z masky určí pixely bez mraků a stínů a vypíše výšku Slunce, vzdálenost Země–Slunce a podíl jasných pixelů.",
     "For a summer and a winter Landsat 8 scene it downloads the metadata (MTL) and reads only a square window from all seven optical bands and the quality mask. From the mask it selects pixels without clouds and shadows and prints the sun elevation, the Earth–Sun distance and the share of clear pixels."),
    ("Podle koeficientů z MTL převede digitální čísla každého pásma na zář a na odrazivost nad atmosférou (TOA) s opravou na výšku Slunce. Ukáže tabulku mediánů DN, záře a odrazivosti v létě a v zimě a jejich poměry.",
     "Using the MTL coefficients it converts the digital numbers of each band to radiance and to top-of-atmosphere (TOA) reflectance corrected for sun elevation. It shows a table of median DN, radiance and reflectance in summer and winter and their ratios."),
    ("Stáhne z katalogu Element 84 scénu Sentinelu-2 L2A s odrazivostí na povrchu (BOA) a jejích sedm pásem a mapu tříd SCL převzorkuje na mřížku Landsatu (průměrem do pixelu 30 m). Vybere pixely, kde jsou obě data platná, a vykreslí vedle sebe barevný snímek TOA z Landsatu a BOA ze Sentinelu-2 se stejným roztažením barev.",
     "Downloads a Sentinel-2 L2A scene with surface (BOA) reflectance from the Element 84 catalogue and resamples its seven bands and the SCL class map to the Landsat grid (averaging into 30 m pixels). It selects pixels where both datasets are valid and plots the Landsat TOA and Sentinel-2 BOA colour images side by side with the same colour stretch."),
    ("Vodu najde podle indexu NDWI ze Sentinelu-2 a třídy voda v SCL. Pro každé pásmo ukáže medián odrazivosti TOA a BOA nad vodou a jejich rozdíl, tedy příspěvek atmosféry.",
     "Finds water from the Sentinel-2 NDWI index and the water class in SCL. For each band it shows the median TOA and BOA reflectance over water and their difference, i.e. the contribution of the atmosphere."),
    ("Metoda tmavého objektu: v každém pásmu vezme odrazivost TOA na percentilu `pct` jako tmavý objekt a od celé scény odečte její rozdíl proti předpokládané odrazivosti `rho_dark`. Ukáže chybu (RMSE) původních dat a opravených dat proti Sentinelu-2 a průměrnou odchylku (bias).",
     "Dark object subtraction: in each band it takes the TOA reflectance at percentile `pct` as the dark object and subtracts its difference from the assumed reflectance `rho_dark` from the whole scene. It shows the error (RMSE) of the original and corrected data against Sentinel-2 and the mean deviation (bias)."),
    None,  # 6.1: vysvětleno v buňce Markdown nad kódem
    None,  # 6.2
    None,  # 6.3
]

NOTES["dn_to_reflectance_pro"] = [
    PIP_RASTERIO,
    ("Načte knihovny. Nic nestahuje.",
     "Loads the libraries. It downloads nothing."),
    ("Pro dvě scény Landsatu 8 s různou výškou Slunce (léto a podzim) načte výřez šesti optických pásem v horách, převede je na odrazivost TOA a podle masky kvality vybere jasné pixely. Na stejnou mřížku převzorkuje model terénu Copernicus DEM a mapu pokryvu WorldCover a vypíše výšku a azimut Slunce, rozsah výšek a podíl lesa.",
     "For two Landsat 8 scenes with different sun elevation (summer and autumn) it reads a window of six optical bands in the mountains, converts them to TOA reflectance and selects clear pixels from the quality mask. It resamples the Copernicus DEM terrain model and the WorldCover land cover map onto the same grid and prints the sun elevation and azimuth, the elevation range and the share of forest."),
    ("Z modelu terénu spočítá sklon a orientaci každého pixelu a z polohy Slunce cos i, tedy jak přímo Slunce na svah svítí. Vykreslí model terénu a mapy cos i pro obě scény a vypíše jejich rozsah a podíl pixelů ve vlastním stínu.",
     "From the terrain model it computes the slope and aspect of each pixel and, from the sun position, cos i, i.e. how directly the sun shines on the slope. It plots the terrain model and the cos i maps for both scenes and prints their range and the share of pixels in self-shadow."),
    ("Pro lesní pixely na svazích vykreslí odrazivost proti cos i a v každém pásmu a období proloží přímku ρ = m · cos i + b. Ukáže tabulku s korelací, sklonem, posunem a poměrem C = b/m, který potřebuje C-korekce. Do grafu kreslí jen 5000 lesních pixelů vylosovaných bez opakování (semínko 0); přímky prokládá všemi lesními pixely.",
     "For forest pixels on slopes it plots reflectance against cos i and fits a line ρ = m · cos i + b in each band and season. It shows a table with the correlation, slope, offset and the ratio C = b/m that the C-correction needs. The plot shows only 5,000 forest pixels drawn without replacement (seed 0); the lines are fitted to all forest pixels."),
    ("Definuje pět topografických korekcí (žádná, kosinová, C, Minnaertova, SCS+C) a použije je na lesní pixely s cos i nad `COSI_MIN`. Pro každé pásmo, období a metodu ukáže zbylou korelaci s cos i, rozptyl odrazivosti a poměr jižních a severních strmých svahů.",
     "Defines five topographic corrections (none, cosine, C, Minnaert, SCS+C) and applies them to forest pixels with cos i above `COSI_MIN`. For each band, season and method it shows the remaining correlation with cos i, the spread of reflectance and the ratio of steep south- and north-facing slopes."),
    ("Vykreslí mapu zvoleného pásma a období bez korekce, s kosinovou korekcí a s SCS+C. Pak spočítá NDVI a vypíše, jak v lese koreluje s cos i NIR, červená a NDVI v obou obdobích.",
     "Plots a map of the chosen band and season without correction, with the cosine correction and with SCS+C. It then computes NDVI and prints how NIR, red and NDVI correlate with cos i in the forest in both seasons."),
]

OM_HELPER = ("Načte knihovny a definuje funkci `open_meteo`, která se ptá služby Open-Meteo na počasí. Když služba neodpoví nebo je přetížená, zkusí to funkce několikrát znovu s rostoucí pauzou. Nic zatím nestahuje.",
             "Loads the libraries and defines the function `open_meteo`, which queries the Open-Meteo weather service. If the service does not answer or is overloaded, the function retries several times with a growing pause. Nothing is downloaded yet.")

NOTES["drone_weather"] = [
    OM_HELPER,
    ("Stáhne z aviationweather.gov skutečné zprávy METAR za posledních 24 hodin pro letiště ze seznamu `STATIONS` (a pro letiště z laboratoře, pokud tam chybí) a poslední předpověď TAF. Vypíše několik nejnovějších zpráv a TAF.",
     "Downloads the real METAR reports of the last 24 hours from aviationweather.gov for the airports in `STATIONS` (and for the airport from the lab, if it is missing) and the latest TAF forecast. It prints a few of the newest reports and the TAF."),
    ("Definuje vlastní dekodér zprávy METAR založený na regulárních výrazech: vytáhne stanici, čas, vítr a nárazy (převede je na m/s), dohlednost, jevy, oblačnost a nejnižší základnu BKN/OVC, teplotu a rosný bod. Dekóduje všechny zprávy, dopočítá relativní vlhkost a odhad základny 125 m · (T − Td) a ukáže prvních 12 řádků tabulky.",
     "Defines our own METAR decoder based on regular expressions: it extracts the station, time, wind and gusts (converted to m/s), visibility, weather, cloud layers and the lowest BKN/OVC base, temperature and dew point. It decodes all reports, adds relative humidity and the cloud-base estimate 125 m · (T − Td) and shows the first 12 rows of the table."),
    ("U zpráv s oblačností BKN nebo OVC vykreslí odhad základny 125 m · (T − Td) proti skutečně nahlášené základně. Tečkovaná čára značí dokonalou shodu.",
     "For reports with BKN or OVC cloud it plots the cloud-base estimate 125 m · (T − Td) against the reported base. The dotted line marks a perfect match."),
    ("Logaritmickým profilem přenese vítr naměřený na letišti v 10 m do výšky promíchání a odtud dolů nad čtyři typy terénu s jinou drsností. Výchozí vítr `u10` je poslední METAR ze zvoleného letiště. Vykreslí profily větru do 150 m a vypíše vítr ve 30 a 100 m.",
     "With a logarithmic profile it carries the wind measured at the airport at 10 m up to the blending height and from there down over four terrain types with different roughness. The default wind `u10` is the latest METAR from the chosen airport. It plots wind profiles up to 150 m and prints the wind at 30 and 100 m."),
    ("Stáhne z Open-Meteo hodinovou předpověď na dva dny pro místo letu a spočítá poměr modelového větru v 80 a 10 m. Vypíše ho vedle poměru z našeho profilu nad polem a nad předměstím.",
     "Downloads a two-day hourly forecast from Open-Meteo for the flight site and computes the ratio of model wind at 80 and 10 m. It prints it next to the ratio from our profile over a field and over suburbs."),
    ("Spočítá dobu letu tam po větru a zpět proti větru pro rychlost dronu `V` a vzdálenost `D` při větru od 0 do 11,5 m/s a vykreslí ji. Vypíše dobu bez větru a vítr, při kterém se doba zdvojnásobí.",
     "Computes the time to fly out with the wind and back against it for drone speed `V` and distance `D` at winds from 0 to 11.5 m/s and plots it. It prints the time without wind and the wind at which the time doubles."),
    ("Pro každou hodinu předpovědi z předchozí buňky porovná vítr ve 120 m a odhad nárazů s limitem dronu `limit` a zkontroluje srážky, dohlednost a riziko námrazy. Ukáže barevnou tabulku s verdiktem ok / pozor / NELETĚT.",
     "For each hour of the forecast from the earlier cell it compares the wind at 120 m and the gust estimate with the drone limit `limit` and checks precipitation, visibility and icing risk. It shows a coloured table with the verdict ok / caution / DO NOT FLY."),
]

NOTES["drone_weather_pro"] = [
    OM_HELPER,
    ("Stáhne zprávy METAR za posledních 7 dní pro letiště z `AIRPORTS` (každé zvlášť) a dekóduje vítr, nárazy, teplotu, rosný bod, dohlednost, základnu oblačnosti a srážky. Ke dni v měsíci doplní měsíc a rok, ponechá jednu zprávu na hodinu a ukáže souhrn pro každé letiště.",
     "Downloads the METAR reports of the last 7 days for the airports in `AIRPORTS` (each separately) and decodes wind, gusts, temperature, dew point, visibility, cloud base and precipitation. It adds month and year to the day of month, keeps one report per hour and shows a summary for each airport."),
    ("Stáhne z Open-Meteo hodinová modelová data za stejných 7 dní pro souřadnice letišť a spáruje je se zprávami podle hodiny. Pro každé letiště spočítá odchylku, RMSE a korelaci větru a odchylku teploty a rosného bodu. Vykreslí průběh větru z METAR a z modelu pro první letiště.",
     "Downloads hourly model data for the same 7 days from Open-Meteo for the airport coordinates and pairs them with the reports by hour. For each airport it computes the bias, RMSE and correlation of wind and the bias of temperature and dew point. It plots the wind from METAR and from the model for the first airport."),
    ("Stáhne z Open-Meteo hodinová data za 92 dní pro místo letu `LAT, LON`. Pro každou hodinu spočítá exponent profilu větru α z větru v 10 a 120 m a rozdíl teplot mezi 120 a 2 m, podle kterého hodinu zařadí do třídy stability. Vykreslí denní chod obou veličin a jejich vztah a ukáže mediány pro třídy stability.",
     "Downloads 92 days of hourly data from Open-Meteo for the flight site `LAT, LON`. For each hour it computes the wind profile exponent α from the wind at 10 and 120 m and the temperature difference between 120 and 2 m, which it uses to assign the hour to a stability class. It plots the daily course of both quantities and their relation and shows the medians per stability class."),
    ("Pro každou z těchto hodin vyhodnotí, zda splňuje limity větru a nárazů ve 120 m (nárazy odhadne podle `GUSTS`), srážky, dohlednost a riziko námrazy. Vypíše podíl denních hodin, kdy byla jednotlivá podmínka splněna, a vykreslí jejich denní chod.",
     "For each of these hours it checks the limits for wind and gusts at 120 m (gusts estimated according to `GUSTS`), precipitation, visibility and icing risk. It prints the share of daytime hours in which each condition was met and plots their daily course."),
]

NOTES["eu_rules"] = [
    ("Doinstaluje knihovny shapely (geometrie), pyproj (převody souřadnic) a rasterio (rastry).",
     "Installs the libraries shapely (geometry), pyproj (coordinate transformations) and rasterio (rasters)."),
    ("Stáhne stránku zeměpisných zón UAS z AIM ŘLP, vytáhne z ní seznam souborů GeoJSON s popisem, velikostí a vydáním a ukáže aktuálně platné zóny.",
     "Downloads the UAS geographical zones page from the ŘLP AIM, extracts the list of GeoJSON files with description, size and edition, and shows the zones currently in force."),
    ("Stáhne všechny aktuální vrstvy zón do velikosti `MAX_MB` (kromě gridových sítí) a pro každé místo ze `SITES` zjistí, do kterých polygonů padá. Ukáže tabulku zón se svislými hranicemi a vypíše, které velké vrstvy se nestáhly.",
     "Downloads all current zone layers up to `MAX_MB` in size (except the grids) and for each place in `SITES` finds which polygons it falls into. It shows a table of zones with their vertical limits and prints which large layers were not downloaded."),
    ("Definuje `cuzk_raster`, který stáhne výřez modelu terénu ČÚZK DMR 5G, a z něj zjistí nadmořskou výšku terénu v každém místě letu. Svislé hranice zón (GND, ft/m AMSL, AGL, FL) převede na metry nad terénem a pro výšku letu `FLIGHT_AGL` (může přijít z laboratoře) vypíše, zda let do zóny zasahuje. Nakonec ukáže, jaké svislé hranice mají letecké prostory LKR320A.",
     "Defines `cuzk_raster`, which downloads a window of the ČÚZK DMR 5G terrain model, and uses it to find the terrain elevation at each flight site. It converts the vertical limits of the zones (GND, ft/m AMSL, AGL, FL) to metres above ground and, for the flight height `FLIGHT_AGL` (it can come from the lab), prints whether the flight enters the zone. Finally it shows the vertical limits of the LKR320A airspaces."),
    ("Stáhne gridovou síť ŘLP kolem letiště a vykreslí buňky v okolí `CENTER` barvou podle povolené výšky nad terénem, s místy letu jako trojúhelníky. Pro každé místo vypíše povolenou výšku, nebo že leží mimo síť.",
     "Downloads the ŘLP grid around the airport and plots the cells around `CENTER` coloured by the permitted height above ground, with the flight sites as triangles. For each site it prints the permitted height, or that it lies outside the grid."),
    ("Kolem místa `SITE` vytvoří čtverec letu o polovině strany `HALF_M` v metrech (UTM 33N) a spočítá, jaký podíl jeho plochy leží v jednotlivých zónách a buňkách gridové sítě.",
     "Builds a flight square with half-side `HALF_M` in metres (UTM 33N) around `SITE` and computes what share of its area lies in each zone and grid cell."),
    ("Pokud ŘLP zveřejňuje budoucí vydání některé vrstvy, stáhne je i s aktuálním vydáním a porovná je: počet zón, celkovou plochu, plochu, která přibude a ubude, a nové a zrušené identifikátory zón.",
     "If ŘLP publishes a future edition of a layer, it downloads it together with the current edition and compares them: the number of zones, the total area, the area added and removed, and the new and withdrawn zone identifiers."),
]

NOTES["eu_rules_pro"] = [
    NOTES["eu_rules"][0],
    ("Načte knihovny a definuje `cuzk_raster`, který stáhne výřez rastru ČÚZK (model terénu DMR 5G nebo povrchu DMP 1G) jako pole výšek. Nic zatím nestahuje.",
     "Loads the libraries and defines `cuzk_raster`, which downloads a window of a ČÚZK raster (DMR 5G terrain or DMP 1G surface model) as an array of elevations. Nothing is downloaded yet."),
    ("Stáhne ze stránky AIM ŘLP seznam aktuálních zeměpisných zón UAS a pak všechny vrstvy do velikosti `MAX_MB` a vždy obě gridové sítě (GRID_CTR, GRID_ATZ). U každého prvku si uloží geometrii, identifikátor, svislé hranice a datum platnosti. Trvá asi minutu.",
     "Downloads the list of current UAS geographical zones from the ŘLP AIM page and then all layers up to `MAX_MB` and always both grids (GRID_CTR, GRID_ATZ). For each feature it keeps the geometry, identifier, vertical limits and effective date. It takes about a minute."),
    ("Pro každou kombinaci vrstvy a svislých hranic převede dolní hranici na nadmořskou výšku (nebo ji ponechá u země či nad terénem) a porovná ji s výškou letu `DRONE_AGL` nad nejnižším a nejvyšším bodem ČR. Vypíše, zda se zóna dronu týká všude, nikde, nebo jen nad určitou výškou terénu, a kolik prvků začíná u země a kolik výš.",
     "For each combination of layer and vertical limits it converts the lower limit to an altitude above sea level (or keeps it at ground level or above ground) and compares it with the flight height `DRONE_AGL` above the lowest and highest point of Czechia. It prints whether the zone concerns the drone everywhere, nowhere or only above a certain terrain elevation, and how many features start at the ground and how many higher up."),
    ("Území `BBOX` navzorkuje po 7,5″ a v každém bodě zjistí z obou gridových sítí povolenou výšku nad terénem a počet překrývajících se zón od země. Vypíše podíl území podle povolené výšky a vykreslí obě mapy.",
     "Samples the area `BBOX` every 7.5″ and at each point finds the permitted height above ground from both grids and the number of overlapping zones starting at the ground. It prints the share of the area by permitted height and plots both maps."),
    ("Stáhne zprávy METAR za posledních 7 dní z letiště `STATION` a z QNH a teploty spočítá skutečnou nadmořskou výšku letových hladin `FLS` pro každou zprávu. Vykreslí její průběh a vypíše nejmenší a největší hodnotu a rozpětí.",
     "Downloads the METAR reports of the last 7 days from airport `STATION` and from QNH and temperature computes the true altitude of the flight levels `FLS` for each report. It plots how it varies and prints the minimum, maximum and range."),
    ("Seskupí všechny stažené prvky podle data platnosti a pro každé datum zjistí, zda je to datum cyklu AIRAC (28 dní od referenčního data), a pokud ano, jeho číslo. Vypíše tabulku a příští datum AIRAC.",
     "Groups all downloaded features by effective date and for each date determines whether it is an AIRAC cycle date (28 days from the reference date) and, if so, its number. It prints the table and the next AIRAC date."),
    ("Na přímce z bodu `A` do bodu `B` navzorkuje terén z DMR 5G po 25 m. Pro každou zónu, kterou přímka protíná, vykreslí její dolní a horní hranici jako nadmořskou výšku, k tomu terén, povolenou výšku z gridových sítí a výšku letu `FLIGHT_AGL` (může přijít z laboratoře). Vypíše, na jaké části profilu je let v této výšce podle sítí možný.",
     "Along the line from `A` to `B` it samples the DMR 5G terrain every 25 m. For each zone the line crosses it plots the lower and upper limit as altitude, together with the terrain, the permitted height from the grids and the flight height `FLIGHT_AGL` (it can come from the lab). It prints on what share of the profile a flight at that height is possible according to the grids."),
]

CUZK_OM_HELPERS_CS = "definuje `cuzk_raster`, který stáhne výřez rastru ČÚZK (model terénu DMR 5G nebo povrchu DMP 1G) jako pole výšek, a `open_meteo`, který se ptá na počasí a při chybě to zkusí znovu"
CUZK_OM_HELPERS_EN = "defines `cuzk_raster`, which downloads a window of a ČÚZK raster (DMR 5G terrain or DMP 1G surface model) as an array of elevations, and `open_meteo`, which queries the weather and retries after an error"

NOTES["flight_planner"] = [
    PIP_RASTERIO,
    ("Uloží parametry čtyř kamer: rozměry čipu, počet pixelů, ohniskovou vzdálenost a nejkratší interval mezi snímky.",
     "Stores the parameters of four cameras: sensor size, pixel count, focal length and the shortest interval between photos."),
    ("Pro cílové GSD `gsd_target` spočítá u každé kamery velikost pixelu na čipu, potřebnou výšku letu a velikost záběru na zemi. Ukáže tabulku.",
     "For the target GSD `gsd_target` it computes, for each camera, the pixel size on the sensor, the required flight height and the image footprint on the ground. It shows a table."),
    ("Stáhne z ČÚZK model terénu DMR 5G v buňce 2 m pro území 1200 × 800 m, určí výšku místa vzletu na západním okraji a vykreslí terén s vrstevnicemi po 10 m.",
     "Downloads the ČÚZK DMR 5G terrain model with a 2 m cell for a 1200 × 800 m area, determines the take-off elevation on the western edge and plots the terrain with 10 m contours."),
    ("Pro zvolenou kameru, výšku, překryvy a rychlost (mohou přijít z laboratoře) spočítá GSD, vzdálenost mezi snímky (bázi), rozestup linek, počet linek a snímků, interval mezi snímky a čas letu. Upozorní, pokud kamera interval nestihne.",
     "For the chosen camera, height, overlaps and speed (they can come from the lab) it computes the GSD, the distance between photos (base), the line spacing, the number of lines and photos, the photo interval and the flight time. It warns if the camera cannot keep up with the interval."),
    ("Pro každou buňku terénu spočítá výšku nad zemí, GSD a skutečný podélný a příčný překryv, buď při stálé výšce nad místem vzletu, nebo při sledování terénu (`follow`). Vypíše jejich rozsah a podíl území výš než 120 m nad terénem a vykreslí tři mapy.",
     "For each terrain cell it computes the height above ground, the GSD and the actual forward and side overlap, either at a constant height above the take-off point or when following the terrain (`follow`). It prints their ranges and the share of the area more than 120 m above ground and plots three maps."),
    ("Stáhne z Open-Meteo dnešní hodinovou předpověď větru v 10, 80 a 120 m, směru větru v 80 m a nárazů pro území a vypíše hodiny od 6 do 19.",
     "Downloads today's hourly forecast from Open-Meteo for the area: wind at 10, 80 and 120 m, wind direction at 80 m and gusts, and prints the hours from 6 to 19."),
    ("Pro zvolenou hodinu rozloží vítr v 80 m na složku podél linek a napříč nimi a spočítá rychlost vůči zemi na lince na východ a na západ. Z ní a z expozice `t_exp` a doby vyčtení čipu `t_read` (mohou přijít z laboratoře) vypíše rozmazání a zkosení v pixelech.",
     "For the chosen hour it splits the wind at 80 m into components along and across the lines and computes the ground speed on the eastbound and westbound line. From it and the exposure `t_exp` and sensor readout time `t_read` (they can come from the lab) it prints the motion blur and the rolling-shutter skew in pixels."),
    ("Odhadne energii na misi z průměrného výkonu dronu a na návrat z nejvzdálenějšího rohu území proti větru. Porovná jejich součet s využitelnou energií baterie po započtení teploty a rezervy a vypíše, zda baterie stačí.",
     "Estimates the energy for the mission from the drone's average power and for the return from the farthest corner of the area against the wind. It compares their sum with the usable battery energy after temperature and reserve and prints whether the battery is enough."),
]

NOTES["flight_planner_pro"] = [
    PIP_RASTERIO,
    ("Načte knihovny a " + CUZK_OM_HELPERS_CS + ". Nic zatím nestahuje.",
     "Loads the libraries and " + CUZK_OM_HELPERS_EN + ". Nothing is downloaded yet."),
    ("Stáhne z ČÚZK model terénu DMR 5G a model povrchu DMP 1G pro území kolem `LON, LAT` a jejich rozdílem získá výšku vegetace a budov. Vypíše výšky terénu, povrchu a místa vzletu a podíl území s vegetací nebo budovami nad 2 m a obě mapy vykreslí.",
     "Downloads the ČÚZK DMR 5G terrain model and DMP 1G surface model for the area around `LON, LAT` and takes their difference as the height of vegetation and buildings. It prints the elevations of the terrain, surface and take-off point and the share of the area with vegetation or buildings above 2 m, and plots both maps."),
    ("Pro kameru Mavic 3E, výšku `H0`, překryvy a rychlost spočítá GSD, bázi, rozestup a polohu linek a snímků. Definuje funkci `altitude`, která vrací výšku dronu podél linky ve třech režimech: stálá výška, sledování terénu, nebo sledování povrchu s vyhlazením `SMOOTH`. Vypíše parametry plánu.",
     "For the Mavic 3E camera, height `H0`, overlaps and speed it computes the GSD, base, line spacing and the positions of lines and photos. It defines the function `altitude`, which returns the drone height along a line in three modes: constant height, terrain following, or surface following with smoothing `SMOOTH`. It prints the plan parameters."),
    ("Pro každý režim a každý snímek spočítá, které buňky povrchu leží v záběru kamery (záběr závisí na výšce kamery nad povrchem), a sečte, na kolika snímcích je každý bod vidět. Vykreslí mapy pokrytí a ukáže tabulku s mediánem snímků na bod, podílem málo pokrytých bodů, rozsahem GSD a nejmenším odstupem od povrchu. Výpočet trvá desítky sekund.",
     "For each mode and each photo it works out which surface cells lie in the camera footprint (the footprint depends on the camera height above the surface) and counts on how many photos each point appears. It plots the coverage maps and shows a table with the median photos per point, the share of poorly covered points, the GSD range and the smallest clearance above the surface. The computation takes tens of seconds."),
    ("Pro sledování terénu a povrchu a čtyři délky vyhlazení spočítá svislou rychlost dronu podél linek a porovná ji s limity `V_UP`, `V_DOWN`. Ukáže největší stoupání, podíl úseků nad limitem, rychlost, při které by dron stačil, a o kolik kvůli vyhlazení letí výš.",
     "For terrain and surface following and four smoothing lengths it computes the drone's vertical speed along the lines and compares it with the limits `V_UP`, `V_DOWN`. It shows the largest climb rate, the share of segments over the limit, the speed at which the drone would keep up, and how much higher it flies because of the smoothing."),
    ("Stáhne z Open-Meteo dnešní předpověď větru v 80 m a vezme hodinu s nejsilnějším větrem mezi 6 a 20 h. Pro azimuty linek od 0° do 165° naplánuje linky přes celé území a spočítá čas mise s nadržováním proti bočnímu větru a otočkami a potřebnou energii. Ukáže tabulku.",
     "Downloads today's wind forecast at 80 m from Open-Meteo and takes the windiest hour between 6 and 20 h. For line azimuths from 0° to 165° it plans lines over the whole area and computes the mission time, with crabbing into the crosswind and turns, and the energy needed. It shows a table."),
    ("Linky pod azimutem `AZ` rozdělí na lety: další linku přidá jen tehdy, když po ní zbude energie na návrat k místu vzletu `HOME`. Vypíše počet letů a energii každého z nich a vykreslí lety barevně nad terénem se šipkou větru.",
     "Splits the lines at azimuth `AZ` into flights: it adds the next line only if enough energy remains afterwards to return to the take-off point `HOME`. It prints the number of flights and the energy of each and plots the flights in colour over the terrain with a wind arrow."),
]

NOTES["gcp_accuracy"] = [
    ("Doinstaluje knihovnu pyproj pro převody mezi souřadnicovými systémy.",
     "Installs the pyproj library for transformations between coordinate systems."),
    ("Stáhne z mapové služby ČÚZK zhušťovací body bodového pole ve čtverci kolem `CX, CY` s jejich souřadnicemi v S-JTSK, nadmořskou výškou v Bpv a souřadnicemi a elipsoidickou výškou v ETRS89. Polohy z ETRS89 převede do UTM 33N jako „měření“, S-JTSK slouží jako „skutečnost“. Vypíše počet bodů a ukáže prvních pět.",
     "Downloads the densification points of the geodetic control network from the ČÚZK map service in a square around `CX, CY`, with their S-JTSK coordinates, Bpv normal height and ETRS89 coordinates and ellipsoidal height. It converts the ETRS89 positions to UTM 33N as the “measurement” and uses S-JTSK as the “truth”. It prints the number of points and shows the first five."),
    ("Definuje odhad transformace nejmenšími čtverci (Helmertova, afinní, polynom 2. stupně) a pět rozmístění vlícovacích bodů. Pro rozmístění `LAYOUT` odhadne Helmertovu transformaci z vlícovacích bodů, použije ji na všechny body a vypíše RMSE na vlícovacích a na kontrolních bodech. Vykreslí odchylky kontrolních bodů jako šipky.",
     "Defines least-squares estimation of a transformation (Helmert, affine, 2nd-degree polynomial) and five layouts of ground control points. For the layout `LAYOUT` it estimates the Helmert transformation from the control points, applies it to all points and prints the RMSE at the control points and at the check points. It plots the check-point residuals as arrows."),
    ("Pro všech pět rozmístění spočítá polohovou RMSE na vlícovacích a kontrolních bodech a výškovou RMSE, když se výšková anomálie ζ odhadne z vlícovacích bodů jako konstanta a jako rovina. Vypíše tabulku a rozsah ζ a vykreslí ζ na bodech.",
     "For all five layouts it computes the horizontal RMSE at the control and check points and the vertical RMSE when the height anomaly ζ is estimated from the control points as a constant and as a plane. It prints the table and the range of ζ and plots ζ at the points."),
    ("Pro rozmístění `LAYOUT_N` mnohokrát náhodně vybere 5, 12 a 30 kontrolních bodů a z každého výběru spočítá RMSE. Vykreslí histogramy těchto odhadů a vypíše jejich 5. percentil, medián a 95. percentil. Kontrolní body losuje bez opakování z bodů, které nejsou vlícovací, `DRAWS`krát pro každý počet (semínko 1).",
     "For the layout `LAYOUT_N` it repeatedly draws 5, 12 and 30 random check points and computes the RMSE from each draw. It plots histograms of these estimates and prints their 5th percentile, median and 95th percentile. The check points are drawn without replacement from the points that are not control points, `DRAWS` times for each number (seed 1)."),
    ("Pro tři typy transformace a různé počty náhodně vybraných vlícovacích bodů spočítá RMSE na zbylých kontrolních bodech, pro každý počet `REPEAT`krát. Vypíše medián a 90. percentil a medián vykreslí v logaritmickém měřítku. Vlícovací body losuje bez opakování a zbylé body použije jako kontrolní. Generátor pokračuje z předchozí buňky, takže po jejím novém spuštění spusťte znovu i tuto.",
     "For three transformation types and various numbers of randomly drawn control points it computes the RMSE at the remaining check points, `REPEAT` times for each number. It prints the median and 90th percentile and plots the median on a logarithmic scale. The control points are drawn without replacement and the remaining points serve as check points. The generator continues from the previous cell, so after rerunning that cell, rerun this one too."),
]

NOTES["gnss_sky"] = [
    PIP_RASTERIO,
    ("Stáhne z archivu IGS (BKG) denní soubor vysílaných efemerid RINEX za den `DAY` a ručně ho rozparsuje. Ponechá jen zprávy GPS, Galilea, GLONASS a BeiDou, podle kterých je družice zdravá, a vypíše počet družic a zpráv každého systému.",
     "Downloads the daily RINEX broadcast ephemeris file for day `DAY` from the IGS archive (BKG) and parses it by hand. It keeps only GPS, Galileo, GLONASS and BeiDou messages that mark the satellite as healthy and prints the number of satellites and messages per system."),
    ("Definuje výpočet polohy družice z efemeridy: pro GPS, Galileo a BeiDou z keplerovských prvků s opravami (včetně geostacionárních družic BeiDou), pro GLONASS numerickou integrací pohybu metodou Runge–Kutta. Funkce `sat_pos` vybere nejbližší platnou efemeridu. Pro hodinu `HOUR` spočítá polohu každé družice ze dvou efemerid vzdálených o `RANK` a ukáže pro každý systém výšku drah a rozdíl poloh.",
     "Defines the computation of a satellite position from the ephemeris: for GPS, Galileo and BeiDou from Keplerian elements with corrections (including BeiDou geostationary satellites), for GLONASS by numerical integration of the motion with the Runge–Kutta method. The function `sat_pos` picks the nearest valid ephemeris. For hour `HOUR` it computes each satellite's position from two ephemerides `RANK` apart and shows, per system, the orbit radius and the difference between the positions."),
    ("Převede polohy družic do azimutu a elevace nad místem `LAT, LON` a v čase `T_SKY` vybere družice nad elevační maskou `mask` (může přijít z laboratoře). Vypíše jejich počet podle systému a vykreslí polární graf oblohy, kde střed je zenit.",
     "Converts the satellite positions to azimuth and elevation above the site `LAT, LON` and, at time `T_SKY`, selects the satellites above the elevation mask `mask` (it can come from the lab). It prints their number per system and plots a polar sky chart with the zenith at the centre."),
    ("Definuje výpočet HDOP, VDOP a PDOP z geometrie viditelných družic (s vlastním posunem hodin pro každý systém) a funkci `day_series`, která ho počítá po 10 minutách celý den. Vykreslí DOP a počet družic pro všechny čtyři systémy a jen pro GPS a vypíše minimum, medián a maximum.",
     "Defines the computation of HDOP, VDOP and PDOP from the geometry of visible satellites (with a separate clock offset per system) and the function `day_series`, which computes it every 10 minutes over the whole day. It plots DOP and the number of satellites for all four systems and for GPS only and prints the minimum, median and maximum."),
    ("Simuluje okraj lesa do výšky `forest_el` nad obzorem na jižní, nebo na severní polovině oblohy a ukáže denní medián DOP a počtu družic proti volné obloze.",
     "Simulates a forest edge up to `forest_el` above the horizon on the southern or northern half of the sky and shows the daily median of DOP and the number of satellites compared with an open sky."),
    ("Stáhne z ČÚZK model terénu DMR 5G v okruhu 2,5 km kolem bodu v údolí a v každém azimutu po 2° spočítá výšku horizontu. S tímto horizontem spočítá DOP během dne, vykreslí horizont a PDOP v údolí proti volné obloze a vypíše, kolik hodin je PDOP pod 3 s aspoň 10 družicemi.",
     "Downloads the ČÚZK DMR 5G terrain model within 2.5 km of a point in the valley and computes the horizon elevation every 2° of azimuth. With this horizon it computes DOP over the day, plots the horizon and the PDOP in the valley against the open sky and prints how many hours have PDOP below 3 with at least 10 satellites."),
    ("Stáhne z mapové služby ČÚZK seznam referenčních stanic CZEPOS, spočítá jejich vzdálenost od místa a odhad přesnosti RTK 1 cm + 1 ppm. Ukáže pět nejbližších stanic.",
     "Downloads the list of CZEPOS reference stations from the ČÚZK map service, computes their distance from the site and the RTK accuracy estimate 1 cm + 1 ppm. It shows the five nearest stations."),
    ("Stáhne z ČÚZK zhušťovací body bodového pole v okolí místa, které mají elipsoidickou výšku i nadmořskou výšku v Bpv, a spočítá jejich rozdíl, výškovou anomálii ζ. Vypíše její rozsah a průměr a vykreslí ji na mapě.",
     "Downloads from ČÚZK the densification points around the site that have both an ellipsoidal height and a Bpv normal height, and computes their difference, the height anomaly ζ. It prints its range and mean and plots it on a map."),
]

S2_HELPERS_CS = "definuje `read_on_grid`, která přečte rastr z cloudu a převzorkuje ho na zvolenou mřížku, a `s2_window`, která z katalogu Earth Search stáhne odrazivost všech pásem a mapu tříd SCL Sentinelu-2 L2A ve čtverci kolem bodu (pixel 10 m)"
S2_HELPERS_EN = "defines `read_on_grid`, which reads a raster from the cloud and resamples it onto a chosen grid, and `s2_window`, which downloads the reflectance of all bands and the SCL class map of Sentinel-2 L2A from the Earth Search catalogue in a square around a point (10 m pixel)"

NOTES["image_classification"] = [
    PIP_RASTERIO,
    ("Načte knihovny včetně klasifikátorů ze scikit-learn a " + S2_HELPERS_CS + ". Nic zatím nestahuje.",
     "Loads the libraries, including the classifiers from scikit-learn, and " + S2_HELPERS_EN + ". Nothing is downloaded yet."),
    ("Stáhne výřez 4 × 4 km ze snímku Sentinelu-2 a na stejnou mřížku mapu ESA WorldCover 2021, která slouží jako reference pěti tříd. Jako příznaky vezme šest pásem a ponechá pixely bez mraků v těchto třídách. Vypíše počet pixelů každé třídy a vykreslí snímek a referenci.",
     "Downloads a 4 × 4 km window of a Sentinel-2 image and the ESA WorldCover 2021 map on the same grid, which serves as the reference for five classes. It takes six bands as features and keeps cloud-free pixels in these classes. It prints the number of pixels per class and plots the image and the reference."),
    ("Spočítá NDVI a SAVI s faktorem půdy `L`. Pro prahy od −0,2 do 0,9 spočítá, kolik vegetace podle WorldCoveru by práh přehlédl, kolik ostatních pixelů by označil za vegetaci a celkovou přesnost, a vykreslí to pro oba indexy s nejlepším prahem.",
     "Computes NDVI and SAVI with the soil factor `L`. For thresholds from −0.2 to 0.9 it computes how much WorldCover vegetation the threshold would miss, how many other pixels it would label as vegetation, and the overall accuracy, and plots this for both indices with the best threshold."),
    None,  # výběr pixelů: vysvětleno v buňce Markdown nad kódem
    None,  # report: dtto
    ("Natrénuje klasifikátor minimální vzdálenosti a gaussovskou maximální věrohodnost (QDA) a pro oba ukáže chybovou matici na testovacích pixelech.",
     "Trains a minimum-distance classifier and Gaussian maximum likelihood (QDA) and shows the confusion matrix on the test pixels for both."),
    ("Natrénuje k-NN pro počty sousedů od 1 do 100 a náhodný les z 200 stromů pro hloubky od 1 po neomezenou a vykreslí přesnost na trénovacích a testovacích pixelech.",
     "Trains k-NN for 1 to 100 neighbours and a random forest of 200 trees for depths from 1 to unlimited and plots the accuracy on the training and test pixels."),
    ("Na malém vzorku až `n_small` pixelů na třídu učí neuronovou síť s jednou skrytou vrstvou o `hidden` neuronech 400 epoch a po každé epoše zaznamená přesnost na tréninku a testu. Vykreslí obě křivky a vypíše konečnou a nejlepší testovací přesnost. `sample(north, n_small)` provede nový výběr ze severní poloviny; nemusí jít o podmnožinu `Xtr`. Opakované spuštění této buňky posune generátor a vybere jiné pixely; pro opakování stejného běhu začněte znovu buňkou s výběrem trénovacích a testovacích pixelů.",
     "On a small sample of up to `n_small` pixels per class it trains a neural network with one hidden layer of `hidden` neurons for 400 epochs and records the training and test accuracy after each epoch. It plots both curves and prints the final and best test accuracy. `sample(north, n_small)` draws a new selection from the northern half; it need not be a subset of `Xtr`. Running this cell again advances the generator and selects different pixels; to repeat the same run, start again from the cell that selects the training and test pixels."),
    None,  # mapa: vysvětleno v buňce Markdown nad kódem
]

NOTES["image_classification_pro"] = [
    PIP_RASTERIO,
    ("Načte knihovny včetně klasifikátorů a validace ze scikit-learn a " + S2_HELPERS_CS + ".",
     "Loads the libraries, including classifiers and validation from scikit-learn, and " + S2_HELPERS_EN + "."),
    ("Stáhne tři snímky Sentinelu-2 z jednoho roku (jaro, léto, podzim) pro stejný výřez a mapu WorldCover jako referenci pěti tříd. Ponechá pixely, které jsou bez mraků ve všech snímcích. Vypíše podíl bez mraků a vykreslí snímky v nepravých barvách a referenci.",
     "Downloads three Sentinel-2 images from one year (spring, summer, autumn) for the same window and the WorldCover map as the reference for five classes. It keeps pixels that are cloud-free in all images. It prints the cloud-free share and plots the images in false colour and the reference."),
    ("Z každého snímku vezme odrazivost deseti pásem a indexy ze slovníku `INDICES` (NDVI, NDWI, NDMI) jako příznaky pixelu. Vykreslí časový průběh mediánu NDVI každé třídy a ukáže ho v tabulce.",
     "From each image it takes the reflectance of ten bands and the indices in the dictionary `INDICES` (NDVI, NDWI, NDMI) as pixel features. It plots the time course of the median NDVI per class and shows it in a table."),
    ("Vybere `n_class` pixelů na třídu, sever použije pro trénink a jih pro test a příznaky standardizuje. Definuje vlastní klasifikátor minimální vzdálenosti v numpy (větev Mahalanobis je k doplnění v úkolu) a porovná ho s `NearestCentroid` ze scikit-learn a s QDA. Pixely každé třídy losuje bez opakování (semínko 0).",
     "Picks `n_class` pixels per class, uses the north for training and the south for testing and standardises the features. It defines our own minimum-distance classifier in numpy (the Mahalanobis branch is to be completed in the task) and compares it with scikit-learn's `NearestCentroid` and with QDA. The pixels of each class are drawn without replacement (seed 0)."),
    ("Náhodný les ověří třemi způsoby: náhodným rozdělením (KFold), prostorovým rozdělením po čtvercích `BLOCK_M` (GroupKFold) a rozdělením sever × jih. Ukáže průměrnou, nejmenší a největší přesnost.",
     "Validates the random forest in three ways: a random split (KFold), a spatial split into `BLOCK_M` squares (GroupKFold) and a north × south split. It shows the mean, minimum and maximum accuracy."),
    ("Pro každý snímek zvlášť, pro dvojice a pro všechny tři spočítá přesnost náhodného lesa s prostorovou validací po čtvercích. Pak ukáže míru F1 každé třídy jen pro letní snímek a pro všechny tři.",
     "For each image separately, for the pairs and for all three it computes the random forest accuracy with spatial validation by squares. It then shows the F1 score of each class for the summer image alone and for all three."),
    ("Polovinu čtverců použije na trénink náhodného lesa a zbytek území klasifikuje. Ve zbytku vybere v každé třídě mapy `n_h` kontrolních pixelů (stratifikovaný výběr) a podle Olofssona a kol. z nich odhadne plochy tříd s 95% intervalem a přesnosti uživatele a zpracovatele. Vykreslí mapu a území pro odhad a ukáže tabulku. Trénovací čtverce, až 400 trénovacích pixelů na třídu i kontrolní pixely losuje bez opakování generátorem z buňky s výběrem `n_class`, který pokračuje dál; nové spuštění této buňky proto dá jiný výběr. Kontrolní pixely bere jen mimo trénovací čtverce.",
     "Uses half of the squares to train the random forest and classifies the rest of the area. In the rest it picks `n_h` check pixels in each map class (stratified sampling) and, following Olofsson et al., estimates the class areas with a 95% interval and the user's and producer's accuracies. It plots the map and the estimation area and shows a table. The training squares, up to 400 training pixels per class and the check pixels are drawn without replacement by the generator from the `n_class` sampling cell, which keeps advancing, so rerunning this cell gives a different selection. Check pixels come only from outside the training squares."),
]

NOTES["lidar_canopy"] = [
    ("Doinstaluje knihovnu laspy s dekomprimací LAZ pro čtení mračen bodů a rasterio pro rastry.",
     "Installs the laspy library with LAZ decompression for reading point clouds and rasterio for rasters."),
    ("Stáhne z otevřených dat ČÚZK mračna bodů DMR 5G (terén) a DMP 1G (povrch) pro mapový list `SHEET` a ponechá body ve výřezu. Vypíše, kdy se skenovalo, a počet a hustotu bodů podle tříd a vykreslí obě mračna.",
     "Downloads the DMR 5G (terrain) and DMP 1G (surface) point clouds for map sheet `SHEET` from the ČÚZK open data and keeps the points inside the window. It prints when the scan was made and the number and density of points by class and plots both point clouds."),
    ("Stáhne rastry DMR 5G a DMP 1G s pixelem `RES` a jejich rozdílem získá výšku porostu (CHM). Body terénu rozdělí na les (porost vyšší než `FOREST_H`) a volnou plochu a pro obě skupiny vypíše hustotu bodů a podíl podle čísla odrazu. Výsledek vykreslí jako sloupcový graf.",
     "Downloads the DMR 5G and DMP 1G rasters with pixel `RES` and takes their difference as the canopy height model (CHM). It splits the terrain points into forest (canopy higher than `FOREST_H`) and open ground and for both groups prints the point density and the share by return number. It plots the result as a bar chart."),
    ("Stáhne fotogrammetrický model povrchu z obrazové korelace (DMP OK) a spočítá druhý CHM. Vykreslí oba CHM a histogram výšky porostu v lese a vypíše průměr, medián, 95. percentil a maximum.",
     "Downloads the photogrammetric surface model from image matching (DMP OK) and computes a second CHM. It plots both CHMs and a histogram of canopy height in the forest and prints the mean, median, 95th percentile and maximum."),
    ("V pásu široké `2 · HALF_W` podél přímky z `A_XY` do `B_XY` vykreslí profil terénu a obou modelů povrchu a body obou mračen podle třídy. Body terénu z 2. a dalšího odrazu odliší prázdným trojúhelníkem.",
     "In a strip `2 · HALF_W` wide along the line from `A_XY` to `B_XY` it plots the profile of the terrain and both surface models and the points of both clouds by class. Terrain points from the 2nd and later returns are shown as hollow triangles."),
    ("Stáhne pro menší výřez `SUB` fotogrammetrický DSM a DMR 5G v pixelu 0,5 m, spočítá vyhlazený CHM a vrcholy stromů najde jako lokální maxima v okně `WIN` vyšší než `MIN_H`. Vypíše počet stromů na hektar a medián jejich výšky a vykreslí CHM s vrcholy.",
     "For a smaller window `SUB` it downloads the photogrammetric DSM and DMR 5G with a 0.5 m pixel, computes a smoothed CHM and finds tree tops as local maxima in a `WIN` window that are higher than `MIN_H`. It prints the number of trees per hectare and their median height and plots the CHM with the tops."),
    ("Odečte CHM z lidaru od CHM z fotogrammetrie, vykreslí mapu a histogram rozdílu v lese a vypíše medián a podíl plochy, kde je rozdíl větší než `CHANGE` nahoru nebo dolů.",
     "Subtracts the lidar CHM from the photogrammetric CHM, plots the map and the histogram of the difference in the forest and prints the median and the share of the area where the difference exceeds `CHANGE` upwards or downwards."),
]

NOTES["multispectral_calibration"] = [
    ("Definuje `vig_factor`, který z polynomu v metadatech spočítá korekci vinětace (ztmavení k okrajům snímku) pro každý pixel, a `panel_shift`, který fázovou korelací najde celopixelový posun dvou snímků. Stáhne pět pásem snímku kalibračního panelu a snímku z letu, a kde metadata panelu chybí, dopočítá je. Vypíše vlnové délky, expozice, odrazivost panelu a časy snímků.",
     "Defines `vig_factor`, which computes the vignetting correction (darkening towards the image edges) for each pixel from the polynomial in the metadata, and `panel_shift`, which finds the whole-pixel shift between two images by phase correlation. It downloads five bands of the calibration panel image and of the flight image and fills in panel metadata where it is missing. It prints the wavelengths, exposures, panel reflectance and image times."),
    ("Definuje funkci `radiance`, která převede DN na radianci modelem MicaSense (černá úroveň, vinětace, oprava po řádcích, zisk, expozice, kalibrační koeficient). Pro pásmo `BAND` vykreslí DN, násobek vinětace a radianci a vypíše černou úroveň, expozici, zisk, zesílení vinětace a podíl saturovaných pixelů.",
     "Defines the function `radiance`, which converts DN to radiance with the MicaSense model (black level, vignetting, row correction, gain, exposure, calibration coefficient). For band `BAND` it plots the DN, the vignetting factor and the radiance and prints the black level, exposure, gain, vignetting gain and share of saturated pixels."),
    ("V každém pásmu vybere pixely panelu podle oblasti z metadat (lze ji zmenšit `SHRINK` nebo zvětšit `GROW_PX`), spočítá průměrnou radianci panelu, její variabilitu a koeficient k = ρ_panel / L_p. Vypíše tabulku a vykreslí oblast panelu na snímku.",
     "In each band it selects the panel pixels from the region in the metadata (it can be shrunk with `SHRINK` or grown with `GROW_PX`), computes the mean panel radiance, its variability and the coefficient k = ρ_panel / L_p. It prints the table and plots the panel region on the image."),
    ("Vypíše ozáření, které změřil senzor DLS při snímku panelu a při letu: na plochu senzoru, přepočtené na vodorovnou plochu a z přímé a rozptýlené složky, a náklon senzoru. Pak spočítá, kolikrát víc nebo méně by senzor nakloněný o `TILT` ke Slunci a od Slunce naměřil a jakou chybu odrazivosti by to bez korekce dalo.",
     "Prints the irradiance measured by the DLS sensor for the panel image and the flight image: on the sensor surface, converted to a horizontal surface and from the direct and diffuse components, and the sensor tilt. It then computes how much more or less a sensor tilted by `TILT` towards and away from the sun would measure and what reflectance error that would cause without correction."),
    ("Pásma sesadí celopixelovým posunem (fázová korelace gradientů) a odrazivost spočítá třemi způsoby: jen z panelu, jen z DLS a z panelu s DLS. Vypíše mediány odrazivosti pro oblasti `REGIONS` a kontrolu panelu metodou jen DLS a vykreslí snímek s vyznačenými oblastmi.",
     "Aligns the bands with a whole-pixel shift (phase correlation of gradients) and computes reflectance in three ways: panel only, DLS only, and panel plus DLS. It prints the median reflectance for the regions in `REGIONS` and the panel check with the DLS-only method and plots the image with the regions marked."),
    ("Spočítá NDVI z radiance bez kalibrace, z kalibrace panel + DLS a z této kalibrace bez korekce vinětace. Vykreslí tři mapy a vypíše mediány NDVI v oblastech a podíl pixelů nad prahem `NDVI_MIN`.",
     "Computes NDVI from uncalibrated radiance, from the panel + DLS calibration and from this calibration without vignetting correction. It plots three maps and prints the median NDVI in the regions and the share of pixels above the threshold `NDVI_MIN`."),
]

NOTES["multispectral_calibration_pro"] = [
    ("Načte knihovny. Nic nestahuje.",
     "Loads the libraries. It downloads nothing."),
    ("Definuje stahování vzorových snímků Altum-PT a čtení metadat včetně geometrie objektivů (ohnisková vzdálenost, hlavní bod, velikost pixelu, posuny a natočení objektivů vůči zelenému pásmu) a funkci `radiance`. Stáhne pět pásem snímku panelu a sedm pásem snímku z letu (včetně panchromatického a termálního) a vypíše jejich parametry a výšky GPS obou snímků.",
     "Defines downloading of the Altum-PT sample images and reading of the metadata including lens geometry (focal length, principal point, pixel size, lens offsets and rotations relative to the green band) and the function `radiance`. It downloads five bands of the panel image and seven bands of the flight image (including panchromatic and thermal) and prints their parameters and the GPS altitudes of both images."),
    ("Subpixelovou fázovou korelací změří posun každého pásma vůči zelenému na snímku panelu a na snímku z letu. Z rozdílu posunů a posunů objektivů spočítá paralaxu κ v pixelech na milimetr, z ní vzdálenost kamery od panelu a s rozdílem výšek GPS výšku letu nad terénem. Vypíše tabulku a vykreslí vztah posunu objektivu a obrazu.",
     "Uses sub-pixel phase correlation to measure the shift of each band relative to green in the panel image and in the flight image. From the difference of the shifts and the lens offsets it computes the parallax κ in pixels per millimetre, from it the camera distance to the panel and, with the GPS altitude difference, the flight height above ground. It prints the table and plots the relation between lens offset and image shift."),
    ("Rozdělí snímek na dlaždice `TILE` × `TILE`, v každé změří posun pásma vůči zelenému a posuny proloží afinní transformací. Vypíše posun, rozdíl měřítka a otočení každého pásma a porovná je s poměrem ohniskových vzdáleností a s RigRelatives. Pro pásmo `BAND` vykreslí zbytkové posuny dlaždic jako šipky.",
     "Splits the image into `TILE` × `TILE` tiles, measures the band's shift relative to green in each and fits the shifts with an affine transformation. It prints the shift, scale difference and rotation of each band and compares them with the focal-length ratio and RigRelatives. For band `BAND` it plots the residual tile shifts as arrows."),
    ("Sesadí pásma jednou celopixelovým posunem (jako základní verze) a jednou afinní transformací, obojí kalibruje metodou panel + DLS a spočítá NDVI. Vypíše, jaký podíl pixelů ve středu, na okraji, na hranách a v celém snímku se mezi oběma sesazeními liší o víc než 0,05, a vykreslí NDVI a mapu rozdílu.",
     "Aligns the bands once with a whole-pixel shift (as in the basic version) and once with the affine transformation, calibrates both with the panel + DLS method and computes NDVI. It prints what share of pixels in the centre, at the edge, on edges in the image and in the whole image differ by more than 0.05 between the two alignments, and plots the NDVI and the difference map."),
    ("Do odrazivosti červeného a NIR pásma přidá relativní chyby `ERR_RED`, `ERR_NIR` a pro tři oblasti porovná změnu NDVI s přibližným vzorcem. Spočítá také, jak se NDVI a NDRE změní při kalibraci jen z DLS, a vypíše poměr odrazivostí obou kalibrací po pásmech. Vykreslí citlivost NDVI na chybu jednoho pásma.",
     "Adds relative errors `ERR_RED`, `ERR_NIR` to the red and NIR reflectance and, for three regions, compares the NDVI change with the approximate formula. It also computes how NDVI and NDRE change with a DLS-only calibration and prints the per-band ratio of reflectances from the two calibrations. It plots the sensitivity of NDVI to an error in one band."),
    ("Převede termální pásmo ze setin kelvinu na °C a vypíše velikost pixelu na zemi u zeleného, panchromatického a termálního pásma. NDVI přenese na hrubší mřížku termokamery a posun dohledá podle největší korelace s teplotou. Pro oblasti vypíše teplotu podle kamery a po opravě na emisivitu `EPS` a oblohu `T_SKY`, spočítá pokles teploty s NDVI a vykreslí teplotu, NDVI a jejich vztah.",
     "Converts the thermal band from centikelvin to °C and prints the ground pixel size of the green, panchromatic and thermal bands. It transfers NDVI onto the coarser thermal grid and finds the offset by the strongest correlation with temperature. For the regions it prints the camera temperature and the temperature corrected for emissivity `EPS` and sky `T_SKY`, computes the temperature decrease with NDVI and plots temperature, NDVI and their relation."),
    ("Panchromatické pásmo sesadí s multispektrálními afinní transformací z dlaždic a ve výřezu `CROP` zostří pásma 1–4 metodou HPM (pásmo × pan / rozmazané pan). Vypíše parametry sesazení, rozdíl NDVI před a po zostření, průměrnou odrazivost a podíl jemných detailů a vykreslí RGB, pan, zostřené RGB a NDVI.",
     "Aligns the panchromatic band with the multispectral ones by an affine transformation from tiles and, in the window `CROP`, sharpens bands 1–4 with the HPM method (band × pan / blurred pan). It prints the alignment parameters, the NDVI difference before and after sharpening, the mean reflectance and the share of fine detail, and plots RGB, pan, sharpened RGB and NDVI."),
]

NOTES["radiation_balance"] = [
    PIP_RASTERIO,
    ("Načte knihovny, " + S2_HELPERS_CS + ", a `open_meteo` pro dotazy na počasí s opakováním při chybě. Nic zatím nestahuje.",
     "Loads the libraries, " + S2_HELPERS_EN + ", and `open_meteo` for weather queries with retries after an error. Nothing is downloaded yet."),
    ("Stáhne výřez 3 × 3 km ze snímku Sentinelu-2 a mapu WorldCover a pro každou třídu pokryvu spočítá medián odrazivosti čistých pixelů ve všech jedenácti pásmech. Přidá sníh ze zimního snímku hor (jen otevřený sníh). Vypíše počty pixelů a ukáže tabulku spekter.",
     "Downloads a 3 × 3 km window of a Sentinel-2 image and the WorldCover map and, for each land cover class, computes the median reflectance of clear pixels in all eleven bands. It adds snow from a winter image of the mountains (open snow only). It prints the pixel counts and shows the table of spectra."),
    ("Spočítá pohltivost α = 1 − ρ a vykreslí vedle sebe odrazivost a pohltivost všech povrchů podle vlnové délky.",
     "Computes the absorptance α = 1 − ρ and plots the reflectance and absorptance of all surfaces against wavelength side by side."),
    ("Z odrazivosti v pásmech B2, B4, B8, B11 a B12 spočítá albedo každého povrchu lineární kombinací podle Lianga (2001) a vypíše ho.",
     "Computes the albedo of each surface from the reflectance in bands B2, B4, B8, B11 and B12 with Liang's (2001) linear combination and prints it."),
    ("Stáhne z Open-Meteo hodinová data za 92 dní (záření, teplota, rosný bod, vítr, oblačnost) a vypíše nejslunečnější hodinu.",
     "Downloads 92 days of hourly data from Open-Meteo (radiation, temperature, dew point, wind, cloud cover) and prints the sunniest hour."),
    ("Pro tuto hodinu spočítá dlouhovlnné záření jasné oblohy (Brutsaert) a součinitel přestupu tepla podle větru `u`. Pro každý povrch vyřeší numericky energetickou bilanci bez výparu a vedení do země a ukáže tabulku albeda, emisivity, pohlceného záření a rovnovážné teploty.",
     "For that hour it computes the clear-sky long-wave radiation (Brutsaert) and the heat transfer coefficient from the wind `u`. For each surface it numerically solves the energy balance without evaporation and ground heat flux and shows a table of albedo, emissivity, absorbed radiation and equilibrium temperature."),
    ("Pro albedo střechy od 0,05 do 0,9 a čtyři emisivity spočítá rovnovážnou teplotu při stejném počasí a vykreslí ji spolu s teplotou vzduchu.",
     "For roof albedos from 0.05 to 0.9 and four emissivities it computes the equilibrium temperature in the same weather and plots it together with the air temperature."),
]

NOTES["radiation_balance_pro"] = [
    PIP_RASTERIO,
    NOTES["radiation_balance"][1],
    ("Stáhne výřez snímku Sentinelu-2 a mapu WorldCover a pro les, louku, pole a zástavbu spočítá albedo z mediánu odrazivosti (Liang 2001). Vypíše ho.",
     "Downloads a window of a Sentinel-2 image and the WorldCover map and, for forest, meadow, cropland and built-up area, computes the albedo from the median reflectance (Liang 2001). It prints it."),
    ("Stáhne z Open-Meteo hodinová data za 92 dní pro `LAT, LON`, najde nejslunečnější den a vybere `N_DAYS` dní kolem něj. Spočítá dlouhovlnné záření oblohy s vlivem oblačnosti a měrnou vlhkost vzduchu a vykreslí záření, teplotu, rosný bod a oblačnost.",
     "Downloads 92 days of hourly data from Open-Meteo for `LAT, LON`, finds the sunniest day and selects `N_DAYS` days around it. It computes the long-wave sky radiation including cloud cover and the specific humidity of the air and plots radiation, temperature, dew point and cloud cover."),
    ("Definuje model povrchu force-restore (Noilhan a Planton 1989): po minutách počítá čistou radiaci, citelné teplo, výpar, tok do země a z nich teplotu povrchu a hlubší vrstvy. Spustí ho pro čtyři povrchy s vlastnostmi z tabulky `SURF` a vykreslí jejich teplotu spolu s teplotou vzduchu.",
     "Defines the force-restore surface model (Noilhan and Planton 1989): minute by minute it computes net radiation, sensible heat, evaporation and ground heat flux and from them the temperature of the surface and the deeper layer. It runs it for four surfaces with the properties in the `SURF` table and plots their temperature together with the air temperature."),
    ("Pro nejslunečnější den sečte u každého povrchu čistou radiaci, citelné teplo, výpar a tok do země v MJ/m², spočítá Bowenův poměr a ukáže maximum a minimum teploty a hodinu maxima.",
     "For the sunniest day it sums net radiation, sensible heat, evaporation and ground heat flux in MJ/m² for each surface, computes the Bowen ratio and shows the maximum and minimum temperature and the hour of the maximum."),
    ("Pro povrch `TEST` spustí model znovu se čtyřmi hodnotami tepelné setrvačnosti P a se čtyřmi hodnotami dostupnosti vody β a vykreslí průběh teploty.",
     "For the surface `TEST` it reruns the model with four values of thermal inertia P and four values of water availability β and plots the temperature course."),
    ("Pro hodinu poledního maxima zástavby vyřeší rovnováhu bez výparu a toku do země (jako základní verze) a porovná ji s teplotou z modelu force-restore pro všechny povrchy.",
     "For the hour of the built-up area's midday maximum it solves the balance without evaporation and ground heat flux (as in the basic version) and compares it with the force-restore temperature for all surfaces."),
]

NOTES["rope_and_photons"] = [
    ("Stáhne soubor metadat (XML) jedné skutečné scény Sentinelu-2 L1C.",
     "Downloads the metadata file (XML) of one real Sentinel-2 L1C scene."),
    ("Z XML vytáhne pro každé pásmo název, střední vlnovou délku, spektrální citlivost po 1 nm a spektrální sluneční ozářenost nad atmosférou E0. Ukáže tabulku.",
     "Extracts from the XML, for each band, the name, central wavelength, spectral response in 1 nm steps and the top-of-atmosphere solar spectral irradiance E0. It shows a table."),
    ("Vykreslí spektrální citlivost všech pásem podle vlnové délky. Nic nepočítá.",
     "Plots the spectral response of all bands against wavelength. It computes nothing."),
    ("Ze střední vlnové délky každého pásma spočítá frekvenci f = c/λ a pro kontrolu součin λ · f. Ukáže tabulku.",
     "From the central wavelength of each band it computes the frequency f = c/λ and, as a check, the product λ · f. It shows a table."),
    ("Spočítá energii fotonu ve středu každého pásma v eV, vykreslí ji jako sloupcový graf a vypíše poměr energie modrého a červeného fotonu.",
     "Computes the photon energy at the centre of each band in eV, plots it as a bar chart and prints the ratio of the blue and red photon energies."),
    ("Převede energii fotonu z eV zpět na jouly násobením `e` a vydělí jí spektrální sluneční ozářenost `E0`. Vykreslí `E0` spolu se spektrální hustotou toku fotonů (za sekundu na m² a µm spektra) a ukáže tabulku.",
     "Converts the photon energy from eV back to joules by multiplying by `e` and divides the solar spectral irradiance `E0` by it. It plots `E0` together with the spectral photon flux density (per second, per m² and per µm of spectrum) and shows a table."),
    ("Ze šířky zakázaného pásu `Eg` spočítá mezní vlnovou délku detektoru a pro každé pásmo podíl jeho spektrální citlivosti pod touto mezí. Ukáže tabulku.",
     "From the band gap `Eg` it computes the cut-off wavelength of the detector and, for each band, the share of its spectral response below this limit. It shows a table."),
    ("Spočítá energii fotonu pro ionizaci, modré a SWIR pásmo, termální pásmo a radar C a porovná ji s tepelnou energií k · T při teplotě detektoru `T`. Ukáže tabulku.",
     "Computes the photon energy for ionisation, the blue and SWIR bands, the thermal band and C-band radar and compares it with the thermal energy k · T at detector temperature `T`. It shows a table."),
]

NOTES["rope_and_photons_pro"] = [
    PIP_RASTERIO,
    ("Načte knihovny a fyzikální konstanty. Nic nestahuje.",
     "Loads the libraries and physical constants. It downloads nothing."),
    ("Stáhne metadata scény Sentinelu-2 L1C (opravu vzdálenosti Země–Slunce, kvantování, posuny DN, zenitový úhel Slunce, střední vlnové délky, šířky pásem a E0). Z pásem B02, B04, B08 a B11 načte výřez kolem `LON, LAT`, převede DN na odrazivost TOA a pak na zář a vypíše medián záře každého pásma.",
     "Downloads the Sentinel-2 L1C scene metadata (Earth–Sun distance correction, quantification, DN offsets, sun zenith angle, central wavelengths, bandwidths and E0). From bands B02, B04, B08 and B11 it reads a window around `LON, LAT`, converts DN to TOA reflectance and then to radiance and prints the median radiance of each band."),
    ("Definuje funkci `photons`, která z plochy pupily, prostorového úhlu pixelu, šířky pásma, doby přeletu pixelu a účinnosti `ETA` spočítá počet fotoelektronů v pixelu. Pro každé pásmo ukáže počet fotoelektronů v tmavých, středních a světlých pixelech a SNR.",
     "Defines the function `photons`, which computes the number of photoelectrons in a pixel from the pupil area, the pixel solid angle, the bandwidth, the pixel crossing time and the efficiency `ETA`. For each band it shows the number of photoelectrons in dark, median and bright pixels and the SNR."),
    ("Pro výřez pásma B04 spočítá očekávaný počet fotoelektronů pro pupily z `DIAMETERS` a pro každý pixel vylosuje náhodný počet z Poissonova rozdělení. Vykreslí tři simulované snímky s mediánem elektronů a SNR. Semínko 1 zajistí, že nové spuštění buňky dá stejné snímky.",
     "For a window of band B04 it computes the expected number of photoelectrons for the pupils in `DIAMETERS` and draws a random count from the Poisson distribution for each pixel. It plots three simulated images with the median electrons and SNR. The seed 1 makes a rerun of the cell give the same images."),
    ("Pro medián záře pásma B04 porovná Sentinel-2 a dron s parametry `DRONE`: plochu pupily, prostorový úhel pixelu, jejich součin, expozici, počet fotoelektronů a SNR.",
     "For the median radiance of band B04 it compares Sentinel-2 with a drone with the parameters in `DRONE`: pupil area, pixel solid angle, their product, exposure, number of photoelectrons and SNR."),
    ("Vypíše počet fotoelektronů a SNR po sloučení n × n pixelů. Pak spočítá, kolika elektronům odpovídá jeden krok DN v B04, a porovná šum kvantování s fotonovým šumem.",
     "Prints the number of photoelectrons and SNR after binning n × n pixels. It then computes how many electrons one DN step in B04 corresponds to and compares the quantisation noise with the photon noise."),
]

NOTES["spectral_signatures"] = [
    PIP_RASTERIO,
    ("Načte knihovny a " + S2_HELPERS_CS + ". Nic zatím nestahuje.",
     "Loads the libraries and " + S2_HELPERS_EN + ". Nothing is downloaded yet."),
    ("Stáhne výřez 4 × 4 km ze snímku Sentinelu-2 a mapu WorldCover. Pro každou třídu pokryvu spočítá z čistých pixelů medián a mezikvartilové rozpětí odrazivosti ve všech pásmech a vykreslí spektrální křivky.",
     "Downloads a 4 × 4 km window of a Sentinel-2 image and the WorldCover map. For each land cover class it computes the median and interquartile range of the reflectance of clear pixels in all bands and plots the spectral curves."),
    ("Spočítá polohu červené hrany (REP) lineární interpolací z pásem B4 až B7 pro každý pixel a vypíše její medián pro každou třídu.",
     "Computes the red-edge position (REP) by linear interpolation from bands B4 to B7 for each pixel and prints its median for each class."),
    ("V katalogu Earth Search vyhledá všechny snímky z března až října s oblačností pod 40 % nad bodem `lon, lat`. Z každého přečte jen okolí 3 × 3 pixely kolem bodu, vynechá data, kdy bod není jasný, a spočítá NDVI, NDRE a NDMI. Vykreslí jejich časovou řadu.",
     "Searches the Earth Search catalogue for all March to October images with cloud cover below 40% over the point `lon, lat`. From each it reads only the 3 × 3 pixel neighbourhood of the point, skips dates when the point is not clear, and computes NDVI, NDRE and NDMI. It plots their time series."),
    ("Vykreslí NDVI proti NDRE pro stejná data z předchozí buňky, s datem u každého bodu. Nic nestahuje.",
     "Plots NDVI against NDRE for the same dates as the previous cell, with the date next to each point. It downloads nothing."),
    ("Stáhne zimní výřez z hor a spočítá NDSI, pro letní výřez spočítá NDWI. Vykreslí barevný snímek hor, masku sněhu NDSI nad prahem `thr` a mapu NDWI a vypíše shodu masky s třídou sníh v SCL.",
     "Downloads a winter window in the mountains and computes NDSI, and computes NDWI for the summer window. It plots the colour image of the mountains, the snow mask of NDSI above the threshold `thr` and the NDWI map and prints the agreement of the mask with the snow class in SCL."),
    ("Spočítá NDVI jednou s širokým pásmem B8 a jednou s úzkým B8A a pro vegetaci vypíše průměr a rozsah jejich rozdílu. Obě NDVI vykreslí proti sobě.",
     "Computes NDVI once with the broad band B8 and once with the narrow band B8A and prints the mean and range of their difference for vegetation. It plots the two NDVIs against each other."),
]

NOTES["spectral_signatures_pro"] = [
    ("Doinstaluje knihovnu rasterio pro čtení rastrů a prosail, model odrazivosti porostu PROSPECT + SAIL.",
     "Installs the rasterio library for reading rasters and prosail, the PROSPECT + SAIL canopy reflectance model."),
    ("Načte knihovny a " + S2_HELPERS_CS + ". Nic zatím nestahuje.",
     "Loads the libraries and " + S2_HELPERS_EN + ". Nothing is downloaded yet."),
    ("Stáhne stejný výřez ze dvou snímků Sentinelu-2 (jaro, léto) a mapu WorldCover a vypíše podíl bez mraků a zenitový úhel Slunce. Spektrální citlivost pásem přiblíží Gaussovou křivkou a definuje funkci `prosail_s2`, která z vlastností listů a porostu spočítá odrazivost modelem PROSAIL, buď celé spektrum, nebo v pásmech Sentinelu-2.",
     "Downloads the same window from two Sentinel-2 images (spring, summer) and the WorldCover map and prints the cloud-free share and the sun zenith angle. It approximates the spectral response of the bands with a Gaussian curve and defines the function `prosail_s2`, which computes reflectance from leaf and canopy properties with the PROSAIL model, either the full spectrum or in Sentinel-2 bands."),
    ("Pro proměnnou `VAR` a hodnoty `VALUES` vykreslí spektrum z PROSAILu a odpovídající hodnoty v pásmech Sentinelu-2. Pak pro každou proměnnou ukáže, o kolik se odrazivost v každém pásmu změní, když proměnná vzroste z nižší na vyšší hodnotu.",
     "For the variable `VAR` and the values `VALUES` it plots the PROSAIL spectrum and the corresponding Sentinel-2 band values. It then shows, for each variable, how much the reflectance in each band changes when the variable rises from a lower to a higher value."),
    ("Nechá v modelu růst LAI od 0 do 7 pro tři obsahy chlorofylu a pro indexy z `INDICES` vykreslí jejich průběh. Ukáže, při jakém LAI index dosáhne 90 % svého rozsahu a jak moc ho posune změna chlorofylu.",
     "Lets LAI grow from 0 to 7 in the model for three chlorophyll contents and plots the course of the indices in `INDICES`. It shows at what LAI each index reaches 90% of its range and how much a change in chlorophyll shifts it."),
    ("Vytvoří tabulku `N_LUT` simulací PROSAILu s náhodnými hodnotami proměnných v rozsazích `RANGES`, pro každý snímek s jeho úhlem Slunce. Vypíše dobu výpočtu, která je v řádu minut. Hodnoty proměnných losuje rovnoměrně v jejich rozsazích se semínkem 0, takže je tabulka při každém spuštění stejná.",
     "Builds a table of `N_LUT` PROSAIL simulations with random variable values within `RANGES`, for each image with its sun angle. It prints the computation time, which is on the order of minutes. The variable values are drawn uniformly within their ranges with seed 0, so the table is the same on every run."),
    ("Pro pixel v bodě `PLON, PLAT` najde v tabulce `K` simulací s nejmenší RMSE proti naměřeným pásmům. Vykreslí pixel s deseti nejlepšími simulacemi a vztah LAI k úhlu listů a chlorofylu mezi řešeními a ukáže rozpětí a variační koeficient LAI, chlorofylu a jejich součinu.",
     "For the pixel at `PLON, PLAT` it finds the `K` simulations in the table with the smallest RMSE against the measured bands. It plots the pixel with the ten best simulations and the relation of LAI to leaf angle and chlorophyll among the solutions, and shows the range and coefficient of variation of LAI, chlorophyll and their product."),
    ("Stejnou inverzi provede pro všechny pixely výřezu v obou snímcích (hledáním nejbližších sousedů). Vykreslí mapy LAI a RMSE nejlepší simulace a ukáže mediány LAI, jeho nejistoty a RMSE pro každou třídu.",
     "Performs the same inversion for all pixels of the window in both images (by nearest-neighbour search). It plots the LAI maps and the RMSE of the best simulation and shows the median LAI, its uncertainty and the RMSE for each class."),
    ("Pro les, louky a pole vykreslí medián LAI z inverze a jeho nejistotu podle NDVI pro oba snímky. Ukáže tabulku mediánů NDVI a LAI každé třídy v obou datech.",
     "For forest, meadows and cropland it plots the median LAI from the inversion and its uncertainty against NDVI for both images. It shows a table of the median NDVI and LAI of each class on both dates."),
]

NOTES["thermal_timing"] = [
    ("Stáhne z Open-Meteo hodinové počasí za posledních 92 dní pro místo `LAT, LON` včetně ozáření skloněné plochy fotovoltaiky (`TILT`, `AZ`). Najde nejslunečnější a nejzataženější den a vykreslí teplotu, záření, oblačnost a vítr.",
     "Downloads 92 days of hourly weather from Open-Meteo for the site `LAT, LON`, including the irradiance on the tilted PV surface (`TILT`, `AZ`). It finds the sunniest and the most overcast day and plots temperature, radiation, cloud cover and wind."),
    ("Definuje vlastnosti pěti povrchů a model, který po minutách řeší energetickou bilanci každého povrchu se skutečným počasím: záření Slunce a oblohy, vyzařování, citelné teplo, výpar a vedení tepla do hloubky ve 12 vrstvách. Spustí ho pro celé období. Pro den `DAY` vykreslí teploty povrchů s teplotou vzduchu a teplotou půdy z Open-Meteo, vypíše časy, kdy se povrchy `A` a `B` (mohou přijít z laboratoře) teplotně překříží, a ukáže teploty ve vybraných hodinách.",
     "Defines the properties of five surfaces and a model that solves the energy balance of each surface minute by minute with the real weather: solar and sky radiation, emission, sensible heat, evaporation and heat conduction into 12 ground layers. It runs it for the whole period. For day `DAY` it plots the surface temperatures with the air temperature and the Open-Meteo soil temperature, prints the times when surfaces `A` and `B` (they can come from the lab) cross over in temperature, and shows the temperatures at selected hours."),
    ("Pro dny z `DAYS` vypíše záření, oblačnost a vítr, denní amplitudu teploty každého povrchu a rozdíl voda − louka ve 3:00. Vykreslí průběh teplot v obou dnech vedle sebe.",
     "For the days in `DAYS` it prints the radiation, cloud cover and wind, the daily temperature amplitude of each surface and the water − meadow difference at 3:00. It plots the temperature course of both days side by side."),
    ("Pro dvojici povrchů `A`, `B` spočítá hodinový rozdíl teplot za celé období a vykreslí ho jako kalendář (dny × hodiny). Vypíše, v jakém podílu dní je v dané hodině rozdíl aspoň `MIN_DT`.",
     "For the pair of surfaces `A`, `B` it computes the hourly temperature difference over the whole period and plots it as a calendar (days × hours). It prints, for each hour, the share of days on which the difference is at least `MIN_DT`."),
    ("Spustí model znovu se skutečným větrem vynásobeným hodnotami z `FACTORS` a pro den `DAY_W` ukáže polední maximum asfaltu, ranní minimum louky a kontrast asfalt − louka ve 13:00.",
     "Reruns the model with the real wind multiplied by the values in `FACTORS` and, for day `DAY_W`, shows the midday maximum of asphalt, the morning minimum of meadow and the asphalt − meadow contrast at 13:00."),
    ("Pro časy `HOURS` spočítá, jakou teplotu každého povrchu ukáže kamera s emisivitou `EPS_CAM` (může přijít z laboratoře) a odraženou teplotou `T_REFL`, a vypíše skutečnou teplotu, teplotu kamery a chybu. Pak vypíše počet hodin s ozářením panelů aspoň `THRESH` podle měsíce a hodiny.",
     "For the times in `HOURS` it computes the temperature of each surface shown by a camera set to emissivity `EPS_CAM` (it can come from the lab) and reflected temperature `T_REFL`, and prints the true temperature, the camera temperature and the error. It then prints the number of hours with panel irradiance of at least `THRESH` by month and hour."),
]

NOTES["thermal_timing_pro"] = [
    PIP_RASTERIO,
    ("Načte knihovny a " + CUZK_OM_HELPERS_CS + ". Nic zatím nestahuje.",
     "Loads the libraries and " + CUZK_OM_HELPERS_EN + ". Nothing is downloaded yet."),
    ("Stáhne z ČÚZK modely DMR 5G a DMP 1G pro území 1000 × 700 m v buňce 4 m, les určí podle výšky vegetace nad `FOREST_H` a spočítá sklon a orientaci svahů. Stáhne z Open-Meteo hodinové počasí za 92 dní včetně přímého a rozptýleného záření, najde nejslunečnější a nejzataženější den a vykreslí terén a les.",
     "Downloads the ČÚZK DMR 5G and DMP 1G models for a 1000 × 700 m area with a 4 m cell, defines forest by vegetation height above `FOREST_H` and computes the slope and aspect. It downloads 92 days of hourly weather from Open-Meteo including direct and diffuse radiation, finds the sunniest and most overcast day and plots the terrain and the forest."),
    ("Definuje výpočet polohy Slunce (vzorce NOAA) a stínu terénu. Pro hodiny `hours` vykreslí mapy přímého osvětlení (cos i mimo stín) s výškou Slunce a podílem stínu.",
     "Defines the computation of the sun position (NOAA formulas) and of terrain shadow. For the hours in `hours` it plots maps of direct illumination (cos i outside shadow) with the sun elevation and the shadow share."),
    ("Spustí pro každou buňku území energetickou bilanci jako základní verze, ale se zářením podle sklonu, orientace, stínu a viditelné části oblohy. Louka má vedení do půdy, les je tenká vrstva korun. Model běží od tří dní předem a výsledek ukládá po půlhodinách dne `DAY`. Vykreslí mapy teploty povrchu ve zvolených hodinách. Výpočet trvá desítky sekund.",
     "Runs the energy balance of the basic version for every cell of the area, but with radiation depending on slope, aspect, shadow and the visible part of the sky. Meadow has conduction into the soil, forest is a thin canopy layer. The model starts three days earlier and stores the result every half hour of day `DAY`. It plots surface temperature maps at the chosen hours. The computation takes tens of seconds."),
    ("Pro louky na svazích strmějších než 10° ukáže medián teploty povrchu podle orientace svahu (sever, východ, jih, západ) v 7, 9, 13, 17 a 21 hodin.",
     "For meadows on slopes steeper than 10° it shows the median surface temperature by slope aspect (north, east, south, west) at 7, 9, 13, 17 and 21 h."),
    ("Pro nejslunečnější a nejzataženější den spočítá v každé půlhodině rozptyl teploty mezi buňkami louky a lesa (95. minus 5. percentil) a rozdíl mediánu lesa a louky. Vykreslí obojí a vypíše čas nejmenšího rozptylu louky a časy překřížení lesa a louky.",
     "For the sunniest and most overcast day it computes, every half hour, the temperature spread between meadow cells and between forest cells (95th minus 5th percentile) and the difference between the forest and meadow medians. It plots both and prints the time of the smallest meadow spread and the times when forest and meadow cross over."),
]

NOTES["why_drones_fly"] = [
    ("Uloží parametry dvou dronů z technických listů DJI: hmotnost, počet rotorů, průměr vrtule, energii baterií a dobu visení. Nic zatím nestahuje.",
     "Stores the parameters of two drones from DJI data sheets: mass, number of rotors, propeller diameter, battery energy and hover time. Nothing is downloaded yet."),
    ("Spočítá součinitel vztlaku profilu s prohnutím `camber` (může přijít z laboratoře) podle teorie tenkého profilu a schematicky i s odtržením proudění za pádovým úhlem `alpha_stall`. Vykreslí obě křivky a vypíše vztlak a unesenou hmotnost malého křídla při 0°, 5° a 10°.",
     "Computes the lift coefficient of an airfoil with camber `camber` (it can come from the lab) from thin-airfoil theory and, schematically, with flow separation beyond the stall angle `alpha_stall`. It plots both curves and prints the lift and the mass a small wing carries at 0°, 5° and 10°."),
    ("Definuje funkci `hover`, která podle teorie hybnosti spočítá pro visení tah jednoho rotoru, plochu disku, indukovanou rychlost, hmotnostní tok, zatížení disku a ideální výkon. Ukáže tabulku pro oba drony.",
     "Defines the function `hover`, which uses momentum theory to compute, for hover, the thrust of one rotor, the disc area, the induced velocity, the mass flow, the disc loading and the ideal power. It shows a table for both drones."),
    ("Stáhne z Open-Meteo tlak, teplotu a vlhkost za 92 dní pro tři místa v různé výšce a spočítá hustotu vzduchu (přes virtuální teplotu). Vypíše výšku bodu modelu a rozsah a medián hustoty a vykreslí její průběh.",
     "Downloads 92 days of pressure, temperature and humidity from Open-Meteo for three sites at different elevations and computes the air density (via the virtual temperature). It prints the model grid-point elevation and the range and median of the density and plots its course."),
    ("Pro Mavic 3E spočítá skutečný výkon při visení z ideálního výkonu a účinností `FM`, `eta` pro nejhustší a nejřidší vzduch na každém místě a z energie baterie dobu visení. Vypíše ji vedle údaje výrobce.",
     "For the Mavic 3E it computes the real hover power from the ideal power and the efficiencies `FM`, `eta` for the densest and thinnest air at each site and, from the battery energy, the hover time. It prints it next to the manufacturer's figure."),
    ("Spočítá výkon při visení Mavicu 3E se stejnou hmotností a vrtulemi od 15 do 60 cm a vykreslí ho. Tečkovaná čára značí skutečnou vrtuli.",
     "Computes the hover power of a Mavic 3E with the same mass and propellers from 15 to 60 cm and plots it. The dotted line marks the real propeller."),
    ("Pro oba drony spočítá indukovanou rychlost při visení v mediánové hustotě na místě `site`, z ní oblast vírového prstence 0,5–1,5 v_h, a porovná ji s nejvyšší rychlostí klesání od výrobce.",
     "For both drones it computes the induced hover velocity at the median density at `site`, from it the vortex ring region 0.5–1.5 v_h, and compares it with the manufacturer's maximum descent rate."),
]

NOTES["why_drones_fly_pro"] = [
    OM_HELPER,
    ("Uloží parametry Mavicu 3E a definuje model výkonu ve vodorovném letu jako součet indukovaného výkonu (Glauert), profilového a škodlivého výkonu. Účinnost pohonu a plochu odporu dopočítá tak, aby model odpovídal výdržím od výrobce při visení a při 32,4 km/h, a vypíše výsledek kalibrace.",
     "Stores the Mavic 3E parameters and defines the level-flight power model as the sum of induced power (Glauert), profile power and parasite power. It calibrates the drive efficiency and the drag area so that the model matches the manufacturer's endurance in hover and at 32.4 km/h, and prints the calibration result."),
    ("Spočítá výkon pro rychlosti 0 až 21 m/s, vykreslí všechny tři složky a celkový výkon a vypíše rychlost nejdelší výdrže a největšího doletu s výdrží a doletem. Ukáže tabulku po 2 m/s.",
     "Computes the power for speeds from 0 to 21 m/s, plots the three components and the total and prints the speed for maximum endurance and for maximum range with the endurance and range. It shows a table in 2 m/s steps."),
    ("Pro protivítr 0 až 12 m/s najde rychlost vůči vzduchu s nejmenší energií na kilometr vůči zemi a porovná ji se stálými 9 m/s.",
     "For headwinds from 0 to 12 m/s it finds the airspeed with the lowest energy per kilometre over the ground and compares it with a constant 9 m/s."),
    ("Stáhne z Open-Meteo hodinový vítr v 10 a 120 m a počasí za 92 dní pro `LAT, LON` a vybere hodiny 8–18 h. Vypíše, jak často vítr překročil několik mezí včetně `WIND_LIMIT`, a energii na kilometr návratu, kdyby celý vítr ve 120 m foukal proti. Vykreslí histogram větru v obou výškách.",
     "Downloads 92 days of hourly wind at 10 and 120 m and weather from Open-Meteo for `LAT, LON` and selects the hours 8–18 h. It prints how often the wind exceeded several limits including `WIND_LIMIT` and the energy per kilometre for the return if the whole 120 m wind blew against it. It plots a histogram of the wind at both heights."),
    ("Z tlaku, teploty a vlhkosti spočítá hustotu vzduchu za 92 dní a pro nejhustší, nejřidší a horský vzduch (`RHO_MOUNTAIN`) ukáže výkon a dobu visení, nejmenší výkon, rychlost nejdelší výdrže a největšího doletu a dolet.",
     "Computes the air density over 92 days from pressure, temperature and humidity and, for the densest, the thinnest and mountain air (`RHO_MOUNTAIN`), shows the hover power and time, the minimum power, the speeds for maximum endurance and maximum range, and the range."),
    ("Podle vztahu Cheesemana a Bennetta spočítá pro výšky rotoru nad zemí od 0,5 do 5 poloměrů, o kolik klesne indukovaná rychlost a výkon při visení. Ukáže tabulku.",
     "Using the Cheeseman and Bennett relation it computes, for rotor heights above the ground from 0.5 to 5 radii, how much the induced velocity and the hover power drop. It shows a table."),
]

NOTES["drone_hardware"] = [
    ("Stáhne z repozitáře notebooků tabulku metadat letu nad Bahnami (jeden řádek na snímek), vybere mapovací let, rozdělí ho na řady podle skoků v poloze na sever a každé řadě určí směr. Vypíše počty snímků a řad, délku letu a výšku a nakreslí trasu obarvenou směrem letu. Data jsou z OpenSkyLab pod licencí CC BY 4.0.",
     "Downloads the metadata table of the flight over Bahna (one row per image) from the notebook repository, selects the mapping flight, splits it into strips by jumps in the north position and gives each strip a direction. It prints the numbers of images and strips, the flight duration and height and draws the track coloured by flight direction. The data is from OpenSkyLab under the CC BY 4.0 licence."),
    ("Pro každou řadu spočte rychlost jako sklon přímky polohy na východ proti času, medián intervalu a rozestupu snímků a ukáže je jako tabulku. Pak najde chybějící čísla snímků a místa v řadách, kde je rozestup víc než 1,5× větší než obvykle.",
     "For each strip it computes the speed as the slope of the east position against time and the median interval and spacing of the images, and shows them as a table. Then it finds missing image numbers and places within strips where the spacing is more than 1.5× the usual one."),
    ("Spočte průměr a směrodatnou odchylku náklonu, klonění a kurzu těla dronu a náklonu a kurzu kamery zvlášť pro řady na východ a na západ. Vykreslí náklon těla a kamery a kurz těla v čase.",
     "Computes the mean and standard deviation of the drone body pitch, roll and heading and of the camera pitch and heading separately for eastward and westward strips. It plots the body and camera pitch and the body heading over time."),
    ("Převezme rychlost, zpoždění a rameno páky z laboratoře (nebo výchozí hodnoty), spočte rozdíl polohy GNSS a středu kamery ze SfM a jeho průměr v řadách na východ a na západ. Z poloviny rozdílu obou průměrů odhadne posun v · dt a zpoždění dt, z jejich průměru stálý posun a porovná je s laboratoří. Spočte i posun antény náklonem těla a nakreslí histogramy rozdílů.",
     "Takes the speed, delay and lever arm from the lab (or default values), computes the difference between the GNSS position and the SfM camera centre and its mean in eastward and westward strips. From half the difference of the two means it estimates the shift v · dt and the delay dt, from their mean the constant offset, and compares them with the lab. It also computes the antenna shift from body tilt and draws histograms of the differences."),
    ("Z výšky, ohniska a velikosti pixelu spočte GSD, z rychlosti řady a expozičního času rozmazání v centimetrech a pixelech a ukáže je podle expozičního času. Pro porovnání vypíše rozmazání pro expoziční čas z laboratoře a posun během vyčtení čipu `T_READ`.",
     "Computes the GSD from the height, focal length and pixel size, the blur in centimetres and pixels from the strip speed and exposure time, and shows them by exposure time. For comparison it prints the blur for the lab's exposure time and the shift during sensor readout `T_READ`."),
    ("Spočte rozdíl výšky z GNSS a z barometru, jeho průměr, rozptyl, rozsah a trend v čase a rozptyl rozdílu proti výšce ze SfM. Vykreslí všechny tři výšky v čase.",
     "Computes the difference between the GNSS and barometric heights, its mean, spread, range and trend over time, and the spread of the difference to the SfM height. It plots all three heights over time."),
]


# Popisy sbalené povinné přípravné buňky, kterou tools/build.py skládá z úvodních %pip, importů a pomocných
# funkcí (stahování, převzorkování, dotazy na počasí). Vědecký kód zůstává ve viditelných buňkách.
_LIBS = ("Načte knihovny.", "Loads the libraries.")
_PIP_RIO = ("Doinstaluje knihovnu rasterio, která čte rastrová data (GeoTIFF) přímo z internetu, a načte knihovny.",
            "Installs the rasterio library, which reads raster data (GeoTIFF) directly from the internet, and loads the libraries.")
_METEO = (" Definuje `open_meteo`, která se ptá služby Open-Meteo na počasí a při chybě nebo přetížení to zkusí znovu s rostoucí pauzou.",
          " Defines `open_meteo`, which queries the Open-Meteo weather service and retries with a growing pause after an error or overload.")
_CUZK = (" Definuje `cuzk_raster`, která stáhne výřez rastru ČÚZK (model terénu DMR 5G nebo povrchu DMP 1G) jako pole výšek.",
         " Defines `cuzk_raster`, which downloads a window of a ČÚZK raster (DMR 5G terrain or DMP 1G surface model) as an array of elevations.")
_S2 = (" Definuje `read_on_grid`, která přečte rastr z cloudu a převzorkuje ho na zvolenou mřížku, a `s2_window`, která z katalogu Earth Search stáhne odrazivost všech pásem a mapu tříd SCL Sentinelu-2 L2A ve čtverci kolem bodu (pixel 10 m).",
       " Defines `read_on_grid`, which reads a raster from the cloud and resamples it onto a chosen grid, and `s2_window`, which downloads the reflectance of all bands and the SCL class map of Sentinel-2 L2A from the Earth Search catalogue in a square around a point (10 m pixel).")
_NOTHING = (" Nic zatím nestahuje.", " Nothing is downloaded yet.")
_GEO = ("Doinstaluje knihovny shapely (geometrie), pyproj (převody souřadnic) a rasterio (rastry) a načte knihovny.",
        "Installs the libraries shapely (geometry), pyproj (coordinate transformations) and rasterio (rasters) and loads the libraries.")


def _join(*parts):
    return ("".join(p[0] for p in parts), "".join(p[1] for p in parts))


SETUP = {
    "blackbody_radiation_pro": _PIP_RIO,
    "dn_to_reflectance": _PIP_RIO,
    "dn_to_reflectance_pro": _PIP_RIO,
    "drone_hardware": _LIBS,
    "drone_weather": _join(_LIBS, _METEO, _NOTHING),
    "drone_weather_pro": _join(_LIBS, _METEO, _NOTHING),
    "eu_rules": _join(_GEO, (" Definuje `get`, která při chybě stahování zkusí soubor znovu.", " Defines `get`, which retries a download after an error."), _NOTHING),
    "eu_rules_pro": _join(_GEO, _CUZK, _NOTHING),
    "flight_planner": _join(_PIP_RIO, _CUZK, _METEO, _NOTHING),
    "flight_planner_pro": _join(_PIP_RIO, _CUZK, _METEO, _NOTHING),
    "gcp_accuracy": ("Doinstaluje knihovnu pyproj pro převody mezi souřadnicovými systémy a načte knihovny.",
                     "Installs the pyproj library for transformations between coordinate systems and loads the libraries."),
    "gnss_sky": _join(_PIP_RIO, _CUZK, _NOTHING),
    "image_classification": _join(("Doinstaluje knihovnu rasterio, která čte rastrová data (GeoTIFF) přímo z internetu, a načte knihovny včetně klasifikátorů ze scikit-learn.",
                                   "Installs the rasterio library, which reads raster data (GeoTIFF) directly from the internet, and loads the libraries, including the classifiers from scikit-learn."), _S2, _NOTHING),
    "image_classification_pro": _join(("Doinstaluje knihovnu rasterio, která čte rastrová data (GeoTIFF) přímo z internetu, a načte knihovny včetně klasifikátorů a validace ze scikit-learn.",
                                       "Installs the rasterio library, which reads raster data (GeoTIFF) directly from the internet, and loads the libraries, including classifiers and validation from scikit-learn."), _S2, _NOTHING),
    "lidar_canopy": _join(("Doinstaluje knihovnu laspy s dekomprimací LAZ pro čtení mračen bodů a rasterio pro rastry a načte knihovny.",
                           "Installs the laspy library with LAZ decompression for reading point clouds and rasterio for rasters, and loads the libraries."), _CUZK, _NOTHING),
    "multispectral_calibration": _join(_LIBS, (" Definuje stahování vzorových snímků MicaSense z GitHubu (`fetch`) a čtení jejich metadat z EXIF a XMP (`xmp_reader`, `load`): expozice, zisk, černá úroveň, kalibrační koeficienty, vinětace, oblast a odrazivost kalibračního panelu a údaje senzoru osvětlení DLS.",
                                                " Defines downloading of the MicaSense sample images from GitHub (`fetch`) and reading of their EXIF and XMP metadata (`xmp_reader`, `load`): exposure, gain, black level, calibration coefficients, vignetting, calibration panel region and reflectance, and readings of the DLS light sensor."), _NOTHING),
    "multispectral_calibration_pro": _LIBS,
    "radiation_balance": _join(_PIP_RIO, _S2, _METEO, _NOTHING),
    "radiation_balance_pro": _join(_PIP_RIO, _S2, _METEO, _NOTHING),
    "rope_and_photons": ("Načte knihovny a fyzikální konstanty.", "Loads the libraries and physical constants."),
    "rope_and_photons_pro": ("Doinstaluje knihovnu rasterio, která čte rastrová data (GeoTIFF) přímo z internetu, a načte knihovny a fyzikální konstanty.",
                             "Installs the rasterio library, which reads raster data (GeoTIFF) directly from the internet, and loads the libraries and physical constants."),
    "spectral_signatures": _join(_PIP_RIO, _S2, _NOTHING),
    "spectral_signatures_pro": _join(("Doinstaluje knihovnu rasterio pro čtení rastrů a prosail, model odrazivosti porostu PROSPECT + SAIL, a načte knihovny.",
                                      "Installs the rasterio library for reading rasters and prosail, the PROSPECT + SAIL canopy reflectance model, and loads the libraries."), _S2, _NOTHING),
    "thermal_timing": _join(_LIBS, _METEO, _NOTHING),
    "thermal_timing_pro": _join(_PIP_RIO, _CUZK, _METEO, _NOTHING),
    "why_drones_fly": _join(_LIBS, _METEO, _NOTHING),
    "why_drones_fly_pro": _join(_LIBS, _METEO, _NOTHING),
}

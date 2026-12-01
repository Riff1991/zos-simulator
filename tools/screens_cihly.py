# Dlaždice (cihličky) všech klasifikací přesně podle fotek skutečné obrazovky: pořadí, kódy (i useknuté a s mezerou) a barvy.
# klasifikace → skupiny (barva, dlaždice) v pořadí na obrazovce. Univerzální dlaždice nahoře jsou v calltaker/cihly.js.
# Barvy: red N1, blue N2, mag N2 dynamická indikace, green N3 (berou blok excelu téže barvy: naléhavost, posádka, text pod myší);
#        teal = indikace lékařského doprovodu (doporučí lékaře, N neurčuje); gray, orange, olive, yellow = jen informační.
# t(kód, příznak(y) z katalogu src/symptoms.json, regex řádku excelu pro text pod myší a výběr bloku)


def t(code, sym=(), rx=None):
    return (code, [sym] if isinstance(sym, str) else list(sym), rx)


# dlaždice, které se opakují u více klasifikací
AVPU_A, AVPU_V, AVPU_P = t('AVPU-A', 'AVPU-A'), t('AVPU-V', 'AVPU-V'), t('AVPU-P', 'AVPU-P')
U_NEDYCHA, U_DYCHA = t('AVPU-U_NEDÝCHÁ', ['AVPU-U', 'nedýchá']), t('AVPU-U_DÝCHÁ', ['AVPU-U', 'dýchá'])
NEMUZE, SLOVO = t('DUŠ_NEMŮŽ_MLUVI', 'Dušnost kritická'), t('DUŠ_POUZE_SLOVO', 'Dušnost kritická')
VETU = t('DUŠ_POUZE_VĚTU', 'Dušnost')
BRNENI = t('PARÉZ/BRNĚ_KONČ', 'Paréza/brnění končetin')
DIABETIK, EPILEPTIK = t('DIABETIK', 'Diabetik'), t('EPILEPTIK', 'Epileptik')
HYPERTONIK, KARDIAK = t('HYPERTONIK', 'Hypertonik'), t('KARDIAK', 'Kardiak')
NEREAG = t('NEREAG_NA_TERAP', 'Nereaguje na terapii')
PREKOLAPS = t('PREKOLAPS', 'Prekolaps')

# společné pro Trauma a Dopravní nehodu
URAZ_RED = [t('AMPUTACE_KONČET', 'Amputace HK/DK', r'amputace'), t('AVPU-U_NEDÝCHÁ', ['AVPU-U', 'nedýchá'], r'AVPU-U nedýchá'),
            t('DUŠ_NEMŮŽ_MLUVI', 'Dušnost kritická', r'nemůže vůbec mluvit'), t('DUŠ_POUZE_SLOVO', 'Dušnost kritická', r'nemůže vůbec mluvit'),
            t('MAS_KRVÁ_NEZAST', 'Masivní krvácení nezastavitelné', r'Masivní'), t('POPÁL_ROZS/HLUB', 'Popálení/poleptání rozsáhlé/hluboké', r'popáleniny')]
BODY_DYCHA = t('AVPU-U_DÝCHÁ', ['AVPU-U', 'dýchá'], r'AVPU-U dýchá')
BODY_DITE = t('DÍTĚ_ SUSP_ANALG', 'Dítě - předpoklad potřeby analgezie/sedace', r'Dítě')
BODY_VETU = t('DUŠ_POUZE_VĚTU', 'Dušnost', r'pouze větu')
BODY_BRNENI = t('PARÉZ/BRNĚ_KONČ', 'Paréza/brnění končetin', r'Paréza')
BODY_PERFO = t('PERFO_DUTIN_POR', 'Perforační dutinové poranění', r'Perforační')
BODY_KRV = t('POK_KRVÁ_NEZAST', 'Pokračující krvácení většího rozsahu nezastavitelné', r'Pokračující')
BODY_PREJETI = t('PŘEJETÍ_VOZIDLE', 'Přejetí vozidlem', r'Přejetí')
BODY_ZAVAL = t('ZAVAL_TĚŽK_PŘED', 'Zavalení těžkými předměty', r'Zavalení')
BODY_ZLOM = [t('ZLOM_2_DL_KOST', 'Zlomenina 2 dlouhých kostí (femur, humerus, tibie)', r'2 a více dlouhých'), t('ZLOM_OTEVŘ_KOST', 'Otevřená zlomenina', r'Otevřená zlomenina')]
BODY_MAG = [t('AVPU-P', 'AVPU-P', r'AVPU-P'), t('POÚRAZ_ZMATENOS', 'Poúrazová zmatenost', r'zmatenost')]
BODY_KONC = t('ZÁVA_KRV_Z_KONČ', 'Závažné krvácení z končetin', r'Závažné krvácení')
G_PRSTY = t('AMPUTACE_PRSTŮ', 'Amputace prstů', r'prstů')
G_BEZ = t('BEZ_ZÁVAŽ_PŘÍZN', 'Bez závažných příznaků', r'Bez závažné|bez viditelného')
G_HRUD = t('BOLEST_HRUDNÍKU', 'Bolest hrudníku', r'Tupé trauma')
G_KOMOCE = t('KOMOCE_MOZKU', 'Komoční syndrom', r'Komoční')
G_RANY = t('OTEVŘENÉ_RÁNY', 'Otevřené rány', r'Otevřené rány')
G_OTRES = t('PSYCHICKÝ_OTŘES', 'Psychický otřes', r'psychický otřes')
G_KRV = t('NEZÁV_KRV_Z_KON', 'Nezávažné krvácení z končetin', r'Ošetřitelné')
G_ZAVR = t('ZLOM_ZAVŘENÁ', 'Zavřená zlomenina', r'Zavřená')


def g(*pairs):
    """Šedé dlaždice: „KÓD“ nebo „KÓD=Příznak z katalogu“."""
    return [t(p.split('=')[0], p.split('=')[1] if '=' in p else ()) for p in pairs]


SCREEN = {
    'Alergické reakce': [
        ('red', [U_NEDYCHA, NEMUZE, SLOVO, t('MASIVNÍ_OTOK_DC', 'Masivní otok DC')]),
        ('blue', [U_DYCHA, VETU, t('KOLABUJE_DÝCHÁ', 'Kolabuje'), t('MAS_OTOK_VZDÁLE', 'Masivní otok vzdálený')]),
        ('mag', [t('ANAFYL_V_ANAMNE', 'Anafylaxe v anamnéze'), AVPU_P, t('DUŠ_UDRŽÍ_KONVE', 'Dušnost'), NEREAG, t('ROZVOJ_<30MIN', 'Rychlý rozvoj')]),
        ('green', [AVPU_A, AVPU_V, t('CELK_STAV_DOBRÝ', 'Celkový stav dobrý'), t('KOŽNÍ_PROJEVY', 'Kožní projevy'), t('OTOK_RŮZNÝ/JINÝ', 'Otok různý/jiný')]),
        ('gray', g('BODAVÝ_HMYZ=Bodavý hmyz', 'LÉKY=Léky', 'NOXA_NEZNÁMÁ=Noxa neznámá', 'POTRAVINY=Potraviny')),
    ],
    'Arytmie': [
        ('red', [t('AS_<_30_MIN', (), r'TF < 30'), t('AS_>_200_MIN', (), r'TF < 30'), t('ICD_VÝBOJ_OPAK', 'Opakovaný ICD výboj (kardioverter)', r'Opakovaný výboj')]),
        ('blue', [t('AS_150-200_MIN', 'Akce srdeční 150-200 tepů/min', r'150'), t('AS_30-45_MIN', 'Akce srdeční 30-45 tepů/min', r'30-45'),
                  t('DUŠ_POUZE_VĚTU', 'Dušnost', r'klidovou dušností'), t('ICD_VÝBOJ_JEDEN', 'ICD výboj (kardioverter)', r'Izolovaný výboj'),
                  t('NÁHL_PALP_ZÁVAŽ', 'Náhle vzniklé silné palpitace', r'Náhle nově')]),
        ('green', [t('AS_NEPRAV_VNÍMA', 'Nepravidelně vnímaná srdeční akce', r'nepravidelně'), t('BEZ_ZÁVAŽ_PŘÍZN', 'Bez závažných příznaků', r'bez dalších'),
                   t('PALPIT_NEZÁVAŽN', 'Palpitace nepříjemně vnímané', r'Bušení srdce')]),
        ('gray', [HYPERTONIK, KARDIAK]),
    ],
    'Asistence': [
        ('green', [t('AUTOM_VOLÁNÍ', 'Automatické volání - bez možnosti ověřit stav', r'Reakce ze strany'),
                   t('eCALL', 'eCALL - bez možnosti ověřit stav', r'Reakce ze strany'), t('SMS', (), r'Reakce ze strany')]),
        ('gray', g('ASIST_HZS=Asistence u zásahu HZS', 'ASIST_PČR=Asistence u zásahu PČR', 'ASIST_MěP=Asistence u zásahu MěP', 'OTEVÍRÁNÍ_BYTU=Otevírání bytu')),
    ],
    'Baby box': [('blue', [t('DÍTĚ_V_BABYBOXU')])],
    'Bolest': [
        ('mag', [AVPU_P, t('ALTERUJE_KOLABU', 'Bolest alterující / zničující / kolabující', r'alterace'),
                 t('TLUM_BOL_PALIAT', 'Tlumení bolesti u paliativního pacienta', r'Tlumení')]),
        ('green', [AVPU_A, AVPU_V, t('BOLEST_OPAKOVAN', 'Bolest opakovaná', r'opakovaná'), t('KOLIKA', 'Kolika'), NEREAG, PREKOLAPS,
                   t('UROTECHN_POTÍŽE', 'Urotechnické potíže', r'PMK')]),
        ('gray', g('BOLEST_JINÁ=Bolest jiná', 'BŘICHO=Břicho', 'DK=Dolní končetina', 'HK=Horní končetina', 'HLAVA=Hlava', 'ORL=Bolest ORL oblasti',
                   'UROLOGICKÁ=Urologická bolest', 'ZÁDA=Záda', 'ZÁNĚT=Zánět')),
    ],
    'Bolesti na hrudi': [
        ('red', [SLOVO, NEMUZE, t('SpO2_<74%')]),
        ('blue', [t('STENOKA+PROPAGA', 'Stenokardie s propagací', r'Anginosní'), t('STENO+(PRE)KOLA', 'Stenokardie + kolabuje', r'Anginosní'),
                  t('DUŠ_POUZE_VĚTU', 'Dušnost', r'pouze větu'), t('SpO2_75-81%', (), r'75')]),
        ('mag', [t('DUŠ_UDRŽÍ_KONVE', 'Dušnost', r'udrží'), t('SpO2_82-93%', (), r'82'), t('STENOKA_0-6_HOD', 'Stenokardie 0-6 hod.trvající', r'0-6')]),
        ('green', [t('STENOKA_>6_HOD', 'Stenokardie nad 6 hod.trvající', r'nad 6'), t('BNH_RŮZNÁ/JINÁ', 'Bolest na hrudi jiná/lokalizov.', r'různé'),
                   t('DUŠ_NĚKOL_HODIN', 'Dušnost trvající několik hodin', r'Subjektivní'), t('DUŠ_POCITO/JINÁ', 'Dušnost pocitová', r'Subjektivní')]),
        ('gray', [DIABETIK, HYPERTONIK, KARDIAK]),
    ],
    'CMP': [
        ('blue', [t('AFÁZIE/DYSARTRI', 'Poruchy řeči (afázie/dysartrie)', r'FAST:'), t('ASYMETRIE_OBLIČ', 'Asymetrie obličeje', r'FAST:'),
                  t('HEMIPARÉZA', 'Hemiparéza', r'FAST:'), t('MONOPARÉZA', 'Monoparéza', r'FAST:'), t('PLEGIE_KONČ', 'Plegie končetiny', r'FAST:'),
                  t('POKLES_KOUTKU', 'Pokles koutku', r'FAST:'), t('VEDL_KRITÉR_>_2', '2 a více vedlejší kritéria', r'FAST:'),
                  t('FAST+_<_4,5_HOD', 'Příznaky trvající do 4,5 hodin', r'FAST pozitivní'), t('AVPU-U_DÝCHÁ', ['AVPU-U', 'dýchá'], r'AVPU-U'),
                  t('AVPU-P', 'AVPU-P', r'AVPU-P')]),
        ('green', [t('AVPU-V', 'AVPU-V', r'AVPU-V'), t('DVOJITÉ_VIDĚNÍ', 'Náhle vzniklé dvojité vidění', r'dvojité'),
                   t('NÁHLÉ_VERTIGO', 'Náhle vzniklé vertigo', r'vertigo'), t('OPOZICE_ŠÍJE', 'Náhle vzniklá opozice (ztuhlost) šíje', r'opozice'),
                   t('POR_ČITÍ_1/2_TĚ', 'Náhle vzniklé poruchy čití 1/2 těla', r'čití'), t('PRUDKÁ_CEFALEA', 'Náhle vzniklá prudká / atypická cefalea', r'cefalea'),
                   t('VÝP_1/2_ZOR_POL', 'Náhle vzniklý výpadek 1/2 zorného pole', r'zorného')]),
        ('gray', [DIABETIK, EPILEPTIK, HYPERTONIK]),
    ],
    'CZS': [
        ('green', [t('GERIATRIC_PACIE', 'Geriatrický pacient'), NEREAG, t('NEVOLNOST', 'Nevolnost (nespecifická)'), t('NEZVLÁDAJÍ_PÉČI', 'Nezvládají péči'),
                   t('ONKOLOGIC_PACIE', 'Onkologický pacient'), t('POLYMORN_OBTÍŽE', 'Chronické polymorfní obtíže'), PREKOLAPS,
                   t('SOCIÁLNÍ_PŘÍPAD', 'Sociální případ'), t('UROLOGIC_POTÍŽE', 'Urologické potíže')]),
    ],
    'Diabetické stavy': [
        ('mag', [AVPU_P, t('HYPOGLYK_NEREAG', ['Hypoglykémie ověřená', 'nereaguje'])]),
        ('green', [AVPU_A, AVPU_V, t('HYPERGLYKÉMIE', 'Hyperglykémie ověřená'), t('HYPOGLYK_REAGUJ', ['Hypoglykémie ověřená', 'reaguje']),
                   t('JINÉ_DIAB_POTÍŽ', 'Jiné diabetické potíže')]),
    ],
    'Dopravní nehoda': [
        ('red', URAZ_RED),
        ('blue', [BODY_DYCHA, t('ČEL_NÁR_VYS_RYC', 'Čelní náraz ve vysoké rychlosti', r'Čelní náraz'), BODY_DITE, BODY_VETU,
                  t('KATAPULT_Z_VOZI', 'Katapultáž z vozidla', r'Katapultáž'), BODY_BRNENI, BODY_PERFO, BODY_KRV, BODY_PREJETI,
                  t('SRAŽENÍ_VOZIDLE', 'Sražení vozidlem nad 35km/h', r'Sražení'), t('ZAKLÍNĚNÍ_VE_VO', 'Zaklínění ve vozidle', r'Zaklínění'), BODY_ZAVAL] + BODY_ZLOM),
        ('mag', BODY_MAG + [t('ROTACE_PŘES_STŘ', 'Rotace vozidla přes střechu', r'Rotace'), BODY_KONC]),
        ('green', [G_PRSTY, AVPU_A, AVPU_V, G_BEZ, G_HRUD, G_KOMOCE, G_KRV, G_RANY, G_OTRES, G_ZAVR]),
        ('gray', g('ALKOHOL=Alkohol', 'BÉREC=Bérec', 'BŘICHO=Břicho', 'BUS=Autobus', 'CYKLISTA=Cyklista', 'DK=Dolní končetina', 'HK=Horní končetina', 'HLAVA=Hlava',
                   'HRUDNÍK=Hrudník', 'CHODEC=Chodec', 'KOLENO=Koleno', 'KOLOBĚŽKA=Koloběžka', 'KOTNÍK=Kotník', 'KRK=Krk', 'LOKET=Loket', 'MOTOCYKLIS=Motocyklista',
                   'NA=Nákladní automobil', 'NOS=Nos', 'OA=Osobní automobil', 'OBLIČEJ=Obličej', 'OKO=Oko', 'PÁNEV=Pánev', 'PÁTEŘ=Páteř', 'PAŽE=Paže', 'PRSTY=Prsty',
                   'PŘEDLOKTÍ=Předloktí', 'RAMENO=Rameno', 'RUKA=Ruka', 'STEHNO=Stehno', 'UCHO=Ucho', 'VLAK=Vlak', 'ZÁDA=Záda')),
    ],
    'Dušnost': [
        ('red', [t('DUŠ_POUZE_SLOVO', 'Dušnost kritická', r'nemůže vůbec mluvit'), t('DUŠ_NEMŮŽ_MLUVI', 'Dušnost kritická', r'nemůže vůbec mluvit'), t('SpO2_<74%', (), r'74')]),
        ('blue', [t('DUŠ_POUZE_VĚTU', 'Dušnost', r'pouze větu'), t('SpO2_75-81%', (), r'75'), t('LARYNGITIDA', 'Laryngitida', r'LARYNGITID')]),
        ('mag', [t('DUŠ_UDRŽÍ_KONVE', 'Dušnost', r'udrží konverzaci'), t('SpO2_82-93%', (), r'82'), t('DUŠ_VOL_3.RUKA', 'Dušnost z volání z 3.ruky', r'3\.ruky')]),
        ('green', [t('DUŠ_NĚKOL_HODIN', 'Dušnost trvající několik hodin', r'několik hodin'), t('DUŠ_POCITO/JINÁ', 'Dušnost pocitová', r'Subjektivní'),
                   t('HYPERVENTICE', 'Hyperventiluje', r'Hyperventilace')]),
        ('gray', g('ASPIRACE=Aspirace', 'ASTMATIK=Astmatik', 'DIABETIK=Diabetik', 'HYPERTONIK=Hypertonik', 'CHOPN=CHOPN', 'KARDIAK=Kardiak',
                   'DDOT=Dlouhodobá domácí oxygenoterapie')),
    ],
    'Gynekologické stavy': [
        ('red', [t('POROZENÉ_DÍTĚ', 'Porozené dítě', r'porozené'), t('RODÍ_SE', 'rodí se', r'Porod v chodu')]),
        ('blue', [t('DUŠNOST_V_GRAVI', 'Dušnost v graviditě'), t('HYPERTENZ_V_GRA', 'Hypertenze v graviditě'),
                  t('KŘEČE_V_GRAVIDI', 'Křeče v souvislosti s graviditou'), t('ZÁV_KOMPL_GRAVI', 'Závažné komplikace v graviditě')]),
        ('mag', [t('KONTR_<_5_MIN', 'Kontrakce pod 5 minut')]),
        ('green', [t('BOLEST_PODBŘIŠK', 'Bolest v podbřišku', r'Všeobecné'), t('KONTR_>_5_MIN', 'Kontrakce nad 5 minut', r'kontrakce > 5'),
                   t('NEZÁV_KOMP_GRAV', 'Nezávažné komplikace v graviditě', r'Všeobecné'), t('ODTEK_PLOD_VODA', 'Odteklá plodová voda', r'odteklá')]),
        ('gray', g('GRAVIDITA=Gravidita', 'POROD=Porod')),
    ],
    'Horečka': [
        ('blue', [t('KOŽNÍ_SKVRNY', 'Rozvíjející se kožní skvrny'), t('OPOZICE_ŠÍJE', 'Opozice (váznutí) šíje'), t('SVĚTLOPLACHOST', 'Světloplachost')]),
        ('green', [NEREAG, t('TEPLOTA', 'Teplota')]),
    ],
    'Hypertenze': [('green', [NEREAG, PREKOLAPS]), ('gray', [KARDIAK, HYPERTONIK])],
    'Intoxikace': [
        ('red', [U_NEDYCHA, NEMUZE, SLOVO]),
        ('blue', [U_DYCHA, VETU]),
        ('mag', [AVPU_P]),
        ('green', [AVPU_A, AVPU_V]),
        ('gray', g('ALKOHOL=Alkohol', 'CO=Oxid uhelnatý', 'DROGY=Drogy', 'HOUBY', 'LÉKY=Léky', 'NOXA_JINÁ=Noxa jiná', 'NOXA_NEZNÁMÁ=Noxa neznámá', 'POTRAVINY=Potraviny')),
    ],
    'Jiné': [('green', [t('UROTECHN_POTÍŽE', 'Urotechnické potíže', r'urokatetr')]), ('yellow', [t('PODĚKOVÁNÍ')])],
    'Křečové stavy': [
        ('blue', [t('KŘEČE_FEBRILNÍ', 'Křeče febrilní', r'Febrilní'), t('KŘEČE_NEZNÁMÉ', 'Křeče bez známého původu', r'neznámého původu'),
                  t('KŘEČE_V_GRAVIDI', 'Křeče v souvislosti s graviditou', r'těhotenství'), t('PO_KŘ_NEPROBÍRÁ', 'neprobírá se', r'neprobírá'),
                  t('OPAK_KŘEČ_STAV', 'Opakovaný křečový stav', r'Opakovaný křečový stav')]),
        ('mag', [t('KŘEČE_EPILEPTIK', 'Epileptik', r'epileptik')]),
        ('green', [AVPU_A, AVPU_V, t('PO_KŘ_PROBÍRÁ', 'Po křečích', r'Probírá'), t('PO_KŘ_EPILEPTI', 'Po epileptickém záchvatu', r'Stav po epileptickém'),
                   t('TETANIE', 'Tetanie', r'tetanie')]),
        ('gray', [DIABETIK, EPILEPTIK]),
    ],
    'MU - MATRA 722': [
        ('red', [t('AKTIVNÍ_STŘELEC', 'AKTIVNÍ STŘELEC !!! DODRŽUJ BEZPEČNOST'), t('AUTOBUS_NEHODA', 'Nehoda autobusu'), t('BYTOVKA', 'Bytový dům'),
                 t('DOPRAVNÍ_NEHODA', 'Dopravní nehoda'), t('EPIDEMIE', 'Epidemie'), t('EVAKU_NEMOCNICE', 'Evakuace nemocnice'), t('INTOXIKACE', 'Intoxikace'),
                 t('LETADLO_NEHODA', 'Nehoda letadla'), t('NA', 'Nákladní automobil'), t('OA', 'Osobní automobil'), t('PANELÁK', 'Panelový dům'),
                 t('POVODEŇ', 'Povodeň'), t('POŽÁR', 'Požár'), t('PRŮMYSL_AREÁL', 'Průmyslový areál'), t('RD', 'Rodinný dům'),
                 t('TROLEJBUS_NEHOD', 'Nehoda trolejbusu'), t('ÚNIK_NEBEZ_LÁTK', 'Únik nebezpečných látek (CBRNE)'), t('VLAK_NEHODA', 'Nehoda vlaku'),
                 t('VÝBUCH', 'Výbuch')]),
    ],
    'Neúrazové krvácení': [
        ('red', [U_NEDYCHA]),
        ('blue', [U_DYCHA, t('ZÁVA_KRV_NEZAST', 'Kontinuální závažné nezastavitelné krvácení')]),
        ('mag', [AVPU_P, t('ZÁVA_KRV_Z_KONČ', 'Závažné krvácení z končetin')]),
        ('green', [AVPU_A, AVPU_V, t('JEDNORÁZ_KRVÁCE', 'Jednorázové krvácení'), t('NEZÁV_KRV_Z_KON', 'Nezávažné krvácení z končetin')]),
        ('gray', g('ENTERORHAGIE=Enterorhagie', 'GYNEKOLOGICKÉ=Gynekologické krvácení', 'HEMATEMEZA=Hemateméza', 'HEMOPTÝZA=Hemoptýza', 'MELÉNA=Meléna',
                   'ORL=ORL krvácení', 'UROLOGICKÉ=Urologické krvácení', 'VARIXY=Krvácení z varixu')),
    ],
    'Neurologické stavy': [
        ('green', [t('HYPERVENTILACE', 'Hyperventilace'), t('PARESTEZIE', 'Parestezie'), PREKOLAPS, t('TŘES', 'Třes'), t('VERTIGO', 'Vertigo'),
                   t('ZMATENOST', 'Zmatenost bez anamnézy')]),
        ('gray', [DIABETIK, EPILEPTIK, HYPERTONIK]),
    ],
    'Oběšení': [
        ('red', [U_NEDYCHA, NEMUZE, SLOVO, t('STÁLE_VISÍCÍ', 'Nalezen stále visící')]),
        ('blue', [U_DYCHA, VETU, BRNENI, t('PO_ODŘÍZNUTÍ')]),
        ('mag', [AVPU_P]),
        ('green', [AVPU_A, AVPU_V]),
    ],
    'Ostatní': [],
    'Popálení, poleptání': [
        ('red', [t('DUŠ_NEMŮŽ_MLUVI', 'Dušnost kritická', r'dušnost'), t('DUŠ_POUZE_SLOVO', 'Dušnost kritická', r'dušnost'),
                 t('MASIVNÍ_POP_ORL', 'Závažné popáleniny ORL oblasti', r'Masivní'), t('POPÁL_ROZS/HLUB', 'Popálení/poleptání rozsáhlé/hluboké', r'Hluboké'),
                 t('VÝBUCH', 'Výbuch', r'Výbuch')]),
        ('blue', [t('POPÁL_DÍTĚ', 'Popáleniny dítěte', r'dětí'), t('POPÁL_DOSP_>_9%', 'Popáleniny dospělý nad 9%', r'dětí'),
                  t('POPÁL_EL_PROUD', 'Elektrický proud', r'El\.proudem'), t('POPÁL_GENITÁL', (), r'genitál'),
                  t('ZÁVAŽ_POP_OBLIČ', 'Závažné popáleniny obličeje', r'obličej'), t('ZÁVAŽ_POP_ORL', 'Závažné popáleniny ORL oblasti', r'závažné popáleniny ORL')]),
        ('green', [t('POPÁL_DOSP_<_9%', 'Popáleniny dospělý pod 9%'), t('POPÁL_POVRCHOVÉ', 'Popáleniny povrchové')]),
        ('gray', g('BŘICHO=Břicho', 'DK=Dolní končetina', 'HK=Horní končetina', 'HLAVA=Hlava', 'HRUDNÍK=Hrudník', 'RUKA=Ruka', 'ZÁDA=Záda')),
    ],
    'Porucha vědomí': [
        ('red', [t('AVPU-U_NEDÝCHÁ', ['AVPU-U', 'nedýchá'], r'AVPU-U nedýchá'), t('GASPING', 'Gasping', r'AVPU-U nedýchá'), t('CHRČÍ', 'Chrčí', r'AVPU-U nedýchá'),
                 t('POUŽITÍ_AED', 'Použití AED', r'TANR indikován'), t('NZO_SPATŘENÁ', (), r'Spatřený')]),
        ('blue', [t('AVPU-U_DÝCHÁ', ['AVPU-U', 'dýchá'], r'AVPU-U'), t('STÁLE_KOLABUJE', 'Opakovaný kolaps', r'kolabuje')]),
        ('mag', [t('AVPU-P', 'AVPU-P', r'AVPU-P')]),
        ('green', [t('AVPU-A', 'AVPU-A', r'AVPU-A'), t('AVPU-V', 'AVPU-V', r'AVPU-V'), t('BEZV_OHLEDÁNÍ', 'ohledání', r'zemřelého'),
                   t('LEŽ_OSOB_STAV_?', 'Ležící osoba', r'Ležící'), t('PO_KOLAPSU', 'Po kolapsu', r'po kolapsu'), t('PREKOLAPS', 'Prekolaps', r'prekolaps')]),
        ('gray', [DIABETIK, EPILEPTIK, KARDIAK]),
        ('orange', [t('KANDIDÁT_ECPR')]),
    ],
    'Posouzení stavu': [('gray', g('NA_ŽÁDOST_PČR=Na žádost PČR'))],
    'Převoz': [
        ('orange', [t('NA_VYŠŠÍ_PRACOV', 'Na vyšší pracoviště'), t('PRODLE_INTERVEN', 'Navazuje intervence'), t('PRODLE_TRIAGE+', 'Triage pozitivita'),
                    t('PRODLE_NEODKLAD', 'Akutní - nesnese odkladu')]),
        ('teal', [t('GCS_<_NEBO_=_12', 'GCS pod 12', r'^GCS 12'), t('VENTILA_PODPORA', 'Dýchání s ventilační podporou'), t('UPV_ANO', 'Pacient na UPV', r'Pacient na UPV'),
                  t('SpO2_s_O2_<_90%', 'SpO2 s O2 pod 90%', r'SpO2 pod 90'), t('OBĚH_NESTABILNÍ', 'Oběhově nestabilní', r'oběhové nestability'),
                  t('OBĚH_VAZOAKTIV', 'Kontinuálně vazoaktivní léky', r'oběhové nestability'), t('OBĚH_PODPORA', 'Kontinuálně podpora oběhu', r'oběhové nestability'),
                  t('AKS_<_3H_OD_DG', 'AKS do 3 hodin od diagnózy', r'infarkt'), t('POLYTRAUMA_ANO', 'Polytrauma', r'^Polytrauma'),
                  t('NEOŠETŘITEL_ŽOK', 'Neošetřitelný ŽOK (velké cévy/GIT/GYN)', r'Neošetřit'), t('INKUBÁTOR_TÝM', 'Patologický novorozenec s NEO lékařem', r'inkubátoru'),
                  t('POPÁL_ANALGOSED', 'Rozsáhlé popáleniny s analgosedací', r'popáleniny'), t('KONTRAKC_<_5MIN', 'Hrozící porod kontrakce pod 5 min', r'kontrakce pod 5'),
                  t('TOKOLÝZA_ANO', 'Kontinuálně tokolýza', r'tokolýz')]),
        ('blue', [t('CMP_V_TER_OKNĚ', 'CMP triage pozitivní', r'specializované'), t('PRODL_+_LÉKAŘ', 'Časové prodlení + lékař', r'časového prodlení')]),
        ('olive', [t('MEZIKRAJSKÝ', 'Mezikrajský převoz'), t('MEZISTÁTNÍ'), t('VNITRO', 'Vnitronemocniční převoz')]),
        ('orange', [t('MEDITRANS', 'Předáno MEDITRANSU')]),
        ('gray', g('CŽK=CŽK', 'DÁVKOVAČ=Dávkovač', 'HRUDNÍ_SÁNÍ=Hrudní sání', 'INKUBÁTOR=Inkubátor', 'KYSLÍK=Kyslík', 'MONITOR=Monitor', 'NOSÍTKA=Nosítka',
                   'OXYMETR=Oxymetr', 'PMK=PMK', 'PŽK=PŽK', 'TSK=Tracheostomická kanyla', 'VAKUOVÁ_MATRACE=Vakuová matrace', 'VENTILÁTOR=Ventilátor')),
    ],
    'Psychiatrické stavy': [
        ('blue', [t('HALUC/BLUD+AGRE', 'Halucinace / bludy + agrese', r'agrese vůči'), t('SUICID_POK_ZÁVA', 'Suicidální pokus závažný', r'pokus o sebevraždu')]),
        ('mag', [t('HALUCINAC/BLUDY', 'Halucinace / bludy', r'bez agrese')]),
        ('green', [t('AKUTNÍ_ÚZKOST', 'Akutní úzkost'), t('DEPRESE', 'Depresivní stav', r'deprese'), t('HYPERVENTILACE', 'Hyperventilace', r'hyperventilace'),
                   t('POUZE_AGRESE', 'Izolovaná agrese', r'izolovaná agrese'), t('STRES_REAKCE', 'Stresová reakce na psychickou zátěž', r'stresová reakce'),
                   t('SUICID_ÚMYSLY', 'Suicidální úmysly'), t('ZMATENOST', 'Zmatenost bez anamnézy', r'Zmatenost')]),
    ],
    'Technická jízda': [],
    'Tonutí': [
        ('red', [U_NEDYCHA, NEMUZE, SLOVO, t('TOPÍ_SE_VE_VODĚ', (), r've vodě')]),
        ('blue', [U_DYCHA, VETU, t('NA_BŘEHU_PO_TON', 'Na břehu po tonutí'), BRNENI, t('VYKAŠLÁVÁ_VODU', 'Vykašlává vodu')]),
        ('mag', [AVPU_P]),
        ('green', [AVPU_A, AVPU_V]),
    ],
    'Trauma': [
        ('red', URAZ_RED),
        ('blue', [BODY_DYCHA, BODY_DITE, BODY_VETU, t('PÁD_DÍTĚ_>3xVÝŠ', 'Pád z výše > 3 x výška dítěte', r'trojnásobek'),
                  t('PÁD_Z_VÝŠE_>6M', 'Pád z výše > 6 m', r'Pád z výše'), BODY_BRNENI, BODY_PERFO, BODY_KRV, BODY_PREJETI, BODY_ZAVAL] + BODY_ZLOM),
        ('mag', BODY_MAG + [BODY_KONC]),
        ('green', [G_PRSTY, AVPU_A, AVPU_V, G_BEZ, G_HRUD, G_KOMOCE, t('KRČEK_STEH_KOST', 'Krček stehnní kosti', r'zlomenina'),
                   t('LUXACE_KLOUBU', 'Luxace kloubu', r'vykloubení'), G_RANY, t('PÁD_Z_VÝŠE_<6M', 'Pád z výše < 6 m'), G_OTRES, G_KRV, G_ZAVR]),
        ('gray', g('ALKOHOL=Alkohol', 'BÉREC=Bérec', 'BODNÉ_PORANĚNÍ=Bodné poranění', 'BŘICHO=Břicho', 'CIZÍ_TĚLESO=Cizí těleso', 'CYKLISTA=Cyklista',
                   'DK=Dolní končetina', 'ELEKTR_PROUD=Elektrický proud', 'HK=Horní končetina', 'HLAVA=Hlava', 'HRUDNÍK=Hrudník', 'CHODEC=Chodec', 'KOLENO=Koleno',
                   'KOLOBĚŽKA=Koloběžka', 'KOTNÍK=Kotník', 'KRK=Krk', 'LOKET=Loket', 'NAPADENÍ=Napadení', 'NAPADENÍ_ZVÍŘET=Napadení zvířetem', 'NOS=Nos',
                   'OBLIČEJ=Obličej', 'OKO=Oko', 'PÁD=Pád', 'PÁNEV=Pánev', 'PÁTEŘ=Páteř', 'PAŽE=Paže', 'PODCHLAZENÍ=Podchlazení', 'PRSTY=Prsty',
                   'PŘEDLOKTÍ=Předloktí', 'RAMENO=Rameno', 'RUKA=Ruka', 'STEHNO=Stehno', 'STŘELNÉ_PORANĚN=Střelné poranění', 'UCHO=Ucho', 'ZÁDA=Záda')),
    ],
    'VNN': [],
    'Vstřícná jízda': [('gray', g('NAPROTI_RZP', 'NAPROTI_RLP', 'RV_NAPROTI_RZP'))],
    'Zvracení/průjem': [
        ('green', [t('BOLEST_BŘICHA', 'Bolest břicha', r'Zvracení'), t('DEHYDRATACE', 'Dehydratace', r'dehydratace'), t('NEREAG_NA_TERAP', 'Nereaguje na terapii', r'nereaguje'),
                   t('OPAK_PRŮJEM', 'Opakovaný průjem', r'průjem opakovaný'), t('OPAK_ZVRACENÍ', 'Opakované zvracení', r'Zvracení opakované'),
                   t('PREKOLAPS', 'Prekolaps', r'prekolaps'), t('TEPLOTA', 'Teplota', r'doprovodný'), t('ZHORŠENÍ_STAVU', 'Zhoršení stavu', r'zhor')]),
    ],
}

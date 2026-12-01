// Test pavouka z cihliček (calltaker/cihly.js + src/cihly.json): každá cihla je dosažitelná dvěma kliky, barvy odpovídají naléhavosti.
const path = require('path'), R = path.join(__dirname, '..');
const D = require(path.join(R, 'src/data.js')), DATA = require(path.join(R, 'src/cihly.json')), C = require(path.join(R, 'calltaker/cihly.js'));
let fail = 0; const ok = (c, m) => { if (!c) { fail++; console.log('CHYBA:', m); } else console.log('ok:', m); };
const known = [...new Set((D.indications || D.ZOS_DATA.indications).map(i => i.klasif))];
const sp = C.create(DATA, { klasifs: known });
const first = sp.page([]);
ok(first.step === 'indikace' && first.tiles.length === DATA.tiles.length && first.tiles.length >= 28, 'první stránka: ' + first.tiles.length + ' dlaždic indikace');
ok(new Set(first.tiles.map(t => t.id)).size === first.tiles.length && new Set(DATA.bricks.map(b => b.id)).size === DATA.bricks.length, 'id dlaždic i cihel jsou jedinečná');
ok(first.tiles.every(t => t.sheetLabel && t.kinds.length), 'dlaždice mají skupinu a barvy cihel');
let bad = 0, cnt = { n1: 0, n2: 0, n2di: 0, n3: 0, n4: 0 }, unmatched = new Set();
for (const t of DATA.tiles) {
  const pg = sp.page([t.id]);
  if (pg.step !== 'cihly' || pg.tiles.length !== t.bricks.length) { bad++; console.log('  stránka cihel:', t.label); continue; }
  for (const bt of pg.tiles) {
    const r = sp.result([t.id, bt.id]), end = sp.page([t.id, bt.id]);
    cnt[bt.kind]++;
    if (!r || end.step !== 'vysledek' || r.n !== bt.n || r.dyn !== bt.dyn || !bt.lines.length || !bt.crew) { bad++; console.log('  cihla:', t.label, bt.id); continue; }
    if (bt.kind === 'n1' && bt.n !== 1) bad++;
    if (bt.kind === 'n2di' && !(bt.dyn && bt.n === 2 && bt.crew === 'DI')) bad++;
    if (bt.dyn && bt.kind !== 'n2di') bad++;
    if (bt.kind === 'n3' && bt.n !== 3) bad++;
    if (bt.kind === 'n4' && !(bt.n === 4 && r.planovane)) bad++;
    if (!known.includes(r.klasif)) unmatched.add(r.klasif);
  }
}
ok(bad === 0, 'každá cihla se dá vybrat a má správné N, barvu, posádku a text');
ok(DATA.bricks.length === 91 && cnt.n1 > 5 && cnt.n2 > 10 && cnt.n2di > 5 && cnt.n3 > 10 && cnt.n4 > 0, 'počty cihel: ' + JSON.stringify(cnt));
ok(C.engineKlasif('NZO - spatřená', known) === known.find(k => /NZO/.test(k)) && C.engineKlasif('Zvracení / průjem', known) === 'Zvracení/průjem' && C.engineKlasif('Popálení, poleptání', known) === 'Popálení, poleptání', 'názvy klasifikací se mapují na klasifikace generátoru');
console.log('  bez ekvivalentu v generátoru (zůstane název z tabulky):', [...unmatched].join(', '));
const nz = sp.page([first.tiles[0].id]).tiles[0], r1 = sp.result([first.tiles[0].id, nz.id]);
ok(JSON.stringify(sp.result([first.tiles[0].id, nz.id])) === JSON.stringify(r1) && r1.cihla === true && r1.symptoms.length === 0, 'deterministické, bez příznaků a bez pravděpodobností');
const dnt = DATA.tiles.find(t => /Dopravní nehoda/.test(t.label)), dnb = sp.page([dnt.id]).tiles;
ok(dnb.length === 4 && dnb.some(b => b.kind === 'n1') && dnb.some(b => b.kind === 'n2') && dnb.some(b => b.kind === 'n2di') && dnb.some(b => b.kind === 'n3'), 'dopravní nehoda: červená, modrá, růžová a zelená cihla');

// obrazovka Náběr případu: dlaždice podle skutečné obrazovky (kódy, barvy, pořadí) a doporučení podle nejvyšší barvy
const it = C.createIntake(DATA, { klasifs: known }), names = it.classifications().map(c => c.name);
const tiles = k => it.chipsFor(k).tiles, codes = (k, col) => tiles(k).filter(x => x.col === col).map(x => x.c);
const id = (k, c) => tiles(k).find(x => x.c === c).id, ev = (k, ...c) => it.evaluate(c.map(x => id(k, x)));
{
  ok(names.length === 33 && ['Ostatní', 'Baby box', 'VNN', 'MU - MATRA 722', 'Zvracení/průjem'].every(x => names.includes(x)) && !names.includes('NZO – spatřená'), 'klasifikací v rozbalovači: ' + names.length + ', názvy jako ve skutečném systému');
  const all = names.flatMap(tiles), KIND = { red: 'n1', blue: 'n2', mag: 'n2di', green: 'n3' };
  ok(all.length === 487, 'dlaždic klasifikací: ' + all.length);
  ok(names.every(k => new Set(tiles(k).map(x => x.c)).size === tiles(k).length) && all.every(x => x.c.length <= 24 && x.t && x.kind === (KIND[x.col] || null)), 'jedinečné kódy, text pod myší a barva odpovídá bloku tabulky (ostatní barvy bez naléhavosti)');
  ok(['Ostatní', 'Technická jízda', 'VNN'].every(k => tiles(k).length === 0) && it.chipsFor('neznámá').tiles.length === 0, 'Ostatní, Technická jízda a VNN mají jen univerzální cihly');
}
{
  const dn = 'Dopravní nehoda', red = 'AMPUTACE_KONČET', blue = 'KATAPULT_Z_VOZI', pink = 'ROTACE_PŘES_STŘ', green = 'KOMOCE_MOZKU';
  ok(ev(dn, green, blue, red).n === 1 && ev(dn, green, blue, red).kind === 'n1', 'červená vyhrává nad modrou a zelenou (N1)');
  ok(ev(dn, green, blue).n === 2 && ev(dn, green, pink).kind === 'n2di' && ev(dn, green, pink).dyn === true, 'modrá > růžová DI > zelená; růžová je jen možnost dynamiky');
  ok(ev(dn, blue, pink).kind === 'n2' && !ev(dn, blue, pink).dyn, 'modrá N2 vyhrává nad růžovou');
  ok(it.evaluate([]) === null && it.evaluate(['u:5']) === null && it.evaluate(['u:0']).n === 1, 'bez cihličky žádné doporučení; TANR doporučí N1; poznámkové cihly nic nedoporučí');
  ok(ev(dn, red).crew.length > 0 && it.universal.length === 24 && ev(dn, 'HLAVA') === null, 'doporučení nese typ posádky; šedá nic nedoporučí; univerzálních cihel je 24');
  ok(['Intoxikace', 'Porucha vědomí', 'Oběšení', 'Tonutí'].every(k => ev(k, 'AVPU-A').n === 3 && ev(k, 'AVPU-P').kind === 'n2di'), 'AVPU-A je zelená a AVPU-P růžová (dřív doporučovaly N1)');
  ok(ev('Porucha vědomí', 'CHRČÍ').n === 1 && ev('Porucha vědomí', 'NZO_SPATŘENÁ').crew.join() === 'RLP,LZS', 'CHRČÍ je červená; NZO_SPATŘENÁ doporučí RLP a LZS');
}
{
  const p = 'Převoz';
  ok(codes(p, 'teal').length === 14 && codes(p, 'teal').every(c => { const r = ev(p, c); return r.doctor && r.n === null && !r.dyn && r.crew.join() === 'RLP,RV,RZP'; }), 'tyrkysové dlaždice doporučí lékaře (RLP či RV+RZP), naléhavost neurčují');
  ok(ev(p, 'CMP_V_TER_OKNĚ').crew.join() === 'RZP' && ev(p, 'CMP_V_TER_OKNĚ', 'UPV_ANO').n === 2 && ev(p, 'CMP_V_TER_OKNĚ', 'UPV_ANO').crew.join() === 'RLP,RV,RZP', 'doprovod přebije posádku bez lékaře, N zůstane z modré');
  ok(ev(p, 'PRODL_+_LÉKAŘ', 'UPV_ANO').crew.join() === 'RV,RZP', 'blok s lékařem si posádku ponechá');
  const info = [...[...codes(p, 'orange'), ...codes(p, 'olive')].map(c => [p, c]), ['Porucha vědomí', 'KANDIDÁT_ECPR'], ['Jiné', 'PODĚKOVÁNÍ']];
  ok(info.length === 10 && info.every(([k, c]) => ev(k, c) === null), 'oranžové, olivové, ECPR a poděkování jsou jen informační');
  ok(tiles(p).map(x => x.col).filter((v, i, a) => v !== a[i - 1]).join() === 'orange,teal,blue,olive,orange,gray', 'Převoz: pořadí barev jako na obrazovce');
}
// příznaky z katalogu: Upřesnění tvoří skutečné příznaky, ne text cihly
{
  const all = names.flatMap(tiles), withS = all.filter(x => x.s.length).length;
  ok(withS > 450 && withS < all.length, 'dlaždice s příznakem z katalogu: ' + withS + ' z ' + all.length);
  const cat = require(path.join(R, 'src/symptoms.json')).symptomCatalog.map(x => x.replace(/^[^A-Za-zÀ-ž0-9]+/, '').trim().toLowerCase());
  ok(all.every(x => x.s.every(n => cat.includes(n.toLowerCase()))), 'každý příznak dlaždice existuje v katalogu příznaků');
  const sym = (k, c) => tiles(k).find(x => x.c === c).s.join();
  ok(sym('Dopravní nehoda', 'AVPU-A') === 'AVPU-A' && sym('Dopravní nehoda', 'OTEVŘENÉ_RÁNY') === 'Otevřené rány' && sym('Dopravní nehoda', 'HK') === 'Horní končetina' && sym('Intoxikace', 'HOUBY') === '', 'příznaky barevných i šedých dlaždic (bez příznaku jdou do poznámky)');
}
// přesné sady podle fotek skutečné obrazovky
{
  ok(codes('Křečové stavy', 'blue').join() === 'KŘEČE_FEBRILNÍ,KŘEČE_NEZNÁMÉ,KŘEČE_V_GRAVIDI,PO_KŘ_NEPROBÍRÁ,OPAK_KŘEČ_STAV' && codes('Křečové stavy', 'mag').join() === 'KŘEČE_EPILEPTIK' && codes('Křečové stavy', 'green').join() === 'AVPU-A,AVPU-V,PO_KŘ_PROBÍRÁ,PO_KŘ_EPILEPTI,TETANIE', 'Křečové stavy: modré, růžová a zelené');
  ok(codes('Dušnost', 'gray').join() === 'ASPIRACE,ASTMATIK,DIABETIK,HYPERTONIK,CHOPN,KARDIAK,DDOT' && codes('Arytmie', 'red').join() === 'AS_<_30_MIN,AS_>_200_MIN,ICD_VÝBOJ_OPAK', 'Dušnost a Arytmie');
  ok(['Trauma', 'Dopravní nehoda'].map(k => tiles(k).length).join() === '69,66' && codes('Trauma', 'gray').length === 35 && codes('Dopravní nehoda', 'gray').length === 32, 'Trauma a Dopravní nehoda včetně všech šedých');
  ok(codes('MU - MATRA 722', 'red').length === 19 && codes('Vstřícná jízda', 'gray').join() === 'NAPROTI_RZP,NAPROTI_RLP,RV_NAPROTI_RZP', 'MU a Vstřícná jízda');
}
// bodování: každou klasifikaci generátoru jde na obrazovce vybrat (přímo nebo přes uznaný ekvivalent)
{
  const src = require('fs').readFileSync(path.join(R, 'src/sim-calltaker.js'), 'utf8').split(/\r?\n/).filter(l => /^(const ctNorm|const CT_KLASIF_ALIAS|function ctKlasifOk)/.test(l)).join('\n');
  const klasifOk = new Function(src + '\nreturn ctKlasifOk;')();
  const chybi = known.filter(k => !it.classifications().some(c => klasifOk(c.engine, k)));
  ok(chybi.length === 0, 'všechny klasifikace generátoru jdou vybrat' + (chybi.length ? ': chybí ' + chybi.join(', ') : ''));
  ok(klasifOk('Porucha vědomí', 'NZO – spatřená') && !klasifOk('Dušnost', 'NZO – spatřená'), 'u spatřené NZO se uznává Porucha vědomí');
}
console.log(fail ? 'SELHALO: ' + fail : 'cihly test OK'); process.exit(fail ? 1 : 0);

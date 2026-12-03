# Perezigami · guia tècnica

## Tecnologia
- **Joc:** Three.js 0.160 (CDN jsdelivr, amb `three/addons` per a GLTFLoader, SkeletonUtils, ConvexGeometry i MeshoptDecoder). Un HTML de codi i els models i les fotos en fitxers a part, perquè al mòbil carregui ràpid (abans era un sol HTML de 26 MB).
- **Models existents:** granota v15 i capgròs v1 (Blender 5.x, `bpy`) i GLB de TripoSR (ànec, aranya, blauet…).
- **Models nous (v21):** `tools/models/kit.py`, kit d'origami en Python (envolupant convexa de punts clau, color per cara a `COLOR_0`, paper mat). No cal Blender.
- **Optimització:** `tools/optimize.py` (Pillow + gltfpack): textures JPEG, malla comprimida amb meshopt, versió mòbil simplificada.

## Estructura
- `src/perezigami.html`: codi del joc. `src/perezigami_v20_original.html`: la v20 del Drive, intacta (punt de partida).
- `assets/glb_original/`: GLB tal com eren dins la v20. `assets/glb_nous/`: GLB nous sense optimitzar.
- `models/hd/`: models per a l'ordinador (textura fins a 1024 px). `models/mobil/`: models per a la versió lleugera (textura de 512 px, malla de ~2.500 triangles com a màxim).
- `fotos/`: fotos del quadern.
- `tools/split.py`: separa un HTML amb dades incrustades. `tools/optimize.py`: GLB → `models/hd` i `models/mobil`. `tools/build.py`: genera `dist/`. `tools/models/`: kit i generador dels models nous. `tools/viewer/models.html`: visor dels models. `tools/test_game.py`: proves automàtiques.

## Com es carreguen els models
- `LITE` (versió lleugera, automàtica al mòbil) tria la carpeta: `models/mobil/` o `models/hd/`.
- A `dist/`, cada GLB es publica com a mòdul JS (`export default "<base64>"`) i el joc el carrega amb `import()`: l'allotjament dels artifacts de Claude no serveix fitxers `.glb`. Els `.glb` de debò són a `models/` i `assets/`.
- En obrir el joc només s'esperen granota, capgròs i peix. La resta es baixa en segon pla per ordre de capítol (`ALL_MODELS`).
- `startChapter(n)` espera els models de `CHAPTER_MODELS[n]` (amb l'avís «Carregant les figures de paper…»). Si en falta algun, `makeImported()` torna un grup buit i l'omple quan arriba.
- El quadern espera que hi hagi tots els models (`ALL_READY`) abans de fer les miniatures.
- **Per afegir un model:** desa el GLB a `assets/glb_nous/`, executa `tools/optimize.py`, afegeix-ne el nom a `ALL_MODELS` i al capítol de `CHAPTER_MODELS`, i fes-lo servir amb `makeImported('nom', mida)` (la mida és la dimensió més gran, en unitats del joc).

## Com executar-lo
1. `python3 tools/optimize.py` (només si han canviat els GLB) i `python3 tools/build.py`.
2. Publicar o servir la carpeta `dist/` sencera (index.html + models + fotos). Cal internet per al three.js. Obrir `index.html` directament amb doble clic no carrega els models: cal un servidor (per exemple `python3 -m http.server` dins `dist/`) o publicar-ho.

## Com provar-lo
`python3 tools/test_game.py` prova l'ordinador i el mòbil: menú, capítols 1-8 i quadern, sense errors a la consola. `python3 tools/shoot_viewer.py` fa una captura del visor de models. Les dues proves necessiten `tools/test_deps` (`npm i three@0.160.0`).

## Convencions
Identificadors en anglès, comentaris i textos en català. Dins el joc no surt mai la paraula «Gallecs». Models: Y amunt, el davant cap a +Z, origen a terra; unitat dels GLB nous = 1 granota adulta (1,00 G).

## Models amb esquelet
- **Granota:** ossos `arrel`, `cos`, `cap`, `gola`, `cua`; potes del darrere `cuixa`, `genoll`, `canyella`, `peu`, `dits_peu`; del davant `bras`, `avantbras`, `ma` (sufix `.L`/`.R`). Animacions: `repos`, `saltet`, `salt`, `nedar`, `surar`.
- **Capgròs:** ossos `cap`, `cua1`, `cua2`, `cua3`; el joc gira la cua.
- **Models nous:** no tenen esquelet, però les parts mòbils són nodes amb nom (`cap`, `cua`, `pota.DL`, `ala.L`, `roda.TL`, `aspes`…) per poder-les animar des del codi.

## Proves bàsiques (han de funcionar sempre)
1. El menú s'obre i cada capítol, de l'1 al 8, arrenca sense errors.
2. Cap. 1: l'ou es trenca amb 10 clics. A dins es veu l'embrió de capgròs.
3. Cap. 2 i 3: el capgròs neda i mou la cua. Al cap. 3 té potes.
4. Cap. 4: la granoteta té cua i, en acabar, la cua es plega.
5. Cap. 5 a 8: l'Impuls fa el salt gran; caminar fa saltets; a l'aigua neda o sura; el rauc infla la gola.
6. Cap. 7: vaques, anyells i tractors (GLB) es veuen; els tractors fan llum.
7. Quadern: les figures surten i giren.
8. Versió lleugera (Ajustaments o mòbil): fa servir `models/mobil/` i funciona igual.

## Repositori
Git local de la sessió. L'historial complet és a `perezigami.bundle` (`git clone perezigami.bundle perezigami`). GitHub del projecte: `marcalmora72/granota` (sense accés des d'aquesta sessió).

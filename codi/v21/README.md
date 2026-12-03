# Perezigami · La vida de la granota

Joc en 3D d'estil papiroflèxia sobre la vida d'una granota verda, d'ou a adulta, en vuit capítols. Forma part del projecte de promoció de Gallecs.

## Requisits
Un navegador modern amb WebGL i connexió a internet (three.js es carrega del CDN).

## Instal·lació i execució
La carpeta `dist/` és el joc sencer. Publica-la tal com és (index.html, `models/`, `fotos/`) o serveix-la en local:

```
cd dist && python3 -m http.server 8000
```

i obre http://localhost:8000. Per regenerar-la: `python3 tools/build.py`.

## Controls
A D (← →) giren · W S pugen i baixen (nedant) o avancen i reculen (a terra) · Espai: Impuls · E: menja · R: rauca · Q: avanç automàtic · M: quadern · Esc: menú. Al mòbil: palanca a l'esquerra i disc Impuls · Menja · Rauc a la dreta.

## Documentació
- Disseny: `claude/disseny-joc-granota-gallecs.md` (projecte «granota»), que fa de GDD.
- Producció 3D, paleta i escales: `Bíblia de producció PEREZIGAMI v2.2.md`.
- Guia tècnica: `AGENTS.md`. Estat: `PROGRES.md`. Origen dels models: `CREDITS.md`.

# Mireya Sanya logo: black swan concepts

Four concept directions, each as icon, horizontal lockup, stacked lockup and favicon (SVG, text outlined in Newsreader so no font is needed):

| Direction | Files |
|---|---|
| A · Eclipse: black swan crossing a champagne moon | `concepts/eclipse-*.svg` |
| B · The Line: one unbroken champagne stroke | `concepts/line-*.svg` |
| C · Odile: raised blade feathers, crimson beak | `concepts/odile-*.svg` |
| D · The Mirror: swan neck cut from a couture arch | `concepts/arch-*.svg` |

## Round 2 (more drama), `round2/`

| Direction | Files |
|---|---|
| E · Unfurled: heraldic swan, wings thrown open in gold blades, crown | `round2/unfurled-*.svg` |
| F · Odile: head against a gold sunburst, ruffled collar, crimson eye | `round2/portrait-*.svg` |
| G · Swan Lake: two swans, necks forming a heart, mirrored in water | `round2/lake-*.svg` |
| H · The Train: wing sweeps into a couture train of gold feathers | `round2/train-*.svg` |

Round 1 (above, `concepts/`) was judged too basic.

Status: concepts only, waiting for a pick. Once a direction is chosen, the polished finals go into the theme as flat files in `assets/` (Shopify does not allow subfolders there), e.g. `assets/logo-mark.svg`, `assets/logo-horizontal.svg`, `assets/favicon.svg`.

`brand/` is excluded from the Shopify theme via `.shopifyignore`. `source/` holds the scripts that generate the SVGs (needs fontTools and a static Newsreader instance).

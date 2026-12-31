# Code and rebuilding

| Path | What it holds |
| --- | --- |
| `espalier/program.py` | Site, floors, rooms, rack layout. Change this first |
| `espalier/sun.py` | Sun on every face, by month |
| `espalier/farm.py` | Crops, energy, water, glass, the town |
| `espalier/crops.py`, `cropsheet.py` | Crop library, its economics and its workbook sheets |
| `espalier/plants.py`, `showroom.py` | How each plant looks at any age, and the crops IFC file |
| `espalier/people.py` | Produce, buyers, jobs |
| `espalier/structure.py` | Wind, columns, slab, foundation |
| `espalier/model.py`, `geo.py` | The IFC model |
| `proforma.py` | The workbook, and every what-if run |
| `draw.py` | The drawing set |
| `espalier/town.py`, `town_model.py`, `proforma_town.py`, `draw_town.py` | The one-town building: sums, IFC, workbook, drawings |
| `testroom.py` | The year-long test room: budget, calendar, log and go-or-stop check |
| `tools/` | Web model, pictures, text and site |
| `tests/` | Checks on the sums and the model |

```sh
git clone https://github.com/ibuilder/espalier && cd espalier
git clone --depth 1 https://github.com/ibuilder/massing
pip install -r requirements.txt
export PYTHONPATH=massing/services/data/src:.
python proforma.py            # workbook and docs/figures.json; needs LibreOffice
python build.py               # IFC, a few seconds
python tests/clash.py         # collisions
python tools/export.py        # 3D page
python draw.py                # drawings, about three minutes
python -m espalier.town_model && python proforma_town.py && python tools/export.py town && python tools/town_shot.py && python draw_town.py   # the one-town building
python testroom.py   # the test room workbook; needs the town figures
python tools/text.py && python tools/site.py
python -m pytest tests
```

## Try your own town

- Change `SITE` in `program.py` and the sunshine list in `sun.py`.
- Change gas, power and wage prices on the Inputs sheet.
- Drop halls from the `TOWER` list to make it shorter.
- For a low farm, change `POP` in `town.py`. It sets how much of each crop is grown. If the shelves no longer fit, change `ROWS` and `TIERS` too.

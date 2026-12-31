# IFC models

Three IFC4 files. [espalier-town.ifc](../ifc/espalier-town.ifc) is the low building for one town. [espalier-crops.ifc](../ifc/espalier-crops.ifc) shows every crop at up to five ages, at real size, with its stage and yield on each plant. [espalier-tower.ifc](../ifc/espalier-tower.ifc) is the building, 8,816 parts on 22 levels. All open in Revit, Archicad, Solibri, BlenderBIM or the [viewer on this site](../models.html).

- **Coordinates:** metres. x runs east, y north, z up from the street. The tower's southwest corner is 0, 0.
- **Data:** each part has a `Massing_Espalier` property set with its group, plus loads, areas, watts or ratings. Walls, slabs, columns and doors also carry the standard IFC sets.
- **Systems:** 12 networks, such as chilled water, nutrient water, sprinklers, lamp power, and data and PoE.
- **Small file:** equal parts share one shape, so 30 storeys fit in 6 MB.

## Checks

- The file passes IFC schema validation and Massing's rule check.
- 2,469 close pairs of services, plant, racks and frame tested: 0 collisions. Pipes through walls and slabs are counted as sleeves.
- Growing surface in the model matches the sums within 1%.

The check also tests racks, plant and furniture against the frame. It covers what is modeled. Small pipes, wiring, hangers and controls are not.

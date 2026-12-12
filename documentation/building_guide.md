# Building guide

How the mega base is put together, district by district and floor by floor — for players who want to
understand, extend or hand-build it — plus a staged build order if you want to construct it yourself
instead of pasting it.

All coordinates are **schematic coordinates**: x and z run 0–319, y runs 0–121, and the ground deck
(street level) is **y = 42**. When you paste, the ground deck lands at your feet, so subtract 42 from the
y values here to get "blocks above the street".

---

## 1. The plan

```
            x = 0       96  112           208 224        319
   z = 0    ┌───────────┬───┬──────────────┬───┬───────────┐
            │     A1    │ s │      A2      │ s │     A3    │
            │ ironworks │ t │  farm hall   │ t │ industry  │
            │           │ r │              │ r │ + lab     │
       96   ├───────────┼───┼──────────────┼───┼───────────┤
       112  │     B1    │ P │      B2      │ P │     B3    │
            │ research  │ l │      HQ      │ l │ villagers │
            │           │ a │              │ a │           │
      208   ├───────────┼───┼──────────────┼───┼───────────┤
      224   │     C1    │ z │      C2      │ z │     C3    │
            │  mining   │ a │  mob towers  │ a │  gardens  │
            └───────────┴───┴──────────────┴───┴───────────┘
```

* Nine **cells** of 96 × 96, origins at x/z = 0, 112, 224.
* **Streets** are 16 wide at x/z 96–111 and 208–223, running the full 320 so everything connects.
* **Plazas** at the four crossings (96–111 / 96–111 etc.). Each has a stair down to L2 and L3 and an
  express bubble lift down to L1.
* Buildings are inset 5 blocks (the pavement) from their cell edge: a building occupies
  `cell + 5 .. cell + 90`.
* A **perimeter wall** 8 thick and 12 high rings the whole thing; the streets pass through four gates.

This is why the base is one structure rather than nine: the street ring is the spine, the plazas are the
junctions, and every district's doors face a street.

---

## 2. Vertical stack

| y | Layer | Notes |
|---|---|---|
| 0–3 | Foundation slab | Solid deepslate. Everything below the streets sits on it. |
| 4–15 | L1 deepworks | Ceiling at 16, floor at 4 |
| 16–17 | Slab | |
| 18–29 | L2 great vault | Ceiling at 30 |
| 30–31 | Slab | |
| 32–41 | L3 service level | Ceiling at 41 |
| 42 | Ground deck | Streets, pavements, lawns |
| 43+ | Buildings | Storey height 8, so floor plates at 42, 50, 58, 66, 74, 82, 90, 98, 106, 114 |

Storeys are 8 high: 1 for the floor slab, 6 clear, 1 for the ceiling. That is enough headroom for
ladders, chest stacks and a villager cell with a roof, and keeps the whole build inside y 0–121.

---

## 3. Build order (if you build it by hand)

The generator builds in five passes; the same order works with blocks and a schematic wand.

1. **Terrain and mass** — foundation slab, underground mass, ground deck, streets, perimeter.
   Flatten 340 × 340, place the street grid first: it is the alignment reference for everything else.
2. **Underground** — vault level, nether gate, service level, deepworks. Do this before the surface
   buildings so you can drop materials down the shafts.
3. **HQ shell + core** — walls, floor plates, the grand stair and the well (the stair core is the
   vertical reference for every HQ floor).
4. **Districts** — one at a time, in this order: A1 ironworks, A2 farm hall, A3 industry/lab, B1
   research, B3 villager commons, C1 mining, C2 mob towers, C3 gardens.
5. **Fit-out** — furniture, farms, signs, lanterns. Signs are the map: 955 of them.

A single district is a realistic hand-build project (30k–90k blocks); the full base is not
(3.69 M blocks, 2.78 M of which is the deepslate mass).

---

## 4. Materials at a glance

Full list with counts, shulker boxes and stacks: [`materials/complete_material_list.csv`](../materials/complete_material_list.csv).

| Block | Count | Role |
|---|---|---|
| Deepslate | 2,779,308 | Foundation + underground mass (the underground is carved out of it) |
| Deepslate tiles | 264,972 | Wall trim, roof soffits, plaza edging |
| Smooth stone | 199,402 | Interior floors |
| Stone bricks | 167,513 | Main wall material, perimeter wall |
| Oxidised cut copper | 125,388 | Roof planes (all pitched roofs) |
| Grass block | 31,166 | Lawns, roof gardens, pens |
| Glass | 24,931 | Farm hall, lift shafts, windows, skylights |
| Polished deepslate | 15,297 | Bulk floors, ceilings |
| Polished andesite | 13,284 | Paths, plazas, wall bands |
| Blackstone / nether bricks | 8,847 / 7,935 | Nether gate, forge |
| Chest | 3,907 | Storage |
| Hopper | 1,255 | Every farm output |
| Bookshelf | 516 | Enchanting rings, library |

If you are building in survival, substitute the deepslate mass for whatever you have (the underground
core is not visible from outside) and keep the visible palette: stone bricks, deepslate tiles, smooth
stone, oxidised copper, andesite.

---

## 5. District by district

### A1 — Ironworks (cell 0–95 / 0–95, building 5–90 / 5–90)
Saw-tooth roofed works hall. Iron farm with villager cells and a lava blade, ore store sorted by type,
36-furnace smelter array (12 furnace + 12 blast furnace + 12 smoker with input/fuel/output hopper lines),
bulk barrel store, ingot and block storage. Door on the south side, sign "IRONWORKS".

### A2 — Farm hall (112–207 / 0–95, building 117–202 / 5–90)
A glazed 85 × 85 growing hall with a steel-truss roof: 6 numbered bays on the ground floor
(1 sugar cane, 2 cactus, 3 bamboo, 4 melon, 5 pumpkin, 6 wheat/carrot/potato), kelp tank, farm store
with seed/bonemeal/hoe chests, and a service level underneath (L3) where the hopper buses run. Roof
carries rainwater tanks and vents.

### A3 — Industry and redstone lab (224–319 / 0–95, building 229–314 / 5–90)
Crafting hall with 6 bulk craft bays, stone works and concrete works, plus the **redstone laboratory**:
6 test benches (lever → lamp), a component store with labelled chests (dust, torches, repeaters,
comparators, pistons, sticky pistons, observers, droppers), a hopper-bus item-transport demo, and the
**master panel** with 8 kill switches for the farm circuits. No always-on clocks.

### B1 — Research wing (0–95 / 112–207, building 5–90 / 117–202)
Level-30 enchanting room (15-shelf ring at radius 2), library (stacks A–D), repair bay with anvil,
smithing table and grindstone, brewing lab, potion store with labelled chests, survey room, study, and a
green roof with a copper dome.

### B2 — HQ (112–207 / 112–207, building 117–202 / 117–202)
The hub. 86 × 86 footprint, 9 storeys plus roof, stepped setbacks every two floors, roof garden and
beacon tower. See §6.

### B3 — Villager commons (224–319 / 112–207, building 229–314 / 117–202)
Market hall, trading hall with 18 labelled villager cells (librarian, cartographer, cleric, farmer,
fisherman, armorer, weaponsmith, toolsmith, leatherworker, butcher, shepherd, mason, fletcher…), a
breeder with 2 villagers and 6 beds, a bell, and the overflow store underneath on L3.

### C1 — Mining works (0–95 / 224–319, building 5–90 / 229–314)
Gable-roofed works with a headframe tower and winding wheel, mine entrance, shaft down to L1 (y=4), rail
line with powered rails on the ring corridor, ore smelter, deep store, lava works.

### C2 — Mob towers (112–207 / 224–319, building 117–202 / 229–314)
Two dark towers: a general mob tower (multi-level spawn floors, drop shaft, XP stall at ground level)
and a creeper tower for gunpowder. Kill chambers sit at ground level with hopper pads and collection
chests. AFK point is marked in the plaza to the south (x≈160, z≈290).

### C3 — Gardens (224–319 / 224–319, building 224–319 / 224–319)
Greenhouse, vegetable plots, koi pond and fishing dock, apiary wall with 4 hives, animal pens (cattle,
pigs, sheep, chickens), wool cells, pet/stable area, and the pavilion with a copper pavilion roof.

---

## 6. The HQ, floor by floor

| Floor | y | Contents |
|---|---|---|
| 1 | 43 | Great hall, reception + visitors' book, grand stair, 6 crafting bays, 36-furnace hall, medical bay with emergency kit, display cases |
| 2 | 51 | Categorised storage vault (8 aisles A–H, sign-labelled), brewing lab, survey room, potion store |
| 3 | 59 | Bulk store (barrels), shulker vault |
| 4 | 67 | Living quarters: 12 bedrooms with beds and chests, two lounges, galley with smokers and furnaces |
| 5 | 75 | Armoury and smithing bay (anvils, forge) |
| 6 | 83 | Arcane wing: level-30 enchanting table with 15 shelves, smithy corner, potion nook; map room with a 35 × 35 floor mosaic of the compound |
| 7 | 91 | Trophy hall: mob heads, display cases, dragon trophy |
| 8 | 99 | Guest suites, lounge |
| 9 | 107 | Netherite works: forge, smithing tables, netherite prep |
| Roof | 114 | Roof garden, beacon tower, roof access |

The **grand stair** (x 155–168, z 151–168) runs the full height in a glazed well; there are also
ladders in the service shafts and the four plaza lifts for a fast route down.

---

## 7. Making it yours

* **Swap the palette** — edit `tools/mcbuild/plan.py` (`PALETTE` dict) and re-run the generator; every
  wall, floor and roof updates at once.
* **Move a district** — `CELLS` in `plan.py` maps district → grid cell; change it and rebuild.
* **Add a floor** — the HQ storey list is `FLOORS` in `plan.py`; heights are derived from it.
* **Extend the streets** — the street bands are `STREETS = [(96,111),(208,223)]`; widen them and the
  buildings re-inset automatically.

Because everything is generated, a change of one constant is cheaper than hand-editing 3.7 M blocks.

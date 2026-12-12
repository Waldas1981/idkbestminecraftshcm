# Coordinates

Every coordinate is a **schematic coordinate**: x/z 0–319, y 0–121, ground deck **y = 42**.
In your world, subtract 42 from y to get "blocks above the street", and remember the paste places
(x=160, z=160) 160 blocks west and 160 blocks north of where you stood.

A complete index of all 955 in-world signs (position + text) is in
[`technical/sign_index.txt`](../technical/sign_index.txt) — that file is generated from the schematic,
so it is the authoritative map of what is labelled and where.

---

## 1. Districts

| District | Cell (x/z) | Building (x/z) | Function | Street door |
|---|---|---|---|---|
| **A1** | 0–95 / 0–95 | 5–90 / 5–90 | Ironworks, smelters, ore store | south (z=90) |
| **A2** | 112–207 / 0–95 | 117–202 / 5–90 | Farm hall (6 bays) | south (z=90) |
| **A3** | 224–319 / 0–95 | 229–314 / 5–90 | Industry + redstone lab | south (z=90) |
| **B1** | 0–95 / 112–207 | 5–90 / 117–202 | Research, enchanting, library | east (x=90) |
| **B2** | 112–207 / 112–207 | 117–202 / 117–202 | **HQ** (9 floors + roof) | north (z=117) / south (z=202) |
| **B3** | 224–319 / 112–207 | 229–314 / 117–202 | Villager commons, market | west (x=229) |
| **C1** | 0–95 / 224–319 | 5–90 / 229–314 | Mining works, headframe | north (z=229) |
| **C2** | 112–207 / 224–319 | 117–202 / 229–314 | Mob + creeper towers | north (z=229) |
| **C3** | 224–319 / 224–319 | 229–314 / 229–314 | Gardens, pens, apiary | north / west |

**Streets:** x 96–111, x 208–223, z 96–111, z 208–223 (16 wide, full length).
**Plazas:** 96–111 / 96–111 (NW), 96–111 / 208–223 (SW), 208–223 / 96–111 (NE),
208–223 / 208–223 (SE). Plaza signs at (100, 44, 100), (100, 44, 212), (212, 44, 100), (212, 44, 212).
**Pavement:** 5 blocks wide between a cell edge and the building wall.

---

## 2. Level access points

| Access | Where | Goes to |
|---|---|---|
| NW plaza crossroads | x 104, z 104 | L1 (y 4), L2 (y 18), L3 (y 32) |
| SW plaza crossroads | x 104, z 216 | same |
| NE plaza crossroads | x 216, z 104 | same |
| SE plaza crossroads | x 216, z 216 | same |
| Express bubble lifts | (99, 108), (99, 220), (211, 108), (211, 220) | plaza (y 43) ↔ deepworks (y 4) |
| HQ grand stair | x 155–168, z 151–168 | every HQ floor, y 43 → 114 |
| HQ service shaft | x≈159, z≈152 (well) | y 4 → 114 |

**Lift mechanic:** each lift is a 2-wide water column — the west column has soul sand at the bottom
(rises), the east column has magma (sinks). Splash pools at both ends are inside a 1-block curb.
Sign at (99, 46, 106): "EXPRESS LIFT / left: up / right: down".

---

## 3. Underground

| Level | y | Extent | Contents |
|---|---|---|---|
| **L1 Deepworks** | 4–15 | full 320 × 320 | ring rail loop, slime room 120–164/240–284, lava works ≈44/260, deep store 118–202/118–202, emergency bunker ≈243–298/40–58, mining shaft head ≈30/261 |
| **L2 Great Vault** | 18–29 | 110–209 / 110–209 | chest aisles A–H (x 114–206, z 114–207), secure vault (118–123), shulker bay (120, 123), ender annex (137, 131), nether gate 18–82/130–186 |
| **L3 Service level** | 32–41 | under A2 and B3 | hopper buses at z 20/46/66 (x 124–196) and z 134/158/182 (x 236–308), overflow store, maintenance, service stair at x 190–196 / z 58–74, vault under B3 |

**Key underground points**

| Feature | Coordinate |
|---|---|
| Crossroads centre (each level) | (104, 103) / (216, 103) / (104, 215) / (216, 215) |
| Nether gate portal | ≈ (50, 19, 151) — obsidian 2 × 3, light with flint and steel |
| Nether kit store | (26, 19, 140) → (50, 19, 140) |
| Vault categories | signs along x = 114 at z 121–179 (gems, stone, wood, crops, food, wool, redstone, rails, potions, books, nether, end, mob drops, shulkers, valuables, locked, ores, ingots) |
| Secure vault door | (118, 19, 123) |
| Ender annex | (137, 19, 131) |
| Slime room | centre ≈ (142, 5, 262) |
| Deep store | sign (160, 5, 176) |
| Emergency bunker | sign (270, 5, 58) |
| Rail loop | ring corridor at y 4, powered rails every 8 |

---

## 4. HQ floors

Footprint 117–202 / 117–202 (86 × 86). Floor plates at y = 42, 50, 58, 66, 74, 82, 90, 98, 106, 114.

| Floor | Walk y | Contents | Sign |
|---|---|---|---|
| 1 | 43 | Great hall, reception, crafting bays, furnace hall, medical bay | (151, 43, 155) |
| 2 | 51 | Storage vault A–H, brewing lab, survey room, potion store | (151, 43, 126) |
| 3 | 59 | Bulk store, shulker vault | (159, 59, 126) |
| 4 | 67 | Living quarters, 12 beds, galley | (150, 67, 168) |
| 5 | 75 | Armoury, smithing bay | (146, 75, 180) |
| 6 | 83 | Arcane wing (enchanting), map room | (169, 85, 141) / (159, 83, 133) |
| 7 | 91 | Trophy hall | (159, 91, 133) |
| 8 | 99 | Guest suites | (159, 99, 146) |
| 9 | 107 | Netherite works | (159, 107, 174) |
| Roof | 115 | Roof garden, beacon tower | (159, 116, 166) |

---

## 5. Farm and facility points

| Facility | Coordinate | Note |
|---|---|---|
| Iron farm | x 8–30, z 9–40 | AFK (20, 44, 17), 16–20 blocks out |
| Iron farm collection | kill room floor y 43 | chests beside the hopper floor |
| Smelter array | (56, 43, 18) | 36 machines, input at the west end |
| Furnace / blast / smoker banks | (48, 45, 21) / (48, 45, 29) / (48, 45, 37) | 12 each |
| Ore store | (30, 44, 44) | sorted by type along z 17–58 |
| Sugar cane | bay 1, (123, 43, 9) | 8 × 5 cells |
| Cactus | bay 2, (151, 43, 9) | 8 × 5 |
| Bamboo | bay 3, (179, 43, 9) | 6 × 5 |
| Melon | bay 4, (123, 43, 43) | 6 × 5 |
| Pumpkin | bay 5, (151, 43, 43) | 6 × 5 |
| Crop beds (manual) | bay 6, (180, 43, 44) | harvest by hand |
| Kelp tank | (189, 43, 28) | |
| Redstone lab | (269, 43, 42) | 6 benches |
| Master panel | (272, 43, 70) | 8 kill switches at x 240–296 / z 72 |
| Bulk crafting | (269, 43, 14) | 6 bays |
| Brewing lab | (22, 51, 129) | |
| Enchanting (B1) | (40, 43, 150) | 15-shelf ring at radius 2 |
| Enchanting (HQ) | (169, 85, 141) | arcane wing, 15 shelves |
| Villager trading hall | (266, 43, 161) | 18 cells, z 152–171 |
| Villager breeder | (249, 43, 184) | 2 villagers, 6 beds |
| Market | (252, 43, 122) | |
| Mob tower | (141, 43, 264) | AFK (160, 43, 290) |
| XP stall | (137, 43, 253) | stand under the drop |
| Creeper tower | (177, 43, 264) | gunpowder |
| Wool cells | (240, 43, 281) | manual shearing |
| Chicken pen | (280, 45, 263) | hopper pad |
| Cattle / pigs / sheep | (236, 43, 264) / (252, 43, 264) / (268, 43, 264) | manual |
| Apiary | (296, 43, 261) | manual |
| Greenhouse | (282, 43, 240) | manual harvest |
| Fishing dock | (306, 43, 293) | manual |
| Water garden / koi pond | (236, 43, 255) | |
| Pet & stable | (250, 43, 298) | |
| Mining works entrance | (45, 43, 231) | shaft at (30, 43, 261) → L1 |
| Lava works | (44, 5, 260) | manual buckets |

---

## 6. Gates and perimeter

The perimeter wall is 8 thick and 12 high, on the outer 8 blocks of the 320 × 320 square. The four
streets pierce it at their ends:

| Gate | Where |
|---|---|
| North | street centre x ≈ 104 and 216, z ≈ 0 |
| South | street centre x ≈ 104 and 216, z ≈ 319 |
| West | street centre z ≈ 104 and 216, x ≈ 0 |
| East | street centre z ≈ 104 and 216, x ≈ 319 |

Directional signs hang inside the street ring at
(159, 43, 121) NORTH, (159, 43, 198) SOUTH, (121, 43, 159) WEST, (198, 43, 159) EAST.

---

## 7. Useful "where am I" references

* **Centre of the base:** (160, 43, 160) — the HQ grand hall.
* **Highest point:** the HQ beacon tower at (159, 121, 166); roof deck at y 114.
* **Lowest point:** y 0 (foundation).
* **Widest open interior:** the A2 farm hall (85 × 85, y 43–57).
* **Longest sightline:** the full 320-block street from the north gate to the south gate.

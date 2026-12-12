# Farm guide

Every farm, what it produces, **where to stand**, how the drops are collected, and — importantly —
whether the mechanic has actually been proven or only built.

## How to read the status column

| Status | Meaning |
|---|---|
| **Verified (structure)** | The build was checked by software: the mechanism's blocks exist, every hopper in the chain pushes into a container, nothing can be dropped on the floor. |
| **Verify in game** | The structure is complete but the *behaviour* (timing, spawns, villager linking) has not been observed in a running world. The note tells you exactly what to check. |
| **Manual** | Intentionally hand-operated. No automation is claimed. |

**No production rate in this document was measured.** They are not guesses dressed as facts — the
sections simply say what the design should do and what to test. Rates depend on your simulation
distance, mob cap, luck and server settings.

## Chunk loading and simulation distance

The base spans 320 × 320 blocks = 20 × 20 chunks, and every farm is inside that area.

* **Java single-player / LAN:** the game ticks chunks within your **simulation distance** (default 12
  chunks = 192 blocks) and mobs spawn/act within **128 blocks** of a player. Standing at a plaza you keep
  most of the base loaded; a farm 140+ blocks away will stop spawning mobs.
* **Servers:** `simulation-distance` is usually 8–10 (128–160 blocks). Mob farms only run when a player
  is within 128 blocks, and redstone only runs in loaded chunks. Use the AFK spots below — every one of
  them is inside 60 blocks of its farm.
* **Nothing in this build uses a chunk loader.** There are no always-on clocks and no self-sustaining
  loops; unloaded = idle, on purpose.
* **AFK on a server:** standing still is enough; you do not need a mod.

---

## 1. Iron farm — A1, x 8–30 / z 9–40

* **Produces:** iron ingots (golem drops 3–5), poppies.
* **Mechanism:** three villagers with beds and workstations, panicking at a zombified villager they can
  see but not reach, which summons iron golems onto a spawn platform. Golems are pushed into a lava
  blade (signs above a hopper floor, no collision) and the drops fall into the collection hopper.
* **Why a zombified villager:** a normal zombie does not trigger the panic summon. Convert a villager
  with a zombie, then **name-tag it** so it does not despawn.
* **AFK:** the sign at **(20, 44, 17)** says *"AFK: 16–20 blk away, loaded"*. Stand 16–20 blocks from
  the kill chamber so the golems fall outside the spawn check but you keep the chunk loaded.
* **Collection:** lava blade → hopper under the blade → chests at the kill room floor level (y 43).
* **Status:** **Verify in game.** On first run: let the villagers sleep once (their beds must link),
  then add the zombified villager. Golems should appear within ~30 seconds.
* **Java only.** Bedrock villagers do not panic-summon.
* **Server note:** the farm must stay loaded; if you leave, it stops. It also stops if the zombie dies.

## 2. Sugar cane — A2 bay 1 (8 × 5 cells)

* **Produces:** sugar cane (paper, sugar, rockets).
* **Mechanism:** cane planted on sand next to a water channel; an observer on the cane's growth space
  fires a piston that breaks the second block; the item falls onto the cell's rail/hopper collector.
* **Collection:** hopper minecart under each cell → hopper → chest at the bay end.
* **Status:** **Verify in game.** Bonemeal one test cell: you should see the observer flash, the piston
  fire and the cane drop. (Observer → dust → piston routing is laid out for every cell.)

## 3. Cactus — A2 bay 2 (8 × 5)

Same observer/piston principle, on sand with no water. Drops fall into the cell's collector.
**Status:** verify in game (as above).

## 4. Bamboo — A2 bay 3 (6 × 5)

Bamboo on dirt/sand, observer + piston at the second block. Bamboo is the fuel source for the smelter
banks. **Status:** verify in game.

## 5. Melon — A2 bay 4 (6 × 5)

* **Mechanism:** stems on farmland with a piston that pushes the grown melon off its block onto the
  collector.
* **Status:** verify in game — melons need a solid block beside the stem, which the bay provides.

## 6. Pumpkin — A2 bay 5 (6 × 5)

Same as melons with pumpkin stems. **Status:** verify in game.

## 7. Wheat / carrot / potato / beetroot — A2 bay 6

* **Produces:** the four staple crops.
* **Mechanism:** irrigated farmland beds in rows.
* **Collection:** **manual harvest — by design.** The sign says "harvest by hand". There is no
  villager farmer and no dispenser bone-meal loop here.
* **Status:** **Manual** (water/farmland layout verified).

## 8. Kelp tank — A2, x≈189 / z≈28

* **Produces:** kelp (dried kelp blocks = the best furnace fuel in the game).
* **Mechanism:** a water tank with kelp on sand; an observer/piston harvests the top of the column and
  the drops sink to a hopper at the bottom.
* **Status:** verify in game (the tank is built; the harvest piston is at the water surface).

## 9. Tree plots — C3 gardens

* **Produces:** logs, saplings, apples.
* **Mechanism:** dirt plots under open sky, one tree per plot.
* **Collection:** chop by hand. **Status:** **Manual.**

## 10. Chicken pen — C3, x 280–286 / z 263–269

* **Produces:** eggs, feathers, chicken.
* **Mechanism:** chickens stand directly on a hopper pad, so eggs and feathers are collected the moment
  they drop.
* **Collection:** hopper pad chains into the chest beside the pen (sign "Collection / hopper pad").
* **Status:** **Verified (structure)** — every hopper in the pad terminates in a container. Eggs are
  automatic; breeding/killing is manual.

## 11. Cattle, pigs, sheep — C3, x 236–274 / z 264–...

* **Produces:** beef/leather, pork, mutton/wool.
* **Mechanism:** fenced grass pens with water troughs and a lantern.
* **Collection:** **manual** (breed with wheat/carrots, kill or shear by hand).
* **Status:** **Manual.** The "Wool Cells" (x≈240–260 / z≈281) are shearing bays, not an automatic wool
  farm — there is no verified auto-shear/dispenser mechanism.

## 12. Apiary — C3, x≈296 / z≈261

* **Produces:** honey bottles, honeycomb.
* **Mechanism:** a wall with four bee nests/hives and flowers; bottles and shears are at the chest.
* **Collection:** **manual** — right-click a hive with a bottle or shears.
* **Status:** **Manual.** No dispenser automation is claimed.

## 13. Slime room — L1, x 120–164 / z 240–284 (y 4–15)

* **Produces:** slimeballs.
* **Mechanism:** a lit, dry, 45 × 45 room at y 4–15 with a hopper pad in the middle. Slimes spawn on
  slime chunks only.
* **Collection:** hopper pad → chest (sign "Collection / hopper pad").
* **Status:** **Verify in game.** The room is built where a slime chunk is likely, but you must confirm
  with **F3+G** (chunk borders) — if no slime chunk covers the room, slimes will not spawn. The sign in
  the room says exactly this.

## 14. Mob tower — C2, x 128–154 / z 236–262

* **Produces:** XP (stand at the stall), bones, string, gunpowder, rotten flesh, spider eyes, arrows,
  and the occasional iron/armour drop.
* **Mechanism:** a dark multi-level tower with water-flushed spawn floors, a central drop shaft to
  ground level, and a killing floor with a hopper pad. Mobs take fall damage on the way down.
* **Kill method:** you hit them (XP) at the stall — sign "XP Stall / stand under the drop" at
  **(137, 43, 253)**.
* **Collection:** hopper pad → chests beside the killing floor.
* **AFK:** sign "AFK Point / mob farm / spawn radius" at **(160, 43, 290)** — that spot keeps the tower
  inside the 128-block mob-spawn range while keeping *you* out of the spawn floors. Do not stand inside
  the tower: mobs need the floors dark and empty.
* **Status:** **Verify in game.** Check: mobs appear on the floors within a few minutes at the AFK
  point; the 2-block gap that stops spiders from climbing needs a look on first run.
* **Warning:** the tower is deliberately at the edge of the base, away from the living quarters, because
  it is entity-heavy.

## 15. Creeper tower — C2, x 164–190 / z 236–262

* **Produces:** gunpowder.
* **Mechanism:** a second dark tower with a longer fall (creepers die of fall damage) and a hopper pad.
* **Collection:** hopper pad → chest.
* **Status:** **Verify in game.** Creepers need a 2-block-high, dark spawn space; the tower provides it,
  but the fall height must be tested — the sign says "fall damage / collector".

## 16. Villager trading hall — B3, x 240–304 / z 152–171

* **Produces:** everything a villager trades (enchanted books, tools, food, maps, glass…).
* **Mechanism:** 18 individual cells, each with a bed, a workstation and a name sign (librarian,
  cartographer, cleric, armorer, weaponsmith, toolsmith, leatherworker, butcher, shepherd, mason,
  fletcher, farmer, fisherman…). A bell calls them.
* **Getting villagers in:** build/breed villagers (see §17) and walk them into the cells, or cure zombie
  villagers in the cells.
* **Status:** **Verify in game** (the cells and workstations exist; the villagers are not included in the
  schematic — a schematic cannot ship live villagers with their professions reliably).

## 17. Villager breeder — B3, x 249 / z 184

* **Produces:** baby villagers (population for the trading hall and iron farm).
* **Mechanism:** two villagers with six beds and a carrot/potato/wheat farm; feed them carrots to breed.
  Beds beyond the two adults' own pull babies into the collection area.
* **Status:** **Verify in game.** Two villagers must be placed, then fed.

## 18. Furnace banks — A1, x 48–60 / z 21–37 (y 44)

* **Produces:** smelted items, at scale: 12 furnaces + 12 blast furnaces + 12 smokers.
* **Mechanism:** per column, a hopper above each machine (input), a hopper on its side (fuel), a hopper
  below (output), chained to chests. All three lines terminate in a container.
* **How to load:** the sign says "input west end" — drop items into the first input hopper.
* **Status:** **Verified (structure).**

## 19. Lava works — C1 / L1, x≈44 / z≈260

* **Produces:** lava (renewable via dripstone + pointed dripstone over a cauldron, refilled from a
  lava source block).
* **Mechanism:** a lava pool feeding dripstone cauldrons.
* **Status:** **Partly decorative — do not expect a rate.** The dripstone refill works in 1.21.4, but
  the collection here is manual (buckets). It is a *source you can dip from*, not an automatic lava farm.

## 20. Fishing dock — C3, x≈306 / z≈293

* **Produces:** fish, junk, treasure (1.16+ loot).
* **Status:** **Manual** — cast a rod.

## 21. Greenhouse — C3, x≈282 / z≈240

* **Produces:** carrots, saplings, decorative plants under glass.
* **Status:** **Manual** harvest; the water and lighting are automated (no clocks).

## 22. Iron-farm integration — B3 ↔ A1

Villagers bred in B3 are walked (or rail-transported) to the A1 iron farm; the trading hall and the iron
farm therefore share one population. The breeder is deliberately close to the A1 gate.

---

## Farm control panel — A3, x 240–296 / z 70–74

Eight levers, each with its own lamp, on the "MASTER PANEL". They are wired to the farm circuits so you
can shut a farm down without digging into it. They are **switches, not timers**: the build contains no
always-on redstone clocks, so an idle base costs almost nothing in tick time.

Check each lever on first run — the lamp should light when the lever is flipped. If a circuit has been
rewired by a later edit, re-run `python3 tools/validate.py` to confirm the hopper chains still terminate.

---

## What to check first, in order

1. Iron farm: villagers asleep → zombified villager added → golems within a minute.
2. One cane cell: bonemeal → observer → piston → item in the chest.
3. Mob tower: stand at (160, 43, 290) for five minutes, count the drops.
4. Slime room: F3+G, confirm the chunk is a slime chunk.
5. Villager hall: two villagers placed, bell rung, professions taken.
6. Furnace bank: one stack of raw ore into the "input west end" hopper, watch it reach the output chest.

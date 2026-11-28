# Verified first chemical-science loop (base2.1.25)

This records a live inventory-backed module, not a universal coordinate blueprint.

The existing automated oil/plastic and green-circuit chains supplied one AM2 advanced-circuit assembler, directly fed by one AM1 copper-cable assembler. A new sulfur chemical plant received separately verified water/petroleum inputs. Existing automatic engine stock supplied one AM2 chemical-science assembler. Every ingredient used belts, inserters or pipes; no science packs were manually inserted or created.

Exact current recipes were read before construction: advanced circuit=2 plastic+4 cable+2 green circuits,6 seconds; chemical science=1 sulfur+3 advanced circuits+2 engines→2 packs,24 seconds. Use current machine speed and input supply when scaling; nine existing labs did not justify adding more labs.

Before construction, high-Favorites candidates were fetched and decoded. The popular tileable-science entry was0.17; the contemporary Space Age red-circuit layouts required unavailable electromagnetic plants/turbo logistics. Only compatible structural ideas were used. Read live prototype/recipe support rather than trusting titles or Favorites.

The new blue output was inserted from north into the south lane of an eastbound green-science belt. Existing green packs occupied the other lane. Both traveled through the original lab input and native inter-lab inserters. No separate manual laboratory feeding was required.

Failures corrected:
- Move goals inside machines need a clear nearby walking point.
- Do not leave the character on a future inserter build tile.
- Crossing an existing ammo belt requires a real underground pair; checking empty ground alone missed that route conflict.
- A proposed copper column crossed shoreline water; a landward corner avoided it.
- Count every tile in negative-coordinate loops and verify actual flow, not just build success.
- After moving existing poles to clear the output conveyor, survey all consumers for low/no-power states.

At tick1788085, the new blue assembler had completed6 cycles (12 packs), the new red assembler42 cycles, the player had250 health, and no player entities were in low/no-power states. Real blue packs were being consumed by labs: advanced-oil-processing research had reached11.69%. This proves the complete ingredient→science→research path. The rocket objective remained incomplete.

A later survey at tick1845111 found36 completed blue cycles,90.84% advanced-oil-processing progress, four blue packs/min produced and consumed in that observation window, zero low/no-power consumers, and all seven turrets at400 health. This sustained observation followed the first acceptance and confirmed that ingredient buffers did not merely produce a single initial batch.

Detailed coordinates and plans are in the project's .cache handoff and blue-science-plans.json. Re-read current inventories, research, defense and throughput before expanding.

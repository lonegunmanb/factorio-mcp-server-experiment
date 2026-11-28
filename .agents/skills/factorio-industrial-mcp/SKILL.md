---
name: factorio-industrial-mcp
description: Plan and verify Factorio automation through the Factorio MCP server, especially early-game mining, smelting, steam power, belts, inserters, fluids, storage, and research. Use when deciding the next factory action or diagnosing why an automated production loop is not stable.
---

# Factorio Industrial MCP

Use this skill when operating a live Factorio save through MCP. It turns game rules into checks that can guide a concrete action and its verification.

## Operating loop

1. Read runtime state first: server status, player position and inventory, factory overview, research, nearby entities/resources, production statistics, and recent logs.
2. Inspect the current game's recipes and technology unlocks before using a wiki ratio. Mods and version changes take precedence over remembered vanilla values.
3. Choose the smallest bottleneck that unlocks the next stable production loop. A stable loop has an input source, transport, processing, output handling, fuel or power, and a measurable acceptance condition.
4. Save before a significant construction or configuration change. Apply a small group of actions through purpose-built MCP tools; use a console command only when no suitable tool exists.
5. Re-read the affected state and production statistics. Record the result, including resource consumption, power state, and any remaining manual step.

For precise one-off inspection, use `execute_command` with a short `/sc` query and return JSON through `rcon.print`. Avoid broad or persistent event-handler changes for routine play.

## Rules that affect MCP decisions

### Mining

- A drill's production rate follows `mining speed / resource mining time`; inspect the actual drill and resource values when calculating throughput.
- Burner drills are fuel-powered and early-game; electric drills are faster and consume electricity. The wiki's listed vanilla baseline is burner speed `0.25` and electric speed `0.5`, but the live prototype is authoritative.
- Place drills so their output is immediately collected by a furnace, chest, belt, or inserter. A miner that fills its output inventory is not a working production loop.

### Steam power

- The vanilla steam-power planning ratio is `1 offshore pump : 200 boilers : 400 steam engines`, derived from 1200 water/s per pump, 6 water/s per boiler, and 30 steam/s per steam engine.
- One boiler supports two steam engines at full load. Start with a smaller proportional block and expand only after checking actual electric demand and fuel supply.
- A boiler needs fuel and water; a steam engine needs boiler steam and an electric network. Verify all three instead of treating a placed generator as proof of power.
- Steam engines and boilers slow down when demand is below supply. Judge the network by its satisfaction/production state and the machines it powers, not by generator count alone.

### Electricity and fluids

- Electricity is shared across a network and distributed to consumers that need it. Check that poles connect the generator block to the intended consumers.
- Fluids are continuous resources. Water, steam, and oil cannot be carried by the player, moved by inserters, or stored in chests; use pipes, pumps, tanks, or barrels where appropriate.
- Treat a disconnected pipe, wrong fluid, or missing water source as a transport failure before adding more boilers or engines.

### Belts and inserters

- Belts do not consume energy. Belt tier changes speed: fast is twice the basic speed, express is three times, and turbo is four times in the relevant vanilla/Space Age rules.
- The belt, underground belt, and splitter research requirements must be checked in the live technology tree. Basic transport belts may be available before the underground/splitter variants.
- Inserters move items from behind to in front in their placed direction. Use them to connect miners, furnaces, assemblers, chests, and boiler fuel inventories; confirm the source and target sides before placing a batch.
- Inserters slow down when starved of energy and cannot insert incompatible items or place into a full/filtered target. A stalled inserter should be diagnosed by source availability, target capacity, direction, and power in that order.

### Research and buffers

- Each force researches one technology at a time. Labs consume the science packs required by the active technology, so inspect both research queue/progress and lab input supply.
- Use research as an unlock dependency graph: secure the production chain for the next science pack before expanding into machines that cannot yet be powered or supplied.
- Buffers help intermittent consumers and protect slow production, but do not hide a throughput problem behind oversized chests. Prefer direct machine-to-machine or belt flow for continuous lines.

## Stage acceptance checks

For an early coal-and-power stage, accept the stage only when:

- at least one coal source feeds a fuel path without repeated player hand-feeding;
- boilers receive water and fuel continuously enough to produce steam;
- steam engines are connected to the intended electric network;
- the power network can run the current consumers without a persistent shortage;
- coal, iron, copper, and stone supply can be inspected and replenished by the factory;
- the result survives a verification interval and is confirmed by MCP state/production reads.

When a method takes multiple attempts to make reliable, update this skill with the failure symptom, the corrected sequence, and the exact verification that passed. Keep version-specific details tied to the observed Factorio version and enabled mods.

## Installed runtime API

When a member is uncertain, read the matching installation's official API metadata before guessing. See [the verified 2.1 API workflow](references/runtime-api-2-1.md) and its focused symbol-query script. Runtime recipe storages and version-specific inventory/statistics APIs take precedence over older examples.

For a live-verified sulfur/red-circuit/engine to chemical-science and laboratory path, see [the first blue-science loop](references/verified-blue-science.md). Its acceptance includes actual research consumption, not only machine placement.

For mixed-resource mining contamination, lane contention and why machine placement is not production proof, see [verified mining and output audits](references/verified-mixed-mining-and-output-audits.md).

## References

For the user's collected official-Wiki automation topics, use the [intent-based skill catalog](../factorio-circuit-signals/references/catalog.md). Load only the relevant power, fluids, circuits, railway, logistics or modules skill; document-derived patterns still require live verification.

Use [references/wiki_sources.md](references/wiki_sources.md) when a rule needs to be checked against the Factorio Wiki. Do not use this skill for map editing or mod development; those are separate workflows.

For a live-verified inventory-backed early power layout and its pipe-gap recovery, see [references/verified-steam-startup.md](references/verified-steam-startup.md). Its coordinates are specific to the current seed; its native connection and production checks are reusable.

For live shared frame/science allocation, held-stack flow measurement and verified90green/min capacity, see [frame/science priority](references/verified-frame-science-priority.md).

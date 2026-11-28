---
name: factorio-player-actions
description: Perform inventory-backed Factorio player movement, crafting and construction through MCP when no action-specific tool is available; diagnose out-of-reach builds and one-tick movement.
---

# Native player actions through MCP

Verified with Factorio 2.1.25, base 2.1.25 and factorio-mcp-server 1.0.3. Use the connected player's force and native player APIs. Save before construction batches.

## Connect to the MCP bridge

Use the Factorio MCP server transport for every player action. Do not use the Factorio GUI or browser automation. When the Factorio tools are not already exposed by the client, connect to the local bridge as follows:

1. Read `%APPDATA%\\Factorio\\factorio-mcp-bridge.json`. Use its `host`, `port`, and `persistentToken`; never print or commit the token.
2. Send a JSON-RPC `initialize` request to `http://<host>:<port>/mcp` with `Authorization: Bearer <persistentToken>` and `Accept: application/json, text/event-stream`.
3. Save the `Mcp-Session-Id` response header. Start a fresh initialization when it is missing or expired; do not reuse a stale session.
4. Send the `notifications/initialized` notification with the session header before issuing `tools/list` or tool calls. Omitting this handshake can make the bridge reject the next request as `session not found or expired` even when initialization returned HTTP 200.
5. Call `tools/list` once to confirm the installed Factorio tool names and schemas. For every action, send `tools/call` with the tool name and a JSON object under `params.arguments`.

Minimal request shapes:

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"codex-factorio","version":"1"}}}
```

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_player_info","arguments":{"playerName":"1"}}}
```

Resolve the actual player name with `get_player_info` before calling `get_inventory`. The inventory endpoint may reject a numeric index such as `"1"` even when the player-info endpoint accepts it; use the returned player name (for example, `lonegunmanb`).

For player work, first call `set_tick_paused({"paused":true})` and confirm `get_server_status` returns `tickPaused:true` while planning. Then read `get_player_info` and `get_inventory`; use `execute_command` only for a small native Lua operation when no purpose-built tool exists. Resume only for the prepared bounded action, and pause again on completion, failure, timeout, or any need to re-plan. This transport sequence is the connection reference; the rest of this skill describes the native player API used inside `execute_command`.

## Sequence

1. Inspect player position/inventory and target entities through MCP reads and small `/sc` queries.
2. Craft using `p.begin_crafting{recipe=name,count=count}`. A return of zero means crafting did not start. Wait for actual products before crafting recipes that consume them; queued furnaces were not immediately available to a drill recipe.
3. Walk into range before building. A single `p.walking_state={walking=true,direction=...}` lasts one tick. For a short route, preserve `script.get_event_handler(defines.events.on_tick)`, call it from a bounded temporary handler, set walking state each tick, stop at the target, then restore the old handler. Add a deadline and stop on exceptions. Do not install a second route over an unfinished handler.
4. Move the existing inventory stack into the cursor with `p.cursor_stack.transfer_stack(inv.find_item_stack(name))`, check `p.can_build_from_cursor{position=...,direction=...}`, call `p.build_from_cursor`, and `p.clear_cursor()`. Building consumes the real cursor stack. A distant coal drill placement returned false and left its item in inventory; walking to the site corrected it.
5. Transfer material conservatively: insert at most the available source count into the destination, then remove exactly the accepted count from the source. Check `p.can_reach_entity(e)` before transfers. Never insert items without an inventory source.
6. Verify actual entity presence, its direction and `drop_position`, input/output inventories and status. Recheck production after an interval.

## Verified movement example

An eastward 180-tick bounded handler moved the existing character from approximately `(6.43,11.36)` to `(33.14,11.36)` without teleportation. A following route to `(32,22)` successfully placed the inventory's coal drill at `(32,26)` and chest at `(31.5,24.5)`, with a northward drill output entering the chest.

For routes around buildings or pipes, use native pathfinding instead of steering directly toward the final coordinates. Preserve the existing `on_script_path_request_finished` handler, request `surface.request_path{bounding_box=p.character.prototype.collision_box,collision_mask=p.character.prototype.collision_mask,start=p.position,goal=target,force=p.force,radius=0.3,entity_to_ignore=p.character}`, and follow the returned waypoints with per-tick walking. Restore both handlers on every exit. This successfully bypassed the vertical water pipe that blocked a direct walk to the copper furnace. Choose a clear goal tile: requesting `(29,-13)` failed because it overlapped the water pipes; selecting a clear point on the other side corrected the route. Add a path-request timeout and a movement timeout rather than waiting indefinitely.

## Pitfalls

- `surface.can_place_entity` alone is insufficient to establish that the player can build there; use the cursor check.
- A resource call to `p.mine_entity` returned false while yielding one ore. Do not interpret that return alone as proof of no side effects. Prefer timed native mining or a drill, inspect inventory and resource amount, and avoid blind retries.
- For timed hand mining, set `p.selected=resource` as well as `p.mining_state={mining=true,position=resource.position}` every tick. This collected 30 stone normally at `(18.5,-27.5)` with the character near `(18.5,-25.5)`. Stop when the inventory delta reaches the requested amount and clear mining state.
- Guard zero-count transfers both before insertion and after a destination accepts zero. Factorio rejects `remove_item{count=0}`; a full/refusing destination caused a batch to stop until this guard was added.
- In 2.1.25, `entity.fluidbox` is removed. Inspect fluids through `get_fluid(1)` and connections through `get_fluid_box_pipe_connections(1)` (and index 2 for boiler steam).
- Preserve the previous tick handler and restore it on completion, deadline or exception. Keep progress/error details in a small `storage` record so an interrupted session can inspect its state.

## Underground belt exits (2.1.25)

`build_from_cursor` produced only input ends in the live save, even when two ends were placed without clearing the cursor. `entity.rotate()` changed both direction and end type; assigning direction afterwards reset the type to input. Do not use that sequence to configure exits.

For a required output, the verified fallback is inventory-backed reconstruction: check character reach, mine the wrong end with `p.mine_entity(e)` (returning the item and contents), verify a real underground-belt item exists, check `surface.can_place_entity`, create the same entity with `type="output"`, desired direction, `force=p.force`, `player=p`, `raise_built=true`, then remove exactly one underground-belt item. Never create a building without the corresponding real item debit. This is a construction adapter, not a source of items.

Verified pairs: input `(10.5,12.5)` direction 0 and output `(10.5,10.5)` direction 0 carried iron north across the coal line; input `(22.5,11.5)` direction 12 and output `(18.5,11.5)` direction 12 carried coal west. After correction, the automated iron chest rose from 21 to 97 plates. Confirm `belt_to_ground_type`, direction and real downstream inventory growth.

Pathfinding can reuse stale cached paths after building a pole. A route repeatedly targeted a newly occupied pole tile until `pathfind_flags={cache=false,allow_destroy_friendly_entities=false,allow_paths_through_own_entities=false}` and `path_resolution_modifier=2` were used. A waypoint tolerance of squared distance `<0.025`, with 0.07 per-axis steering tolerance, avoided cutting corners around poles. Verify the character reaches its destination instead of trusting the returned path alone.

Success means the intended built entity exists, its item was consumed exactly once, the character stopped walking, the temporary handler restored its predecessor, and measured inventory/production matches the action.

## Verified 2.1.25 construction and research additions

- Inventory bars: after a reach check, use `e.get_inventory(defines.inventory.chest).set_bar(firstBlockedSlot)`. A value of 2 leaves one active slot; 1 blocks every slot. Items already above the bar remain and can still be extracted. Verified automatic inserter, pipe, copper and brick stocks use native bars.
- Equipment: find the actual armor stack in the main inventory, obtain `p.get_inventory(defines.inventory.character_armor)`, then call `armor[1].swap_stack(source)`. This equipped an inventory-crafted heavy armor and returned the previous light armor to the same main-inventory slot. Re-read the armor inventory and health.
- Research: `p.force.add_research(name)` queued `fluid-handling`, `heavy-armor`, `electric-energy-distribution-1`, `oil-gathering` and `military-2` in that order, including a technology whose prerequisite was already queued. Read `p.force.research_queue` and `current_research` to verify the order. `LuaForce.research_queue_enabled` does not exist in this runtime; do not use it.
- Recursive crafting consumes existing intermediates. Crafting two assembling-machine-1 items followed by one assembling-machine-2 consumed one of those two basic machines. A construction plan needing two basic machines plus one upgraded machine must provide three basic machines in total, or craft the additional basic machine after the upgrade.
- Before installing a temporary task runner, assert that `storage.electrify_run` is absent or has a `finished` tick. Never install a nested batch over an unfinished runner.
- Crafted guns may auto-equip into another weapon slot, and `p.insert` may auto-load ammunition. Search both main and weapon inventories. The selected index belongs to `p.character.selected_gun_index`, not LuaPlayer; move real ammunition into the matching ammunition slot. This equipped a submachine gun in slot 2 and preserved its actual ammunition.
- For predictable construction transfers, use `mainInventory.insert` and `mainInventory.remove` when the source/destination is specifically the main inventory. Keep the character's personal ammunition separate from outpost supplies. A zero-count take is not a filled order: critical take/put tasks require a minimum accepted count and stop before dependent work if it is missing.
- Coarse path resolution 2 missed the one-tile walkable water-pipe crossing. Explicit waypoints `(26.5,-12.5)` then `(26.5,-14.5)`, with `path_resolution_modifier=0` and `cache=false`, crossed successfully. These coordinates are seed-specific; inspect the actual clear gap before routing. The runner accepts per-move `resolution` overrides.
- A walk goal inside an assembler returned no path. Checking character placement and using `surface.find_non_colliding_position(characterName, goal, 3, 0.25)` selected a nearby clear point and completed the route. Also keep future build tiles clear of the character: standing on a planned inserter tile prevented cursor construction even with sufficient inventory.
- Verify generated line endpoints and tile counts before launch. A reversed negative-coordinate loop omitted four blue-output belt tiles; adding the explicit four-tile southbound segment before running the recovery restored the intended continuous route. Entity placement preflight alone does not prove transport continuity.
- When selecting a walking goal for a build batch, exclude future building collision boxes as well as existing obstacles. In the verified runner, inspect `prototypes.entity[task.n].collision_box`, rotate x/y extents for east/west, add a small character margin and search a nearby clear goal. This fixed a route that stopped exactly on its next pipe tile at (61.5,30.5). Also preflight pairwise future building rectangles and compare **actual recipe output counts** with material requirements: medium-pole crafting yielded one pole per recipe in this save. A successful 230-task recovery confirmed the revised movement logic. Keep endpoint builds within actual character reach and resume only missing tasks after reading the failed run.


## Native maintenance and safe batch exits

For live-verified repair_state use, pack durability checks, automatic pause on success/error, internal-loss monitoring, and unreachable post-rebuild pockets, read [verified repair and safe batches](references/verified-repair-and-safe-batches.md).

For stable off-belt staging, partial-ammunition metadata, non-transactional console failures, dynamic turret orientation and queued-craft recovery, read [verified conveyor and item traps](references/verified-belt-drift-and-item-metadata.md).

For belt-fed turret startup, true wired flamethrower stop/restore and residual-fire limits, read [verified turret commissioning](references/verified-turret-commissioning.md).

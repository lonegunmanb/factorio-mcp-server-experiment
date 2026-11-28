---
name: factorio-research-window-guard
description: Run a bounded Factorio research-rate window with automatic pause, API-safe progress measurement, and defense-loss guards through MCP. Use before claiming a research throughput target or measuring a recovered save.
---

# Factorio bounded research window guard

This skill measures one finite research window while protecting the live
factory. It was verified on Factorio 2.1.25 with factorio-mcp-server 1.0.3.
The bundled Lua guard is diagnostic plus automatic pause control: it does not
create items, repair entities, alter research, or build anything.

## Preconditions

- Use the Factorio MCP bridge described by
  [factorio-player-actions](../factorio-player-actions/SKILL.md); never use the
  GUI or a direct RCON client.
- Keep the game paused while inspecting, preflighting, and installing the
  guard. Confirm `get_server_status` returns `tickPaused=true`.
- Read `get_research_status` first and require an active research technology.
  The guard measures `LuaForce.research_progress`; never read the absent
  `LuaTechnology.research_progress` member.
- Run a minimal native API preflight before installation. The verified save
  requires `defines.inventory.crafter_input`, `crafter_output`, and `lab_input`.
- Confirm `storage.research_baseline_guard_v1` is absent or has `finished=true`.
  Do not install over an active runner or overwrite an unfinished handler.
- The bundled script contains current-save safety coordinates for two disabled
  flamethrower turrets and a south fire area. Recheck those entities and
  update the coordinates for another save before use.

## MCP sequence

1. Initialize the bridge, retain `Mcp-Session-Id`, and send
   `notifications/initialized` before `tools/list` or `tools/call`.
2. Call `set_tick_paused({"paused":true})`, then `get_server_status` and stop
   on any failed or non-paused result.
3. Perform the API preflight and read the current research, player health,
   nearby enemies, and the defense-only audit.
4. Send the contents of
   [research-window-guard.lua](scripts/research-window-guard.lua) as one
   `execute_command` call (`sc <code>`). Require its `installed=true` response.
5. In the same prepared sequence, call `set_tick_paused({"paused":false})`.
   Do not resume before installation succeeds. The guard runs for 3,600 ticks
   and pauses itself on deadline, research change, player danger, internal
   damage or loss, live south fire, empty turret, or low ammo under attack.
6. After the server reports `tickPaused=true`, read `storage` through a small
   `/sc` command and collect `start_progress`, `end_progress`, tick bounds,
   science and utility-upstream recipe-cycle counters, turret ammo, player
   health, losses, fire and stream counts. Also call `get_recent_logs` for the
   window.

## Guard behavior

The guard counts completed `processing-unit`, `flying-robot-frame`, and
`low-density-structure` recipe cycles alongside science-pack recipes. These
are recipe-cycle counts, not guaranteed product-item counts when productivity
effects apply; inspect live recipe products and productivity before converting
them to item throughput. The script preserves the previous `on_tick` handler and restores it on every
finish path. It wraps the tick body in `pcall`, pauses before final readback,
and records an explicit `outcome`. It snapshots every force-owned entity with
health and treats missing or newly damaged internal entities as a failed
window. Walls and turrets are tracked separately so a recorded outer-gun loss
does not masquerade as an internal factory failure.

Every 60 ticks it checks player health, enemies within 40 tiles, the disabled
flamethrower safety boundary, all ammo-turret inventories using
`defines.inventory.turret_ammo` and `stack.count`, then the watched entity set.
It aborts on an empty turret or on a turret with fewer than five magazines while
an enemy is within 35 tiles. A deadline is never reported as a throughput
success; it is a complete measurement only when the final readback is present
and the defense conditions remained acceptable.

## Rate calculation and acceptance

For a 500-unit technology, calculate:

`research_units_per_min = 500 * (end_progress - start_progress) * 3600 / (end_tick - start_tick)`

Do not count an interrupted window, a window that paused for a threat, or a
window whose final readback failed. Two independent complete windows are needed
to claim a sustained target such as 24 research units/min. A point-in-time lab
inventory, lifetime production total, or a guard that merely reached its
deadline is not proof of the target.

## Verified result

On the recovery copy, the guard ran from tick `3568040` to `3571680`, paused
automatically with `outcome="deadline"`, and sampled 61 times. Progress moved
from `0.4431466667` to `0.4552800000`, which calculates to approximately
`6/min`. Utility science crafting moved `79→81` recipe cycles; 45 ammo turrets
held a minimum of 10 magazines at both ends; player health stayed 250; there
were no tracked losses, fire, or streams. This proves the guard and the current
6/min baseline, not the 24/min objective.

On the later complete window `3587521→3591180`, the expanded counters recorded
utility `+2`, processing units `+4`, flying robot frames `+3`, and low-density
structures `+6` recipe cycles. This supports the current approximately 6/min
utility-science baseline and provides a live upstream comparison; it does not
alone prove spare capacity or stable inventory flow.

## Failure corrections

- `session not found or expired` immediately after HTTP 200 initialization:
  send `notifications/initialized` with the session header, then retry with a
  fresh session.
- `no player named 1` from `get_inventory`: first read `get_player_info` and
  pass its returned name (currently `lonegunmanb`) to `get_inventory`.
- An API or Lua error: leave the game paused, preserve the exact error, and do
  not infer a safe window or resume state.
- A current save without the two disabled flame turrets or with a different
  fire area: stop and adapt the safety preconditions before installing the
  guard; do not silently remove those checks.

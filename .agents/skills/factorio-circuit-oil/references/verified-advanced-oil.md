# Advanced-oil buffers — live Factorio 2.1.25

Base 2.1.25 and factorio-mcp-server 1.0.3. All machines/pipes used real player inventory, native crafting and walking. Original basic refinery was preserved.

Advanced refinery (64.5,39.5), north: water input target (63.5,42.5), crude (65.5,42.5), heavy output (62.5,36.5), light (64.5,36.5), gas (66.5,36.5). Read actual recipe-dependent fluid storages and `get_fluid_box_pipe_connections(i)` before routing; refinery/chemical plants should be queried by **name**, not assumed entity type.

Separate heavy (54.5,36.5), light (64.5,20.5), gas (73.5,35.5) buffers. Heavy cracking plant (52.5,50.5), lubricant (64.5,50.5), light cracking (76.5,50.5). Lubricant buffer (65.5,56.5). Plans are seed-specific in `.cache/oil-balance-plans.json` plus `.cache/oil-balance-recovery-plans.json`; do not replay complete plans over the live factory.

Heavy pump (55.5,41), south, reads heavy tank with real red wire; enabled when `heavy-oil>2000`. Uncontrolled heavy bypass supplies lubricant before cracking. Light pump (68,21.5), east, reads light tank and enables for `light-oil>1000`. Wire pattern:

```lua
local a=pump.get_wire_connector(defines.wire_connector_id.circuit_red,true)
local b=tank.get_wire_connector(defines.wire_connector_id.circuit_red,true)
assert(a.connect_to(b)) -- respect normal wire reach
local cb=pump.get_or_create_control_behavior()
cb.circuit_enable_disable=true
cb.circuit_condition={first_signal={type="fluid",name="heavy-oil"},comparator=">",constant=2000}
```

The condition definition is flat in 2.1.25. Read back `circuit_condition.fulfilled`, pump status, tank fluid, downstream fluid and actual plant product counts. At tick 2137232 heavy cracking had completed 114 cycles, lubricant 131, light cracking 58, and both circuit conditions were fulfilled. This verifies production and above-threshold dispatch; a complete low/high inventory cycle was not yet verified at that snapshot.

Gas buffer was linked back to the original gas network feeding plastic/sulfur through a separate underground header on y33.5. Both refineries now have an actual consumer; a gas tank alone would eventually fill and stall refining. Heavy cracking output returns to the light tank, and light cracking output returns to gas.

Recovery: omitted medium-pole coverage left lubricant with status `no_power` despite connected fluid. Added pole (67.5,48.5), then observed lubricant production and no global low/no-power entities. Underground endpoints must expose a normal port toward their next pipe; do not turn sideways directly from an underground end. When a route failed at a distant endpoint or because the character stood on its planned pipe, move into reach and avoid **future** build footprints as well as existing obstacles. Resume only the failed task and remaining tasks after inspecting `storage.electrify_run`.

Reference: 1207-Favorites Advanced Oil Processing Allrounder Mk2, `-KoMuqtFuzvniatJuoa7`; decoded locally in `blueprints/advanced-oil-reference/allrounder.json`. Only separate buffers and controlled cracking were borrowed; its large old robot-based layout was not imported.

# Verified turret commissioning and circuit stop

Verified in the live base2.1.25/MCP1.0.3 save on2026-11-28. Use for a new belt-fed turret or an emergency stop configured through normal circuit controls; do not infer combat safety from a quiet test.

## Prime ammunition before commissioning

Placement preflight proves space, not transport continuity. Read an inserter's actual pickup/drop positions and targets, underground types/neighbours, power and real line contents. An ordinary arm at(73.5,28.5) dropped at x74.699 while the intended underground input was x75.5. A real long-handed arm instead picked the existing ammunition belt at x71.5 and dropped correctly at x75.699.

A new gun's300-tick empty-ammo grace expired before ammunition traversed the horizontal/vertical underground segments. The safety runner correctly paused. After reading back the partially completed route, the empty gun was normally mined into inventory; a600-tick bounded run primed the verified belt, then the same real gun item was built again and observed for600ticks. At3347286 the turret contained10 automatically delivered magazines, with no hand ammunition insertion. Prime a new line before placing its consumer or choose a startup deadline from actual transit. An empty installed critical gun must not be left outside the safety checks.

## A false condition requires a real wire

Setting a turret's circuit condition while unwired did not disable it: false fulfillment alone was insufficient evidence. In the verified recovery, each flamethrower was physically connected by a native red connector to a reachable local pole. Check the chosen virtual signal is absent/zero in that circuit network.

```lua
local ec=turret.get_wire_connector(defines.wire_connector_id.circuit_red,true)
local pc=pole.get_wire_connector(defines.wire_connector_id.circuit_red,true)
-- Connect once, within native reach/range. Existing connections require readback.
local connected=ec.connect_to(pc)
local cb=turret.get_or_create_control_behavior()
cb.circuit_enable_disable=true
cb.circuit_condition={first_signal={type="virtual",name="signal-Z"},comparator="=",constant=1}
```

After advancing3 bounded ticks with automatic pause, `cb.disabled` was true on each actual turret. Changing only the condition constant to0 and advancing3ticks restored `cb.disabled=false` and `fulfilled=true`. Both were verified enabled again at3351379. Record the actual network signal and disabled state; `entity.active` or condition fulfillment alone is not the acceptance check.

Calling `connect_to` a second time on an existing wire returned false, causing an assert before the intended condition restore. Console/task errors do not roll back the first successful disable. Read back the real wire and control state; when already connected, configure the condition without repeating that assertion. Restore the intended operating state explicitly and verify it.

This stops new firing, not already launched streams or existing ground fire. Residual fire caused real further damage after old turrets were normally mined. Keep planning paused, verify fire entities and damaged/missing internal facilities, and allow only monitored bounded recovery. Do not erase fire, manufacture damage for testing or claim a quiet window proves safe firing geometry.

Success: actual automatic ammunition arrival; wired disable and restore read back correctly; supply and internal facilities intact. Actual attack/fire separation, repair coverage and real robot repairs are separate acceptance conditions. Seed-specific proof is in `.cache/southeast-friendly-fire-fix/control-verification.json` and `east-correction.md`.

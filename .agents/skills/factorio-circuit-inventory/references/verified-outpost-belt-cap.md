# Verified remote ammunition cap, Factorio 2.1.25

Use when a long automatically supplied outpost line would otherwise sequester hundreds of magazines. The live example uses175yellow belts, two splitters and two powered fast arms supplying oil guns(-101,204)/(-113,220), from the western ammunition ring. Source and construction were inventory-backed; the original ring's separate red network4 and `<500` feed condition were preserved.

## Prove delivery before adding control

Wait a bounded transport interval, inspect real magazines on BOTH final pickup belts, power, and actual pickup/drop targets. In this save both guns started20; taking12 real magazines from each into inventory left8, and powered automatic arms restored each to10 within3seconds. This is stronger evidence than a placed arm or a seeded gun alone.

## Read disjoint belt segments, not a graph guess

At most one whole-belt reader per uninterrupted segment. Splitters separate the example into a136-tile main,4-tile direct tail and35-tile far tail. Set `read_contents=true` and `read_contents_mode=defines.control_behavior.transport_belt.content_read_mode.entire_belt_hold` only on the chosen reader. Relay belts have `read_contents=false`.

The whole-segment signal also includes associated splitter half-lines. The live, matched2.1 API exposed splitter transport-line indices1..8. For this exact orientation only: source splitter(-100.5,61)d12 and final(-102,197.5)d8, the136-tile main includes source5/6 and final1/2; direct4 includes final5/6; far35 includes final7/8. These eight halves are disjoint. Do not transfer these indices to different orientations without native verification.

For each reader `h`, native circuit value is `h.get_signal({type="item",name="firearm-magazine",quality="normal"},defines.wire_connector_id.circuit_red)`. A connector exposes `network_id`, NOT `network`. Native `get_transport_line(j).total_segment_length` tied each boundary half to the correct read segment. Sum item counts on exactly the declared ordinary belt lines plus their assigned half-lines; compare against the circuit read in the SAME paused snapshot.

1. First give the3readers isolated red networks. At tick3095287 their actual/expected values were250/250,18/18,141/141, distinct networks7/8/9, total409.
2. Then join the isolated remote readers via ordinary unreading belt connectors, with native wires at most8tiles apart. Do not wire to old ring readers, turret inventory or green networks. At tick3096551 all three native reads were416, matching the contemporary257+18+141 expected. The time change explains409→416.
3. Only after these proofs enable the source gate. Configuring a wire is not proof of a correct sum; do not multiply the merged signal by counting all3read-head values.

## Gate only the entrance

Use the inherited `LuaGenericOnOffControlBehavior` fields on the entrance transport belt: `circuit_enable_disable=true`, `circuit_condition={first_signal={type="item",name="firearm-magazine"},comparator="<",constant=256}`. The live gate is(-101.5,61.5); reader(-101.5,62.5) connects to it. Leave both terminal pickup belts and arms running, so downstream inventory can be consumed while new input stops.

This is an approximate replenishment threshold, not retroactive deletion or a hard instantaneous inventory clamp. At activation tick3096703 total419 exceeded256, native fulfilled=false/disabled=true stopped the entrance, all existing real ammunition stayed, and both guns retained10. Preserve over-threshold stock and let normal demand consume it. Recheck downstream flow, no new internal loss, and the old ring condition after the change.

Machine-readable proof in this project: `.cache/remote-ammo-live-proof.json`; native case verifier `.cache/defense-logistics-review/remote-cap-verify-readonly.lua`. Coordinates and inventory targets are case-specific; the isolated-read→merged-read→gate sequence is reusable.

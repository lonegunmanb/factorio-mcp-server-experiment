# Verified conveyor drift and item metadata traps

Verified in the live base 2.1.25 / factorio-mcp-server 1.0.3 save, 2026-11-28.

## Stable standing positions

`walking_state.walking=false` does not prevent belt transport. During a native 40-second craft/wait, a character intended to stand near `(21,-25)` drifted to approximately `(-9.023,-24.938)`, making the subsequent chest transfer unreachable. This was conveyor motion, not teleportation or a broken reach API.

Before requesting a path to a staging/wait position, reject goals in existing belt/underground/splitter bounding boxes, padded by the character collision radius plus 0.3 tiles. Also exclude planned building collision boxes. Permit an explicit `allow_belt` exception only for short transit waypoints, not waiting/crafting. Verified stable staging positions in this seed include `(19,-31)` and a clear point near `(0,9)`; the runner resolves the latter to roughly `(-0.38,8.52)`.

Success: after the entire craft/observation interval, position stays stable and the next native reach check passes. Inspect actual position after errors before retrying any transfer.

## Magazine metadata and non-transactional console errors

Assigning `LuaItemStack.count` on a partly used ammo stack reset its `.ammo` to a full magazine in this runtime. A split first inserted items in the destination and then failed an assertion after changing the source. The console error did not roll back either earlier write.

Do not split partly used ammo stacks by assigning `.count`. Keep personal gun ammo separate from construction supplies; use metadata-preserving native stack transfers when applicable, and inspect `.ammo` and counts on both sides. If a console action fails, pause and read the actual inventories/world before any retry. Never assume `executed=false` means no mutation happened. In the verified incident one full magazine was conservatively debited after readback so no extra ammunition remained.

## Turret direction is dynamic

A native gun-turret build at `(46,-35)` succeeded but reported a different direction after targeting. Build validation must confirm exact entity name and position, but must not require a fixed post-build gun-turret direction. Keep direction checks for belts, inserters, pipes and other orientation-sensitive entities. Read back before rebuilding after an ambiguous result.

## Already queued crafting

On recovery use a `craftwait` task (`p.crafting_queue_size==0`) when native crafting was already queued. Do not enqueue the original recipes a second time merely because a prior action ended after queuing them.

## Inserter filters require an explicit enable switch

In live 2.1.25, setting `inserter_filter_mode="whitelist"` and `set_filter(1,{name=...})` left `use_filters=false`. Readback on both repaired copper-furnace arms exposed the inactive filter. After a reach check, set `e.use_filters=true`, then the mode and filter slots. Read back `e.use_filters` and `e.get_filter(1)`; both copper arms were verified enabled at tick3,170,352. The shared runner's `filter` action now includes this switch. A configured slot alone is not an active filter.

# Native repair and bounded batches — live verified 2.1.25

Verified on 2026-11-28 with base 2.1.25 + factorio-mcp-server 1.0.3. Use the connected character, real inventory and native reach. Do not assign entity health or create repair tools.

## Repair

1. Recipe/technology are runtime facts: this save required native `repair-pack` research (25 red science) before crafting packs.
2. Walk into reach. Clear the cursor, transfer an actual main-inventory repair-pack stack into it, and record entity health plus pack count and durability.
3. In the single active bounded tick runner, repeat `p.selected=e; p.repair_state={repairing=true,position=e.position}` each tick until `e.health>=e.max_health-0.001`. Stop on lost reach, missing target/packs, player threat, or 600-tick repair timeout.
4. Stop repair, clear the cursor back into inventory (preserving partial durability), restore previous handlers, and pause.

Live proof: gun `(43,25)` went from181.000015 to400 while a real pack's durability fell300→190; later gun `(-100,20)` went161→400, consuming the remaining31 durability and leaving211 on the next real pack. Repaired belt health can round to149.999969/150: use a small tolerance rather than treating this as unrepaired damage.

## Batch cleanup and safety

One runner owns controls. Assert any previous run is finished; preserve/chain the prior on_tick/path handlers. A common finish function stops walking/mining/repair, returns cursor items, records actual success/error/position, restores handlers and sets `game.tick_paused=true`. Deadline expiry must be an incomplete error, never success. Native crafting can continue in its queue after failure; inspect before reordering crafts.

Track expected friendly entity references/unit numbers and health every60ticks. Newly missing/damaged INTERNAL infrastructure must abort/pause. Explicit intentional mining is allowlisted by old unit number. Register rebuilt entities. Treat outer guns/walls separately: tolerate recorded damage but pause if a critical turret is empty, destroyed or near collapse. Give a newly built gun only a short seeding grace, and follow its build immediately with an inventory-backed minimum-ammo transfer.

Live proof: the patched runner paused on normal completion at3030309 and on a no-path error at3042272. The latter had completed all149 south/oil builds and stopped on a final repair approach; read task index and world state, then resume only remaining work. Further north work likewise completed its builds before an unnecessary final walking goal failed. Avoid decorative return-home moves; they can cause false batch failure.

## Navigation recovery

A collision-free point can be an unreachable pocket between a furnace and a drill. The `future collision box` check alone is insufficient. At south belt `(6.5,65.5)`, the pocket goal `(8.5,66.5)` had no path after rebuilding; approaching from open `(14,60)` allowed the real repair within the current10-tile reach. Use a different reachable exterior approach after a verified failure; do not blindly reinstall the same failed route or claim already completed construction failed.

Before launch validate every move has finite x/y, every target is within reach from a plausible approach, and material/recipe output counts cover the full batch. Missing x/y in offline agent-generated JSON was caught before gameplay and replaced with inspected safe approaches.


## Dedicated event-based safety watch

Live-verified2026-11-28: `.cache/defense-watch/install-event-watch.lua` chains existing injury/death/build/mining events, caches expected entities/turrets/power consumers and publishes `factorio_defense_status()`. One read returns only exceptions and region counts. Reconcile cached references every600ticks; intentional mining must remove expectations, rebuilt entities must register. A34-wall/four-underground-end corridor verified no false missing-entity alerts. Initial or post-reload installation may require one complete baseline scan; ordinary assessments must not repeat it.

Include player-proximity enemies and a sufficient margin outside defended regions. A west boundary at-130 missed approaching units at-132..136; extending to-155 and nearPlayer45 fixed this. Empty Lua arrays may encode as{}: normalize before testing emptiness. Exclude dynamic robots from persistent infrastructure expectations; entering a roboport is not destruction. Query must fail visibly if runtime helper disappeared after reload.

Regular movement retains the40tile enemy guard. A specifically prepared retreat/short defense observation behind verified armed defenses can use task.guard_radius10..15, retaining player-health, missing-entity, internal-damage and empty-ammo checks. This is not a generic way to disable threat checks.

## Native fast replacement and burst ammunition — verified 2.1.25

At tick3405180, inventory-backed native fast replacement of two ordinary inserters succeeded, but the bounded monitor then mistook the old unit references disappearing for enemy destruction. The third source replacement had not run. Readback confirmed exactly two fast inserters and one unconsumed fast item; continuing only the remaining source tasks completed at3406198. Do not replay crafts or both completed replacements.

Before a specifically authorized normal-to-fast upgrade, add the OLD inserter unit_number to the runner's intentional-removal allowlist, then use the ordinary real cursor build and register the new entity. Scope this to the intended compatible replacement; it must not allow unrelated missing entities. After replacement re-read real pickup/drop targets, power, filter, native wires and control conditions. In this save all3 fast replacements preserved the firearm-magazine whitelist; the source retained its independent GREEN old-gun>9 condition and old gun10.

The original source/loader ordinary arms allowed a real43-enemy burst to empty gun(69,-23), despite a valid route. Root used native transfer_stack of21 real magazines from the unused weapon slot, preserving first-magazine ammo3; that emergency transfer is not automatic supply proof. Replacing3 arms with fast and changing the existing RED line cap20→60 was the subsequent automation repair. A3602tick quiet window showed line43→61 (one-item in-flight overshoot), old gun minimum10 and the other gun automatic9→10; no comparable attack occurred, so burst endurance is still unverified. A larger buffer or faster inserter does not increase ammunition manufacturing.

Use actual entity types ammo-turret, fluid-turret and electric-turret for outer gun classification. The name flamethrower-turret has type fluid-turret; treating it as internal falsely aborted on a confirmed medium-biter15HP external hit. Continue critical-health protection for all gun types; this classification is not permission to ignore new internal losses.

## Native assembler upgrade readback

At3438951 main scoped the intentional-old-unit allowance to assembling-machine-1→assembling-machine-2,then used native inventory-backed cursorfastreplacement. Recipeelectronic-circuit,contentsandendpointswerepreserved,realoldAM1returned,andnewmachinehad.75speed. Its products_finished reset(new17at3439794),soequalwindowcountercomparisonsmuststartafterupgrade. Later107→197over3602ticksverified90/min. Do not globallyallowmissingentities merely to suppressnativeupgradefalsealarms.

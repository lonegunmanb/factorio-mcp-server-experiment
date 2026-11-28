# Verified mixed mining and blocked output audits

Verified base 2.1.25, 2026-11-28.

## Mixed ore can silently change a furnace's product

A copper drill at `(36.5,-30.5)` covered 23 copper tiles and two stone tiles. Stone entered the shared furnace at `(36,-28)`, selected the stone-brick recipe and contaminated the copper transport network. Electric drills in this save have `filter_slot_count=0`; a guessed mining filter is not a fix.

Read the drill's actual mining area and resource types, furnace recipe/input/output, and every transport line (including underground interiors). The permanent repair moved the real drill to `(38.5,-33.5)`, whose mining area contains 25 copper-only tiles; four real belts and a copper-ore-filtered input arm feed the rebuilt furnace. The furnace and its copper-plate-filtered output arm were verified producing 62 new copper crafts. All 45 misplaced bricks were recovered from 212 belt targets without removing copper plates. The former drill position is intentionally now a belt.

Success: ore source is pure, furnace recipe stays correct, no bricks remain on the copper network, and downstream red/blue science actually resumes. Cleaning a belt without fixing mixed mining only postpones recurrence.

## A full furnace or a placed drain is not verified throughput

Core iron furnaces `(16,14)` and `(16,21)` remained at 497 and 1301 crafts with 100 output plates after a fresh extraction route was built. Their miners stayed idle. The new route moved plates and helped green circuits, but it did not prove these local furnaces restarted. Read actual craft counters over a bounded observation window.

Audit lanes as well as belt connections. Here southern iron side-loaded the same fully compressed lane used by both furnace output arms; the other lane remained unused. Do not rebuild recipes, fuel or underground pairs that are already correct. A permanent repair must give the local output space while preserving the southern flow. That repair remained unbuilt at this recording.

## Nominal rates versus observed rates

An additional AM1 copper-cable machine at `(6.5,-8.5)` increased measured green-circuit production from 60 to 90/min after a 7,200-tick observation; its craft counter increased by 114. Quote measured rates only after observation and check source inventory trends. At that point copper consumption exceeded copper production, prompting a full-furnace/output audit before building more mines.

## Raw feed can side-load a pure product export

Base 2.1.25 live case, ticks 3388623→3388897: twelve new copper furnaces each held 100 finished plates, but private cable/green counters stayed 371/444 and PU/LDS/Y stayed 0/1/0. The copper-filtered source arm(-26.5,13.5) was powered yet waiting: its pickup dead-end(-26.5,12.5) held coal 3 + copper ore 1 in the same lane that blocked upstream copper. Cleaning that end alone had already recurred.

Trace the actual product flow upstream with e.belt_neighbours.inputs/outputs and e.underground_belt_neighbour; inspect every get_transport_line(i), including underground interiors, and nearby inserters' true pickup/drop positions. A currently copper-filled tile is not proof of a pure source: (-24.5,-0.5) also held coal. The verified junction was product(55.5,1.5), fed both by pure copper(56.5,1.5) and raw coal/ore tail(55.5,0.5).

The last legitimate furnace feeder(56.5,-0.5) picked(55.5,-0.5) for furnace(58,0); no inserter used the extra tail(55.5,0.5). Main used the inventory-backed runner's normal p.mine_entity on just that unused belt, preserving the real entity/items instead of destroying or voiding them. Tick 3388897 readback confirmed tail absent, the legitimate feeder unchanged, no belt output from the retained supply end, and exactly one pure-product input at the junction. Removing a whole supply column or merely moving the private pickup was unnecessary.

After fixing ingress, recover historical coal/ore once from the complete finished-product route and its west cable branch; include hidden underground lines and preserve real item counts into inventory. The prepared whitelist contained 64 export/public nodes  + 64 west-branch nodes; the private 39 were already copper-only. Keep the private Cu filter and restrict the west branch to copper after confirming its five consumers all make copper-cable. A finite junk chest, loop without a consumer, or repeated manual tail clearing is not a permanent repair.

Subsequent main verification:35coal/3ore normally recovered,all167nodes stayed pure over repeated windows,newfurnaces andcable/green/PU/LDS/Y rose,andactualyellowreachedaworkinglab/research. ActiveCu248 excludesunused55.5,0.5;historical249preflightunchanged. LatercontinuousfilteredCu bridge andsecondcablebranchmakecurrentpurity174nodes. Oldsourcefastwasnormallyretired/reused,notmissing. See [frame/science priority](verified-frame-science-priority.md) and.cache/private-copper-permanent-fix/ forcurrentnativeevidence;do notreplayoldtasks.

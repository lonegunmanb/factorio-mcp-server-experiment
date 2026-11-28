# Verified oil-to-plastic line (base 2.1.25)

This is live evidence from the current seed, not a portable coordinate blueprint.

Two real inventory-crafted pumpjacks at (-107.5,208.5) and (-109.5,216.5) were connected by medium poles to the existing steam network. Actual extraction unlocked oil processing. Their output targets were read with `get_fluid_box_pipe_connections(1)`, rather than guessed from another rotation.

Twenty-seven underground-pipe pairs plus corner pipes delivered crude to the base refinery (-4.5,25.5), input target (-3.5,28.5). The observed prototype maximum distance was10; ten-tile-separated pairs carried fluid. North-facing upper ends / south-facing lower ends connect vertical runs; east-facing right ends / west-facing left ends connect westward runs. Adjacent facing normal ports connect consecutive pairs.

Basic oil processing exposes **two current storages**, not the five refinery prototype boxes. Index1 was crude input and index2 petroleum output, target(-2.5,22.5). Iterating indexes1..5 failed at3. Use the current recipe's storage metadata, filters and actual pipe connections.

The plastic chemical plant (0.5,21.5), direction0, exposed merged petroleum inputs on its north side. Gas was routed to the left target(-0.5,19.5); the right target was unnecessary. Coal arrived by belts, including a real underground-belt crossing of the ammo line. Output was inserted into a capped native chest.

Failures and corrections:
- The long crude route intersected one tree. It was mined by the character while in reach, with real wood returned. No entity was deleted remotely.
- The new coal branch arm was outside every pole's supply square. It reported no_power; adding a reachable small pole restored it. Wires being connected nearby did not prove arm coverage.
- A wider power census found two old ammo-feed arms that had lost coverage after a drill/pole relocation. One local pole restored both. Recheck existing consumers after changing poles.

Acceptance: refinery63 finished cycles, chemical103 finished cycles, 200 plastic bars in the output chest, and no player entities in low/no-power state at the final survey. At this point the capped product buffer correctly stopped further production. To verify ongoing demand later, consume products through the next automated chain and re-read input flow, cycles and stock; don't spawn or clear fluids as a test.

The detailed seed-specific route and factory handoff are in the project's .cache. Keep character/enemy checks active: a biter nest lies southeast of this oil field; use the northern corridor.

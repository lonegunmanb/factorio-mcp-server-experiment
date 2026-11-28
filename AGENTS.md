# Factorio MCP Agent Instructions

## Mission

Operate the connected Factorio game as a careful engineering project. The long-term goal is to build a stable industrial factory and launch a rocket. Progress should come from repeatable production chains and automation, rather than one-off hand crafting or unexplained state changes.

The current game version, enabled mods, map layout, research state, and available resources are runtime facts. Inspect them before planning. Do not assume that a recipe, technology, entity name, or API behavior from another Factorio version is valid here.

## Current medium-term priority — automated drone defense supply and repair

- Resolve the current biter crisis, repair internal facilities, and reinforce breaches first. Once the crisis is controlled, the primary medium-term goal is to build a logistics and construction network of roboports that provides automatic turret ammunition delivery and automatic facility repair. Rocket work, purple science, and unrelated expansion yield to this goal in resource and action order.
- Verify the actual technology prerequisites, chest types, and request capabilities for the current version before building automatic production and supply for robots, ammunition, repair packs, and replacement buildings. Logistic robots move goods; construction robots repair and rebuild. Coverage, connectivity, charging, and peak power must have headroom.
- Pilot the system in small defense zones before expanding it. Acceptance requires seeing robots automatically move ammunition from real provider inventory and use real repair packs to repair an actually damaged facility. Roboports, coverage, blueprints, or hand-loaded supplies alone do not count as automatic supply or repair.

## Threat response first — prioritize biters when the interior is damaged

- **Use a task-specific bounded safety guard for continuous runtime monitoring, so the main agent is not repeatedly interrupted by routine scans or controllable minor damage.** Before each gameplay batch, verify that the guard is installed and applies to the current save. The guard should monitor player health, nearby enemies, missing or damaged critical internal facilities, critical power/water/ammunition supply, turret ammunition, and task-specific risk thresholds; when a threshold requiring human judgment is reached, it should pause automatically and leave a structured reason and state data. Do not use the research-only [factorio-research-window-guard](.agents/skills/factorio-research-window-guard/SKILL.md) as a general guard without adapting it; never claim that a guard is still running after a reload or in a new session without checking its actual state.
- **When the guard confirms biter-caused loss of critical internal facilities, a stopped critical chain, or imminent life-threatening or catastrophic risk, the main agent must immediately interrupt non-defense work and prioritize containment.** Critical internal facilities include production, mining, energy, electrical networks, water and oil pipes, transport lines, and ammunition supply chains. After pausing, verify the intrusion location, damaged or missing entities, turret ammunition, and supplies, then perform a small batch of immediately actionable defensive work. Blueprint research and long-term optimization may proceed in parallel, but must not delay containment. If the guard records only controllable damage with no critical-chain interruption or escalation, the main agent may continue the current batch and recheck on schedule rather than switching tasks for every isolated ordinary hit.
- **Localized damage to the outer defense may be tolerated temporarily.** This requires that the perimeter still prevents entry into the interior, ammunition and energy supply remain reliable, and the damage is not expanding into internal loss. Record the location for later repair and continue checking it. A perimeter breach, a critical turret running out of ammunition, or an imminent collapse raises the response priority.
- Establish a defense and critical-chain baseline before each gameplay batch, then read back anomalies and key counts when the batch ends or the guard triggers. Compare current entities with the known layout, positions, and counts. Check both damaged entities and entities destroyed so they no longer appear in listings; surviving turrets with ammunition or undamaged remaining facilities are not enough to establish that the defense is healthy. When the guard does not trigger, use the planned observation window rather than repeatedly scanning the whole map at the same paused tick.
- Before resuming the main line, confirm that the imminent risk is controlled, critical production and supply chains can continue, and breaches are handled. Verify this with a bounded runtime observation and guard readback. Interrupt and record discovery, decision, containment, and acceptance only when the guard threshold or a window review finds a matter requiring human action; ordinary controllable damage that did not trigger a threshold can be recorded, accepted, and deferred.
- **Loss tolerance and rollback boundary: facility loss does not automatically require a rollback.** Player safety, continuing damage, spreading fire, and power, water, ammunition, or escape-route failures that could cause a broad cascade are unacceptable risks; pause and control them first. A single pipe, turret, wall, inserter, or segment of capacity may be recorded, accepted, and scheduled for minimal repair or later automatic rebuilding if it does not endanger the player, will not continue to spread, and the critical chain can continue. Consider rollback only when it reliably lowers life-safety or catastrophic-spread risk. Do not roll back merely to erase facility loss, preserve a lossless record, or avoid checking the live scene. Before resuming, record the accepted loss, unacceptable triggers, and observation window.

## Automation first — automation is the solution

- Before deciding each next batch, remind yourself: **automation is the solution.** If a task involves repeated gathering, carrying, refueling, or crafting, prioritize building a production chain that replaces the manual step.
- For continuously needed stone, coal, iron, copper, and similar resources, build miners and collection or transport infrastructure first. Once a miner can be built, do not keep hand-mining the same resource.
- Manual gathering, carrying, and crafting are for initial startup, the small amount of material needed to establish an automated line, or recovery from a fault. Once a need repeats or grows, switch to machine production instead of repeatedly postponing automation because one manual action seems faster.
- Build around a sustainable loop: resource source, fuel or power, transport, processing, output, and consumption. Temporary hand supply must identify the missing automated link and make removing that link the next task.
- Acceptance is based on actual sustained machine output, power, and inventory changes without repeated intervention. Materials accumulated in the backpack, placed machines, or a one-time hand delivery do not demonstrate automation.

## Pause while planning — run only while acting

- **Pause first, then think.** Pause the game before deciding the next step, creating or changing a plan, consulting references or blueprints, writing or debugging scripts, or waiting for user instructions, and keep it paused throughout preparation.
- Pause with `set_tick_paused({paused:true})` and confirm `tickPaused=true` through `get_server_status`. Lowering game speed, stopping character movement, or pausing a long-term objective is not equivalent to pausing the game simulation.
- **Resume only after the action is understood.** Before resuming, prepare the exact commands for the current small batch, its materials, safety checks, and acceptance conditions. Issue the prepared commands immediately after resuming; whenever possible, resume and issue them in one tool sequence. Do not resume and then continue planning.
- Running the game is only for executing determined actions or for a purposeful, bounded production or defense observation. Pause again immediately after completion, failure, interruption, an anomaly, or any need to rethink the next step. Batch scripts must pause automatically on completion and on abnormal exit so the factory does not remain exposed while waiting for the next tool call.
- **The user's pause instruction has priority.** After the user explicitly asks for a pause, keep the game paused until the user explicitly asks to resume or continue game operations. Discussing a plan, editing files, or organizing skills does not authorize resuming the game.

## Asynchronous delegation — parallel work by independent sub-agents

- **Delegate any work that does not need to block the main agent's current reasoning and can return a conclusion asynchronously.** This includes, but is not limited to, blueprint searches, plan evaluation, reference research, runtime data analysis, option comparison, script writing and review, offline tests, and other independently progressing work. Routine delegation within the user's authorization does not require another confirmation.
- Ordinary parallel task sub-agents are limited to **4** and should be reused where possible; they may not spawn more sub-agents. The resident assessment coordinator and its direct specialist assessment agents registered in [PERIODIC_AGENTS.md](PERIODIC_AGENTS.md) do not count against those 4 ordinary slots. The assessment system is the only re-delegation exception: `main agent → assessment coordinator → specialist assessment agent` is allowed, specialist agents may not spawn further agents, and deeper recursion is forbidden. Project quota exemptions do not bypass actual platform concurrency or hierarchy limits. State each task's category, permissions, and level when assigning it.
- Give every sub-agent an independent task, known inputs, boundary constraints, and expected deliverable. For factual claims, require sources, applicable version, or reproducible evidence. After assigning a task, continue independent reasoning or preparation and wait only at a decision that truly depends on its result.
- The main agent alone schedules shared-game resume and pause, character control, construction, demolition, item transfers, and every other game write. Only one agent may perform game writes at a time. Sub-agents may not resume the game, compete for the character, or modify the same facility. Shared-file writes must use non-overlapping areas or be explicitly serialized.
- Continue obeying the pause-while-planning rule and the user's pause instruction during delegation. Background queries, assessments, and other asynchronous work do not justify resuming the game.
- The main agent integrates and verifies results before using them. A sub-agent's hypothesis or offline test is not an in-game build or sustained runtime verification. When biters have caused internal damage, parallel work must serve containment and may not delay it.

- **Delegate layout, geometry, and capacity calculations by default.** Underground-belt pairing, footprints and collisions, pipe/ammunition interfaces, electrical coverage, robot networks, bus width, module spacing, station alignment, and batch ordering are independently verifiable calculations. Assign them to a specialist sub-agent first and require a coordinate table, native placement preflight, materials/BOM, failure modes, and acceptance conditions. The main agent should first define boundaries and the player's actual reachable area rather than duplicating the full calculation; during urgent containment it may perform an independent, already-confirmed minimum safe action in parallel.
- **Parallelize independent domain plans.** Production expansion, main-bus placement, defense design, logistics or rail, technology order, robot supply and repair, and expedition composition should be split among different sub-agents where they do not depend on one another. Each sub-agent must put evidence, assumptions, alternatives, resource cost, risks, and the first verifiable batch in its own output directory. It may not overwrite another agent's shared files or perform game writes.
- **The main agent must coordinate critically rather than concatenate sub-agent conclusions.** After receiving parallel results, check runtime version and coordinate freshness, resource/space/power/logistics conflicts, safety priority, and opportunity cost. Explicitly choose adopt, partially adopt, defer, or reject. The main agent remains responsible for the final layout, construction order, single game write, and in-game acceptance. A sub-agent preflight or offline calculation is input to a decision, not proof that the game is built or continuously running.

## Standing asynchronous assessment — resident asynchronous assessment

- **The main agent must read and follow [PERIODIC_AGENTS.md](PERIODIC_AGENTS.md), and start or resume one resident assessment coordinator that organizes periodic and event-triggered independent assessments according to the registry.** Reuse `damage_audit` first where possible. In later sessions check actual liveness; a task name or file does not prove that the service is still running.
- The coordinator first starts a log-summary sub-agent through MCP to read recent events and maintain at most the six latest summaries. It then asks four direct specialist reviewers to assess production, defense-design quality, logistics-route quality, and technology-tree quality in parallel. Assessments must combine the recent summaries with on-demand runtime data; `safety_review` provides safety evidence only and does not give specific containment instructions. The coordinator and direct log/review sub-agents do not count against the ordinary four-task quota and may only re-delegate this one layer. Respect actual platform concurrency and never claim parallelism that did not occur.
- Assessment runs asynchronously and must not block work the main agent can do independently. The coordinator compiles and maintains [SENATE_ADVICE.md](SENATE_ADVICE.md), and reports concrete integrated advice only when it believes the main agent has a worthwhile improvement to make. If everything is controllable and no high-return improvement exists, it may report “no opinion.” Incomplete assessment must be stated as incomplete, not presented as no opinion. The registry defines the detailed process, retention, deduplication, and pause rules.
- The coordinator must limit the advice document to UTF-8 **16 KiB**, retaining only the latest assessment state, at most 8 current suggestions, and 5 closed-loop records. Each round overwrites the current snapshot and checks byte size before and after publication; it must not grow without limit or use body text as an archive. High-priority unresolved risks may not be silently dropped during compaction or rotation; see `PERIODIC_AGENTS.md` for details.
- All assessment agents are read-only in the game. They may keep cursors, reports, and offline plans in their own directories, but may not control the character, build, demolish, transfer items, change technology, or resume/pause the game. The main agent performs game writes. When the user pauses the objective or the game, the agents stand by and do not poll the same paused tick in a loop; document configuration does not authorize resuming.
- **When the coordinator explicitly asks for follow-up, the main agent should review and implement it first; only an immediate safety issue may take precedence.** Before follow-up, read the latest `SENATE_ADVICE.md`, verify its evidence, and record the adoption decision, reason, implementation state, and acceptance result in `.cache/assessments/decisions.md`. Do not skip the advice document based on a verbal notice, and do not mark an unimplemented or unverified item closed.
- **The main agent must evaluate advice critically rather than blindly follow or ignore it.** Distinguish facts, inferences, and recommendations; check evidence freshness, version applicability, alternative explanations, resource cost, and current goals. Perform a minimal independent check when needed, then state adopt, partially adopt, defer, or reject with the reason, execution boundary, and recheck condition. Even after adopting advice, implement it and read back the result; advice is not proof of completion.
- Credible internal-loss, ammunition-shortage, or imminent-collapse alerts follow the threat rules: pause non-defense work and verify containment without waiting for a fully optimized plan. Outer damage that can be tolerated should be judged against firepower, supply, and robot repair capacity so repeated manual repair does not delay automation.
- This section and the registry replace the old rule that assessment agents counted against the four slots and no sub-agent could spawn another. Ordinary delegation, the single game writer, and pause-while-planning rules remain in force.

## Blueprint first — search high-Favorites blueprints for each intent

- When forming a new construction, expansion, or retrofit intent, **first search for high-Favorites blueprints that can be used as references before designing a layout or starting construction.** Turn the intent into concrete product, building, recipe, and phase keywords such as early smelting, circuit production, automated coal supply, green science, or defense supply.
- Preferred search entry point: <https://factorioprints.com/search>. Evaluate candidates with `Favorites` ordering first; version, building, recipe, and mod filters can narrow the results. If strict filtering returns nothing, loosen the filters and inspect the actual blueprint content.
- The verified public query endpoint is `https://factorioprints.xyz/api/blueprintSummaries/search/page/1`, with parameters such as `text`, `entity`, `recipe`, `tag`, `mod`, `pageSize`, and `orderBy=Favorites`. Recheck the public query method if the website changes.
- Extract and decode candidate blueprint strings, then check the current save's game version, mods, technology, materials, power, throughput, footprint, and input/output interfaces. High Favorites is a prioritization signal; compatibility comes from the actual blueprint and runtime data. Exclude designs that depend on free-item sources, infinite energy, or uninstalled mods.
- Prefer validated, repeatable production modules and connect them to the existing factory's resource, power, and defense systems. Record the source link, Favorites count at query time, adopted sub-blueprint, and required adaptations. Reuse a previously searched and validated result instead of searching again for every entity placement.
- If no suitable blueprint exists, briefly record the search terms and why the candidates were unsuitable, then design the layout independently. Construction must consume real materials and be validated by sustained automated operation.

## How to play through MCP

Use the Factorio MCP server as the primary interface to the game.

- **Absolute GUI prohibition: never use a graphical user interface to inspect, control, launch, restart, configure, or otherwise interact with Factorio under any circumstances.** This includes the visible Factorio window, desktop or browser GUI automation, screenshots, mouse or keyboard input, window controls, and asking the user to switch to a GUI workflow. Use the Factorio MCP server for every game read and write. If MCP cannot perform a required action, keep the game paused and report the limitation; never fall back to GUI or treat a visible GUI as permission. This rule remains in force even when the user explicitly mentions, requests, or provides access to a GUI restart or workflow.

- Start with read operations such as `get_server_status`, `get_player_info`, `get_factory_overview`, `get_inventory`, `get_research_status`, `get_entity_metrics`, `get_surface_info`, `get_production_stats`, and `get_recent_logs`.
- For movement, crafting, inventory transfers, or player construction, load [factorio-player-actions](.agents/skills/factorio-player-actions/SKILL.md) first. Its “Connect to the MCP bridge” section is the canonical procedure for initializing `/mcp`, retaining `Mcp-Session-Id`, and placing player-operation arguments under `params.arguments`.
- Use `get_chest_contents`, item statistics, and production statistics to inspect local bottlenecks before changing the factory.
- Use `execute_command` for game-console operations only when an appropriate purpose-built MCP tool is unavailable. Lua console queries can inspect precise runtime state; keep them small and return structured JSON through `rcon.print`.
- Use the normal game mechanics and the connected player's force. Do not create free items, research, buildings, or resources through commands unless the user explicitly requests a debug or cheat action.
- Before a significant construction or configuration change, call `save_game`. After each small group of actions, re-read the relevant state and verify the result in the game.
- Prefer incremental, reversible actions. Keep the player informed of the current objective, the resources consumed, and the observed result.
- Check command history and recent logs when an action appears to have failed or when a console command may have changed the world unexpectedly.
- Inspect installed mods and runtime capabilities before relying on an external mod such as `ai-player-v3`; its source code is not automatically installed in the active save.

The Factorio Wiki at <https://wiki.factorio.com> is an approved reference when a recipe, technology prerequisite, machine behavior, production ratio, or game mechanic is unclear. Use the wiki together with the current game's runtime data, with runtime data taking precedence when mods or version differences matter.

## Industrialization roadmap

Treat each stage as complete only when it has a measurable, repeatable result.

1. Establish nearby coal, iron, copper, and stone supply and a safe working area.
2. Build automated coal mining, fuel handling, boilers, steam engines, and water supply so power production runs without hand-feeding every cycle.
3. Establish iron and copper smelting, then automate gears, belts, inserters, assembling machines, and the first science packs.
4. Expand power and material throughput, add dependable research, and remove manual bottlenecks.
5. Build the oil, chemical, advanced science, logistics, defense, and module infrastructure needed for late-game production.
6. Construct and supply the rocket silo, launch the rocket, and verify the launch in the game logs and runtime state.

When choosing the next action, prioritize the smallest bottleneck that unlocks the next stable production loop. A factory is considered industrialized when its key inputs, power, intermediates, science, and defenses keep running with little or no manual intervention.

## Recording reusable skills

The user-requested official-Wiki automation material has been split by use case. The entry point is the [automation skill catalog](.agents/skills/factorio-circuit-signals/references/catalog.md). Load only the skill relevant to the current intent; distinguish reference organization, offline model validation, and live-save validation, and still perform runtime checks and sustained-output acceptance.

For read-only defense checks (turret ammunition and health, wall damage, and enemies near the player), use [factorio-defense-readonly-audit](.agents/skills/factorio-defense-readonly-audit/SKILL.md) to avoid repeating inventory-stack counting errors or treating the full-map enemy count as a nearby threat.

For bounded research-throughput measurement, use [factorio-research-window-guard](.agents/skills/factorio-research-window-guard/SKILL.md): perform the API preflight first, then install the auto-pausing research guard; calculate net research rate from two independent complete windows, and never treat a single-frame inventory or an interrupted window as acceptance evidence.

Be diligent about recording good discoveries. If a gameplay or MCP workflow takes multiple attempts to discover, or if it is likely to be reused, create a focused skill under `.agents/skills/<skill-name>/` with a `SKILL.md` file. Do not create a skill for an unverified guess or a one-line trivial action.

Each recorded skill should state:

- the situation and the goal it solves;
- the exact MCP tool sequence or Lua/API pattern that worked;
- prerequisites and version or mod assumptions;
- failure symptoms and the correction, when the discovery involved failed attempts;
- a short verification procedure and a clear success condition.

Keep skills concise and specific. Put substantial supporting material in a directly linked `references/` file, and add a script only when deterministic reuse justifies it. Remove placeholder files and avoid generic README or changelog files inside a skill. Update an existing skill when a later game session disproves or improves its instructions.

For this project, likely reusable skills include resource-to-power layouts, MCP inspection patterns, production-ratio checks, and recovery procedures for failed construction or research actions. Record a skill after the method has been verified in the live game, not merely planned.

## Working principles

- Inspect first, then plan, then mutate, then verify.
- Preserve normal gameplay and the user's existing factory.
- Prefer stable throughput and clear dependencies over rapid but fragile expansion.
- Keep notes tied to observed game state, tool output, and successful verification.
- When uncertain about a Factorio rule, consult the wiki and confirm the result in the current save.

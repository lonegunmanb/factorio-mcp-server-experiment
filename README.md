# A Record of a Factorio MCP Agent Experiment

## It Started Because It Seemed Fun

I used to be a Factorio player, although I had not played for many years. At that time, the game did not even have nuclear power; I mostly remember playing until it was daylight again. I happened to discover the [Factorio MCP Server](https://mods.factorio.com/mod/factorio-mcp-server) and became curious: what would happen if an AI played through Factorio using MCP?

At first, I started this project simply because it seemed fun. I wanted an agent to operate Factorio through MCP and see whether it could build a factory step by step, starting with resource gathering, power generation, and production.

The initial test goal was simple: electrify the factory, build a power plant, and gradually replace burner inserters with electric inserters. I soon found that the interesting part was not getting an agent to complete an occasional construction task. The real challenge was making it consistently choose the right actions: where resources should come from, how machines should connect, whether power was stable, whether a production line was actually running, and whether a small defensive gap could bring the factory down.

## From Building Machines to Building a Method

Once I was confident that the AI could reliably understand the game world, operate the player character, build objects, and research technologies, I decided to see whether it could actually finish the game. I was playing the base game rather than Space Age, so the goal was to build and launch a rocket.

The first problem was that the AI behaved like a beginner and often completed tasks manually. When it needed stone, for example, it would manually mine stone with the player character and speed up the game. I stopped it and added the first principle that ran through the entire experiment: **automation is the solution**. The agent was forbidden from manually producing or mining items unless it had good reason to believe that no automated path was currently available.

After discussing the experiment with a friend who is a serious Factorio player, I added a blueprint research process. A Factorio blueprint is similar to a pre-designed plan, a Terraform module, or a code function: instead of rediscovering an efficient layout, the player can apply it when the required items are available. The project rules now require searching for highly favorited blueprints when a new construction or expansion intention is formed, then checking the game version, mods, technology prerequisites, materials, power, footprint, interfaces, and sustained throughput. Blueprints became references for comparing layouts and interfaces rather than answers to paste without inspection.

To improve the agent's understanding of the game, I also split Factorio Wiki material about electricity, fluids, railways, logistics, circuit combinators, modules, and power generation into focused skills. Each skill records its use case, exact MCP/API operations, failure symptoms, and acceptance criteria. Only methods verified in the actual game are kept as reusable skills.

## The Biters Turned the Game into Systems Engineering

Biters changed the focus of the experiment completely. Unlike a coding environment, a Factorio world changes on its own. Even with multiple agents, a code agent can often treat a worktree as static until it writes a change; Factorio advances in ticks, pollution provokes biter attacks, and the player has to defend the factory while continuing to build it. Turrets could run out of ammunition, outer defenses could be damaged, and infrastructure could be destroyed. Seeing that turrets still existed was not enough to establish that the defense was safe. The agent had to inspect ammunition, health, wall damage, nearby enemies, and infrastructure that had been destroyed and therefore no longer appeared in entity listings.

After watching biters dismantle infrastructure in front of the player while the agent was still considering how to expand production, I paused the game and added two important rules to `AGENTS.md`: pause while thinking and planning, and prioritize biter threats when an attack causes internal damage. This made clear why the continued existence of the factory and the safety of the player have to take precedence over ordinary expansion work.

However, even isolated approaches by biters, when the defenses successfully held without damage, could consume so much agent attention that research and production were no longer evaluated or advanced.

This led to the read-only defense audit skill, asynchronous safety assessment, and a boundary for accepting losses while continuing to observe the situation. Controllable outer-wall damage can be recorded and repaired later. Facility loss does not automatically require a rollback. Defense takes precedence when the player's life, continuing damage, fire spread, or a critical chain that could cause cascading failures is at risk. The experiment stopped optimizing for a record that looked lossless and instead focused on continuing through manageable losses while intervening before risk expanded.

## MCP Connection: Starting with the Tool Interface

The MCP bridge connection itself became part of the engineering problem. The reliable sequence was to read the local bridge configuration, send `initialize`, save the `Mcp-Session-Id`, send `notifications/initialized`, and then confirm the available tools and their parameter structures. A successful initialization did not make a session permanent: expired sessions, incorrectly nested parameters, and API differences between versions all had to be identified explicitly.

Connecting MCP only gave the agent an entry point into the game; it did not provide a good workflow automatically. The agent was quickly overwhelmed by small details and kept switching among inspection, planning, movement, construction, and verification. As a result, the game often remained paused for long periods. A usable tool interface is not the same thing as a well-designed work process.

## Introducing Multiple Agents

I found that the main agent was being overwhelmed by small details, which caused the game to remain paused for long periods. I therefore added a rule that concrete planning tasks should be delegated to child agents in parallel, while those child agents were not allowed to create further agents.

Many of the improvements above had originally been proposed by me, and the AI was not independently reflecting on or summarizing its own behavior. After confirming that MCP could read recent game logs, I created a resident assessment coordinator, a log-summary agent, and four domain assessors covering production, defense design, logistics routes, and the technology tree. These agents are read-only; the main agent remains the sole writer to the game. The coordinator combines their conclusions in a Senate advice document and limits its size so that advice cannot grow without bound. The main agent periodically reviews that document and decides whether the base layout or research route should change.

This is not self-awareness in the human sense. It is a continuously running self-checking structure: read recent actions and results, distinguish facts from inferences and recommendations, find recurring bottlenecks, propose improvements, and let the main agent critically decide whether to adopt them. It turns “the user reminds the agent to improve” into “the agent produces candidate improvements for review by the user or the main agent.”

This arrangement showed me that an agent's capability is not just whether it can call tools. It also includes permission boundaries, concurrent collaboration, evidence freshness, failure recovery, and critical review of conclusions produced by other agents.

## The Research Window Guard

One of the most valuable practices from the experiment was the research window guard. It turned “what is the research rate?” into a bounded, reproducible measurement with automatic cleanup.

Research takes time in the game, so the agent would often speed up the game while waiting for it. That could become dangerous if a large biter attack happened during the wait. The agent developed a script called the research guard. Before waiting for research, the main agent starts the guard asynchronously. The guard records research progress, recipe completions, player health, defensive ammunition, and facility health. Every 60 ticks it checks for nearby enemies, player health, turret ammunition, critical fire areas, and internal entity losses. If it detects approaching enemies, empty turrets, internal facility damage, an unexpected research change, or another anomaly, it pauses the game and records a structured reason for termination. At 3,600 ticks it also pauses automatically and restores the previous `on_tick` handler.

The most important part of this practice is measurement discipline rather than the script itself. Research rate must use the actual tick difference and research-progress change. An interrupted window does not count as a successful target window. A single-frame inventory cannot prove sustained throughput, and recipe completion counts cannot be treated as product quantities or remaining capacity.

This allowed the agent to accelerate research with a bounded safety window: if an emergency occurred, the guard paused the game and gave the agent an opportunity to respond.

## Intermediate Results

The experiment completed or verified several intermediate results:

- Established a Factorio operating workflow centered on MCP, with GUI operation explicitly forbidden.
- Established a rhythm of pausing for planning, resuming for prepared execution, and pausing again after each batch.
- Verified parts of the automated loops for basic production, power generation, transport, and resource supply.
- Rebuilt underground pipelines in the real game and verified connectivity through bounded runtime observation.
- Built and verified key parts of the low-density structure, processing unit, flying robot, and utility science chains.
- Repeatedly verified bounded windows for utility science and its upstream production, establishing a repeatable baseline of about `6 research units/min`.
- Completed a live ammunition test of a belt-fed supply bridge and its output, which did not constitute wireless robot resupply.
- Recorded the read-only defense audit, player MCP actions, and research window guard as reusable skills.

## Unfinished Goals

The ultimate goal was still to launch a rocket, but the experiment ended before launch. The original medium-term goals were also incomplete:

- Research did not reach at least `24` net research units per game minute in each of two independent consecutive windows. The repeated verified rate was about `6/min`.
- Building a new industrial base around a resource-bus layout remained at the capacity, geometry, interface, and material pre-check stage. An unverified large layout was not built directly.
- `logistic-system` was not completed, and wireless robot ammunition supply and construction-robot repair were not verified in live operation.
- Expeditions against the eastern and southern nests were not carried out, consistent with the rule forbidding solo expeditions.

## Ending the Experiment

After spending approximately 200 RMB, I chose to end the experiment. Ending before launching a rocket does not make the experiment a failure. The game had developed from a fun idea about letting an agent play Factorio into a practical study of how an agent observes, plans, executes, collaborates, verifies results, and acknowledges uncertainty.

## Lessons Learned

The most valuable part of the experiment was using an agent to handle a complex, multi-objective process in a real-time environment. That produced lessons that would not have appeared from simply asking an agent to write code. After ending the game, I came away with several ideas.

1. Even for real-time environments, an agent may work better with a time-sliced execution model. The biggest lesson was that an entire afternoon could pass with little progress while the game stayed paused because of frequent biter incursions and a flamethrower turret that caused fires, destroying pipes and belts. A better OODA model would divide game time into bounded tick windows. At the start of each window, assess pending work, choose the highest-priority task, estimate its cost, and focus on executing it during that window. Otherwise the agent can repeatedly switch among tasks, spending all its time on context changes instead of making progress.
2. Time slices still need interrupts. The game remains real-time, so a severe threat during a work window, such as biters breaking into the core area, must interrupt the current task and take priority.
3. Once time slices, interrupts, and priorities are considered together, the analogy to operating-system process scheduling becomes clear. Agents handling real-time environments may need more than a harness: they may need an operating system designed for agents, with process scheduling as a core capability.

## Repository Contents

- `.agents/skills/`: reusable Factorio MCP skills collected during the experiment.
- `AGENTS.md`: working principles and permission boundaries for the main agent.
- `PERIODIC_AGENTS.md`: the asynchronous assessment coordinator and Senate process.
- `blueprints/`: selected reference blueprints; large save-specific search results are excluded by default.
- `.cache/` and `assessments/`: runtime caches and assessment output, excluded from the repository by default.

This repository preserves methods, skills, and lessons rather than a save backup that can be reproduced unconditionally. Before using any skill or blueprint in the future, re-check the Factorio version, mods, technologies, resources, map, and actual runtime state.

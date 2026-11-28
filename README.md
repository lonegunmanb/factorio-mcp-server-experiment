# A Record of a Factorio MCP Agent Experiment

## It Started Because It Seemed Fun

I used to be a Factorio player, although I had not played for many years. At that time, the game did not even have nuclear power; I mostly remember playing until it became daylight again. Later, I happened to discover the [Factorio MCP Server](https://mods.factorio.com/mod/factorio-mcp-server), and became curious: what would happen if an AI played through the entire game using MCP?

At first, I started this project simply because it seemed fun: let an agent operate Factorio through MCP and see whether it could build a factory step by step, starting with resource gathering, power generation, and production.

The initial test goal was simple: electrify the factory, build a power plant, and gradually replace burner inserters with electric inserters. I soon found that the interesting part was not getting an agent to complete an occasional construction task. The real challenge was making it consistently choose the right actions: where resources should come from, how machines should connect, whether power was stable, whether a production line was actually running, and whether a small defensive gap could bring the factory down.

## From Building Machines to Building a Method

Once I was confident that the AI could reliably understand the game world, operate the player character, build objects, and research technologies, I decided to see whether it could actually finish the game. I was playing the base game rather than Space Age, so the goal was to build and launch a rocket.

The first problem I found was that the AI, like a beginner, often wanted to complete tasks manually. If it lacked stone, for example, it would manually mine stone with the player character while speeding up the game. I recognized this as the first habit that needed correcting, stopped it, and added the first principle that ran through the entire experiment to `AGENTS.md`: **automation is the solution**. I prohibited it from using the player character to produce or mine items unless it was certain that this was the only available path.

Later, I discussed this interesting experiment with a friend who is a serious Factorio player. At his suggestion, I added a blueprint research process. A Factorio blueprint is like someone else's pre-designed plan, a Terraform module, or a code function. Instead of spending time researching efficient layouts or remembering designs discovered by other players, you can apply a blueprint when the player has enough items and let the game build it. I found a website containing many excellent blueprints. `AGENTS.md` now requires searching for highly favorited blueprints when a new construction or expansion intention is formed, then checking the game version, mods, technology prerequisites, materials, power, footprint, inputs, outputs, and sustained throughput. Blueprints are no longer just answers to paste directly; they are references for comparing layouts and interfaces.

To improve the agent's understanding of Factorio's rules, I also split Factorio Wiki material about electricity, fluids, railways, logistics, circuit combinators, modules, and power generation into multiple skills. Each skill has to record its use case, exact MCP/API operations, failure symptoms, and acceptance criteria. Only methods verified in the actual game are allowed to remain.

## The Biters Turned the Game into Engineering Practice

The problems caused by biters changed the focus of the experiment completely. Unlike coding, a development environment normally does not generate unpredictable changes on its own. Even with multiple agents, if worktrees or branches are used, an agent can approximately treat the world as static before a merge, with the agent as the only source of changes. A game is different. Factorio is real-time, with ticks as its basic time unit. Pollution from production provokes biter attacks, which destroy facilities, and the player has no choice but to build defenses and kill the attackers while continuing to operate the factory. Turrets could run out of ammunition, outer defenses could be damaged, and infrastructure could be destroyed. Seeing that turrets still existed was not enough to establish that the defense was safe; ammunition, health, wall damage, nearby enemies, and facilities that had been destroyed and therefore no longer appeared in entity listings all had to be checked.

After seeing biters dismantle the factory in front of the player while the agent was still thinking about how to expand production, I paused the game and ordered two important rules to be added to `agent.md`: pause while thinking and planning, and prioritize biter threats when under attack. It was interesting to recognize why governments reasonably treat the continued existence of the state and national security as the highest-priority concerns.

However, I found that even isolated approaches by biters, even when the defenses held successfully without any damage, caused the agent to spend so much time evaluating these incidents that research and production could no longer be evaluated or advanced.

This also led to the read-only defense audit skill, asynchronous safety assessment, and a boundary for accepting losses while continuing to observe the situation. Controllable outer-defense damage can be recorded and repaired later; facility loss does not automatically require a rollback. Defense should take precedence only when the player's life, continuing damage, fire spread, or a critical chain that could cause cascading failures is at risk. The experiment stopped optimizing for a record that looked lossless and instead learned how to continue through manageable losses while intervening before risk expanded.

## Introducing Multiple Agents

I found that the agent was overwhelmed by chores, causing the game to remain paused for long periods. I therefore added a rule that concrete planning work should be delegated to child agents in parallel, while child agents were not allowed to create further child agents.

I realized that many of the improvement suggestions above had been proposed by me, while the AI was not independently reflecting on or summarizing its own behavior. After confirming that MCP could read game logs, I created a resident assessment coordinator, a log-summary agent, and four domain assessors covering production, defense design, logistics routes, and the technology tree. These agents are read-only; the main agent remains responsible for all game writes. The coordinator combines their conclusions in a Senate advice document and limits the document size so that advice does not grow indefinitely. The main agent periodically checks the document and evaluates whether the base layout or research route should be adjusted.

This is not self-awareness in the human sense. It is a continuously running self-checking structure: read recent actions and results, distinguish facts, inferences, and recommendations, find recurring bottlenecks, propose possible improvements, and let the main agent critically decide whether to adopt them. It turns “the user reminds the agent to improve” into “the agent first produces candidate improvements for review by the user or the main agent.”

This arrangement showed me that an agent's capability is not just whether it can call tools. It also includes permission boundaries, concurrent collaboration, evidence freshness, failure recovery, and critical review of conclusions produced by other agents.

## The Research Window Guard: A Valuable Practice

One of the most valuable practices from the experiment was that the AI independently developed the research window guard. It turned “what is the research rate?” into a bounded, reproducible measurement task that could finish automatically.

Research takes substantial time in the game. While waiting for research, the agent would often speed up the game to save time, but a large biter attack during that wait could be dangerous. The agent developed a script called the research guard. Before waiting for research, the main agent starts the guard asynchronously. The guard records research progress, recipe completion counts, player health, defensive ammunition, and facility health. Every 60 ticks it checks for nearby enemies, player health, turret ammunition, critical fire areas, and internal entity losses. If it detects approaching enemies, empty turrets, internal facility damage, a research change, or an anomaly, it automatically pauses the game and saves a structured reason for termination. At 3,600 ticks it also pauses automatically and restores the original `on_tick` handler.

This allows the agent to accelerate research safely: if an emergency occurs, the guard pauses the game and gives the agent an opportunity to respond.

## Unfinished Goals

The ultimate goal was still to launch a rocket, but the experiment ended before launch. The original three medium-term goals were not all completed:

- Research did not reach at least `24` net research units per game minute in each of two independent consecutive windows. The repeated verified research rate was about `6/min`.
- Building a new industrial base around a resource-bus layout remained at the capacity, geometry, interface, and material pre-check stage. An unverified large layout was not built directly.
- `logistic-system` was not completed, and wireless robot ammunition supply and construction-robot repair were not verified in live operation.
- Expeditions against the eastern and southern nests were not carried out, and the rule forbidding solo expeditions was not violated.

## Ending the Experiment

After spending approximately 200 RMB, I chose to end the Factorio experiment. Ending before launching a rocket does not make the experiment a failure. The game did not reach a rocket launch, but the experiment developed from a fun idea about letting an agent play Factorio into a practical study of how an agent observes, plans, executes, collaborates, verifies results, and acknowledges uncertainty.

## Lessons Learned

I believe the most valuable lesson was trying to use an agent to handle a complex, multi-objective process in a real-time environment. The resulting experience could not have been obtained simply by asking an agent to write code. After ending the game, I came away with several ideas:

1. Even for real-time environments, an agent may work better when the environment is converted into a turn-based set of rules. My biggest lesson was that an entire afternoon could pass with little progress while the game stayed paused because of frequent biter incursions and a flamethrower turret that caused fires, destroying pipes and belts. A better OODA model would divide game time into bounded tick windows. At the start of each window, assess pending work, choose the highest-priority task, estimate its cost, and then define a window focused on executing that task. Otherwise the agent can keep switching among tasks, spending all its time on context changes instead of making progress.
2. Even a turn-based model needs interrupts. The game remains real-time, so if a serious threat occurs during a work window, such as biters breaking into the core area, the agent must stop its current work and prioritize the threat.
3. Once turn-based execution, interrupts, and priorities are considered together, the analogy to operating-system process scheduling, time-slice allocation, and hardware interrupts becomes clear. I realized that agents handling real-time environments may need more than a harness: they may need an operating system designed for agents, with process scheduling as its core capability. That is something we can study another day.

## Repository Contents

- `.agents/skills/`: reusable Factorio MCP skills collected during the experiment.
- `AGENTS.md`: working principles and permission boundaries for the main agent.
- `PERIODIC_AGENTS.md`: the asynchronous assessment coordinator and Senate process.
- `blueprints/`: selected reference blueprints; large save-specific search results are excluded by default.
- `.cache/` and `assessments/`: runtime caches and assessment output, excluded from the repository by default.

This repository preserves methods, skills, and lessons rather than a save backup that can be reproduced unconditionally. Before using any skill or blueprint in the future, re-check the Factorio version, mods, technologies, resources, map, and actual runtime state.

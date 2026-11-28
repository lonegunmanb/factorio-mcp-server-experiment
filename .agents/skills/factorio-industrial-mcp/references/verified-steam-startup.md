# Verified steam and coal startup

Verified live on base 2.1.25 with factorio-mcp-server 1.0.3. Coordinates describe this save's layout, not a universal resource location. Inspect another map first.

## Layout

- Burner coal drill `(32,26)`, north (0), outputs at `(31.5,24.5)`.
- Clockwise coal belt loop: `(31.5,24.5)` east, `(32.5,24.5)` east, `(33.5,24.5)` east, `(34.5,24.5)` south, then south through `(34.5,27.5)`, turn west along y=27.5 to x=30.5, north to `(30.5,24.5)`, then east.
- Electric inserter `(33.5,25.5)`, east (4), picks right-hand belt at `(34.5,25.5)` and drops into the drill. In this runtime, direction 0 picks north and drops south; inspect actual pickup/drop positions.
- Boiler `(31.5,22)`, north (0), steam engine `(31.5,18.5)`, north (0), directly connected.
- Boiler inserter `(31.5,23.5)`, south (8), picks coal from `(31.5,24.5)` and drops into boiler.
- Coal buffer inserter `(29.5,25.5)`, east (4), picks the loop at `(30.5,25.5)` and drops into chest `(28.5,25.5)`.
- Small poles `(33.5,23.5)`, `(34.5,18.5)`, `(29.5,23.5)` power all three inserters and connect the engine.
- Offshore pump `(-48.5,-13.5)`, west (12), takes water from the western lake and outputs east to `(-47.5,-13.5)`.
- Pipes run from x=-47.5 through x=29.5 on y=-13.5, then down x=29.5 from y=-12.5 through y=22.5, into boiler's west water connection.

Seed both the coal miner and boiler from real coal inventory before startup. Coal self-feeding occurs before buffer extraction, while boiler pickup is at the belt entry. Leave the real coal source and native game simulation running; no scripted production is needed.

## Verification

Use native entity queries through `/sc`:

```lua
local p=game.get_player(1)
local b=p.surface.find_entity('boiler',{31.5,22})
local g=p.surface.find_entity('steam-engine',{31.5,18.5})
rcon.print(helpers.table_to_json{
  boiler=b.get_fluid_contents(), generator=g.get_fluid_contents(),
  boiler_status=b.status,generator_status=g.status,
  burner_inserters=p.surface.count_entities_filtered{force=p.force,name='burner-inserter'}
})
```

Observed: boiler water=200, steam approximately 200; engine steam=200 and energy=14980 J; all three inserters had positive energy, coal buffer reached 69, burner inserter count=0. Verify sustained output under actual consumer load before expanding. A single burner coal miner's net output limits sustained power below the engine's full rating when it also supplies other burner machines; upgrade coal supply as demand grows.

## Failure corrected

The first pipe pass omitted the pump's immediate output tile and the vertical corner's first tile. All machines were placed but no water flowed. `surface.find_entity` at a missing location could return an adjacent matching pipe; existence alone was a false positive. Compare the returned entity's exact position, inspect `get_fluid_box_pipe_connections(1)` target positions, and confirm fluids with `get_fluid_contents()`. Adding actual pipes at `(-47.5,-13.5)` and `(29.5,-12.5)` produced steam and electricity immediately.

---
name: factorio-defense-readonly-audit
description: Audit Factorio turret ammunition, wall damage, player-nearby enemies, and pause state through MCP without changing the game. Use before or after bounded gameplay actions when defense status must be verified.
---

# Factorio defense read-only audit

Use this skill for a defensive status snapshot in Factorio 2.1.25 with
factorio-mcp-server 1.0.3. It is diagnostic only: it must not repair, insert
ammunition, build, destroy, change research, install an event handler, or
resume a paused game.

## Preconditions and sequence

1. Connect through the Factorio MCP bridge using the transport documented by
   [factorio-player-actions](../factorio-player-actions/SKILL.md). Do not use
   GUI automation or a direct RCON client.
2. Call `set_tick_paused({"paused":true})`, then call `get_server_status` and
   require `data.tickPaused == true`. If the user has paused the game, leave it
   paused after the audit.
3. Run one small `execute_command` call containing the read-only `/sc` below.
   Return data with `rcon.print(serpent.block(out))`; do not create persistent
   `on_tick` handlers for a snapshot.
4. Record the returned tick, player surface/health/position, every ammo turret's
   health and ammo, damaged walls, and enemies within the chosen player radius.
   Re-run the same snapshot after a bounded gameplay batch; do not treat a
   single snapshot as long-term combat proof.

## Verified 2.1.25 read-only query

Use `defines.inventory.turret_ammo` for gun-turret inventories. In this runtime
`inventory.get_contents()` returns stack tables, so sum `stack.count`; adding the
stack table itself raises `attempt to perform arithmetic on local 'x' (a table
value)` and the command is rejected.

```lua
local f=game.forces["player"]
local p=game.get_player(1)
local s=p.surface
local out={
  tick=game.tick,
  player={
    surface=s.name,x=p.position.x,y=p.position.y,
    health=p.character and p.character.health or nil
  },
  turrets={},
  walls={count=0,damaged={}},
  nearbyEnemies={count=0,byType={},entities={}}
}

for _,e in ipairs(s.find_entities_filtered{force=f,type="ammo-turret"}) do
  local inv=e.get_inventory(defines.inventory.turret_ammo)
  local ammo=0
  if inv then
    for _,stack in pairs(inv.get_contents()) do
      ammo=ammo+(stack.count or 0)
    end
  end
  out.turrets[#out.turrets+1]={
    name=e.name,x=e.position.x,y=e.position.y,
    health=e.health,max=e.max_health,ammo=ammo,active=e.active
  }
end

for _,e in ipairs(s.find_entities_filtered{force=f,type="wall"}) do
  out.walls.count=out.walls.count+1
  if e.health<e.max_health then
    out.walls.damaged[#out.walls.damaged+1]={
      x=e.position.x,y=e.position.y,health=e.health,max=e.max_health
    }
  end
end

local near=s.find_entities_filtered{
  force=game.forces.enemy,position=p.position,radius=40
}
out.nearbyEnemies.count=#near
for _,e in ipairs(near) do
  out.nearbyEnemies.byType[e.type]=(out.nearbyEnemies.byType[e.type] or 0)+1
  out.nearbyEnemies.entities[#out.nearbyEnemies.entities+1]={
    name=e.name,type=e.type,x=e.position.x,y=e.position.y,
    distance=((e.position.x-p.position.x)^2+(e.position.y-p.position.y)^2)^0.5
  }
end

rcon.print(serpent.block(out))
```

Pass the code as `sc <code>` to `execute_command`. The command is read-only;
the only state change is the command log entry itself.

## Interpretation and failure corrections

- A full-world enemy count is not a player-threat check. Use the position and
  radius query above, and separately inspect known defense regions when needed.
- `active=true` or a circuit condition does not prove a turret is supplied or
  safe. Use the actual ammo count, health, entity presence, and recent combat
  logs together.
- A missing wall is not reported as damaged. Compare the returned wall count
  and coordinates with the expected layout, and inspect recent BUILD/COMBAT/
  DEATH logs for destroyed entities.
- Never install a measurement guard that reads
  `LuaTechnology.research_progress`; that member is absent in 2.1.25 and
  previously crashed the save. Use MCP `get_research_status` or the verified
  `LuaForce.research_progress` member for research measurements.
- If any query fails, keep the game paused, report the exact error, and do not
  infer a safe defense state from a partial result.

## Success condition

The audit succeeds only when the server status confirms `tickPaused=true`, the
command returns structured data for the current tick, player surface/position
and character health (or an explicit `nil` when no character exists), turret
and wall counts are present, and nearby-enemy results are explicit (including
an empty list). The scan covers the player's current surface; compare against
the expected defense layout there, and run a separate query for other defended
surfaces when needed.
It proves a read-only snapshot, not automatic ammunition replenishment,
robot repair, or durability under sustained attack.

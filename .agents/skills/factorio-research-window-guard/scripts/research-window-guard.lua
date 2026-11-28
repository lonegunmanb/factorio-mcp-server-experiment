local event_id = defines.events.on_tick
local previous = script.get_event_handler(event_id)
local p = game.get_player(1)
assert(p and p.valid and p.character, "player 1 missing")
local s = p.surface
local old = storage.research_baseline_guard_v1
assert(not old or old.finished, "research baseline already active")

local watched = {}
local outer_types = {wall = true, gate = true, ["ammo-turret"] = true, ["fluid-turret"] = true, ["electric-turret"] = true}
local function remember(e)
  if e.valid and e.unit_number and e.health then
    watched[e.unit_number] = {entity = e, name = e.name, type = e.type, health = e.health, x = e.position.x, y = e.position.y}
  end
end
for _, e in pairs(s.find_entities_filtered{force = p.force}) do remember(e) end

local science = {
  ["automation-science-pack"] = true,
  ["logistic-science-pack"] = true,
  ["chemical-science-pack"] = true,
  ["utility-science-pack"] = true,
  ["processing-unit"] = true,
  ["flying-robot-frame"] = true,
  ["low-density-structure"] = true,
  ["military-science-pack"] = true,
  ["production-science-pack"] = true,
}
local function science_crafts()
  local counts = {}
  for _, name in pairs({"assembling-machine-1", "assembling-machine-2", "assembling-machine-3"}) do
    for _, e in pairs(s.find_entities_filtered{name = name, force = p.force}) do
      local recipe = e.get_recipe()
      if recipe and science[recipe.name] then
        counts[recipe.name] = (counts[recipe.name] or 0) + e.products_finished
      end
    end
  end
  return counts
end

local function turret_ammo()
  local result = {count = 0, min = nil, empty = {}, low_under_attack = {}}
  for _, e in pairs(s.find_entities_filtered{force = p.force, type = "ammo-turret"}) do
    local inv = e.get_inventory(defines.inventory.turret_ammo)
    local count = 0
    if inv then
      for _, stack in pairs(inv.get_contents()) do count = count + (stack.count or 0) end
    end
    result.count = result.count + 1
    result.min = not result.min and count or math.min(result.min, count)
    if count == 0 then
      result.empty[#result.empty + 1] = {x = e.position.x, y = e.position.y}
    elseif count < 5 and s.count_entities_filtered{
      force = "enemy", type = "unit", position = e.position, radius = 35
    } > 0 then
      result.low_under_attack[#result.low_under_attack + 1] = {
        x = e.position.x, y = e.position.y, ammo = count
      }
    end
  end
  return result
end

local tech = p.force.current_research
assert(tech, "no active research")
local run = {
  installed = true,
  finished = false,
  started_tick = game.tick,
  deadline_tick = game.tick + 3600,
  tech = tech.name,
  unit_count = tech.research_unit_count,
  start_progress = tech.researched and 1 or p.force.research_progress,
  start_crafts = science_crafts(),
  start_turrets = turret_ammo(),
  samples = 0,
  losses = {},
}
storage.research_baseline_guard_v1 = run

local function finish(reason, detail)
  if run.finished then return end
  game.tick_paused = true
  run.finished = true
  run.outcome = reason
  run.detail = detail
  run.finished_tick = game.tick
  local ok, err = pcall(function()
    run.end_progress = tech.researched and 1 or p.force.research_progress
    run.end_crafts = science_crafts()
    run.end_turrets = turret_ammo()
    run.player_hp = p.character and p.character.health or nil
    run.player_position = {x = p.position.x, y = p.position.y}
    run.fire = s.count_entities_filtered{area = {{-16, 89}, {-3, 101}}, type = "fire"}
    run.streams = s.count_entities_filtered{area = {{-16, 89}, {-3, 101}}, type = "stream"}
  end)
  if not ok then run.readback_error = tostring(err) end
  if previous then pcall(script.on_event, event_id, previous) else pcall(script.on_event, event_id, nil) end
end

local function tick(ev)
  if previous then pcall(previous, ev) end
  if run.finished or ev.tick % 60 ~= 0 then return end
  if not (p and p.valid and p.character) then return finish("player_missing") end
  if p.character.health <= 150 then return finish("player_health") end
  if s.count_entities_filtered{force = "enemy", type = "unit", position = p.position, radius = 40} > 0 then
    return finish("enemy_near_player")
  end
  local flame_a = s.find_entity("flamethrower-turret", {0, 73.5})
  local flame_b = s.find_entity("flamethrower-turret", {15, 73.5})
  if not flame_a or not flame_b then return finish("flame_turret_missing") end
  local cb_a, cb_b = flame_a.get_control_behavior(), flame_b.get_control_behavior()
  if not (cb_a and cb_a.disabled and cb_b and cb_b.disabled) then return finish("flame_turret_enabled") end
  if s.count_entities_filtered{area = {{-16, 89}, {-3, 101}}, type = "stream"} > 0 then return finish("live_flame_stream") end

  local ammo = turret_ammo()
  run.min_turret_ammo = not run.min_turret_ammo and ammo.min or math.min(run.min_turret_ammo, ammo.min or math.huge)
  if #ammo.empty > 0 then return finish("turret_empty", ammo.empty) end
  if #ammo.low_under_attack > 0 then return finish("turret_low_ammo_under_attack", ammo.low_under_attack) end

  for id, item in pairs(watched) do
    local e = item.entity
    if not (e and e.valid) then
      if not outer_types[item.type] and item.type ~= "construction-robot" and item.type ~= "logistic-robot" then
        return finish("internal_entity_missing", {name = item.name, x = item.x, y = item.y, unit = id})
      end
      run.losses[#run.losses + 1] = {name = item.name, x = item.x, y = item.y, tick = ev.tick}
      watched[id] = nil
    else
      if not outer_types[item.type] and item.type ~= "construction-robot" and item.type ~= "logistic-robot" and e.health < item.health - 0.01 then
        return finish("internal_entity_damaged", {name = item.name, x = item.x, y = item.y, from = item.health, to = e.health})
      end
      item.health = e.health
    end
  end
  run.samples = run.samples + 1
  if tech.researched or not (p.force.current_research and p.force.current_research.name == run.tech) then
    return finish("research_changed")
  end
  if ev.tick >= run.deadline_tick then finish("deadline") end
end

script.on_event(event_id, function(ev)
  local ok, err = pcall(tick, ev)
  if not ok then finish("guard_error", tostring(err)) end
end)

rcon.print(helpers.table_to_json{
  installed = true,
  finished = false,
  tick = game.tick,
  deadline_tick = run.deadline_tick,
  tech = run.tech,
  start_progress = run.start_progress,
  tracked = #watched,
})

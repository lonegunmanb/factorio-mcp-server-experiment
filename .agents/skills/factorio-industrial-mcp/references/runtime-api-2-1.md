# Read the installed runtime API before guessing

Verified against the running base 2.1.25 and its official bundled `runtime-api.json` (API version 6).

Locate the actual executable with PowerShell `Get-Process -Name factorio | Select-Object -First 1 -ExpandProperty Path`. Its installation root contains `doc-html/runtime-api.json`. Compare `application_version` with `script.active_mods.base`; an older web reference may describe removed members.

Read one exact symbol:

```powershell
python .agents/skills/factorio-industrial-mcp/scripts/query_runtime_api.py --api '<installation>/doc-html/runtime-api.json' LuaEntity.get_fluid_filter
```

A class name without a member lists its methods and attributes. Read the exact member before using it in a mutating batch.

Live-confirmed differences:

- `LuaPlayer.selected_gun_index` does not exist. Use `p.character.selected_gun_index`, then inspect the matching gun and ammunition slots.
- `LuaForce.research_queue_enabled` does not exist. `force.add_research(name)` appended the requested technologies; verify `force.research_queue`.
- Active crafting-fluid storages can merge or omit prototype fluidboxes. Basic oil processing exposed two storages, with crude input at index 1 and petroleum output at index 2; iterating the five prototype boxes failed. Use current storage metadata and `get_fluid_filter(index)` / `get_fluid_box_pipe_connections(index)`.
- Statistics use `get_flow_count{name=..., category="input", precision_index=defines.flow_precision_index.one_minute, count=false}`. The former `input=true` field fails. Categories are input, output and storage. Item/fluid/entity rates are normalized per minute; electric statistics are per tick. The corrected item query was verified on actual iron, copper, steel, engines and science production.
- Ordinary pipe-to-ground reported `max_underground_distance=10`. Ten-tile-separated pairs and adjacent facing normal ports supplied real crude oil to the base refinery.
- `LuaEntityPrototype.crafting_speed` is not present in2.1.25. Use `prototype.get_crafting_speed(quality)` or the live entity's `crafting_speed` (which includes module/beacon bonuses). Both correctly read0.75 for the ordinary blue AM2; inspect the matching API member before using an older property name.

Use reads for diagnosis and real inventory/player actions for construction. Fluid setters are not a way to verify production.


Assembler inventory names verified in base2.1.25: use get_inventory(defines.inventory.crafter_input) and get_output_inventory(). The old defines.inventory.assembling_machine_input is nil, and LuaEntity.get_input_inventory does not exist here. Labs use get_inventory(defines.inventory.lab_input), which is index2 in this runtime; index1 returned nil. Read installed definitions or an already verified query rather than guessing API names.

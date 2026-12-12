function corewars:admin/stop
scoreboard players set #blue cw_core 100
scoreboard players set #red cw_core 100
scoreboard players set #event cw_event 0
scoreboard players set #eventtime cw_evtime 0
scoreboard players set #clock cw_clock 0
tellraw @a {"text":"Match state reset. Persistent player currencies and records were preserved.","color":"aqua"}

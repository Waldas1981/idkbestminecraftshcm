scoreboard players set @s cw_init 1
scoreboard players set @s cw_coins 0
scoreboard players set @s cw_crystals 0
scoreboard players set @s cw_shards 0
scoreboard players set @s cw_wins 0
scoreboard players set @s cw_losses 0
scoreboard players set @s cw_kills 0
scoreboard players set @s cw_deaths 0
scoreboard players set @s cw_cd 0
scoreboard players set @s cw_hitcd 0
scoreboard players enable @s cw_attack
scoreboard players enable @s cw_shop
scoreboard players enable @s cw_class
scoreboard players enable @s cw_ability
scoreboard players enable @s cw_stats
tellraw @s {"text":"Core Wars profile initialized. Use /function corewars:menu to open controls.","color":"aqua"}

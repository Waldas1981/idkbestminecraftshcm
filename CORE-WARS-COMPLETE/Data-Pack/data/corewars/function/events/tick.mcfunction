scoreboard players remove #eventtime cw_evtime 1
execute if score #event cw_event matches 1 run scoreboard players add @a[team=cw_blue] cw_coins 2
execute if score #event cw_event matches 1 run scoreboard players add @a[team=cw_red] cw_coins 2
execute if score #event cw_event matches 2 run effect give @a minecraft:darkness 2 0 true
execute if score #event cw_event matches 3 run effect give @a minecraft:speed 2 1 true
execute if score #event cw_event matches 4 if score #blue cw_core matches ..99 run scoreboard players add #blue cw_core 1
execute if score #event cw_event matches 4 if score #red cw_core matches ..99 run scoreboard players add #red cw_core 1
execute if score #event cw_event matches 5 run effect give @a minecraft:jump_boost 2 1 true
execute if score #eventtime cw_evtime matches 0 run function corewars:events/end

scoreboard players random #event cw_event 1 5
scoreboard players set #eventtime cw_evtime 30
execute if score #event cw_event matches 1 run function corewars:events/double_coins
execute if score #event cw_event matches 2 run function corewars:events/darkness
execute if score #event cw_event matches 3 run function corewars:events/speed_rush
execute if score #event cw_event matches 4 run function corewars:events/core_regen
execute if score #event cw_event matches 5 run function corewars:events/low_gravity

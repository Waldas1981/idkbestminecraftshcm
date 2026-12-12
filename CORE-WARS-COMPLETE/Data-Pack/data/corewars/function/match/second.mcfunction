scoreboard players set #clock cw_clock 0
execute if score #state cw_state matches 1 run scoreboard players remove #time cw_time 1
execute if score #state cw_state matches 1 if score #time cw_time matches ..0 run function corewars:match/battle_start
execute if score #state cw_state matches 2 run scoreboard players remove #time cw_time 1
execute if score #state cw_state matches 2 if score #time cw_time matches ..0 run function corewars:match/sudden_death
execute if score #state cw_state matches 2 run scoreboard players add @a[team=cw_blue] cw_coins 1
execute if score #state cw_state matches 2 run scoreboard players add @a[team=cw_red] cw_coins 1
execute if score #state cw_state matches 2 if score #time cw_time matches 180 run function corewars:events/roll
execute if score #state cw_state matches 2 if score #time cw_time matches 120 run function corewars:events/roll
execute if score #state cw_state matches 2 if score #time cw_time matches 60 run function corewars:events/roll
execute if score #state cw_state matches 2 if score #eventtime cw_evtime matches 1.. run function corewars:events/tick
execute if score #state cw_state matches 2 run title @a actionbar [{"text":"BLUE CORE ","color":"aqua"},{"score":{"name":"#blue","objective":"cw_core"},"color":"white"},{"text":"  |  RED CORE ","color":"red"},{"score":{"name":"#red","objective":"cw_core"},"color":"white"},{"text":"  |  ","color":"gray"},{"score":{"name":"#time","objective":"cw_time"},"color":"yellow"},{"text":"s","color":"yellow"}]

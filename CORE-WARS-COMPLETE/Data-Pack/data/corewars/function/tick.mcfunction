# New player setup runs once; cooldowns tick only while nonzero.
execute as @a unless score @s cw_init matches 1 run function corewars:player_init
execute as @a[scores={cw_cd=1..}] run scoreboard players remove @s cw_cd 1
execute as @a[scores={cw_hitcd=1..}] run scoreboard players remove @s cw_hitcd 1
execute as @a[scores={cw_attack=1..}] at @s run function corewars:match/attack
execute as @a[scores={cw_shop=1..}] at @s run function corewars:shop/buy
execute as @a[scores={cw_class=1..}] at @s run function corewars:classes/select
execute as @a[scores={cw_ability=1..}] at @s run function corewars:ability/use
execute as @a[scores={cw_stats=1..}] at @s run function corewars:stats
scoreboard players add #clock cw_clock 1
execute if score #clock cw_clock matches 20.. run function corewars:match/second
execute if score #clock cw_clock matches 20.. run scoreboard players set #clock cw_clock 0
execute if score #state cw_state matches 1 run title @a actionbar {"text":"PREPARATION PHASE","color":"yellow"}
execute if score #state cw_state matches 2 run title @a actionbar {"text":"CORE WARS | Battle live","color":"red"}
execute if score #state cw_state matches 2 run function corewars:match/check_cores

execute unless score #state cw_state matches 2 run tellraw @s {"text":"Enemy cores are protected during preparation.","color":"yellow"}
execute if score #state cw_state matches 2 if score @s cw_hitcd matches 0 if entity @s[team=cw_red] positioned 8 81 8 if entity @s[distance=..5] run function corewars:match/hit_blue
execute if score #state cw_state matches 2 if score @s cw_hitcd matches 0 if entity @s[team=cw_blue] positioned 56 81 56 if entity @s[distance=..5] run function corewars:match/hit_red
execute if score #state cw_state matches 2 if entity @s[team=cw_red] positioned 8 81 8 unless entity @s[distance=..5] run tellraw @s {"text":"Get within 5 blocks of the enemy core to attack it.","color":"gray"}
execute if score #state cw_state matches 2 if entity @s[team=cw_blue] positioned 56 81 56 unless entity @s[distance=..5] run tellraw @s {"text":"Get within 5 blocks of the enemy core to attack it.","color":"gray"}
scoreboard players set @s cw_attack 0
scoreboard players enable @s cw_attack

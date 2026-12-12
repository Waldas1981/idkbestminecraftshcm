scoreboard players set @s cw_buy 0
execute if score @s cw_coins matches 75.. run scoreboard players set @s cw_buy 1
execute if score @s cw_buy matches 1 run scoreboard players remove @s cw_coins 75
execute if score @s cw_buy matches 1 if entity @s[team=cw_blue] run scoreboard players add #blue cw_core 10
execute if score @s cw_buy matches 1 if entity @s[team=cw_red] run scoreboard players add #red cw_core 10
execute if score #blue cw_core matches 101.. run scoreboard players set #blue cw_core 100
execute if score #red cw_core matches 101.. run scoreboard players set #red cw_core 100
execute if score @s cw_buy matches 1 run tellraw @s {"text":"Core repaired by 10 (75 coins).","color":"aqua"}
execute if score @s cw_buy matches 0 run tellraw @s {"text":"Not enough coins (75 required).","color":"red"}

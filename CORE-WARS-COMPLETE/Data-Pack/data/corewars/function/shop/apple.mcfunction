scoreboard players set @s cw_buy 0
execute if score @s cw_coins matches 30.. run scoreboard players set @s cw_buy 1
execute if score @s cw_buy matches 1 run scoreboard players remove @s cw_coins 30
execute if score @s cw_buy matches 1 run give @s minecraft:golden_apple 1
execute if score @s cw_buy matches 1 run tellraw @s {"text":"Purchased a golden apple for 30 coins.","color":"green"}
execute if score @s cw_buy matches 0 run tellraw @s {"text":"Not enough coins (30 required).","color":"red"}

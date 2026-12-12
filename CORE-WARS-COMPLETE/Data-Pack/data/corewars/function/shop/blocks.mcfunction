scoreboard players set @s cw_buy 0
execute if score @s cw_coins matches 10.. run scoreboard players set @s cw_buy 1
execute if score @s cw_buy matches 1 run scoreboard players remove @s cw_coins 10
execute if score @s cw_buy matches 1 run give @s minecraft:white_wool 32
execute if score @s cw_buy matches 1 run tellraw @s {"text":"Purchased 32 white wool for 10 coins.","color":"green"}
execute if score @s cw_buy matches 0 run tellraw @s {"text":"Not enough coins (10 required).","color":"red"}

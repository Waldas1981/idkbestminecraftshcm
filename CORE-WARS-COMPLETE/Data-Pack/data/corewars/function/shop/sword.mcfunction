scoreboard players set @s cw_buy 0
execute if score @s cw_coins matches 40.. run scoreboard players set @s cw_buy 1
execute if score @s cw_buy matches 1 run scoreboard players remove @s cw_coins 40
execute if score @s cw_buy matches 1 run give @s minecraft:iron_sword[minecraft:custom_name='{"text":"Core Wars Ironblade","color":"aqua","italic":false}',minecraft:custom_model_data={floats:[1.0]}] 1
execute if score @s cw_buy matches 1 run tellraw @s {"text":"Purchased Ironblade for 40 coins.","color":"green"}
execute if score @s cw_buy matches 0 run tellraw @s {"text":"Not enough coins (40 required).","color":"red"}

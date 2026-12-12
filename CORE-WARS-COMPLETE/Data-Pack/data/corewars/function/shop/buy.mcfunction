execute if score @s cw_shop matches 99 run function corewars:shop/menu
execute if score @s cw_shop matches 1..4 if score #state cw_state matches 1..2 run function corewars:shop/purchase_dispatch
execute if score @s cw_shop matches 1..4 unless score #state cw_state matches 1..2 run tellraw @s {"text":"The field shop is only available during a match.","color":"red"}
scoreboard players set @s cw_shop 0
scoreboard players enable @s cw_shop

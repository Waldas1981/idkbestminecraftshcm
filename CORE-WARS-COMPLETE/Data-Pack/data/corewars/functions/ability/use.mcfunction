execute if score @s cw_ability matches 99 run function corewars:ability/menu
execute if score @s cw_ability matches 1 if score @s cw_cd matches 0 run function corewars:ability/blink
execute if score @s cw_ability matches 2 if score @s cw_cd matches 0 run function corewars:ability/heal
execute if score @s cw_ability matches 3 if score @s cw_cd matches 0 run function corewars:ability/shield
execute if score @s cw_ability matches 4 if score @s cw_cd matches 0 run function corewars:ability/overdrive
execute if score @s cw_ability matches 5 if score @s cw_cd matches 0 run function corewars:ability/vanish
execute if score @s cw_ability matches 6 if score @s cw_cd matches 0 run function corewars:ability/slam
execute if score @s cw_ability matches 1..6 if score @s cw_cd matches 1.. run tellraw @s {"text":"Ability cooling down.","color":"gray"}
scoreboard players set @s cw_ability 0
scoreboard players enable @s cw_ability

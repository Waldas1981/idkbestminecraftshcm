execute if score @s cw_class matches 1..8 run function corewars:classes/clear
execute if score @s cw_class matches 99 run function corewars:classes/menu
execute if score @s cw_class matches 1 run function corewars:classes/berserker
execute if score @s cw_class matches 2 run function corewars:classes/assassin
execute if score @s cw_class matches 3 run function corewars:classes/engineer
execute if score @s cw_class matches 4 run function corewars:classes/mage
execute if score @s cw_class matches 5 run function corewars:classes/guardian
execute if score @s cw_class matches 6 run function corewars:classes/saboteur
execute if score @s cw_class matches 7 run function corewars:classes/ranger
execute if score @s cw_class matches 8 run function corewars:classes/alchemist
scoreboard players set @s cw_class 0
scoreboard players enable @s cw_class

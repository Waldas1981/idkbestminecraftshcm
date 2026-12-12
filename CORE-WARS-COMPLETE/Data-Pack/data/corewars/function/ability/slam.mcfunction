execute if entity @s[team=cw_blue] run function corewars:ability/slam_blue
execute if entity @s[team=cw_red] run function corewars:ability/slam_red
execute at @s run particle minecraft:explosion_emitter ~ ~ ~ 0 0 0 0 1 force
execute at @s run playsound minecraft:entity.generic.explode player @a[distance=..16] ~ ~ ~ 0.8 1.2
scoreboard players set @s cw_cd 100

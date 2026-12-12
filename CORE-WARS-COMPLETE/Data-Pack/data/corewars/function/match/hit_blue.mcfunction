scoreboard players remove #blue cw_core 5
scoreboard players set @s cw_hitcd 20
scoreboard players add @s cw_coins 5
tellraw @a[team=cw_blue] {"text":"Your core was hit! -5 health","color":"red"}
tellraw @a[team=cw_red] {"text":"Enemy core hit: +5 coins","color":"gold"}
playsound minecraft:block.amethyst_block.hit master @a 8 81 8 0.8 0.8
particle minecraft:crit 8 82 8 0.5 0.7 0.5 0.1 25 force

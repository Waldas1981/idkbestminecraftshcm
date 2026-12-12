scoreboard players set #state cw_state 2
scoreboard players set #time cw_time 240
tellraw @a [{"text":"⚔ BATTLE LIVE!","color":"red","bold":true},{"text":" Core shields are down. Break the enemy core with /trigger cw_attack set 1 while within 5 blocks.","color":"gold"}]
title @a title {"text":"FIGHT!","color":"red","bold":true}
playsound minecraft:entity.ender_dragon.growl master @a ~ ~ ~ 0.7 1

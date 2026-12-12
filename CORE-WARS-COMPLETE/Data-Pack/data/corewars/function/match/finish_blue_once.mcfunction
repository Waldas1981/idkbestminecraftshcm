scoreboard players set #state cw_state 3
scoreboard players add @a[team=cw_blue] cw_wins 1
scoreboard players add @a[team=cw_blue] cw_coins 100
scoreboard players add @a[team=cw_red] cw_losses 1
scoreboard players add @a[team=cw_red] cw_coins 25
title @a title {"text":"BLUE WINS","color":"aqua","bold":true}
tellraw @a [{"text":"Match over. Blue core survived; winner +100 coins, participation +25.","color":"gold"}]
playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 1 1
team leave @a[team=cw_blue]
team leave @a[team=cw_red]

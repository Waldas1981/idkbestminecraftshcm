tag @a remove cw_pick1
tag @a[limit=1,sort=arbitrary] add cw_pick1
team join cw_blue @a[tag=cw_pick1]
team join cw_red @a[tag=!cw_pick1,limit=1,sort=arbitrary]
tag @a remove cw_pick1
scoreboard players set #blue cw_core 100
scoreboard players set #red cw_core 100
scoreboard players set #state cw_state 1
scoreboard players set #time cw_time 45
scoreboard players set #clock cw_clock 0
scoreboard objectives setdisplay sidebar cw_coins
scoreboard objectives setdisplay belowName cw_kills
function corewars:arena/build
tellraw @a [{"text":"CORE WARS","color":"aqua","bold":true},{"text":" | Match begins in 45 seconds. Build, gear up and protect your core!","color":"yellow"}]
title @a title {"text":"CORE WARS","color":"aqua","bold":true}
title @a subtitle {"text":"Two cores. One winner.","color":"white"}
playsound minecraft:block.beacon.activate master @a ~ ~ ~ 0.8 1
function corewars:match/teams

execute if score @s cw_stats matches 99 run function corewars:match/start
execute if score @s cw_stats matches 1 run tellraw @s [{"text":"\nCORE WARS PROFILE\n","color":"aqua","bold":true},{"text":"Coins: ","color":"gold"},{"score":{"name":"@s","objective":"cw_coins"}},{"text":" | Wins: ","color":"green"},{"score":{"name":"@s","objective":"cw_wins"}},{"text":" | Losses: ","color":"red"},{"score":{"name":"@s","objective":"cw_losses"}},{"text":"\nKills: ","color":"yellow"},{"score":{"name":"@s","objective":"cw_kills"}},{"text":" | Deaths: ","color":"gray"},{"score":{"name":"@s","objective":"cw_deaths"}}]
execute if score @s cw_stats matches 2 run function corewars:menu
scoreboard players set @s cw_stats 0
scoreboard players enable @s cw_stats

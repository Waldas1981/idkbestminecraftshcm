# Used only by the packaged Core Wars Arena world. Safe to reload; lobby is built once.
scoreboard objectives add cw_world dummy
execute unless score #ready cw_world matches 1 run function corewars:lobby/build
execute unless score #ready cw_world matches 1 run setworldspawn 102 79 32
execute unless score #ready cw_world matches 1 run scoreboard players set #ready cw_world 1
gamerule doDaylightCycle false
gamerule doWeatherCycle false
gamerule keepInventory true
gamerule spawnRadius 0
time set noon

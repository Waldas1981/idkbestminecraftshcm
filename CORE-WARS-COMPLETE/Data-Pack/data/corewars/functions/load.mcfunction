# Core Wars bootstrap: Java Edition 1.21.4
scoreboard objectives add cw_init dummy
scoreboard objectives add cw_state dummy
scoreboard objectives add cw_time dummy
scoreboard objectives add cw_clock dummy
scoreboard objectives add cw_coins dummy
scoreboard objectives add cw_crystals dummy
scoreboard objectives add cw_shards dummy
scoreboard objectives add cw_wins dummy
scoreboard objectives add cw_losses dummy
scoreboard objectives add cw_kills dummy
scoreboard objectives add cw_deaths dummy
scoreboard objectives add cw_core dummy
scoreboard objectives add cw_attack trigger
scoreboard objectives add cw_shop trigger
scoreboard objectives add cw_class trigger
scoreboard objectives add cw_ability trigger
scoreboard objectives add cw_stats trigger
scoreboard objectives add cw_classid dummy
scoreboard objectives add cw_cd dummy
scoreboard objectives add cw_hitcd dummy
scoreboard objectives add cw_buy dummy
scoreboard objectives add cw_event dummy
scoreboard objectives add cw_evtime dummy
scoreboard players set #state cw_state 0
scoreboard players set #clock cw_clock 0
scoreboard players set #blue cw_core 100
scoreboard players set #red cw_core 100
scoreboard players set #event cw_event 0
scoreboard players set #eventtime cw_evtime 0
team add cw_blue
team add cw_red
team modify cw_blue color aqua
team modify cw_red color red
team modify cw_blue friendlyFire false
team modify cw_red friendlyFire false
scoreboard players enable @a cw_attack
scoreboard players enable @a cw_shop
scoreboard players enable @a cw_class
scoreboard players enable @a cw_ability
scoreboard players enable @a cw_stats
tellraw @a {"text":"Core Wars datapack loaded. Use /function corewars:menu for controls.","color":"aqua"}

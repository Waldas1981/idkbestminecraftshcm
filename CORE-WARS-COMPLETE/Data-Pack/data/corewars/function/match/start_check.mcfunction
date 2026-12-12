execute unless entity @a[limit=2] run tellraw @s {"text":"Need two or more players online to start.","color":"red"}
execute if entity @a[limit=2] run function corewars:match/start_ready

execute if score #state cw_state matches 1..2 run tellraw @a {"text":"Match cancelled by an operator.","color":"red"}
scoreboard players set #state cw_state 0
scoreboard players set #time cw_time 0
team leave @a[team=cw_blue]
team leave @a[team=cw_red]

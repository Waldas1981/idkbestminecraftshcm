scoreboard players set #state cw_state 3
title @a title {"text":"DRAW","color":"yellow","bold":true}
tellraw @a {"text":"Sudden death ended in a draw. No win rewards were issued.","color":"yellow"}
team leave @a[team=cw_blue]
team leave @a[team=cw_red]

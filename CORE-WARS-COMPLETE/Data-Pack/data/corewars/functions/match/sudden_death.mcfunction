execute if score #blue cw_core > #red cw_core run function corewars:match/finish_blue
execute if score #red cw_core > #blue cw_core run function corewars:match/finish_red
execute if score #blue cw_core = #red cw_core run function corewars:match/draw

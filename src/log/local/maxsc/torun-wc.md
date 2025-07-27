nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --ternary --labelled > ./log/local/maxsc/muc/muc-maxsc-lbl-ter.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs --ternary --labelled > ./log/local/maxsc/mucc/mucc-maxsc-lbl-ter.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs  --ternary --labelled > ./log/local/maxsc/poke/poke-maxsc-ter-lbl.log &
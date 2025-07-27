nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxs > ./log/local/maxsc/imdb/imdb-maxsc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-cell.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxs --data corr > ./log/local/maxsc/imdbc/imdbc-maxsc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50 > ./log/local/maxsc/mu/mu-maxsc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-corr > ./log/local/maxsc/muc/muc-maxsc-ter-lbl-a.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-cell > ./log/local/maxsc/mucc/mucc-maxsc-ter-lbl-a.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval --opt maxs  > ./log/local/maxsc/poke/poke-maxsc-ter-lbl-a.log &

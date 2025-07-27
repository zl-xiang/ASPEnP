nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/minv-c-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt minsvio > ./log/local/minvpc/imdb/imdb-minvpc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-cell.lp  --main -a -m ./experiment/5-uni/minv-c-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt minsvio --data corr > ./log/local/minvpc/imdbc/imdbc-minvpc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp  --main -a -m ./experiment/5-uni/minv-c-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt minsvio --data 50 > ./log/local/minvpc/mu/mu-minvpc-ter-lbl-a.log &


<!-- nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/minv-c-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt minsvio --data 50-corr > ./log/local/minvpc/muc/muc-minvpc-ter-lbl-a.log &
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/minv-c-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt minsvio --data 50-cell > ./log/local/minvpc/mucc/mucc-minvpc-ter-lbl-a.log & -->


nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/minv-c-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval --opt minsvio  > ./log/local/minvpc/poke/poke-minvpc-ter-lbl-a.log &

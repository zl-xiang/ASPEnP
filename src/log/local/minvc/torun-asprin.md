nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/minva-c-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt minvio > ./log/local/minvc/imdb/imdb-minvc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-cell.lp  --main -a -m ./experiment/5-uni/minva-c-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt minvio --data corr > ./log/local/minvc/imdbc/imdbc-minvc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp  --main -a -m ./experiment/5-uni/minva-c-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt minvio --data 50 > ./log/local/minvc/mu/mu-minvc-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/minva-c-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt minvio --data 50-corr > ./log/local/minvc/muc/muc-minvc-ter-lbl-a.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/minva-c-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt minvio --data 50-cell > ./log/local/minvc/mucc/mucc-minvc-ter-lbl-a.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/minva-c-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval --opt minvio  > ./log/local/minvc/poke/poke-minvc-ter-lbl-a.log &

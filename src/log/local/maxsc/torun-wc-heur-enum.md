
## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxs   --ternary --labelled --heur -e 50 > ./log/local/maxsc/imdbc/imdbc-maxsc-lbl-ter-wc-heur-e50.log &




## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxs  --ternary --labelled --heur -e 50 > ./log/local/maxsc/imdb/imdb-maxsc-lbl-ter-wc-heur-e50.log &



## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs  --ternary --labelled --heur -e 50 > ./log/local/maxsc/poke/poke-maxsc-ter-lbl-wc-heur-e50.log &






## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs  --heur -e 50  --ternary --labelled > ./log/local/maxsc/mu/mu-maxsc-lbl-ter-wc-heur-e50.log &





## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --ternary --heur -e 50 --labelled > ./log/local/maxsc/muc/muc-maxsc-lbl-ter-wc-heur-e50.log &




## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs --ternary  --heur -e 50 --labelled > ./log/local/maxsc/mucc/mucc-maxsc-lbl-ter-wc-heur-e50.log &

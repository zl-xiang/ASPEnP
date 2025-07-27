## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxs   --ternary --labelled > ./log/local/maxsc/imdbc/imdbc-maxsc-lbl-ter.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxs   --ternary --labelled --heur > ./log/local/maxsc/imdbc/imdbc-maxsc-lbl-ter-wc-heur.log &


## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxs  --ternary --labelled > ./log/local/maxsc/imdb/imdb-maxsc-lbl-ter.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxs  --ternary --labelled --heur > ./log/local/maxsc/imdb/imdb-maxsc-lbl-ter-wc-heur.log &



## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs  --ternary --labelled > ./log/local/maxsc/poke/poke-maxsc-ter-lbl.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs  --ternary --labelled --heur > ./log/local/maxsc/poke/poke-maxsc-ter-lbl-wc-heur.log &





## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs   --ternary --labelled > ./log/local/maxsc/mu/mu-maxsc-lbl-ter.log &



## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs  --heur  --ternary --labelled > ./log/local/maxsc/mu/mu-maxsc-lbl-ter-wc-heur.log &





## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --ternary --labelled > ./log/local/maxsc/muc/muc-maxsc-lbl-ter.log &



## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --ternary --heur --labelled > ./log/local/maxsc/muc/muc-maxsc-lbl-ter-wc-heur.log &





## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs --ternary --labelled > ./log/local/maxsc/mucc/mucc-maxsc-lbl-ter.log &



## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs --ternary  --heur --labelled > ./log/local/maxsc/mucc/mucc-maxsc-lbl-ter.log &


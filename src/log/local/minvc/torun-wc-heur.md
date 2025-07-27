
## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvio   --ternary --labelled --heur > ./log/local/minvc/imdbc/imdbc-minvc-lbl-ter-wc-heur.log &




## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvio  --ternary --labelled --heur > ./log/local/minvc/imdb/imdb-minvc-lbl-ter-wc-heur.log &



## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvio  --ternary --labelled --heur > ./log/local/minvc/poke/poke-minvc-ter-lbl-wc-heur.log &






## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvio  --heur  --ternary --labelled > ./log/local/minvc/mu/mu-minvc-lbl-ter-wc-heur.log &





## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvio --ternary --heur --labelled > ./log/local/minvc/muc/muc-minvc-lbl-ter-wc-heur.log &




## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvio --ternary  --heur --labelled > ./log/local/minvc/mucc/mucc-minvc-lbl-ter-wc-heur.log &

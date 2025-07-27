
## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvio   --ternary --labelled --heur > ./log/local/minvpc/imdbc/imdbc-minvpc-lbl-ter-wc-heur.log &




## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvio  --ternary --labelled --heur > ./log/local/minvpc/imdb/imdb-minvpc-lbl-ter-wc-heur.log &



## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvio  --ternary --labelled --heur > ./log/local/minvpc/poke/poke-minvpc-ter-lbl-wc-heur.log &






## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvio  --heur  --ternary --labelled > ./log/local/minvpc/mu/mu-minvpc-lbl-ter-wc-heur.log &




<!-- 
## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvio --ternary --heur --labelled > ./log/local/minvpc/muc/muc-minvpc-lbl-ter-wc-heur.log &




## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvio --ternary  --heur --labelled > ./log/local/minvpc/mucc/mucc-minvpc-lbl-ter-wc-heur.log & -->

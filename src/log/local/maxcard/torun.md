## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled --heur > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-wc-heur.log &


## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-wc-heur.log &



## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-ter-lbl-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-wc-heur.log &




## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard   --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --heur  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-wc-heur.log &




## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --heur --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-wc-heur.log &




## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary  --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &

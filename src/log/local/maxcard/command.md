# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-t.log &



## asprin
nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp --main -a -m ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --opt maxcard --schema pokemon --typed_eval > ./log/local/maxcard/poke/poke-maxec-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp --main -a -m ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --opt maxcard --schema pokemon --typed_eval -e 50 > ./log/local/maxcard/poke/poke-maxec-ter-lbl-a-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-ter-lbl-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-wc-heur.log &





# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxcard > ./log/local/maxcard/imdb/imdb-maxec-ter-lbl-a.log &


## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard   --ternary -e 50 --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard   --ternary -e 50 --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50-wc-heur.log &



# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l  ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/5-uni/imdb/imdb-cell.lp  --main -a -m ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema imdb --data corr --typed_eval --opt maxcard > ./log/local/maxcard/imdbc/imdbc-maxec-ter-lbl-a.log &

## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l  ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled --heur > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l  ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50-wc-heur.log &


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/5-uni/music/music.lp  --main -a -m  ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --typed_eval --opt maxcard > ./log/local/maxcard/mu/mu-maxec-a-lbl-ter.log &

## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard   --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --heur  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-wc-heur.log &



# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-t.log &


## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/5-uni/music/music-plus.lp   --main -a -m  ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval --opt maxcard > ./log/local/maxcard/muc/muc-maxec-a-lbl-ter.log &


nohup time python -u main_lacep.py -c -l  ./experiment/5-uni/music/music-plus.lp   --main -a -m  ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval --opt maxcard -e 50 > ./log/local/maxcard/muc/muc-maxec-a-lbl-ter-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --heur --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-wc-heur.log &




# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/5-uni/music/music-cell.lp  --main -a -m  ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval --opt maxcard > ./log/local/maxcard/mucc/mucc-maxec-a-lbl-ter.log &


nohup time python -u main_lacep.py -c -l  ./experiment/5-uni/music/music-cell.lp  --main -a -m  ./experiment/5-uni/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval --opt maxcard -e 50 > ./log/local/maxcard/mucc/mucc-maxec-a-lbl-ter-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary  --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &
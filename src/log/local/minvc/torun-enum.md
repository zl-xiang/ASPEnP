

## wc

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs --parallel -e 50 --ternary --labelled > ./log/local/maxsc/poke/poke-maxsc-lbl-ter-e50.log &

## wc + heur

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs --parallel -e 50 --ternary --labelled --heur > ./log/local/maxsc/poke/poke-maxsc-lbl-ter-e50-wc-heur.log &




## wc


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs  --ternary -e 50 --labelled > ./log/local/maxsc/mu/mu-maxsc-lbl-ter-e50.log &

## wc + heur


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs --heur  --ternary -e 50 --labelled > ./log/local/maxsc/mu/mu-maxsc-lbl-ter-e50-wc-heur.log &




## wc


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --ternary -e 50 --labelled > ./log/local/maxsc/muc/muc-maxsc-lbl-ter-e50.log &


## wc + heur


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --heur  --ternary -e 50 --labelled > ./log/local/maxsc/muc/muc-maxsc-lbl-ter-e50-wc-heur.log &




## wc


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs  --ternary -e 50 --labelled > ./log/local/maxsc/mucc/mucc-maxsc-lbl-ter-e50.log &


## wc + heur


nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs  --ternary -e 50 --heur --labelled > ./log/local/maxsc/mucc/mucc-maxsc-lbl-ter-e50.log &

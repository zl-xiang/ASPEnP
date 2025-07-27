

## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl.log &



## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50.log &





## wc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &


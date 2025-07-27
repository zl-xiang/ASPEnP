

## wc + heur



nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-wc-heur.log &




nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-wc-heur-e50.log &

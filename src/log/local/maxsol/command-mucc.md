
# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-e50-heur.log &

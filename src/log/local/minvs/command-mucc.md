# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/mucc/mucc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/mucc/mucc-minvs-ter-lbl-e50-heur1.log &

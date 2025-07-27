nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-corr -e 50 > ./log/local/maxsc/muc/muc-maxsc-ter-lbl-a-e50.log &



nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-cell -e 50 > ./log/local/maxsc/mucc/mucc-maxsc-ter-lbl-a-e50.log &
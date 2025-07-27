# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval > ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-a.log


# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdbc/imdbc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/imdbc/imdbc-maxes-ter-lbl-e50-heur.log &

 nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval > ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-a.log


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mu/mu-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/mu/mu-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --typed_eval > ./log/local/maxsol/mu/music-maxes-ter-lbl-a.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/muc/muc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/muc/muc-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval > ./log/local/maxsol/muc/muc-maxes-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr -e 50 --typed_eval > ./log/local/maxsol/muc/muc-maxes-ter-lbl-a-e50.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-e50-heur.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval > ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell -e 50 --typed_eval > ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-a-e50.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxsol --ternary --labelled --heur >  ./log/local/maxsol/poke/poke-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxsol -e 50 --ternary --labelled --heur >  ./log/local/maxsol/poke/poke-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema pokemon  --typed_eval > ./log/local/maxsol/poke/poke-maxes-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp --main -a -m ./experiment/5-uni/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval -e 50 > ./log/local/maxsol/poke/poke-maxes-ter-lbl-a-e50.log &


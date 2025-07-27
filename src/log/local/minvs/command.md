# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/imdb/imdb-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/imdb/imdb-minvs-ter-lbl-e50-heur1.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval > ./log/local/minvs/imdb/imdb-minvas-ter-lbl-a.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/imdbc/imdbc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/imdbc/imdbc-minvs-ter-lbl-e50-heur1.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-cell.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema imdb --data corr --opt minvios --typed_eval > ./log/local/minvs/imdbc/imdbc-minvas-ter-lbl-a.log &


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/mu/mu-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/mu/mu-minvs-ter-lbl-e50-heur1.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp  --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --opt minvios --typed_eval > ./log/local/minvs/mu/mu-minvas-ter-lbl-a.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/muc/muc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/muc/muc-minvs-ter-lbl-e50-heur1.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --opt minvios --typed_eval > ./log/local/minvs/muc/muc-minvas-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --opt minvios --typed_eval -e 50 > ./log/local/minvs/muc/muc-minvas-ter-lbl-a-e50.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/mucc/mucc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/mucc/mucc-minvs-ter-lbl-e50-heur1.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-cell.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --opt minvios --typed_eval > ./log/local/minvs/mucc/mucc-minvas-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-cell.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --opt minvios --typed_eval -e 50 > ./log/local/minvs/mucc/mucc-minvas-ter-lbl-a-e50.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvios --ternary --labelled --heur >  ./log/local/minvs/poke/poke-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvios -e 50 --ternary --labelled --heur >  ./log/local/minvs/poke/poke-minvs-ter-lbl-e50-heur1.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema pokemon  --opt minvios --typed_eval > ./log/local/minvs/poke/poke-minvas-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp --main -a -m ./experiment/5-uni/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema pokemon  --opt minvios --typed_eval -e 50 > ./log/local/minvs/poke/poke-minas-ter-lbl-a-e50.log &


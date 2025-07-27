# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvios --heur  --ternary > ./log/local/minvps/poke/poke-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvios --heur -e 50 --ternary > ./log/local/minvps/poke/poke-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema pokemon --typed_eval   --opt minsvios >  ./log/local/minvps/poke/poke-minvs-a-ter.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema pokemon --typed_eval   --opt minsvios -e 50 >  ./log/local/minvps/poke/poke-minvs-a-ter-e50.log &

# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvios --heur  --ternary > ./log/local/minvps/imdb/imdb-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/imdb/imdb-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema imdb --typed_eval  --opt minsvios > ./log/local/minvps/imdb/imdb-minvs-a-ter.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvios --heur  --ternary > ./log/local/minvps/imdbc/imdbc-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/imdbc/imdbc-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-cell.lp --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema imdb --typed_eval --data corr   --opt minsvios > ./log/local/minvps/imdbc/imdbc-minvs-a-ter.log &


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvios --heur  --ternary > ./log/local/minvps/mu/mu-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/mu/mu-minsvios-heur-ter-e50.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema music --typed_eval --data 50  --opt minsvios > ./log/local/minvps/mu/mu-minvs-a-ter.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvios --heur  --ternary > ./log/local/minvps/muc/muc-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/muc/muc-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema music --typed_eval --data 50-corr  --opt minsvios > ./log/local/minvps/muc/muc-minvs-a-ter.log &

# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvios --heur  --ternary > ./log/local/minvps/mucc/mucc-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/mucc/mucc-minsvios-heur-ter-e50.log &


nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/minv-s-ter.lp --ternary --labelled --presimed --schema music --typed_eval --data 50-cell  --opt minsvios > ./log/local/minvps/mucc/mucc-minvs-a-ter.log &
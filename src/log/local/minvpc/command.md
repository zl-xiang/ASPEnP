# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvio --parallel  --ternary > ./log/local/minvpc/imdb/imdb-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/imdb/imdb-minvpc-ter-e50-t.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvio --parallel  --ternary > ./log/local/minvpc/imdbc/imdbc-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/imdbc/imdbc-minvpc-ter-e50-t.log &


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvio --parallel  --ternary > ./log/local/minvpc/mu/mu-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/mu/mu-minvpc-ter-e50-t.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvio --parallel  --ternary > ./log/local/minvpc/muc/muc-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/muc/muc-minvpc-ter-e50-t.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvio --parallel  --ternary > ./log/local/minvpc/mucc/mucc-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/mucc/mucc-minvpc-ter-e50-t.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvio --parallel --ternary > ./log/local/minvpc/poke/poke-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvio --parallel -e 50 --ternary > ./log/local/minvpc/poke/poke-minvpc-ter-e50-t.log &


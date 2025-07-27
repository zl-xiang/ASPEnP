# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/imdb/imdb-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/imdb/imdb-minvc-ter-lbl-e50-t.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/imdbc/imdbc-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/imdbc/imdbc-minvc-ter-lbl-e50-t.log &


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/mu/mu-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/mu/mu-minvc-ter-lbl-e50-t.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/muc/muc-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/muc/muc-minvc-ter-lbl-e50-t.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/mucc/mucc-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/mucc/mucc-minvc-ter-lbl-e50-t.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvio --parallel --ternary --labelled > ./log/local/minvc/poke/poke-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvio --parallel -e 50 --ternary --labelled > ./log/local/minvc/poke/poke-minvc-ter-lbl-e50-t.log &


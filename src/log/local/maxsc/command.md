# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxs --parallel  --ternary > ./log/local/maxsc/imdb/imdb-maxsc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxs --parallel  --ternary -e 50 > ./log/local/maxsc/imdb/imdb-maxsc-ter-e50-t.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-plus.lp --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxs > ./log/local/maxsc/imdb/imdb-maxsc-ter-lbl-a.log &


# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxs --parallel  --ternary > ./log/local/maxsc/imdbc/imdbc-maxsc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxs --parallel  --ternary -e 50 > ./log/local/maxsc/imdbc/imdbc-maxsc-ter-e50-t.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/imdb/imdb-cell.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxs --data corr > ./log/local/maxsc/imdbc/imdbc-maxsc-ter-lbl-a.log &



# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs --parallel  --ternary > ./log/local/maxsc/mu/mu-maxsc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxs --parallel  --ternary -e 50 > ./log/local/maxsc/mu/mu-maxsc-ter-e50-t.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50 > ./log/local/maxsc/mu/mu-maxsc-ter-lbl-a.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --parallel  --ternary > ./log/local/maxsc/muc/muc-maxsc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxs --parallel  --ternary -e 50 > ./log/local/maxsc/muc/muc-maxsc-ter-e50-t.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-corr > ./log/local/maxsc/muc/muc-maxsc-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/5-uni/music/music-plus.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-corr -e 50 > ./log/local/maxsc/muc/muc-maxsc-ter-lbl-a-e50.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs --parallel  --ternary > ./log/local/maxsc/mucc/mucc-maxsc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxs --parallel  --ternary -e 50 > ./log/local/maxsc/mucc/mucc-maxsc-ter-e50-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-cell > ./log/local/maxsc/mucc/mucc-maxsc-ter-lbl-a.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema music --typed_eval --opt maxs --data 50-cell -e 50 > ./log/local/maxsc/mucc/mucc-maxsc-ter-lbl-a-e50.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs --parallel --ternary > ./log/local/maxsc/poke/poke-maxsc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxs --parallel -e 50 --ternary > ./log/local/maxsc/poke/poke-maxsc-ter-e50-t.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval --opt maxs  > ./log/local/maxsc/poke/poke-maxsc-ter-lbl-a.log &


nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp   --main -a -m ./experiment/5-uni/maxsc-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval --opt maxs -e 50 > ./log/local/maxsc/poke/poke-maxsc-ter-lbl-a-e50.log &


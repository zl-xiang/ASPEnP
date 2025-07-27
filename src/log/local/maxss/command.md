# pokemon
nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxss --heur  --ternary > ./log/local/maxss/poke/poke-maxss-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxss --heur -e 50 --ternary > ./log/local/maxss/poke/poke-maxss-heur-ter-e50.log &


# imdb
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxss --heur  --ternary > ./log/local/maxss/imdb/imdb-maxss-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxss --heur  --ternary -e 50 > ./log/local/maxss/imdb/imdb-maxss-heur-ter-e50.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxss --heur  --ternary > ./log/local/maxss/imdbc/imdbc-maxss-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxss --heur  --ternary -e 50 > ./log/local/maxss/imdbc/imdbc-maxss-heur-ter-e50.log &


# mu
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxss --heur  --ternary > ./log/local/maxss/mu/mu-maxss-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxss --heur  --ternary -e 50 > ./log/local/maxss/mu/mu-maxss-heur-ter-e50.log &


# muc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxss --heur  --ternary > ./log/local/maxss/muc/muc-maxss-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxss --heur  --ternary -e 50 > ./log/local/maxss/muc/muc-maxss-heur-ter-e50.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxss --heur  --ternary > ./log/local/maxss/mucc/mucc-maxss-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/5-uni/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxss --heur  --ternary -e 50 > ./log/local/maxss/mucc/mucc-maxss-heur-ter-e50.log &
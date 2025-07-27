# Advances in Logic-Based Entity Resolution:Enhancing ASPEN with Local Merges and Optimality Criteria


## Environment Installation
Although it is sufficient to install directly with `pip`, we recommand using a [`conda`](https://conda.io/projects/conda/en/latest/user-guide/install/index.html) environment as a container.
To do so, one could execute optionally the following:
- create a `conda` environment:
```
conda create -n aspenp python=3.9.7
```
- activate the environment:
```
conda activate aspenp
```

The running environment is maintained using `pip` based on `Python 3.9.7`. To install, direct first to the source folder `aspenp/src` then executing the following:

```
pip install -r requirements.txt
```


## How To Use
Setup input:
### 1 Configure Database Instance
To use a customised dataset, the system uses necessary schema-level information about the database. This includes the following:

- A Python dictionary with elements of the form `(r1, a1): (r2, a2)`, indicating that the merge attribute `a1` of relation `r1` is of the same entity type as attribute `a2` of relation `r2`.
- A list of paths to the raw data files for all tables in the dataset (currently supports `CSV/TSV` files).
- A list of paths to the ground truth files for the dataset (optional, currently supports `CSV/TSV` files).
An example of such a configuration can be found in `src/example_schema.py`, where the `other_schema` function demonstrates how the `Music` dataset is set up.

### 2 ASP Encoding
Users can input their own ASP encodings with respect to the input dataset. To assist with this, a collection of example encodings (each with explanatory comments) used in our experiments is available in the `src/encoding` directory. Among, the file `src/encoding/music-ab.lp` contains an atom-based encoding derived from tuples in the Music dataset.


## Experiment Running Instruction





### 2 Main Results
 #### For baselines
  ##### Magellan
  Since in `Magellan` the mapping of data value type to similarity measures do not allow string values to perform equality joins and `jarowinkler` similarity measure, we made changes and uploaded to the [forked repo](https://github.com/zl-xiang/py_entitymatching)

  To install, follow the [instructions](https://anhaidgroup.github.io/py_entitymatching/v0.4.0/index.html) to set up the running environments.

  To run the experiments, cloning the fork and modifying the 874 line of `rule-matcher.py`, passing the proper configuration for each dataset $$D\in \{\text{imdb, imdbc, music, music\\_corr, music_\\cell, pokemon}\}$$ as following   
  ```
    match({D}_config())
  ```
  ##### JedAI
  All rules and configs of `JedAI` for the datasets are under `./experiments/jedai`, where settings for each dataset corresponds to an individual python file named after the dataset. To run, install first the environments of JedAI following the [instructons](https://pyjedai.readthedocs.io/en/latest/intro.html), then execute for each python file:
  ```
  python demo_{dataset-name}.py
  ```    


 #### For ASPEn, **(after similarity facts computed)**
 ##### 1 Preprocessing
 - Run the similarity computation as instructed in [ASPEn](https://github.com/zl-xiang/Aspen)
 - Copy the results file and paste under the directory `src/cache/lacep`
 - Rename the results file to `sim-{database_name}-wo-local{data_split_name}.pkl`

##### 2 ASPEn main results
# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus-wo-local.lp  --main  --presimed --schema imdb --typed_eval  --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-heur.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell-wo-local.lp --main  --presimed --schema imdb --typed_eval --data corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdbc/imdbc-maxes-ter-lbl-heur.log &

# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-wo-local.lp   --main  --presimed --schema music --typed_eval --data 50 --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mu/mu-maxes-ter-lbl-heur.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus-wo-local.lp   --main  --presimed --schema music --typed_eval --data 50-corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/muc/muc-maxes-ter-lbl-heur.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell-wo-local.lp   --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-heur.log &


# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus-wo-local.lp   --main  --presimed --schema pokemon --typed_eval  --opt maxsol --ternary --labelled --heur >  ./log/local/maxsol/poke/poke-maxes-ter-lbl-heur.log &


#### For ASPEn+

##### 1 Preprocessing
```
# imdb
python -u mains_explain_.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp   --naive-sim --schema imdb --typed_eval
# imdbc
python -u mains_explain_.py -c -l ./experiment/ASPEN+/imdb/imdb-cell.lp   --naive-sim --schema imdb --data corr --typed_eval
# mu
python -u mains_explain_.py -c -l ./experiment/ASPEN+/music/music.lp   --naive-sim --schema music --typed_eval  --data 50 
# muc
python -u mains_explain_.py -c -l ./experiment/ASPEN+/music/music-plus.lp   --naive-sim --schema music --typed_eval  --data 50-corr
# mucc
python -u mains_explain_.py -c -l ./experiment/ASPEN+/music/music-cell.lp   --naive-sim --schema music --typed_eval  --data 50-cell
# pokemon
time python -u mains_explain_.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp   --naive-sim --schema pokemon --typed_eval

```

##### 2 Experiment on Combining Global and Local Semantics

```
# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-heur.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdbc/imdbc-maxes-ter-lbl-heur.log &

# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mu/mu-maxes-ter-lbl-heur.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/muc/muc-maxes-ter-lbl-heur.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-heur.log &


# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxsol --ternary --labelled --heur >  ./log/local/maxsol/poke/poke-maxes-ter-lbl-heur.log &
```

##### 3 Experiment on Comparison on Optimization Criteria
###### maxES

```
# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval > ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-a.log


# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/imdbc/imdbc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/imdbc/imdbc-maxes-ter-lbl-e50-heur.log &

 nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval > ./log/local/maxsol/imdb/imdb-maxes-ter-lbl-a.log


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mu/mu-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/mu/mu-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music.lp --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --typed_eval > ./log/local/maxsol/mu/music-maxes-ter-lbl-a.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/muc/muc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/muc/muc-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-plus.lp  --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval > ./log/local/maxsol/muc/muc-maxes-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-plus.lp --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr -e 50 --typed_eval > ./log/local/maxsol/muc/muc-maxes-ter-lbl-a-e50.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxsol  --ternary --labelled -e 50 --heur >  ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-e50-heur.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-cell.lp  --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval > ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-cell.lp  --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell -e 50 --typed_eval > ./log/local/maxsol/mucc/mucc-maxes-ter-lbl-a-e50.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxsol --ternary --labelled --heur >  ./log/local/maxsol/poke/poke-maxes-ter-lbl-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxsol -e 50 --ternary --labelled --heur >  ./log/local/maxsol/poke/poke-maxes-ter-lbl-e50-heur.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema pokemon  --typed_eval > ./log/local/maxsol/poke/poke-maxes-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/maxsol-eq-local-ter-lbl.lp --ternary --labelled --presimed --schema pokemon --typed_eval -e 50 > ./log/local/maxsol/poke/poke-maxes-ter-lbl-a-e50.log &

```

###### minAS
```
# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/imdb/imdb-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/imdb/imdb-minvs-ter-lbl-e50-heur1.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval > ./log/local/minvs/imdb/imdb-minvas-ter-lbl-a.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/imdbc/imdbc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/imdbc/imdbc-minvs-ter-lbl-e50-heur1.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-cell.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema imdb --data corr --opt minvios --typed_eval > ./log/local/minvs/imdbc/imdbc-minvas-ter-lbl-a.log &


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/mu/mu-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/mu/mu-minvs-ter-lbl-e50-heur1.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music.lp  --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --opt minvios --typed_eval > ./log/local/minvs/mu/mu-minvas-ter-lbl-a.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/muc/muc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/muc/muc-minvs-ter-lbl-e50-heur1.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-plus.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --opt minvios --typed_eval > ./log/local/minvs/muc/muc-minvas-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-plus.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --opt minvios --typed_eval -e 50 > ./log/local/minvs/muc/muc-minvas-ter-lbl-a-e50.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvios  --ternary --labelled --heur >  ./log/local/minvs/mucc/mucc-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvios  --ternary --labelled -e 50 --heur >  ./log/local/minvs/mucc/mucc-minvs-ter-lbl-e50-heur1.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-cell.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --opt minvios --typed_eval > ./log/local/minvs/mucc/mucc-minvas-ter-lbl-a.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-cell.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --opt minvios --typed_eval -e 50 > ./log/local/minvs/mucc/mucc-minvas-ter-lbl-a-e50.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvios --ternary --labelled --heur >  ./log/local/minvs/poke/poke-minvs-ter-lbl-heur1.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvios -e 50 --ternary --labelled --heur >  ./log/local/minvs/poke/poke-minvs-ter-lbl-e50-heur1.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema pokemon  --opt minvios --typed_eval > ./log/local/minvs/poke/poke-minvas-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/minva-s-ter-lbl.lp --ternary --labelled --presimed --schema pokemon  --opt minvios --typed_eval -e 50 > ./log/local/minvs/poke/poke-minas-ter-lbl-a-e50.log &

```

###### minVS
```
# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvios --heur  --ternary > ./log/local/minvps/poke/poke-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvios --heur -e 50 --ternary > ./log/local/minvps/poke/poke-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp   --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema pokemon --typed_eval   --opt minsvios >  ./log/local/minvps/poke/poke-minvs-a-ter.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp   --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema pokemon --typed_eval   --opt minsvios -e 50 >  ./log/local/minvps/poke/poke-minvs-a-ter-e50.log &

# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvios --heur  --ternary > ./log/local/minvps/imdb/imdb-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/imdb/imdb-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema imdb --typed_eval  --opt minsvios > ./log/local/minvps/imdb/imdb-minvs-a-ter.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvios --heur  --ternary > ./log/local/minvps/imdbc/imdbc-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/imdbc/imdbc-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-cell.lp --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema imdb --typed_eval --data corr   --opt minsvios > ./log/local/minvps/imdbc/imdbc-minvs-a-ter.log &


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvios --heur  --ternary > ./log/local/minvps/mu/mu-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/mu/mu-minsvios-heur-ter-e50.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music.lp --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema music --typed_eval --data 50  --opt minsvios > ./log/local/minvps/mu/mu-minvs-a-ter.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvios --heur  --ternary > ./log/local/minvps/muc/muc-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/muc/muc-minsvios-heur-ter-e50.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-plus.lp --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema music --typed_eval --data 50-corr  --opt minsvios > ./log/local/minvps/muc/muc-minvs-a-ter.log &

# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvios --heur  --ternary > ./log/local/minvps/mucc/mucc-minsvios-heur-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvios --heur  --ternary -e 50 > ./log/local/minvps/mucc/mucc-minsvios-heur-ter-e50.log &


nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/music/music-cell.lp  --main -a -m ./experiment/ASPEN+/minv-s-ter.lp --ternary --labelled --presimed --schema music --typed_eval --data 50-cell  --opt minsvios > ./log/local/minvps/mucc/mucc-minvs-a-ter.log &
```

###### maxEC

```
# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-t.log &



## asprin
nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --opt maxcard --schema pokemon --typed_eval > ./log/local/maxcard/poke/poke-maxec-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --opt maxcard --schema pokemon --typed_eval -e 50 > ./log/local/maxcard/poke/poke-maxec-ter-lbl-a-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-ter-lbl-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-wc-heur.log &





# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxcard > ./log/local/maxcard/imdb/imdb-maxec-ter-lbl-a.log &


## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard   --ternary -e 50 --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard   --ternary -e 50 --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50-wc-heur.log &



# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema imdb --data corr --typed_eval --opt maxcard > ./log/local/maxcard/imdbc/imdbc-maxec-ter-lbl-a.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled --heur > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50-wc-heur.log &


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music.lp  --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --typed_eval --opt maxcard > ./log/local/maxcard/mu/mu-maxec-a-lbl-ter.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard   --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --heur  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-wc-heur.log &



# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-t.log &


## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-plus.lp   --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval --opt maxcard > ./log/local/maxcard/muc/muc-maxec-a-lbl-ter.log &


nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-plus.lp   --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval --opt maxcard -e 50 > ./log/local/maxcard/muc/muc-maxec-a-lbl-ter-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --heur --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-wc-heur.log &




# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-cell.lp  --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval --opt maxcard > ./log/local/maxcard/mucc/mucc-maxec-a-lbl-ter.log &


nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-cell.lp  --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval --opt maxcard -e 50 > ./log/local/maxcard/mucc/mucc-maxec-a-lbl-ter-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary  --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &
```

###### maxSC
```
# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-t.log &



## asprin
nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --opt maxcard --schema pokemon --typed_eval > ./log/local/maxcard/poke/poke-maxec-ter-lbl-a.log &

nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --opt maxcard --schema pokemon --typed_eval -e 50 > ./log/local/maxcard/poke/poke-maxec-ter-lbl-a-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-ter-lbl.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-ter-lbl-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt maxcard --parallel -e 50 --ternary --labelled --heur > ./log/local/maxcard/poke/poke-maxec-lbl-ter-e50-wc-heur.log &





# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l ./experiment/ASPEN+/imdb/imdb-plus.lp --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema imdb --typed_eval --opt maxcard > ./log/local/maxcard/imdb/imdb-maxec-ter-lbl-a.log &


## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard   --ternary -e 50 --labelled > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard  --ternary --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt maxcard   --ternary -e 50 --labelled --heur > ./log/local/maxcard/imdb/imdb-maxec-lbl-ter-e50-wc-heur.log &



# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main -a -m ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema imdb --data corr --typed_eval --opt maxcard > ./log/local/maxcard/imdbc/imdbc-maxec-ter-lbl-a.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard   --ternary --labelled --heur > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l  ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/imdbc/imdbc-maxec-lbl-ter-e50-wc-heur.log &


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music.lp  --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50 --typed_eval --opt maxcard > ./log/local/maxcard/mu/mu-maxec-a-lbl-ter.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard   --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50.log &

## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard  --heur  --ternary --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/mu/mu-maxec-lbl-ter-e50-wc-heur.log &



# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-t.log &


## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-plus.lp   --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval --opt maxcard > ./log/local/maxcard/muc/muc-maxec-a-lbl-ter.log &


nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-plus.lp   --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-corr --typed_eval --opt maxcard -e 50 > ./log/local/maxcard/muc/muc-maxec-a-lbl-ter-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --ternary --heur --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-wc-heur.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt maxcard --heur  --ternary -e 50 --labelled > ./log/local/maxcard/muc/muc-maxec-lbl-ter-e50-wc-heur.log &




# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --parallel  --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --parallel  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50-t.log &

## asprin
nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-cell.lp  --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval --opt maxcard > ./log/local/maxcard/mucc/mucc-maxec-a-lbl-ter.log &


nohup time python -u main_lacep.py -c -l  ./experiment/ASPEN+/music/music-cell.lp  --main -a -m  ./experiment/ASPEN+/maxec-ter-lbl.lp --ternary --labelled --presimed --schema music --data 50-cell --typed_eval --opt maxcard -e 50 > ./log/local/maxcard/mucc/mucc-maxec-a-lbl-ter-e50.log &

## wc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &


## wc + heur
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard --ternary  --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt maxcard  --ternary -e 50 --heur --labelled > ./log/local/maxcard/mucc/mucc-maxec-lbl-ter-e50.log &
```

###### minAC
```
# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/imdb/imdb-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/imdb/imdb-minvc-ter-lbl-e50-t.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/imdbc/imdbc-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/imdbc/imdbc-minvc-ter-lbl-e50-t.log &


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/mu/mu-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/mu/mu-minvc-ter-lbl-e50-t.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/muc/muc-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/muc/muc-minvc-ter-lbl-e50-t.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvio --parallel  --ternary --labelled > ./log/local/minvc/mucc/mucc-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minvio --parallel  --ternary --labelled -e 50 > ./log/local/minvc/mucc/mucc-minvc-ter-lbl-e50-t.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvio --parallel --ternary --labelled > ./log/local/minvc/poke/poke-minvc-ter-lbl-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minvio --parallel -e 50 --ternary --labelled > ./log/local/minvc/poke/poke-minvc-ter-lbl-e50-t.log &

```



###### minVC
```
# imdb
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvio --parallel  --ternary > ./log/local/minvpc/imdb/imdb-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-plus.lp  --main  --presimed --schema imdb --typed_eval  --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/imdb/imdb-minvpc-ter-e50-t.log &

# imdbc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvio --parallel  --ternary > ./log/local/minvpc/imdbc/imdbc-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/imdb/imdb-cell.lp  --main  --presimed --schema imdb --typed_eval --data corr --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/imdbc/imdbc-minvpc-ter-e50-t.log &


# mu
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvio --parallel  --ternary > ./log/local/minvpc/mu/mu-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music.lp  --main  --presimed --schema music --typed_eval --data 50 --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/mu/mu-minvpc-ter-e50-t.log &


# muc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvio --parallel  --ternary > ./log/local/minvpc/muc/muc-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-plus.lp  --main  --presimed --schema music --typed_eval --data 50-corr --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/muc/muc-minvpc-ter-e50-t.log &


# mucc
nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvio --parallel  --ternary > ./log/local/minvpc/mucc/mucc-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/music/music-cell.lp  --main  --presimed --schema music --typed_eval --data 50-cell --opt minsvio --parallel  --ternary -e 50 > ./log/local/minvpc/mucc/mucc-minvpc-ter-e50-t.log &

# pokemon
nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvio --parallel --ternary > ./log/local/minvpc/poke/poke-minvpc-ter-t.log &

nohup python -u main_lacep.py -l ./experiment/ASPEN+/pokemon/pokemon-plus.lp  --main  --presimed --schema pokemon --typed_eval  --opt minsvio --parallel -e 50 --ternary > ./log/local/minvpc/poke/poke-minvpc-ter-e50-t.log &

```
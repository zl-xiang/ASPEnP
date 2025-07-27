from mpi4py import MPI
import utils
from dataloader import Dataloader
from metainfo import Schema
from metainfo import Attribute
import pickle
import os

PARTITION_THRESHOLD = 10000
CACHE_DIR = './cache' 

def test():
    comm = MPI.COMM_WORLD
    size = comm.Get_size() # number of processors
    rank = comm.Get_rank() # id of current executable
    
    print(f'Hello from rank {str(rank)}, of {str(size)}')

def mpi_process(n_part,sim_threshold):
    
    def schema_init():
        TEST = ''
        T_BASIC = 'title_basics' 
        N_BASIC = 'name_basics' 
        T_AKA = 'title_akas' 
        T_PRINCIPLE = 'title_principals' 
        T_RATINGS = 'title_ratings' 
        ref_dict =    {(T_AKA,'titleId'):(T_BASIC,'tconst'),
        (T_RATINGS,'tconst'):(T_BASIC,'tconst'),
        (T_PRINCIPLE,'tconst'):(T_BASIC,'tconst'),
        (T_PRINCIPLE,'nconst'):(N_BASIC,'nconst'),}
        IMDB_PATH = './dataset/imdb'
        dup_rel = {T_BASIC,N_BASIC}
        path_list = [IMDB_PATH+'/name_basics.csv',IMDB_PATH+'/title_akas.csv',IMDB_PATH+'/title_basics.csv',IMDB_PATH+'/title_principals.csv',IMDB_PATH+'/title_ratings.csv']
        dl_imdb = Dataloader(name = 'imdb',path_list=path_list)
        tbls = dl_imdb.load_data()   
        tbls_dict = {t[0]:(0,t[1]) for t in tbls}
        dtype_cfg = IMDB_PATH+'/domain.yml'
        imdb = Schema(id = '2',name ='imdb',tbls=tbls_dict,refs=ref_dict,dup_rels=dup_rel,attr_types=utils.load_config(dtype_cfg))
        return imdb
    schema = schema_init()
    data_tuple = schema.load_domain_mpi()     
# def execute(,sim_threshold:int=70):
    comm = MPI.COMM_WORLD
    size = comm.Get_size()
    # .oper_func = oper_func
    data = data_tuple[0]
    for a in schema.attrs:
        if a.data_type in Attribute.NON_SIM_LST:
            data.pop(a.id)       
    atom_base = data_tuple[1]
    dom_size = len(data)
    # tobe_parts = [len(v)//.PARTITION_THRESHOLD for k,v in data.items() if len(v)*len(v)>=.PARTITION_THRESHOLD ]
    tobe_parts = sum([1 for k,v in data.items() if len(v)>=PARTITION_THRESHOLD ])
    # print('tobe_part',tobe_parts)
    # check for given data number of data partitions n, whether it's allocatable given size of processors
    # .proc_size = 1 + sum([sum([i+1 for i in range(.n*t)]) for t in tobe_parts])  
    proc_size = 1 + tobe_parts
    if proc_size>size:
        raise Exception(f"Not enough allocatables! required {proc_size}, total size {size}.")
    # .pre_order = [*.data]
    # rank 1 process is the default one
    segments = {i+1:{} for i in range(proc_size)} #TODO: to update the partition with fair workload balance
    off_set = 2    
    for k,v in data.items():
        if len(v)>=PARTITION_THRESHOLD:
            segments[off_set] = {k:v}
            off_set+=1
        else:
            segments[1][k] = v
    
    cur_rank = comm.Get_rank()
    # print(proc_size,cur_rank)
    if cur_rank ==0:
        sim_facts = set()
        for i in range(1,proc_size+1):
            results = comm.recv(source=i,tag=1)
            sim_facts.update(results)
        atom_base.update(sim_facts)
        [print(a) for a in atom_base]
        cached_path = os.path.join(CACHE_DIR,f"facts_{schema.name}.pkl")
        if not os.path.isfile(cached_path):
            with open(cached_path, 'wb') as filep:
                pickle.dump(atom_base, filep)
        return atom_base
    # size of attrs to be partitioned (if cat product greater than 100K)
    # attrs that do not need to be partioned are allocated to a single default processor
    elif cur_rank<proc_size+1:
        print(f'* Partition {cur_rank} is computing the similarities for ',[k for k in segments[cur_rank].keys()],' .....')
        [print(f'  - {k} has {len(v)} distinguished values') for k,v in segments[cur_rank].items()]
        local_results = utils.sim_compute(dom_values = segments[cur_rank],sim_threshold=sim_threshold)
        comm.send(local_results,dest=0,tag=1)
    
    # allocating data, assume there's a preorder
    # check what attrbute (as tagging) current rank should belong, and what partition it should process
        
        
        
if __name__ == "__main__":
    #dl = Dataloader(name = 'cora_tsv')
    #tbl = dl.load_data()
    #schema = Schema('1','cora',{'cora':(5,tbl)},)
    #print([[a.name for a in r.attrs ] for r in schema.relations])
    #for a in schema.attrs:
     #   if a.name == 'authors' or a.name == 'editor':
      #      a.is_list = True
    # print(imdb.stats())
    # [print(a) for a in imdb.attrs]
    # print(imdb.stats())
    #[[print(r.name,a) for a in r.attrs] for r in imdb.relations]
    # [print(atom) for atom in imdb.load_domain_mpi(sim_threshold=70)]
    mpi_process(n_part=3,sim_threshold=70)
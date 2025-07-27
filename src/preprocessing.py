from pandas import DataFrame
import utils
from metainfo import Schema, Relation, Attribute
from program_transformer import program_transformer
from example_schema import get_schema
import os
from dataloader import Dataloader
import pandas as pd
from clingo.control import Control
from clingo import  Symbol, Number, String
from clingo import Model
import numpy as np
import contextc_

import trans_utils
import hashlib

def drop_columns(df:DataFrame, columns:list[str],out_dir):
    df = df.drop(columns=columns,axis=1)
    # Iterate over columns in the DataFrame
    for col in df.columns:
        # Check if the column contains numeric values
        if pd.api.types.is_numeric_dtype(df[col]):
            # Convert non-finite values to NaN
            
            df[col] = pd.to_numeric(df[col], errors='coerce')
            # Convert remaining floating-point numbers to integers
            df[col] = df[col].astype(pd.Int64Dtype(), errors='ignore')
    df.to_csv(out_dir,index=False,sep=",",encoding="utf-8",)
    

def drop_columns_from_csv(csv_path, columns_to_drop):
    """
    Drops specified columns from a CSV file and saves the result as a new CSV
    without altering the original data types.

    Parameters:
        csv_path (str): Path to the input CSV file.
        columns_to_drop (list of str): List of column names to drop.
    """
    # Load the CSV while preserving original datatypes
    df = pd.read_csv(csv_path, dtype=str).infer_objects()

    # Drop the specified columns if they exist
    df_dropped = df.drop(columns=[col for col in columns_to_drop if col in df.columns])

    # Create output file path
    base, ext = os.path.splitext(os.path.basename(csv_path))
    output_path = os.path.join(os.path.dirname(csv_path), f"{base}_mod.csv")

    # Save to new CSV file without changing data types
    df_dropped.to_csv(output_path, index=False)
    print(f"Modified CSV saved to: {output_path}")


def music_schema(split='',files=[],data_dir='./dataset/music',surfix = '')->tuple[Schema,Dataloader]:
    #TEST = '' if len(split) == 0 else '_'+split
    # A = ')'
    # A = ''
    TRACK = f'track' 
    RECORDING = f'recording' 
    MEDIUM = f'medium'
    ARTIST_CREDIT = f'artist_credit' 
    RELEASE_GROUP = f'release_group' 
    RELEASE = f'release' 
    ARTIST_CREDIT_NAME = f'artist_credit_name' 
    ARTIST = f'artist'
    AREA = f'area'
    PLACE = f'place'
    LABEL = f'label'
    # T_RATINGS = f'title_ratings{TEST}' 
    ref_dict =    {
    (TRACK,'artist_credit'):(ARTIST_CREDIT,'artist_credit'),
     (TRACK,'recording'):(RECORDING,'recording'),
     (RECORDING,'artist_credit'):(ARTIST_CREDIT,'artist_credit'),
     (TRACK,'medium'):(MEDIUM,'medium'),
     (MEDIUM,'release'):(RELEASE,'release'),
     (RELEASE,'artist_credit'):(ARTIST_CREDIT,'artist_credit'),
     (RELEASE,'release_group'):(RELEASE_GROUP,'release_group'),
     (RELEASE_GROUP,'artist_credit'):(ARTIST_CREDIT,'artist_credit'),
     (ARTIST_CREDIT_NAME,'artist_credit'):(ARTIST_CREDIT,'artist_credit'),
     (ARTIST_CREDIT_NAME,'artist'):(ARTIST,'artist'),
     (ARTIST,'area'):(AREA,'area'),
     (PLACE,'area'):(AREA,'area'),
     (LABEL,'area'):(AREA,'area'),
     }
    file = files[0]
    #sim_attrs = get_reduced_spec(file)[1]
    # MUSIC_PATH = '/scratch/c.c2028447/project/entity-resolution/dataset/musicbrainz'
    MUSIC_PATH = data_dir if utils.is_empty(split) or split=='ex' else f'{data_dir}/{split}'
    dup_rel = {TRACK,MEDIUM,RECORDING,RELEASE,RELEASE_GROUP,ARTIST,AREA,PLACE,LABEL,ARTIST_CREDIT}
    path_list = [MUSIC_PATH+f'/{TRACK}{surfix}.csv',MUSIC_PATH+f'/{RECORDING}{surfix}.csv',MUSIC_PATH+f'/{MEDIUM}{surfix}.csv',
                 MUSIC_PATH+f'/{ARTIST_CREDIT}{surfix}.csv',MUSIC_PATH+f'/{RELEASE_GROUP}{surfix}.csv', 
                 MUSIC_PATH+f'/{RELEASE}{surfix}.csv',MUSIC_PATH+f'/{ARTIST_CREDIT_NAME}{surfix}.csv',MUSIC_PATH+f'/{ARTIST}{surfix}.csv',
                 MUSIC_PATH+f'/{AREA}{surfix}.csv',MUSIC_PATH+f'/{PLACE}{surfix}.csv',MUSIC_PATH+f'/{LABEL}{surfix}.csv'
                 ]
    # u = 'u' if uniq else ''
    #print(u,'---------------======================')
    dl_music = Dataloader(name = f'musicbrainz_{split}',path_list=path_list)
    tbls = dl_music.load_data()  
    tbls_dict = {t[0]:(0,t[1]) for t in tbls}
    del tbls 
    dtype_cfg = MUSIC_PATH+f'/domain.yml'
    order = [TRACK,ARTIST_CREDIT,RECORDING,MEDIUM,RELEASE,RELEASE_GROUP,ARTIST_CREDIT_NAME,ARTIST,AREA,PLACE,LABEL]
    music = Schema(id = '2',name =f'musicbrainz_ds_{split}',tbls=tbls_dict,refs=ref_dict,dup_rels=dup_rel,attr_types=utils.load_config(dtype_cfg),order=order,spec_dir=file)
    #music.set_sim_attrs(sim_attrs)
    return music,dl_music


def processing_music():
    TRACK = f'track' 
    RECORDING = f'recording' 
    MEDIUM = f'medium'
    ARTIST_CREDIT = f'artist_credit' 
    RELEASE_GROUP = f'release_group' 
    RELEASE = f'release' 
    ARTIST_CREDIT_NAME = f'artist_credit_name' 
    ARTIST = f'artist'
    AREA = f'area'
    PLACE = f'place'
    LABEL = f'label'
    music_spec = f'./experiment/5-uni/music/music.lp'
    full_dir = f'../../dataset/music-full-origin'
    out_dir =f'../../dataset/music-full'
    music =  music_schema('full',files=[music_spec],data_dir=full_dir)[0]
    comment = ['comment']
    general = ['edits_pending','last_updated']
    medium = ['name']
    artist = ['begin_area','end_area']
    artist_credit_name = ['join_phrase']
    area_place_label = ['begin_date_year','begin_date_month','begin_date_day','end_date_year','end_date_month','end_date_day']
    place = ['comments']
    label = ['label_code']
    dropping_dict = {TRACK:general,RECORDING:general+comment,
                     MEDIUM:medium+general,RELEASE:general+comment, 
                     RELEASE_GROUP:general+comment,
                     ARTIST_CREDIT:[general[0]],
                     ARTIST:general+artist,
                     ARTIST_CREDIT_NAME:artist_credit_name,
                     AREA:area_place_label+general+comment,PLACE:place+area_place_label+general+comment, 
                     LABEL:label+area_place_label+general+comment}
    for r_name,tbl in music.tbls.items():
        df = tbl[1]
        out_file = f'{out_dir}/{r_name}.csv'
        columns = dropping_dict[r_name]
        drop_columns(df,columns=columns,out_dir=out_file)
        
def drop_column(directory,name):
    # Get list of CSV files in the directory
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]

    # Iterate over CSV files in the directory
    for file in csv_files:
        # Read the CSV file
        file_path = os.path.join(directory, file)
        df = pd.read_csv(file_path)
        
        # Check if 'gid' column exists
        if 'gid' in df.columns:
            # Drop the 'gid' column
            df.drop(columns=[name], inplace=True)
            
            # Save the modified DataFrame to a new CSV file
            df.to_csv(file_path, index=False)
            print(f"Removed 'gid' column and saved {file} in {directory}")
        else:
            print(f"'gid' column not found in {file}")      

def sampling_df( nrecords:int, df:DataFrame = None,):
        return df.sample(n=nrecords)

def sample_independents(name,source_dir,out_dir,number):
    file = f'{source_dir}/{name}.csv'
    full = pd.read_csv(file)
    samples = sampling_df(number,full)
    del(full)
    samples.to_csv(f'{out_dir}/{name}.csv',index=False)
    
    
def merge_csv_files(dir1, dir2):
    # Get list of CSV files in both directories
    dir1_files = [f for f in os.listdir(dir1) if f.endswith('.csv')]
    dir2_files = [f for f in os.listdir(dir2) if f.endswith('.csv')]

    # Iterate over CSV files in the first directory
    for file in dir1_files:
        # Check if the file exists in the second directory
        if file in dir2_files:
            # Read CSV files from both directories
            df1 = pd.read_csv(os.path.join(dir1, file))
            df2 = pd.read_csv(os.path.join(dir2, file))
            
            # Merge the CSV files
            merged_df = pd.concat([df1, df2], ignore_index=True)
            
            # Write the merged DataFrame to a new CSV file in the first directory
            merged_file_path = os.path.join(dir1, file)
            merged_df.to_csv(merged_file_path, index=False)
            print(f"Merged and saved {file} to {dir1}")
        else:
            print(f"File {file} not found in {dir2}")


def convert_float_to_integer(directory):
    # Get list of CSV files in the directory
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]

    # Iterate over CSV files in the directory
    for file in csv_files:
        # Read the CSV file
        file_path = os.path.join(directory, file)
        df = pd.read_csv(file_path)

        # Iterate over columns in the DataFrame
        for col in df.columns:
            # Check if the column contains float values
            if df[col].dtype == 'float64':
                # Convert float values to integers
                df[col] = df[col].astype('int64')

        # Save the modified DataFrame to a new CSV file
        df.to_csv(file_path, index=False)
        print(f"Converted floating values to integers and saved {file} in {directory}")



def remove_floats(directory):
    # Get list of CSV files in the directory
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]

    # Iterate over CSV files in the directory
    for file in csv_files:
        # Read the CSV file
        file_path = os.path.join(directory, file)
        df = pd.read_csv(file_path)

        # Iterate over columns in the DataFrame
        for col in df.columns:
            # Check if the column contains numeric values
            if pd.api.types.is_numeric_dtype(df[col]):
                # Convert non-finite values to NaN
                
                df[col] = pd.to_numeric(df[col], errors='coerce')
                # Convert remaining floating-point numbers to integers
                df[col] = df[col].astype(pd.Int64Dtype(), errors='ignore')
                

        # Save the modified DataFrame to a new CSV file
        df.to_csv(file_path, index=False)
        print(f"Removed floating-point values and saved {file} in {directory}")








def modify_csv_column(csv_file_path, column_name):
    # Read the CSV file
    df = pd.read_csv(csv_file_path)

    # Modify the values in the given column
    df[column_name] = df[column_name].apply(lambda x: 1 if x == -1 else x)

    # Get the directory and file name without extension
    directory, file_name = os.path.split(csv_file_path)
    file_name_without_extension = os.path.splitext(file_name)[0]

    # Save the modified DataFrame to a new CSV file with the same name in the same directory
    new_csv_file_path = os.path.join(directory, file_name_without_extension + "_modified.csv")
    df.to_csv(new_csv_file_path, index=False)

    print(f"Modified {column_name} values and saved {file_name} as {file_name_without_extension}_modified.csv in {directory}")




def remove_prefix(directory):
    # Get list of CSV files in the directory
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]

    # Iterate over CSV files in the directory
    for file in csv_files:
        # Read the CSV file
        file_path = os.path.join(directory, file)
        df = pd.read_csv(file_path)

        # Iterate over columns in the DataFrame
        for col in df.columns:
            # Remove the prefixes 'id-' or 'rec-' from column values
            df[col] = df[col].apply(lambda x: x.split('-', 1)[1] if isinstance(x, str) and (x.startswith('id-') or x.startswith('rec-')) else x)

        # Save the modified DataFrame to a new CSV file
        df.to_csv(file_path, index=False)
        print(f"Removed prefixes and saved {file} in {directory}")


def insert_id_prefix_dir(directory):
    # Get list of CSV files in the directory
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]

    # Iterate over CSV files in the directory
    for file in csv_files:
        # Read the CSV file
        file_path = os.path.join(directory, file)
        df = pd.read_csv(file_path)

        # Get the file name without extension
        file_name = os.path.splitext(file)[0]

        # Check if the column named the same as the file name exists
        if file_name in df.columns:
            # Insert 'id-' at the beginning of column values
            df[file_name] = 'id-' + df[file_name].astype(str)

        for col in df.columns:
            # Check if the column contains numeric values
            if pd.api.types.is_numeric_dtype(df[col]):
                # Convert non-finite values to NaN
                
                df[col] = pd.to_numeric(df[col], errors='coerce')
                # Convert remaining floating-point numbers to integers
                df[col] = df[col].astype(pd.Int64Dtype(), errors='ignore')
            df.to_csv(file_path, index=False)
            print(f"Inserted 'id-' prefix and saved {file} in {directory}")
        else:
            print(f"Column named {file_name} not found in {file}")

    
def music_sample(query_path,superset_dir,sampled_dir,existing_dir='',):
    music_spec = f'./experiment/5-uni/music/music.lp'
    sampled_dir = sampled_dir
    full_dir = superset_dir
    existing_dir = existing_dir
    music_full = music_schema(full_dir[0],files=[music_spec],data_dir=full_dir[1])

    # sample clean tuples of relations with 0 in-degree
    # datasources
        # 1 sampled 0 in-degree tuples 
        # 2 existing data from cache
        # 3 other full tables that weren't sampled 
    #  
    prg_trans1 = program_transformer(music_full[0])
    atom_base = prg_trans1.get_atombase(ter=True)
    atom_base_str = ''.join(atom_base)
    #[print(a) for i,a in enumerate(full_ab) if i<2000]
    #[print(a) for i,a in enumerate(ex_ab) if i<2000]
    if not utils.is_empty(existing_dir):
        music_ex = music_schema('ex',files=[music_spec],data_dir=existing_dir,surfix='_d')
        prg_trans2 = program_transformer(music_ex[0])
        ex_ab = prg_trans2.get_atombase(ter=True)
        atom_base_str = atom_base_str + ''.join(ex_ab)
        #print(atom_base)
    # query_path = "./music/sample-clean2.lp"
    # query_path = "./music/down-sampling.lp"
    del atom_base
    ctrl = Control()
    ctrl.load(query_path)
    ctrl.add('base',[],atom_base_str)
    ctrl.ground([('base', [])])
    
    sm_facts = []
    with ctrl.solve(yield_=True) as solution_iterator:
        for model in solution_iterator:
            sm_facts = [str(a) for a in model.symbols(atoms=True) if a.name.endswith('_')]
            break

    #with ctrl.solve(yield_=True) as models:
    # [print(a) for a in sm_facts]
    # [print(a) for a in sm_facts]
    music_full[1].atom2pd(sm_facts,'',outdir=sampled_dir)


def insert_id_prefix(csv_file_path, column_names):
    # Read the CSV file
    df = pd.read_csv(csv_file_path)

    # Iterate over the columns in the DataFrame
    for col in df.columns:
        # Check if the column name is in the given list of column names
        if col in column_names:
            # Insert 'id-' at the beginning of the column values
            df[col] = 'id-' + df[col].astype(str)
                    # Check if the column contains numeric values
        if pd.api.types.is_numeric_dtype(df[col]):
            # Convert non-finite values to NaN
            
            df[col] = pd.to_numeric(df[col], errors='coerce')
            # Convert remaining floating-point numbers to integers
            df[col] = df[col].astype(pd.Int64Dtype(), errors='ignore')
    
    # Get the directory and file name without extension
    directory, file_name = os.path.split(csv_file_path)
    file_name_without_extension = os.path.splitext(file_name)[0]

    # Save the modified DataFrame to a new CSV file with the same name in the same directory
    new_csv_file_path = os.path.join(directory, file_name_without_extension + "_modified.csv")
    df.to_csv(new_csv_file_path, index=False)

    print(f"Inserted 'id-' prefix and saved {file_name} as {file_name_without_extension}_modified.csv in {directory}")


def drop_gid():
    pass
    
def add_artist_credit_name (clean_dir,dup_dir,out_dir,split=''):
  #clean_dir =f'../dataset/m10+4'
  #dup_dir = f'./dataset/music'
  #out_dir = f'./dataset/music/m10+4'
  music_dup = music_schema(split,files=[music_spec],data_dir=dup_dir,surfix='_d')
  music_ex = music_schema(split+'_',files=[music_spec],data_dir=clean_dir)
  prg_trans1 = program_transformer(music_dup[0])
  dup_ab = prg_trans1.get_atombase(ter=True)
  prg_trans2 = program_transformer(music_ex[0])
  ex_ab = prg_trans2.get_atombase(ter=True)
  atom_base = ''.join(dup_ab) + ''.join(ex_ab)
  #print(atom_base)
  query_path = "./music/add_ac_name.lp"
  ctrl = Control()
  ctrl.load(query_path)
  ctrl.add('base',[],atom_base)
  ctrl.ground([('base', [])])
  # del atom_base
  sm_facts = []
  with ctrl.solve(yield_=True) as solution_iterator:
    for model in solution_iterator:
        sm_facts = [str(a) for a in model.symbols(atoms=True) if a.name.endswith('_')]
        print(sm_facts)
        break
  music_ex[1].atom2pd(sm_facts,'',outdir=out_dir)
  
def process_id_remove(schema:Schema,out_dir):
    # schema = music_schema(ver)[0]
    # ids = schema.tbls.keys()
    for k, v in schema.tbls.items():
        for c in v[1].columns:
            if c == k:
                print(c,k)
                v[1][c] = v[1][c].str.replace('id-','')
                v[1][c] = v[1][c].str.replace('rec-','')
                v[1][c] = v[1][c].str.replace('-dup-','/dup/')
                print(v[1][c])
        v[1].to_csv(f'{out_dir}/{k}_.csv', index=False)
        
        
import re
import csv
import os

def process_log_file(log_file_path, output_dir, setup:str = ''):
    # Ensure the output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Patterns to search for
    eq_size_pattern = re.compile(r'\*  Eq size \((\d+)\):\s*(\d+)')
    violation_size_pattern = re.compile(r'\* Violation size \((\d+)\):\s*(\d+)')
    results_pattern = re.compile(r'Results \[OVERALL\].*?Precision = ([0-9.]+).*?Recall = ([0-9.]+).*?F1 = ([0-9.]+)')
    results_pattern = re.compile(r'Results \[OVERALL\].*?Precision = ([0-9.]+).*?Recall = ([0-9.]+).*?F1 = ([0-9.]+)')

    eq_size_data = {}
    results_data = []

    with open(log_file_path, 'r') as log_file:
        for line in log_file:
            eq_size_match = eq_size_pattern.search(line)
            violation_size_match = violation_size_pattern.search(line)
            
            if eq_size_match:
                i = int(eq_size_match.group(1))
                eq_size = int(eq_size_match.group(2))
                if i not in eq_size_data:
                    eq_size_data[i] = {'eqsize': eq_size, 'viosize': None}
                else:
                    eq_size_data[i]['eqsize'] = eq_size

            if violation_size_match:
                i = int(violation_size_match.group(1))
                viosize = int(violation_size_match.group(2))
                if i not in eq_size_data:
                    eq_size_data[i] = {'eqsize': None, 'viosize': viosize}
                else:
                    eq_size_data[i]['viosize'] = viosize

            results_match = results_pattern.search(line)
            if results_match:
                precision = float(results_match.group(1))
                recall = float(results_match.group(2))
                f1 = float(results_match.group(3))
                id = len(results_data) + 1  # ID is just the index of the occurrence
                results_data.append((id, f1, precision, recall))
    
    # Write eq_size_data to CSV
    eq_size_csv_path = os.path.join(output_dir, f'eq_size_data_{setup}.csv')
    with open(eq_size_csv_path, 'w', newline='') as eq_size_csv:
        writer = csv.writer(eq_size_csv)
        writer.writerow(['id', 'eqsize', 'viosize'])
        for i, sizes in sorted(eq_size_data.items()):
            writer.writerow([i, sizes['eqsize'], sizes['viosize']])
    
    # Write results_data to CSV
    results_csv_path = os.path.join(output_dir, f'results_data_{setup}.csv')
    print(results_csv_path)
    with open(results_csv_path, 'w', newline='') as results_csv:
        writer = csv.writer(results_csv)
        writer.writerow(['id', 'F1', 'P', 'R'])
        writer.writerows(results_data)


import re
import csv

def extract_metrics_from_log(log_file_path, output_csv_path):
    # Define the regular expression pattern
    pattern = r'INFO \[eval\] ============== Results \[(?P<dataset>\w+)(?P<index>\d+)\] \| Precision = (?P<precision>[\d.]+) \| Recall = (?P<recall>[\d.]+) \| F1 = (?P<f1>[\d.]+) =============='
    
    # Initialize a list to store the extracted data
    data = []
    
    # Open the log file and search for the pattern
    with open(log_file_path, 'r') as file:
        for line in file:
            match = re.search(pattern, line)
            if match:
                # Extract the data and append to the list
                extracted_data = match.groupdict()
                data.append(extracted_data)
                print(f"Match found: {extracted_data}")
    # Write the data to a CSV file
    with open(output_csv_path, 'w', newline='') as csvfile:
        fieldnames = ['dataset', 'index', 'precision', 'recall', 'f1']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Write the header
        writer.writeheader()
        
        # Write the rows
        for row in data:
            writer.writerow(row)

def get_clean_file(file_path):
    # Read the CSV file into a DataFrame
    df = pd.read_csv(file_path)
    
    # Extract the file name without the suffix
    file_name = os.path.splitext(os.path.basename(file_path))[0]
    
    # Check if the column exists
    if file_name in df.columns:
        # Filter the rows where the column value starts with 'id-'
        filtered_df = df[df[file_name].str.startswith('id-', na=False)]
        
        # Create the new file name
        new_file_path = os.path.join(os.path.dirname(file_path), f"{file_name}-c.csv")
        
        # Save the resulting DataFrame to a new CSV file
        filtered_df.to_csv(new_file_path, index=False)
        print(f"Filtered data saved to {new_file_path}")
    else:
        print(f"Column '{file_name}' not found in the CSV file")
# Example usage:
# process_log_file('path/to/logfile.log', 'path/to/output/directory')



def add_tid_column_to_csvs(directory: str):
    # Initialize a counter for unique IDs
    unique_id = 1
    
    # Iterate over all files in the directory
    for filename in os.listdir(directory):
        # Check if the file is a CSV file
        if filename.endswith('.csv'):
            file_path = os.path.join(directory, filename)
            
            # Read the CSV file into a DataFrame
            df = pd.read_csv(file_path)
            
            # Add the tid column as the first column with unique IDs
            df.insert(0, 'tid', range(unique_id, unique_id + len(df)))
            
            # Update the unique_id for the next file
            unique_id += len(df)
            
            # Define the new filename with an underscore
            new_filename = filename.replace('.csv', '_.csv')
            new_file_path = os.path.join(directory, new_filename)
            
            # Save the modified DataFrame to the new CSV file
            df.to_csv(new_file_path, index=False, sep=",", encoding="utf-8")
            


def add_global_sequential_tid_to_csvs(directory):
    tid_counter = 1  # Start tid from 1

    # Include both .csv and .tsv files
    data_files = sorted(f for f in os.listdir(directory) if f.endswith(".csv") or f.endswith(".tsv"))

    for filename in data_files:
        file_path = os.path.join(directory, filename)

        # Determine the correct delimiter
        delimiter = '\t' if filename.endswith('.tsv') else ','

        # Read the file with all values as strings to preserve them
        df = pd.read_csv(file_path, dtype=str, keep_default_na=False, sep=delimiter)

        # Generate globally unique sequential tids
        tids = list(range(tid_counter, tid_counter + len(df)))
        tid_counter += len(df)

        # Insert 'tid' as the first column
        df.insert(0, 'tid', tids)

        # Create new filename with '-mod' suffix
        base_name, ext = os.path.splitext(filename)
        new_file_name = f"{base_name}-mod{ext}"
        new_path = os.path.join(directory, new_file_name)

        # Save modified file using the appropriate delimiter
        df.to_csv(new_path, index=False, sep=delimiter)

        print(f"Processed: {filename} → {new_file_name}")




def store_2d_list_to_csv(data: list[list], out_dir: str, filename: str):
    # Ensure the output directory exists
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)
    
    data_cp = []
    for tup in data:
        if [tup[0],tup[1],tup[4],tup[5],tup[2],tup[3]] not in data_cp:
            data_cp.append(tup)
    # Construct the full file path
    file_path = os.path.join(out_dir, filename)
    
    # Define the column names for the DataFrame
    columns = ['rname', 'attr_pair', 'tid1', 'p1', 'tid2', 'p2']
    
    # Create a DataFrame from the 2D list
    df = pd.DataFrame(data_cp, columns=columns)
    
    # Write the DataFrame to a CSV file
    df.to_csv(file_path, index=False, sep=",", encoding='utf-8')
    
    
def get_active_w_probs(dir:str) -> set[str]:
    # create actives facts
    # for each pair, seed a probability as integer, create a fact p(x,y,r,p)
    pass

# Example usage:
# data = [
#     ["relation1", "attribute1", 1, 1, 2, 1],
#     ["relation2", "attribute2", 3, 2, 4, 2],
#     ["relation3", "attribute3", 5, 3, 6, 3]
# ]
# store_2d_list_to_csv(data, '/path/to/your/directory', 'output.csv')

def get_cell_gt(query_path,schema,output_dir ='',):
    # existing_dir = existing_dir
    #music_full = music_schema(full_dir[0],files=[music_spec],data_dir=full_dir[1])

    # sample clean tuples of relations with 0 in-degree
    # datasources
        # 1 sampled 0 in-degree tuples 
        # 2 existing data from cache
        # 3 other full tables that weren't sampled 
    #  
    prg_trans1 = program_transformer(schema[0])
    atom_base = prg_trans1.get_atombase(ter=True)
    # [print(a) for a in atom_base]
    atom_base_str = ''.join(atom_base)

    del atom_base
    ctrl = Control()
    ctrl.load(query_path)
    ctrl.add('base',[],atom_base_str)
    ctx = contextc_.ERContext(ter=True)
    ctrl.ground([('base', [])],context=ctx)
    sm_facts = []
    with ctrl.solve(yield_=True) as solution_iterator:
        for model in solution_iterator:
            sm_facts = [ [str(a) for a in atom.arguments] for atom in model.symbols(atoms=True) if atom.name == 'eqv']
            print(len(sm_facts))
            break
    #with ctrl.solve(yield_=True) as models:
    # [print(a) for a in sm_facts]
    # [print(a) for a in sm_facts]
    # schema[1].atom2pd(sm_facts,'',outdir=output_dir)
    #print(len(sm_facts))
    store_2d_list_to_csv(sm_facts,out_dir=output_dir,filename='music-local-gt.csv')
    
    
def get_eqs_diff(schema_name:str, opt_name:str, dir:str):
    prefix = f'{schema_name}-{opt_name}'
    files =  utils.list_files_with_prefix(prefix=prefix,directory=dir)
    collection = [set(utils.load_cache(f)) for f in files]
    diff = utils.get_collection_diff(collection)
    return diff


def retrieve_from_union(schema_name:str, opt_name:str, dir:str, merge:list[str]):
    prefix = f'{schema_name}-{opt_name}'
    files =  utils.list_files_with_prefix(prefix=prefix,directory=dir)
    collection = [set(utils.load_cache(f)) for f in files]
    union = set()
    for s in collection:
        union = union.union(s)
    return [a for a in union if True in [m in a for m in merge]]

def retrieve_from_intersect(schema_name:str, opt_name:str, dir:str, merge:str):
    prefix = f'{schema_name}-{opt_name}'
    files =  utils.list_files_with_prefix(prefix=prefix,directory=dir)
    collection = [set(utils.load_cache(f)) for f in files]
    interesect = collection[0]
    for s in collection[1:]:
        interesect = interesect.intersection(s)
    return [a for a in interesect if True in [m in a for m in merge]]

def intersect_diff(schema_name:str, opt_name:str, dir:str, arity = 3):
    prefix = f'{schema_name}-{opt_name}'
    files =  utils.list_files_with_prefix(prefix=prefix,directory=dir)
    collection = [set(utils.load_cache(f)) for f in files]
    interesect = collection[0]
    opt_name_map = {"maxcard":"maxe-c","minvio":"minv-c","minvios":"minv-s","maxsol":"maxe-s","maxs":"maxs-c","minsvio":"minvp-c","maxss":"maxs-s","minsvios":"minvp-s"}
    log_dir = f'./log/alt-opt/{schema_name}/{opt_name_map[opt_name]}'
    for s in collection[1:]:
        interesect = interesect.intersection(s)
    for i, s in enumerate(collection):
        diff  = s.difference(interesect)
        diff = {tuple(trans_utils.extract_arguments(a)) for a in diff}
        if arity == 3:
            vis_eq_classes(eqs=diff,name = f"{log_dir}/{schema_name}-{opt_name_map[opt_name]}{str(i)}")
        else:
            _vis_eq_classes(eqs=diff,name = f"{log_dir}/{schema_name}-{opt_name_map[opt_name]}{str(i)}")
            
def union_pair_diff(schema_name:str, opt_names:tuple[str,str], dir:str, arity = 3):
    prefix1 = f'{schema_name}-{opt_names[0]}'
    opt_name_map = {"maxcard":"maxe-c","minvio":"minv-c","minvios":"minv-s","maxsol":"maxe-s","maxs":"maxs-c","minsvio":"minvp-c","maxss":"maxs-s","minsvios":"minvp-s"}
    files1 =  utils.list_files_with_prefix(prefix=prefix1,directory=dir)
    collection1 = [set(utils.load_cache(f)) for f in files1]
    union1 = set()
    for i,s in enumerate(collection1):
        _s = {tuple(trans_utils.extract_arguments(a)[0:3]) for a in s}
        print(f'{opt_name_map[opt_names[0]]} length of indv_{str(i)}: {str(len(_s))}')
        union1 = union1.union(s)
    
    prefix2 = f'{schema_name}-{opt_names[1]}'
    files2 =  utils.list_files_with_prefix(prefix=prefix2,directory=dir)
    collection2 = [set(utils.load_cache(f)) for f in files2]
    union2 = set()
    for i,s in enumerate(collection2):
        union2 = union2.union(s)
        _s = {tuple(trans_utils.extract_arguments(a)[0:3]) for a in s}
        print(f'{opt_name_map[opt_names[0]]} length of indv_{str(i)}: {str(len(_s))}')
        #print(f'{opt_name_map[opt_names[1]]} length of indv_{str(i)}: {str(len(s))}')
    union1 = {tuple(trans_utils.extract_arguments(a)[0:3]) for a in union1}
    union2 = {tuple(trans_utils.extract_arguments(a)[0:3]) for a in union2}
    
    diff1 = union1.difference(union2)
    diff2=  union2.difference(union1)
    print(f'{opt_name_map[opt_names[0]]} length of union: {str(len(union1))}')
    print(f'{opt_name_map[opt_names[1]]} length of union: {str(len(union2))}')
    log_dir = f'./log/alt-opt/{schema_name}/'
    vis_eq_classes(eqs=diff1,name = f"{log_dir}/{schema_name}-{opt_name_map[opt_names[0]]}-diff-{opt_name_map[opt_names[1]]}")
    vis_eq_classes(eqs=diff2,name = f"{log_dir}/{schema_name}-{opt_name_map[opt_names[1]]}-diff-{opt_name_map[opt_names[0]]}")

def intersect_pair_diff(schema_name:str, opt_names:tuple[str,str], dir:str):
    prefix1 = f'{schema_name}-{opt_names[0]}'
    opt_name_map = {"maxcard":"maxe-c","minvio":"minv-c","minvios":"minv-s","maxsol":"maxe-s","maxs":"maxs-c","minsvio":"minvp-c","maxss":"maxs-s","minsvios":"minvp-s"}
    files1 =  utils.list_files_with_prefix(prefix=prefix1,directory=dir)
    collection1 = [set(utils.load_cache(f)) for f in files1]
    intersect1 = collection1[0]
    
    for s in collection1[1:]:
        intersect1 = intersect1.intersection(s)
    
    prefix2 = f'{schema_name}-{opt_names[1]}'
    files2 =  utils.list_files_with_prefix(prefix=prefix2,directory=dir)
    collection2 = [set(utils.load_cache(f)) for f in files2]
    intersect2 = collection2[0]
    for s in collection2[1:]:
        intersect2 = intersect2.intersection(s)
    intersect1 = {tuple(trans_utils.extract_arguments(a)[0:3]) for a in intersect1}
    intersect2 = {tuple(trans_utils.extract_arguments(a)[0:3]) for a in intersect2}
    print(f'{opt_name_map[opt_names[0]]} length of intersect: {str(len(intersect1))}')
    print(f'{opt_name_map[opt_names[1]]} length of intersect: {str(len(intersect2))}')
    diff1 = intersect1.difference(intersect2)
    diff2=  intersect2.difference(intersect1)
    log_dir = f'./log/alt-opt/{schema_name}/'
    vis_eq_classes(eqs=diff1,name = f"{log_dir}/{schema_name}-{opt_name_map[opt_names[0]]}-intersectdiff-{opt_name_map[opt_names[1]]}")
    vis_eq_classes(eqs=diff2,name = f"{log_dir}/{schema_name}-{opt_name_map[opt_names[1]]}-intersectdiff-{opt_name_map[opt_names[0]]}")
   
# Function to generate a consistent color based on an integer
def int_to_color(value):
    hash_object = hashlib.md5(str(value).encode())  # Hash the integer type
    return f"#{hash_object.hexdigest()[:6]}"        # Use the first 6 characters for a hex color 

def vis_eq_classes(eqs:set[tuple[str,str,str]],name):
    # Create a PyVis network
    net = Network(height="750px", width="100%", notebook=True)
    # print(eqs.pop())
    # Add nodes and edges
    for id1, id2, rel_id in eqs:
        
        id1 = id1.replace('"','')
        id2 = id2.replace('"','')
        id1 = f"{id1}-{str(rel_id)}"
        id2 = f"{id2}-{str(rel_id)}"
        color = int_to_color(rel_id)
        net.add_node(id1, label=id1, color=color)
        net.add_node(id2, label=id2, color=color)
        net.add_edge(id1, id2)

    # Enable physics for better layout
    net.show_buttons(filter_=['physics'])  # Adds a UI to adjust physics settings
    net.show(f"{name}.html")  # Opens in browser
    
    
def _vis_eq_classes(eqs:set[tuple[str,str,str]],name):
    # Create a PyVis network
    net = Network(height="750px", width="100%", notebook=True)

    # Add nodes and edges
    for id1, id2, rel_id, et in eqs:
        # print(et)
        id1 = id1.replace('"','')
        id2 = id2.replace('"','')
        id1 = f"{id1}-{str(rel_id)}"
        id2 = f"{id2}-{str(rel_id)}"
        et = 'blue' if et == '0' else 'red'
        print(et)
        color = int_to_color(rel_id)
        net.add_node(id1, label=id1, color=color)
        net.add_node(id2, label=id2, color=color)
        if not id1== id2:
            net.add_edge(id1, id2,color=et)


    # Enable physics for better layout
    net.show_buttons(filter_=['physics'])  # Adds a UI to adjust physics settings
    net.show(f"{name}.html")  # Opens in browser
    

def drop_rows_with_id_prefix(csv_path):
    # Read the CSV file without altering data types
    df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)

    # Filter out rows where 'id' starts with 'id-'
    filtered_df = df[~df['id'].str.startswith('id-')]

    # Create new filename
    dir_name, file_name = os.path.split(csv_path)
    base_name, ext = os.path.splitext(file_name)
    new_file_name = f"{base_name}-mod{ext}"
    new_path = os.path.join(dir_name, new_file_name)

    # Save to new file
    filtered_df.to_csv(new_path, index=False)

    print(f"Modified file saved to: {new_path}")


def find_difference_between_csv_sets(input_dir, file_a, file_b, column_a, column_b1, column_b2):
    """
    Reads two CSV files from the input directory and computes the set difference
    between a specified column in file A and two columns in file B.

    Parameters:
        input_dir (str): Directory path where both CSV files are located.
        file_a (str): Filename of the first CSV file (A).
        file_b (str): Filename of the second CSV file (B).
        column_a (str): Column name in file A to create the first set.
        column_b1 (str): First column name in file B to include in the second set.
        column_b2 (str): Second column name in file B to include in the second set.

    Returns:
        set: Values present in A[column_a] but not in B[column_b1] or B[column_b2].
    """
    path_a = os.path.join(input_dir, file_a)
    path_b = os.path.join(input_dir, file_b)

    # Load CSVs
    df_a = pd.read_csv(path_a)
    df_b = pd.read_csv(path_b)

    # Create sets from columns
    set_a = set(df_a[column_a].dropna().unique())
    set_b = set(df_b[column_b1].dropna().unique()) | set(df_b[column_b2].dropna().unique())
    print(len(set_a))
    print(len(set_b))
    # Compute and return the difference
    return set_b - set_a 

# Example usage:
# add_tid_column_to_csvs('/path/to/your/directory')

def remove_rows_matching_rec_prefix(csv_path, column_name):
    """
    Processes a CSV file and removes rows based on matching values with a 'rec-' prefix.

    For each value in the specified column that starts with 'rec-', it records the suffix.
    Then, it removes any row where that column starts with the recorded suffix.

    The modified DataFrame is saved as {original_filename}_mod.csv in the same directory.

    Parameters:
        csv_path (str): Full path to the input CSV file.
        column_name (str): Column name to analyze and filter rows.
    """
    # Load CSV
    df = pd.read_csv(csv_path)

    # Identify values starting with 'rec-' and extract suffixes
    rec_values = df[column_name].dropna()
    suffixes = {val[4:] for val in rec_values if isinstance(val, str) and val.startswith('rec-')}

    # Filter out rows where the column value starts with any of the suffixes
    def should_remove(val):
        return any(isinstance(val, str) and val.startswith(suffix) for suffix in suffixes)

    mask = df[column_name].apply(should_remove)
    df_filtered = df[~mask]

    # Save the modified CSV
    base, ext = os.path.splitext(os.path.basename(csv_path))
    output_path = os.path.join(os.path.dirname(csv_path), f"{base}_mod.csv")
    df_filtered.to_csv(output_path, index=False)
    print(f"Modified file saved to: {output_path}")



def delete_rows_with_value(csv_path, columns, target_value):
    """
    Deletes rows from a CSV where any of the specified columns contains the target value.
    Overwrites the original CSV file with the filtered result.

    Parameters:
        csv_path (str): Path to the input CSV file.
        columns (list of str): List of column names to search in.
        target_value (str): Value to match for row deletion.
    """
    # Load the CSV (preserve original types as much as possible)
    df = pd.read_csv(csv_path, dtype=str).infer_objects()

    # Ensure only valid columns are considered
    valid_columns = [col for col in columns if col in df.columns]

    if not valid_columns:
        print("None of the specified columns exist in the file.")
        return

    # Filter rows: keep rows where none of the specified columns equal the target value
    mask = ~df[valid_columns].apply(lambda row: row.astype(str).eq(str(target_value)).any(), axis=1)
    df_filtered = df[mask]

    # Overwrite the original CSV
    df_filtered.to_csv(csv_path, index=False)
    print(f"Updated CSV file saved (overwritten): {csv_path}")
    
    

def update_csv_rows_by_id(file_a_path, file_b_path, id_column, columns_to_update):
    # Load the CSV files
    df_a = pd.read_csv(file_a_path)
    df_b = pd.read_csv(file_b_path)

    # Convert df_b to a dictionary for quick lookup by id
    df_b_indexed = df_b.set_index(id_column)

    # Iterate through each row in df_a and update values
    for i, row in df_a.iterrows():
        row_id = row[id_column]
        if row_id in df_b_indexed.index:
            for col in columns_to_update:
                if col in df_a.columns and col in df_b.columns:
                    df_a.at[i, col] = df_b_indexed.at[row_id, col]

    # Save to new file with '_updated' prefix
    base_dir = os.path.dirname(file_a_path)
    base_name = os.path.basename(file_a_path)
    new_file_name = os.path.join(base_dir, f"_updated_{base_name}")
    df_a.to_csv(new_file_name, index=False)
    print(f"Updated file saved as: {new_file_name}")


# Example usage:
# latex_table = csv_to_latex_table('/home/zhiliangxiang/Academic/project/lace-asp/ERA/src/opt-cad.csv')
# print(latex_table)

if __name__ == "__main__":
    base_dir = './mallegan-results'
    music_path = [f'{base_dir}/music/{a}-{a}-match.csv' for a in ['area','artist','artist_credit','label','medium','place','recording','release','release_group','track']]
    music_corr_path = [f'{base_dir}/music-corr/{a}-{a}-match.csv' for a in ['area','artist','artist_credit','label','medium','place','recording','release','release_group','track']]
    music_cell_path = [f'{base_dir}/mucc/{a}-{a}-match.csv' for a in ['area','artist','artist_credit','label','medium','place','recording','release','release_group','track']]

    pokemon_path = [f'{base_dir}/pokemon/{a}-{a}-match.csv' for a in ['ability','item','move','pokemon','species']]
    imdb_path = [f'{base_dir}/imdb/{a}-{a}-match.csv' for a in ['title_basics','name_basics']]
    dblp_path = [f'{base_dir}/dblp-acm-match.csv']
    cora_path = [f'{base_dir}/cora-cora-match.csv']
    #out_dir =f'./dataset/music/'
    dir2 = './dataset/music/10'
    music_spec = f'./experiment/5-uni/music/music-plus.lp'
    out_dir =f'../dataset/m10+4/id-processed'
    atom_dir = f'./music/sample/2c2d/'
    query_dir = f'./music/cell-tid.lp'
    mu_dir = f'./dataset/music/m10+4'
    superset_dir = [('id-processed','../dataset/m10+4'),('m10+3','../dataset'),('m10+2','../dataset')]
    sampled_dir = ['../dataset/m10+1','../dataset/m10+2','../dataset/m10+3',]
    dup_dirs = ['./dataset/music/m10+1', './dataset/music/m10+2','./dataset/music/m10+3',]
    query_dirs = [f'./music/sample-clean3.lp',f'./music/sample-clean2.lp',f'./music/sample-clean1.lp']
    # add_artist_credit_name(f'../dataset','./dataset/music',dup_dirs[0],split='m10+1')
    #for i,d in enumerate(sampled_dir):
        #remove_floats(dup_dirs[i])
        #modify_csv_column(f'{dup_dirs[i]}/release.csv','quality')
    # s = get_schema(f'music',spec_dir=music_spec,data_dir='../dataset',split=f'50-cell')
    #process_id_remove(s[0],sampled_dir[0])
    #remove_floats(sampled_dir[0])
    #for i,d in enumerate(sampled_dir[1:]):
    #schema = get_schema(f'music',spec_dir=music_spec,split=f'50-cell')
        #process_id_remove(schema[0],d)
        #remove_floats(d)
    #for i in range(len(query_dirs)):
     #   music_sample(superset_dir=superset_dir[i],sampled_dir=sampled_dir[i],query_path=query_dirs[i])
    #clean_dir = './dataset/pokemon/50'
    # drop_columns(pd.read_csv(f'{clean_dir}/place.csv'),columns=['gid'],out_dir=f'{clean_dir}/place.csv')
    # add_tid_column_to_csvs(clean_dir)
    #csv_file_path = './dataset/music/50-cell/no-tid/artist_credit-dup-new.csv'
    # drop_rows_with_id_prefix(csv_file_path)
    #add_global_sequential_tid_to_csvs(clean_dir)
    #get_cell_gt(query_path= query_dir,schema=schema,output_dir=clean_dir)
    #get_clean_file(f'{clean_dir}/release_group.csv')
    #remove_floats(clean_dir)
    # remove_floats(clean_dir)
    # eqs = {tuple(trans_utils.extract_arguments(a)) for a in get_eqs_diff('dblp','minvio', f'./cache/opt-model')}
    # eqs = {tuple(trans_utils.extract_arguments(a)) for a in get_eqs_diff('dblp','minvio', f'./cache/opt-model')}
    # data = 'dblp'
    # opt = 'maxs'
    # dir = f'./cache/opt-model/{data}-{opt}-0.pkl'
    # eqs = {tuple(trans_utils.extract_arguments(a)) for a in  utils.load_cache(dir)}
    # s_vis_eq_classes(eqs, f'./log/alt-opt/{data}/maxs-c/maxs-c0')
    # intersect_diff('music-corr','maxs', f'./cache/opt-model',arity=4)
    # intersect_pair_diff('music-corr',('maxcard','maxs'),f'./cache/opt-model')
    # [print(a) for a in get_eqs_diff('music-corr','minsvio', f'./cache/opt-model')]
    # acs = ['"id-2448418","id-256891"', '"id-10729","id-2448418"', '"id-10729","id-256891"']
    # print('=========== In Union ============')
    # [print(a) for a in retrieve_from_union('music-corr','maxcard', f'./cache/opt-model',acs)]
    # print('=========== In Union ============')
    
    # print('=========== In Intersection ============')
    # [print(a) for a in retrieve_from_intersect('music-corr','maxcard', f'./cache/opt-model',acs)]
    # print('=========== In Intersection ============')
    
    # remove_prefix('./dataset/music/10/gid')
    # s[1].atom2pd
    # merge_csv_files(dup_dirs[2],dir2)
    #insert_id_prefix(out_dir)
    #insert_id_prefix('./dataset/music/m10+4/artist_credit_name_d.csv',['artist_credit','artist'])
    process_log_file('./log/local/minvpc/poke/poke-minvpc-ter-e50-t.log', './log/local/minvpc/poke/csv','poke-minvpc-ter-e50-t')

    # extract_metrics_from_log('./log/local/maxsol/muc-maxes-heur-ter-lbl-e50.log', './log/local/music-corr/maxcard/muc-wo-local-maxec-heur-enum2222.csv')
    input_dir = './dataset/music/50-cell'
    table_list = ['track','release_group','area','label','recording']
    file_a = './dataset/music/50-cell/track.csv'
    file_b = './dataset/music/50-cell/track.csv'
    column_a = 'place'
    column_b1 = '1'
    column_b2 = '2'
    # for f in table_list:
    #     a_path = f'./dataset/music/50-cell/{f}.csv'
    #     b_path = f'./dataset/music/50-corr/{f}.csv'
    #     update_csv_rows_by_id(file_a_path=a_path,file_b_path=b_path,columns_to_update=['name'],id_column=f)
    # dif = find_difference_between_csv_sets(input_dir, file_a, file_b, column_a, column_b1, column_b2)
    # for d in dif:
    #     delete_rows_with_value(columns=[column_b1,column_b2], csv_path=f'{input_dir}/{file_b}',target_value=d)
    # remove_rows_matching_rec_prefix('./dataset/imdb/corr/title_akas-corr.csv','id')
    # drop_columns_from_csv('./dataset/imdb/corr/title_akas.csv',['id'])
    # add_global_sequential_tid_to_csvs('./dataset/music/50')
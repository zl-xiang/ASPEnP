import sqlite3
import pandas as pd


def conn_db(db_dir):
    conn = sqlite3.connect(db_dir)
    cur = conn.cursor() 
    
    tbl_names = cur.execute('SELECT tbl_name FROM sqlite_master').fetchall()
    tbl_names = {n[0] for n in tbl_names}
    use_cols = {'title_basics':['tconst', 'titleType', 'primaryTitle', 'originalTitle', 'isAdult', 'startYear', 'genres'],
                'title_akas':['titleId', 'ordering', 'title', 'region', 'isOriginalTitle'],
                'title_principals':['tconst', 'ordering', 'nconst', 'category'],
                'title_ratings':["tconst",  "averageRating" , "numVotes"],
                'name_basics':["nconst", "primaryName","primaryProfession"]}
    # print(tbl_names)
    for t in tbl_names:
        print(t)
        if t in use_cols:
            db_df = pd.read_sql_query(f"SELECT {','.join(use_cols[t])} FROM {t}",conn)
        else:
            db_df = pd.read_sql_query(f"SELECT * FROM {t}",conn)
        db_df.to_csv(f"dataset/imdb/{t}.csv",index=False)
    #print(cur.execute("SELECT * FROM name_ans").fetchall())
    # print(cur.execute("SELECT * FROM name_basics where nconst='nm21969741'").fetchall())
    # print(cur.execute("SELECT * FROM name_basics where nconst='nm0001995'").fetchall())
    # print(cur.execute("SELECT tconst FROM title_basics").fetchall())
    #print(cur.execute('SELECT COUNT(*) FROM title_basics').fetchall())
    #print(cur.execute('SELECT COUNT(*) FROM title_akas').fetchall())
    #print(cur.execute('SELECT COUNT(*) FROM title_principals').fetchall())
    #print(cur.execute('SELECT COUNT(*) FROM title_ratings').fetchall())
    #print(cur.execute('SELECT COUNT(*) FROM name_basics').fetchall())

    # conn.commit()
    cur.close()
    
def file_compare(f1,f2):
    
    with open(f1) as file_1:
        file_1_text = file_1.readlines()
 
    with open(f2) as file_2:
        file_2_text = file_2.readlines()
    
    f1_len = len(file_1_text)
    f2_len = len(file_2_text)
    
    count=abs(f1_len-f2_len)
    print(count)
    if f1_len>f2_len:
        temp = file_1_text
        file_2_text =file_1_text
        file_1_text = temp
    diff = list()
    for i,line in enumerate(file_1_text):
        if not line == file_2_text[i]:
            count+=1
            diff.append(line+"******"+file_2_text[i])
    return count,diff


if __name__ == "__main__":
    def stats():
        pool = ["100","200","300","400","500"]
        for n in range(len(pool)):
            for m in range(n+1):
                if pool[n]!=pool[m]:
                    a = file_compare(f"/Volumes/Untitled/data/arseBurger/Academic/PhD/entity-resolution/dataset/TFACC/{pool[n]}_thousand/location_all.txt",f"/Volumes/Untitled/data/arseBurger/Academic/PhD/entity-resolution/dataset/TFACC/{pool[m]}_thousand/location_all.txt")
                    print(pool[n],"-",pool[m],":",a[0])
    # conn_db('movie_imdb.db')
    conn_db('small_movie_imdb_ans.db')
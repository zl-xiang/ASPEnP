import pandas as pd

def csv_to_latex_tables(csv_file):
    # Load the CSV file
    df = pd.read_csv(csv_file, header=None)

    # Define the columns
    columns = ['dataset', 'opt', 'enum', 'method', 'f', 'p', 'r', 'time(s)', 'tg(s)', 'ts(s)']

    # Initialize variables
    tables = []
    current_table = []
    current_dataset = ""

    for index, row in df.iterrows():
        if row[0] == 'dataset':
            if current_table:
                tables.append(current_table)
                current_table = []
            current_table.append(columns)
        else:
            dataset = row[0] if pd.notna(row[0]) else ""
            opt = row[1] if pd.notna(row[1]) else ""
            enum = row[2] if pd.notna(row[2]) else ""
            method = row[3] if pd.notna(row[3]) else ""
            f = row[4] if pd.notna(row[4]) else ""
            p = row[5] if pd.notna(row[5]) else ""
            r = row[6] if pd.notna(row[6]) else ""
            time = row[7] if pd.notna(row[7]) else ""
            tg = row[8] if pd.notna(row[8]) else ""
            ts = row[9] if pd.notna(row[9]) else ""
            current_table.append([dataset, opt, enum, method, f, p, r, time, tg, ts])
    
    if current_table:
        tables.append(current_table)

    # Generate LaTeX tables
    latex_tables = ""
    for table in tables:
        latex_table = r"""
        \begin{table}[!htp]
        \renewcommand\arraystretch{0.8}
        \setlength{\tabcolsep}{0.8em}
        \centering
        \begin{tabular*}{\linewidth}{@{}ccc|ccccccc@{}}
        \toprule
        \textbf{Dataset} & \textbf{Opt}  & \textbf{Enum}  & \textbf{Method}  & $\mathbf{F_1}$ & $\mathbf{P}$ & $\mathbf{R}$ & $\mathbf{t}$ (s) &  $\mathbf{t_g}$ (s) & $\mathbf{t_s}$ (s)\\
        \midrule
        """
        for row in table[1:]:
            dataset, opt, enum, method, f, p, r, time, tg, ts = row
            latex_table += f"{dataset} & {opt} & {enum} & {method} & {f} & {p} & {r} & {time} & {tg} & {ts} \\\\ \n"
        latex_table += r"""
        \bottomrule
        \end{tabular*}
        \caption{captions}
        \label{tbl:tblid}
        \end{table}
        """
        latex_tables += latex_table + "\n\n"

    return latex_tables

# Example usage:
csv_file = '/home/zhiliangxiang/Academic/project/lace-asp/ERA/src/opt-card.csv'
latex_tables = csv_to_latex_tables(csv_file)
print(latex_tables)
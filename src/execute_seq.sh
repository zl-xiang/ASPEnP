#!/bin/bash

# Check if there are any arguments passed
if [ $# -eq 0 ]; then
    echo "Usage: $0 <script1> [<script2> <script3> ...]"
    exit 1
fi

# Loop through each argument (assumed to be script files) and execute them
for script_file in "$@"; do
    if [ -f "$script_file" ]; then
        echo "Executing $script_file ..."
        bash "$script_file"
        echo "Execution of $script_file completed."
    else
        echo "Error: $script_file not found or is not a regular file."
    fi
done


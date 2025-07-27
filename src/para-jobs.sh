#!/bin/bash

# Check for argument
if [ $# -ne 1 ]; then
  echo "Usage: $0 path_to_commands.md"
  exit 1
fi

FILE="$1"

# Check file exists and has .md suffix
if [[ ! -f "$FILE" || "${FILE##*.}" != "md" ]]; then
  echo "Error: File does not exist or is not a .md file."
  exit 1
fi

# Read each line and run valid nohup command
while IFS= read -r line; do
  # Skip empty lines and those not starting with 'nohup' and ending with '&'
  if [[ "$line" =~ ^nohup.*\&$ ]]; then
    echo "Launching job: $line"
    eval "$line"
  else
    echo "Skipping invalid line: $line"
  fi
done < "$FILE"

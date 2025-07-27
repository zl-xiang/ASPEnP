#!/bin/bash

# Check for argument
if [ $# -ne 1 ]; then
  echo "Usage: $0 path_to_commands.md"
  exit 1
fi

FILE="$1"

# Check file exists and has .md prefix
if [[ ! -f "$FILE" || "${FILE##*.}" != "md" ]]; then
  echo "Error: File does not exist or is not a .md file."
  exit 1
fi

# Read each line from the file
while IFS= read -r line; do
  # Skip empty lines or lines not starting with 'nohup' or ending with '&'
  if [[ "$line" =~ ^nohup.*\&$ ]]; then
    echo "Running job: $line"

    # Strip trailing '&' to run in foreground
    cmd="${line%&}"

    # Run the command
    eval "$cmd"

    # Wait for it to finish
    wait
    echo "Job finished."
  else
    echo "Skipping line (not a valid nohup job): $line"
  fi
done < "$FILE"
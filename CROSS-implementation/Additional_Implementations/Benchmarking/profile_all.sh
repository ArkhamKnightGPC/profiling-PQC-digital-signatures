#!/bin/bash

# Ensure output directory exists
mkdir -p valgrind_data

shopt -s nullglob
binaries=(build/bin/CROSS_benchmark*)

if [ ${#binaries[@]} -eq 0 ]; then
  echo "Error: No benchmark binaries found in build/bin/"
  exit 1
fi

for bin in "${binaries[@]}"; do
  [ -f "$bin" ] || continue
  bin_name=$(basename "$bin")
  echo "Profiling $bin_name..."

  # Record callgrind trace (deterministic instruction counts, no sudo needed)
  valgrind --tool=callgrind --callgrind-out-file="valgrind_data/${bin_name}.callgrind" ./"$bin" -T > /dev/null 2>&1

  # Annotate function-level summaries directly to readable text
  callgrind_annotate "valgrind_data/${bin_name}.callgrind" > "valgrind_data/${bin_name}.txt"
done

echo "Done profiling! All summaries saved in valgrind_data/"
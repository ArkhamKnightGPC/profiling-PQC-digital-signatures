#!/bin/bash

# Create an output directory for perf runs
mkdir -p perf_results

for i in build/bin/CROSS_benchmark*
do
  bin_name=$(basename "$i")
  echo "Benchmarking and profiling $bin_name..."

  # Record perf data per binary with DWARF call-graphs
  sudo perf record --call-graph dwarf -o "perf_results/perf_${bin_name}.data" -- \
    taskset --cpu-list 0 "$i" -T 2>&1 | grep TIME >> log.txt
done
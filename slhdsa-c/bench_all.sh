#!/bin/bash
set -e

# Rebuild library object files with debug symbols and frame pointers enabled
make clean
CFLAGS="-O3 -fno-omit-frame-pointer -g" make sha2_256.o sha2_512.o sha3_api.o sha3_f1600.o slh_dsa.o slh_prehash.o slh_sha2.o slh_shake.o

# Compile the benchmarking binary directly (bypassing xfips205 / test/xfips205.c)
gcc -O3 -fno-omit-frame-pointer -g -I. \
    bench_slhdsa.c \
    sha2_256.o sha2_512.o sha3_api.o sha3_f1600.o slh_dsa.o slh_prehash.o slh_sha2.o slh_shake.o \
    -o bench_slhdsa

mkdir -p perf_results

VARIANTS=(
  "1:SLH-DSA-SHAKE-128s"
  "2:SLH-DSA-SHAKE-128f"
  "3:SLH-DSA-SHAKE-192s"
  "4:SLH-DSA-SHAKE-192f"
  "5:SLH-DSA-SHAKE-256s"
  "6:SLH-DSA-SHAKE-256f"
)

for entry in "${VARIANTS[@]}"; do
  ID="${entry%%:*}"
  NAME="${entry#*:}"

  echo "Profiling ${NAME}..."
  perf record -g --call-graph fp -o "perf_results/perf_${NAME}.data" -- ./bench_slhdsa "${ID}"
done

echo "Done! Profiles saved to perf_results/"
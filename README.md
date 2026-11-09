# Profiling PQC Digital Signature Schemes

This repository contains scripts to collect profiling information for the reference implementations of the CROSS and SPHINCS+ digital signatures schemes using the [Linux perf tool](https://github.com/springmeyer/profiling-guide).

## Table of contents

- [Links to reference implementations](#links-to-reference-implementations)
- [Environment setup](#environment-setup)
- [Profiling CROSS](#profiling-cross)
    - [Results(CROSS)](#resultscross)
- [Profiling SPHINCS+](#profiling-sphincs)
    - [Results(SPHINCS+)](#resultssphincs)

## Links to reference implementations

- CROSS Reference Implementation: [github.com/CROSS-signature/CROSS-implementation](https://github.com/CROSS-signature/CROSS-implementation/tree/main)
- SPHINCS+ Reference Implementation: [github.com/sphincs/sphincsplus/](https://github.com/sphincs/sphincsplus/tree/master/ref)

## Environment setup

To install perf, run

```
sudo apt-get -y update
sudo apt-get install -y linux-tools-common
sudo apt-get install -y linux-base
uname_r=$(uname -r)
sudo apt-get install linux-tools-${uname_r%-virtual}
```

## Profiling CROSS

The **bench_all.sh** script from the CROSS reference has been modified with **perf record** calls. To build the CROSS benchmarking binaries and collect profiling data for each CROSS paramater set, run

```
cd CROSS-implementation/Additional_Implementations/Benchmarking/
mkdir build && cd build
cmake ../
make
cd ..
sudo ./bench_all.sh
```

Now the **perf_data/** folder show contain separate **perf_*.data** files for each CROSS parameter set.

Say we want to analyse the *CROSS_RSDP_cat_1_SPEED* data. To rank functions by **self-time** and **cumulative time**, run

```
# rank by self-time
sudo perf report -i perf_results/perf_CROSS_benchmark_cat_1_RSDP_SPEED.data --stdio -s overhead,overhead_children,symbol

# rank by cumulative time
sudo perf report -i perf_results/perf_CROSS_benchmark_cat_1_RSDP_SPEED.data --stdio -s overhead_children,overhead,symbol
```

### Results(CROSS)

#### RSDP variant Cat.1 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 59.71% | 12.45% |
| CROSS_verify | 38.09% | 7.35% |
| **KeccakF1600_StatePermute** | **31.24%** | 30.99% |
| **shake128_inc_squeeze** | **27.17%** | 0.73% |
| keccak_inc_squeeze | 27.07% | 0.00 % |
| **shake128_inc_absorb** | **19.43%** | 0.17% |

#### RSDP(G) variant Cat.1 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 59.71% | 14.31% |
| CROSS_verify | 38.50% | 8.88% |
| **KeccakF1600_StatePermute** | **28.57%** | 28.28% |
| **shake128_inc_squeeze** | **22.78%** | 0.87% |
| keccak_inc_squeeze | 22.54% | 0.00 % |
| **shake128_inc_absorb** | **21.95%** | 0.21% |

#### RSDP variant Cat.3 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 60.71% | 12.04% |
| CROSS_verify | 36.43% | 7.01% |
| **KeccakF1600_StatePermute** | **33.33%** | 33.18% |
| **shake256_inc_squeeze** | **26.30%** | 0.58% |
| keccak_inc_squeeze | 26.23% | 0.00 % |
| **shake256_inc_absorb** | **21.29%** | 0.11% |

#### RSDP(G) variant Cat.3 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 59.17% | 14.77% |
| CROSS_verify | 38.51% | 9.76% |
| **KeccakF1600_StatePermute** | **36.05%** | 35.71% |
| keccak_inc_squeeze | 26.71% | 0.00 % |
| keccak_inc_absorb | 25.14% | 0.00 % |
| **shake256_inc_squeeze** | **22.15%** | 0.15% |
| **shake256_inc_absorb** | **21.99%** | 0.60% |

#### RSDP variant Cat.5 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 60.71% | 12.04% |
| CROSS_verify | 36.43% | 7.01% |
| **KeccakF1600_StatePermute** | **33.33%** | 33.18% |
| **shake256_inc_squeeze** | **26.30%** | 0.58% |
| keccak_inc_squeeze | 26.23% | 0.00 % |
| **shake256_inc_absorb** | **21.29%** | 0.11% |

#### RSDP(G) variant Cat.5 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 58.96% | 17.34% |
| CROSS_verify | 38.66% | 11.56% |
| **KeccakF1600_StatePermute** | **31.71%** | 31.63% |
| keccak_inc_absorb | 24.99% | 0.00 % |
| **shake256_inc_absorb** | **24.44%** | 0.10% |
| keccak_inc_squeeze | 21.67% | 0.00 % |
| **shake256_inc_squeeze** | **20.29%** | 0.52% |

## Profiling SPHINCS+

We focus on SPHINCS+ variants based on SHA-3 functions only. To build the SPHINCS+ benchmarking binaries and collect profiling data, run

```
cd SPHINCS+/ref/
sudo perf record ./
```

### Results(SPHINCS+)


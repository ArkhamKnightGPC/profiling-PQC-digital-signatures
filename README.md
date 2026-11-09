# Profiling PQC Digital Signature Schemes

This repository contains scripts to collect profiling information for reference implementations of the CROSS and SLH-DSA digital signatures schemes using the [Linux perf tool](https://github.com/springmeyer/profiling-guide).

## Table of contents

- [Links to reference implementations](#links-to-reference-implementations)
- [Environment setup](#environment-setup)
- [Profiling CROSS](#profiling-cross)
    - [Results(CROSS)](#resultscross)
- [Profiling SLH-DSA](#profiling-slh-dsa)
    - [Results(SLH-DSA)](#resultsslh-dsa)

## Links to reference implementations

- CROSS Reference Implementation: [github.com/CROSS-signature/CROSS-implementation](https://github.com/CROSS-signature/CROSS-implementation/tree/main)
- PQ Code Package's SLH-DSA Implementation: [github.com/pq-code-package/slhdsa-c](https://github.com/pq-code-package/slhdsa-c)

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
sudo chown -R $USER:$USER perf_results/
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
| keccak_inc_squeeze | 27.07% | 0.00% |
| **shake128_inc_absorb** | **19.43%** | 0.17% |

#### RSDP(G) variant Cat.1 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 59.71% | 14.31% |
| CROSS_verify | 38.50% | 8.88% |
| **KeccakF1600_StatePermute** | **28.57%** | 28.28% |
| **shake128_inc_squeeze** | **22.78%** | 0.87% |
| keccak_inc_squeeze | 22.54% | 0.00% |
| **shake128_inc_absorb** | **21.95%** | 0.21% |

#### RSDP variant Cat.3 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 60.71% | 12.04% |
| CROSS_verify | 36.43% | 7.01% |
| **KeccakF1600_StatePermute** | **33.33%** | 33.18% |
| **shake256_inc_squeeze** | **26.30%** | 0.58% |
| keccak_inc_squeeze | 26.23% | 0.00% |
| **shake256_inc_absorb** | **21.29%** | 0.11% |

#### RSDP(G) variant Cat.3 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 59.17% | 14.77% |
| CROSS_verify | 38.51% | 9.76% |
| **KeccakF1600_StatePermute** | **36.05%** | 35.71% |
| keccak_inc_squeeze | 26.71% | 0.00% |
| keccak_inc_absorb | 25.14% | 0.00% |
| **shake256_inc_squeeze** | **22.15%** | 0.15% |
| **shake256_inc_absorb** | **21.99%** | 0.60% |

#### RSDP variant Cat.5 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 60.71% | 12.04% |
| CROSS_verify | 36.43% | 7.01% |
| **KeccakF1600_StatePermute** | **33.33%** | 33.18% |
| **shake256_inc_squeeze** | **26.30%** | 0.58% |
| keccak_inc_squeeze | 26.23% | 0.00% |
| **shake256_inc_absorb** | **21.29%** | 0.11% |

#### RSDP(G) variant Cat.5 (CROSS-fast optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| CROSS_sign | 58.96% | 17.34% |
| CROSS_verify | 38.66% | 11.56% |
| **KeccakF1600_StatePermute** | **31.71%** | 31.63% |
| keccak_inc_absorb | 24.99% | 0.00% |
| **shake256_inc_absorb** | **24.44%** | 0.10% |
| keccak_inc_squeeze | 21.67% | 0.00% |
| **shake256_inc_squeeze** | **20.29%** | 0.52% |

## Profiling SLH-DSA

We focus on SLH-DSA variants based on SHAKE-256 functions (SLH-DSA-SHAKE-128s/f, 192s/f, 256s/f). To build the SLH-DSA sources and collect profiling data for each parameter set, run

```
cd slhdsa-c/
make
sudo ./bench_all.sh
sudo chown -R $USER:$USER perf_results/
```

Now the **perf_results/** directory will contain separate **perf_*.data** files for each variant. Say we want to analyze the SLH-DSA-SHAKE-128s data. To rank functions by self-time and cumulative time, run:

```
# rank by self-time
sudo perf report -i perf_results/perf_SLH-DSA-SHAKE-128s.data --stdio -f -s overhead,overhead_children,symbol

# rank by cumulative time
sudo perf report -i perf_results/perf_SLH-DSA-SHAKE-128s.data --stdio -f -s overhead_children,overhead,symbol
```

### Results(SLH-DSA)

#### SHAKE256 variant Cat.1 (SHAKE-128f optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| **keccak_f1600** | **95.02%** | 94.70% |
| slh_sign | 90.81% | 0.00% |
| slh_sign_digest | 90.80% | 0.00% |
| **shake_chain** | **84.01%** | 0.79% |
| xmss_sign | 80.05% | 0.00% |
| xmss_node | 78.24% | 0.04% |

#### SHAKE256 variant Cat.1 (SHAKE-128s optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| **keccak_f1600** | **94.80%** | 94.37% |
| xmss_node | 92.16% | 0.04% |
| slh_sign | 88.39% | 0.00% |
| slh_sign_digest | 88.39% | 0.00% |
| **shake_chain** | **82.01%** | 0.79% |
| xmss_sign | 80.75% | 0.00% |

#### SHAKE256 variant Cat.3 (SHAKE-192f optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| **keccak_f1600** | **94.08%** | 93.86% |
| slh_sign | 91.62% | 0.00% |
| slh_sign_digest | 91.61% | 0.00% |
| **shake_chain** | **75.64%** | 0.81% |
| xmss_sign | 72.32% | 0.00% |
| xmss_node | 70.85% | 0.02% |

#### SHAKE256 variant Cat.3 (SHAKE-192s optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| **keccak_f1600** | **93.51%** | 93.00% |
| slh_sign | 90.13% | 0.00% |
| slh_sign_digest | 90.13% | 0.00% |
| xmss_node | 78.36% | 0.04% |
| **shake_chain** | **69.68%** | 0.64% |
| xmss_sign | 69.68% | 0.64% |

#### SHAKE256 variant Cat.5 (SHAKE-256f optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| **keccak_f1600** | **94.18%** | 93.62% |
| slh_sign | 92.98% | 0.00% |
| slh_sign_digest | 92.97% | 0.00% |
| xmss_node | 77.28% | 0.04% |
| xmss_sign | 75.27% | 0.00% |
| **shake_chain** | **74.80%** | 0.75% |


#### SHAKE256 variant Cat.5 (SHAKE-256s optimization corner)

| Symbol | **Cumulative time** | Self-time |
|---|---|---|
| **keccak_f1600** | **92.79%** | 92.38% |
| slh_sign | 92.37% | 0.00% |
| slh_sign_digest | 92.37% | 0.00% |
| xmss_node | 67.36% | 0.03% |
| **shake_chain** | **60.10%** | 0.65% |
| xmss_sign | 60.00% | 0.00% |

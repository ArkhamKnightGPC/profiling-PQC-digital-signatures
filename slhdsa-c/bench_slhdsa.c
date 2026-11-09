#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "slh_dsa.h"

// Prototype required to pass gcc -Wmissing-prototypes
void benchmark_variant(const slh_param_t *param, const char *name, int num_iters);

// Mock RBG callback: int (*rbg)(uint8_t *x, size_t xlen)
static int mock_rbg(uint8_t *x, size_t xlen) {
    memset(x, 0x42, xlen);
    return 0;
}

void benchmark_variant(const slh_param_t *param, const char *name, int num_iters) {
    uint8_t pk[128];
    uint8_t sk[256];
    uint8_t sig[50000];

    uint8_t msg[] = "Profiling SLH-DSA SHAKE implementation using Linux perf";
    size_t msg_len = sizeof(msg) - 1;
    uint8_t entropy[32];
    memset(entropy, 0x11, sizeof(entropy));

    for (int i = 0; i < num_iters; i++) {
        // 1. Keygen: slh_keygen(sk, pk, rbg_cb, prm)
        slh_keygen(sk, pk, mock_rbg, param);

        // 2. Sign: slh_sign(sig, m, m_sz, ctx, ctx_sz, sk, addrnd, prm)
        size_t sig_len = slh_sign(sig, msg, msg_len, NULL, 0, sk, entropy, param);

        // 3. Verify: slh_verify(m, m_sz, sig, sig_sz, ctx, ctx_sz, pk, prm)
        if (slh_verify(msg, msg_len, sig, sig_len, NULL, 0, pk, param) != 1) {
            fprintf(stderr, "Error: verification failed for %s\n", name);
            exit(1);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <variant_index>\n", argv[0]);
        return 1;
    }

    int variant = atoi(argv[1]);
    switch (variant) {
        case 1: benchmark_variant(&slh_dsa_shake_128s, "SLH-DSA-SHAKE-128s", 50); break;
        case 2: benchmark_variant(&slh_dsa_shake_128f, "SLH-DSA-SHAKE-128f", 200); break;
        case 3: benchmark_variant(&slh_dsa_shake_192s, "SLH-DSA-SHAKE-192s", 30); break;
        case 4: benchmark_variant(&slh_dsa_shake_192f, "SLH-DSA-SHAKE-192f", 150); break;
        case 5: benchmark_variant(&slh_dsa_shake_256s, "SLH-DSA-SHAKE-256s", 20); break;
        case 6: benchmark_variant(&slh_dsa_shake_256f, "SLH-DSA-SHAKE-256f", 100); break;
        default:
            fprintf(stderr, "Unknown variant index: %d\n", variant);
            return 1;
    }
    return 0;
}
import os
import glob
import re
import pandas as pd

data_dir = "valgrind_data"
category_map = {'1': 'Cat 1', '3': 'Cat 3', '5': 'Cat 5'}
results = []

callgrind_files = glob.glob(os.path.join(data_dir, "*.callgrind"))

if not callgrind_files:
    print(f"No .callgrind files found in '{data_dir}/'. Check directory contents.")
    exit(1)

for callgrind_file in callgrind_files:
    filename = os.path.basename(callgrind_file)

    cat_match = re.search(r'cat_?([135])', filename, re.IGNORECASE)
    var_match = re.search(r'CROSS_benchmark_cat_?[135]_(.*)\.callgrind', filename, re.IGNORECASE)

    if not cat_match or not var_match:
        continue

    cat_label = category_map[cat_match.group(1)]
    variant_name = var_match.group(1)

    # Run callgrind_annotate with the file passed correctly as positional argument
    cmd = f"callgrind_annotate --tree=caller {callgrind_file}"

    try:
        stream = os.popen(cmd)
        output = stream.read()
    except Exception as e:
        print(f"Error reading {filename}: {e}")
        continue

    shake_cum = 0.0

    # Parse lines from callgrind_annotate table
    for line in output.splitlines():
        match = re.search(r'^\s*[\d,]+\s+\(\s*([\d\.]+)%\s*\)\s+(?:.*:)?([^\s\[]+)', line)
        if match:
            pct = float(match.group(1))
            func_name = match.group(2)

            if func_name in ["shake128_inc_init", "shake128_inc_absorb", "shake128_inc_finalize", "shake128_inc_squeeze", "shake256_inc_init", "shake256_inc_absorb", "shake256_inc_finalize", "shake256_inc_squeeze"]:
                shake_cum += pct

    results.append({
        'Category': cat_label,
        'Variant': variant_name,
        'SHAKE128 Single-Lane (%)': round(shake_cum, 2)
    })

if results:
    df = pd.DataFrame(results).sort_values(by=['Variant', 'Category'])
    print(df.to_string(index=False))
else:
    print("No valid profiling records could be processed.")
import os
import glob
import re
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data_dir = "valgrind_data"
category_map = {'1': 'Cat 1', '3': 'Cat 3', '5': 'Cat 5'}

# Blocklist to strip callgrind header tokens & generic runtime calls
EXCLUDED_SYMBOLS = {
    'events', 'data', 'file', 'program', 'totals', 'main', '_start', 'exit',
    'free', 'malloc', 'memcpy', 'memset', 'memmove',
}

def parse_callgrind_annotate(data_dir):
    records = []

    txt_files = glob.glob(os.path.join(data_dir, "*.txt"))
    if not txt_files:
        print(f"No .txt files found in '{data_dir}/'.")
        return pd.DataFrame()

    for txt_file in txt_files:
        filename = os.path.basename(txt_file)

        cat_match = re.search(r'cat_?([135])', filename, re.IGNORECASE)
        if not cat_match:
            continue

        cat_label = category_map[cat_match.group(1)]

        variant_match = re.search(r'CROSS_benchmark_cat_?[135]_(.*)\.txt', filename, re.IGNORECASE)
        variant_name = variant_match.group(1) if variant_match else "Unknown"

        with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()

        start_table = False
        for line in lines:
            if "Ir" in line and "file:function" in line:
                start_table = True
                continue

            if start_table and line.startswith("---"):
                continue

            if start_table:
                match = re.search(r'^\s*([\d,]+)\s+\(\s*([\d\.]+)%\s*\)\s+(?:.*:)?([^\s\[]+)', line)
                if match:
                    pct = float(match.group(2))
                    func_name = match.group(3).strip()

                    # Filter out system header words, C runtime setup, and internal symbols
                    clean_name = func_name.lower()
                    if not func_name.startswith('__') and clean_name not in EXCLUDED_SYMBOLS:
                        records.append({
                            'Category': cat_label,
                            'Variant': variant_name,
                            'Function': func_name,
                            'Self Time (%)': pct
                        })

    return pd.DataFrame(records)

def plot_top_functions_for_variant(df, target_variant, output_filename):
    var_df = df[df['Variant'].str.contains(target_variant, case=False, regex=False)]

    if var_df.empty:
        print(f"No profiling data matched variant query: '{target_variant}'")
        return

    top_k_funcs = (
        var_df.groupby('Function')['Self Time (%)']
        .mean()
        .nlargest(5)
        .index.tolist()
    )

    filtered_df = var_df[var_df['Function'].isin(top_k_funcs)]

    # Increased figure height slightly to comfortably fit larger angled labels
    plt.figure(figsize=(13, 7), dpi=300)
    sns.set_theme(style="white")

    palette = {"Cat 1": "#2a9d8f", "Cat 3": "#e9c46a", "Cat 5": "#e76f51"}

    ax = sns.barplot(
        data=filtered_df,
        x="Function",
        y="Self Time (%)",
        hue="Category",
        hue_order=["Cat 1", "Cat 3", "Cat 5"],
        palette=palette,
        errorbar=None
    )

    plt.title(f"Profiling CROSS ({target_variant}): Functions with highest self-time", fontsize=18, pad=15, fontweight='bold')
    plt.xlabel("", fontsize=14)
    plt.ylabel("Time (%)", fontsize=16, labelpad=10)

    plt.xticks(rotation=35, ha="right", fontsize=15)
    plt.yticks(fontsize=13)

    plt.grid(axis="y", linestyle="--", alpha=0.7)
    ax.set_axisbelow(True)

    plt.legend(
        title="NIST Security Level",
        title_fontsize=14,
        fontsize=13,
        loc="upper right",
        frameon=True
    )

    plt.tight_layout()
    plt.savefig(output_filename)
    #plt.savefig(output_filename, format='pdf', bbox_inches='tight')
    # plt.show()
# Run
df_all = parse_callgrind_annotate(data_dir)

if not df_all.empty:
    plot_top_functions_for_variant(df_all, "RSDP_SPEED", "CROSS_RSDP_SPEED_top5.png")
    plot_top_functions_for_variant(df_all, "RSDPG_SPEED", "CROSS_RSDPG_SPEED_top5.png")
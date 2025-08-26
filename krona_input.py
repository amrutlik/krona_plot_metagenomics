import pandas as pd

# Load the QIIME level-7 file
df = pd.read_csv("level-7.csv")

# Assume first column is taxonomy
taxonomy_col = df.columns[0]

# Convert all abundance columns to numeric (handle errors)
for col in df.columns[1:]:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Drop rows where taxonomy is missing
df = df.dropna(subset=[taxonomy_col])

# Melt into long format: one row per (taxonomy, sample)
df_long = df.melt(id_vars=[taxonomy_col], var_name="Sample", value_name="Abundance")

# Remove rows with zero or missing abundance
df_long = df_long[df_long["Abundance"] > 0]

# Split taxonomy into separate levels
taxonomy_levels = df_long[taxonomy_col].str.split("; ?", expand=True)

# Merge abundance, sample name, and taxonomy
krona_df = pd.concat([df_long["Sample"], df_long["Abundance"], taxonomy_levels], axis=1)

# Save Krona input
krona_df.to_csv("krona_input.tsv", sep="\t", index=False, header=False)


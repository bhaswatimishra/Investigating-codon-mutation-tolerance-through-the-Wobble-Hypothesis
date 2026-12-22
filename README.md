# Codon Mutation Analysis

A computational study of codon mutations and positional effects in the context of the Wobble Hypothesis.

## Overview

The project explores how single-nucleotide substitutions affect codons in the standard genetic code, with a focus on synonymous and nonsynonymous mutations across the three codon positions.

Grantham distance is used to examine the chemical dissimilarity between amino acids resulting from nonsynonymous substitutions.

## Objectives

- Generate all possible single-nucleotide substitutions in the standard genetic code.
- Classify mutations as synonymous, nonsynonymous, stop-gain, or stop-loss.
- Compare mutation patterns across the three codon positions.
- Analyse amino acid substitution patterns using Grantham distance.

## Methodology

- Used Biopython to retrieve the standard genetic code.
- Generated 576 possible single-nucleotide substitution events.
- Classified each event based on its amino acid outcome.
- Used a Grantham distance matrix to quantify amino acid chemical dissimilarity.
- Analysed and visualised positional mutation patterns using Pandas, Matplotlib, and Seaborn.

## Key Observations

- Third-position substitutions showed a higher frequency of synonymous mutations.
- Among nonsynonymous substitutions, the second codon position showed higher mean and median Grantham distances.
- Third-position substitutions showed a comparatively lower median Grantham distance.

These observations highlight positional differences in mutation tolerance and genetic code degeneracy.

## Project Structure

```text
├── csv_files/
│   ├── codon_table.csv
│   ├── grantham_matrix.csv
│   └── mutation.csv
│
├── visualisation/
│   ├── barplot.py
│   ├── box_plot.py
│   ├── kde_plot.py
│   ├── mean_output_data.txt
│   └── screenshots/
│
├── README.md
└── main.py
```

## Tools & Libraries

- Python
- Biopython
- Pandas
- Matplotlib
- Seaborn

## Limitations

This analysis considers theoretically generated single-nucleotide substitutions, not experimentally observed mutation frequencies. It explores patterns consistent with genetic code degeneracy and the biological context of the Wobble Hypothesis; it does not directly test or prove wobble base pairing.


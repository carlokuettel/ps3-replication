# Replication of Frydman & Hilt (2017)

Replication package for **Problem Set 3, Empirical Methods (UZH, HS 2026)**.

> Frydman, Carola, and Eric Hilt. 2017. "Investment Banks as Corporate Monitors in the Early Twentieth Century United States." *American Economic Review* 107 (7): 1938–70. https://doi.org/10.1257/aer.20150143

Group: Carlo Küttel, Naim Hug, Sven Volpez, Livio Bachmann

## How to run

```bash
pip install -r requirements.txt
jupyter notebook replication.ipynb   # then "Run All"
```

`replication.ipynb` is the only script. Run it from top to bottom: it loads the data, estimates all regressions and writes every table and figure used in the report to `output/` (about 1–2 minutes). The report (`report/report.tex`) reads the tables and figures directly from `output/`.

Software: Python 3 with numpy, pandas, statsmodels and matplotlib (see `requirements.txt`).

## Folder structure

```
├── replication.ipynb     # data preparation, estimation, tables and figures
├── data/                 # data used (from the authors' replication package, unchanged)
│   ├── acctgdat.dta      # railroad accounting data, firm-year panel 1905–1929
│   ├── boarddat.dta      # railroad boards and underwriting relationships
│   └── indutil.dta       # industrials and utilities (falsification test)
├── output/
│   ├── tables/           # CSV tables and LaTeX tables (.tex) used in the report
│   └── figures/          # PNG figures used in the report
├── report/
│   └── report.tex        # replication report (LaTeX)
├── requirements.txt
└── README.md
```

## Which part produces what

| Report element | Notebook section | Output file |
|---|---|---|
| Table 1: railroad characteristics 1913 (cf. paper Table 2) | 1 | `output/tables/table2_balance.tex`, `table2_summary_1913.csv` |
| Table 2: main result (paper Table 4) | 2 | `output/tables/table4.tex`, `table4_replication.csv` |
| Figure 1: event study with 95% CIs (paper Figure 3) | 3 | `output/figures/figure3_event_study.png` |
| Table 3: extensions (E1 no differential trend, E4 leave-one-out, E6 three treatment groups) | 5 | `output/tables/table_extensions.tex`, `ext1_no_trend.csv`, `ext4_leave_one_out.csv`, `ext6_treatment_groups.csv` |
| Figure B1: distribution of the treatment variable | 1 | `output/figures/treatment_distribution.png` |
| Table B1: pre-trend tests, placebo reform, linearity test | 4, 5 (E2, E6) | `output/tables/table_tests.tex`, `ext2_placebo.csv` |
| Table B2: economic magnitude | 2 | `output/tables/table_magnitude.tex` |
| Figure B2: leave-one-out estimates | 5 (E4) | `output/figures/ext4_leave_one_out.png` |

The LaTeX tables are written in section 7 of the notebook.

## Data source

The data files in `data/` are taken unchanged from the authors' replication package:
Frydman, Carola, and Eric Hilt. Replication data for "Investment Banks as Corporate Monitors in the Early Twentieth Century United States." American Economic Association / openICPSR, project 113038:
https://www.openicpsr.org/openicpsr/project/113038/version/V1/view

All code in this repository is our own (Python). The authors' original Stata code and output are not included; we used their code only as a reference for the specifications.

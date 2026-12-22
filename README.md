# Combination Therapy Synergy Docking Selector (Synergy-Selector)

Synergy-Selector is a structural bioinformatics automation tool designed for **Combination Therapy & Multi-Ligand Docking** workflows. In drug discovery, targeting a receptor pocket with multiple synergistic compounds (e.g., natural product combinations) can significantly increase therapeutic efficacy. 

This script automates the filtering of massive screening databases, selecting only the highly stable synergetic complexes ($\le -10.0$ kcal/mol) and preparing them for subsequent **Molecular Dynamics (MD)** simulations (e.g., GROMACS topology generation).

---

## ⚙️ Automated Workflow

```mermaid
graph TD
    A[Synergy Screening Database CSV] --> B[setup_top_synergies.py]
    B -->|Filter: Score <= -10 kcal/mol| C[Isolate Target Complex]
    C -->|Auto-copy Receptors & Ligands| D[md/Protein_Lig1_Lig2/ directory]
    D -->|OpenBabel Conversion| E[Generate ligand.pdb topologies]
```

### 1. Database Screening
*   Reads the synergy database (`synergy_analysis_summary.csv`).
*   Dynamically parses decimal delimiters (handling comma/dot formatting issues).
*   Filters for highly favorable multi-ligand binding modes with scoring threshold $\le -10.0$ kcal/mol.

### 2. Complex Isolation & File Management
*   Creates dedicated output directories under `md/` for each selected synergetic system.
*   Locates and copies the corresponding target protein `.pdb` receptor files and docking output ligand `.pdbqt` structures.

### 3. Topology Preparation
*   Spawns OpenBabel subprocesses to automatically convert PDBQT coordinate files into standard PDB models, preparing them directly for force field parametrization tools (e.g., `acpype` / AMBER / GROMACS).

---

## 📊 Synergy Database Template (`synergy_analysis_summary.csv`)

The input file must follow this structure:

| Protein | Ligand_1 | Ligand_2 | Synergy_Score |
|:---|:---|:---|:---:|
| SIRT1_4ZZI | Resveratrol | Quercetin | -11.2 |
| Nrf2_2ACE | Luteolin | Apigenin | -10.5 |
| FOXO3_3L26 | Kaempferol | Bergapten | -8.4 |

---

## 🚀 Execution

Run the selector script inside your workspace containing the database:
```bash
python3 setup_top_synergies.py
```

---

## ⚖️ Intellectual Property (IP) Protection

This repository is designed strictly for **workflow and algorithm demonstration**. 
*   **No Sensitive Data:** The original synergy database containing proprietary chemical data is excluded.
*   **Mock Database:** An example mock database (`synergy_analysis_summary.csv`) containing non-proprietary compounds is provided to show formatting requirements.


## Data Science & Network Pharmacology Visualizations

### 1. Protein-Ligand Synergy Interaction Network (Top 30)
![Synergy Network](assets/real_network.png)

### 2. High-Throughput Synergy Matrix (Proteins vs Secondary Ligands)
![Synergy Heatmap](assets/synergy_heatmap.png)

### 3. Binding Efficacy Distribution (Violin Plot)
![Violin Plot](assets/violin_plot.png)

### 4. L1 vs L2 Affinity Scatter & Top 10 Bar Chart
<p align="center">
  <img src="assets/real_synergy_scatter.png" width="45%" />
  <img src="assets/real_top_bar.png" width="45%" />
</p>

---

[inSilico Dynamics: molecular docking service](https://insilico-dynamics.com/molecular-docking/)

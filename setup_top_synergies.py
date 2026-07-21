import csv
import os
import subprocess

# =============================================================================
# CONFIGURATION
# =============================================================================

# CSV summary file holding the calculated synergy docking scores
CSV_FILE = 'synergy_analysis_summary.csv'

# Output directory for Molecular Dynamics (MD) inputs
BASE_MD_DIR = 'md'

# Source directory containing the raw docking outputs
DOCKING_DIR = 'docking'

# Ensure the output directory exists
if not os.path.exists(BASE_MD_DIR):
    os.makedirs(BASE_MD_DIR)

print(">>> Scanning synergy database (CSV)...")

# Parse and process synergy records
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'r', encoding='utf-8') as f:
        # Sniff dialect to dynamically handle comma or semicolon separators
        sample = f.read(2048)
        f.seek(0)
        dialect = csv.Sniffer().sniff(sample)
        reader = csv.DictReader(f, dialect=dialect)
        
        count = 0
        for row in reader:
            try:
                # Replace comma decimal separator with dot and convert to float
                score_str = row['Synergy_Score'].replace(',', '.')
                score = float(score_str)
                
                # Filter for strong synergetic binding configurations (<= -10.0 kcal/mol)
                if score <= -10.0:
                    count += 1
                    prot = row['Protein']
                    l1 = row['Ligand_1']
                    l2 = row['Ligand_2']
                    
                    folder_name = f"{prot}_{l1}_{l2}"
                    folder_path = os.path.join(BASE_MD_DIR, folder_name)
                    os.makedirs(folder_path, exist_ok=True)
                    
                    print(f"[{count}] Match: {folder_name} (Score: {score:.2f})")
                    
                    # Clean spacing and sanitize folder directories
                    combo_name = f"{l1}_{l2}".strip()
                    source_path = f"{DOCKING_DIR}/results_smart/{prot}/{combo_name}/run_1"
                    
                    if os.path.exists(source_path):
                        subprocess.run(['cp', f"{DOCKING_DIR}/receptors/{prot}.pdb", f"{folder_path}/receptor.pdb"])
                        subprocess.run(['cp', f"{source_path}/lig1.pdbqt", f"{folder_path}/lig1.pdbqt"])
                        subprocess.run(['cp', f"{source_path}/synergy.pdbqt", f"{folder_path}/synergy.pdbqt"])
                        
                        # Convert outputs to standard PDB format using OpenBabel for MD topologies
                        subprocess.run(['obabel', f"{folder_path}/lig1.pdbqt", '-O', f"{folder_path}/lig1.pdb"], stderr=subprocess.DEVNULL)
                        subprocess.run(['obabel', f"{folder_path}/synergy.pdbqt", '-O', f"{folder_path}/synergy.pdb"], stderr=subprocess.DEVNULL)
                    else:
                        # Attempt alternative naming convention (reversed ligand ordering)
                        source_path_alt = f"{DOCKING_DIR}/results_smart/{prot}/{l2}_{l1}/run_1"
                        if os.path.exists(source_path_alt):
                            print(f"    - Alternative path matched: {source_path_alt}")
                            subprocess.run(['cp', f"{DOCKING_DIR}/receptors/{prot}.pdb", f"{folder_path}/receptor.pdb"])
                            subprocess.run(['cp', f"{source_path_alt}/lig1.pdbqt", f"{folder_path}/lig1.pdbqt"])
                            subprocess.run(['cp', f"{source_path_alt}/synergy.pdbqt", f"{folder_path}/synergy.pdbqt"])
                            
                            subprocess.run(['obabel', f"{folder_path}/lig1.pdbqt", '-O', f"{folder_path}/lig1.pdb"], stderr=subprocess.DEVNULL)
                            subprocess.run(['obabel', f"{folder_path}/synergy.pdbqt", '-O', f"{folder_path}/synergy.pdb"], stderr=subprocess.DEVNULL)
            except Exception as e:
                # Gracefully skip malformed rows
                continue
                
    print(f"\n>>> PROCESS COMPLETED! Prepared {count} synergetic systems inside '{BASE_MD_DIR}' folder.")
else:
    print(f"[!] Critical Error: synergy database '{CSV_FILE}' not found.")

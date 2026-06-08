#!/usr/bin/env python3

import os
import glob
import subprocess
from pathlib import Path

dirs_input = ["./data/normal", "./data/epilepsy"]

for dir_input in dirs_input:
    dir_output = dir_input.replace("/data/", "/data_trimmed/")
    os.makedirs(dir_output, exist_ok=True)
    
    for path_fq1 in glob.glob(f"*_1.fastq", root_dir=dir_input):
        base_name = Path(path_fq1).stem.replace(f"_1", "")
        path_fq2 = Path(dir_input, f"{base_name}_2.fastq")

        command = f"""trimmomatic PE {dir_input}/{base_name}_1.fastq {dir_input}/{base_name}_2.fastq {dir_output}/{base_name}_1_paired.fastq {dir_output}/{base_name}_1_unpaired.fastq {dir_output}/{base_name}_2_paired.fastq {dir_output}/{base_name}_2_unpaired.fastq ILLUMINACLIP:TruSeq3-PE.fa:2:30:10:2:True LEADING:3 TRAILING:3 MINLEN:36"""

        subprocess.run(command.split(), check=True)

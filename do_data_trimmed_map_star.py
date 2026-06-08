#!/usr/bin/env python3

import os
import glob
import subprocess
from pathlib import Path

dirs_input = ["./data_trimmed/normal", "./data_trimmed/epilepsy"]

for dir_input in dirs_input:
    
    dir_output = dir_input.replace("/data_trimmed/", "/data_trimmed_mapped/")
    os.makedirs(dir_output, exist_ok=True)
    names_paired = set()
    
    for path_fq1 in glob.glob(f"*_1.fastq", root_dir=dir_input): # paired
        
        base_name = Path(path_fq1).stem.replace(f"_1", "")
        names_paired.add(base_name)
        input_current = f"{dir_input}/{base_name}_1.fastq {dir_input}/{base_name}_2.fasta"
        
        command = f"STAR --runThreadN 48 --genomeDir genome --readFilesIn {input_current} --outFileNamePrefix {dir_output}/{base_name}_ --outSAMtype BAM SortedByCoordinate --quantMode GeneCounts --outSAMunmapped Within --outFilterType BySJout --alignSJoverhangMin 8 --alignSJDBoverhangMin 1 --outFilterMismatchNoverReadLmax 0.04 --twopassMode Basic"
        subprocess.run(command.split(), check=True)
        
    for path_fq in glob.glob(f"*.fastq", root_dir=dir_input): #       
        if path_fq not in names_paired:                       # single
            
            base_name = Path(path_fq).stem
            input_current = f"{dir_input}/{base_name}.fastq"
            
            command = f"STAR --runThreadN 48 --genomeDir genome --readFilesIn {input_current} --outFileNamePrefix {dir_output}/{base_name}_ --outSAMtype BAM SortedByCoordinate --quantMode GeneCounts --outSAMunmapped Within --outFilterType BySJout --alignSJoverhangMin 8 --alignSJDBoverhangMin 1 --outFilterMismatchNoverReadLmax 0.04 --twopassMode Basic"
            subprocess.run(command.split(), check=True)

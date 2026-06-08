lines_original = []
lines_controls_both = []
lines_controls_hippocampus = []
lines_controls_cortex = []

with open("samples.tsv") as filestream_input:
    lines_original = filestream_input.readlines()

for line in lines_original:
    line_items = line.split()
    if line_items[1].startswith("ControlHippocampus"):
        lines_controls_both.append(f"{line_items[0]}\tnormal\n")
        lines_controls_hippocampus.append(f"{line_items[0]}\tnormal\n")
    elif line_items[1].startswith("ControlCortex"):
        lines_controls_both.append(f"{line_items[0]}\tnormal\n")
        lines_controls_cortex.append(f"{line_items[0]}\tnormal\n")
    else:
        lines_controls_both.append(f"{line_items[0]}\tepilepsy\n")
        lines_controls_hippocampus.append(f"{line_items[0]}\tepilepsy\n")
        lines_controls_cortex.append(f"{line_items[0]}\tepilepsy\n")
                    
with open("samples_controls_both.tsv", "w") as filestream_output:
    filestream_output.writelines(lines_controls_both)  
with open("samples_controls_hippocampus.tsv", "w") as filestream_output:
    filestream_output.writelines(lines_controls_hippocampus)
with open("samples_controls_cortex.tsv", "w") as filestream_output:
    filestream_output.writelines(lines_controls_cortex)

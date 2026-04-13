import os
import shutil
import numpy as np
import pandas as pd

name = "allResult"
output = "combinedAllResult.txt"

def list_files_in_directory(directory_path):
    files_list = []
    for entry_name in os.listdir(directory_path):
        full_path = os.path.join(directory_path, entry_name)
        if os.path.isfile(full_path):
            files_list.append(full_path)
    return files_list

all_files = list_files_in_directory(".")
files = sorted([f for f in all_files if os.path.basename(f).startswith(name) and f.endswith(".txt")])

with open(output, 'wb') as outfile:
    for filename in files:
        with open(filename, 'rb') as infile:
            shutil.copyfileobj(infile, outfile)
            
            outfile.write(b'\n')

name = "exceptions1"
output = "combinedExceptions1.txt"

files = sorted([f for f in all_files if os.path.basename(f).startswith(name) and f.endswith(".txt")])

with open(output, 'wb') as outfile:
    for filename in files:
        with open(filename, 'rb') as infile:
            shutil.copyfileobj(infile, outfile)
            
            outfile.write(b'\n')


name = "exceptions2"
output = "combinedExceptions2.txt"

files = sorted([f for f in all_files if os.path.basename(f).startswith(name) and f.endswith(".txt")])

with open(output, 'wb') as outfile:
    for filename in files:
        with open(filename, 'rb') as infile:
            shutil.copyfileobj(infile, outfile)
            
            outfile.write(b'\n')

name = "summary"
output = "combinedSummary.txt"

files = sorted([f for f in all_files if os.path.basename(f).startswith(name) and f.endswith(".txt")])
total = np.loadtxt(files[0])

counter = 1

for filename in files[1:]:
    curr = np.loadtxt(filename)
    
    total += curr
    counter += 1

total[0] = float(counter)
outputDf = pd.DataFrame(total, columns=['Value'], index=['Num Jobs: ', 'Num Succesfully Outputted Spectra: ', 'Num Files: ', 'Time to Read Spectra: ', 'Time to Classify and Output: ', 'Num Spectra Attempted to Process: ', 'Num Succesfully Classified Spectra: ', 'Num Spectra with Class Errors: ', 'Num of Errors Throwing during Classification: ', 'Num of Other Errors: '])
outputDf.to_csv(output, sep=' ', index=True)
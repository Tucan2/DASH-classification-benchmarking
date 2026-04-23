# DASH Classification Runner

Repo is for running astrodash on a dataset of simulated spectra, SASSAFRASS, on Perlmutter at NERSC. Made for SASSAFRASS paper, 2025 fall - 2026 spring, by Aditya Arunachalam. 

## Environment

To establish the environment to run the code for batch job submissions, use the command below:

```bash
source /global/cfs/cdirs/lsst/groups/TD/setup_td.sh
```

Notably, this does not work for running DASH without the batch job submission. DASH is somewhat particular about the versions of its dependancies. To do this, the following commands have to be run. 

```bash
shifter --image=lsstdesc/td-env:v0.0.7-p1 /bin/bash
source /global/cfs/cdirs/lsst/groups/TD/setup_td.sh
```
If this does not work, it is possible that the order of the commands need to be switched (i.e source and then shifter). 

## Batch Job Submission
Run the command in the format stated below to classify obj objects between min and max redshift using n jobs and saving all files to direc directory. 

```bash
./submitJobs.sh obj n min max direc
```
Below is the code to run 367339 objects between 0 and 1 redshift using 40 jobs and saving all files to the classifyAll directory. 
```bash
./submitJobs.sh 367339 40 0 1.0 classifyAll
```


## Brief Code Description
dash.py is the main file, containing all of the logic and code necessary to open the files, classify the spectra, and store the results. It makes 4 txt files for every run: allResults, which contains all classification info; exceptions1, which contains any DASH-related errors; exceptions2, which contains all other errors; and summary, which contains various summary statistics. 

submitJobs.sh is a script that, based on a single command-line input, calls several jobs. In particular, it divides up the desired number of files based on the number of jobs being used. 

job.sbatch is called by submitJobs.sh; it is the script that runs dash.py when the job is active. 

fileWriter.py can be used to combine the various txt files once the jobs have finished. In particular, if there are many files, the results and summary statistics from all files need to be combined in order to get all classifications (and the statistics for all jobs). It has to be called separately, after the jobs have finished. It is possible that the shifter command needs to be called before the python file can be ran; the shifter command can be found in the Environment section. 

grapher.ipynb and individualSN.ipynb are two Jupyter notebooks that can be used to make various graphs and confusion matrices. grapher.ipynb makes graphs and matrices for the entirety of the classifications, while individualSN.ipynb
makes different graphs and matrices based on telescope and supernovae type. They can be run in the NERSC Jupyter environment. 

## Order of Operations
Update dash.py for the new parquet file, if necessary. Set up the environment using the relevant command. Using the Batch Job Submission command, create the jobs; be careful that the time and memory requirements in the job.sbatch are satisfactory. Once jobs are completed, use fileWriter.py in the directory with the output files to combine the files. Finally, graph them using grapher.ipynb and individualSN.ipynb. 

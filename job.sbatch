#!/bin/bash

######SBATCH --volume="/global/cfs/cdirs/lsst/groups/TD/SOFTWARE/SNANA:/SNANA"
#SBATCH -J sassafrass_DASH
#SBATCH -q shared
#SBATCH -A m1727
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -t 48:00:00
#SBATCH -C cpu
#SBATCH --mem-per-cpu=64GB
#SBATCH --image=lsstdesc/td-env:v0.0.7-p1
#SBATCH -o sassafrass_DASH_%j.out
#SBATCH -e sassafrass_DASH_%j.err

echo "$SLURM_JOB_ID started: $LOW to $HIGH on `date`"

shifter bash -c "source /global/cfs/cdirs/lsst/groups/TD/setup_td.sh && export DASH_MODELS=/global/u1/a/adityaa/parquet/output/models && python /global/homes/a/adityaa/parquet/output/dash.py $LOW $HIGH $LOWREDSHIFT $HIGHREDSHIFT $NAME"

echo "$SLURM_JOB_ID finished: `date`"

0#!/bin/bash

FILES=$1
NUMJOBS=$2
LOWREDSHIFT=$3
HIGHREDSHIFT=$4
NAME=$5

FILES_PER_JOB=$((FILES / NUMJOBS))

NUMJOBS=$(($NUMJOBS - 1))
i=0
while [ $i -lt $NUMJOBS ]; do
    LOW=$(($i * $FILES_PER_JOB))

    temp=$(($i + 1))
    HIGH=$(($temp * $FILES_PER_JOB))

    echo "Range $LOW to $HIGH"
    sbatch --export=ALL,LOW=$LOW,HIGH=$HIGH,LOWREDSHIFT=$LOWREDSHIFT,HIGHREDSHIFT=$HIGHREDSHIFT,NAME=$NAME job.sbatch
    i=$(($i + 1))
done
LOW=$(($i * $FILES_PER_JOB))

HIGH=$(($FILES))

echo "Range $LOW to $HIGH"
sbatch --export=ALL,LOW=$LOW,HIGH=$HIGH,LOWREDSHIFT=$LOWREDSHIFT,HIGHREDSHIFT=$HIGHREDSHIFT,NAME=$NAME job.sbatch
echo "All jobs submitted"


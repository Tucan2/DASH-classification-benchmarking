import pandas as pd
import numpy as np
import time
import astrodash
import io
import sys

#Runs single spectra 
def runFile(file, fileName, counter, counter2): 
    classification = astrodash.Classify(filenames=[file])
    results = []
    try:
        bestFits, redshifts, bestTypes, rejectionLabels, reliableFlags, redshiftErrs = classification.list_best_matches(n=1)

        #Isolates both to the type
        name = str(str(fileName).replace('-', '_').replace('/', '_').replace('+', '_').split('_')[0])
        tempStr = str(str(bestTypes[0][0]).replace('-','_').replace('/', '_').replace('+', '_').split('_')[0])

        #If either are empty, then no classification (which is an error)
        if (len(name)==0 or len(tempStr)==0):
            if (len(name)==0):
                name="ERROR"
            if (len(tempStr)==0):
                tempStr="ERROR"
            counter2 += 1
            counter -= 1
        
        results = [str(bestTypes[0][0]), "SN"+tempStr, str(bestTypes[0][2]), name, str(bestTypes[0][1])]
        counter += 1
    except Exception as e:
        exceptions.append([str(e), str(fileName)])

    return results, exceptions, counter, counter2

if __name__ == "__main__":
    #Input various variables from the run command
    if len(sys.argv) > 5:
        #low and high index are by shell script to split up the spectra to be processed amongst many jobs
        #note that in submitJobs.sh, must put in number of objects to be processed, along with the redshift limits
        lowIndex = int(sys.argv[1])
        highIndex = int(sys.argv[2])
        lowRedshiftLimit = float(sys.argv[3])
        highRedshiftLimit = float(sys.argv[4])
        name = str(sys.argv[5])
    else:
        print("ERROR: NO INDICES")
        x = 0
        print(5/x) #force exception
        
    index = str(time.time()) #used for identifying distinct runs when using multiple nodes

    #Get list of spectra from header, including SNID, redshift, date of SN peak, and telescope
    #Filter spectra by high/low redshift parameters, then sort it by redshift
    header = pd.read_parquet('/global/cfs/cdirs/lsst/groups/TD/SN/SNANA/SURVEYS/LSST/USERS/amandaw8/SASS_v3_final/sassafrass_headers.parquet', engine='pyarrow')
        
    files = header[["SNID_duplicate", "SIM_REDSHIFT_CMB", "PEAKMJD", "telescope"]].to_numpy()
    mask1 = files[:, 1] < highRedshiftLimit
    mask2 = files[:, 1] > lowRedshiftLimit
    mask = mask1 & mask2
    files = files[mask]
    
    numFilesTotal = len(files)

    files = files[files[:, 1].argsort()][lowIndex:highIndex]

    #time it takes to read in the spectra parquet, can be relatively/surprisingly long
    start1 = time.time()
    
    spectra = pd.read_parquet('/global/cfs/cdirs/lsst/groups/TD/SN/SNANA/SURVEYS/LSST/USERS/amandaw8/SASS_v3_final/sassafrass_spectra.parquet', engine='pyarrow')
    
    end1 = time.time()
    start2 = time.time()
    
    results = []
    exceptions = [] #classification errors from dash
    exceptions2 = [] #mostly index not found or unable to open errors from the parquet file
    counter = 0 #number of spectra classified succesfully
    counter2 = 0 #number of spectra with bad class
    counterReal = 0 #number of spectra for which classification attempted
    
    for i in range(len(files)):
        try:
            #several spectra for every object
            a = spectra.loc[spectra["SNID_duplicate"]==files[i][0], slice(None)]
            
            counterReal += len(a)
            j = 0
            while (j < len(a)):
                #DASH requires a file to be used to run the spectra, this is relatively memory-efficient way of doing so
                file = io.BytesIO()
                np.savetxt(file, np.column_stack([a["wavelength"].iloc[j], a["flux"].iloc[j]]), fmt='%.10e')
                file.seek(0)
        
                oneResult, exceptions, counter, counter2 = runFile(file, a["obj_type"].iloc[j], counter, counter2) 
                oneResult.append(str(files[i][1]))
                oneResult.append(str(a["MJD_duplicate"].iloc[j]-files[i][2]))
                oneResult.append(str(a["SNID_duplicate"].iloc[j]))
                oneResult.append(str(files[i][3]))
                results.append(oneResult)
                
                j += 1
        except Exception as err:
            exceptions2.append([str(err), str(i), str(int(files[i][0]))])
    
    end2 = time.time()
    
    results = np.array(results)
    
    np.savetxt(name+"/allResults"+index+".txt", results, fmt="%s", delimiter=" ")
    
    summary = []
    summary.append(numFilesTotal)
    summary.append(float(len(results)))
    summary.append(float(len(files)))
    summary.append(float(end1-start1))
    summary.append(float(end2-start2))
    summary.append(float(counterReal))
    summary.append(float(counter))
    summary.append(float(counter2))
    summary.append(float(len(exceptions)))
    summary.append(float(len(exceptions2)))
    
    np.savetxt(name+"/summary"+index+".txt", summary, fmt="%s", delimiter=" ")
    np.savetxt(name+"/exceptions1"+index+".txt", exceptions, fmt="%s", delimiter=" ")
    np.savetxt(name+"/exceptions2"+index+".txt", exceptions2, fmt="%s", delimiter=" ")

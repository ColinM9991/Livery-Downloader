# Description

The following repository provides the means for downloading the PMDG liveries from their official servers following the EoL of OC2.

## Prerequisites

Python 3

## Instructions

This repository is very lean and can be downloaded as a ZIP directly from GitHub. There is no release process.

1. Download the ZIP
2. Place it anywhere on your PC (across any drive) that has at least 20GB storage
3. Run the `run.bat` file

`run.bat` will perform the following

1. Check if Python is installed
2. Create a Python Virtual Environment
3. Install the required packages (see requirements.txt) inside the Virtual Environment
4. Launch the Python script

The Python script, `main.py` then downloads the liveries provided via the `metadata` subdirectory. The liveries are downloaded in batches of 25 per batch so as to not saturate PMDG's servers.

Upon completion, you will have a `liveries` subdirectory with the following tree

```
liveries/
liveries/737
liveries/737/PMDG 737-800NGXu SSW
liveries/737/PMDG 737-800NGXu BW
...etc
liveries/747
...etc
liveries/777
...etc
```

At this point I would highly recommend you **archive the entire liveries directory** and keep it as a backup as there may come a day where PMDG remove the liveries from their storage servers.
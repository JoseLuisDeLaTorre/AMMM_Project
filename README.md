# General architecture

The project consist on 3 main folders: CPLEX_project, Heuristics, and instance_generator.

1. Intance generator: it is used to generated random instances for testing the CPLEX and the Heuristics, they are based on config files and their outputs are .dat files. They can be executed as follows.

comands...

2. CPLEX is created to be a ready-to-import project for CPLEX software, so it is expected to run using the software. The data is already in the folder of CPLEX.

2. Heuristics. this folder contains greedy, GRASP, and local search implementation, they can be runned as follows:

```bash
python3 -m Heuristics.Main --configFile config.dat
```

+ Running Heuristics, require modify the configuration file at or specify one, in the configuration the options that can be selected are greedy, local search, local search strategies, localsearch policy, GRASP, GRASP alpha parameter. A .dat file in provided in the config, this .dat file is supposed to be generate previously for the instance generator.
comands...


# Validation with checker.py of all the solutions


## Script to run the checker in all generated solution for CPLEX
one file at the time
```sh
python3 checker.py CPLEX_project/data/test_500__0.dat CPLEX_project/solutions/solution500.sol
```
## Script to run the checker in all generated solutions for Heuristics comparison 

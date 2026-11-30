"""
AMMM Lab Heuristics
Main function
Copyright 2020 Luis Velasco.

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
"""

from argparse import ArgumentParser
from pathlib import Path
import os

import sys

from Heuristics.datParser import DATParser
from AMMMGlobals import AMMMException
from Heuristics.BRKGA_fwk.solver_BRKGA import Solver_BRKGA
from Heuristics.validateInputDataP2 import ValidateInputData
from Heuristics.ValidateConfig import ValidateConfig
from Heuristics.solvers.solver_Greedy import Solver_Greedy
from Heuristics.solvers.solver_GRASP import Solver_GRASP
from Heuristics.solvers.decoder_BRKGA import Decoder
from Heuristics.problem.instance import Instance
import time


class Main:
    def __init__(self, config):
        self.config = config

    def run(self, data):
        try:
            if self.config.verbose: print('Creating Problem Instance...')
            instance = Instance(self.config, data)
            if self.config.verbose: print('Solving the Problem...')

            if instance.checkInstance():
                initialSolution = None
                if self.config.solver == 'Greedy':
                    solver = Solver_Greedy(self.config, instance)
                elif self.config.solver == 'GRASP':
                    solver = Solver_GRASP(self.config, instance)
                else:
                    raise AMMMException('Solver %s not supported.' % str(self.config.solver)) 
                """                 
                if self.config.solver == 'Greedy' or self.config.solver == 'Random':
                    solver = Solver_Greedy(self.config, instance)
                elif self.config.solver == 'GRASP':
                    solver = Solver_GRASP(self.config, instance)
                elif self.config.solver == 'BRKGA':
                    verbose = self.config.verbose
                    self.config.verbose = False
                    greedy = Solver_Greedy(self.config, instance)
                    initialSolution = greedy.solve(solver='Greedy', localSearch=False)
                    self.config.verbose = verbose
                    decoder = Decoder(self.config, instance)
                    solver = Solver_BRKGA(decoder, instance)
                """
                solution = solver.solve(solution=initialSolution)
                print('Final Solution: %s' % str(solution))
                solution.saveToFile(self.config.solutionFile)
            else:
                print('Instance is infeasible.')
                solution = instance.createSolution()
                solution.makeInfeasible()
                solution.saveToFile(self.config.solutionFile) 
            return solution
        except AMMMException as e:
            print('Exception:', e)
            return 1


#if __name__ == '__test__':

path_folder = "Heuristics/config/AllAlg_configs"
configs = os.listdir(path_folder)
#print(configs)
executions_per_file = 1

quality_solutions = [0]*len(configs)
time_solutions = [0]*len(configs)

for config_file in configs:

    #config_file = os.path.join(path_folder, config_file)
    config_path = os.path.join(path_folder, config_file)

    mean_solution = 0
    mean_time = 0

    for execution in range(executions_per_file):
        print(f"Executing {config_file} - Execution {execution + 1}/{executions_per_file}")
        parser = ArgumentParser(description='AMMM Lab Heuristics')
        parser.add_argument('-c', '--configFile', nargs='?', type=Path,
                            default=config_path, help='specifies the config file')
        args = parser.parse_args()

        config = DATParser.parse(args.configFile)
        ValidateConfig.validate(config)
        inputData = DATParser.parse(config.inputDataFile)

        ValidateInputData.validate(inputData)

        if config.verbose:
            print('AMMM Lab Heuristics')
            print('-------------------')
            print('Config file %s' % args.configFile)
            print('Input Data file %s' % config.inputDataFile)

        main = Main(config)

        time_start = time.time()
        sol = main.run(inputData)
        time_end = time.time()

        mean_solution += sol.getFitness()/executions_per_file
        mean_time += (time_end - time_start)/executions_per_file
    
    quality_solutions[configs.index(config_file)] = mean_solution
    time_solutions[configs.index(config_file)] = mean_time


print("\n\nSummary of results:")
for i, config_file in enumerate(configs):
    print(f"Config file: {config_file}")
    print(f"Mean solution quality: {quality_solutions[i]}")
    print(f"Mean execution time: {time_solutions[i]} seconds")
    print("-------------------")

"""
parser = ArgumentParser(description='AMMM Lab Heuristics')
parser.add_argument('-c', '--configFile', nargs='?', type=Path,
                    default=Path(__file__).parent / 'config/config.dat', help='specifies the config file')
args = parser.parse_args()

config = DATParser.parse(args.configFile)
ValidateConfig.validate(config)
inputData = DATParser.parse(config.inputDataFile)

ValidateInputData.validate(inputData)

if config.verbose:
    print('AMMM Lab Heuristics')
    print('-------------------')
    print('Config file %s' % args.configFile)
    print('Input Data file %s' % config.inputDataFile)

main = Main(config)
sys.exit(main.run(inputData))
"""
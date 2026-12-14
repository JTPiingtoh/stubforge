import subprocess
import sys
import argparse

import loaders
loaders.install()

parser = argparse.ArgumentParser(
    prog='ProgramName',
    description='What the program does',
    epilog='Text at the bottom of help')

parser.add_argument("filename")

args = parser.parse_args()

filename = args.filename
import importlib
importlib.__import__
# find non standard modules
# go into said modules, and insert stubforge code, creating temporary modules
# run code


# load entry python file


with open(filename, "r") as entry:
    code = entry.read()

    newcode = "import stubforge\nimport loaders\nloaders.install()\n"

    for line in code.splitlines():

        newline:str     

        squished_line = ''.join(line.split())

        if "#stubforge.monitor" in squished_line:
            newline = "@stubforge.monitor"
        else:
            newline = line

        newcode += newline + "\n"

# for newcode, replace import statement with

p = subprocess.run(sys.executable, text=True, capture_output=True,
    input=newcode)


print(p.stdout)
print(p.stderr)
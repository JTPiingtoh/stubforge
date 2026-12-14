from importlib.machinery import ModuleSpec
import sys 
from importlib import invalidate_caches
from importlib.machinery import FileFinder
from importlib.abc import SourceLoader
# the custom finder needs to ignore modules that are part of pythons standard lib
# aka, code we have written.
# maybe give option to do imports from editable pip installs?
# sys.path is the way this could be done


class MOSSLoader(SourceLoader):
    def __init__(self, fullname, path):
        self.fullname = fullname
        self.path = path

    def get_filename(self, fullname):
        return self.path

    def get_data(self, path):
        print("get_data_called")
        # scan module, and add the stubforge monitor to any lines with the tag
        # TODO: check that a function is directly underneath the tag. If not then
        # ignore tag
        with open(path, "r") as f:
            data = f.read()

            newcode = "import stubforge\nimport loaders\nloaders.install()\n"

            for line in data.splitlines():
        
                newline:str     
                line.split()
                squished_line = ''.join(line.split())
        
                if "#stubforge.monitor" in squished_line:
                    newline = "@stubforge.monitor"
                else:
                    newline = line
        
                newcode += newline + "\n"
        print(newcode)
        newcode = bytes(newcode, "utf-8")

        return newcode


loader_details = MOSSLoader, [".py"]

def install():
    sys.path_hooks.insert(0, FileFinder.path_hook(loader_details))
    sys.path_importer_cache.clear()
    invalidate_caches()
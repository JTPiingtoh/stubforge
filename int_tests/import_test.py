from importlib.machinery import ModuleSpec
import sys 
from importlib import invalidate_caches
from importlib.abc import MetaPathFinder
from importlib.abc import Loader
# the custom finder needs to ignore modules that are part of pythons standard lib
# aka, code we have written.
# maybe give option to do imports from editable pip installs?
class myMetaFinder(MetaPathFinder):
    def find_spec(self, fullname, path, target=None):


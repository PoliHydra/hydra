# hydra

**HYDR**ogen embrittlement in **A**baqus FEA: a collection of tools for
the simulation of hydrogen embrittlement by means cohesive elements and
Abaqus user subroutines.


## Directory structure

* `abafortran`: *hydra* Abaqus user subroutines
* `abapython`: *hydra* Abaqus python utilities
* `hydra-utils`: *hydra* generic python utilities
* `verification`: verification examples for testing *hydra*
* `examples`: example problems illustrating *hydra* capabilities
* `utils`: useful python utilities, not directly linked to *hydra*

# Installing and running the examples

*hydra* is a collection of utilities which can be used without the
need of a proper installation, however some prerequisites are needed:

- an
  [Abaqus/Standard](https://www.3ds.com/products-services/simulia/products/abaqus/abaqusstandard/)
  installation with a supported FORTRAN compiler. The present *hydra*
  version has been tested with Abaqus versions from 6.12-1 to 2017.
- a fairly recent [python](https://www.python.org) installation, in addition
  to the python version shipped with Abaqus. Currently version 2.7 or
  3.6 are suggested.
  
For the example problems in the `examples` and `verification`
directories a `README` file is present, with step-by-step instructions
for executing the described analyses. These instructions are written
under the assumption that all examples are run within the example
directory itself.

## Compatibility issues

- symlinks: the source distribution contains [symbolic
  links](https://en.wikipedia.org/wiki/Symbolic_link). When Git's
  [`core.symlinks`](https://git-scm.com/docs/git-config#Documentation/git-config.txt-coresymlinks)
  setting is `false`, Git checks out symbolic links as small text files
  containing the target path. This can occur on systems where symlinks
  are unavailable or disabled. In such cases, replace each of these text
  files with a copy of its target file, resolving the target path relative
  to the directory containing the text file.


from unittest import main, TextTestRunner
from sys import argv
from . import MyTestOutput


if __name__ == '__main__':
    # Set the module to None so that unittest does not look inside myself for the tests
    main(module=None, argv=argv, testRunner=TextTestRunner(resultclass=MyTestOutput, verbosity=2))

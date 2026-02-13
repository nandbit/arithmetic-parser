
from abc import ABC

from error import Error


class ErrorReporter(ABC):

    @classmethod
    def report(cls, error: Error):
        print(error.message)
        exit(65)
    


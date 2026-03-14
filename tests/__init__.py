
from unittest import TextTestResult

class MyTestOutput(TextTestResult):
    def startTest(self, test):
        super(TextTestResult, self).startTest(test)
        if self.showAll:
            self.stream.write(self.getDescription(test))
            self.stream.write(" ... ")
            self.stream.writeln()
            self.stream.flush()
            self._newline = True

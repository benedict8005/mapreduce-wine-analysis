#https://github.com/astan54321/PA3/blob/44628868dcc7f00feec9e4c4bdb9391558391ac7/problem2_3.py

from mrjob.job import MRJob
from mrjob.step import MRStep
import re

DATA_RE = re.compile(r"[\w.-]+")


class MRProb2_4(MRJob):


    def steps(self):
        return [
            MRStep(mapper=self.mapper_get_quality_alcohol,
                   reducer=self.reducer_get_avg)
        ]

    def mapper_get_quality_alcohol(self, _, line):
        # yield each petal width
        data = DATA_RE.findall(line)
        if len(data) == 12:
            avg_quality = int(data[11])
            alcohol_content = float(data[10])
            yield (avg_quality, alcohol_content)

    def reducer_get_avg(self, key, values):
        # get max of the petal widths
        size, total = 0, 0
        for val in values:
            size += 1
            total += val
        avg_alcohol = round(total / size, 2)

        yield (f"Wine Quality {key}",
           f"Average Alcohol Content: {avg_alcohol}%")
if __name__ == '__main__':
    MRProb2_4.run()

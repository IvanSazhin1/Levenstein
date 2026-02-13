import logging
import time
import docx
from fuzzywuzzy import fuzz
import Levenshtein

logging.basicConfig(filename='app.log', filemode = 'w', level = logging.INFO)


d1 = docx.Document('1.docx')
d2 = docx.Document('2.docx')

for paragraph in d1.paragraphs:
    d1 = paragraph.text

for paragraph in d2.paragraphs:
    d2 = paragraph.text

start = time.perf_counter()
a = fuzz.ratio('d1', 'd2')
print(a)
end = time.perf_counter()
logging.info(f'Функция fuzz.ratio выполнена за {end-start}')



start = time.perf_counter()
sim = Levenshtein.ratio('d1', 'd2')
print(sim*100)
end = time.perf_counter()
logging.info(f'Функция Levenshtein.ratio выполнена за {end-start}')

start = time.perf_counter()
dist = Levenshtein.distance('d1', 'd2')
print(dist)
end = time.perf_counter()
logging.info(f'Функция Levenshtein.distance выполнена за {end-start}')

dist_calc = Levenshtein.distance(d1, d2)

sim = Levenshtein.ratio(d1, d2)
print(sim * 100)

dist = Levenshtein.distance(d1, d2)
print(dist)

print(f"The Levenshtein distance between {d1} and {d2} is : {dist_calc}")

def levenstein(d1, d2):
    n, m = len(d1), len(d2)
    if n > m:
        d1, d2 = d2, d1
        n, m = m, n

    current_row = range(n + 1)
    for i in range(1, m + 1):
        previous_row, current_row = current_row, [i] + [0] * n
        for j in range(1, n + 1):
            add, delete, change = previous_row[j] + 1, current_row[j - 1] + 1, previous_row[j - 1]
            if d1[j - 1] != d2[i - 1]:
                change += 1
            current_row[j] = min(add, delete, change)

    return current_row[n]
print(levenstein(d1, d2))

start = time.perf_counter()
print(levenstein(d1, d2))
end = time.perf_counter()
logging.info(f'Функция Levenshtein(наш) выполнена за {end-start}')
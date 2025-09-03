import matplotlib.pyplot as plt
import numpy as np

# file1에 first.txt 파일 로드
#  x , y 값 지정
file1 = np.loadtxt('first.txt')
x1 = np.arange(len(file1))
y1 = file1

# file2에 anneal.txt 파일 로드
#  x , y 값 지정
file2 = np.loadtxt('anneal.txt')
x2 = np.arange(len(file2))
y2 = file2

# 그래프 그리기
plt.figure()
plt.plot(x1, y1)
plt.plot(x2, y2)
plt.xlabel('Number of Evaluations')
plt.ylabel('Tour Cost')
plt.title('Search Performance (TSP-100)')
plt.legend(['First-Choice HC', 'Simulated Annealing'])
plt.show()

import random
import numpy as np
import matplotlib.pyplot as plt
matrix = [[random.randint(0,50) for _ in range(3)] for _ in range(3)]
matrix_numpy = np.random.randint(1,11,size=(3,3))
print(matrix_numpy)

num_tickets = int(input("How many tickets do you want to buy?"))
numbers_per_ticket = 7
all_tickets = []
for _ in range(num_tickets):
    ticket = np.random.choice(range(1,100), numbers_per_ticket,replace=False)
    all_tickets.append(ticket)

ratings_monthly = np.array([
    [2, 5, 0, 3, 1],
    [4, 1, 5, 2, 0],
    [0, 3, 2, 5, 4],
    [1, 4, 3, 0, 2],
    [5, 0, 1, 4, 3],
    [2, 2, 4, 1, 5],
    [3, 5, 0, 2, 4],
    [1, 0, 4, 3, 5],
    [4, 3, 2, 1, 0],
    [0, 5, 3, 2, 1],
    [2, 1, 0, 4, 5],
    [5, 3, 4, 0, 2]
])

months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

movies = [
    "Inception",
    "Spirited Away",
    "The Shawshank Redemption",
    "Parasite",
    "Interstellar"
]

plt.figure()

for index, movie in enumerate(movies):
    movie_ratings = ratings_monthly[:,index]
    plt.plot(months,movie_ratings,marker = 'o',label = movie)

plt.show()
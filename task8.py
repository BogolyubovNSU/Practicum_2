friends, candies = map(int, input('Сколько у Буратино друзей и конфет в кульке?\n').split())
print(candies // (friends + 1))
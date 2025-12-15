import heapq

def count_min_connection_cost(lengths: list[int]):
  if not lengths or len(lengths) == 1:
    return 0
  
  heapq.heapify(lengths)

  total = 0

  while len(lengths) > 1:
    first = heapq.heappop(lengths)
    second = heapq.heappop(lengths)

    cost = first + second
    total += cost

    heapq.heappush(lengths, cost)

  return total

if __name__=="__main__":

  lengths_list = [6, 4, 9, 11]

  print(count_min_connection_cost(lengths_list))
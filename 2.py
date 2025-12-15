import heapq

def merge_k_lists(lists: list):
  if not lists:
    return []
  if len(lists) == 1:
    return lists[0]
  
  heap = []

  for idx, curr_list in enumerate(lists):
    if curr_list:
      heapq.heappush(heap, (curr_list[0], idx, 0))

  res = []

  while heap:
    val, list_idx, el_idx = heapq.heappop(heap)
    res.append(val)

    if el_idx + 1 < len(lists[list_idx]):
      heapq.heappush(heap, (lists[list_idx][el_idx + 1], list_idx, el_idx + 1))
      
  return res

if __name__=="__main__":

  lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
  merged_list = merge_k_lists(lists)
  print("Відсортований список:", merged_list)
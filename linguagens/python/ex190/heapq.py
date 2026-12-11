import heapq

heap = []

heapq.heappush(heap, -10)
heapq.heappush(heap,-30)
heapq.heappush(heap, -20)

maior = -heapq.heappop(heap)

print(maior)
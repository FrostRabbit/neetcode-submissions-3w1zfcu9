class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        min_price = [-1] * n
        min_price[src] = 0
        for i in range(k+1):
            pre = min_price.copy()
            for x, y, p in flights:
                if pre[x] == -1:
                    continue
                else:
                    new_price = pre[x] + p
                    if min_price[y] == -1:
                        min_price[y] = new_price
                    else:
                        min_price[y] = min(min_price[y], new_price)
    
        return min_price[dst]
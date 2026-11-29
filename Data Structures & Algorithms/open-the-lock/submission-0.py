
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if "0000" in deadends:
            return -1
        if target == "0000":
            return 0

        visited = set(deadends)
        if target in visited:
            return -1

        q = deque([target])
        visited.add(target)
        dist = 0

        while q:
            dist += 1
            for _ in range(len(q)):
                nodo = q.popleft()

                for i in range(4):
                    cifra = int(nodo[i])
                    for delta in (-1, 1):
                        nuova_cifra = (cifra + delta) % 10
                        nuovo_stato = nodo[:i] + str(nuova_cifra) + nodo[i + 1 :]

                        if nuovo_stato == "0000":
                            return dist

                        if nuovo_stato not in visited:
                            visited.add(nuovo_stato)
                            q.append(nuovo_stato)

        return -1
            


                

                
        
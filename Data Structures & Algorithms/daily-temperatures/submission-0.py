class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        current = []

        result = [0 for _ in range(len(temperatures))]

        for day in range(len(temperatures)):
            while current and temperatures[day] > temperatures[current[-1]]:
                waiting_day = current.pop()
                result[waiting_day] = day - waiting_day
            current.append(day)
        
        return result

        
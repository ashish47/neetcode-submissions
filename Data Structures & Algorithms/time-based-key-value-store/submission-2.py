from bisect import bisect, bisect_left
class TimeMap:

    def __init__(self):
        self.history_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.history_map:
            self.history_map[key] = [[timestamp, value]]
        else:
            set_ind = bisect(self.history_map[key], timestamp, key = lambda x:x[0])
            self.history_map[key].insert(set_ind, [timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.history_map:
            return ""
        value_list = self.history_map[key]
        # print(value_list)
        get_ind = bisect(value_list, timestamp, key = lambda x:x[0])
        # print(get_ind)
        # print(value_list)
        if get_ind == 0:
            return ""
        return value_list[get_ind - 1][1]


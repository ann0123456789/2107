class Statistics:
    def sum(self, data):
        total = 0
        for num in data:
            total += num
        return total if data else None

    def mean(self, data):
        if data:
            mean_value = self.sum(data) / len(data) 
            return mean_value 
        return None
        
    def minimum(self, data):
        if data:
            min_value = data[0]
            for num in data:
                if num < min_value:
                    min_value = num
            return min_value
        return None

    def maximum(self, data):
        if data:
            max_value = data[0]
            for num in data:
                if num > max_value:
                    max_value = num
            return max_value
        return None
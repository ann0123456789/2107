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
        return None

    def maximum(self, data):
        return None

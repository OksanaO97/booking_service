class SomeData:
    def get_some_data(self, count: int = 2):
        data_list = []
        for i in range(count):
            data_list.append(f"count {i}")
        return ",".join(data_list)



# print(get_some_data(5))
import unittest



# def fun_type_sum(var_1, var_2):
#     return var_1 + var_2
class Queue:
    FIFO = 'FIFO'
    LIFO = 'LIFO'
    STRATEGIES = ['FIFO', 'LIFO']





    def __init__(self, strategy: str = FIFO):
        self.strategy = strategy
        self.storage = []
        if strategy not in self.STRATEGIES:
            raise TypeError


    def add(self, client_id):
        self.storage.append(client_id)

    def retrieve_client_from_queue(self):
        if self.storage:
            if self.strategy == self.FIFO:
                return self.storage.pop(0)
            return self.storage.pop()

    def retrieve_count_client_from_queue(self):
        return len(self.storage)











class TestUserBookingQueue(unittest.TestCase):
    pass
    """
    Реализовать очередь бронирования записей пользователя FIFO LIFO
    есть ли вообще очередь?
    есть ли стратегия в очереди?
    добавить запись в очередь
    удалить запись из очереди
    """

    def setUp(self):
        self.queue = Queue('FIFO')

    def test_queue_exists(self):
        Queue()


    def test_queue_strategy_exists(self):
        Queue('FIFO')

    def test_queue_invalid_strategy(self):
        with self.assertRaises(TypeError):
            Queue('FIFA')

    def test_add_client_id_to_queue(self):
        test_client_id = 4
        self.queue.add(test_client_id)
        retrieve_client_id = self.queue.retrieve_client_from_queue()
        self.assertEqual( test_client_id, retrieve_client_id)

    def test_not_exist_client_in_queue(self):
        none_storage_client_response_value = None
        client_id = self.queue.retrieve_client_from_queue()
        self.assertEqual(client_id, none_storage_client_response_value)


    def test_add_many_client_in_queue(self):
        test_client_id_1 = 1
        test_client_id_2 = 2
        test_client_id_3 = 3
        test_client_id_4 = 4
        client_id_list = [test_client_id_1, test_client_id_2, test_client_id_3, test_client_id_4]
        for client_id in client_id_list:
            self.queue.add(client_id)

        for client_id in client_id_list:
            client = self.queue.retrieve_client_from_queue()
            self.assertEqual(client, client_id)



    def test_get_count_client_in_queue(self):
        test_client_id_1 = 1
        test_client_id_2 = 2
        test_client_id_3 = 3
        test_client_id_4 = 4
        client_id_list = [test_client_id_1, test_client_id_2, test_client_id_3, test_client_id_4]
        for client_id in client_id_list:
            self.queue.add(client_id)


        client_id = self.queue.retrieve_client_from_queue()
        self.assertEqual(1, client_id)
        count_clients = self.queue.retrieve_count_client_from_queue()
        count_client_after_one_remove = len(client_id_list) - 1
        self.assertEqual(count_clients, count_client_after_one_remove)





    # def setUp(self):
    #     self.string_value_upper='FOO'
    #
    # def test_upper(self):
    #     self.assertEqual('foo'.upper(), 'FOO')
    #
    # def test_isupper(self):
    #     self.assertTrue(self.string_value_upper.isupper())
    #     self.assertFalse('Foo'.isupper())
    #
    # def test_split(self):
    #     s = 'hello world'
    #     self.assertEqual(s.split(), ['hello', 'world'])
    #     # check that s.split fails when the separator is not a string
    #     with self.assertRaises(TypeError):
    #         s.split(2)
    #
    # def test_sum(self):
    #     self.assertEqual(fun_type_sum(2, 1), 3)
    #     self.assertEqual(fun_type_sum('2', '1'), '21')
    #     with self.assertRaises(TypeError):
    #         fun_type_sum(2, '1')






if __name__ == '__main__':
    unittest.main()
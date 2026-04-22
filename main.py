class Message:
    def __init__(self, text):
        self.text = text

class MessageQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, message):
        self.queue.append(message)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        else:
            return None

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            return None

class MessageQueueSystem:
    def __init__(self):
        self.queues = {}

    def create_queue(self, name):
        self.queues[name] = MessageQueue()

    def delete_queue(self, name):
        if name in self.queues:
            del self.queues[name]

    def send_message(self, queue_name, message):
        if queue_name in self.queues:
            self.queues[queue_name].enqueue(message)

    def receive_message(self, queue_name):
        if queue_name in self.queues:
            return self.queues[queue_name].dequeue()
        else:
            return None

def main():
    system = MessageQueueSystem()
    system.create_queue("queue1")
    system.create_queue("queue2")

    message1 = Message("Hello, world!")
    message2 = Message("Hello, queue!")

    system.send_message("queue1", message1)
    system.send_message("queue2", message2)

    print(system.receive_message("queue1").text)
    print(system.receive_message("queue2").text)

    system.delete_queue("queue1")
    system.delete_queue("queue2")

if __name__ == "__main__":
    main()
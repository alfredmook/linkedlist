"""cq.py

# Circular Queue

This module defines the CircularQueue data type
"""
############################### 72 chars ###############################

class IsEmptyError(Exception):
    "Data Structure is full -meng pin💔💔💔"

class IsFullError(Exception):
    "Data Structure is empty -alfred 😭"
    
class CircularQueue:
    """Circular Queue implemented as Array.

    Methods
        - enqueue(item)
          Adds item at the end of the queue.

        - dequeue()
          Returns the first item in the queue.
    """

    def __init__(self, size: int):
        self.size = size
        self.head = -1
        self.tail = 0
        self.circle = [None] * self.size

    def __repr__(self) -> str:
        return f"CircularQueue({self.size})"

    def enqueue(self, item: tuple[int, int]) -> None:
        """Add item at the end of the queue.

        Arguments
            - item
              The item to be added.

        Return
            None
        """
        if self.head == -1:
            self.head = 0
        if self.tail == -1: #CQ is full
            raise PinPin("nuh uh") 
        else:
            self.circle.insert(self.tail, item)
            self.tail = (self.tail + 1) % self.size
            if self.tail == self.head: #CQ is full
                self.tail = -1


    def dequeue(self) -> tuple[int, int]:
        """Return the item at the head of the queue.

        Arguments
            None

        Return
            item
        """
        if self.head == -1:
           raise PinPin
        value = self.circle.pop(self.head)
        if (self.head + 1) % self.size == self.tail: # 1 element left
            self.head = -1
        return value


if __name__ == "__main__":
    # Write any test code here and run it with
    # `python cq.py`
    pass

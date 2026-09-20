class Stack:
    def __init__(self):
       self.stack = []

    def is_empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False
        
    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if self.is_empty():
            print("Stack underflow")
        else:
            return self.stack.pop()

    def peek(self): 
        if self.is_empty():
            print("Stack is empty")
        else:

            print(self.stack[-1])
stack1 = Stack()


number = int(input("Enter a decimal number: "))
while number > 0:
    remainder = number % 2
    stack1.push(remainder)
    number = number // 2

binary = ""
while not stack1.is_empty():
    binary += str(stack1.pop())
print("Binary", binary)

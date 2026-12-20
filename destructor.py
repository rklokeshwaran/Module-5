class Demo:
    def __init__(self):
        self.status="Alive"
        print(self.status)
    def __del__(self):
        print("object is destroyed")
d=Demo()
del d
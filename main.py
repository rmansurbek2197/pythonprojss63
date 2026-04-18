class Middleware:
    def __init__(self):
        self.handlers = []

    def add_handler(self, handler):
        self.handlers.append(handler)

    def remove_handler(self, handler):
        self.handlers.remove(handler)

    def execute(self, request):
        for handler in self.handlers:
            request = handler(request)
        return request

class Handler:
    def __init__(self, name):
        self.name = name

    def __call__(self, request):
        print(f"Handle {self.name} for request {request}")
        return request

class Request:
    def __init__(self, data):
        self.data = data

middleware = Middleware()
handler1 = Handler("Handler1")
handler2 = Handler("Handler2")

middleware.add_handler(handler1)
middleware.add_handler(handler2)

request = Request("Hello World")
response = middleware.execute(request)

print(f"Response: {response.data}")
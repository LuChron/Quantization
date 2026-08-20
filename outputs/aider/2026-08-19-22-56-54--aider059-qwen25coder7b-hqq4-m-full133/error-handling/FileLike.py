class FileLike:
    def open(self):
        self.closed = False

    def close(self):
        self.closed = True

    def do_something(self):
        if self.closed:
            raise Exception("File is closed")
        else:
            print("Doing something")

    def is_closed(self):
        return self.closed

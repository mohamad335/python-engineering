class Book:
    def __init__(self,title,pages):
        self.title = title
        self.pages = pages
    def __len__(self):
        return self.pages
    def __str__(self):
        return f"the book name is :{self.title} and its pages number is :{self.pages}"
    #we use this for debuggers and programers to see the code of the object
    def __repr__(self):
        return f"book('{self.title}',{self.pages})"
    def __eq__(self,other):
        return self.pages == other.pages
    def __iter__(self):
        return self
    def __next__(self):
        if self.pages > 0:
            self.pages -= 1
            return self.pages
        else:
            raise StopIteration

        
    


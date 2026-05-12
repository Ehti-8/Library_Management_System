class Book:
    def __init__(self, id, title, author, price, stock=1):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.stock = stock

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "price": self.price,
            "stock": self.stock
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        return cls(
            id=data.get('id'),
            title=data.get('title'),
            author=data.get('author'),
            price=data.get('price'),
            stock=data.get('stock', 1)
        )

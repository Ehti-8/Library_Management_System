class Transaction:
    def __init__(self, id, book_id, user_id, transaction_date, type):
        self.id = id
        self.book_id = book_id
        self.user_id = user_id
        self.transaction_date = transaction_date
        self.type = type

    def to_dict(self):
        return {
            "id": self.id,
            "book_id": self.book_id,
            "user_id": self.user_id,
            "transaction_date": self.transaction_date,
            "type": self.type
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        return cls(
            id=data.get('id'),
            book_id=data.get('book_id'),
            user_id=data.get('user_id'),
            transaction_date=data.get('transaction_date'),
            type=data.get('type')
        )

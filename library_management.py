class libraryitem:
    def __init__(self,item_id,title):
        self.item_id = item_id
        self.title = title
        self.is_borrowed = False
    def get_status(self):
        return "borrowed" if self.is_borrowed else "Avaliabele"
    def get_details(self):
        return f"{self.item_id}| {self.title} | status:{self.get_status()}"
class book(libraryitem):
    def __init__(self, item_id, title,author):
        super().__init__(item_id, title)
        self.author = author
    def get_details(self):
        return f"{self.item_id}| {self.title} by {self.author}  status:{self.get_status()}"

class Member:
    def __init__(self,member_id,name):
        self.member_id = member_id
        self.name = name
        self.borrowed_items = []
    def borrow_item(self,item):
        if item not in self.borrowed_items:
            self.borrowed_items.append(item)
        else:
            return f"this item is borrowed"
    def return_item(self,item):
        if item in self.borrowed_items:
            self.borrowed_items.remove(item)
        else:
            return "this ietem is not found"
    def show(self):
        print(f"Member:{self.name} (id:{self.member_id})\n borrowed item:")
        if not self.borrowed_items:
            print("not borrowed_item yet. ")
        else:
            for item in self.borrowed_items:
                print(f"- {item.get_details()}")
                
my_book = book("b393", "power of habits", "abdallah mostafa")
member1 = Member("m01", "abdallah mostafa abdo")

member1.borrow_item(my_book)
member1.show()
my_book2 = book("b39", "power of habits", "abdallah tafa")
member2 = Member("m0", "abdallah mostafa o")

member2.borrow_item(my_book2)
member2.show()
        
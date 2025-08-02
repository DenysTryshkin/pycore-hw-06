from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, name):
           if not name:
                  raise ValueError("Name cannot be empty!")
           super().__init__(name)

class Phone(Field):
      def __init__(self, phone):
            if not phone.isdigit() or len(phone) != 10:
                  raise ValueError("Number must contain exactly 10 digits!")
            super().__init__(phone)

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, number):
          self.phones.append(Phone(number))

    def remove_phone(self, number):
          for phone in self.phones:
                if phone.value == number:
                      self.phones.remove(phone)

    def edit_phone(self, old_number, new_number):
          for phone in self.phones:
                if phone.value == old_number:
                      phone.value = new_number

    def find_phone(self, number):
            for phone in self.phones:
                if phone.value == number:
                      return phone
            raise ValueError("Phone not found!")

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def __init__(self):
        super().__init__()

    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError(f"Record with name '{name}' not found")
book = AddressBook()

john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")


book.add_record(john_record)

jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

for name, record in book.data.items():
        print(record)

john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)

found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")

book.delete("Jane")

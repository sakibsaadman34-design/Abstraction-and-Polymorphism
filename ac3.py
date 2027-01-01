class India:
    def Capital(self):
        print("New Delhi is the capital city of India.")

    def Language(self):
        print("Hindi is the most widely spoken language in India.")

    def Type(self):
        print("India is a Developing Country.")

class USA:
    def Capital(self):
        print("Washington, D.C. is the capital city of U.S.A.")

    def Language(self):
        print("English is the most widely spoken language in U.S.A.")

    def Type(self):
        print("U.S.A. is a developed country.")

obj_ind = India()
obj_usa = USA()

for country in (obj_ind, obj_usa):
    country.Capital()
    country.Language()
    country.Type()
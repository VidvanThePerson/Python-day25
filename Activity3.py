class India():
    #Statements to be printed for INDIA
    def capital(self):
        print("New Delhi is the capital state of INDIA")
    def language(self):
        print("Hindi is the most spoken language of INDIA")
    def type(self):
        print("INDIA is a DEVELOPING country")
class USA():
    #Statements to be printed for USA
    def capital(self):
        print("Washington, D.C. is the capital of USA")
    def language(self):
        print("English is the most spoken language of USA")
    def type(self):
        print("USA is a DEVELOPED country")
#Creating objects
obj_ind = India()
obj_usa = USA()
#Printing every function in the class
for country in (obj_ind,obj_usa):
    country.capital()
    country.language()
    country.type()
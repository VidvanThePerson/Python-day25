class Berry():
    def Features(self):
        print("Berries are normaly brightly colored and are juicy")
    def Taste(self):
        print("Most berries are sweet, whereas some might be sour depending on ripeness")
    def Classification(self):
        print("Berries develop from a single flower with seeds in it's flesh and contains no hardpit/stone.")
class Vegetables:
    def Features(self):
        print("Vegetables have low calories but have high nutritional value")
    def Taste(self):
        print("Vegetables have a mix of tastes, going between Sweet to bitter")
    def Classification(self):
        print("Vegetables usually have a certain edible part of the plant which is how their classified")
obj_Berry = Berry()
obj_Vegetables = Vegetables()
for Edibles in (obj_Berry,obj_Vegetables):
    Edibles.Features()
    Edibles.Taste()
    Edibles.Classification()
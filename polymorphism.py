# # class Car:
# #     def __init__(self,brand,model):
# #         self.brand=brand;
# #         self.model=model;
  
# #     def move(self):
# #         print("Drive!")


# # class Boat:
# #     def __init__(self,brand,model):
# #         self.brand=brand;
# #         self.model=model;

# #     def move(self):
# #         print("sail!")

# # class Plane:
# #     def __init__(self,brand,model):
# #         self.brand=brand;
# #         self.model=model;

# #     def move(self):
# #         print("fly")

# # car1=Car("ford","mustang")
# # boat=Boat("Ibize","Touring 20")
# # plane=Plane("boeing","747")

# # for x in (car1,boat,plane):
# #     x.move()

# class Vehicle:
#     def __init__(self,brand,model):
#         self.brand=brand;
#         self.brand=model;
    
#     def move(self):
#         print("move!")

# class Car(Vehicle):
#     pass

# class Boat(Vehicle):
#     def move(self):
#         print("sail!");

# class Plane(Vehicle):
#     def move(self):
#         print("fly!")


# car1=Car("ford","mustang")
# boat=Boat("Ibize","Touring 20")
# plane=Plane("boeing","747")



# for x in (car1, boat, plane):
#   print(x.brand)
# #   print(x.model)
#   x.move()

import datetime

x = datetime.datetime.now()
print(x)



x = datetime.datetime(2018, 6, 1)

print(x.strftime("%B"))

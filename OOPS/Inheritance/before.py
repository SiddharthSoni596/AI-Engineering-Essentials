from dataclasses import dataclass

@dataclass
class HourlyEmployees:
    name: str
    id: int
    commission: float
    contracts_landed: int
    pay_rate: float
    hourly_worked: float
    employee_cost: float


# class Point:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def __str__(self):
#         return f"<{self.x},{self.y}>"
#     def scaleBy2x(self):
#         self.x = self.x * 2
#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y
#
# p1 = Point(2,2)
# p2 = Point(2,2)
# print(f"Memory address of p1 is : {id(p1)}\nMemory address of p2 is : {id(p2)}")
# print(p1 == p2)
# # print(p1.x , p2.x)
# # p1.scaleBy2x()
# # print(p1.x , p2.x)
# @dataclass
# class Point_DC:
#     x: int
#     y: int
#
# p1 = Point_DC(2,2)
# p2 = Point_DC(2,2)
# print(p1,p2)
# print(p1 == p2)

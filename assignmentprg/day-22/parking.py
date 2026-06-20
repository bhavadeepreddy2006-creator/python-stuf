'''
Problem Statement
A company parking area manages different types of vehicles. Create a system using OOP
concepts where 
Vehicle is the base class. 
Car , Bike , and Truck inherit from Vehicle .
Each vehicle stores: vehicle number, owner name, and parking hours.
Parking charges: Car → ₹30/hour, Bike → ₹15/hour, Truck → ₹50/hour.
Tasks:
Store multiple vehicles in an array/list.
Calculate total parking revenue.
Print vehicle-wise bill details.
Find the vehicle with highest parking bill.
Input Format
First line contains integer 
Next 
N lines contain: 
parking_hours
Output Format
N .
vehicle_type vehicle_number owner_name
Print Individual parking bills, Total revenue, and Highest bill vehicle.
Concepts Used: Inheritance, Method overriding, Arrays/Lists, Polymorphism
'''
# program to make a parking system ussinf oops
from abc import ABC,abstractmethod
class vehicle(ABC):
    def __init__(self,vehicale_num,owner_name,parking_hours):
        self.vehicale_num = vehicale_num
        self.owner_name = owner_name 
        self.parking_hours = parking_hours
    @abstractmethod
    def cal_parking(self,amt):
        pass

class car(vehicle):
    def cal_parking(self,amt):
        return self.parking_hours*amt

class bike(vehicle):
    def cal_parking(self,amt):
        return self.parking_hours*amt

class truck(vehicle):
    def cal_parking(self, amt):
        return self.parking_hours*amt

n = int(input())
bill = []
bamt = []
for _ in range(n):
    vehicale_type, vehicle_num, owner_name ,parking_hours = input().split()
    parking_hours = int(parking_hours)
    vehicale_type.lower()
    if vehicale_type == "car":
        obj = car( vehicle_num, owner_name ,parking_hours )
        b = obj.cal_parking(30)
    elif vehicale_type == "bike":
        obj = bike( vehicle_num, owner_name ,parking_hours )
        b = obj.cal_parking(15)
    elif vehicale_type == "truck":
        obj = truck( vehicle_num, owner_name ,parking_hours )
        b = obj.cal_parking(50)
    bill.append(obj)
    bamt.append(b)
for i in bill:
    formatted_name = obj.self.title()
    print(formatted_name, b )
print(sum(bamt))
print()
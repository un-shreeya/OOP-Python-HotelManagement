'''
1. Manage Rooms: Each room should have a number, type (Standard/Deluxe/Suite), price, and availability status.
2. Customer Bookings: Customers can book an available room for given check-in/check-out dates, and view/cancel their bookings.
3. Prevent Double Booking: A room cannot be booked by more than one customer at the same time.
4. Hotel Operations: The hotel should be able to list available rooms, create bookings, and handle cancellations.
5. Booking Management & Reporting
    The system should allow tracking of all bookings (past, current, upcoming) and generate simple summaries, such as:
    ->Total number of rooms booked.
    ->Total revenue generated.
    ->Current occupancy rate.
'''
from datetime import datetime as dt

class Room:
    def __init__(self, room_number, room_type, price,available):
        self.room_number=room_number
        self.room_type=room_type
        self.price=price
        self._available=True
    def is_available(self):
        return self._available
    def mark_booked(self):
        self._available=False
    def mark_available(self):
        self._available=True
    def __str__(self):
        status=""
        if self._available:
            status="Available"
        else:
            status="Booked"
        return f"Room Number: {self.room_number} || Room type: {self.room_type} || Price: {self.price} || Status:{status}\n"

class Customer:
    def __init__(self, cname,room,check_in,check_out):
        self.cname=cname
        self.room=room
        self.__total_cost=0
        self.check_in=check_in
        self.check_out=check_out
        self.calculate_cost()
        self.room.mark_booked()
    def calculate_cost(self):
        days=(self.check_out-self.check_in).days
        if days<=0:
            days=1
        self.__total_cost=days*self.room.price
    def get_cost(self):
        return self.__total_cost
    def cancel_booking(self):
        self.room.mark_available()
    def __str__(self):
        return f"Customer name: {self.cname} || Room number: {self.room.room_number} {self.room.room_type}\nCheck in: {self.check_in.strftime("%d.%m.%y")} || Check out: {self.check_out.strftime("%d.%m.%y")}\nTotal Cost:{self.__total_cost}"

rooms=[]
bookings=[]
while True:
    print("1. Manage rooms\n2. Manage Customer Bookings\n3. Reports\n4. Exit\n")
    choice=input("Enter 1,2,3 or 4: ")
    if choice=='1':
        while True:
            print("1. Add a room\n2. Show all rooms.\n3. Mark room as booked.\n4. Mark room as available.\n5.Back to main menu\n")
            a=input("Enter 1,2,3,4 or 5: ")
            if a=='1':
                rno=int(input("Input room number: "))
                rtype=input("Enter room type(Standard/Deluxe/Suite): ")
                rprice=float(input("Enter price of room: "))
                avail=True
                r=Room(rno,rtype,rprice,avail)
                rooms.append(r)

            elif a=='2':
                if len(rooms)==0:
                    print("No rooms.")
                else:
                    for x in rooms:
                        print(x)

            elif a=='3':
                rno=int(input("Input room number: "))
                marked=False
                for x in rooms:
                    if x.room_number==rno:
                        if x.is_available():
                            x.mark_booked()
                            print(f"Room number {x.room_number} has been booked successfully.\n")
                        else:
                            print(f"Room number {x.room_number} has already been booked. Try another room.\n")
                        marked=True
                        break
                if not marked:
                    print("Room number not found\n")
            
            elif a=='4':
                rno=int(input("Input room number: "))
                av=False
                for x in rooms:
                    if x.room_number==rno:
                        if not x.is_available():
                            x.mark_available()
                            print(f"Room number {x.room_number} is available.\n")
                        else:
                            print(f"Room number {x.room_number} is already available.\n")
                        av=True
                        break
                if not av:
                    print("Room number not found.\n")

            elif a=='5':
                print("Returning back to main menu..\n")
                break
            else:
                print("Invalid option. Try again.\n")
    elif choice=='2':
        while True:
            print("1. Create Booking\n2. View All Bookings\n3. Cancel a Booking\n4. Back to Main Menu\n")
            a=input("Enter 1,2,3 or 4: ")
            if a=='1':
                cname=input("Enter customer name: ")
                room=int(input("Enter room number: "))
                selected=None
                for x in rooms:
                    if x.room_number==room:
                        selected=x
                        break
                if not selected:
                    print("Room not found.\n")
                else:
                    try:
                        chkin=input("Enter check in date(dd.mm.yy format): ")
                        chkout=input("Enter check out date(dd.mm.yy format): ")
                        check_in=dt.strptime(chkin,"%d.%m.%y")
                        check_out=dt.strptime(chkout,"%d.%m.%y")

                        double_booked=False
                        for y in bookings:
                            if y.room.room_number==room:
                                if not (check_out<=check_in or check_in>=y.check_out):
                                    double_booked=True
                                    break
                        if double_booked:
                            print("Room is already booked for the selected dates.\n")
                        else:
                            booking=Customer(cname,selected,check_in,check_out)
                            bookings.append(booking)
                            print("Booked successfully.\n",booking,"\n")
                    except ValueError:
                        print("Invalid date/fomat.(dd.mm.yy format)\n")

            elif a=='2':
                if len(bookings)==0:
                    print("No bookings.\n")
                else:
                    for x in bookings:
                        print(x)

            elif a=='3':
                name=input("Enter customer name: ")
                cancel=False
                for x in bookings:
                    if x.cname==name:
                        x.cancel_booking()
                        bookings.remove(x)
                        print("Booking cancelled successfully.\n")
                        cancel=True
                        break
                if cancel==False:
                    print("Booking not found for customer name.\n")

            elif a=='4':
                print("Back to main menu.\n")
                break
            else:
                print("Invalid option. Please try again.\n")
    elif choice=='3':
        while True:
            print("1. Total number of rooms booked\n2. Total revenue generated.\n3. Current occupancy rate\n4. Back to Main Menu\n")
            b=input("Enter 1,2,3 or 4: ")
            if b=='1':
                print("Total number of bookings: ",len(bookings))
            elif b=='2':
                total_revenue=0
                for x in bookings:
                    total_revenue+=x.get_cost()
                print("total revenue: ",total_revenue)
            elif b=='3':
                booked=0
                count=len(rooms)
                occ_rate=0
                for x in rooms:
                    if not x.is_available():
                        booked+=1
                if count>0:
                    occ_rate= (booked/count)*100
                else:
                    occ_rate=0
                print("Current occupancy rate: ",occ_rate)

            elif b=='4':
                print("Back to main menu.\n")
                break
            else:
                print("Invalid option. Please try again.\n")
    elif choice=='4':
        print("Exiting program...\n")
        break
    else:
        print("Invalid option. Try again.\n")



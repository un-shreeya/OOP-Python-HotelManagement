Hotel Management System (Beginner Python OOP)
----------------------------------------------
Description:
-----------
A simple command-line Hotel Management application built in Python using Object-Oriented Programming (OOP).
The program is menu-driven and demonstrates practical use of classes, encapsulation, and basic reporting.

----------------------------
      Features
----------------------------
🔹 Room Management:
--------------------
Add new rooms with room number, type (Standard, Deluxe, Suite), and price.

View all rooms with details (number, type, price, status).

Mark a room as Booked or Available manually.

🔹 Customer Bookings:
----------------------
Create a booking by selecting a room and entering check-in/check-out dates.

Prevent double-booking (checks date overlap).

View all current bookings with customer details and total cost.

Cancel a booking (marks room available again).

🔹 Reports:
------------
Total number of rooms booked (count of active bookings).

Total revenue generated (sum of booking costs).

Current occupancy rate (percentage of rooms booked).

Code Structure:
---------------
Room class → Handles room data, availability, and string representation.

Customer class → Stores booking info, calculates total cost, and handles cancellations.

Main Menu Loop → Provides user interaction with 3 menus:

Manage Rooms

Manage Customer Bookings

Reports

Getting Started(Prerequisites)
--------------------------------
Python 3.7+

Run:
----
python HotelManagement.py

Note:
------
All dates must be entered as:
dd.mm.yy
Example: 16.08.25

Author
-------
Shreeya
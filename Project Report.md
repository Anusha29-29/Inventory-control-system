PROJECT REPORT
INVENTORY CONTROL SYSTEM
CLI-Based Python Application


1. Problem Understanding
The Inventory Control System is a Python-based Command Line Interface (CLI) application designed to manage products and their stock efficiently. In a manual inventory system, it can be difficult to keep track of available quantities, stock movements, product details, and low-stock items. The proposed system provides a simple way to perform these operations through a menu-driven command-line interface.
The main objectives of the system are:
•	Add and manage product details.
•	View available products.
•	Search for products.
•	Update product information.
•	Delete products.
•	Perform stock-in operations.
•	Perform stock-out operations.
•	Prevent stock-out quantities from exceeding available stock.
•	Identify low-stock products.
•	Maintain transaction information.
•	Calculate inventory value.
2. Proposed Approach
The project is implemented as a menu-driven CLI application using Python. The user interacts with the system through the terminal. The application uses Python lists and dictionaries to organize product and inventory information and uses separate functions for the major operations.
Start Program → Main Menu → Select Operation → Validate Input → Perform Operation → Display Result → Return to Main Menu
3. Implementation
The system is implemented using Python and a command-line interface. Product information includes Product ID, Product Code, Product Name, Category, Price, Quantity, and Minimum Stock Level.
3.1 Product Management
The system supports adding, viewing, searching, updating, and deleting products.
3.2 Stock IN
When new stock is received, the available quantity is increased. New Quantity = Current Quantity + Stock IN.
3.3 Stock OUT
When products are issued or sold, the quantity is decreased after checking available stock. New Quantity = Current Quantity − Stock OUT.
3.4 Low-Stock Detection
The system compares the current quantity with the minimum stock level. If the quantity is at or below the minimum level, the product is identified as low stock.
3.5 Inventory Valuation
Product Value = Price × Quantity. This calculation is used to determine the value of inventory.
3.6 Transaction Management
Stock-in and stock-out operations are recorded so that inventory movements can be tracked.
4. Important Technical Decisions
Python
Python was selected because it provides simple and effective support for functions, data structures, input validation, and exception handling.
Command Line Interface
A CLI was selected because it provides a simple and lightweight way for the user to interact with the inventory system through the terminal.
Lists and Dictionaries
Python lists and dictionaries are used to organize product information and perform inventory operations.
Functions
Separate functions are used for major inventory operations, making the program modular and easier to understand.
Input Validation
The system validates user input to handle invalid values such as negative quantity, negative price, invalid menu choices, invalid product selection, and stock-out greater than available stock.
Exception Handling
Python exception handling is used where appropriate to prevent unexpected program termination when invalid input is entered.
5. Testing Performed
The application is tested using different valid and invalid inputs.
Test Case	Expected Result
Add valid product	Product added successfully
View products	Products displayed
Search existing product	Correct product displayed
Search unavailable product	Appropriate message displayed
Update product	Product information updated
Delete product	Product removed
Stock IN	Quantity increases correctly
Stock OUT	Quantity decreases correctly
Stock OUT greater than available	Operation rejected
Low-stock check	Low-stock products identified
Inventory valuation	Correct value calculated
Invalid menu choice	Error message displayed
Invalid quantity	Input rejected
Negative price	Input rejected
6. Challenges Encountered
•	Maintaining accurate stock quantities after every stock-in and stock-out operation.
•	Preventing stock-out quantities from exceeding available stock.
•	Handling invalid user input in a command-line environment.
•	Organizing product information using suitable Python data structures.
•	Maintaining correct inventory calculations.
7. Solutions Implemented
Stock Validation
Before a stock-out operation, the requested quantity is compared with the available quantity. If the requested quantity is greater, the operation is rejected and an appropriate message is displayed.
Input Validation
The program checks user input before performing operations and rejects invalid values.
Exception Handling
try-except handling is used where appropriate to manage invalid input and avoid unexpected program termination.
Modular Functions
Different inventory operations are implemented using separate functions to reduce code repetition and improve readability.
Data Structures
Lists and dictionaries are used to organize and access product information during program execution.
8. Future Scope
•	Add persistent data storage so inventory data remains available after the program is closed.
•	Introduce user authentication and role-based access.
•	Add barcode or QR-code support for faster product identification.
•	Add supplier management and purchase tracking.
•	Generate advanced daily, monthly, and yearly inventory reports.
•	Export inventory information to CSV or Excel.
•	Generate PDF reports.
•	Add automated low-stock notifications.
•	Extend the CLI application into a desktop or web-based application.
Conclusion
The Inventory Control System is a Python-based CLI application developed to simplify inventory management. It provides essential features such as product management, searching, stock-in, stock-out, low-stock identification, transaction tracking, and inventory valuation. The project demonstrates practical knowledge of Python programming, functions, lists, dictionaries, input validation, exception handling, and problem-solving. It also provides a foundation for future enhancements such as persistent storage, authentication, reporting, and graphical or web-based interfaces.

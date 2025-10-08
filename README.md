Overview
This Python script is designed to process raw, user-entered contact information, clean the data using various string methods, and output the results in two standardized, professional formats. It demonstrates mastery of data preparation, conditional formatting, and real-time output display.

Key Features and Data Cleaning
The script handles common data entry inconsistencies and applies a strict set of formatting rules to each field:

# Assignment 4
## Author 
Jerryeka Battle - COMP 163, Fall 2025 

name
The python code makes sure the names are standardized by first removing unnecessary characters like hyphens (-) and underscores (_), and stripping any leading or trailing whitespace. The cleaning process filters out non-alphabetic characters. Finally every part of the name is converted to Title-case.

Phone Number
The phone number field is cleaned to extract only the digits. The code then applies conditional formatting.

Email
Email addresses are normalized by stripping all leading or trailing whitespace and converting the entire string to lowercase to ensure consistency (e.g., jfdOE@email.com becomes jfdoe@email.com).

Address
The address field is cleaned by stripping commas and periods. All parts of the address are converted to .title(). The script includes smart state detection. It checks if a word is a 2 letter US state abbreviation like nc and makes it .Upper().

## How to Run 

python Jlbattle1_assignment_6.py

#AI Citation 
The only AI assitance i used was for understmading ewhat you meant by "Add smart state detection using split and join" and i also used zybooks labs and HW exsamples to know where to start.

#Name: Tim Y
#Code Name: SQL DB Interaction with Python
#Reflection: I liked working with the SQL commands
#            I struggled with the import function
#            DDL statements control the structure of the DB through table manipulation Example: CREATE TABLE
#            DML statements interact with the data stored within these tables Example: INSERT INTO, SELECT
#            The SQL SELECT statement joins tables by key
#Two things I learned: How to create SQL databases using Python and how to manipulate the values within the database

import sqlite3 as sequel

def main():
    #connect to SQLite DB + open cursor for command input
    with sequel.connect("SQLDBinteraction.db") as dbConnection: #commit() not needed here
        dbCursor = dbConnection.cursor()
        #create tables if non existent
        dbCursor.execute("CREATE TABLE IF NOT EXISTS Employee(EmployeeID integer, Name text)")
        dbCursor.execute("CREATE TABLE IF NOT EXISTS Pay(EmployeeID integer, Year integer, Earnings real)")
        dbCursor.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin(Year integer, Minimum real)")

        def importFile(fileName, tableName, insertSQL):
                #skip if table exists and is populated
            dbCursor.execute(f"SELECT COUNT(*) FROM {tableName}")
            if dbCursor.fetchone()[0] == 0: #check if empty
                with open(fileName, 'r') as file:
                    next(file) #skip header
                    for line in file:
                        cleanLine = line.strip()
                        if cleanLine: #avoid blank lines
                            dbCursor.execute(insertSQL, cleanLine.split(','))
            #load records into their own tables
        importFile("Employee.txt", "Employee", "INSERT INTO Employee VALUES (?,?)")
        importFile("Pay.txt", "Pay", "INSERT INTO Pay VALUES (?,?,?)")
        importFile("SocialSecurityMinimum.txt", "SocialSecurityMin", "INSERT INTO SocialSecurityMin VALUES (?,?)")
            #join all tables
        query = ("""
            SELECT
                Employee.Name,
                Pay.Year,
                Pay.Earnings,
                SocialSecurityMin.Minimum
            FROM Employee
            INNER JOIN Pay
                ON Employee.EmployeeID = Pay.EmployeeID
            INNER JOIN SocialSecurityMin
                ON Pay.Year = SocialSecurityMin.Year""")
        dbCursor.execute(query)
        getRecords = dbCursor.fetchall() #store rows as a list of tuples
    #table header
    print(f"{'Employee Name:':<20} {'Year:':<6} {'Earnings:':>12} {'Minimum:':>12} {'Include:':>10}")
    #test each record against that years minimum earning requirement and print row
    for Name, Year, Earnings, Minimum in getRecords:
        if Earnings >= Minimum:
            Qualifies = "Yes"
        else:
            Qualifies = "No"
        #print formatted values
        print(f"{Name:<20} {Year:<6} {Earnings:>12,.2f} {Minimum:>12,.2f} {Qualifies:>10}")

main()

# ********************************************************
# Name: Kogee Dozier
# Class: CIS261
# Lab: Payroll & User Management Program
# ********************************************************

from datetime import datetime

################################################################################
# USER MANAGEMENT FUNCTIONS
################################################################################

def CreateUsers():
    print('##### Create users, passwords, and roles #####')
    UserFile = open("Users.txt", "a")
    while True:
        username = GetUserName()
        if username.upper() == "END":
            break
        userpwd = GetUserPassword()
        userrole = GetUserRole()
        UserDetail = username + "|" + userpwd + "|" + userrole + "\n"
        UserFile.write(UserDetail)
    UserFile.close()


def GetUserName():
    username = input("Enter user name or 'End' to quit: ")
    return username


def GetUserPassword():
    pwd = input("Enter password: ")
    return pwd


def GetUserRole():
    userrole = input("Enter role (Admin or User): ")
    while True:
        if userrole.upper() == "ADMIN" or userrole.upper() == "USER":
            return userrole
        else:
            userrole = input("Enter role (Admin or User): ")


def printuserinfo():
    try:
        UserFile = open("Users.txt", "r")
    except FileNotFoundError:
        print("No user data found.")
        return
    while True:
        UserDetail = UserFile.readline()
        if not UserDetail:
            break
        UserDetail = UserDetail.strip()
        UserList = UserDetail.split("|")
        username, userpassword, userrole = UserList
        print(f"User Name: {username}  Password: {userpassword}  Role: {userrole}")
    UserFile.close()


def Login():
    try:
        UserFile = open("Users.txt", "r")
    except FileNotFoundError:
        print("No user data found.")
        return "NONE", ""
    UserName = input("Enter User Name: ")
    UserRole = "NONE"
    while True:
        UserDetail = UserFile.readline()
        if not UserDetail:
            break
        UserDetail = UserDetail.strip()
        UserList = UserDetail.split("|")
        if UserName == UserList[0]:
            UserRole = UserList[2]
            break
    UserFile.close()
    return UserRole, UserName


################################################################################
# EMPLOYEE PAYROLL FUNCTIONS
################################################################################

def GetEmpName():
    return input("Enter employee name: ")


def GetDatesWorked():
    fromdate = input("Enter Start Date (mm/dd/yyyy): ")
    todate = input("Enter End Date (mm/dd/yyyy): ")
    return fromdate, todate


def GetHoursWorked():
    return float(input("Enter amount of hours worked: "))


def GetHourlyRate():
    return float(input("Enter hourly rate: "))


def GetTaxRate():
    return float(input("Enter tax rate (e.g., 0.2 for 20%): "))


def CalcTaxAndNetPay(hours, hourlyrate, taxrate):
    grosspay = hours * hourlyrate
    incometax = grosspay * taxrate
    netpay = grosspay - incometax
    return grosspay, incometax, netpay


def printinfo():
    TotEmployees = 0
    TotHours = 0.0
    TotGrossPay = 0.0
    TotTax = 0.0
    TotNetPay = 0.0
    try:
        EmpFile = open("Employees.txt", "r")
    except FileNotFoundError:
        print("No employee data found.")
        return
    while True:
        rundate = input("Enter start date for report (MM/DD/YYYY) or All: ").strip()
        if rundate.upper() == "ALL":
            rundate = "ALL"
            break
        try:
            rundate = datetime.strptime(rundate, "%m/%d/%Y")
            break
        except ValueError:
            print("Invalid date format. Try again.\n")
            continue
    while True:
        EmpDetail = EmpFile.readline()
        if not EmpDetail:
            break
        EmpDetail = EmpDetail.strip()
        EmpList = EmpDetail.split("|")
        fromdate = EmpList[0]
        if rundate != "ALL":
            checkdate = datetime.strptime(fromdate, "%m/%d/%Y")
            if checkdate < rundate:
                continue
        todate = EmpList[1]
        empname = EmpList[2]
        hours = float(EmpList[3])
        hourlyrate = float(EmpList[4])
        taxrate = float(EmpList[5])
        grosspay, incometax, netpay = CalcTaxAndNetPay(hours, hourlyrate, taxrate)
        print(f"{fromdate} {todate} {empname} {hours:,.2f} {hourlyrate:,.2f} "
              f"{grosspay:,.2f} {taxrate:.1%} {incometax:,.2f} {netpay:,.2f}")
        TotEmployees += 1
        TotHours += hours
        TotGrossPay += grosspay
        TotTax += incometax
        TotNetPay += netpay
    EmpFile.close()
    print("\nTotals:")
    print(f"Total Employees: {TotEmployees}")
    print(f"Total Hours: {TotHours:,.2f}")
    print(f"Total Gross Pay: {TotGrossPay:,.2f}")
    print(f"Total Tax: {TotTax:,.2f}")
    print(f"Total Net Pay: {TotNetPay:,.2f}")


################################################################################
# MAIN PROGRAM
################################################################################

if __name__ == "__main__":
    CreateUsers()
    print()
    print("##### Data Entry #####")
    UserRole, UserName = Login()
    if UserRole == "NONE":
        print(f"{UserName} is invalid.")
    elif UserRole.upper() == "ADMIN":
        with open("Employees.txt", "a") as EmpFile:
            while True:
                empname = GetEmpName()
                if empname.upper() == "END":
                    break
                fromdate, todate = GetDatesWorked()
                hours = GetHoursWorked()
                hourlyrate = GetHourlyRate()
                taxrate = GetTaxRate()
                EmpDetail = f"{fromdate}|{todate}|{empname}|{hours}|{hourlyrate}|{taxrate}\n"
                EmpFile.write(EmpDetail)
    else:
        print("Only Admin users can enter employee data.")

    print("\n##### Payroll Report #####")
    printinfo()
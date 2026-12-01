# You can remove 'pass' if you written code in the function
# Every exercise must use exception handling: try / except


# Exercise 1
def ReadFile(FileName):
    try:
        file = open(FileName, "r")
        content = file.read()
        file.close()
        return content
    except FileNotFoundError:
        print("File not found")
        return ""

# Exercise 2
def ReadNumber(FileName):
    try:
        file = open(FileName, "r")
        num = file.readline()
        file.close()
        num.strip()
        if int(num)==True:
            return True
        else:
            return False
    except ValueError:
        print("Not a number")
        return -1
    except FileNotFoundError:
        print("File not found")
        return -1

# Exercise 3
def SaveMessage(FileName, Message):
    try:
        file = open(FileName, "w")
        file.write(Message)
        file.close()
        return True
    except OSError:
        print("Cannot save")
        return False

# Exercise 4
def TotalOfFile(FileName):
    try:
        total=0
        file=open(FileName, "r")
        lines = file.readlines()
        for i in lines:
            i.strip()
            if int(i)==True:
                total+=1
        return total

    except  FileNotFoundError:
        print("File not found")
        return -1


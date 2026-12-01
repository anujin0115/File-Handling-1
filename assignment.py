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
        return int(num)
    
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
        flag=1
        total=0
        file=open(FileName, "r")
        lines = file.readlines()
        for i in lines:
            i.strip()
            if i.isdigit()==True:
                for s in i:
                    if s==".":
                        flag=0
                if flag==1:
                    total+=int(i)

        return total

    except  FileNotFoundError:
        print("File not found")
        return -1




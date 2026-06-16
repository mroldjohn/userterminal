users=[]

def add_user(users,name):
    if name in users:
        print("User already exists\n")
    else:
        users.append(name)
        print("User added\n")
def remove_user(users,name):
    if name in users:
        users.remove(name)
        print("User removed\n")
    else:
        print("No user found\n")
def search_user(users,name):
    if name in users:
        print("User found\n")
    else:
        print("User not found\n")
def show_users(users):
    if len(users)>0:
        for user in users:
            print(user)
    else:
        print("No registered users\n")


print("Type in action\n1 to add user\n2 to remove user\n3 to search user\n4 to view users\n0 to exit")
choice=int(input())
if choice !=4:
    name=input("Type in username: ")
while choice!=0:
    if choice==1:
        add_user(users,name)
    elif choice==2:
        remove_user(users,name)
    elif choice==3:
        search_user(users,name)
    elif choice==4:
        show_users(users)
    else:
        print("Invalid choice")

    print("Type in action\n1 to add user\n2 to remove\n3 to search\n4 to view all\n0 to exit")
    choice=int(input())
    name=input("Type in username: ")

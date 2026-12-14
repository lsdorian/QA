def test_login(user, password):
    if user == "admin" and password == "1234":
        print("Login successful")
        user_logged_in = True
        return user_logged_in
    else:
        print("Login failed")
        user_logged_in = False
        return user_logged_in


def test_logout(user_active):
    if user_active:
        print("Logout successful")
    else:
        print("Logout failed")

#test_login("admin", "1234")
test_logout(test_login("admin", "1234"))
test_logout(test_login("user", "0000"))
#print("Este es mi primer programa en un GitHub")

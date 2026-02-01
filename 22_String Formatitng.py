# Old way to formatting string

# info = "Hey, I am {} form {}"
# name = "DHRU"
# city = "SURAT"
# print(info.format(name, city))

# info = "Hey, I am {1} form {0}"
# print((info.format(city, name)))

# F string
name = "Dhru"
city = "Surat"
print(f"Hey, I am {name} form {city}") # if you really print like that then you use {{var name}} like
print(f"Hey, I am {{name}} form {{city}}")

price = 18.7003
Cart = f"It is only {price : .2f} dollars !!"
print(Cart)

print(type(f"{18*76}")) # Store value as a string







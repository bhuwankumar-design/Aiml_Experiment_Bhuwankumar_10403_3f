h = int(input("humidity"))
t=int(input("temp"))

if h>70 and t<30:
    w="Rainy"
    
elif h<40 and t>30:
    w="Sunny"
else:
    w="Cloudy"
    
print("Humidity ", h)
print("Temperature ", t)

print("Predicated Weather ", w)
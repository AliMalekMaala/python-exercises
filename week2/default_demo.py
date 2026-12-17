def greet(name,greeting = "hello"):
    print(greeting,name)

greet("Ali") #expect hello Ali 
greet("Ali","Marhaba") # expect MArhaba Ali 
greet(greeting="Ahla",name="Ali")#expect Ahla Ali
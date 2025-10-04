
import pizzapasta as p 

def main():
    while True:
        print("1.pizza")
        print("2.pasta")
        print("3.pizzaandpasta")
        print("4.exit")
        
        ch=int(input("Enter your choice: "))
        
        if ch==1:
            nopizza=int(input("Enter number of pizza: "))
            
            c=p.pizza(nopizza)
            g=p.gbread(nopizza)
            print("\n\nPizza: ",c,"AUD")
            print("Free garlic bread: ",g)
            
        elif ch==2:
            nopasta=int(input("Enter number of pasta: "))
            
            s=p.pasta(nopasta)
            d=p.cdrink(nopasta)
            print("\nPasta: ",s,"AUD")
            print("Free cold drink: ",d)
            
        elif ch==3:
            nopizza=int(input("Enter number of pizza: "))
            nopasta=int(input("Enter number of pasta: "))
            
            c=p.pizza(nopizza)
            s=p.pasta(nopasta)
            t1=c+s
            g=p.gbread(nopizza)
            d=p.cdrink(nopasta)
            k=p.bklava(g,d)
            print("Pizza and Pasta: ",t1,"AUD")
            print("Free cold drink: ",d)
            print("Free garlic bread: ",g)
            print("Free baklava: ",k)
            
        elif ch==4:
             break            
            
            
main()            
            
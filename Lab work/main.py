from shapes import Cylinder, Cone, Cube, Cuboid, Sphere

def main():
    while True:
        print("\nSelect a Shape:")
        print("1. Cylinder")
        print("2. Cone")
        print("3. Cube")
        print("4. Cuboid")
        print("5. Sphere")
        print("6. Exit")
        # TO choose the shape
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            r = float(input("Enter radius: "))
            h = float(input("Enter height: "))
            obj = Cylinder(r, h)
        elif choice == 2:
            r = float(input("Enter radius: "))
            h = float(input("Enter height: "))
            obj = Cone(r, h)
        elif choice == 3:
            a = float(input("Enter side length: "))
            obj = Cube(a)
        elif choice == 4:
            l = float(input("Enter length: "))
            b = float(input("Enter breadth: "))
            h = float(input("Enter height: "))
            obj = Cuboid(l, b, h)
        elif choice == 5:
            r = float(input("Enter radius: "))
            obj = Sphere(r)
        elif choice == 6:
            print("Invalid selection.")
            continue

        
        # To choose the operation
        print("\nSelect Operation:")
        print("1. Curved Surface Area (CSA)")
        print("2. Total Surface Area (TSA)")
        print("3. Volume")
        # TO Select your choice for Operations
        op = int(input("Enter your choice: "))

        
        # Calculate and display the result based on operation
        if op == 1:
            print("CSA =", obj.Calculate_csa())
        elif op == 2:
            print("TSA =", obj.Calculate_tsa())
        elif op == 3:
            print("Volume =", obj.Calculate_volume())
        else:
            print("Invalid operation.")
# Run the main function
if __name__ == "__main__":
    main()

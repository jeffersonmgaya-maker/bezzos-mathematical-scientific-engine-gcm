
import sympy as sp

def mathematical_engine():
    print("=" * 55)
    print("BEZZOS MATHEMATICAL & SCIENTIFIC INTELLIGENCE ENGINE")
    print("B-MSIE | Version 0.1")
    print("=" * 55)

    while True:
        print("\nMATHEMATICS ENGINE")
        print("1. Simplify an expression")
        print("2. Expand an expression")
        print("3. Factorise an expression")
        print("4. Differentiate an expression")
        print("5. Integrate an expression")
        print("6. Solve an equation")
        print("0. Exit")

        choice = input("\nSelect an operation: ")

        if choice == "0":
            print("Thank you for using B-MSIE.")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid selection. Try again.")
            continue

        expression = input("Enter a mathematical expression: ")

        try:
            x = sp.Symbol("x")
            expr = sp.sympify(expression)

            if choice == "1":
                result = sp.simplify(expr)
            elif choice == "2":
                result = sp.expand(expr)
            elif choice == "3":
                result = sp.factor(expr)
            elif choice == "4":
                result = sp.diff(expr, x)
            elif choice == "5":
                result = sp.integrate(expr, x)
            else:
                equation = sp.Eq(expr, 0)
                result = sp.solve(equation, x)

            print("\nRESULT:")
            sp.pprint(result)

        except Exception as error:
            print("Unable to process expression:", error)


if __name__ == "__main__":
    mathematical_engine()

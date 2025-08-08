import math
import re
import json
import os
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

class ProfessionalCalculator:
    def __init__(self):
        self.history = []
        self.history_file = "calculator_history.json"
        self.load_history()
    
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Dzielenie przez zero!")
        return a / b
    
    def power(self, base, exponent):
        return math.pow(base, exponent)
    
    def sqrt(self, n):
        if n < 0:
            raise ValueError("Pierwiastek z liczby ujemnej!")
        return math.sqrt(n)
    
    def sin(self, angle_degrees):
        return math.sin(math.radians(angle_degrees))
    
    def cos(self, angle_degrees):
        return math.cos(math.radians(angle_degrees))
    
    def tan(self, angle_degrees):
        return math.tan(math.radians(angle_degrees))
    
    def log(self, n, base=10):
        if n <= 0:
            raise ValueError("Logarytm z liczby niedodatniej!")
        return math.log(n, base)
    
    def ln(self, n):
        if n <= 0:
            raise ValueError("Logarytm naturalny z liczby niedodatniej!")
        return math.log(n)
    
    def factorial(self, n):
        if n < 0 or n != int(n):
            raise ValueError("Silnia tylko dla liczb naturalnych!")
        return math.factorial(int(n))
    
    def to_binary(self, n):
        return bin(int(n))
    
    def to_octal(self, n):
        return oct(int(n))
    
    def to_hex(self, n):
        return hex(int(n))
    
    def from_binary(self, binary_str):
        return int(binary_str, 2)
    
    def from_octal(self, octal_str):
        return int(octal_str, 8)
    
    def from_hex(self, hex_str):
        return int(hex_str, 16)
    
    def evaluate_expression(self, expression):
        try:
            expression = expression.replace('^', '**')
            expression = re.sub(r'sqrt\(([^)]+)\)', r'math.sqrt(\1)', expression)
            expression = re.sub(r'sin\(([^)]+)\)', r'math.sin(math.radians(\1))', expression)
            expression = re.sub(r'cos\(([^)]+)\)', r'math.cos(math.radians(\1))', expression)
            expression = re.sub(r'tan\(([^)]+)\)', r'math.tan(math.radians(\1))', expression)
            expression = re.sub(r'log\(([^)]+)\)', r'math.log10(\1)', expression)
            expression = re.sub(r'ln\(([^)]+)\)', r'math.log(\1)', expression)
            
            allowed_names = {
                "math": math,
                "__builtins__": {}
            }
            
            result = eval(expression, allowed_names)
            return result
        except Exception as e:
            raise ValueError(f"Błąd w wyrażeniu: {str(e)}")
    
    def add_to_history(self, expression, result):
        self.history.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "expression": expression,
            "result": result
        })
        self.save_history()
    
    def save_history(self):
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
    
    def load_history(self):
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
        except Exception:
            self.history = []
    
    def show_history(self):
        if not self.history:
            print(f"{Fore.YELLOW}Historia obliczeń jest pusta.{Style.RESET_ALL}")
            return
        
        print(f"{Fore.CYAN}═══ Historia obliczeń ═══{Style.RESET_ALL}")
        for i, entry in enumerate(self.history[-10:], 1):
            print(f"{Fore.GREEN}{i:2d}.{Style.RESET_ALL} {entry['timestamp']} | "
                  f"{Fore.BLUE}{entry['expression']}{Style.RESET_ALL} = "
                  f"{Fore.YELLOW}{entry['result']}{Style.RESET_ALL}")

def professional_calculator():
    calc = ProfessionalCalculator()
    
    while True:
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"║{' '*22}{Fore.YELLOW}PROFESJONALNY KALKULATOR{Fore.CYAN}{' '*22}║")
        print(f"╠══════════════════════════════════════════════════════════════╣")
        print(f"║ {Fore.GREEN}1.{Fore.WHITE} Podstawowe działania (+, -, *, /, ^){' '*22}║")
        print(f"║ {Fore.GREEN}2.{Fore.WHITE} Funkcje matematyczne (sin, cos, tan, log, ln, sqrt){' '*8}║")
        print(f"║ {Fore.GREEN}3.{Fore.WHITE} Systemy liczbowe (bin, oct, hex){' '*27}║")
        print(f"║ {Fore.GREEN}4.{Fore.WHITE} Historia obliczeń{' '*39}║")
        print(f"║ {Fore.GREEN}5.{Fore.WHITE} Tryb wyrażeń (np. 2*sin(30)+sqrt(16)){' '*21}║")
        print(f"║ {Fore.RED}0.{Fore.WHITE} Wyjście{' '*48}║")
        print(f"╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        try:
            choice = input(f"\n{Fore.YELLOW}Wybierz opcję: {Style.RESET_ALL}").strip()
            
            if choice == '0':
                print(f"{Fore.GREEN}Dzięki za używanie kalkulatora!{Style.RESET_ALL}")
                break
            elif choice == '1':
                handle_basic_operations(calc)
            elif choice == '2':
                handle_advanced_functions(calc)
            elif choice == '3':
                handle_number_systems(calc)
            elif choice == '4':
                calc.show_history()
            elif choice == '5':
                handle_expression_mode(calc)
            else:
                print(f"{Fore.RED}Nieprawidłowy wybór! Wybierz opcję 0-5.{Style.RESET_ALL}")
                
        except KeyboardInterrupt:
            print(f"\n{Fore.GREEN}Dzięki za używanie kalkulatora!{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"{Fore.RED}Wystąpił błąd: {e}{Style.RESET_ALL}")

def handle_basic_operations(calc):
    print(f"\n{Fore.CYAN}═══ PODSTAWOWE DZIAŁANIA ═══{Style.RESET_ALL}")
    print(f"{Fore.GREEN}1.{Style.RESET_ALL} Dodawanie (+)")
    print(f"{Fore.GREEN}2.{Style.RESET_ALL} Odejmowanie (-)")
    print(f"{Fore.GREEN}3.{Style.RESET_ALL} Mnożenie (*)")
    print(f"{Fore.GREEN}4.{Style.RESET_ALL} Dzielenie (/)")
    print(f"{Fore.GREEN}5.{Style.RESET_ALL} Potęgowanie (^)")
    
    try:
        op_choice = input(f"\n{Fore.YELLOW}Wybierz operację (1-5): {Style.RESET_ALL}").strip()
        
        if op_choice in ['1', '2', '3', '4', '5']:
            num1 = float(input(f"{Fore.BLUE}Podaj pierwszą liczbę: {Style.RESET_ALL}"))
            num2 = float(input(f"{Fore.BLUE}Podaj drugą liczbę: {Style.RESET_ALL}"))
            
            if op_choice == '1':
                result = calc.add(num1, num2)
                expression = f"{num1} + {num2}"
            elif op_choice == '2':
                result = calc.subtract(num1, num2)
                expression = f"{num1} - {num2}"
            elif op_choice == '3':
                result = calc.multiply(num1, num2)
                expression = f"{num1} * {num2}"
            elif op_choice == '4':
                result = calc.divide(num1, num2)
                expression = f"{num1} / {num2}"
            elif op_choice == '5':
                result = calc.power(num1, num2)
                expression = f"{num1} ^ {num2}"
            
            print(f"{Fore.CYAN}Wynik: {Fore.YELLOW}{expression} = {result}{Style.RESET_ALL}")
            calc.add_to_history(expression, result)
        else:
            print(f"{Fore.RED}Nieprawidłowy wybór operacji!{Style.RESET_ALL}")
            
    except ValueError as e:
        print(f"{Fore.RED}Błąd: {e}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Wystąpił błąd: {e}{Style.RESET_ALL}")

def handle_advanced_functions(calc):
    print(f"\n{Fore.CYAN}═══ FUNKCJE MATEMATYCZNE ═══{Style.RESET_ALL}")
    print(f"{Fore.GREEN}1.{Style.RESET_ALL} Pierwiastek kwadratowy (sqrt)")
    print(f"{Fore.GREEN}2.{Style.RESET_ALL} Sinus (sin)")
    print(f"{Fore.GREEN}3.{Style.RESET_ALL} Cosinus (cos)")
    print(f"{Fore.GREEN}4.{Style.RESET_ALL} Tangens (tan)")
    print(f"{Fore.GREEN}5.{Style.RESET_ALL} Logarytm dziesiętny (log)")
    print(f"{Fore.GREEN}6.{Style.RESET_ALL} Logarytm naturalny (ln)")
    print(f"{Fore.GREEN}7.{Style.RESET_ALL} Silnia (!)")
    
    try:
        func_choice = input(f"\n{Fore.YELLOW}Wybierz funkcję (1-7): {Style.RESET_ALL}").strip()
        
        if func_choice in ['1', '2', '3', '4', '5', '6', '7']:
            if func_choice in ['5']:
                num = float(input(f"{Fore.BLUE}Podaj liczbę: {Style.RESET_ALL}"))
                base = input(f"{Fore.BLUE}Podaj podstawę logarytmu (Enter dla 10): {Style.RESET_ALL}").strip()
                base = 10 if not base else float(base)
                result = calc.log(num, base)
                expression = f"log_{base}({num})"
            else:
                num = float(input(f"{Fore.BLUE}Podaj liczbę: {Style.RESET_ALL}"))
                
                if func_choice == '1':
                    result = calc.sqrt(num)
                    expression = f"√{num}"
                elif func_choice == '2':
                    result = calc.sin(num)
                    expression = f"sin({num}°)"
                elif func_choice == '3':
                    result = calc.cos(num)
                    expression = f"cos({num}°)"
                elif func_choice == '4':
                    result = calc.tan(num)
                    expression = f"tan({num}°)"
                elif func_choice == '6':
                    result = calc.ln(num)
                    expression = f"ln({num})"
                elif func_choice == '7':
                    result = calc.factorial(num)
                    expression = f"{int(num)}!"
            
            print(f"{Fore.CYAN}Wynik: {Fore.YELLOW}{expression} = {result}{Style.RESET_ALL}")
            calc.add_to_history(expression, result)
        else:
            print(f"{Fore.RED}Nieprawidłowy wybór funkcji!{Style.RESET_ALL}")
            
    except ValueError as e:
        print(f"{Fore.RED}Błąd: {e}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Wystąpił błąd: {e}{Style.RESET_ALL}")

def handle_number_systems(calc):
    print(f"\n{Fore.CYAN}═══ SYSTEMY LICZBOWE ═══{Style.RESET_ALL}")
    print(f"{Fore.GREEN}1.{Style.RESET_ALL} Zamień na binarny")
    print(f"{Fore.GREEN}2.{Style.RESET_ALL} Zamień na ósemkowy")
    print(f"{Fore.GREEN}3.{Style.RESET_ALL} Zamień na szesnastkowy")
    print(f"{Fore.GREEN}4.{Style.RESET_ALL} Z binarnego na dziesiętny")
    print(f"{Fore.GREEN}5.{Style.RESET_ALL} Z ósemkowego na dziesiętny")
    print(f"{Fore.GREEN}6.{Style.RESET_ALL} Z szesnastkowego na dziesiętny")
    
    try:
        sys_choice = input(f"\n{Fore.YELLOW}Wybierz opcję (1-6): {Style.RESET_ALL}").strip()
        
        if sys_choice in ['1', '2', '3']:
            num = int(float(input(f"{Fore.BLUE}Podaj liczbę dziesiętną: {Style.RESET_ALL}")))
            
            if sys_choice == '1':
                result = calc.to_binary(num)
                expression = f"{num} → bin"
            elif sys_choice == '2':
                result = calc.to_octal(num)
                expression = f"{num} → oct"
            elif sys_choice == '3':
                result = calc.to_hex(num)
                expression = f"{num} → hex"
                
        elif sys_choice in ['4', '5', '6']:
            if sys_choice == '4':
                num_str = input(f"{Fore.BLUE}Podaj liczbę binarną (bez prefiksu 0b): {Style.RESET_ALL}").strip()
                result = calc.from_binary(num_str)
                expression = f"0b{num_str} → dec"
            elif sys_choice == '5':
                num_str = input(f"{Fore.BLUE}Podaj liczbę ósemkową (bez prefiksu 0o): {Style.RESET_ALL}").strip()
                result = calc.from_octal(num_str)
                expression = f"0o{num_str} → dec"
            elif sys_choice == '6':
                num_str = input(f"{Fore.BLUE}Podaj liczbę szesnastkową (bez prefiksu 0x): {Style.RESET_ALL}").strip()
                result = calc.from_hex(num_str)
                expression = f"0x{num_str} → dec"
        else:
            print(f"{Fore.RED}Nieprawidłowy wybór!{Style.RESET_ALL}")
            return
            
        print(f"{Fore.CYAN}Wynik: {Fore.YELLOW}{expression} = {result}{Style.RESET_ALL}")
        calc.add_to_history(expression, str(result))
        
    except ValueError as e:
        print(f"{Fore.RED}Błąd: {e}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Wystąpił błąd: {e}{Style.RESET_ALL}")

def handle_expression_mode(calc):
    print(f"\n{Fore.CYAN}═══ TRYB WYRAŻEŃ ═══{Style.RESET_ALL}")
    print(f"{Fore.BLUE}Dostępne funkcje: sin, cos, tan, sqrt, log, ln, ^(potęga){Style.RESET_ALL}")
    print(f"{Fore.BLUE}Przykłady: 2*sin(30)+sqrt(16), (5+3)*2^3, log(100){Style.RESET_ALL}")
    
    try:
        expression = input(f"\n{Fore.YELLOW}Podaj wyrażenie: {Style.RESET_ALL}").strip()
        
        if expression:
            result = calc.evaluate_expression(expression)
            print(f"{Fore.CYAN}Wynik: {Fore.YELLOW}{expression} = {result}{Style.RESET_ALL}")
            calc.add_to_history(expression, result)
        else:
            print(f"{Fore.RED}Podaj poprawne wyrażenie!{Style.RESET_ALL}")
            
    except ValueError as e:
        print(f"{Fore.RED}Błąd: {e}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Wystąpił błąd: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    try:
        from colorama import Fore, Style, init
        init(autoreset=True)
        professional_calculator()
    except ImportError:
        print("Brak biblioteki colorama. Zainstaluj: pip install colorama")
        calc = ProfessionalCalculator()
        
        while True:
            print("\n═══ PROFESJONALNY KALKULATOR ═══")
            print("1. Podstawowe działania")
            print("2. Funkcje matematyczne")
            print("3. Systemy liczbowe")
            print("4. Historia obliczeń")
            print("5. Tryb wyrażeń")
            print("0. Wyjście")
            
            choice = input("\nWybierz opcję: ").strip()
            
            if choice == '0':
                print("Dzięki za używanie kalkulatora!")
                break
            elif choice == '5':
                expression = input("Podaj wyrażenie: ").strip()
                if expression:
                    try:
                        result = calc.evaluate_expression(expression)
                        print(f"Wynik: {expression} = {result}")
                        calc.add_to_history(expression, result)
                    except Exception as e:
                        print(f"Błąd: {e}")
            elif choice == '4':
                calc.show_history()
            else:
                print("Funkcja dostępna tylko z colorama!")
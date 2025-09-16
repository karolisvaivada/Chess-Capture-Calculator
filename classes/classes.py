import math

class Complex(object):
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    
    def __add__(self, no):
         # Addition: (a+bi) + (c+di) = (a+c) + (b+d)i
        real_part = self.real + no.real
        imag_part = self.imaginary + no.imaginary
        return Complex(real_part, imag_part)
        
    def __sub__(self, no):
        # Sub: (a+bi) - (c+di) = (a+c) - (b+d)i
        real_part = self.real - no.real
        imag_part = self.imaginary - no.imaginary
        return Complex(real_part, imag_part)
        
    def __mul__(self, no):
        #mul: (a+bi) * (c+di)= (ac-bd)*(ad+bc)i
        real_part = self.real * no.real - self.imaginary * no.imaginary
        imag_part = self.real * no.imaginary + self.imaginary * no.real
        return Complex(real_part, imag_part)
    
    def __truediv__(self, no):
            # Division: (a+bi)/(c+di) = [(ac+bd)/(c²+d²)] + [(bc-ad)/(c²+d²)]i
        denominator = no.real**2 + no.imaginary**2
        real_part = (self.real * no.real + self.imaginary * no.imaginary) / denominator
        imag_part = (self.imaginary * no.real - self.real * no.imaginary) / denominator
        return Complex(real_part, imag_part)




    def mod(self):
        # Modulus: |a+bi| = sqrt(a² + b²)
        magnitude = math.sqrt(self.real**2 + self.imaginary**2)
        return Complex(magnitude, 0)


    def __str__(self):
        if self.imaginary == 0:
            result = "%.2f+0.00i" % (self.real)
        elif self.real == 0:
            if self.imaginary >= 0:
                result = "0.00+%.2fi" % (self.imaginary)
            else:
                result = "0.00-%.2fi" % (abs(self.imaginary))
        elif self.imaginary > 0:
            result = "%.2f+%.2fi" % (self.real, self.imaginary)
        else:
            result = "%.2f-%.2fi" % (self.real, abs(self.imaginary))
        return result

def get_complex_input(prompt):
    while True:
        try:
            user_input = input(prompt).strip()
            real, imaginary = map(float, user_input.split())
            return real, imaginary
        except ValueError:
            print("Invalid input. Please enter two numbers separated by a space.")


if __name__ == '__main__':
        # Read input
    print("Enter first complex number (real imaginary): ")
    c1_real, c1_imag = get_complex_input("> ")
    
    print("Enter second complex number (real imaginary): ")
    c2_real, c2_imag = get_complex_input("> ")
    
    C1 = Complex(c1_real, c1_imag)
    C2 = Complex(c2_real, c2_imag)
    
    print("\nResults:")
    print(C1 + C2)
    print(C1 - C2)
    print(C1 * C2)
    print(C1 / C2)
    print(C1.mod())
    print(C2.mod())
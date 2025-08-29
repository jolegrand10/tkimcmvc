""" Module imcmodel is the home of the IMCModel class """

class IMCModel:
    """ IMC stands for Indice de Masse Corporelle 
        In English, it is called BMI for Body Mass Index """
    
    def __init__(self):
        self.taille = 0
        self.poids = 0
        self.imc = None
        self.diag = None

    def compute(self):
        try:
            self.imc = self.poids / (self.taille ** 2)
        except ZeroDivisionError:
            self.imc = None
    
    def diagnose(self):
        if self.imc is None:
            self.diag = ""
        elif self.imc < 18.5:
            self.diag = "Underweight"
        elif self.imc < 24.9:   
            self.diag = "Normal weight"
        elif self.imc < 29.9:
            self.diag = "Overweight" 
        else:
            self.diag = "Obesity"
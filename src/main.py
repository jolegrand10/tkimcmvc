""" Module Main.py for the BMI calculation with TKInter and a clean MVC architecture"""
from imcmodel import IMCModel
from imcview import IMCView
from imccontroller import IMCController

def main():
    """ TK things should remain hidden in the View"""
    model = IMCModel()
    view = IMCView()
    controller = IMCController(model, view)
    controller.run()
    
if __name__ == "__main__":
    main()

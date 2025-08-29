""" Module imcview is the home of class IMCView"""
import tkinter as tk


class IMCView:
    """ The View is the only module ttat knows about tkinter.
        If another Graphic Library is used, changes should happen
        here and here only.
    """
    def __init__(self, root=None):
        """ creates the window that hosts the view"""
        if root is None:
            root = tk.Tk()
        self.root = root   
        self.root.title("Calculateur d'IMC")
        self.make_widgets()
    
    def make_widgets(self):
        """ Populate the view with widgets """

        # Form entry fields
        tk.Label(self.root, text="Taille (m) :").grid(row=0, column=0)
        self.entry_taille = tk.Entry(self.root)
        self.entry_taille.grid(row=0, column=1)

        tk.Label(self.root, text="Poids (kg) :").grid(row=1, column=0)
        self.entry_poids = tk.Entry(self.root)
        self.entry_poids.grid(row=1, column=1)

        # Label for the result
        self.label_resultat = tk.Label(self.root, text="IMC : ")
        self.label_resultat.grid(row=2, columnspan=3)

        # Label for the diagnosis
        self.label_diag = tk.Label(self.root, text="Diagnostic : ")
        self.label_diag.grid(row=3, columnspan=3)

        # Buttons
        self.btn_calculer = tk.Button(self.root, text="Calculer")
        self.btn_calculer.grid(row=4, column=0)

        self.btn_raz = tk.Button(self.root, text="RAZ")
        self.btn_raz.grid(row=4, column=1)

        self.btn_quitter = tk.Button(self.root, text="Quitter", command=self.root.destroy)
        self.btn_quitter.grid(row=4, column=2)
    
    
    
    """The methods here below are 'public'
        Thet are intended for the controller"""
    
    def set_cmdcompute(self, cmd):
        """ Link a command to the compute button"""
        self.btn_calculer.config(command=cmd)

    def set_cmdraz(self, cmd):
        """ Link a command to the reset button, RAZ in french"""
        self.btn_raz.config(command=cmd)


    def get_taille(self):
        """ Collect the  value of the size"""
        return self.entry_taille.get()
    
    def set_taille(self, value):
        """ Set the value of the size """
        self.entry_taille.delete(0,tk.END)
        self.entry_taille.insert(0,str(value))

    def get_poids(self):
        """ Collect the value of the weight"""
        return self.entry_poids.get()
    
    def set_poids(self, value):
        """ Set the value of the weight """
        self.entry_poids.delete(0,tk.END)
        self.entry_poids.insert(0,str(value))

    def set_resultat(self, value):
        """ Set the value of the result """
        if value is None:
            value = ""
        self.label_resultat.config(text=f"IMC : {value}")

    def set_diag(self, value):  
        """ Set the diagnosis field """
        self.label_diag.config(text=f"Diagnostic : {value}")
    
    def run(self):
        """ Start the main event loop. Our policy is to keep this INSIDE the code of the view """
        self.root.mainloop()

def main():
    """ this is a test.
        It allows to refine the view independently from the other elements"""
    view = IMCView()
    view.run()

if __name__ == '__main__':
    main()

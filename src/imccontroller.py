"""Module imccontroller is where the controller lives """



class IMCController:
    """ The Controller is the only one to know about both, the View and the Model.
        It cannot/should not be by-passed
        It bridges the view and the model
        
    """
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Set the commands triggered by the buttons in the view
        self.view.set_cmdcompute(self.compute)
        self.view.set_cmdraz(self.raz)

    def compute(self):
        """ compute the IMC and set the view's fields (result and diag)"""
        # TODO field validation
        self.model.taille = float(self.view.get_taille())
        self.model.poids = float(self.view.get_poids())
        self.model.compute()
        if self.model.imc is not None:
            self.view.set_resultat(self.model.imc)
        self.model.diagnose()
        self.view.set_diag(self.model.diag)
    
    def raz(self):
        """ reset all the fields of the model """
        self.model.taille = 0
        self.model.poids = 0
        self.model.diag = None
        self.model.imc = None
        self.refresh()
    
    def refresh(self):
        """ refresh all the fields of the view  """
        self.view.set_taille(self.model.taille)
        self.view.set_poids(self.model.poids)
        self.view.set_diag(self.model.diag)
        self.view.set_resultat(self.model.imc)

    
    def run(self):
        self.view.run()
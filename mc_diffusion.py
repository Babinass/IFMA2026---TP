import numpy as np
import pandas as pd
from arch import arch_model

np.random.seed(1)

class MCDiffusion:
    def __init__(self, date, number_samples, number_paths):
        self.date = date
        self.number_samples = number_samples
        self.number_paths = number_paths

    def volatility_estimation(self, market_data: dict):
        """
        Estime la volatilité des actifs en ajustant un modèle GARCH(1,1).

        Paramètres:
        -----------
        - market_data : dictionnaire
            Dictionnaire contenant les prix des actifs.

        Retourne:
        ---------
        - vol_estimation : dictionnaire
           Dictionnaire des volatilités estimées.

        """
        #TODO: Impement the volatility estimation with GARCH(1,1) model
        pass
            
        
    def correlation_estimation(self, market_data: dict):
        # TODO: Implement this method
        """
        Estime la matrice de covariance des log-rendements des actifs à partir des données historiques.

        Paramètres:
        -----------
        - market_data : dictionnaire
            Dictionnaire contenant les prix des actifs.

        Retourne:
        ---------
        Matrice de corrélation des log-rendements des actifs.

        """
        #TODO: Implement the covariance matrix (the matrix should be semi defini positive)
        pass
        

    def diffuse(self, market_data: dict):
        vol_estimation = self.volatility_estimation(market_data=market_data)
        cov_matrix = self.correlation_estimation(market_data=market_data)
        L = np.linalg.cholesky(cov_matrix)

        numb_variable = len(cov_matrix)

        normal_random = np.random.normal(size=(numb_variable, self.number_samples))
        mc_random = np.dot(L, normal_random)
        i = 0
        rf = {}
        for idx in vol_estimation:
            shock = vol_estimation[idx] * mc_random[i]
            rf[idx] = market_data[idx].get_by_date(self.date) + shock

            i = i + 1
        return rf
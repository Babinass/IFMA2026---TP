#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Mar 17 11:35:36 2024

@author: babacardiallo
"""
import abc
import numpy as np
import pandas as pd
from scipy.special import erf

from Deal.deal import Call, Put, Future

CONVENTION_YEAR_FRACTION = 365

class Pricer(abc.ABC):
    @abc.abstractmethod
    def calculate(self, risk_factor):
        pass

    
class CallPricer(Pricer):
    def __init__(self, calculation_date, instrument: Call):
        self.calculation_date = pd.to_datetime(calculation_date)
        self.instrument = instrument
    
    def calculate(self, risk_factor):
        """
        Calcule le prix d'un Call à partir des risk factors.

        Paramètres:
        -----------
        - risk_factor : float
            Facteur de risque, prix estimé (1jour) de l'actif sous-jacent.

        Retourne:
        ---------
        - price : float
            Prix du Call.
        """
        # TODO: Implement this method
        pass
        
    
class PutPricer(Pricer):
    def __init__(self, calculation_date, instrument: Put):
        self.calculation_date = pd.to_datetime(calculation_date)
        self.instrument = instrument

    def calculate(self, risk_factor):
        """
        Calcule le prix d'un Put à partir des risk factors.

        Paramètres:
        -----------
        - risk_factor : float
            Facteur de risque, prix estimé (1 jour) de l'actif sous-jacent.

        Retourne:
        ---------
        - price : float
            Prix du Put.
        """
        # TODO: Implement this method
        pass

class FuturePricer(Pricer):
    def __init__(self, calculation_date: str, instrument: Future):
        self.calculation_date = pd.to_datetime(calculation_date)
        self.instrument = instrument
    
    def calculate(self, risk_factor):
        # TODO: Implement this method
        pass

    
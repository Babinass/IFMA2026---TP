#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: babacardiallo
"""

import numpy as np

from pricer.factory import PricerFactory
from mc_diffusion import MCDiffusion

class VaRMCEvaluator:
    def __init__(self, calculation_date: str, number_sample: int, diffusion_path: int, threshold: float):
        self.calculation_date = calculation_date
        self.number_sample = number_sample
        self.diffusion_path = diffusion_path
        self.threshold = threshold

        self.mc_diffusion = MCDiffusion(calculation_date, number_sample, diffusion_path)
        self.pricer_factory = PricerFactory()


    def evaluate(self, deals: dict, market_data: dict):
        rf = self.mc_diffusion.diffuse(market_data)
        pnl = 0
        for deal_key, deal_val in deals.items():
            pricer = self.pricer_factory.create_pricer(self.calculation_date, deal_val)
            prix_spot = pricer.calculate(market_data[deal_val.underlying].get_by_date(self.calculation_date))
            prix_diff = pricer.calculate(rf[deal_val.underlying])
            if deal_val.position.lower() == 'long':
                pnl += deal_val.notional*(prix_spot - prix_diff)
            else:
                pnl += deal_val.notional*(prix_diff - prix_spot)

        # Calcul de la VaR
        #TODO: Calculate the VaR 10 days
        var_10day = None
        return var_10day







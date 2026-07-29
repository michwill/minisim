#!/usr/bin/env python3

import numpy as np
from math import log10
import json
import itertools
from copy import copy


X = np.logspace(log10(0.004), log10(0.1), 100)
Xname = "mid_fee"
Y = np.logspace(log10(0.01), log10(10), 100)
Yname = "F"

other_params = dict(
    D=20e6,
    adjustment_step=5e-3,
    fee_gamma=0.05420,
    ma_half_time=600,
    mid_fee=0.0146,
    out_fee=0.017,
    gas_fee=0,
    n=2,
    log=0,
    allowed_extra_profit=1e-10,
    ext_fee=0.0002,
    gamma=0,
    boost_rate=0.004090909091,
    A=5,
    lp_profit_fraction=0.301010101,
    boost_mul=1,
    boost_min=0,
    F=11.7,
    T_xcp_ema=450_000,
    initial_profit_reserve=0.002
)

config = {
    'configuration': [],
    'datafile': ["btcusdt-2024-July2026"],
    'debug': 0}

for x, y in itertools.product(X, Y):
    params = copy(other_params)
    params[Xname] = x
    params['out_fee'] = params['mid_fee']
    params[Yname] = y
    config['configuration'].append(params)

with open('configuration.json', 'w') as f:
    json.dump(config, f)

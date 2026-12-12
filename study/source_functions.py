# Exact source function bodies, pinned upstream MIT implementation.
# crforsythe/DrivingElectrificationReplication @72b0e47620eac4ea8ada45c0bfa40cab7232cd45
import numpy as np
import pandas as p
from copy import deepcopy

def estimateMeanMarketShare(marketData, ASCs=None, utilities=None, output=False):
    if(type(ASCs)==type(None)):
        ASCs = np.array([0]*len(marketData))
    if (type(utilities) == type(None)):
        utilities = np.array([0] * len(marketData))

    if(utilities.size==len(marketData)):
        utilities = ASCs+utilities
        expUtilities = np.exp(utilities)
        probabilities = expUtilities/np.sum(expUtilities)
    else:
        ASCs = ASCs.reshape((-1,1))

        utilities = utilities+ASCs
        expUtilities = np.exp(utilities)
        sumExpUtilities = np.sum(expUtilities, axis=0).reshape((1,-1))


        probabilities = expUtilities / sumExpUtilities

        probabilities = np.mean(probabilities, axis=1)

    if(output):
        print('ASC Shape: {}'.format(ASCs.shape))
        print('Utilities Shape: {}'.format(utilities.shape))

    return probabilities


def calculateUtility(marketData, paramDF):
    relCols = []

    for col in marketData.columns:
        if(col in paramDF.columns):
            relCols.append(col)

    subMarketData = marketData.loc[:, relCols]
    subParamDF = paramDF.loc[:, relCols]
    subParamDF = subParamDF.transpose()

    utilities = np.array(subMarketData)@np.array(subParamDF)


    if(utilities.size==len(marketData)):
        utilities = utilities.reshape((-1,))
    return utilities


def getPredictedBEVShare(marketData):
    subData = marketData.loc[marketData.loc[:, 'type']=='BEV', :]

    return np.sum(subData.loc[:, 'predictedMeanShare'])


def applyOCs(ascData, newFuelPrices=False):
    if (newFuelPrices):
        gasPriceNew = 427.1
        elecCostNew = 13.83

        gasPriceOld = 263.6
        elecCostOld = 13.04
    else:
        gasPriceNew = 263.6
        elecCostNew = 13.04

        gasPriceOld = 427.1
        elecCostOld = 13.83

    gasRatio = gasPriceNew/gasPriceOld
    elecRatio = elecCostNew/elecCostOld

    ascData = deepcopy(ascData)
    ascData.index = range(len(ascData))
    ascData.loc[:, 'ocOG'] = ascData.loc[:, 'oc']
    ascData.loc[:, 'oc'] = gasRatio * ascData.loc[:, 'ocOG']
    ascData.loc[ascData.loc[:, 'type'] == 'BEV', 'oc'] = elecRatio * (ascData.loc[ascData.loc[:, 'type'] == 'BEV', 'ocOG'])
    ascData.loc[:, 'meanEconomy'] = 1 / ((1 / (ascData.loc[ascData.loc[:, 'type'] == 'PHEV', 'Fuel Share (G)'] * gasRatio)) + (
                1 / (ascData.loc[ascData.loc[:, 'type'] == 'PHEV', 'Fuel Share (E)'] * elecRatio)))*ascData.loc[ascData.loc[:, 'type'] == 'PHEV', 'ocOG']

    return ascData


def predictNewVehicles(marketData, params, newRange=300, relRange=300, ocPropCV=.5, ocPropHEV=.8, pricePremium=1, newFuelPrices=False, accelerationProp=1):
    relTypes = ['CV', 'HEV']

    subMarketData = deepcopy(marketData.loc[marketData.loc[:, 'type'].isin(relTypes), :])
    marketData.loc[:, 'Original'] = 1
    subMarketData.loc[:, 'Original'] = 0
    subMarketData.loc[:, 'hev'] = 0
    subMarketData.loc[:, 'bev'] = 1
    subMarketData.loc[:, 'bevRange'] = newRange-relRange
    subMarketData.loc[subMarketData.loc[:, 'type']=='CV', 'oc'] = subMarketData.loc[:, 'oc']*ocPropCV
    subMarketData.loc[subMarketData.loc[:, 'type'] == 'HEV', 'oc'] = subMarketData.loc[:, 'oc'] * ocPropHEV
    subMarketData.loc[:, 'bevFC'] = 1
    subMarketData.loc[:, 'nobevFC'] = 0
    subMarketData.loc[:, 'type'] = 'BEV'
    subMarketData.loc[:, 'Model'] = subMarketData.loc[:, 'Model']+'-Hypothetical BEV'
    subMarketData.loc[:, 'price'] = pricePremium*subMarketData.loc[:, 'price']
    subMarketData.loc[:, 'acc'] = accelerationProp*subMarketData.loc[:, 'acc']

    newMarketData = deepcopy(p.concat([marketData, subMarketData]))

    newMarketData.loc[:, 'nobevFC'] = 0

    if(newFuelPrices):
        newMarketData = applyOCs(newMarketData, newFuelPrices)

    utilities = calculateUtility(newMarketData, params)
    newMarketData.loc[:, 'predictedMeanShare'] = estimateMeanMarketShare(newMarketData, np.array(newMarketData.loc[:, 'ASC']), utilities=utilities, output=True)

    print('Old Share: {}'.format(getPredictedBEVShare(marketData)))
    print('New Share: {}'.format(getPredictedBEVShare(newMarketData)))

    return newMarketData



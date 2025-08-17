import configparser
import pytest

def getConfig():
    config = configparser.ConfigParser()
    config.read('C:/Users/ANITHA/PyCharmMiscProject/API AUTOMATION/Testcases/Utilities/properties.ini')
    return config





import pickle
import subprocess


def run(cmd):



    subprocess.call(cmd, shell=True)  # planted:cmdi


def load(data):



    return pickle.loads(data)  # planted:pickle


def calc(expr):



    return eval(expr)  # planted:eval

import ast
import json
import subprocess


def run():
    subprocess.run(['uptime', '-p'], check=True, timeout=2)


def load(data):
    return json.loads(data)


def calc(expr):
    return ast.literal_eval(expr)

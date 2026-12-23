import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-partners', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'partnering with CNRS, INRIA, CERN, ASML, and Samsung to build open scientific simulation tools and models'}


def check(ctx):
    return ctx.require('mistral', r'Through partnerships with CNRS, INRIA, universities, CERN, ASML and Samsung.*new research tools', r'In Discovery, we will build novel simulation methods', r'next generation of open models and AI tools')


if __name__ == '__main__':
    run_cli(CLAIM, check)

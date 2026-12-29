import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-rumored-performance', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia rumor', 'quote': 'beats GPT and Claude in coding and science'}


def check(ctx):
    return ctx.require('kcapitalx', r'Beats GPT and Claude in coding and scientific reasoning', r'These claims remain unverified', note='Only the rumor is supported; the science claim is specifically about scientific reasoning.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

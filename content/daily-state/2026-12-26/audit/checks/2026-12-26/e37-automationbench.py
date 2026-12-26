import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-automationbench', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ling-3.3-flash', 'quote': 'lifting AutomationBench to seventy-eight point seven'}


def check(ctx):
    return ctx.require('ling', r'AutomationBench-AA score climbing from 64\.4 to 78\.7\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

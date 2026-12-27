import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-misuse-defense-scaling', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': 'the hinge is whether biological and cyber misuse scales faster than cheap open defense'}


def check(ctx):
    return ctx.need('teortaxestex', ctx.find('teortaxestex', r'Well also have to consider biorisks|We.ll also have to consider biorisks'), 'No comparative scaling evidence or agreed decision criterion is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

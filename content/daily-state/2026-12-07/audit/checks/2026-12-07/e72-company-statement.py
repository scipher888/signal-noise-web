import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-company-statement', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Frontier AI regulation', 'quote': "Amodei's defense is a company statement"}


def check(ctx):
    return ctx.require('darioamodei', r'CEO of Anthropic defending his company.s policy track record; company account, not independent verification')


if __name__ == '__main__':
    run_cli(CLAIM, check)

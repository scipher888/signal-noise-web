import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-cyber-defense-share', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia pivot', 'quote': 'ninety-nine percent of cybersecurity defense'}


def check(ctx):
    return ctx.require('nvidia', r'ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models', note='This is an attributed recommendation about cybersecurity work, not measured performance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

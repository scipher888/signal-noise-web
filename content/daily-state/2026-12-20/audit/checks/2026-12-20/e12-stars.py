import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-stars', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': 'A repository for the MITNC one point zero license, short for MIT plus no Claude, passed seven thousand five hundred GitHub stars'}


def check(ctx):
    return ctx.support_or_contradict('mitnc', r'\b(?:7,50[1-9]|7,5[1-9]\d|7,[6-9]\d\d|[89],\d{3}|\d{2,},\d{3}) stars\b', r'\b7\.5k stars\b', 'The rounded display does not establish that the repository passed 7,500.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

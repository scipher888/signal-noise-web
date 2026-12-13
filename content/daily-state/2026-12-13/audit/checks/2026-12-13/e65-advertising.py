import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-advertising', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Public First Action, which ran ads praising Gottheimer and slated support for Moolenaar'}


def check(ctx):
    return ctx.require('impidev', r'had run advertisements thanking him for his AI record', r'Public First Action unveiled its \$15 million Conservative Consensus Project', r'It named Moolenaar among lawmakers whose records it planned to highlight in forthcoming advertisements', note='Planned promotion, not evidence of ads already run for Moolenaar or of a candidate endorsement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

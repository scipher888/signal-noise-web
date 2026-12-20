import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-license-dead-end', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude boycott', 'quote': 'exclusionary licenses are a dead end for open source'}


def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'Source-available, not OSI Open Source'), 'Classification does not establish the editorial prediction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

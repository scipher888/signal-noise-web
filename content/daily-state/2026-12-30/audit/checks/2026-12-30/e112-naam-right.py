import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-naam-right', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind intrusion', 'quote': 'Ramez Naam is right that individual model weights depreciate quickly'}


def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'decline in value every day, as open weight models improve'), 'Naam’s conditional argument does not establish its accuracy or general applicability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

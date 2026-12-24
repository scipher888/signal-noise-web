import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-coalition-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Federal AI agency', 'quote': 'the open-source coalition and Nathan Lambert have the stronger argument'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'bans on open models just prevent positive uses'), 'Relative strength is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-trust-erosion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Frontier AI regulation', 'quote': 'shipping unread bills behind closed doors erodes the trust public rules need'}


def check(ctx):
    return ctx.need('darioamodei', ctx.find('darioamodei', r'I didn’t actually read it myself'), 'Trust effect is editorial; the source distinguishes the leaked language from an actual bill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

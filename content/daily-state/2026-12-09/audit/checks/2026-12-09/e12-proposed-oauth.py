import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-proposed-oauth', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'a proposed open standard built on OAuth'}


def check(ctx):
    return ctx.require('anthropic', r'an open standard built on OAuth', r'WAG is proposed as an IETF draft')


if __name__ == '__main__':
    run_cli(CLAIM, check)

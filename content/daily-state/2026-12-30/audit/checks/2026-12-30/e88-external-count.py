import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-external-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude constitution', 'quote': 'over one hundred unnamed external contributors'}


def check(ctx):
    return ctx.require('claude', r'More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-kobeissi-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': "Symbolic Software's Nadim Kobeissi"}


def check(ctx):
    return ctx.require('claude', r'Nadim Kobeissi is a director of Symbolic Software')


if __name__ == '__main__':
    run_cli(CLAIM, check)

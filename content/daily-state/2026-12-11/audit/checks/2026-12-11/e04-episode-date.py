import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Friday, December 11th, 2026'}


def check(ctx):
    return ctx.require('framing', r'Friday,? December 11(?:th)?,? 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

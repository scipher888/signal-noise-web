import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-two-sentences', 'artifact': 'episode', 'type': 'number', 'story': 'Industry warning', 'quote': 'two sentences'}


def check(ctx):
    return ctx.support_or_contradict('binji_x', r'assembled, said two sentences, then dipped', r'assembled, said (?:one|three|four) sentences?, then dipped', 'Count refers to the statement body, not the heading or link.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

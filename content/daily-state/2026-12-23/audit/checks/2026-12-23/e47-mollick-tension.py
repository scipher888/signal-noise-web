import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-mollick-tension', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Ethan Mollick highlighted the tension between falling blatant misbehavior and harder-to-detect misalignment'}


def check(ctx):
    return ctx.require('emollick', r'central tension', r'rates of blatant misbehavior were falling', r'detecting misalignment is becoming difficult')


if __name__ == '__main__':
    run_cli(CLAIM, check)

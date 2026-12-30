import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-coordinated-standards', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind intrusion', 'quote': 'leave the industry behind nation-state threats without coordinated standards'}


def check(ctx):
    return ctx.require('deepmind2', r'years from being able to defend AI technologies against well-resourced attacks by countries like China and Russia', r'coordinated (?:security )?standards', note='Coordination by itself does not establish a claim about standards.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

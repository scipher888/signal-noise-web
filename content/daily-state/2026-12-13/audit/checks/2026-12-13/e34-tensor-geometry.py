import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-tensor-geometry', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': "OpenAI's papers rely on Euclidean and arithmetic tensor geometry"}


def check(ctx):
    return ctx.require('hn', r'Most of the papers therein assert that their .*arithmetic tensor geometry.*is a key proof-ingredient', r'arithmetic tensor geometry seems to the number-theoretic incarnation of the Euclidean tensor geometry', note='Participant assessment of the relationship, not independent verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

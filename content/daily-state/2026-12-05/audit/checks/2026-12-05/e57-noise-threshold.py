import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-noise-threshold', 'artifact': 'episode', 'type': 'qualifier', 'story': 'FLUNG 8B', 'quote': 'using a normalized embedding scale so training focuses where tokens become decodable'}


def check(ctx):
    return ctx.require('bfl', r'FLUNG keeps a learned embedding table but rescales every row to a fixed norm', r'The hard part of the task, where the readout has to combine partial evidence with the language prior, sits at and just above', r'FLUNG therefore samples t from a logit-normal body centered there', note='Normalization fixes the scale; the noise schedule concentrates training near the boundary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-hidden-lemma', 'artifact': 'episode', 'type': 'opinion', 'story': 'BSD preprint', 'quote': 'Mathematics is full of ambitious claimed proofs that unraveled in one hidden lemma'}


def check(ctx):
    return ctx.need(None, None, 'Unsupported historical generalization; no examples or frequency data are supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

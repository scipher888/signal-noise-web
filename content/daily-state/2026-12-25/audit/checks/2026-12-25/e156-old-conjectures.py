import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e156-old-conjectures', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'decades-old conjectures'}


def check(ctx):
    return ctx.require('anthropic', r'claims Proofs of Decades-Old Open Problems', note='This describes the headline category, not the age of every claim in the corpus.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

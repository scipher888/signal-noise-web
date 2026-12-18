import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-fridge-timing', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Conjectures', 'quote': 'an RNA-guided DNA-cutting enzyme group named FRIDGE tested in two weeks'}


def check(ctx):
    return ctx.require('darioamodei', r'new family of RNA-guided enzymes that cut DNA.*named FRIDGE.*our team experimentally validated it in just two weeks', note='First-party timing; not independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

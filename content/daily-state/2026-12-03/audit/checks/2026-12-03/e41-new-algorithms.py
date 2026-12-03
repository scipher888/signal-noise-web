import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-new-algorithms', 'artifact': 'episode', 'type': 'comparison', 'story': 'Reaction on X', 'quote': 'the newer post-quantum algorithms'}


def check(ctx):
    if ctx.absent('openai', r'move to the algorithms in the National Institute of Standards and Technology \(NIST\) Post-Quantum Cryptography'):
        return ctx.need('openai', None, 'No link between the migration target and post-quantum standards.')
    return ctx.require('binji_x', r'the new internet locks everyone was told to switch to.*the new locks were still safe.*the old locks')


if __name__ == '__main__':
    run_cli(CLAIM, check)

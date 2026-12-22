import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-backlash-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Claude', 'quote': 'bio, cryptography, and pretraining safeguards that fueled developer backlash'}


def check(ctx):
    q = ctx.find('anthropic22', r'widespread criticism that Anthropic.s limits boil down to intentionally kneecapping competitors')
    return ctx.need('anthropic22', q, 'The coverage documents backlash over AI research restrictions, but does not isolate the contribution of bio and cryptography safeguards to that backlash.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-amodei-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': "CEO Dario Amodei's November warning against turning governance over to AI"}


def check(ctx):
    a = ctx.find('anthropic2', r'I think turning over governance to AI is a terrible idea')
    b = ctx.find('framing', r'CEO Dario Amodei.s November rebuttal')
    if a and b and ctx.find('anthropic2', r'CEO Dario Amodei fired off a lengthy rebuttal'):
        return ctx.ok('anthropic2', a, 'Date from the scan: ' + b)
    return ctx.need('anthropic2', a, 'Verify speaker and month.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

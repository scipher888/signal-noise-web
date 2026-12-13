import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe09-trace-contested-motives', 'artifact': 'episode', 'type': 'objection', 'story': 'TRACE Act', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'policy motives remain contested commentary')
    if not ctx.art_has(r'(?:motive[s]?|intent)[^.!?]*(?:contested|disputed|unclear|unproven|not established)|(?:donations|filings)[^.!?]*(?:do not|don.t) (?:prove|establish)[^.!?]*(?:motive|intent|influence)'):
        return ctx.fail('framing', q, 'Make clear that the filings do not establish the bill’s motives.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

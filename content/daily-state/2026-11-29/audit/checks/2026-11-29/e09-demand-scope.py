import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-demand-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'Byrne demanded a complete, unredacted copy of a November 5th report from the safety group METR, along with an explanation for why key findings were cut'}


def check(ctx):
    q = ctx.find('uk', r'METR, an AI safety organization.*including much of the evidence')
    if q and ctx.absent('uk', r'(?:cut|redacted|removed) (?:the )?key findings'): return ctx.fail('uk', q, 'The source identifies redacted evidence, not redacted key findings.')
    return ctx.require('uk', r'Byrne wants a complete, unredacted copy of METR.s November 5 report', r'METR, an AI safety organization', r'explanation of why it was redacted', r'(?:cut|redacted|removed) (?:the )?key findings')


if __name__ == '__main__':
    run_cli(CLAIM, check)

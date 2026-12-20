import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-openai-no-answer', 'artifact': 'episode', 'type': 'objection', 'story': 'Safety departures', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'OpenAI did not answer questions about the statements')
    if not ctx.art_has(r'OpenAI (?:did not|didn.t) (?:respond to|answer) (?:NPR.s )?questions about (?:the )?(?:former (?:staff|employees)|statements|declarations)'):
        return ctx.fail('framing', q, 'Carry OpenAI’s nonresponse to questions about the former employees’ statements.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

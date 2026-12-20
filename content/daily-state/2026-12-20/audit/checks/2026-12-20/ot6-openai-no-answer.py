import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-openai-no-answer', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Court filings', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'OpenAI did not answer questions about the statements')
    if not ctx.art_has(r'OpenAI[^.!?]{0,100}(?:without answering|did not answer|did not respond to) (?:NPR.s )?questions about (?:the )?(?:former (?:staff|employees)|statements|declarations)'):
        return ctx.fail('framing', q, 'Carry OpenAI’s nonresponse about the former employees’ statements.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

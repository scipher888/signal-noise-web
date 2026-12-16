import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-record-basis', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Moscow recruitment network', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Details rest on internal investigations and reviewed operational records')
    if not q:
        return ctx.need('framing', None, 'Missing evidence framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:company|internal|Anthropic.s) investigations?') and ctx.art_has(r'(?:reviewed|examined) (?:operational )?records|(?:records|documents) (?:reviewed|examined)') else ctx.fail('framing', q, 'State the investigation and reviewed-record basis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

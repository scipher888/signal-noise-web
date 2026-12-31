import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-company-nonresponse', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok distillation', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'SpaceX, Tesla, and Anthropic declined comment or did not respond')
    r = r'(?:SpaceX and Tesla (?:did not|didn.t|never) respond.{0,100}Anthropic declined (?:to comment|comment)|SpaceX,? Tesla,? and Anthropic (?:declined (?:to )?comment or did not respond|did not comment|didn.t comment))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Carry the three companies’ comment status on the Times report.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-industrial-concentration', 'artifact': 'episode', 'type': 'opinion', 'story': 'Voyager', 'quote': 'limiting access to vetted corporate partners turns safety gating into industrial concentration'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'starting OpenAI Voyager with a small group'), 'The causal conclusion is opinion; the source also includes research organizations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

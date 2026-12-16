import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-prompt-commentary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'Anthropic and viral X threads note that individual prompts looked like ordinary startup work'}


def check(ctx):
    q = ctx.find('rohit3a', r'if you looked at most of these prompts individually.*ordinary software startup')
    return ctx.need('rohit3a', q, 'The supplied post supports the characterization, but not virality or multiple threads making this point.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

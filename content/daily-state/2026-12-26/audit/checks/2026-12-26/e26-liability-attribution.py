import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-liability-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Anthropic points to misuse-liability tradeoffs'}


def check(ctx):
    q = ctx.find('opus2', r'Anthropic has to guard against misuse to limit its liability')
    return ctx.fail('opus2', q, 'The article makes the liability observation in its own voice; it does not attribute it to Anthropic.') if q else ctx.need('opus2', None, 'Find a company statement about liability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-hardware-limit', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent scaling', 'quote': 'microscope hardware still throttled speedups'}


def check(ctx):
    q = ctx.find('anthropic', r'going from eight agents to 32 yielded only about 20% more observations, likely because the hardware limited how much they could do at once')
    return ctx.fail('anthropic', q, 'The report gives hardware as a likely explanation, not an established cause.') if q else ctx.need('anthropic', None, 'Verify strength of causal attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

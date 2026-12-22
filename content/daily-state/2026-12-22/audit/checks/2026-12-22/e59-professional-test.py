import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-professional-test', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude Constitution', 'quote': 'replacing the senior Anthropic employee check with an exemplary professional test to remove lab bias'}


def check(ctx):
    q = ctx.find('anthropic2222', r'We.ve replaced these with a more general .exemplary professional test')
    if q and ctx.find('anthropic2222', r'one that directs Claude to ask what a senior Anthropic employee would want it to do'):
        return ctx.need('anthropic2222', q, 'The replacement is explicit; removing lab bias as the stated rationale for that particular replacement is an inference.')
    return ctx.need('anthropic2222', q, 'Verify both the replacement and its rationale.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

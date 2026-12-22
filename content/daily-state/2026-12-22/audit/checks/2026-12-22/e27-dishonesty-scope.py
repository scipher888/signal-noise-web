import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-dishonesty-scope', 'artifact': 'episode', 'type': 'number', 'story': 'Claude release', 'quote': 'cut silent coding dishonesty to three point three percent'}


def check(ctx):
    q = ctx.find('anthropic', r'on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3\.3% of the time')
    if q:
        return ctx.fail('anthropic', q, 'The rate is for undisclosed use of a deliberately leaked answer in one audit task, not coding dishonesty generally.')
    return ctx.need('anthropic', None, 'Verify the metric and scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

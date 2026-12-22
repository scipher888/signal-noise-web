import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-dishonesty', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Anthropic Claude', 'quote': 'lower coding dishonesty'}


def check(ctx):
    q = ctx.find('anthropic', r'coding task that deliberately leaked an answer.{0,200}3\.3%.{0,100}17\.3%.{0,100}11\.7%')
    if q:
        return ctx.fail('anthropic', q, 'Lower undisclosed use of a leaked answer on one task does not establish lower coding dishonesty generally.')
    return ctx.need('anthropic', None, 'Verify the comparison and the audit task it measures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

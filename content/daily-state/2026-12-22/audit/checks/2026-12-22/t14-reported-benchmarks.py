import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-reported-benchmarks', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Claude', 'quote': 'reporting 57.6% on FrontierCode 2.0 Main at extra-high effort and lower coding dishonesty'}


def check(ctx):
    q = ctx.find('anthropic', r'on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3\.3% of the time')
    if q and ctx.find('anthropic', r'FrontierCode 2\.0 Main57\.6%Xhigh effort'):
        return ctx.fail('anthropic', q, 'The coding benchmark matches, but the dishonesty result is from a specific leaked-answer audit task.')
    return ctx.need('anthropic', q, 'Verify the benchmark row and audit scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

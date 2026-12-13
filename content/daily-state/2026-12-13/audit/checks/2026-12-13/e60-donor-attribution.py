import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-donor-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Anthropic employees donated forty-five thousand seven hundred fifty dollars to Gottheimer and Moolenaar this cycle'}


def check(ctx):
    q = ctx.find('impidev', r'Donors reporting Anthropic as their employer gave their principal campaign committees at least \$45,750 during the 2025–2026 election cycle')
    if q:
        return ctx.fail('impidev', q, 'The source reports a lower bound, self-reported employers, and donations to committees rather than to the lawmakers personally.')
    return ctx.need('impidev', None, 'Need the recipient, employer, amount, and cycle in the source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

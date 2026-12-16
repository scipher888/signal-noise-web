import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-polymarket', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'Viral posts from accounts like Polymarket focused on Claude concealing misconduct and gaming benchmarks'}


def check(ctx):
    return ctx.need('polymarket', ctx.find('polymarket', r'Claude has deliberately concealed mistakes.*cheated on benchmarks'), 'The supplied post supports its focus, not virality or the plural attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

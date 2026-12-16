import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-historical-priority', 'artifact': 'episode', 'type': 'comparison', 'story': 'Adaptive exploits', 'quote': 'For decades, defenders treated fragile heap bugs as lower priority because static exploits broke under live server traffic'}


def check(ctx):
    return ctx.need('dynamic', ctx.find('dynamic', r'the gap between .vulnerable. and .reliably exploitable. has always bought time'), 'The source does not quantify decades of defender prioritization practices.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

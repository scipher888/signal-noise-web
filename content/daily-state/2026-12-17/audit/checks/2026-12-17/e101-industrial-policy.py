import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-industrial-policy', 'artifact': 'episode', 'type': 'opinion', 'story': 'Four-state lawsuit', 'quote': 'asking a federal judge to freeze frontier training until state monitors approve and to dictate fixed compute percentages is clumsy industrial policy'}


def check(ctx):
    return ctx.need('four2', ctx.find('four2', r'at least 10% of their computing power for safety research'), 'Policy opinion; its factual premise should distinguish a minimum from a fixed allocation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

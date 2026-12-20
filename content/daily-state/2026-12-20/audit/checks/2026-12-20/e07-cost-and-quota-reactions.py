import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-cost-and-quota-reactions', 'artifact': 'episode', 'type': 'attribution', 'story': 'API costs and quotas', 'quote': 'engineers balking at Claude per-task API costs and merged ChatGPT quotas'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Developers balk at Claude API per-task costs and merged quotas'), 'The quota post is a single-user account; the poster’s occupation is not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

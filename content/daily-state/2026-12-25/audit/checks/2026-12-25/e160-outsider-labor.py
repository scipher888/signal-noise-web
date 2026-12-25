import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e160-outsider-labor', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic notes', 'quote': 'dumps the hardest work, checking whether the formal definitions actually match the real mathematical problems, onto unpaid outsiders'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the next move belongs to the experts'), 'The allocation and compensation of review labor are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

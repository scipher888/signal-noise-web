import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-supporters', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'Supporters say internal metrics capture progress ahead of public launches'}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'internal data captures a view that public-release tracking alone misses'), 'Dealroom offers this rationale; unnamed supporters are not identified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

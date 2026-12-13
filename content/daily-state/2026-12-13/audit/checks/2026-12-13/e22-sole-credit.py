import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-sole-credit', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'attributing the work solely to OpenAI'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'The author is OpenAI'), 'A participant describes the byline; confirm sole credited authorship in the released manuscripts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

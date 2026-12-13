import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-human-byline', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'without a human author listed'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'The author is OpenAI'), 'Inspect manuscript bylines across the collection; institutional credit in one thread does not establish every byline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

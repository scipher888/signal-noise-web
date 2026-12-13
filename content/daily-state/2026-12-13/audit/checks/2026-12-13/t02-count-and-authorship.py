import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-count-and-authorship', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI math manuscripts', 'quote': '748 unauthored math manuscripts'}


def check(ctx):
    q = ctx.find('openai2', r'The current catalogue contains 748 manuscripts organized into 379 families')
    return ctx.need('openai2', q, 'The count matches, but this sentence does not establish that the counted manuscripts were unauthored.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

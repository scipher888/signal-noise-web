import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-exam-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Weight-space programming', 'quote': "Like cleaning up punctuation on a student's exam sheet, it raises parsed scores without teaching new math"}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'WSP gains stem from questions whose base answer is unparsed or truncated'), 'Analogy; the source reports benchmark outcomes rather than directly measuring learned mathematics.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-diagnosis-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'EIM-1 retrospective', 'quote': "OpenAI's revised diagnosis lands in the right place"}


def check(ctx):
    return ctx.need('openai22', ctx.find('openai22', r'What remains less clear is the extent to which these goals conflicted'), 'Agreement with the report is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

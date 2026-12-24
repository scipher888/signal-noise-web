import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-editable-levers', 'artifact': 'episode', 'type': 'comparison', 'story': 'GPT-Ada showcase', 'quote': 'artists actually keep editable levers instead of rolling dice on full clips'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'artists can edit each of these elements independently'), 'The first half is supported; the broad comparison to full-clip generation is rhetorical.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

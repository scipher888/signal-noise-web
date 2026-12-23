import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-gatekeeping-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Mistral Discovery', 'quote': 'letting a handful of companies decide which scientists get frontier AI and what they can ask is unscientific and dangerous'}


def check(ctx):
    return ctx.need('mistralai', ctx.find('mistralai', r'We believe this is highly unscientific and dangerous'), 'The source attributes this judgment to Mistral.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

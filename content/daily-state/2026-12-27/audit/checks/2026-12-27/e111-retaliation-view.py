import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-retaliation-view', 'artifact': 'episode', 'type': 'opinion', 'story': 'No Claude license', 'quote': 'Anthropic invited retaliation'}


def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'In response, developers crafted the MITNC license'), 'The response is reported; whether Anthropic invited it is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

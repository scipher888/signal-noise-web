import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-manders-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'contrasting labs training on vast public data with restricting user topics'}


def check(ctx):
    return ctx.need('joshmanders', ctx.find('joshmanders', r'other labs trained their models on, and now they think they get to tell us what we are privileged to use'), 'The post does not explicitly say public data or specify topic restrictions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

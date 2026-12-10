import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-biggest-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Indirect water', 'quote': 'The biggest gap sits between direct and indirect water'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'each median is separate'), 'Biggest requires a defined set of comparisons and a common metric.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

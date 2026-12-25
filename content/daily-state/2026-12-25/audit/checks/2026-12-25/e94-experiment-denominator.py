import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-experiment-denominator', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'logged experiments per active experimenter'}


def check(ctx):
    return ctx.require('openai2', r'Logged experiments per active experimenter reached')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-experiments-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI capability index', 'quote': 'logged experiments per active experimenter reached two point eight three times the twenty twenty-five baseline'}


def check(ctx):
    return ctx.require('openai2', r'Logged experiments per active experimenter reached 2\.83 times the 2025 baseline')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-first-study-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Indirect water', 'quote': 'first industry study to measure both the water consumed at the data center and the water power plants use to generate the electricity'}


def check(ctx):
    return ctx.require('openai', r'We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity', note='The comparison is attributed to OpenAI in the enclosing sentence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

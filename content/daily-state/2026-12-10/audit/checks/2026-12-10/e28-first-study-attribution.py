import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-first-study-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Indirect water', 'quote': 'OpenAI says this is the first industry study to measure both the water consumed at the data center and the water power plants use to generate the electricity'}


def check(ctx):
    return ctx.require('openai', r'We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries', note='Supports OpenAI’s stated belief, not independently verified priority.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

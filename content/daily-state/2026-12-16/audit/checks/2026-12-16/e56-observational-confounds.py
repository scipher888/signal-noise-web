import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-observational-confounds', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent scaling', 'quote': 'Anthropic cautions that observational data mixes better models, harnesses, and team sizes, blocking causal claims'}


def check(ctx):
    return ctx.require('anthropic', r'The latest models, software, and size of agent teams all change constantly, which makes it difficult to isolate a specific factor', r'it is hard to prove how far agents are responsible for this acceleration')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-public-internal-distinction', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeClaude backlash', 'quote': 'Restricting public pretraining queries while continuing internal frontier development'}


def check(ctx):
    return ctx.require('anthropic', r'The company.s next Opus model will block work on .LLM pretraining data', r'Anthropic said it would continue to use its own frontier models to build more advanced artificial intelligence')


if __name__ == '__main__':
    run_cli(CLAIM, check)

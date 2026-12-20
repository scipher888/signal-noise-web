import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-degradation-and-gating', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': 'quietly degrade models or gate pretraining research'}


def check(ctx):
    return ctx.require('mitnc2', r'Anthropic weakened some answers without telling users', r'The next Opus will block LLM pretraining work', note='The answer-weakening claim is the campaign’s allegation, not independently verified model-wide degradation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-june-answers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': "June's unannounced answer weakening"}


def check(ctx):
    return ctx.require('mitnc2', r'Anthropic weakened some answers without telling users', r'June rollout', note='Supported as the campaign’s allegation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

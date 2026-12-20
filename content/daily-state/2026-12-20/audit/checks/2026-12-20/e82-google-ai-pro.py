import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-google-ai-pro', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'one switching to Google AI Pro'}


def check(ctx):
    return ctx.require('miem1enssm', r'I am becoming a Pro user now', r'Just a Google AI Pro user', note='One user states an intention to switch; completion is not verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

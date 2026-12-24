import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-open-source-push', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'Hugging Face CEO Clément Delangue and Mozilla are organizing an open-source push in Congress to counter OpenAI and Anthropic lobbying'}


def check(ctx):
    return ctx.require('kalshiai', r'Hugging Face CEO Clément Delangue and Mozilla are helping organize an open-source AI push in Congress to counter lobbying by OpenAI and Anthropic, Semafor reports', note='Secondary attribution only; the source says helping organize.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

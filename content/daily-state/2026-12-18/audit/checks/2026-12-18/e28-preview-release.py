import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-preview-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'NemoChonks', 'quote': 'Mistral AI released previews of Mistral 5 Flash and Mistral 5 Nano'}


def check(ctx):
    return ctx.require('artificialanlys', r'@MistralAI has released previews of two new open weights models: Mistral 5 Flash.*and Mistral 5 Nano')


if __name__ == '__main__':
    run_cli(CLAIM, check)

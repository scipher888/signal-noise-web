import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-context-image', 'artifact': 'episode', 'type': 'number', 'story': 'NemoChonks', 'quote': 'both supporting one million tokens and image input'}


def check(ctx):
    return ctx.require('artificialanlys', r'previews of two new open weights models: Mistral 5 Flash.*and Mistral 5 Nano', r'Context window: 1M tokens', r'Multimodality: Text and image input, text output')


if __name__ == '__main__':
    run_cli(CLAIM, check)

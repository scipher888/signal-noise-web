import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-qwen-downloads', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': 'Qwen drawing nearly forty million monthly GGUF downloads'}


def check(ctx):
    return ctx.require('impidev', r'Hugging Face.s summer report recorded 39\.6 million monthly GGUF downloads for Qwen')


if __name__ == '__main__':
    run_cli(CLAIM, check)

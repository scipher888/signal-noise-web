import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-day-one-runtimes', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Muse Glimmer 1.5', 'quote': 'day-one support in llama.cpp, vLLM, SGLang, and ExecuTorch'}


def check(ctx):
    return ctx.require('michaelgannotti', r'day-one support for llama\.cpp, ExecuTorch, vLLM, and SGLang')


if __name__ == '__main__':
    run_cli(CLAIM, check)

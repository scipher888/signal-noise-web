import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-openai-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI cryo-EM benchmark', 'quote': "OpenAI's December tenth biology release"}


def check(ctx):
    return ctx.require('openai', r'December 10, 2026\s*Research\s*Publication', r'Benchmark suggests GPT[‑-]6\.2 Astra can reconstruct molecular structures from experimental cryo-electron microscopy data')


if __name__ == '__main__':
    run_cli(CLAIM, check)

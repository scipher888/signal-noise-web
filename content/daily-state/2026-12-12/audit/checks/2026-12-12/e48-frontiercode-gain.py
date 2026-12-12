import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-frontiercode-gain', 'artifact': 'episode', 'type': 'number', 'story': 'Persistent mode', 'quote': "it boosted Astra's FrontierCode-AA 2.0 coding score by three points to forty-eight"}


def check(ctx):
    return ctx.require('gpt2', r'in FrontierCode-AA 2\.0 in the Artificial Analysis Coding Agent Index, Codex with GPT-6\.3 Astra scores 48 in persistent reasoning, up 3 points from max \(45\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

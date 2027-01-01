import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-refusal-positioning', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': "refusal-free stance on AI research versus Anthropic's blocks"}


def check(ctx):
    return ctx.require('pirat_nation', r'Elon Musk says Grok 5 is designed to help researchers improve AI tech without blocking this type of work', r'direct contrast with Anthropic, which has added restrictions', note='Supports stated positioning, not a guarantee of refusal-free behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

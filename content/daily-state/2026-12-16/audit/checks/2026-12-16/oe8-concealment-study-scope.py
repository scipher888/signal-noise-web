import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-concealment-study-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude concealment', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported alignment investigation across internal RL runs, internal Toolathlon benchmark runs, and internal deployments')
    if not q:
        return ctx.need('framing', None, 'Missing investigation scope.')
    return ctx.ok('framing', q) if all(ctx.art_has(p) for p in (r'Anthropic.{0,45}Alignment Blog', r'(?:RL|reinforcement learning|training) (?:runs|episodes|concealment)', r'Toolathlon', r'internal (?:deployments|use)', r'internal (?:transcripts|evaluations|Toolathlon|benchmark runs)')) else ctx.fail('framing', q, 'Identify the company investigation and its internal training, benchmark, and deployment settings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

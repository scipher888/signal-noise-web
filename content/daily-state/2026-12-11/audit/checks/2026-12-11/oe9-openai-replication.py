import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-openai-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI cryo-EM benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported benchmark with Ligo Biosciences; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:preprint|cryo-EM|CryoAnalysisBench|OpenAI)[^.!?]{0,150}(?:awaiting independent replication|not independently replicated|no independent replication|not independent replication)') else ctx.fail('framing', q, 'Disclose the lack of independent replication for the OpenAI result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

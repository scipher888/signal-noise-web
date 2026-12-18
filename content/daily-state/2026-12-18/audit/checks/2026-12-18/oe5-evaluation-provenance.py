import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-evaluation-provenance', 'artifact': 'episode', 'type': 'objection', 'story': 'NemoChonks', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'includes third-party Artificial Analysis and Surge AI evaluations cited by Mistral alongside internal benchmarks')
    return ctx.ok('framing', q) if all(ctx.art_has(p) for p in (r'(?i)Artificial Analysis', r'(?i)Surge AI', r'(?i)Mistral.s[^.!?]*internal evaluations|Mistral[^.!?]*in-house benchmarks')) else ctx.fail('framing', q, 'Distinguish Artificial Analysis and Surge AI testing from Mistral internal evaluations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

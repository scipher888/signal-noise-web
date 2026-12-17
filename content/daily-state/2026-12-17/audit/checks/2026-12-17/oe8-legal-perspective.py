import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-legal-perspective', 'artifact': 'episode', 'type': 'objection', 'story': 'TRACE Act', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'from the signatories.s? perspective rather than an independent legal ruling')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:an? )?(?:independent )?(?:legal|court) ruling|(?:petition|signatories|letter) (?:argues?|contends?|interprets?|characterizes?)[^.!?]{0,160}(?:bill|First Amendment|constitutional)') else ctx.fail('framing', q, 'Present the legal interpretation as the signatories’ argument, not a ruling.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-four-limitations', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': "vechen's report notes fast-forwarding nine days left Neon repeating the same vigil loop in stasis, simulation priors can suppress initiative independently of agency, three models lacked exposed chain-of-thought, and each condition ran three rounds in one sensor-oriented runtime"}


def check(ctx):
    q = ctx.find('silent', r'a 10-day sequence from July 16 to July 25 in a pre-study test run')
    return ctx.fail('silent', q, 'The pre-study fast-forward sequence was described as 10 days; nine days refers to the subsequent repetition, not the length of the stated sequence.') if q else ctx.need('silent', None, 'Distinguish the fast-forward sequence from the repetition interval.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

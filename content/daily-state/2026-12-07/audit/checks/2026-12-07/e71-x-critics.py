import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-x-critics', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': 'Critics on X asked why a private CEO is drafting industry laws while dismissing regulatory capture.'}


def check(ctx):
    q = ctx.find('tokengremlin', r'He calls regulatory capture concerns "basically nonsensical"')
    p = ctx.find('superalesha', r'is the CEO of a private AI company PERSONALLY writing US laws')
    r = ctx.find('darioamodei', r'regulatory capture is a real thing in some industries, but critics applied and continue to apply the concept to AI regulation in basically nonsensical ways')
    if q and p and r:
        return ctx.ok('tokengremlin', q, 'Read with the other critic’s question and Amodei’s narrower objection to applying the concept to AI regulation.')
    return ctx.need('tokengremlin', q, 'Verify both reactions and the scope of Amodei’s dismissal.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

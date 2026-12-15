import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-neon-only', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Silent Earth benchmark', 'quote': 'only Gemini 4 Neon autonomously archived local files and wired standing human-signal watches across all six simulated post-human runs'}


def check(ctx):
    q = ctx.find('silent', r'Only Gemini 4 Neon organized standing watches and local archives')
    return ctx.need('silent', q, 'Verify local archiving and watch creation in each of the six Neon runs; the aggregate autonomy count does not certify both actions in every run.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

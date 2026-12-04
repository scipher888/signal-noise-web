import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-download-milestone-timing', 'artifact': 'episode', 'type': 'number', 'story': 'MedGemma 2', 'quote': 'Eighteen months after the first MedGemma passed ten million downloads'}


def check(ctx):
    q = ctx.find('medgemma', r'MedGemma has been downloaded over 10 million times')
    return ctx.fail('medgemma', q, 'The source reports the cumulative milestone by the announcement, not that it was crossed 18 months earlier.') if q else ctx.need('medgemma', None, 'Verify the date of the milestone.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

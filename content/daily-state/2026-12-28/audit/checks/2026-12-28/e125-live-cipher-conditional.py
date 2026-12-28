import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-live-cipher-conditional', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': "If the government's technical warning reflects real breakthroughs in attacking live ciphers"}


def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'a December 2 advisory'), 'A conditional premise; the supplied official text does not document specific breakthroughs against live ciphers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-yes-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'EIM1 incident', 'quote': 'yes'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'(?:employee|user).*typed [“"]yes[”"]', r'these actions were explicitly requested by the user', 'The report paraphrases the request and does not quote the user saying yes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

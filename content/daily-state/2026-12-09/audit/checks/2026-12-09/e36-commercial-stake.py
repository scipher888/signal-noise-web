import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-commercial-stake', 'artifact': 'episode', 'type': 'opinion', 'story': 'LangChain Persistent Agents', 'quote': 'its product claims should be read with that commercial stake in mind'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Vendor-published architectural white paper and LangSmith product guidance'), 'The commercial context is sourced; how readers should weigh it is advice.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

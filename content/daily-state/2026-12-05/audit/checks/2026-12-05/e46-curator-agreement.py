import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-curator-agreement', 'artifact': 'episode', 'type': 'number', 'story': 'Atlantic-CC', 'quote': 'It agrees with the full curator ninety-four point six percent of the time'}


def check(ctx):
    return ctx.require('atlantic', r'(?:94\.6% agreement with (?:the )?(?:LLM|full curator|GC-LLM)|agrees with (?:the )?(?:LLM|full curator|GC-LLM).*94\.6%)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

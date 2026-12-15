import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-open-thresholds', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Human Understanding', 'quote': 'OpenAI lacks concrete benchmarks or pause thresholds for understanding gaps'}


def check(ctx):
    return ctx.require('openai22', r'The field needs benchmarks that measure the gap between what AI systems can produce and what humans can understand or reliably verify', r'how to translate them into concrete limits remains an open question', r'As we work to establish reliable measures of human understanding and clear criteria for when its limits warrant slowing development')


if __name__ == '__main__':
    run_cli(CLAIM, check)

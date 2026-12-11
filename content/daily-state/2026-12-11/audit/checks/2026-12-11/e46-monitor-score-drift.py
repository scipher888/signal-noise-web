import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-monitor-score-drift', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Model Seven evaluation', 'quote': "Anthropic's monitors sometimes spotted evaluation transcripts and drifted toward higher scores"}


def check(ctx):
    return ctx.require('asad0801', r'The monitors sometimes say they.re looking at an evaluation transcript, and when a test accidentally showed them the expected answer, they leaned toward it', r'the monitor.s score drifts up', note='The reported answer drift occurred when the expected answer was exposed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

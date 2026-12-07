import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-freehand-design', 'artifact': 'episode', 'type': 'attribution', 'story': 'Freehand', 'quote': 'Freehand strips that scaffolding to a roughly two-hundred-word runtime note, one bash shell where the model picks its own timeouts, an editable transcript file for curating memory, and a one-line cost meter.'}


def check(ctx):
    return ctx.require('freehand', r'model-facing surface consists of a .*200-word prompt, a single bash interface', r'it sets execution duration per command', r'active conversation history as a mutable JSON file', r'one-line status footer reporting.*cumulative tokens and cost')


if __name__ == '__main__':
    run_cli(CLAIM, check)

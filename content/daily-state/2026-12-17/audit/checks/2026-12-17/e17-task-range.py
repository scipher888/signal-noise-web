import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-task-range', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'from vulnerability discovery and patching to malware reverse engineering and AI red teaming'}


def check(ctx):
    return ctx.require('gemini', r'seven foundational cyber defense capabilities:.*vulnerability discovery.*patching.*reverse engineering sophisticated malware.*AI red teaming')


if __name__ == '__main__':
    run_cli(CLAIM, check)

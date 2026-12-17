import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-remediation-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Titanium', 'quote': 'putting frontier exploit capability directly into CodeMender and vetted defenders buys critical remediation time'}


def check(ctx):
    return ctx.need(None, None, 'Predicted remediation benefit requires human assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

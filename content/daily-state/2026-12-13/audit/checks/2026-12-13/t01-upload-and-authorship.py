import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-upload-and-authorship', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI math manuscripts', 'quote': 'OpenAI uploaded 748 unauthored math manuscripts'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'The author is OpenAI'), 'The repository confirms 748 manuscripts; check institutional bylines before calling them unauthored.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

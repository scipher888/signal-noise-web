import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-date-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': 'another asked the decisive live test: if a caller interrupts and says, actually, make that tomorrow, does the background task update and repeat the new date before booking?'}


def check(ctx):
    s = ctx.find('alibaba_qwen', r'@Nikola_HQ.*Actually, make that tomorrow')
    if s and ctx.find('alibaba_qwen', r'Does the task update along with the conversation') and ctx.find('alibaba_qwen', r'confirmation to repeat the new date before anything is booked'): return ctx.need('alibaba_qwen', s, 'Question and desired confirmation supported; calling it decisive is editorial.')
    return ctx.need('alibaba_qwen', s, 'Verify the full attributed question.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

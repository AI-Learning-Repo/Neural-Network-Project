# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Generic test recording pattern. Supply your own implementation and assertion."""
from time import monotonic

def evaluate(case_id, run, check):
    start = monotonic()
    try:
        actual = run()
        check(actual)
        return {'id':case_id,'passed':True,'actual':actual,'seconds':monotonic()-start}
    except Exception as exc:
        return {'id':case_id,'passed':False,'error_type':type(exc).__name__,'seconds':monotonic()-start}

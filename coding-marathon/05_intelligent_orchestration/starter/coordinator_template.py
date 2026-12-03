# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Setup example only. Add your travel tools and limit access to files and storage."""
from deepagents import create_deep_agent
from langchain_core.tools import tool

@tool
def remaining_minor(budget_minor: int, total_minor: int) -> int:
    """Compute remaining budget in integer EUR cents."""
    if budget_minor < 0 or total_minor < 0:
        raise ValueError('Amounts must be nonnegative')
    return budget_minor - total_minor

def build_example(model):
    reviewer = {'name':'reviewer','description':'Review supplied schedule for obvious conflicts','system_prompt':'Review the supplied schedule. Return findings and uncertainties; do not make bookings.','tools':[]}
    # Before running on untrusted input, inspect and restrict built-in tools and backend access.
    return create_deep_agent(model=model, tools=[remaining_minor], subagents=[reviewer], system_prompt='Example coordinator. Use the calculator for budget arithmetic. Delegate schedule review when relevant.')
